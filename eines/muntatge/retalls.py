"""Retalls de paper a partir de gravats i fotos d'arxiu (substitueixen els dibuixos fets amb formes geomètriques).

fer_retall(font, caixa, nom): retalla la zona (0-1) de la imatge, en treu el fons amb rembg (isnet) i desa
RETALLS/nom.png. retall(nom): superfície cairo amb tinta i paper del canal, vora blanca de paper retallat.
dibuixa(ctx, nom, x, y, alçada, ...): la posa a la pantalla centrada a (x, y), amb ombra i un lleuger moviment.
"""
import os, math
import numpy as np
import cairocffi as cairo
from PIL import Image, ImageFilter
from comu import INK, CREAM

from video import RETALLS
_ses = None
_cache = {}


def fer_retall(font, caixa, nom, llindar=0.5, color=False):
    global _ses
    from rembg import remove, new_session
    if _ses is None:
        _ses = new_session("isnet-general-use")
    os.makedirs(RETALLS, exist_ok=True)
    im = Image.open(font).convert("RGB")
    w, h = im.size
    im = im.crop((int(caixa[0] * w), int(caixa[1] * h), int(caixa[2] * w), int(caixa[3] * h)))
    if max(im.size) > 1600:
        k = 1600 / max(im.size); im = im.resize((int(im.size[0] * k), int(im.size[1] * k)), Image.LANCZOS)
    a = np.asarray(remove(im, session=_ses))[..., 3].astype(np.float32) / 255
    a = (a > llindar).astype(np.uint8) * 255                       # vora neta, com tallada amb tisores
    a = Image.fromarray(a).filter(ImageFilter.MedianFilter(5))
    out = im.convert("RGBA"); out.putalpha(a)
    bb = out.getbbox()
    out.crop(bb).save(f"{RETALLS}/{nom}.png")
    if color:
        open(f"{RETALLS}/{nom}.color", "w").write("1")


def fer_retall_tinta(font, caixa, nom, foscor=0.62, tancament=9, minim=0.02, poligon=None):
    """Per a gravats d'un objecte sol sobre paper blanc (història natural, objectes): la silueta surt de la tinta.

    poligon: llista opcional de punts (0-1 de la caixa) que limita la zona (per a figures dins d'una escena).
    """
    from scipy import ndimage
    from PIL import ImageDraw
    os.makedirs(RETALLS, exist_ok=True)
    im = Image.open(font).convert("RGB")
    w, h = im.size
    im = im.crop((int(caixa[0] * w), int(caixa[1] * h), int(caixa[2] * w), int(caixa[3] * h)))
    if max(im.size) > 1800:
        k = 1800 / max(im.size); im = im.resize((int(im.size[0] * k), int(im.size[1] * k)), Image.LANCZOS)
    g = np.asarray(im.convert("L")).astype(np.float32) / 255
    fons = np.percentile(g, 90)
    tinta = g < fons * foscor
    m = ndimage.binary_closing(tinta, structure=np.ones((tancament, tancament)), iterations=2)
    m = ndimage.binary_fill_holes(m)
    lab, n = ndimage.label(m)
    if n:
        mides = ndimage.sum(m, lab, range(1, n + 1))
        m = np.isin(lab, [i + 1 for i, s in enumerate(mides) if s >= minim * mides.max()])
    m = ndimage.binary_opening(m, structure=np.ones((3, 3)))
    if poligon:
        pm = Image.new("L", im.size, 0)
        ImageDraw.Draw(pm).polygon([(u * im.size[0], v * im.size[1]) for u, v in poligon], fill=255)
        m &= np.asarray(pm) > 0
    a = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
    out = im.convert("RGBA"); out.putalpha(a)
    bb = out.getbbox()
    out.crop(bb).save(f"{RETALLS}/{nom}.png")


def retall(nom, vora=10):
    """Superfície ARGB: imatge tenyida amb la tinta i el paper del canal (si no és en color), amb vora de paper."""
    if (nom, vora) in _cache:
        return _cache[(nom, vora)]
    im = Image.open(f"{RETALLS}/{nom}.png").convert("RGBA")
    im = im.crop(im.getbbox())
    pad = vora + 4
    big = Image.new("RGBA", (im.size[0] + 2 * pad, im.size[1] + 2 * pad), (0, 0, 0, 0)); big.paste(im, (pad, pad))
    arr = np.asarray(big).astype(np.float32) / 255
    al = arr[..., 3]
    if os.path.exists(f"{RETALLS}/{nom}.color"):
        rgb = arr[..., :3]
    else:
        g = (0.3 * arr[..., 0] + 0.59 * arr[..., 1] + 0.11 * arr[..., 2])
        g = np.clip((g - 0.08) / 0.84, 0, 1)
        rgb = np.stack([INK[i] + (CREAM[i] - INK[i]) * g for i in range(3)], -1)
    vora_al = np.asarray(Image.fromarray((al * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2 * vora + 1))) / 255
    res = np.zeros_like(arr)
    res[..., :3] = rgb * al[..., None] + np.array([0.99, 0.985, 0.96]) * (1 - al[..., None])
    res[..., 3] = np.maximum(al, vora_al)
    bgra = np.zeros(res.shape[:2] + (4,), np.uint8)
    a8 = res[..., 3]
    for j, k in ((0, 2), (1, 1), (2, 0)):
        bgra[..., j] = (res[..., k] * a8 * 255).astype(np.uint8)
    bgra[..., 3] = (a8 * 255).astype(np.uint8)
    s = cairo.ImageSurface.create_for_data(bytearray(bgra.tobytes()), cairo.FORMAT_ARGB32, bgra.shape[1], bgra.shape[0])
    _cache[(nom, vora)] = s
    return s


