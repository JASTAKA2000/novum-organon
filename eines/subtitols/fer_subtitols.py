#!/usr/bin/env python3
"""Fa els subtítols (.srt) d'un vídeo a partir del guió i de l'àudio de cada bloc.

El text és exactament el del guió (no cal reconeixement de veu). Els temps surten dels fitxers
*.alineacio.json que desa generar_veu.py (temps de cada caràcter, exactes). Si no n'hi ha (veus generades
abans del 14-12-2026), es fan servir els silencis de la veu i la llargada de cada frase, que és aproximat. Els subtítols propis ajuden YouTube i Google a entendre de què parla el vídeo (vegeu
descobribilitat.md) i fan el vídeo accessible.

Ús:
  python3 eines/subtitols/fer_subtitols.py --guio videos/001-novum-organum/guio-ca.md \
      --audio carpeta-amb-01-...mp3 --inicis inicis.json --sortida 001-ca.srt

inicis.json: {"1": 6.0, "2": 48.2, ...} segon real del vídeo on comença la veu de cada bloc (el muntatge el desa;
  amb obertura en fred, el bloc 1 comença a 0 i la intro va després).
Necessita ffmpeg i ffprobe.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "veu"))
from generar_veu import extreure_blocs, nom_fitxer  # noqa: E402

MAX_LINIA = 42      # caràcters per línia (recomanació habitual de subtítols)
MAX_LINIES = 2


def durada(f: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def silencis(f: Path):
    """Torna el punt mig de cada silenci de la veu, en segons."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(f), "-af", "silencedetect=n=-38dB:d=0.22", "-f", "null", "-"],
                       capture_output=True, text=True)
    punts, inici = [], None
    for tipus, valor in re.findall(r"silence_(start|end): (-?[\d.]+)", r.stderr):
        if tipus == "start":
            inici = max(0.0, float(valor))
        elif inici is not None:
            punts.append((inici + float(valor)) / 2); inici = None
    return punts


def trossos_de(text: str):
    """Divideix el text en peces que caben en un subtítol (frases; i les frases llargues, per comes)."""
    text = " ".join(text.split())
    # Talla a final de frase seguit de majúscula. Límit conegut: una abreviatura seguida de majúscula també talla.
    frases = [f.strip() for f in re.split(r"(?<=[.!?…»])\s+(?=[«A-ZÀ-ÚÇ¿¡\"])", text) if f.strip()]
    peces = []
    for f in frases:
        while len(f) > MAX_LINIA * MAX_LINIES:
            tall = max((m.end() for m in re.finditer(r"[,;:] ", f[:MAX_LINIA * MAX_LINIES])), default=0)
            if tall < 20:
                tall = f.rfind(" ", 0, MAX_LINIA * MAX_LINIES) + 1
            if tall <= 0:
                tall = MAX_LINIA * MAX_LINIES
            peces.append(f[:tall].strip()); f = f[tall:].strip()
        peces.append(f)
    return peces


def en_linies(text: str) -> str:
    if len(text) <= MAX_LINIA:
        return text
    espais = [i for i, c in enumerate(text) if c == " "]
    if not espais:
        return text
    bons = [e for e in espais if e <= MAX_LINIA and len(text) - e - 1 <= MAX_LINIA]
    mig = len(text) // 2
    i = min(bons or espais, key=lambda e: abs(e - mig))
    return text[:i] + "\n" + text[i + 1:]


def alinear(pes, ini, fi, pauses):
    """Tria un silenci per a cada canvi de frase, en ordre, perquè cada subtítol duri el més a prop possible del
    que li toca per la llargada del text (programació dinàmica sobre durades, no sobre posicions acumulades,
    perquè un error en una frase no arrossegui les següents)."""
    n = len(pes) - 1
    if n == 0:
        return []
    punts = [ini] + pauses + [fi]
    m = len(punts)
    ritme = (fi - ini) / sum(pes)
    INF = float("inf")
    # cost[k][j]: millor cost amb k subtítols acabats i l'últim acabant al punt j
    cost = [[INF] * m for _ in range(n + 2)]
    ve = [[-1] * m for _ in range(n + 2)]
    cost[0][0] = 0.0
    for k in range(1, n + 2):
        esperat = pes[k - 1] * ritme
        for j in range(1, m):
            if k <= n and j == m - 1:
                continue          # només l'últim subtítol pot acabar al final
            if k == n + 1 and j != m - 1:
                continue
            for a in range(0, j):
                if cost[k - 1][a] == INF:
                    continue
                d = punts[j] - punts[a]
                e = (d - esperat) / esperat
                c_ = cost[k - 1][a] + e * e + (10.0 if d < 0.9 else 0.0)
                if c_ < cost[k][j]:
                    cost[k][j], ve[k][j] = c_, a
    if cost[n + 1][m - 1] == INF:
        return [ini + (fi - ini) * sum(pes[:k + 1]) / sum(pes) for k in range(n)]
    sortida, k, j = [], n + 1, m - 1
    while k > 1:
        j = ve[k][j]; sortida.append(punts[j]); k -= 1
    return sortida[::-1]


