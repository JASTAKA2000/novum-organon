"""Miniatures del vídeo 001 (esborrany 7): tres opcions per a Test & Compare, amb imatges d'arxiu."""
import cairocffi as cairo
from PIL import Image
from escenes import *

def nova():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s); fons(ctx); return s, ctx

def titol(ctx, linies, y0, mida=120, color=INK):
    for i, (l, c) in enumerate(linies):
        text(ctx, l, W / 2, y0 + i * mida * 1.05, mida, c, contorn=CREAM)

def desa(s, nom):
    p = f"/home/claude/v002/r/{nom}.png"; s.write_to_png(p)
    Image.open(p).convert("RGB").resize((1280, 720), Image.LANCZOS).save(f"/home/claude/v002/r/{nom}.jpg", quality=92)

# A: dues maneres de conèixer
s, ctx = nova()
aristotil(ctx, 470, 690, 720, 0)
bacon(ctx, 1450, 690, 720, 0)
titol(ctx, [("TWO WAYS", ORANGE), ("OF KNOWING", BLUE)], 170, 130)
desa(s, "Miniatura A - Two ways of knowing")

# B: quina inducció? (bloc 5; títol T2)
s, ctx = nova()
aristotil(ctx, 400, 690, 700, 0)
bacon(ctx, 1520, 690, 700, 0)
pila(ctx, W / 2, 880, 8, 0, 1.3)
titol(ctx, [("WHICH", INK), ("INDUCTION?", ORANGE)], 170, 130)
desa(s, "Miniatura B - Which induction")

# C: què es guanya i què es perd (bloc 10; títol T3)
s, ctx = nova()
aristotil(ctx, 330, 700, 660, 0)
bacon(ctx, 1590, 700, 660, 0)
dibuixa(ctx, "justicia", W / 2, 680, 620, 0, balanceig=0.0)
titol(ctx, [("GAINED", BLUE), ("AND LOST", ORANGE)], 170, 120)
desa(s, "Miniatura C - Gained and lost")
