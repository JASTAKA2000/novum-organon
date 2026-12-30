"""Miniatures del 001 refet en 2,5D: escenes 3D del vídeo i gravats aprovats al 001. Text en anglès, 3 paraules com a màxim."""
import cairocffi as cairo
from PIL import Image
from comu import W, H, text
from v25 import _pinta, llum, CREMA
from video import R
R = str(R)
NEGRE = (0.05, 0.04, 0.035)
BACON = (0.30, 0.55, 1.0)
ARIST = (1.0, 0.55, 0.22)


def nova(escena, cx=0.5, cy=0.5, z=1.0):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s); _pinta(ctx, escena, cx, cy, z); return s, ctx


def titol(ctx, linies, x, y0, mida):
    for i, (l, c) in enumerate(linies):
        text(ctx, l, x, y0 + i * mida * 1.08, mida, c, contorn=NEGRE)


def desa(s, nom):
    p = f"{R}/{nom}.png"; s.write_to_png(p)
    Image.open(p).convert("RGB").resize((1280, 720), Image.LANCZOS).save(f"{R}/{nom}.jpg", quality=92)


s, ctx = nova("mar_columnes", 0.5, 0.5, 1.0)
titol(ctx, [("BEYOND", CREMA), ("THE PILLARS?", CREMA)], W * 0.5, H * 0.2, 140)
desa(s, "Miniatura A - Beyond the pillars")

s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
for i, nom in enumerate(("quadre_I22", "quadre_I2")):
    ctx.save(); ctx.rectangle(i * W / 2, 0, W / 2, H); ctx.clip(); ctx.translate(i * W / 2 - W / 4, 0)
    _pinta(ctx, nom, 0.5, 0.45, 1.35); ctx.restore()
llum(ctx, W * 0.25, H * 0.5, 500, ARIST, 0.3); llum(ctx, W * 0.75, H * 0.5, 500, BACON, 0.3)
titol(ctx, [("ARISTOTLE", ARIST)], W * 0.25, H * 0.93, 100)
titol(ctx, [("BACON", BACON)], W * 0.75, H * 0.93, 100)
text(ctx, "VS", W * 0.5, H * 0.55, 130, CREMA, contorn=NEGRE)
desa(s, "Miniatura B - Aristotle vs Bacon")

s, ctx = nova("full_I1", 0.5, 0.5, 1.05)
titol(ctx, [("A NEW", CREMA), ("TOOL", BACON)], W * 0.5, H * 0.2, 150)
desa(s, "Miniatura C - A new tool")
print("miniatures fetes")
