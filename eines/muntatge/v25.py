"""Plans en 2,5D (des del vídeo 005, guia-visual.md, punt 0): imatges 3D fixes (eines/3d/v25/escenes.py) animades al
muntatge amb càmera, paral·laxi, pols, llum i resplendor. Cap pla queda quiet.

Cada funció torna un pla f(ctx, t, d) per a les ANCORES dels blocs:
    quadre("I1", "LUIGI GALVANI, BOLOGNA")      retrat o gravat penjat a la paret (escena «quadre_I1»)
    full("I4", "1786")                           gravat sobre la taula (escena «full_I4»)
    objecte("taula_a", retol="...", fx=...)      escena d'objectes (taula_a/taula_b, ampolla, pila, balanca...)
    diagrama(dibuix, fons="buit")                dibuix de codi (línia de temps, mapa, columnes...) sobre la sala desenfocada
Les imatges fixes són a NO_ESC (per defecte ~/treball/<vídeo>/escenes25/<escena>.png).
"""
import math
import os
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

import comu as _comu
from comu import W, H, CREAM, INK, clamp, ease, inout, spring, text, retol, cairo
from video import VIDEO

ESC = os.environ.get("NO_ESC", str(Path.home() / "treball" / VIDEO / "escenes25")) + "/"
VERD = (0.36, 0.78, 0.30)        # la lectura de Galvani (granota)
BLAU = (0.30, 0.58, 1.0)         # la lectura de Volta (metalls, pila)
OR = (0.98, 0.76, 0.32)
CREMA = (0.96, 0.92, 0.82)
SEPIA = (0.72, 0.62, 0.48)
_cache = {}


def ara():
    return _comu.TABS


def _surf(nom, difumina=0):
    k = (nom, difumina)
    if k in _cache:
        return _cache[k]
    im = Image.open(ESC + nom + ".png").convert("RGB")
    if difumina:
        im = im.filter(ImageFilter.GaussianBlur(difumina))
    a = np.asarray(im)
    bgra = np.empty((a.shape[0], a.shape[1], 4), np.uint8)
    bgra[..., 0], bgra[..., 1], bgra[..., 2], bgra[..., 3] = a[..., 2], a[..., 1], a[..., 0], 255
    s = cairo.ImageSurface.create_for_data(bytearray(bgra.tobytes()), cairo.FORMAT_ARGB32, a.shape[1], a.shape[0])
    _cache[k] = s
    return s


def _pinta(ctx, nom, cx, cy, zoom, difumina=0, rot=0.0):
    """La imatge fixa omple la pantalla; (cx, cy) és el centre en fraccions i zoom ≥ 1 s'hi acosta."""
    s = _surf(nom, difumina)
    iw, ih = s.get_width(), s.get_height()
    esc = max(W / iw, H / ih) * zoom
    cx = clamp(cx, 0.5 / zoom, 1 - 0.5 / zoom); cy = clamp(cy, 0.5 / zoom, 1 - 0.5 / zoom)
    ctx.save()
    ctx.translate(W / 2, H / 2); ctx.rotate(rot); ctx.scale(esc, esc); ctx.translate(-cx * iw, -cy * ih)
    ctx.set_source_surface(s, 0, 0); ctx.get_source().set_filter(cairo.FILTER_GOOD); ctx.paint()
    ctx.restore()


def _pols(ctx, t, n=46, llavor=5, color=(1.0, 0.9, 0.7), forca=1.0):
    """Partícules de pols que suren a la llum (sempre hi ha moviment)."""
    rnd = np.random.default_rng(llavor)
    p = rnd.random((n, 5))
    for i in range(n):
        x = (p[i, 0] * W + t * (8 + 14 * p[i, 2]) + 30 * math.sin(t * 0.4 + i)) % W
        y = (p[i, 1] * H - t * (5 + 9 * p[i, 3]) + 20 * math.cos(t * 0.3 + i * 1.7)) % H
        r = 1.5 + 4.5 * p[i, 4]
        a = (0.10 + 0.25 * p[i, 3]) * forca * (0.6 + 0.4 * math.sin(t * 1.3 + i))
        g = cairo.RadialGradient(x, y, 0, x, y, r * 2.5)
        g.add_color_stop_rgba(0, *color, a); g.add_color_stop_rgba(1, *color, 0)
        ctx.set_source(g); ctx.arc(x, y, r * 2.5, 0, 6.3); ctx.fill()


