"""Retalls amb màscara feta a mà (elipses i polígons en coordenades 0-1 de la imatge sencera)."""
from PIL import Image, ImageDraw, ImageFilter
import sys
from retalls import RETALLS


def fer(font, nom, elipses=(), poligons=(), caixa=None, color=True):
    im = Image.open(font).convert("RGB")
    W, H = im.size
    m = Image.new("L", im.size, 0); d = ImageDraw.Draw(m)
    for cx, cy, rx, ry in elipses:
        d.ellipse([(cx - rx) * W, (cy - ry) * H, (cx + rx) * W, (cy + ry) * H], fill=255)
    for p in poligons:
        d.polygon([(u * W, v * H) for u, v in p], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(2))
    out = im.convert("RGBA"); out.putalpha(m)
    if caixa:
        out = out.crop((int(caixa[0] * W), int(caixa[1] * H), int(caixa[2] * W), int(caixa[3] * H)))
    out = out.crop(out.getbbox())
    if max(out.size) > 1600:
        k = 1600 / max(out.size); out = out.resize((int(out.width * k), int(out.height * k)), Image.LANCZOS)
    out.save(f"{RETALLS}/{nom}.png")
    if color:
        open(f"{RETALLS}/{nom}.color", "w").write("1")
