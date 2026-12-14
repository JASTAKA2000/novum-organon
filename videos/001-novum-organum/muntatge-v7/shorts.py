"""Quatre Shorts del vídeo 001 (1080×1920), fets a partir dels blocs renderitzats.

La imatge 16:9 va al mig; a dalt, el títol curt en anglès (fidel a les fonts, regla 8); a baix, espai lliure per a la
interfície de YouTube. Tres pistes d'àudio (ca, es, en), tallades a les mateixes frases de cada idioma.
"""
import subprocess, sys, os
import cairocffi as cairo
import numpy as np
from comu import INK, PAPER, BLUE, ORANGE, CREAM, text, retol

SW, SH = 1080, 1920
R = "/home/claude/v002/r"
OUT = "/home/claude/v002/shorts"

def capa(titol, nom):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, SW, SH); ctx = cairo.Context(s)
    rng = np.random.default_rng(3)
    ctx.set_source_rgb(*PAPER); ctx.paint()
    ctx.rectangle(0, 560, SW, 608); ctx.set_operator(cairo.OPERATOR_CLEAR); ctx.fill(); ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.rectangle(0, 560, SW, 608); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    text(ctx, "NOVUM ORGANUM", SW / 2, 150, 44, INK)
    for i, l in enumerate(titol):
        text(ctx, l, SW / 2, 300 + i * 105, 88, (BLUE, ORANGE)[i], contorn=INK)
    retol(ctx, "Full video on the channel", SW / 2, 1300, 1, 40, BLUE)
    s.write_to_png(nom)



# (nom, bloc, títol en pantalla): cada Short és un bloc sencer del vídeo, amb la mateixa barreja d'àudio.
SHORTS = [
    ("1-idols", 7, ["Bacon's four", "idols of the mind"]),
    ("2-causes", 4, ["Aristotle:", "explaining is giving causes"]),
    ("3-tradicions", 9, ["Kuhn: two traditions", "in 17th-century science"]),
    ("4-vaixell", 1, ["The ship on", "Bacon's title page"]),
]


def fer(nom, bloc, titol):
    import json, temps
    os.makedirs(OUT, exist_ok=True)
    png = f"/tmp/short-{nom}.png"; capa(titol, png)
    ini = json.load(open(f"{R}/inicis-blocs.json"))[str(bloc)]
    D = temps.durada_bloc(bloc)
    args = ["ffmpeg", "-loglevel", "error", "-y", "-i", f"{R}/b{bloc:02d}.mp4", "-i", png]
    for l in ("ca", "es", "en"):
        args += ["-ss", str(ini), "-t", str(D), "-i", f"{R}/audio-{l}.wav"]
    fc = (f"[0:v]scale=1080:608,trim=0:{D},setpts=PTS-STARTPTS[v];"
          f"color=c=0xF1E9D6:s=1080x1920:d={D}[bg];[bg][v]overlay=0:560[b];[b][1:v]overlay=0:0,format=yuv420p[o]")
    for k in range(3):
        fc += f";[{k + 2}:a]afade=t=in:d=0.3,afade=t=out:st={D - 0.6:.2f}:d=0.6[a{k}]"
    args += ["-filter_complex", fc, "-map", "[o]"] + sum([["-map", f"[a{k}]"] for k in range(3)], [])
    args += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-r", "30", "-c:a", "aac", "-b:a", "192k",
             "-metadata:s:a:0", "language=cat", "-metadata:s:a:1", "language=spa", "-metadata:s:a:2", "language=eng",
             "-t", str(D), f"{OUT}/Short 001-{nom}.mp4"]
    subprocess.run(args, check=True)
    for k, l in enumerate(("ca", "es", "en")):
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{OUT}/Short 001-{nom}.mp4", "-map", f"0:a:{k}",
                        "-c", "copy", f"{OUT}/Short 001-{nom} audio {l}.m4a"], check=True)
    print(nom, round(D, 1))


if __name__ == "__main__":
    for s in SHORTS:
        if len(sys.argv) == 1 or s[0] in sys.argv[1:]:
            fer(*s)
