#!/usr/bin/env python3
"""Genera la narració d'un vídeo amb ElevenLabs, bloc a bloc i idioma a idioma.

Llegeix videos/<video>/guio-<idioma>.md, extreu el text de cada bloc "Narració"
i el converteix en àudio amb la veu i el model de eines/veu/config.json.

Personatges: una línia de la narració que comença amb «> **Nom:**» la diu la veu pròpia del personatge, en els
tres idiomes. La veu surt de config.json → personatges (si ja ha sortit en altres vídeos) o del tipus que li dona
la capçalera del guió català («Veus dels personatges: Nom = home-gran»), resolt amb config.json → arquetips. La resta la diu el narrador. Per a cada bloc es
desa també NN-...json amb on comença i acaba cada fragment i qui el diu (per al muntatge i les boques).

La clau de l'API només es llegeix de la variable d'entorn ELEVENLABS_API_KEY
(a GitHub, un secret del repositori). Mai s'escriu enlloc.

Ús:
  python3 eines/veu/generar_veu.py 001-novum-organum --idiomes ca,es,en
  python3 eines/veu/generar_veu.py 001-novum-organum --prova   (només compta caràcters)
"""

import argparse
import base64
import http.client
import json
import os
import re
import shutil
import subprocess
import sys
import time
import unicodedata
import urllib.error
import urllib.request
from pathlib import Path

ARREL = Path(__file__).resolve().parents[2]
CONFIG = Path(__file__).resolve().parent / "config.json"
API = "https://api.elevenlabs.io/v1/text-to-speech/{voice_id}/with-timestamps?output_format={format}"


def llegir_config():
    with open(CONFIG, encoding="utf-8") as f:
        return json.load(f)


# «> **Francis Bacon:** text» o «> **Francis Bacon**: text» (el text pot continuar a les línies «>» següents).
PERSONATGE = re.compile(r"^>\s*\*\*([^*:]+?)(?::\*\*|\*\*\s*:)\s*(.*)$")


def clau_personatge(nom: str) -> str:
    nom = unicodedata.normalize("NFKD", nom).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", nom.strip().lower()).strip("-")


def fragments(narracio: str):
    """Divideix la narració en [(qui, text)]: qui és None (narrador) o la clau del personatge."""
    sortida, actual, cita = [], [], None
    for linia in narracio.split("\n"):
        neta = linia.strip()
        m = PERSONATGE.match(neta)
        if m:
            if cita:
                sortida.append(cita)
            if actual:
                sortida.append((None, "\n".join(actual)))
                actual = []
            cita = (clau_personatge(m.group(1)), m.group(2).strip())
        elif neta.startswith("> **"):
            sys.exit(f"Línia de personatge amb un format que no entenc: {neta[:60]}\n"
                     "Ha de ser: > **Nom:** «text»")
        elif cita and neta.startswith(">"):
            cita = (cita[0], (cita[1] + " " + neta.lstrip("> ").strip()).strip())   # la cita continua
        else:
            if cita:
                sortida.append(cita)
                cita = None
            actual.append(linia)
    if cita:
        sortida.append(cita)
    if actual:
        sortida.append((None, "\n".join(actual)))
    return [(qui, netejar(t)) for qui, t in sortida if netejar(t)]


def extreure_blocs(guio: Path):
    """Torna una llista de (número, títol, [(qui, text)])."""
    text = guio.read_text(encoding="utf-8")
    blocs = []
    patro = re.compile(
        r"^## (\d+)\. (.*?)(?: \(\d+:\d+\))?\s*$\n(.*?)(?=^## \d+\. |\Z)",
        re.M | re.S,
    )
    for m in patro.finditer(text):
        numero, titol, cos = int(m.group(1)), m.group(2).strip(), m.group(3)
        n = re.search(r"\*\*Narraci[óo]n?\*\*\s*\n(.*?)\n\s*\*\*(?:Imatge|Imagen|Image)", cos, re.S)
        if not n:
            n = re.search(r"\*\*Narration\*\*\s*\n(.*?)\n\s*\*\*(?:Imatge|Imagen|Image)", cos, re.S)
        if not n:
            continue
        trossos = fragments(n.group(1))
        if trossos:
            blocs.append((numero, titol, trossos))
    return blocs