def per_caracters(peces, al):
    """Temps de cada subtítol a partir dels temps de cada caràcter que dona ElevenLabs."""
    # Es treballa sense espais per no dependre de salts de línia ni d'espais dobles.
    idx = [k for k, ch in enumerate(al["caracters"]) if not ch.isspace()]
    text = "".join(al["caracters"][k] for k in idx)
    inicis = [al["inicis"][k] for k in idx]
    finals = [al["finals"][k] for k in idx]
    pos, sortida = 0, []
    for p in peces:
        q = "".join(p.split())
        i = text.find(q, pos)
        if i < 0:
            print(f"  Avís: no trobo «{p[:40]}» a l'alineació; el temps és aproximat", file=sys.stderr)
            i = pos
        i = min(i, len(text) - 1)
        j = min(len(text), i + len(q)) - 1
        sortida.append([p, inicis[i], finals[j]])
        pos = j + 1
    for a, b in zip(sortida, sortida[1:]):   # cada subtítol dura fins que comença el següent, si la pausa és curta
        if b[1] - a[2] < 0.6:
            a[2] = b[1]
    return [tuple(x) for x in sortida]


def temps(s: float) -> str:
    ms = int(round(s * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--guio", required=True, type=Path)
    a.add_argument("--audio", required=True, type=Path, help="carpeta amb un mp3 per bloc (sortida de generar_veu)")
    a.add_argument("--inicis", required=True, type=Path)
    a.add_argument("--sortida", required=True, type=Path)
    a.add_argument("--tempos", type=Path, help="JSON opcional {bloc: factor}: si el muntatge ha accelerat la veu d'un "
                   "bloc (atempo), els temps es divideixen pel factor")
    args = a.parse_args()

    inicis = {int(k): v for k, v in json.loads(args.inicis.read_text(encoding="utf-8")).items()}
    tempos = {int(k): v for k, v in json.loads(args.tempos.read_text(encoding="utf-8")).items()} if args.tempos else {}
    sortida, n = [], 0
    for numero, titol, parts in extreure_blocs(args.guio):
        f = args.audio / nom_fitxer(numero, titol)
        if not f.exists():
            sys.exit(f"Falta l'àudio del bloc {numero}: {f}")
        if numero not in inicis:
            sys.exit(f"Falta l'inici del bloc {numero} a {args.inicis}")
        mapa = f.with_suffix(".json")
        # Cada fragment (narrador o personatge) té els seus temps si el bloc en té mapa; si no, tot el bloc és un.
        if mapa.exists():
            segments = [(s["inici"], s["final"], s["text"], args.audio / s["fitxer"]) for s in json.loads(mapa.read_text(encoding="utf-8"))]
        else:
            segments = [(0.0, durada(f), "\n\n".join(t for _, t in parts), f)]
        pauses = None
        for ini, fi, text, fitxer in segments:
            peces = trossos_de(text)
            al = Path(fitxer).with_suffix(".alineacio.json")
            if al.exists() and json.loads(al.read_text(encoding="utf-8")).get("caracters"):          # temps exactes de cada caràcter (generar_veu amb with-timestamps)
                for p, t0, t1 in per_caracters(peces, json.loads(al.read_text(encoding="utf-8"))):
                    n += 1
                    k = tempos.get(numero, 1.0)
                    sortida.append(f"{n}\n{temps(inicis[numero] + (ini + t0) / k)} --> {temps(inicis[numero] + (ini + t1) / k)}\n{en_linies(p)}\n")
                continue
            if pauses is None:
                pauses = silencis(f)
            pes = [len(re.sub(r"\d", "xxxx", p)) + 6 for p in peces]   # els números es diuen amb més síl·labes; cada frase acaba amb pausa
            limits = [ini] + alinear(pes, ini, fi, [x for x in pauses if ini + 0.4 < x < fi - 0.4]) + [fi]
            for p, t0, t1 in zip(peces, limits, limits[1:]):
                n += 1
                base = inicis[numero]
                k = tempos.get(numero, 1.0)
                sortida.append(f"{n}\n{temps(base + t0 / k)} --> {temps(base + t1 / k)}\n{en_linies(p)}\n")
    args.sortida.write_text("\n".join(sortida), encoding="utf-8")
    print(f"{args.sortida}: {n} subtítols")


if __name__ == "__main__":
    main()