# Boca de cada retall que parla: (u, v) centre de la boca (0-1 del retall), amplada, alçada de la mandíbula
# (fracció de l'alçada del retall) i angle cap on cau la mandíbula (radiants; 0 = avall; positiu = cap a la dreta).
BOQUES = {
    "aristotil": (0.50, 0.445, 0.28, 0.17, 0.0),
    "bacon-bust": (0.65, 0.445, 0.17, 0.10, 0.3),
    "cowley": (0.55, 0.453, 0.16, 0.085, 0.1),
    "galileu": (0.43, 0.305, 0.16, 0.07, 0.0),
    "viviani": (0.25, 0.395, 0.10, 0.06, -0.2),
    "sagredo": (0.38, 0.455, 0.10, 0.06, -0.1),
    "simplicio": (0.49, 0.14, 0.09, 0.03, -0.4),
    "salviati": (0.35, 0.138, 0.09, 0.03, -0.2),
    "mechain": (0.16, 0.405, 0.12, 0.03, 0.2),
    "delambre": (0.255, 0.387, 0.15, 0.035, 0.0),
    "talleyrand-bust": (0.63, 0.595, 0.14, 0.04, 0.0),
}


def dibuixa(ctx, nom, x, y, alcada, t=0.0, entrada=1.0, gir=0.0, balanceig=0.02, mirall=False, obertura=0.0):
    """Posa el retall centrat a (x, y) amb una alçada donada. entrada 0-1: apareix amb un petit rebot.

    obertura 0-1: si el retall té boca (BOQUES), la mandíbula de paper es separa en diagonal cap on mira la cara.
    """
    from comu import spring
    s = retall(nom)
    k = spring(entrada) if entrada < 1 else 1.0
    if k <= 0.001 or alcada * k < 4:
        return
    esc = alcada / s.get_height() * k
    sw, sh = s.get_width(), s.get_height()
    ctx.save(); ctx.translate(x, y); ctx.rotate(gir + balanceig * math.sin(t * 1.7 + x * 0.01))
    ctx.scale(-esc if mirall else esc, esc)
    ctx.translate(-sw / 2, -sh / 2)
    ctx.save(); ctx.translate(8 / esc, 10 / esc); ctx.set_source_rgba(*INK, 0.28); ctx.mask_surface(s, 0, 0); ctx.restore()
    if obertura > 0.02 and nom in BOQUES:
        u, v, a, al, ang = BOQUES[nom]
        bx, by, bw, bh = u * sw, v * sh, a * sw, al * sh

        def mandibula():
            ctx.move_to(bx - bw / 2, by - bh * 0.05)
            ctx.curve_to(bx - bw / 6, by + bh * 0.10, bx + bw / 6, by + bh * 0.10, bx + bw / 2, by - bh * 0.05)
            ctx.line_to(bx + bw * 0.42, by + bh); ctx.line_to(bx - bw * 0.42, by + bh); ctx.close_path()
        # cara sense la mandíbula
        ctx.save(); ctx.rectangle(0, 0, sw, sh); mandibula(); ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ctx.clip()
        ctx.set_source_surface(s, 0, 0); ctx.get_source().set_filter(cairo.FILTER_GOOD); ctx.paint(); ctx.restore()
        # forat de la boca
        mandibula(); ctx.set_source_rgb(*INK); ctx.fill()
        # mandíbula desplaçada
        d = obertura * bh * 0.17
        ctx.save(); ctx.translate(d * math.sin(ang), d * math.cos(ang)); mandibula(); ctx.clip()
        ctx.set_source_surface(s, 0, 0); ctx.get_source().set_filter(cairo.FILTER_GOOD); ctx.paint(); ctx.restore()
    else:
        ctx.set_source_surface(s, 0, 0); ctx.get_source().set_filter(cairo.FILTER_GOOD); ctx.paint()
    ctx.restore()