def llum(ctx, x, y, radi, color, forca):
    """Llum de color que s'afegeix (resplendor): la lectura verda o la blava, una guspira, la pila."""
    if forca <= 0.005:
        return
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
    g = cairo.RadialGradient(x, y, 0, x, y, radi)
    g.add_color_stop_rgba(0, *color, 0.55 * forca); g.add_color_stop_rgba(0.4, *color, 0.18 * forca); g.add_color_stop_rgba(1, *color, 0)
    ctx.set_source(g); ctx.arc(x, y, radi, 0, 6.3); ctx.fill(); ctx.restore()


def _vinyeta(ctx, forca=0.55):
    g = cairo.RadialGradient(W / 2, H / 2, H * 0.35, W / 2, H / 2, H * 1.05)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, forca)
    ctx.set_source(g); ctx.rectangle(0, 0, W, H); ctx.fill()


def _tremolor(t, k=1.0):
    """Llum de finestra que respira una mica."""
    return 1.0 + 0.04 * k * math.sin(t * 1.7) + 0.025 * k * math.sin(t * 4.1 + 1.3)


def _velet(ctx, forca):
    ctx.set_source_rgba(0, 0, 0, forca); ctx.rectangle(0, 0, W, H); ctx.fill()


def rotul(ctx, s, t, x=W * 0.5, y=H * 0.86, mida=54, color=INK, quan=0.5):
    if s:
        retol(ctx, s, x, y, t - quan, mida, color)


def _moviment(t, d, de, a):
    """Interpola (cx, cy, zoom) al llarg del pla amb una corba suau (moviment de càmera lent, sense desenfocament)."""
    k = inout(clamp(t / max(d, 0.1)))
    return [de[i] + (a[i] - de[i]) * k for i in range(3)]


# ---------------------------------------------------------------- plans
def quadre(img, retol_=None, de=(0.5, 0.48, 1.05), a=(0.5, 0.45, 1.32), parla=None, extra=None):
    """Retrat o gravat dins d'un marc a la paret. parla: funció t→0-1 (temps.parla): mentre parla, la llum del
    retrat batega amb la veu i el nom queda a la vista."""
    def f(ctx, t, d):
        cx, cy, z = _moviment(t, d, de, a)
        _pinta(ctx, "quadre_" + img, cx, cy, z)
        llum(ctx, W * 0.28, H * 0.2, H * 0.9, (1.0, 0.82, 0.55), 0.35 * _tremolor(t))
        if parla:
            o = parla(ara())
            llum(ctx, W * 0.5, H * 0.42, H * 0.55, (1.0, 0.9, 0.7), 0.5 * o)
        _pols(ctx, t, 34, hash(img) % 97)
        _vinyeta(ctx)
        if extra:
            extra(ctx, t, d)
        rotul(ctx, retol_, t)
    return f


def full(img, retol_=None, de=(0.42, 0.42, 1.08), a=(0.58, 0.55, 1.45), extra=None, quan=0.6):
    """Gravat sobre la taula: la càmera hi passa per sobre."""
    def f(ctx, t, d):
        cx, cy, z = _moviment(t, d, de, a)
        _pinta(ctx, "full_" + img, cx, cy, z, rot=0.01 * math.sin(t * 0.2))
        llum(ctx, W * 0.15, H * 0.1, H * 1.1, (1.0, 0.8, 0.5), 0.3 * _tremolor(t))
        _pols(ctx, t, 40, hash(img) % 89)
        _vinyeta(ctx, 0.5)
        if extra:
            extra(ctx, t, d)
        rotul(ctx, retol_, t, quan=quan)
    return f


def objecte(escena, retol_=None, de=(0.5, 0.5, 1.05), a=(0.5, 0.5, 1.25), fx=None, alterna=None, periode=1.2, quan=0.6):
    """Escena d'objectes. alterna: segona imatge que s'hi fon a cops (la pota que s'arronsa). fx(ctx, t, d): efectes."""
    def f(ctx, t, d):
        cx, cy, z = _moviment(t, d, de, a)
        _pinta(ctx, escena, cx, cy, z)
        if alterna:
            k = 0.5 - 0.5 * math.cos(2 * math.pi * t / periode)
            k = k ** 3
            if k > 0.01:
                ctx.push_group(); _pinta(ctx, alterna, cx, cy, z); ctx.pop_group_to_source(); ctx.paint_with_alpha(k)
        llum(ctx, W * 0.12, H * 0.15, H * 1.0, (1.0, 0.8, 0.55), 0.25 * _tremolor(t))
        if fx:
            fx(ctx, t, d)
        _pols(ctx, t, 44, hash(escena) % 83)
        _vinyeta(ctx, 0.5)
        rotul(ctx, retol_, t, quan=quan)
    return f


