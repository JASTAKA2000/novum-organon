"""Prova: Bacon de paper. Cap retallat del gravat de Bannerman (1784, Wellcome Collection, CC BY 4.0)
sobre un cos dibuixat amb codi, amb boques de paper sincronitzades amb la veu (Rhubarb Lip Sync, formes A-H i X).
Mandíbula tallada en diagonal: gira des de darrere (l'orella) i s'obre cap a on mira la cara.
Ús: python3 bacon_diagonal.py fotos 1 4   |   python3 bacon_boca.py video sortida.mp4
"""
import math, sys, subprocess, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import cairocffi as cairo
sys.path.insert(0, os.path.dirname(__file__))
import escena as E

import json
W, H, FPS = 1920, 1080, 24
AUDIO = '/home/claude/veu001/prova.wav'
BOQUES = json.load(open('/home/claude/veu001/boques.json'))['mouthCues']
INICI = 1.2                                             # la veu comença quan el personatge ja ha entrat
DUR = INICI + BOQUES[-1]['end'] + 0.6
SRC = '/home/claude/arxiu/001/I2-bacon-bannerman-1784.jpg'

# ---------- retall del cap (coordenades del retall de prova ×3) ----------
im = Image.open(SRC).convert('L')
IW, IH = im.size
ox, oy = int(IW * 0.30), int(IH * 0.12)
poly = [(0,270),(20,240),(70,200),(95,140),(150,112),(210,115),(235,140),(245,200),(280,250),(282,295),
        (245,305),(214,330),(211,368),(240,392),(255,400),(260,440),(225,470),(150,478),(60,465),(10,420),(5,370),(30,330),(25,300),(0,290)]
poly = [(ox + x * 3, oy + y * 3) for x, y in poly]
xs, ys = [p[0] for p in poly], [p[1] for p in poly]
bx0, by0, bx1, by1 = min(xs) - 40, min(ys) - 40, max(xs) + 40, max(ys) + 40
crop = im.crop((bx0, by0, bx1, by1))
poly = [(x - bx0, y - by0) for x, y in poly]
mask = Image.new('L', crop.size, 0); ImageDraw.Draw(mask).polygon(poly, fill=255)
vora = mask.filter(ImageFilter.MaxFilter(25))          # vora blanca de paper retallat
# gris → tinta sèpia sobre paper
g = np.asarray(crop, np.float32) / 255.0
ink = np.array(E.INK) * 255; pap = np.array(E.PAPER) * 255
rgb = (ink[None, None, :] * (1 - g[..., None]) + pap[None, None, :] * g[..., None])
m = np.asarray(mask) > 0; v = np.asarray(vora) > 0
out = np.zeros((*g.shape, 4), np.uint8)
out[v, :3] = 252; out[v, 3] = 255                      # paper blanc
out[m, :3] = rgb[m].astype(np.uint8); out[m, 3] = 255
JAW = 352 * 3 + oy - by0                                # línia de la boca
def peca(y0, y1):
    a = out.copy(); a[:y0] = 0; a[y1:] = 0
    s = 0.42                                            # escala del cap a la pantalla
    pil = Image.fromarray(a, 'RGBA').resize((int(a.shape[1] * s), int(a.shape[0] * s)), Image.LANCZOS)
    b = np.asarray(pil).copy()
    bgra = b[..., [2, 1, 0, 3]].copy()
    alpha = bgra[..., 3:4].astype(np.float32) / 255
    bgra[..., :3] = (bgra[..., :3] * alpha).astype(np.uint8)   # cairo vol alfa premultiplicat
    return cairo.ImageSurface.create_for_data(bytearray(bgra.tobytes()), cairo.FORMAT_ARGB32, b.shape[1], b.shape[0]), s
