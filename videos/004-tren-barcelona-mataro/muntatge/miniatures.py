"""Miniatures del vídeo 004: quatre opcions, amb raons diferents per clicar (calendari.md).
Només imatges aprovades a revisions/14-revisor-visual.md; text en anglès i fidel a les fonts (regla 8)."""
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


# A: la pregunta del vídeo, sobre l'estació de Barcelona de 1849
s, ctx = nova()
lamina(ctx, "I25.png", (0.0, 0.0, 1.0, 1.0), (880, 110, 980, 860))
titol(ctx, [("WHO MADE", INK), ("THE MATARÓ", BLUE), ("RAILWAY?", ORANGE)], 440, 330, 120)
desa(s, "Miniatura A - Who made the Mataro railway")

# B: l'Havana abans que Barcelona: primer de quin país?
s, ctx = nova()
lamina(ctx, "I10.jpg", (0.0, 0.0, 1.0, 1.0), (140, 330, 1640, 680))
titol(ctx, [("HAVANA 1837", ORANGE), ("BARCELONA 1848", BLUE)], W / 2, 120, 120)
desa(s, "Miniatura B - Havana 1837 Barcelona 1848")

# C: la Llotja de Barcelona (Junta de Comerç, 1842-1845): diners, Estat i memòria
s, ctx = nova()
lamina(ctx, "I20.jpg", (0.0, 0.0, 1.0, 1.0), (960, 170, 900, 760))
titol(ctx, [("MONEY,", ORANGE), ("STATE", BLUE), ("& MEMORY", INK)], 470, 340, 120)
desa(s, "Miniatura C - Money state and memory")

# D: el concepte: «el primer ferrocarril espanyol», de quina Espanya?
s, ctx = nova()
lamina(ctx, "I5.jpg", (0.43, 0.24, 0.90, 0.80), (1060, 220, 780, 640))
titol(ctx, [("FIRST", ORANGE), ("IN SPAIN?", BLUE), ("WHICH SPAIN?", INK)], 500, 340, 115)
retol(ctx, "1948 REPLICA", 1450, 920, 1, 46, INK)
desa(s, "Miniatura D - First in Spain which Spain")
