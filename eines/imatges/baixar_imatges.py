#!/usr/bin/env python3
"""Baixa les imatges de Wikimedia Commons que surten a videos/NNN/imatges.md i en comprova la llicència.

- Llegeix la taula d'imatges.md: la primera columna és l'identificador (I1, I2...) i la cel·la amb un enllaç
  a commons.wikimedia.org/wiki/File:... diu quina imatge cal baixar.
- Pregunta a l'API de Commons l'autor, la llicència, les restriccions i les categories.
- Estats possibles:
  - «acceptada»: domini públic, CC0 o CC BY (amb autor), sense restriccions ni avisos. Es baixa.
  - «PER REVISAR»: no és clar (domini públic només als EUA, marca registrada, restriccions, CC BY sense autor,
    versions de CC adaptades a un país...). No es baixa: la decideix el revisor visual.
  - «REBUTJADA»: CC BY-SA, NC, ND, GFDL o sense llicència. No es baixa.
  - «error»: no s'ha pogut consultar o baixar. Es torna a provar a la propera execució.
- Desa les imatges a videos/NNN/arxiu/ i escriu arxiu/fonts.json (registre) i arxiu/llicencies.md (resum i crèdits).
- No torna a baixar una imatge ja acceptada si la font no ha canviat, tret que es faci servir --recomprovar.
- Si una fila desapareix d'imatges.md, n'esborra la imatge i el registre.

Ús: python3 -I baixar_imatges.py [--recomprovar] videos/001-novum-organum
Només fa servir la biblioteca estàndard de Python (3.10 o més nou).
"""
import html
import json
import re
import socket
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://commons.wikimedia.org/w/api.php"
AGENT = "NovumOrganumBot/1.0 (canal educatiu; https://www.youtube.com/@NovumOrganum-Education)"
ORIGENS_FITXERS = ("https://upload.wikimedia.org/", "https://thumb.wikimedia.org/")  # Commons serveix les miniatures des de thumb.
ORIGEN_PAGINES = "https://commons.wikimedia.org/"
LIMIT = 40 * 1024 * 1024          # GitHub no accepta fitxers de més de 100 MB; aquí en volem molt menys
AMPLADA_MAX = 3840                # més ample que això, es baixa la miniatura
AMPLADA_MINIATURA = 1920          # mida estàndard de miniatura de Wikimedia
ALCADA_MAX = 6000
ID = re.compile(r"^I\d+[a-z]?$")
# Enllaç a la pàgina d'un fitxer de Commons (també mòbil i espais de noms traduïts).
ENLLAC = re.compile(r"https?://commons(?:\.m)?\.wikimedia\.org/wiki/((?:File|Fitxer|Archivo|Fichier|Datei):[^\s|<>]+)")
# Categories que demanen una persona: domini públic només als EUA, marques, drets personals, esborrats.
# (PD-US-expired no hi és: la porten moltes obres antigues que són de domini públic a tot arreu.)
AVISOS_CATEGORIA = ("not-pd-in", "pd-us-only", "pd-us-no notice", "pd-us-not renewed", "pd-us-unpublished", "pd-1996",
                    "trademark", "personality rights", "copyright violation", "deletion request", "uraa")


def text_net(valor) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", str(valor or ""))).split())


def net_md(s) -> str:
    """Text de Commons sense res que el Markdown pugui interpretar com a enllaç, etiqueta o taula."""
    s = " ".join(str(s or "").split())
    for ch in "[]<>|`":
        s = s.replace(ch, " ")
    return " ".join(s.split())


def classificar(llic: str, autor: str, restriccions: str, categories: list[str], credit: str = "") -> str:
    n = llic.strip().lower()
    if not n:
        return "REBUTJADA: sense llicència"
    if any(x in n for x in ("-sa", " sa ", "share", "-nc", " nc", "noncommercial", "-nd", " nd", "noderiv", "gfdl",
                             "fair use", "all rights")):
        return f"REBUTJADA: {llic}"
    pd = n.startswith("public domain") or n.startswith("pd") or n.startswith("cc0") or n.startswith("cc-zero")
    by = re.fullmatch(r"cc[ -]by(?: \d(?:\.\d)?)?", n) is not None
    if not (pd or by):
        return f"PER REVISAR: llicència no reconeguda ({llic})"
    if restriccions:
        return f"PER REVISAR: restriccions ({restriccions})"
    avis = [c for c in categories if any(a in c.lower() for a in AVISOS_CATEGORIA)]
    if avis:
        return f"PER REVISAR: categories {', '.join(avis[:3])}"
    desconegut = autor.lower().startswith("unknown") or autor.lower() in ("", "anonymous", "anònim", "desconocido")
    if by and desconegut and not credit:
        return "PER REVISAR: CC BY sense autor ni crèdit (cal citar-lo)"
    return "acceptada"


