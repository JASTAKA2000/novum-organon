"""Miniatures del vídeo 002: quatre opcions, amb raons diferents per clicar (calendari.md)."""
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


# A: la torre de Pisa: l'escena la conta un sol narrador, que no hi era
s, ctx = nova()
lamina(ctx, "I29.jpg", (0.20, 0.05, 0.80, 0.80), (1160, 60, 640, 960))
titol(ctx, [("ONE NARRATOR.", INK), ("VIVIANI", BLUE), ("WASN'T THERE.", ORANGE)], 580, 330, 120)
desa(s, "Miniatura A - One narrator")

# B: el rellotge d'aigua dels Discorsi
s, ctx = nova()
lamina(ctx, "I2.jpg", (0.05, 0.05, 0.95, 0.95), (1180, 80, 620, 920))
titol(ctx, [("TIMING", BLUE), ("A FALL", BLUE), ("WITH WATER", ORANGE)], 560, 330, 140)
desa(s, "Miniatura B - Timing a fall with water")

# C: Galileu i la sèrie dels nombres senars
s, ctx = nova()
lamina(ctx, "I17.jpg", (0.10, 0.05, 0.90, 0.70), (120, 120, 700, 840))
titol(ctx, [("1 : 3 : 5 : 7", ORANGE), ("INCLINED", INK), ("PLANE", BLUE)], 1340, 360, 140)
desa(s, "Miniatura C - Inclined plane")

# D: la bala gran arriba dos dits abans
s, ctx = nova()
from escenes import bola, BRONZE
ctx.move_to(120, 900); ctx.line_to(820, 900); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
for x, y, r in ((300, 600, 110), (640, 520, 40)):
    ctx.move_to(x, 140); ctx.line_to(x, (790 if r > 50 else 740) - r - 20); ctx.set_source_rgba(*INK, 0.35); ctx.set_line_width(4); ctx.set_dash([12, 12]); ctx.stroke(); ctx.set_dash([])
bola(ctx, 300, 790 - 0, 110, BRONZE); bola(ctx, 640, 740, 40, BRONZE)
titol(ctx, [("TWO FINGERS", ORANGE), ("AHEAD", BLUE), ("DISCORSI 1638", INK)], 1330, 360, 130)
desa(s, "Miniatura D - Two fingers ahead")