def netejar(text: str) -> str:
    """Treu el format Markdown i les marques de font, i uneix les línies de cada paràgraf."""
    # Marques de font: soles ([F4]), combinades ([F1, F3]) i amb interval ([F2-F5] o [F2–F5]).
    text = re.sub(r"\s*\[F\d+(?:\s*[,–-]\s*F?\d+)*\]", "", text)
    if re.search(r"\[F\d", text):
        raise SystemExit("Queda alguna marca de font [F...] que la veu llegiria en veu alta. Revisa el guió.")
    text = re.sub(r"^\s*>\s?", "", text, flags=re.M).replace("*", "")
    paragrafs = [" ".join(p.split()) for p in re.split(r"\n\s*\n", text)]
    return "\n\n".join(p for p in paragrafs if p)


def nom_fitxer(numero: int, titol: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", titol.lower()).strip("-")[:40]
    return f"{numero:02d}-{slug or 'bloc'}.mp3"


REPARTIMENT = re.compile(r"^\W*veus dels personatges\W*:\W*(.+)$", re.M | re.I)


def repartiment(guio: Path) -> dict:
    """Llegeix «Veus dels personatges: Francis Bacon = home-gran; Galileu = home-mitja» de la capçalera del guió."""
    m = REPARTIMENT.search(guio.read_text(encoding="utf-8"))
    sortida = {}
    for parell in (m.group(1).split(";") if m else []):
        if "=" in parell:
            nom, tipus = parell.split("=", 1)
            sortida[clau_personatge(nom)] = clau_personatge(re.sub(r"\(.*", "", tipus))
    return sortida


def veu_de(qui, idioma, cfg, guio_tipus=None):
    """Torna (voice_id, paràmetres) del narrador o d'un personatge.

    Ordre: config.json → personatges (el personatge ja té veu fixada d'altres vídeos) → la capçalera del guió
    («Veus dels personatges: Nom = tipus») → arquetips de config.json.
    """
    if qui is None:
        return cfg["veus"][idioma], cfg.get("parametres_veu", {})
    parametres = cfg.get("parametres_personatges", cfg.get("parametres_veu", {}))
    p = cfg.get("personatges", {}).get(qui) or {}
    if not isinstance(p, dict):
        sys.exit(f"config.json → personatges → {qui}: ha de ser {{\"arquetip\": \"home-gran\"}} o {{\"veu\": \"...\"}}")
    if p.get("veu"):
        return p["veu"], p.get("parametres_veu", parametres)
    tipus = clau_personatge(p.get("arquetip", "")) or (guio_tipus or {}).get(qui)
    if not tipus:
        sys.exit(f"El personatge «{qui}» no té veu. Afegeix a la capçalera del guió català:\n"
                 f"Veus dels personatges: {qui} = home-gran (tipus: {', '.join(k for k in cfg.get('arquetips', {}) if not k.startswith('_'))})")
    valids = [k for k in cfg.get("arquetips", {}) if not k.startswith("_")]
    veu = cfg.get("arquetips", {}).get(tipus) if tipus in valids else None
    if not veu:
        sys.exit(f"El tipus de veu «{tipus}» del personatge «{qui}» no existeix. Tipus: {', '.join(valids)}")
    return veu, parametres


def saldo():
    """Escriu quants crèdits (caràcters) queden aquest mes. No genera res ni gasta crèdits."""
    clau = os.environ.get("ELEVENLABS_API_KEY")
    if not clau:
        sys.exit("Falta ELEVENLABS_API_KEY")
    peticio = urllib.request.Request("https://api.elevenlabs.io/v1/user/subscription", headers={"xi-api-key": clau})
    try:
        with urllib.request.urlopen(peticio, timeout=60) as r:
            d = json.loads(r.read())
    except urllib.error.HTTPError as e:
        if e.code == 401:
            sys.exit("ElevenLabs no deixa consultar el saldo amb aquesta clau: li falta el permís «User: Read».")
        sys.exit(f"Error {e.code} d'ElevenLabs en consultar el saldo")
    usats, limit = d.get("character_count", 0), d.get("character_limit", 0)
    reinici = d.get("next_character_count_reset_unix")
    data = time.strftime("%d-%m-%Y", time.gmtime(reinici)) if reinici else "desconeguda"
    print(f"Pla: {d.get('tier', '?')}")
    print(f"Crèdits gastats aquest període: {usats} de {limit}")
    print(f"Crèdits que queden: {limit - usats}")
    print(f"Es renoven el: {data}")
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(f"## Crèdits d'ElevenLabs\n\n- Pla: {d.get('tier', '?')}\n- Gastats: {usats} de {limit}\n"
                    f"- **Queden: {limit - usats}**\n- Es renoven el {data}\n")


def generar(text, idioma, cfg, clau, qui=None, tipus=None, alineacio=None):
    """Torna l'àudio. Si es dona `alineacio` (un Path), hi desa quan comença i acaba cada caràcter del text, per
    fer els subtítols exactes (eines/subtitols/). Fa servir el punt d'accés «with-timestamps» d'ElevenLabs."""
    voice_id, parametres = veu_de(qui, idioma, cfg, tipus)
    url = API.format(voice_id=voice_id, format=cfg["format_sortida"])
    if alineacio is not None:
        alineacio.unlink(missing_ok=True)       # que no quedi una alineació d'una generació anterior
    cos = {
        "text": text,
        "model_id": cfg["model"],
        "language_code": idioma,
        "voice_settings": parametres,
    }
    peticio = urllib.request.Request(
        url,
        data=json.dumps(cos).encode("utf-8"),
        headers={"xi-api-key": clau, "Content-Type": "application/json", "Accept": "application/json"},
        method="POST",
    )
    for intent in range(3):
        try:
            with urllib.request.urlopen(peticio, timeout=300) as r:
                cru = r.read()
            try:
                resposta = json.loads(cru)
                audio = base64.b64decode(resposta["audio_base64"])
            except (ValueError, KeyError, TypeError):
                sys.exit("Resposta inesperada d'ElevenLabs (no és el JSON amb l'àudio i els temps).")
            if alineacio is not None and resposta.get("alignment"):
                al = resposta["alignment"]
                alineacio.write_text(json.dumps({"text": text,
                                                  "caracters": al["characters"],
                                                  "inicis": al["character_start_times_seconds"],
                                                  "finals": al["character_end_times_seconds"]},
                                                 ensure_ascii=False) + "\n", encoding="utf-8")
            return audio
        except urllib.error.HTTPError as e:
            detall = e.read().decode("utf-8", "replace")[:300]
            if e.code in (429, 500, 502, 503) and intent < 2:
                time.sleep(10 * (intent + 1))
                continue
            sys.exit(f"Error {e.code} d'ElevenLabs: {detall}")
        except (urllib.error.URLError, TimeoutError, ConnectionError, http.client.IncompleteRead) as e:
            if intent < 2:
                time.sleep(10 * (intent + 1))
                continue
            sys.exit(f"No es pot connectar amb ElevenLabs: {e}")
    sys.exit("ElevenLabs no ha respost després de tres intents.")


def durada(f: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def unir(fitxers, desti: Path):
    if not shutil.which("ffmpeg"):
        print("  (ffmpeg no està instal·lat: no s'ha creat l'arxiu complet)")
        return
    llista = desti.with_suffix(".txt")
    llista.write_text("".join(f"file '{f.resolve()}'\n" for f in fitxers), encoding="utf-8")
    subprocess.run(
        ["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(llista), "-c", "copy", str(desti)],
        check=True,
    )
    llista.unlink()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video", help="Carpeta del vídeo dins de videos/, per exemple 001-novum-organum")
    ap.add_argument("--idiomes", default="ca,es,en", help="Idiomes separats per comes (per defecte: ca,es,en)")
    ap.add_argument("--blocs", default="", help="Només aquests blocs, per exemple 3,6 (per regenerar-ne alguns)")
    ap.add_argument("--prova", action="store_true", help="No crida ElevenLabs: només compta caràcters")
    ap.add_argument("--saldo", action="store_true", help="Només diu quants crèdits queden (no gasta res)")
    ap.add_argument("--sortida", default="sortida/veu", help="Carpeta on es desen els àudios")
    args = ap.parse_args()

    if args.saldo:
        saldo()
        return

    cfg = llegir_config()
    carpeta = ARREL / "videos" / args.video
    if not carpeta.is_dir():
        sys.exit(f"No existeix la carpeta {carpeta}")

    idiomes = [i.strip() for i in args.idiomes.split(",") if i.strip()]
    nomes = {int(b) for b in args.blocs.split(",") if b.strip()}

    tipus = repartiment(carpeta / "guio-ca.md") if (carpeta / "guio-ca.md").exists() else {}
    feina, total = [], 0
    for idioma in idiomes:
        if not cfg["veus"].get(idioma):
            sys.exit(f"Falta la veu per a '{idioma}' a eines/veu/config.json")
        guio = carpeta / f"guio-{idioma}.md"
        if not guio.exists():
            sys.exit(f"No existeix {guio}")
        blocs = [b for b in extreure_blocs(guio) if not nomes or b[0] in nomes]
        if not blocs:
            sys.exit(f"No he trobat cap bloc de narració a {guio}")
        for b in blocs:
            for qui, _ in b[2]:
                if qui is not None:
                    veu_de(qui, idioma, cfg, tipus)  # comprova ja a la prova que el personatge té veu
        caracters = sum(len(t) for b in blocs for _, t in b[2])
        if idioma == idiomes[0]:
            for b in blocs:  # dos personatges amb la mateixa veu al mateix bloc no es distingirien
                veus = {}
                for qui, _ in b[2]:
                    if qui:
                        veus.setdefault(veu_de(qui, idioma, cfg, tipus)[0], set()).add(qui)
                for noms in veus.values():
                    if len(noms) > 1:
                        print(f"  Avís (bloc {b[0]}): {', '.join(sorted(noms))} tenen la mateixa veu")
            for qui, t in tipus.items():
                fix = (cfg.get("personatges", {}).get(qui) or {})
                if not isinstance(fix, dict):
                    continue
                if fix.get("veu"):
                    print(f"  Avís: {qui} ja té una veu fixada a config.json; el tipus {t} del guió no s'aplica")
                elif fix.get("arquetip") and clau_personatge(fix["arquetip"]) != t:
                    print(f"  Avís: el guió dona a {qui} el tipus {t}, però ja té {fix['arquetip']} d'altres vídeos (mana aquest)")
        total += caracters
        feina.append((idioma, blocs))
        print(f"{idioma}: {len(blocs)} blocs, {caracters} caràcters")

    print(f"Total: {total} caràcters (aprox. {total} crèdits)")
    hi_ha_personatges = any(qui for _, blocs in feina for b in blocs for qui, _ in b[2])
    if hi_ha_personatges and not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
        sys.exit("Hi ha personatges: calen ffmpeg i ffprobe per unir els fragments i calcular-ne els temps.")
    limit = cfg.get("limit_caracters_per_execucio", 40000)
    if total > limit:
        sys.exit(f"Supera el límit de seguretat de {limit} caràcters per execució. No s'ha generat res.")
    if args.prova:
        return

    clau = os.environ.get("ELEVENLABS_API_KEY")
    if not clau:
        sys.exit("Falta la variable ELEVENLABS_API_KEY.")

    for idioma, blocs in feina:
        desti = ARREL / args.sortida / args.video / idioma
        desti.mkdir(parents=True, exist_ok=True)
        fitxers = []
        for numero, titol, trossos in blocs:
            f = desti / nom_fitxer(numero, titol)
            print(f"  {idioma} · bloc {numero}: {titol}")
            if len(trossos) == 1 and trossos[0][0] is None:
                shutil.rmtree(desti / f.stem, ignore_errors=True)
                f.with_suffix(".json").unlink(missing_ok=True)
                f.write_bytes(generar(trossos[0][1], idioma, cfg, clau, alineacio=f.with_suffix(".alineacio.json")))
            else:
                parts, mapa, t = [], [], 0.0
                carpeta_parts = desti / f.stem
                shutil.rmtree(carpeta_parts, ignore_errors=True)
                carpeta_parts.mkdir()
                for i, (qui, text) in enumerate(trossos, 1):
                    part = carpeta_parts / f"{i:02d}-{qui or 'narrador'}.mp3"
                    part.write_bytes(generar(text, idioma, cfg, clau, qui, tipus, alineacio=part.with_suffix(".alineacio.json")))
                    d = durada(part)
                    mapa.append({"qui": qui or "narrador", "inici": round(t, 3), "final": round(t + d, 3),
                                 "fitxer": f"{f.stem}/{part.name}", "text": text})
                    t += d
                    parts.append(part)
                unir(parts, f)
                desfas = abs(durada(f) - t)
                if desfas > 0.05:
                    print(f"    Avís: el bloc unit dura {desfas:.3f} s més o menys que la suma dels fragments")
                f.with_suffix(".json").write_text(json.dumps(mapa, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            fitxers.append(f)
        if not nomes:
            unir(fitxers, desti.parent / f"{args.video}-{idioma}.mp3")
    print("Fet.")


if __name__ == "__main__":
    main()
