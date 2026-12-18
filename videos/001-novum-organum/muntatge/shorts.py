"""Quatre Shorts del vídeo 001 (1080×1920), fets a partir dels blocs renderitzats.

La imatge 16:9 va al mig; a dalt, el títol curt en anglès (fidel a les fonts, regla 8); a baix, espai lliure per a la
interfície de YouTube. Tres pistes d'àudio (ca, es, en), tallades a les mateixes frases de cada idioma.
"""
import subprocess, sys, os
import cairocffi as cairo
import numpy as np
from comu import INK, PAPER, BLUE, ORANGE, CREAM, text, retol

SW, SH = 1080, 1920
VEU = "/home/claude/v001/veu/001-novum-organum"
R = "/home/claude/v001/r"
OUT = "/home/claude/v001/shorts"

# (nom, bloc, fitxer de veu, {idioma: (inici, final o None)}, títol en pantalla)
SHORTS = [
    ("1-idols", 4, "04-els-quatre-dols", {"ca": (0.0, None), "es": (0.0, None), "en": (0.0, None)},
     ["Bacon's four", "idols of the mind"]),
    ("2-taules", 5, "05-el-nou-instrument-anar-a-buscar-els-caso", {"ca": (13.5, 74.8), "es": (14.9, 79.7), "en": (15.3, 79.5)},
     ["Bacon's tables", "of heat"]),
    ("3-gallina", 8, "08-una-mort-experimental", {"ca": (6.2, None), "es": (6.7, None), "en": (6.6, None)},
     ["Bacon and the chicken:", "a story we can't confirm"]),
    ("4-vaixell", 1, "01-ganxo", {"ca": (0.0, None), "es": (0.0, None), "en": (0.0, None)},
     ["The ship on the", "title page (1620)"]),
]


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


def veu_de(idioma, bloc):
    import glob
    return glob.glob(f"{VEU}/{idioma}/{bloc:02d}-*.mp3")[0]


def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                capture_output=True, text=True).stdout)


def fer(nom, bloc, veu, talls, titol):
    os.makedirs(OUT, exist_ok=True)
    png = f"/tmp/short-{nom}.png"; capa(titol, png)
    longs = {}
    for l, (a, b) in talls.items():
        f = veu_de(l, bloc)
        b = b if b is not None else dur(f)
        longs[l] = b - a
    D = min(170.0, max(longs.values()) + 0.6)  # els Shorts poden durar fins a 3 minuts
    a_ca = talls["ca"][0]
    args = ["ffmpeg", "-loglevel", "error", "-y", "-ss", str(a_ca), "-i", f"{R}/b{bloc}.mp4", "-i", png]
    for l in ("ca", "es", "en"):
        a, _ = talls[l]
        args += ["-ss", str(a), "-t", str(longs[l]), "-i", veu_de(l, bloc)]
    fc = (f"[0:v]scale=1080:608,tpad=stop_mode=clone:stop_duration=30,trim=0:{D},setpts=PTS-STARTPTS[v];"
          f"color=c=0xF1E9D6:s=1080x1920:d={D}[bg];[bg][v]overlay=0:560[b];[b][1:v]overlay=0:0,format=yuv420p[o]")
    for k in range(3):
        fc += f";[{k + 2}:a]apad,atrim=0:{D},loudnorm=I=-14:TP=-1.5[a{k}]"
    args += ["-filter_complex", fc, "-map", "[o]"] + sum([["-map", f"[a{k}]"] for k in range(3)], [])
    args += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-r", "30", "-c:a", "aac", "-b:a", "192k",
             "-metadata:s:a:0", "language=cat", "-metadata:s:a:1", "language=spa", "-metadata:s:a:2", "language=eng",
             "-t", str(D), f"{OUT}/Short 001-{nom}.mp4"]
    subprocess.run(args, check=True)
    for k, l in enumerate(("ca", "es", "en")):  # pista per a pujar a YouTube Studio
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{OUT}/Short 001-{nom}.mp4", "-map", f"0:a:{k}",
                        "-c", "copy", f"{OUT}/Short 001-{nom} audio {l}.m4a"], check=True)
    print(nom, round(D, 1), {l: round(v, 1) for l, v in longs.items()})


if __name__ == "__main__":
    for s in SHORTS:
        fer(*s)