def diagrama(dibuix, fons="buit", velet=0.62, de=(0.5, 0.5, 1.04), a=(0.52, 0.5, 1.12)):
    """Dibuix de codi sobre la sala desenfocada (la càmera es continua movent i hi ha pols a la llum)."""
    def f(ctx, t, d):
        cx, cy, z = _moviment(t, d, de, a)
        _pinta(ctx, fons, cx, cy, z, difumina=6)
        _velet(ctx, velet)
        _pols(ctx, t, 36, 7, forca=0.8)
        dibuix(ctx, t, d)
        _vinyeta(ctx, 0.45)
    return f


# ---------------------------------------------------------------- peces de dibuix per als diagrames (colors del vídeo)
def titol(ctx, s, x, y, t, mida=64, color=CREMA, quan=0.2):
    k = ease(clamp((t - quan) / 0.5))
    if k <= 0:
        return
    ctx.save(); ctx.translate(0, (1 - k) * 24); ctx.push_group()
    text(ctx, s, x, y, mida, color)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(k); ctx.restore()


def fil(ctx, punts, p, color, gruix=8, brilla=True):
    """Fil de llum (verd o blau) que es dibuixa de punt a punt (p: 0-1)."""
    if p <= 0 or len(punts) < 2:
        return
    L = [math.dist(punts[i], punts[i + 1]) for i in range(len(punts) - 1)]
    tot = sum(L) * clamp(p)
    ctx.move_to(*punts[0])
    for i, l in enumerate(L):
        if tot <= 0:
            break
        u = min(1, tot / l)
        x = punts[i][0] + (punts[i + 1][0] - punts[i][0]) * u; y = punts[i][1] + (punts[i + 1][1] - punts[i][1]) * u
        ctx.line_to(x, y); tot -= l
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    if brilla:
        ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
        ctx.set_source_rgba(*color, 0.25); ctx.set_line_width(gruix * 4); ctx.stroke_preserve(); ctx.restore()
    ctx.set_source_rgb(*color); ctx.set_line_width(gruix); ctx.stroke()


def linia_temps(ctx, t, fites, y=H * 0.55, x0=260, x1=W - 260, color=CREMA):
    """Línia de temps: fites = [(any_o_text, fracció 0-1, color o None)]; apareixen una a una."""
    p = ease(clamp(t / 1.2))
    ctx.move_to(x0, y); ctx.line_to(x0 + (x1 - x0) * p, y); ctx.set_source_rgba(*color, 0.9); ctx.set_line_width(6); ctx.stroke()
    for i, (s, u, c) in enumerate(fites):
        q = clamp((t - 0.6 - i * 0.5) / 0.4)
        if q <= 0:
            continue
        x = x0 + (x1 - x0) * u
        ctx.arc(x, y, 14 * spring(q), 0, 6.3); ctx.set_source_rgb(*(c or color)); ctx.fill()
        titol(ctx, s, x, y - 50 if i % 2 == 0 else y + 84, t - 0.6 - i * 0.5, 46, c or color, 0)   # alterna a dalt i a baix: no es trepitgen


def columnes(ctx, t, esquerra, dreta, alt=0.6):
    """Dues columnes iguals (verda i blava) que creixen fins a la mateixa alçada."""
    for i, (s, c) in enumerate((esquerra, dreta)):
        x = W * (0.33 + 0.34 * i); k = ease(clamp((t - 0.3 - 0.2 * i) / 1.2))
        h = H * alt * k
        ctx.rectangle(x - 110, H * 0.8 - h, 220, h); ctx.set_source_rgba(*c, 0.85); ctx.fill()
        llum(ctx, x, H * 0.8 - h, 200, c, 0.6 * k)
        titol(ctx, s, x, H * 0.9, t - 0.8, 44, CREMA, 0)


def pregunta(ctx, x, y, t, mida=220, color=CREMA):
    k = spring(clamp(t / 0.6))
    if k <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.rotate(0.05 * math.sin(t * 1.5))
    text(ctx, "?", 0, mida * 0.35, mida, color); ctx.restore()