# ---------- tall en diagonal: la mandíbula gira des de darrere (orella) cap a on mira la cara ----------
MIRA = 1                                                # 1: la cara mira a la dreta; -1: a l'esquerra
def U(x, y): return (ox + x * 3 - bx0, oy + y * 3 - by0)   # unitats del retall → píxels del retall
PIVOT, BOCA = U(158, 348), U(206, 354)                  # comissura de darrere (gir) i punt de davant de la boca
def peca_linia(sota):
    hh, ww = out.shape[:2]
    yy, xx = np.mgrid[0:hh, 0:ww]
    (x0, y0), (x1, y1) = PIVOT, BOCA
    costat = (x1 - x0) * (yy - y0) - (y1 - y0) * (xx - x0) > 0      # > 0: per sota de la línia
    a = out.copy(); a[costat != sota] = 0
    s = 0.42
    pil = Image.fromarray(a, 'RGBA').resize((int(a.shape[1] * s), int(a.shape[0] * s)), Image.LANCZOS)
    b = np.asarray(pil).copy(); bgra = b[..., [2, 1, 0, 3]].copy()
    al = bgra[..., 3:4].astype(np.float32) / 255
    bgra[..., :3] = (bgra[..., :3] * al).astype(np.uint8)
    return cairo.ImageSurface.create_for_data(bytearray(bgra.tobytes()), cairo.FORMAT_ARGB32, b.shape[1], b.shape[0]), s
dalt, S = peca_linia(False)
baix, _ = peca_linia(True)
sencer, _ = peca(0, out.shape[0])                       # cap sencer (boca tancada)
_vora = out.copy(); out[~m] = 0                         # sense la vora de paper: l'interior no ha de sortir de la cara
cara, _ = peca(0, out.shape[0]); out = _vora
PV = (PIVOT[0] * S, PIVOT[1] * S); BC = (BOCA[0] * S, BOCA[1] * S)
CW, CH = dalt.get_width(), dalt.get_height()
coll = (CW * 0.5, (472 * 3 + oy - by0) * S)             # punt on el cap s'uneix al cos
jaw_y = JAW * S

