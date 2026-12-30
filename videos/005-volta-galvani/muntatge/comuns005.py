"""Peces comunes dels blocs del 005 en 2,5D (eines/muntatge/v25.py). Colors del vídeo: verd = Galvani (granota),
blau = Volta (metalls i pila), crema i sèpia = la resta. Text en pantalla, en anglès."""
import math
from v25 import *
from comu import W, H, clamp, ease, spring, inout
import temps
from escenes import executa


def espurna(x, y, color=BLAU, periode=1.2, fase=0.0, radi=260):
    """Una guspira que batega (la pota que s'arronsa, la pila que dona corrent)."""
    def fx(ctx, t, d):
        k = 0.5 - 0.5 * math.cos(2 * math.pi * (t / periode + fase))
        llum(ctx, x, y, radi, color, 0.25 + 0.9 * k ** 3)
    return fx


def continu(x, y, color=BLAU, radi=300):
    def fx(ctx, t, d):
        llum(ctx, x, y, radi, color, 0.7 + 0.12 * math.sin(t * 9) + 0.08 * math.sin(t * 23))
    return fx


def dos(*fxs):
    def fx(ctx, t, d):
        for f in fxs:
            f(ctx, t, d)
    return fx


def balanca_quieta(retol_=None, medalla=False, tremola=False):
    """La balança del bloc 1: no s'inclina cap a cap plat."""
    def fx(ctx, t, d):
        llum(ctx, W * 0.33, H * 0.58, 280, VERD, 0.45 + 0.1 * math.sin(t * 2))
        llum(ctx, W * 0.67, H * 0.58, 280, BLAU, 0.45 + 0.1 * math.sin(t * 2 + 1))
        if medalla:
            k = int(t * 12) % 24
            try:
                s = _medalla(k)
                y = H * 0.12 + min(1, t / 1.5) * H * 0.2
                ctx.save(); ctx.translate(W / 2, y); ctx.scale(0.22, 0.22); ctx.translate(-s.get_width() / 2, -s.get_height() / 2)
                ctx.set_source_surface(s, 0, 0); ctx.paint(); ctx.restore()
            except Exception:
                pass
    de, a = ((0.5, 0.5, 1.02), (0.5, 0.5, 1.08)) if not tremola else ((0.5, 0.5, 1.06), (0.5, 0.5, 1.06))
    f0 = objecte("balanca", retol_, de=de, a=a, fx=fx)
    if not tremola:
        return f0

    def f(ctx, t, d):
        ctx.save(); ctx.translate(3 * math.sin(t * 40) * max(0, 1 - t / 2), 0); f0(ctx, t, d); ctx.restore()
    return f


_med = {}


def _medalla(k):
    """La medalla té fons transparent: es carrega amb el canal alfa (premultiplicat, com vol cairo)."""
    if k in _med:
        return _med[k]
    import numpy as np
    from PIL import Image
    from v25 import ESC, cairo
    a = np.asarray(Image.open(ESC + f"medalla_{k:02d}.png").convert("RGBA")).astype(np.float32)
    al = a[..., 3:4] / 255
    bgra = np.concatenate([a[..., 2:3] * al, a[..., 1:2] * al, a[..., 0:1] * al, a[..., 3:4]], -1).astype(np.uint8)
    _med[k] = cairo.ImageSurface.create_for_data(bytearray(bgra.tobytes()), cairo.FORMAT_ARGB32, a.shape[1], a.shape[0])
    return _med[k]


def peix_pila(ctx, t, d):
    k = 0.5 - 0.5 * math.cos(2 * math.pi * t / 1.4)
    llum(ctx, W * 0.3, H * 0.55, 300, (1.0, 0.85, 0.6), 0.2 + 0.5 * k ** 2)
    llum(ctx, W * 0.66, H * 0.45, 300, BLAU, 0.2 + 0.5 * k ** 2)
