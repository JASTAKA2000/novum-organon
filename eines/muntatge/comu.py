"""Peces comunes per a les escenes dels vídeos (1920×1080 lògics, 30 fps).

Estil (guia-visual.md): dibuix pla de traç gruixut sobre paper d'època + gravats d'arxiu animats.
Colors vius del vídeo 001: blau i taronja. El text en pantalla, en anglès.
"""
import math
import subprocess
import numpy as np
import cairocffi as cairo
from PIL import Image

W, H, FPS = 1920, 1080, 30       # coordenades de dibuix (lògiques)
import os
ESCALA = float(os.environ.get("NO_ESCALA", "1"))   # 4/3 → s'exporta a 2560×1440 (YouTube hi dona més qualitat)
OW, OH = int(round(W * ESCALA)), int(round(H * ESCALA))
PAPER = (0.945, 0.914, 0.839)
INK = (0.141, 0.110, 0.082)
SEPIA = (0.72, 0.62, 0.48)
BLUE = (0.18, 0.36, 0.82)
SEA = (0.66, 0.75, 0.92)
ORANGE = (0.93, 0.42, 0.17)
CREAM = (0.985, 0.965, 0.92)
LAND = (0.87, 0.80, 0.64)
from video import ARXIU


def clamp(x, a=0.0, b=1.0):
    return min(max(x, a), b)