def paper_bg():
    rng = np.random.default_rng(11)
    n = np.kron(rng.normal(0, 1, (H // 4, W // 4)).astype(np.float32), np.ones((4, 4), np.float32))
    a = np.zeros((H, W, 4), np.uint8)
    for i, c in enumerate(reversed(E.PAPER)):
        a[..., i] = np.clip(c * 255 + n * 4, 0, 255).astype(np.uint8)
    a[..., 3] = 255
    return cairo.ImageSurface.create_for_data(bytearray(a.tobytes()), cairo.FORMAT_ARGB32, W, H)
PAPER = paper_bg()

# boca: forma de Rhubarb → (obertura de la mandíbula en px, amplada relativa de la boca)
# Boca de recanvi (com els retallables): el cap no es parteix; només canvia l'enganxina de la boca.
# forma → (alçada de la boca en px, amplada relativa)
# forma → (angle d'obertura de la mandíbula en radians, mostra llengua)
FORMES = {'X': (0, 0), 'A': (0, 0), 'B': (0.20, 0), 'C': (0.42, 1), 'D': (0.60, 1), 'E': (0.36, 0),
          'F': (0.22, 0), 'G': (0.14, 0), 'H': (0.42, 1)}
def forma(t):
    tt = t - INICI
    for q in BOQUES:
        if q['start'] <= tt < q['end']:
            return q['value']
    return 'X'
def boca(t):
    """Obertura i amplada suavitzades (mitjana de 2 fotogrames) i forma actual."""
    o0, l0 = FORMES[forma(t)]; o1, _ = FORMES[forma(t - 1 / FPS)]
    return 0.65 * o0 + 0.35 * o1, l0, forma(t)

def interior(ctx, ang, llengua, f):
    """Interior fosc de la boca, dents de dalt i llengua, retallat a la silueta original del cap."""
    if ang < 0.004:
        return
    ctx.push_group()
    llarg = math.hypot(BC[0] - PV[0], BC[1] - PV[1]) * 1.6
    d = ((BC[0] - PV[0]) / llarg * 1.6, (BC[1] - PV[1]) / llarg * 1.6)      # direcció de la línia (unitària)
    fi = (PV[0] + d[0] * llarg, PV[1] + d[1] * llarg)
    ca, sa = math.cos(ang * MIRA), math.sin(ang * MIRA)
    gir = (PV[0] + (fi[0] - PV[0]) * ca - (fi[1] - PV[1]) * sa, PV[1] + (fi[0] - PV[0]) * sa + (fi[1] - PV[1]) * ca)
    ctx.move_to(*PV); ctx.line_to(*fi); ctx.line_to(*gir); ctx.close_path()
    ctx.set_source_rgb(0.20, 0.06, 0.05); ctx.fill()
    if False:                                           # sense dents: a mida real semblaven una cigarreta
        n = (-d[1] * MIRA, d[0] * MIRA)                 # cap avall de la línia
        a0, a1 = 0.25, 0.95
        p = [(PV[0] + d[0] * llarg * a / 1.6, PV[1] + d[1] * llarg * a / 1.6) for a in (a0, a1)]
        g = 6
        ctx.move_to(*p[0]); ctx.line_to(*p[1]); ctx.line_to(p[1][0] + n[0] * g, p[1][1] + n[1] * g)
        ctx.line_to(p[0][0] + n[0] * g, p[0][1] + n[1] * g); ctx.close_path()
        ctx.set_source_rgb(0.98, 0.97, 0.92); ctx.fill()
    if llengua:
        c = (PV[0] + d[0] * llarg * 0.55, PV[1] + d[1] * llarg * 0.55)
        obert = math.hypot(c[0] - PV[0], c[1] - PV[1]) * math.sin(ang)
        ctx.save(); ctx.translate(c[0], c[1] + obert * 0.75); ctx.rotate(math.atan2(d[1], d[0]) + ang)
        ctx.scale(14, max(3, obert * 0.35)); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(0.62, 0.22, 0.20); ctx.fill()
    ctx.pop_group_to_source(); ctx.mask_surface(cara, 0, 0)

def cos(ctx, cx, cy, t, braç):
    """Cos de dibuix: jupó negre, mànigues i un llibre."""
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    # cames
    for dx in (-45, 45):
        ctx.move_to(cx + dx, cy + 250); ctx.line_to(cx + dx * 1.1, cy + 420)
        ctx.set_source_rgb(*E.INK); ctx.set_line_width(34); ctx.stroke()
        ctx.save(); ctx.translate(cx + dx * 1.1 + (20 if dx > 0 else -20), cy + 430); ctx.scale(1.6, 0.7)
        ctx.arc(0, 0, 22, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgb(*E.INK); ctx.fill()
    # jupó (trapezi arrodonit)
    ctx.move_to(cx - 95, cy); ctx.curve_to(cx - 130, cy + 120, cx - 120, cy + 230, cx - 85, cy + 270)
    ctx.line_to(cx + 85, cy + 270); ctx.curve_to(cx + 120, cy + 230, cx + 130, cy + 120, cx + 95, cy)
    ctx.close_path(); E.stroke_fill(ctx, (0.16, 0.14, 0.13), E.INK, 7)
    # botons i cinturó
    ctx.set_source_rgb(*E.ORANGE)
    for k in range(5):
        ctx.arc(cx, cy + 40 + k * 40, 7, 0, 2 * math.pi); ctx.fill()
    ctx.rectangle(cx - 112, cy + 205, 224, 22); E.stroke_fill(ctx, E.ORANGE, E.INK, 5)
    # braç esquerre penjant
    ctx.move_to(cx - 100, cy + 20); ctx.curve_to(cx - 150, cy + 110, cx - 150, cy + 170, cx - 135, cy + 220)
    ctx.set_source_rgb(*E.INK); ctx.set_line_width(40); ctx.stroke()
    ctx.arc(cx - 135, cy + 228, 18, 0, 2 * math.pi); E.stroke_fill(ctx, E.PAPER, E.INK, 5)
    # braç dret que aixeca el llibre
    a = -0.2 - 1.1 * braç
    ex, ey = cx + 100 + 110 * math.cos(a + 1.3), cy + 20 + 110 * math.sin(a + 1.3) * 0.6
    hx, hy = ex + 100 * math.cos(a), ey + 100 * math.sin(a)
    ctx.move_to(cx + 100, cy + 20); ctx.line_to(ex, ey); ctx.line_to(hx, hy)
    ctx.set_source_rgb(*E.INK); ctx.set_line_width(40); ctx.stroke()
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(a * 0.3)
    ctx.rectangle(-55, -78, 110, 150); E.stroke_fill(ctx, E.BLUE, E.INK, 6)       # llibre
    ctx.rectangle(-40, -55, 80, 30); E.stroke_fill(ctx, E.PAPER, E.INK, 3)
    ctx.restore()
    ctx.arc(hx, hy, 18, 0, 2 * math.pi); E.stroke_fill(ctx, E.PAPER, E.INK, 5)

def frame(t):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
    ctx.set_source_surface(PAPER); ctx.paint()
    # fons: cercle taronja i línia de terra
    ctx.arc(W * 0.5, 560, 380, 0, 2 * math.pi); E.stroke_fill(ctx, E.ORANGE, E.INK, 6)
    ctx.move_to(0, 960); ctx.line_to(W, 960); ctx.set_source_rgb(*E.INK); ctx.set_line_width(6); ctx.stroke()
    # entrada amb rebot
    p = min(max((t - 0.1) / 0.9, 0), 1); pop = 1 + 2.2 * (p - 1) ** 3 + 1.2 * (p - 1) ** 2 if p < 1 else 1
    cx, cy = W * 0.5, 540 + (1 - pop) * 500
    braç = 0.5 + 0.5 * math.sin(max(t - 2.0, 0) * 1.6 - 1.57) if t > 2.0 else 0
    sq = 1 + 0.025 * math.sin(t * 5.2)                     # respiració
    ctx.save(); ctx.translate(cx, cy + 270); ctx.scale(1 / sq, sq); ctx.translate(-cx, -cy - 270)
    cos(ctx, cx, cy, t, braç)
    ctx.restore()
    # cap: inclinació de titella i mandíbula
    tilt = 0.06 * math.sin(t * 2.3) + 0.03 * math.sin(t * 5.1)
    ang, llengua, f = boca(t)
    ctx.save(); ctx.translate(cx, cy + 15 - 4 * math.sin(t * 5.2)); ctx.rotate(tilt)
    ctx.translate(-coll[0], -coll[1])
    # ombra plana de paper
    def mandibula():
        ctx.translate(*PV); ctx.rotate(ang * MIRA); ctx.translate(-PV[0], -PV[1])
    ctx.save(); ctx.translate(8, 10); ctx.set_source_rgba(*E.INK, 0.25); ctx.mask_surface(dalt, 0, 0); ctx.restore()
    ctx.save(); ctx.translate(8, 10); mandibula(); ctx.set_source_rgba(*E.INK, 0.25); ctx.mask_surface(baix, 0, 0); ctx.restore()
    interior(ctx, ang, llengua, f)
    if ang < 0.004:                                     # tancada: el cap sencer, sense costura
        ctx.set_source_surface(sencer, 0, 0); ctx.paint()
    else:
        ctx.save(); mandibula(); ctx.set_source_surface(baix, 0, 0); ctx.paint(); ctx.restore()
        ctx.set_source_surface(dalt, 0, 0); ctx.paint()
    ctx.restore()
    # rètol (només nom i dates)
    if t > 1.0:
        a = min((t - 1.0) / 0.3, 1)
        ctx.select_font_face('NOArxiuNegre'); ctx.set_font_size(54)
        ctx.move_to(120, 150); ctx.text_path('Francis Bacon'); ctx.set_source_rgba(*E.INK, a); ctx.fill()
        ctx.select_font_face('NOArxiuAmple'); ctx.set_font_size(40)
        ctx.move_to(120, 205); ctx.text_path('1561–1626'); ctx.set_source_rgba(*E.BLUE, a); ctx.fill()
    return s

if __name__ == '__main__':
    if sys.argv[1] == 'fotos':
        for a in sys.argv[2:]:
            frame(float(a)).write_to_png(f'diag-{a}.png')
    else:
        out = sys.argv[2]; tmp = out.replace('.mp4', '.tmp.mp4')
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}',
                               '-r', str(FPS), '-i', '-', '-itsoffset', str(INICI), '-i', AUDIO,
                               '-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '160k',
                               '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
        for i in range(int(DUR * FPS)):
            f = frame(i / FPS); f.flush(); ff.stdin.write(bytes(f.get_data()))
        ff.stdin.close()
        if ff.wait() == 0: os.replace(tmp, out)
