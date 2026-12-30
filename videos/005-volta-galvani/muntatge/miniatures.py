"""Miniatures del vídeo 005: quatre opcions (publicacio.md, «Miniatures»). Escenes 3D del vídeo i gravats aprovats a la
revisió 09; text en anglès, 3 paraules com a màxim, fidel a les fonts (regla 8). Cap cos humà."""
import cairocffi as cairo
from PIL import Image
from comu import W, H, text
from v25 import _pinta, llum, fil, VERD, BLAU, CREMA
from video import R
R = str(R)
NEGRE = (0.05, 0.04, 0.035)


def nova(escena, cx=0.5, cy=0.5, z=1.0):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
    _pinta(ctx, escena, cx, cy, z)
    return s, ctx


def titol(ctx, linies, x, y0, mida):
    for i, (l, c) in enumerate(linies):
        text(ctx, l, x, y0 + i * mida * 1.08, mida, c, contorn=NEGRE)


def desa(s, nom):
    p = f"{R}/{nom}.png"; s.write_to_png(p)
    Image.open(p).convert("RGB").resize((1280, 720), Image.LANCZOS).save(f"{R}/{nom}.jpg", quality=92)


# A: la pota amb els dos fils, verd i blau
s, ctx = nova("taula_a", 0.55, 0.55, 1.2)
fil(ctx, [(W * 0.55, H * 0.62), (W * 0.42, H * 0.4), (W * 0.3, H * 0.25)], 1, VERD, 14)
fil(ctx, [(W * 0.55, H * 0.62), (W * 0.68, H * 0.4), (W * 0.8, H * 0.25)], 1, BLAU, 14)
titol(ctx, [("TWO", CREMA), ("THEORIES", CREMA)], W * 0.5, H * 0.2, 150)
desa(s, "Miniatura A - Two theories")

# B: la balança quieta
s, ctx = nova("balanca", 0.5, 0.5, 1.1)
llum(ctx, W * 0.33, H * 0.58, 300, VERD, 0.8); llum(ctx, W * 0.67, H * 0.58, 300, BLAU, 0.8)
titol(ctx, [("WHO", CREMA), ("DECIDES?", CREMA)], W * 0.5, H * 0.2, 150)
desa(s, "Miniatura B - Who decides")

# C: la pila i el torpede (sense afirmar que és una còpia: interrogant)
s, ctx = nova("pila_peix", 0.5, 0.5, 1.05)
llum(ctx, W * 0.66, H * 0.45, 320, BLAU, 0.9)
titol(ctx, [("ELECTRIC", CREMA), ("ORGAN?", BLAU)], W * 0.33, H * 0.25, 140)
desa(s, "Miniatura C - Electric organ")

# D: Galvani i Volta (els retrats, sense tapar la boca de Galvani)
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
for i, nom in enumerate(("quadre_I1", "quadre_I7")):
    ctx.save(); ctx.rectangle(i * W / 2, 0, W / 2, H); ctx.clip(); ctx.translate(i * W / 2 - W / 4, 0)
    _pinta(ctx, nom, 0.5, 0.45, 1.35); ctx.restore()
llum(ctx, W * 0.25, H * 0.5, 500, VERD, 0.35); llum(ctx, W * 0.75, H * 0.5, 500, BLAU, 0.35)
titol(ctx, [("GALVANI", VERD)], W * 0.25, H * 0.93, 110)
titol(ctx, [("VOLTA", BLAU)], W * 0.75, H * 0.93, 110)
text(ctx, "VS", W * 0.5, H * 0.55, 130, CREMA, contorn=NEGRE)
desa(s, "Miniatura D - Galvani vs Volta")
print("miniatures fetes")