def files_de_la_taula(md: str):
    """Retorna (identificador, títol) per a cada fila amb enllaç a Commons, i avisos de les que no es poden llegir."""
    vistos, files, avisos = set(), [], []
    for linia in md.splitlines():
        if not linia.startswith("|"):
            continue
        cel = [c.strip() for c in linia.strip().strip("|").split("|")]
        if not cel or not ID.match(cel[0]):
            continue
        m = ENLLAC.search(linia)
        if not m:
            if "wikimedia.org" in linia:
                avisos.append(f"{cel[0]}: enllaç a Wikimedia que no és la pàgina d'un fitxer de Commons")
            continue
        titol = re.split(r"[#?]", m.group(1))[0]
        while titol.endswith(")") and titol.count("(") < titol.count(")"):
            titol = titol[:-1]  # enllaç Markdown: [text](url)
        titol = "File:" + urllib.parse.unquote(titol.split(":", 1)[1]).replace("_", " ").strip()
        if cel[0] in vistos:
            avisos.append(f"{cel[0]}: identificador repetit, només es fa servir la primera fila")
            continue
        vistos.add(cel[0])
        files.append((cel[0], titol))
    return files, avisos


class SenseRedireccions(urllib.request.HTTPRedirectHandler):
    """Només segueix redireccions cap als orígens permesos."""
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not (newurl.startswith(ORIGENS_FITXERS) or newurl.startswith(API + "?")):
            raise urllib.error.HTTPError(newurl, code, "redirecció no permesa", headers, fp)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


OBRIDOR = urllib.request.build_opener(SenseRedireccions)


def demanar(url: str, intents: int = 5) -> bytes:
    if not (url.startswith(ORIGENS_FITXERS) or url.startswith(API + "?")):
        raise ValueError(f"origen no permès: {url[:80]}")
    espera = 5
    for i in range(intents):
        req = urllib.request.Request(url, headers={"User-Agent": AGENT})
        try:
            with OBRIDOR.open(req, timeout=60) as r:
                dades = r.read(LIMIT + 1)
            if len(dades) > LIMIT:
                raise ValueError("fitxer massa gran")
            return dades
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 504) or i == intents - 1:
                raise
            ra = e.headers.get("Retry-After", "") if e.headers else ""
            time.sleep(min(int(ra), 120) if ra.isdigit() else espera)
        except (urllib.error.URLError, TimeoutError, socket.timeout, ConnectionError):
            if i == intents - 1:
                raise
            time.sleep(espera)
        espera *= 2


def info(titol: str, amplada: int | None = None) -> dict:
    p = {"action": "query", "titles": titol, "prop": "imageinfo|categories", "format": "json", "redirects": 1,
         "iiprop": "url|size|mime|extmetadata", "cllimit": "max"}
    if amplada:
        p["iiurlwidth"] = amplada
    pagines = json.loads(demanar(f"{API}?{urllib.parse.urlencode(p)}"))["query"]["pages"]
    pagina = next(iter(pagines.values()))
    if "imageinfo" not in pagina:
        raise ValueError("no existeix a Commons")
    ii = pagina["imageinfo"][0]
    ii["_categories"] = [c.get("title", "").removeprefix("Category:") for c in pagina.get("categories", [])]
    return ii


