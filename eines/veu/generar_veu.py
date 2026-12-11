#!/usr/bin/env python3
"""Genera la narració d'un vídeo amb ElevenLabs, bloc a bloc i idioma a idioma.

Llegeix videos/<video>/guio-<idioma>.md, extreu el text de cada bloc "Narració"
i el converteix en àudio amb la veu i el model de eines/veu/config.json.

La clau de l'API només es llegeix de la variable d'entorn ELEVENLABS_API_KEY
(a GitHub, un secret del repositori). Mai s'escriu enlloc.

Ús:
  python3 eines/veu/generar_veu.py 001-novum-organum --idiomes ca,es,en
  python3 eines/veu/generar_veu.py 001-novum-organum --prova   (només compta caràcters)
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ARREL = Path(__file__).resolve().parents[2]
CONFIG = Path(__file__).resolve().parent / "config.json"
API = "https://api.elevenlabs.io/v1/text-to-speech/{voice_id}?output_format={format}"


def llegir_config():
    with open(CONFIG, encoding="utf-8") as f:
        return json.load(f)


def extreure_blocs(guio: Path):
    """Torna una llista de (número, títol, text de narració)."""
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
        narracio = netejar(n.group(1))
        if narracio:
            blocs.append((numero, titol, narracio))
    return blocs


def netejar(text: str) -> str:
    """Treu el format Markdown i les marques de font, i uneix les línies de cada paràgraf."""
    # Marques de font: soles ([F4]), combinades ([F1, F3]) i amb interval ([F2-F5] o [F2–F5]).
    text = re.sub(r"\s*\[F\d+(?:\s*[,–-]\s*F?\d+)*\]", "", text)
    if re.search(r"\[F\d", text):
        raise SystemExit("Queda alguna marca de font [F...] que la veu llegiria en veu alta. Revisa el guió.")
    text = text.replace("*", "")
    paragrafs = [" ".join(p.split()) for p in re.split(r"\n\s*\n", text)]
    return "\n\n".join(p for p in paragrafs if p)


def nom_fitxer(numero: int, titol: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", titol.lower()).strip("-")[:40]
    return f"{numero:02d}-{slug or 'bloc'}.mp3"


def generar(text, idioma, cfg, clau):
    url = API.format(voice_id=cfg["veus"][idioma], format=cfg["format_sortida"])
    cos = {
        "text": text,
        "model_id": cfg["model"],
        "language_code": idioma,
        "voice_settings": cfg.get("parametres_veu", {}),
    }
    peticio = urllib.request.Request(
        url,
        data=json.dumps(cos).encode("utf-8"),
        headers={"xi-api-key": clau, "Content-Type": "application/json", "Accept": "audio/mpeg"},
        method="POST",
    )
    for intent in range(3):
        try:
            with urllib.request.urlopen(peticio, timeout=300) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            detall = e.read().decode("utf-8", "replace")[:300]
            if e.code in (429, 500, 502, 503) and intent < 2:
                time.sleep(10 * (intent + 1))
                continue
            sys.exit(f"Error {e.code} d'ElevenLabs: {detall}")
    sys.exit("ElevenLabs no ha respost després de tres intents.")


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
    ap.add_argument("--sortida", default="sortida/veu", help="Carpeta on es desen els àudios")
    args = ap.parse_args()

    cfg = llegir_config()
    carpeta = ARREL / "videos" / args.video
    if not carpeta.is_dir():
        sys.exit(f"No existeix la carpeta {carpeta}")

    idiomes = [i.strip() for i in args.idiomes.split(",") if i.strip()]
    nomes = {int(b) for b in args.blocs.split(",") if b.strip()}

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
        caracters = sum(len(b[2]) for b in blocs)
        total += caracters
        feina.append((idioma, blocs))
        print(f"{idioma}: {len(blocs)} blocs, {caracters} caràcters")

    print(f"Total: {total} caràcters (aprox. {total} crèdits)")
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
        for numero, titol, text in blocs:
            f = desti / nom_fitxer(numero, titol)
            print(f"  {idioma} · bloc {numero}: {titol}")
            f.write_bytes(generar(text, idioma, cfg, clau))
            fitxers.append(f)
        if not nomes:
            unir(fitxers, desti.parent / f"{args.video}-{idioma}.mp3")
    print("Fet.")


if __name__ == "__main__":
    main()