def ease(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def inout(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def spring(x):
    x = clamp(x)
    return 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2 if x < 1 else 1.0


# ---------- paper amb gra (fix) ----------
_rng = np.random.default_rng(7)
_noise = np.kron(_rng.normal(0, 1, (H // 4, W // 4)).astype(np.float32), np.ones((4, 4), np.float32))
_base = np.zeros((H, W, 4), np.uint8)
for _i, _c in enumerate(reversed(PAPER)):
    _base[..., _i] = np.clip(_c * 255 + _noise * 4, 0, 255).astype(np.uint8)
_base[..., 3] = 255
PAPER_SURF = cairo.ImageSurface.create_for_data(bytearray(_base.tobytes()), cairo.FORMAT_ARGB32, W, H)


def omple_mar(ctx):
    """Mar amb profunditat: clar a l'horitzó, més fosc a baix (mateix color de mar a tot el canal)."""
    x0, y0, x1, y1 = ctx.fill_extents()
    g = cairo.LinearGradient(0, y0, 0, min(y1, y0 + 700))
    g.add_color_stop_rgb(0, 0.88, 0.90, 0.91)     # mar de gravat: paper una mica blavós, més fosc a baix
    g.add_color_stop_rgb(1, 0.70, 0.77, 0.85)
    ctx.set_source(g); ctx.fill()


def fons(ctx):
    ctx.set_source_surface(PAPER_SURF); ctx.paint()


# ---------- acabat de qualitat: gra de paper per sobre i vinyeta suau ----------
_g = np.kron(np.random.default_rng(11).normal(0, 1, (H // 2, W // 2)).astype(np.float32), np.ones((2, 2), np.float32))
_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
_v = ((_xx / W - 0.5) ** 2 * 1.2 + (_yy / H - 0.5) ** 2 * 1.6)
_ov = np.zeros((H, W, 4), np.uint8)
_alpha = np.clip(np.abs(_g) * 6 + _v * 55, 0, 60)                  # gra + vores una mica més fosques
_ov[..., 3] = _alpha.astype(np.uint8)
_ov[..., 0] = (_alpha * 0.08).astype(np.uint8); _ov[..., 1] = (_alpha * 0.11).astype(np.uint8)
_ov[..., 2] = (_alpha * 0.14).astype(np.uint8)                       # BGRA premultiplicat: tinta càlida
GRA_SURF = cairo.ImageSurface.create_for_data(bytearray(_ov.tobytes()), cairo.FORMAT_ARGB32, W, H)


def acabat(ctx):
    ctx.set_source_surface(GRA_SURF); ctx.paint()


def stroke_fill(ctx, fill, line=INK, width=6, volum=True):
    """Omple amb el color pla, hi afegeix volum (llum a dalt a l'esquerra, ombra a baix a la dreta) i fa el contorn."""
    ctx.set_source_rgb(*fill); ctx.fill_preserve()
    if volum and fill != INK:
        x0, y0, x1, y1 = ctx.fill_extents()
        if x1 - x0 > 6 and y1 - y0 > 6:
            g = cairo.LinearGradient(x0, y0, x1, y1)
            g.add_color_stop_rgba(0.0, 1, 1, 1, 0.22)
            g.add_color_stop_rgba(0.45, 1, 1, 1, 0.0)
            g.add_color_stop_rgba(0.75, *INK, 0.0)
            g.add_color_stop_rgba(1.0, *INK, 0.20)
            ctx.save(); ctx.clip_preserve(); ctx.set_source(g); ctx.paint(); ctx.restore()
    ctx.set_source_rgb(*line); ctx.set_line_width(width)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


# ---------- imatges d'arxiu ----------
_cache = {}


def imatge(nom, tint=True):
    """Carrega un gravat com a superfície cairo, amb el blanc tirant a paper (tint sèpia suau)."""
    if nom in _cache:
        return _cache[nom]
    im = Image.open(ARXIU + nom).convert("L")
    a = np.asarray(im).astype(np.float32) / 255
    rgb = np.stack([INK[i] + (CREAM[i] - INK[i]) * a for i in range(3)], -1) if tint else np.stack([a] * 3, -1)
    bgra = np.zeros((a.shape[0], a.shape[1], 4), np.uint8)
    bgra[..., 0] = (rgb[..., 2] * 255).astype(np.uint8)
    bgra[..., 1] = (rgb[..., 1] * 255).astype(np.uint8)
    bgra[..., 2] = (rgb[..., 0] * 255).astype(np.uint8)
    bgra[..., 3] = 255
    s = cairo.ImageSurface.create_for_data(bytearray(bgra.tobytes()), cairo.FORMAT_ARGB32, a.shape[1], a.shape[0])
    _cache[nom] = s
    return s


def arxiu(ctx, nom, p, caixa0, caixa1, marc=None):
    """Mou la càmera dins d'un gravat de la caixa0 a la caixa1 (coordenades 0-1 de la imatge: x0, y0, x1, y1).

    marc=None: ocupa tota la pantalla. marc=(x, y, w, h): imatge com una làmina sobre el paper, amb vora i ombra.
    """
    s = imatge(nom)
    iw, ih = s.get_width(), s.get_height()
    k = inout(p)
    c = [caixa0[i] + (caixa1[i] - caixa0[i]) * k for i in range(4)]
    mx, my, mw, mh = marc or (0, 0, W, H)
    if mw < 2 or mh < 2:
        return
    cw, ch = (c[2] - c[0]) * iw, (c[3] - c[1]) * ih
    esc = max(mw / cw, mh / ch)
    cx, cy = (c[0] + c[2]) / 2 * iw, (c[1] + c[3]) / 2 * ih
    ctx.save()
    if marc:
        ctx.rectangle(mx + 12, my + 16, mw, mh); ctx.set_source_rgba(*INK, 0.25); ctx.fill()
        ctx.rectangle(mx - 10, my - 10, mw + 20, mh + 20); ctx.set_source_rgb(*CREAM); ctx.fill()
    ctx.rectangle(mx, my, mw, mh); ctx.clip()
    ctx.translate(mx + mw / 2, my + mh / 2); ctx.scale(esc, esc); ctx.translate(-cx, -cy)
    ctx.set_source_surface(s, 0, 0)
    ctx.get_source().set_filter(cairo.FILTER_GOOD)
    ctx.paint()
    ctx.restore()
    if marc:
        ctx.rectangle(mx, my, mw, mh); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()


def punt_arxiu(nom, caixa, marc, u, v):
    """On cau a la pantalla el punt (u, v) (0-1) d'un gravat dibuixat amb arxiu() i una caixa fixa."""
    s = imatge(nom); iw, ih = s.get_width(), s.get_height()
    mx, my, mw, mh = marc or (0, 0, W, H)
    esc = max(mw / ((caixa[2] - caixa[0]) * iw), mh / ((caixa[3] - caixa[1]) * ih))
    cx, cy = (caixa[0] + caixa[2]) / 2 * iw, (caixa[1] + caixa[3]) / 2 * ih
    return mx + mw / 2 + (u * iw - cx) * esc, my + mh / 2 + (v * ih - cy) * esc


def encercla(ctx, x0, y0, x1, y1, p, color=ORANGE, gruix=10):
    """Traç de retolador que envolta una zona, dibuixat progressivament (p: 0-1)."""
    if p <= 0:
        return
    cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 + 20, (y1 - y0) / 2 + 20
    ctx.save(); ctx.translate(cx, cy); ctx.scale(rx, ry)
    ctx.arc(0, 0, 1, -math.pi / 2, -math.pi / 2 + 2 * math.pi * 1.05 * ease(p)); ctx.restore()
    ctx.set_source_rgb(*color); ctx.set_line_width(gruix); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


# ---------- text ----------
def text(ctx, s, x, y, mida, color=INK, font="NOArxiuNegre", centre=True, contorn=None):
    ctx.select_font_face(font); ctx.set_font_size(mida)
    e = ctx.text_extents(s)
    x0 = x - e[4] / 2 if centre else x
    ctx.move_to(x0, y); ctx.text_path(s)
    if contorn:
        ctx.set_source_rgb(*contorn); ctx.set_line_width(mida * 0.16); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.stroke_preserve()
    ctx.set_source_rgb(*color); ctx.fill()
    return e[4]


def retol(ctx, s, x, y, p, mida=54, color=BLUE):
    """Etiqueta de paper amb cinta: apareix amb un petit rebot. Text en anglès."""
    if p <= 0:
        return
    k = spring(p / 0.35)
    ctx.select_font_face("NOArxiuNegre"); ctx.set_font_size(mida)
    tw = ctx.text_extents(s)[4]
    w, h = tw + mida * 1.2, mida * 1.6
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.025); ctx.scale(k, k)
    ctx.rectangle(-w / 2 + 8, -h / 2 + 10, w, h); ctx.set_source_rgba(*INK, 0.25); ctx.fill()
    ctx.rectangle(-w / 2, -h / 2, w, h); stroke_fill(ctx, CREAM, INK, 5)
    ctx.rectangle(-40, -h / 2 - 16, 80, 30); ctx.set_source_rgba(0.95, 0.88, 0.62, 0.85); ctx.fill()  # cinta
    ctx.restore()
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.025); ctx.scale(k, k)
    text(ctx, s, 0, mida * 0.36, mida, color)
    ctx.restore()


def pla(ctx, f, t, d):
    """Dibuixa un pla sobre una capa transparent i hi posa una ombra comuna: tot sembla paper retallat sobre la taula."""
    ctx.push_group()
    f(ctx, t, d)
    capa = ctx.pop_group()
    ctx.save(); ctx.translate(9, 12); ctx.set_source_rgba(*INK, 0.22); ctx.mask(capa); ctx.restore()
    ctx.set_source(capa); ctx.paint()


# ---------- muntatge d'un bloc ----------
TABS = 0.0   # temps del bloc que s'està dibuixant (per a les boques dels personatges)


class Bloc:
    """Llista de plans [(inici, funció(ctx, t_local, durada))]; tall amb fosa curta entre plans."""

    def __init__(self, durada, plans, fosa=0.25):
        self.durada, self.plans, self.fosa = durada, sorted(plans, key=lambda p: p[0]), fosa

    def frame(self, t):
        global TABS
        TABS = t
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, OW, OH)
        ctx = cairo.Context(s)
        ctx.scale(ESCALA, ESCALA)
        i = max(k for k, p in enumerate(self.plans) if p[0] <= t) if t >= self.plans[0][0] else 0
        ini, f = self.plans[i]
        fi = self.plans[i + 1][0] if i + 1 < len(self.plans) else self.durada
        fons(ctx)
        if i > 0 and t - ini < self.fosa:  # fosa amb el pla anterior
            ini0, f0 = self.plans[i - 1]
            pla(ctx, f0, t - ini0, ini - ini0)
            ctx.push_group(); fons(ctx); pla(ctx, f, t - ini, fi - ini); ctx.pop_group_to_source()
            ctx.paint_with_alpha(inout((t - ini) / self.fosa))
        else:
            pla(ctx, f, t - ini, fi - ini)
        acabat(ctx)
        return s

    def render(self, sortida):
        import os
        tmp = sortida.replace(".mp4", ".tmp.mp4")
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
                               "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                               "-crf", "18", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
        for n in range(int(round(self.durada * FPS))):
            s = self.frame(n / FPS); s.flush()
            ff.stdin.write(bytes(s.get_data()))
        ff.stdin.close()
        if ff.wait() != 0:
            if os.path.exists(tmp):
                os.remove(tmp)
            raise SystemExit(f"ffmpeg ha fallat: {sortida}")
        os.replace(tmp, sortida)

    def fotos(self, temps, prefix):
        for a in temps:
            self.frame(float(a)).write_to_png(f"{prefix}-{a}.png")