def tractar(ident: str, titol: str, arxiu: Path) -> dict:
    ii = info(titol)
    if not str(ii.get("descriptionurl", "")).startswith(ORIGEN_PAGINES):
        return {"titol": titol, "estat": "error: pàgina fora de Commons"}
    meta = ii.get("extmetadata", {})
    v = lambda k: text_net(meta.get(k, {}).get("value", ""))
    fitxa = {"titol": titol, "pagina": ii["descriptionurl"], "llicencia": v("LicenseShortName"),
             "url_llicencia": re.sub(r"^http://", "https://", v("LicenseUrl"))
                              if re.match(r"https?://creativecommons\.org/", v("LicenseUrl")) else "", "autor": v("Artist"), "credit": v("Credit")[:300],
             "restriccions": v("Restrictions"), "mida_original": f"{ii.get('width')}×{ii.get('height')}"}
    fitxa["estat"] = classificar(fitxa["llicencia"], fitxa["autor"], fitxa["restriccions"], ii["_categories"],
                                 fitxa["credit"])
    if fitxa["estat"] != "acceptada":
        return fitxa
    gran = ii.get("width", 0) > AMPLADA_MAX or ii.get("height", 0) > ALCADA_MAX or ii.get("size", 0) > LIMIT
    if gran or ii.get("mime") not in ("image/jpeg", "image/png"):
        amplada = AMPLADA_MINIATURA
        if ii.get("height", 0) > ALCADA_MAX and ii.get("width"):
            amplada = min(amplada, max(500, ii["width"] * ALCADA_MAX // ii["height"]))
        url = info(titol, amplada).get("thumburl", "")
    else:
        url = ii.get("url", "")
    dades = demanar(url)
    es_png = dades[:8] == b"\x89PNG\r\n\x1a\n"
    if not (es_png or dades[:3] == b"\xff\xd8\xff"):
        return {**fitxa, "estat": "PER REVISAR: format no suportat (no és JPEG ni PNG)"}
    nom = ident + (".png" if es_png else ".jpg")
    for vell in arxiu.glob(f"{ident}.*"):
        vell.unlink()
    (arxiu / nom).write_bytes(dades)
    return {**fitxa, "fitxer": nom}


def sense_enllacos(*camins: Path) -> None:
    base = Path("videos").resolve()
    for p in camins:
        if p.is_symlink() or (p.exists() and base not in p.resolve().parents):
            raise SystemExit(f"Camí no permès (enllaç simbòlic o fora de videos/): {p}")


def processar(carpeta: Path, recomprovar: bool) -> int:
    md, arxiu = carpeta / "imatges.md", carpeta / "arxiu"
    registre_json = arxiu / "fonts.json"
    sense_enllacos(carpeta, md, arxiu, registre_json, arxiu / "llicencies.md")
    if not md.is_file():
        return 0
    files, avisos = files_de_la_taula(md.read_text(encoding="utf-8"))
    if not files and not arxiu.exists():
        return 0
    arxiu.mkdir(exist_ok=True)
    registre = json.loads(registre_json.read_text(encoding="utf-8")) if registre_json.is_file() else {}
    registre = {k: v for k, v in registre.items()
                if ID.match(k) and isinstance(v, dict) and re.fullmatch(rf"{re.escape(k)}\.(jpg|png)", v.get("fitxer", k + ".jpg"))}
    errors = 0
    try:
        actuals = {i for i, _ in files}
        for ident in [i for i in registre if i not in actuals]:  # files esborrades d'imatges.md
            registre.pop(ident)
            for vell in arxiu.glob(f"{ident}.*"):
                vell.unlink()
        for ident, titol in files:
            anterior = registre.get(ident, {})
            ja_hi_es = anterior.get("fitxer") and (arxiu / anterior["fitxer"]).is_file()
            if not recomprovar and anterior.get("titol") == titol and (ja_hi_es or anterior.get("estat", "").startswith(("REBUTJADA", "PER REVISAR"))):
                continue
            try:
                fitxa = tractar(ident, titol, arxiu)
            except Exception as e:  # noqa: BLE001 — l'error queda al registre i es torna a provar
                fitxa = {"titol": titol, "estat": f"error: {str(e)[:150]}"}
            if fitxa["estat"].startswith("error") and anterior.get("estat") == "acceptada" and ja_hi_es:
                errors += 1  # error passatger: es conserva la imatge que ja estava acceptada
                registre[ident] = {**anterior, "avis": fitxa["estat"]}
                time.sleep(1)
                continue
            if fitxa.get("estat") != "acceptada":
                for vell in arxiu.glob(f"{ident}.*"):
                    vell.unlink()
                fitxa.pop("fitxer", None)
            if fitxa["estat"].startswith("error"):
                errors += 1
            registre[ident] = fitxa
            time.sleep(1)
    finally:
        registre_json.write_text(json.dumps(registre, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        escriure_resum(arxiu, registre, avisos)
    return errors


def escriure_resum(arxiu: Path, registre: dict, avisos: list[str]) -> None:
    def clau(i):
        m = re.match(r"I(\d+)(.*)", i)
        return (int(m.group(1)), m.group(2)) if m else (9999, i)
    ordre = sorted(registre, key=clau)
    l = ["# Imatges baixades de Wikimedia Commons", "",
         "Fitxer generat pel flux «Baixar les imatges d'un vídeo». No l'editis a mà: canvia `imatges.md`.",
         "Accepta només domini públic, CC0 i CC BY sense avisos. «PER REVISAR» i «REBUTJADA» no es baixen.",
         "El `revisor-visual` ho revisa tot igualment.", "",
         "| # | Estat | Fitxer | Autor | Llicència | Pàgina |", "| --- | --- | --- | --- | --- | --- |"]
    for i in ordre:
        f = registre[i]
        l.append(f"| {i} | {net_md(f.get('estat'))} | {net_md(f.get('fitxer'))} | {net_md(f.get('autor'))[:120]} | "
                 f"{net_md(f.get('llicencia'))} | {net_md(f.get('pagina'))} |")
    if avisos:
        l += ["", "## Avisos", ""] + [f"- {net_md(a)}" for a in avisos]
    l += ["", "## Crèdits per a la descripció", ""]
    for i in ordre:
        f = registre[i]
        if f.get("estat") != "acceptada":
            continue
        llic = net_md(f.get("llicencia"))
        url = net_md(f.get("url_llicencia")) if "by" in llic.lower() else ""
        autor = net_md(f.get("autor")) or net_md(f.get("credit")) or "Autor desconegut"
        l.append(f"- {net_md(f['titol'].removeprefix('File:'))}. {autor}. {llic}{' ' + url if url else ''}. Wikimedia Commons.")
    (arxiu / "llicencies.md").write_text("\n".join(l) + "\n", encoding="utf-8")


if __name__ == "__main__":
    args = sys.argv[1:]
    recomprovar = "--recomprovar" in args
    total = 0
    for c in (a for a in args if a != "--recomprovar"):
        p = Path(c)
        if not re.fullmatch(r"videos/\d{3}-[a-z0-9-]+", p.as_posix()):
            print(f"Carpeta ignorada (nom no vàlid): {c}")
            continue
        total += processar(p, recomprovar)
    print(f"Fet. Errors: {total}")
    sys.exit(1 if total else 0)
