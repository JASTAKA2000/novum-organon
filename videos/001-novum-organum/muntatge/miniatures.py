"""Tres miniatures del vídeo 001 per provar amb «Test & compare» de YouTube (1280×720, text en anglès, poques paraules).

A. Personatge + ganxo: el cap de Bacon gran i les quatre màscares; «4 IDOLS OF THE MIND» (F17).
B. Objecte i misteri: el vaixell entre les columnes del frontispici; «BEYOND THE PILLARS».
C. Contrast: el bust d'Aristòtil contra Bacon; «A NEW TOOL FOR THINKING».
"""
import math, sys
import cairocffi as cairo
from comu import *
from dibuix import *
import titella
from bloc3 import bust

TW, TH = 1280, 720


def base():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
    fons(ctx)
    return s, ctx


def titol(ctx, linies, x, y, mida, colors):
    for i, (l, c) in enumerate(zip(linies, colors)):
        text(ctx, l, x, y + i * mida * 1.05, mida, c, contorn=INK)


def cap_bacon(ctx, x, y, s):
    BD = titella.BD
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(-0.06)
    ctx.translate(-BD.coll[0], -BD.coll[1])
    ctx.save(); ctx.translate(10, 14); ctx.set_source_rgba(*INK, 0.3); ctx.mask_surface(BD.sencer, 0, 0); ctx.restore()
    ctx.set_source_surface(BD.sencer, 0, 0); ctx.paint()
    ctx.restore()


def mini_a():
    s, ctx = base()
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgb(0.20, 0.17, 0.15); ctx.fill()
    for i, (c, e) in enumerate(((BLUE, 0), (ORANGE, 1), (CREAM, 2), (SEPIA, 3))):  # mateixos colors que al vídeo
        mascara(ctx, 1260 + (i % 2) * 360, 560 + (i // 2) * 330, 0.78, c, e, i)
    cap_bacon(ctx, 470, 1090, 1.75)
    titol(ctx, ["4 IDOLS", "OF THE MIND"], 1430, 150, 112, [CREAM, ORANGE])
    acabat(ctx)
    return s


def mini_b():
    s, ctx = base()
    arxiu(ctx, "I1-frontispici-Huntington.jpg", 0, (0.02, 0.36, 0.98, 0.78), (0.02, 0.36, 0.98, 0.78))
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*BLUE, 0.35); ctx.fill()
    titol(ctx, ["BEYOND", "THE PILLARS"], W / 2, 860, 130, [CREAM, ORANGE])
    retol(ctx, "1620", 1700, 140, 1, 80, ORANGE)
    acabat(ctx)
    return s


def mini_c():
    s, ctx = base()
    ctx.rectangle(0, 0, W / 2, H); ctx.set_source_rgb(*SEPIA); ctx.fill()
    ctx.rectangle(W / 2, 0, W / 2, H); ctx.set_source_rgb(*ORANGE); ctx.fill()
    bust(ctx, 480, 680, 1.3, 0)
    cap_bacon(ctx, 1450, 1100, 1.6)
    text(ctx, "VS", W / 2, 700, 170, CREAM, contorn=INK)
    titol(ctx, ["A NEW TOOL", "FOR THINKING"], W / 2, 130, 100, [CREAM, BLUE])
    acabat(ctx)
    return s


def desa(s, nom):
    import io
    from PIL import Image
    b = io.BytesIO(); s.write_to_png(b); b.seek(0)
    Image.open(b).convert("RGB").resize((TW, TH), Image.LANCZOS).save(nom, quality=92)


if __name__ == "__main__":
    carpeta = sys.argv[1]
    for nom, f in (("A", mini_a), ("B", mini_b), ("C", mini_c)):
        desa(f(), f"{carpeta}/Miniatura 001 {nom}.jpg")
