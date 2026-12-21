"""Miniatures del vídeo 003: quatre opcions, amb raons diferents per clicar (calendari.md)."""
import cairocffi as cairo
from PIL import Image
from comu import *

from video import R
R = str(R)


def nova():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s); fons(ctx); return s, ctx


def titol(ctx, linies, x, y0, mida):
    for i, (l, c) in enumerate(linies):
        text(ctx, l, x, y0 + i * mida * 1.08, mida, c, contorn=CREAM)


def desa(s, nom):
    p = f"{R}/{nom}.png"; s.write_to_png(p)
    Image.open(p).convert("RGB").resize((1280, 720), Image.LANCZOS).save(f"{R}/{nom}.jpg", quality=92)


def lamina(ctx, nom, caixa, marc):
    arxiu(ctx, nom, 0.0, caixa, caixa, marc=marc)


# A: Barcelona des de Montjuïc (Laborde): la ciutat on no quadren dues latituds
s, ctx = nova()
lamina(ctx, "I26.jpg", (0.18, 0.05, 0.82, 0.92), (160, 330, 1600, 680))
titol(ctx, [("TWO LATITUDES,", BLUE), ("ONE CITY", ORANGE)], W / 2, 120, 130)
desa(s, "Miniatura A - Two latitudes one city")

# B: l'estampa de 1800 de les mesures noves: qui decideix
s, ctx = nova()
lamina(ctx, "I42.jpg", (0.0, 0.0, 1.0, 1.0), (1000, 80, 840, 920))
titol(ctx, [("WHO", INK), ("DECIDED", BLUE), ("THE METRE?", ORANGE)], 480, 300, 140)
desa(s, "Miniatura B - Who decided the metre")

# C: Méchain i Delambre: el dubte que no es va publicar
s, ctx = nova()
lamina(ctx, "I5b.jpg", (0.05, 0.02, 0.95, 0.80), (140, 300, 640, 720))
lamina(ctx, "I6.jpg", (0.05, 0.02, 0.95, 0.80), (1140, 300, 640, 720))
titol(ctx, [("A DOUBT", ORANGE), ("KEPT QUIET", BLUE)], W / 2, 120, 120)
desa(s, "Miniatura C - A doubt kept quiet")

# D: el cercle repetidor de Borda: mesurar la Terra
s, ctx = nova()
lamina(ctx, "I3.jpg", (0.0, 0.02, 1.0, 0.62), (960, 120, 880, 840))
titol(ctx, [("MEASURING", BLUE), ("THE EARTH", ORANGE), ("1792", INK)], 480, 330, 140)
desa(s, "Miniatura D - Measuring the Earth")
