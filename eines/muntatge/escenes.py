"""Peces comunes dels vídeos 002 i 003 (el pla inclinat; el metre): retalls que parlen, esquemes i targetes.

Regles del canal: personatges i objectes surten d'imatges d'arxiu; només es dibuixen esquemes (línies, regles,
caixes, rètols). Aristòtil i Bacon sempre a la mateixa alçada; cap fletxa ni escala que vagi de l'un a l'altre.
Colors fixos: Galileu i el pla, BLUE; Aristòtil i el medi, ORANGE.
"""
import math
import os
import sys
import cairocffi as cairo
from comu import *
from retalls import dibuixa
import temps

GREEN = (0.24, 0.55, 0.34)
GREY = (0.55, 0.52, 0.47)


# ---------- personatges ----------
import comu as _comu


def ara():
    """Temps absolut dins del bloc (per sincronitzar la boca amb la veu)."""
    return _comu.TABS

def aristotil(ctx, x, y, h, t, obre=0.0, entrada=1.0):
    dibuixa(ctx, "aristotil", x, y, h, t, entrada, balanceig=0.01, obertura=obre)


def figura(ctx, nom, x, y, h, t, obre=0.0, entrada=1.0, mirall=False):
    dibuixa(ctx, nom, x, y, h, t, entrada, balanceig=0.012, obertura=obre, mirall=mirall)


# ---------- peces d'esquema ----------
def targeta(ctx, x, y, w, h, linies, k=1.0, color=INK, mida=48, gir=-0.02, fons_=CREAM):
    """Targeta de paper amb línies de text centrades."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.rotate(gir); ctx.scale(k, k)
    ctx.rectangle(-w / 2 + 10, -h / 2 + 12, w, h); ctx.set_source_rgba(*INK, 0.22); ctx.fill()
    ctx.rectangle(-w / 2, -h / 2, w, h); stroke_fill(ctx, fons_, INK, 5, volum=False)
    n = len(linies)
    for i, l in enumerate(linies):
        c = color
        if isinstance(l, tuple):
            l, c = l
        text(ctx, l, 0, -(n - 1) * mida * 0.65 + i * mida * 1.3 + mida * 0.35, mida, c)
    ctx.restore()


def regle(ctx, x, y, w, pas, color, k=1.0, gir=0.0):
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.rotate(gir); ctx.scale(k, 1)
    ctx.rectangle(-w / 2, -40, w, 80); stroke_fill(ctx, color, INK, 5)
    n = int(w / pas)
    for i in range(n + 1):
        xx = -w / 2 + i * pas
        ll = 40 if i % 5 == 0 else 22
        ctx.move_to(xx, -40); ctx.line_to(xx, -40 + ll); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def regles(ctx, cx, cy, t, p=1.0):
    """Dos regles amb divisions que no coincideixen (incommensurables)."""
    regle(ctx, cx, cy - 60, 1100, 46, ORANGE, ease(p))
    regle(ctx, cx, cy + 60, 1100, 63.5, BLUE, ease(p - 0.2))


def diana(ctx, x, y, r, k=1.0, estat=None, color=GREEN):
    """estat: None, 'llum' (s'encén), 'ratlla' (ratllada), 'pregunta'."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    for i, rr in enumerate((r, r * 0.66, r * 0.33)):
        ctx.arc(0, 0, rr, 0, 2 * math.pi)
        stroke_fill(ctx, color if i % 2 == 0 else CREAM, INK, 5, volum=False)
    if estat == "llum":
        for i in range(12):
            a = i * math.pi / 6
            ctx.move_to(1.15 * r * math.cos(a), 1.15 * r * math.sin(a)); ctx.line_to(1.45 * r * math.cos(a), 1.45 * r * math.sin(a))
        ctx.set_source_rgb(*ORANGE); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    elif estat == "ratlla":
        ctx.move_to(-r * 1.1, r * 1.1); ctx.line_to(r * 1.1, -r * 1.1)
        ctx.set_source_rgb(*INK); ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    elif estat == "pregunta":
        text(ctx, "?", 0, r * 0.35, r * 1.1, INK, contorn=CREAM)
    ctx.restore()


def pila(ctx, x, y, n, t, k=1.0, desordre=0.0, enfonsa=0.0, color=CREAM):
    """Pila de fulls de paper (casos, fets recollits)."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y + enfonsa * 120); ctx.scale(k, k)
    for i in range(n):
        g = (math.sin(i * 2.3) * 0.08 + desordre * math.sin(i * 1.7 + 1) * 0.5)
        dx = desordre * 60 * math.sin(i * 3.1)
        ctx.save(); ctx.translate(dx, -i * 16); ctx.rotate(g)
        ctx.rectangle(-120, -60, 240, 120); stroke_fill(ctx, color, INK, 4, volum=False)
        for j in range(3):
            ctx.move_to(-90, -30 + j * 28); ctx.line_to(60 - 30 * (j % 2), -30 + j * 28)
        ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(4); ctx.stroke()
        ctx.restore()
    ctx.restore()
    if enfonsa > 0:
        ctx.rectangle(x - 260, y + 40, 520, 140); ctx.set_source_rgba(0.42, 0.33, 0.22, 0.85 * min(1, enfonsa * 2))
        ctx.fill()


def fletxa(ctx, x0, y0, x1, y1, p=1.0, color=INK, gruix=8):
    p = clamp(p)
    if p <= 0:
        return
    x1, y1 = x0 + (x1 - x0) * p, y0 + (y1 - y0) * p
    ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.set_source_rgb(*color); ctx.set_line_width(gruix)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    a = math.atan2(y1 - y0, x1 - x0)
    for s in (-1, 1):
        ctx.move_to(x1, y1); ctx.line_to(x1 - 30 * math.cos(a + s * 0.5), y1 - 30 * math.sin(a + s * 0.5))
    ctx.stroke()


def ratlla(ctx, x0, y0, x1, y1, p, color=ORANGE):
    if p <= 0:
        return
    p = clamp(p)
    ctx.move_to(x0, y0); ctx.line_to(x0 + (x1 - x0) * p, y0 + (y1 - y0) * p)
    ctx.set_source_rgb(*color); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


def peces(ctx, cx, cy, sep, t, k=1.0, noms=("LOGIC", "PHYSICS", "LIFE", "SOUL")):
    """Quatre peces d'un sistema que encaixen (sep=0) o se separen (sep=1)."""
    if k <= 0.01:
        return
    cols = (ORANGE, (0.85, 0.62, 0.30), (0.80, 0.52, 0.38), (0.88, 0.70, 0.45))
    for i, nom in enumerate(noms):
        ix, iy = i % 2, i // 2
        dx, dy = (ix - 0.5) * 2, (iy - 0.5) * 2
        x = cx + (ix - 0.5) * 300 + dx * sep * 160
        y = cy + (iy - 0.5) * 200 + dy * sep * 120
        ctx.save(); ctx.translate(x, y); ctx.rotate(sep * 0.25 * dx * dy); ctx.scale(k, k)
        ctx.rectangle(-148, -98, 296, 196); stroke_fill(ctx, cols[i], INK, 5)
        text(ctx, nom, 0, 16, 40, INK, contorn=CREAM)
        ctx.restore()


def isis(ctx, x, y, any_, k=1.0):
    targeta(ctx, x, y, 320, 420, [("ISIS", INK), ("", INK), (any_, BLUE)], k, mida=64, gir=0.03 * math.sin(x))


def fosa_in(t, a=0.0, d=0.4):
    return ease((t - a) / d)


# ---------- execució comuna ----------
def executa(bloc, ancores, nom_curt):
    plans = temps.plans(bloc, ancores)
    try:
        dur = temps.durada_bloc(bloc)
    except Exception:
        dur = temps.durada_audio(bloc) + 0.6
    b = Bloc(dur, plans)
    if len(sys.argv) > 1 and sys.argv[1] == "fotos":
        for a in sys.argv[2:]:
            b.frame(float(a)).write_to_png(f"/tmp/{nom_curt}-{a}.png")
    elif len(sys.argv) > 1 and sys.argv[1] == "plans":
        for t0, f in plans:
            print(round(t0, 2), f.__name__)
        print("durada", round(dur, 2))
    else:
        b.render(sys.argv[2])
    return b


# ---------- peces del vídeo 002 ----------
BRONZE = (0.72, 0.50, 0.25)
WOOD = (0.78, 0.62, 0.40)
WATER = (0.55, 0.70, 0.88)
GOLD = (0.88, 0.70, 0.22)
COPPER = (0.78, 0.42, 0.25)


def bola(ctx, x, y, r, color=BRONZE):
    ctx.arc(x, y, r, 0, 2 * math.pi); stroke_fill(ctx, color, INK, max(3, r * 0.12))


def lamina(ctx, nom, caixa, marc, t=0.0, zoom=0.04, d=8.0):
    """Gravat com a làmina sobre el paper, amb un lleuger moviment de càmera (Ken Burns)."""
    x0, y0, x1, y1 = caixa
    dx, dy = (x1 - x0) * zoom, (y1 - y0) * zoom
    arxiu(ctx, nom, clamp(t / d), caixa, (x0 + dx, y0 + dy, x1 - dx, y1 - dy), marc=marc)


def ple(ctx, nom, caixa, t=0.0, zoom=0.06, d=8.0):
    """Gravat a tota la pantalla, amb moviment lent."""
    x0, y0, x1, y1 = caixa
    dx, dy = (x1 - x0) * zoom, (y1 - y0) * zoom
    arxiu(ctx, nom, clamp(t / d), caixa, (x0 + dx, y0 + dy, x1 - dx, y1 - dy))


def linia_anys(ctx, anys, y, p, x0=260, x1=1660, colors=None, actius=None):
    """Línia del temps amb els anys; actius: quants n'hi ha d'encesos (float)."""
    ratlla(ctx, x0, y, x1, y, ease(p / 0.6), INK)
    n = len(anys)
    for i, a in enumerate(anys):
        x = x0 + (x1 - x0) * (i / (n - 1) if n > 1 else 0.5)
        q = p - 0.3 - i * 0.35 if actius is None else (1.0 if i < actius else 0.0)
        if q <= 0:
            continue
        ctx.arc(x, y, 16 * spring(q / 0.3), 0, 2 * math.pi); stroke_fill(ctx, (colors or {}).get(a, CREAM), INK, 4)
        retol(ctx, a, x, y - 80, q, 46, (colors or {}).get(a, INK) if colors else INK)
    return [x0 + (x1 - x0) * (i / (n - 1) if n > 1 else 0.5) for i in range(n)]


LLOCS = {"Pisa": (980, 640), "Florence": (1050, 610), "Padua": (1060, 470), "Venice": (1110, 465),
         "Leiden": (760, 150), "Valencia": (420, 820), "Rome": (1120, 760)}


ITALIA = {"Pisa": (700, 720), "Florence": (900, 660), "Padua": (1080, 330), "Venice": (1260, 320)}


def mapa(ctx, p, llocs, ruta=None, pr=0.0, color=BLUE, coords=None):
    """Esquema d'Europa (no és un mapa exacte): punts i noms de ciutats, i una ruta que es dibuixa."""
    ctx.save()
    ctx.set_source_rgba(*SEPIA, 0.25); ctx.set_line_width(3)
    for k in range(9):  # retícula de mapa antic
        ctx.move_to(200 + k * 190, 60); ctx.line_to(200 + k * 190, 1020)
        ctx.move_to(200, 60 + k * 120); ctx.line_to(1720, 60 + k * 120)
    ctx.stroke(); ctx.restore()
    for i, n in enumerate(llocs):
        x, y = (coords or LLOCS)[n]; q = p - i * 0.15
        if q <= 0:
            continue
        ctx.arc(x, y, 14 * spring(q / 0.3), 0, 2 * math.pi); stroke_fill(ctx, CREAM, INK, 4)
        text(ctx, n.upper(), x, y - 30, 40, INK, contorn=CREAM)
    if ruta:
        for (a, b) in zip(ruta, ruta[1:]):
            (xa, ya), (xb, yb) = (coords or LLOCS)[a], (coords or LLOCS)[b]
            fletxa(ctx, xa, ya, xb, yb, pr, color, 9)


def pla_inclinat(ctx, x, y, llarg, alt, p=1.0, bola_s=None, color=WOOD, canal=True):
    """Tauló inclinat: extrem baix a (x, y), puja fins a (x - llarg, y - alt). bola_s 0-1: posició (0 = dalt)."""
    if p <= 0:
        return
    k = ease(p)
    xa, ya = x - llarg * k, y - alt * k
    ctx.move_to(x, y); ctx.line_to(xa, ya); ctx.line_to(xa, ya + 34); ctx.line_to(x, y + 34); ctx.close_path()
    stroke_fill(ctx, color, INK, 5)
    if canal:
        ctx.move_to(x - 6, y + 8); ctx.line_to(xa + 6, ya + 8); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.move_to(xa, ya + 34); ctx.line_to(xa, y + 34); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()  # suport
    if bola_s is not None and p >= 1:
        s = clamp(bola_s)
        bx, by = xa + (x - xa) * s, ya + (y - ya) * s
        bola(ctx, bx, by - 22, 22)


def got(ctx, x, y, nivell, w=110, h=150):
    ctx.rectangle(x - w / 2, y - h, w, h); ctx.set_source_rgba(*CREAM, 0.6); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    nh = h * clamp(nivell)
    if nh > 1:
        ctx.rectangle(x - w / 2 + 4, y - nh, w - 8, nh - 3); ctx.set_source_rgb(*WATER); ctx.fill()


def rajoli(ctx, x, y0, y1, actiu, t):
    if not actiu:
        return
    ctx.move_to(x, y0)
    for k in range(12):
        yy = y0 + (y1 - y0) * (k + 1) / 12
        ctx.line_to(x + 3 * math.sin(t * 20 + k), yy)
    ctx.set_source_rgb(*WATER); ctx.set_line_width(6); ctx.stroke()


def balanca(ctx, x, y, inclina=0.0, k=1.0, plats=(None, None)):
    """Balança de dos plats; inclina >0 baixa el plat dret. plats: funcions per dibuixar a sobre de cada plat."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ctx.move_to(0, 0); ctx.line_to(0, 260); ctx.move_to(-90, 260); ctx.line_to(90, 260)
    ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    a = 0.25 * inclina
    for s in (-1, 1):
        px, py = s * 260 * math.cos(a), s * 260 * math.sin(a)
        ctx.move_to(px, py); ctx.line_to(px - 70, py + 140); ctx.move_to(px, py); ctx.line_to(px + 70, py + 140)
        ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
        ctx.move_to(px - 95, py + 140); ctx.curve_to(px - 60, py + 185, px + 60, py + 185, px + 95, py + 140); ctx.close_path()
        stroke_fill(ctx, BRONZE, INK, 4)
        f = plats[0 if s < 0 else 1]
        if f:
            ctx.save(); ctx.translate(px, py + 140); f(ctx); ctx.restore()
    ctx.move_to(-260 * math.cos(a), -260 * math.sin(a)); ctx.line_to(260 * math.cos(a), 260 * math.sin(a))
    ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
    ctx.arc(0, 0, 16, 0, 2 * math.pi); stroke_fill(ctx, BRONZE, INK, 4)
    ctx.restore()


def pregunta(ctx, x, y, mida, p, color=BLUE):
    if p <= 0:
        return
    k = spring(p / 0.35)
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); text(ctx, "?", 0, mida * 0.35, mida, color, contorn=CREAM); ctx.restore()


def segell(ctx, x, y, s, p, mida=60, color=ORANGE, gir=-0.12):
    """Segell que cau: rectangle amb text."""
    if p <= 0:
        return
    k = 1 + 1.5 * (1 - ease(p / 0.25))
    ctx.save(); ctx.translate(x, y); ctx.rotate(gir); ctx.scale(k, k)
    ctx.select_font_face("NOArxiuNegre"); ctx.set_font_size(mida)
    w = ctx.text_extents(s)[4] + mida
    ctx.rectangle(-w / 2, -mida * 0.9, w, mida * 1.8); ctx.set_source_rgb(*color); ctx.set_line_width(8); ctx.stroke()
    text(ctx, s, 0, mida * 0.36, mida, color)
    ctx.restore()


def caixa_buida(ctx, x, y, w, h, k=1.0):
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ctx.rectangle(-w / 2, -h / 2, w, h); ctx.set_source_rgba(*CREAM, 0.5); ctx.fill_preserve()
    ctx.set_dash([18, 12]); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke(); ctx.set_dash([])
    ctx.restore()


def caiguda(ctx, x, y0, y1, s, r, color=BRONZE):
    """Bola en caiguda accelerada: s 0-1 de temps, posició ∝ s²."""
    yy = y0 + (y1 - y0) * clamp(s) ** 2
    bola(ctx, x, yy, r, color)
    return yy


def medi(ctx, x0, y0, x1, y1, densitat, t, esborra=0.0):
    """Traços taronja del medi (aire o aigua) que s'aparten; esborra 0-1 els fa desaparèixer."""
    import random
    rnd = random.Random(int(x0 * 7 + y0))
    n = int(densitat * 60)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        if rnd.random() < esborra:
            continue
        x = x0 + rnd.random() * (x1 - x0); y = y0 + rnd.random() * (y1 - y0)
        dx = 14 * math.sin(t * 2 + i)
        ctx.move_to(x + dx, y); ctx.line_to(x + dx + 26, y + 4)
        ctx.set_source_rgba(*ORANGE, 0.75); ctx.set_line_width(5); ctx.stroke()


def lupa(ctx, x, y, r, k=1.0):
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.set_source_rgba(0.9, 0.95, 1.0, 0.25); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke()
    ctx.move_to(r * 0.72, r * 0.72); ctx.line_to(r * 1.45, r * 1.45); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()


def cadira(ctx, x, y, h, k, color, rotol, ico=None):
    """Càtedra de fusta (bloc 3)."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(1, k)
    ctx.rectangle(-160, -h, 320, h); stroke_fill(ctx, color, INK, 6)
    ctx.rectangle(-200, -h - 40, 400, 40); stroke_fill(ctx, WOOD, INK, 6)
    ctx.restore()
    if k > 0.6:
        retol(ctx, rotol, x, y + 70, (k - 0.6) / 0.4, 44, INK)


def quadrats(ctx, x, y, n, costat, k=1.0, colors=(BLUE, ORANGE)):
    """n×n quadradets (a la manera d'Euclides): el quadrat construït sobre el segment n."""
    for i in range(n):
        for j in range(n):
            q = k * n * n - (i * n + j)
            if q <= 0:
                continue
            s = costat * min(1, q)
            ctx.rectangle(x + i * costat, y - (j + 1) * costat, s - 4, s - 4)
            stroke_fill(ctx, colors[(i + j) % 2], INK, 3, volum=False)


def ok(ctx, x, y, s=80, color=BLUE):
    """Marca de comprovació dibuixada (la font del canal no té el signe)."""
    ctx.move_to(x - s * 0.5, y); ctx.line_to(x - s * 0.1, y + s * 0.4); ctx.line_to(x + s * 0.6, y - s * 0.5)
    ctx.set_source_rgb(*CREAM); ctx.set_line_width(s * 0.32); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()
    ctx.set_source_rgb(*color); ctx.set_line_width(s * 0.18); ctx.stroke()


# ---------- peces del vídeo 003 (el metre i Montjuïc) ----------
NIGHT = (0.13, 0.20, 0.42)
RED = (0.80, 0.22, 0.16)
STAR = (0.98, 0.93, 0.70)

# esquema de França i Catalunya, en longitud i latitud aproximades (no és un mapa exacte)
FRANCA = [(2.5, 51.1), (4.2, 50.0), (6.2, 49.4), (8.2, 48.9), (7.6, 47.5), (6.1, 46.4), (7.0, 45.3), (7.6, 43.8),
          (6.5, 43.1), (4.8, 43.4), (3.2, 43.1), (3.1, 42.45), (1.7, 42.5), (-1.8, 43.4), (-1.2, 46.0), (-2.2, 47.1),
          (-4.7, 48.4), (-1.6, 48.7), (-1.3, 49.7), (1.5, 50.1), (1.6, 50.9)]
SUD = [(-1.8, 43.4), (1.7, 42.5), (3.1, 42.45), (3.2, 41.9), (2.2, 41.35), (1.0, 41.05), (0.6, 40.6), (0.2, 40.1),
       (-0.3, 39.5), (-0.3, 38.0), (-6.0, 38.0), (-6.0, 43.6)]
GB = [(1.4, 51.2), (0.9, 50.8), (-1.5, 50.6), (-3.5, 50.3), (-5.7, 50.0), (-4.2, 51.2), (-3.0, 51.5), (-4.7, 51.7),
      (-4.5, 52.9), (-3.0, 53.4), (-3.2, 54.0), (-3.4, 54.9), (-5.0, 55.0), (-5.6, 56.5), (-5.0, 58.6), (-3.0, 58.6),
      (-2.0, 57.6), (-1.6, 55.6), (-0.1, 54.1), (0.2, 53.4), (1.7, 52.7), (1.6, 51.9)]
CIUTATS = {"Dunkerque": (2.38, 51.03), "Paris": (2.34, 48.86), "Rodez": (2.57, 44.35), "Barcelona": (2.17, 41.38),
           "Altafulla": (1.38, 41.14), "Montseny": (2.40, 41.77), "Montgat": (2.28, 41.47),
           "Montserrat": (1.84, 41.59), "Matagalls": (2.39, 41.81), "Castello": (-0.05, 39.99), "Montsia": (0.53, 40.65),
           "London": (-0.12, 51.5)}
NOMS = {"Castello": "CASTELLÓ", "Montsia": "MONTSIÀ", "Paris": "PARIS"}


class Proj:
    """Projecció plana: centre (lon, lat) al centre de pantalla; escala en px per grau de latitud."""

    def __init__(self, centre=(2.3, 46.2), esc=95.0):
        self.c, self.e = centre, esc

    def __call__(self, lon, lat):
        return (960 + (lon - self.c[0]) * self.e * 0.69, 540 - (lat - self.c[1]) * self.e)


def _poli(ctx, P, punts, color):
    ctx.move_to(*P(*punts[0]))
    for q in punts[1:]:
        ctx.line_to(*P(*q))
    ctx.close_path(); stroke_fill(ctx, color, INK, 4, volum=False)


def mapa_fr(ctx, P, p=1.0, llocs=(), arc=(), pa=0.0, color=RED, pirineus=0.0, gruix=12, noms=True):
    """França i Catalunya esquemàtiques; arc: llista de ciutats per on passa la línia del meridià (pa 0-1)."""
    ctx.save(); ctx.set_source_rgba(*SEPIA, 0.22); ctx.set_line_width(2)
    for k in range(-12, 13):
        x, _ = P(k * 1.0, 0); ctx.move_to(x, 0); ctx.line_to(x, H)
        _, y = P(0, 30 + k * 2.0); ctx.move_to(0, y); ctx.line_to(W, y)
    ctx.stroke(); ctx.restore()
    _poli(ctx, P, SUD, (0.90, 0.84, 0.70)); _poli(ctx, P, GB, (0.90, 0.84, 0.70)); _poli(ctx, P, FRANCA, LAND)
    if pirineus > 0:
        for i in range(9):
            lon = -1.5 + i * 0.55; x, y = P(lon, 42.75 + 0.12 * math.sin(i * 1.3))
            k = spring(clamp((pirineus - i * 0.06) / 0.4)); s = 26 * k
            ctx.move_to(x - s, y + s * 0.4); ctx.line_to(x, y - s); ctx.line_to(x + s, y + s * 0.4)
            ctx.close_path(); stroke_fill(ctx, SEPIA, INK, 3, volum=False)
    if arc and pa > 0:
        pts = [P(*CIUTATS[c]) for c in arc]
        segs = list(zip(pts, pts[1:])); n = len(segs)
        ctx.move_to(*pts[0])
        for i, ((xa, ya), (xb, yb)) in enumerate(segs):
            f = clamp(pa * n - i)
            if f <= 0:
                break
            ctx.line_to(xa + (xb - xa) * f, ya + (yb - ya) * f)
        ctx.set_source_rgb(*color); ctx.set_line_width(gruix); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    for i, c in enumerate(llocs):
        q = p - 0.2 - i * 0.12
        if q <= 0:
            continue
        x, y = P(*CIUTATS[c])
        ctx.arc(x, y, 13 * spring(q / 0.3), 0, 2 * math.pi); stroke_fill(ctx, CREAM, INK, 4)
        if noms:
            text(ctx, NOMS.get(c, c.upper()), x + 24, y + 12, 36, INK, centre=False, contorn=CREAM)


def pendol(ctx, x, y, llarg, ang, color=NIGHT, k=1.0):
    if k <= 0.01:
        return
    bx, by = x + math.sin(ang) * llarg * k, y + math.cos(ang) * llarg * k
    ctx.move_to(x - 60, y); ctx.line_to(x + 60, y); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    ctx.move_to(x, y); ctx.line_to(bx, by); ctx.set_line_width(5); ctx.stroke()
    bola(ctx, bx, by, 40 * k, color)


def globus(ctx, x, y, r, pa=1.0, tros=None, k=1.0, aixafa=0.0, color=RED):
    """Terra dibuixada amb un meridià de pol a equador (pa); tros=(lat0, lat1) il·luminat."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k * (1 - 0.12 * aixafa))
    ctx.arc(0, 0, r, 0, 2 * math.pi); stroke_fill(ctx, SEA, INK, 6)
    ctx.save(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.clip()
    ctx.set_source_rgba(*INK, 0.25); ctx.set_line_width(3)
    for lat in (-60, -30, 0, 30, 60):
        yy = -r * math.sin(math.radians(lat)); ctx.move_to(-r, yy); ctx.line_to(r, yy)
    ctx.stroke()
    ctx.restore()
    # meridià: el·lipse estreta, mitja volta del pol nord a l'equador
    a = math.pi / 2 * clamp(pa)
    if pa > 0:
        ctx.save(); ctx.scale(0.35, 1); ctx.arc(0, 0, r, -math.pi / 2, -math.pi / 2 + a); ctx.restore()
        ctx.set_source_rgb(*color); ctx.set_line_width(10); ctx.stroke()
    if tros:
        ctx.save(); ctx.scale(0.35, 1)
        a0, a1 = math.radians(90 - tros[1]), math.radians(90 - tros[0])
        ctx.arc(0, 0, r, -math.pi / 2 + a0, -math.pi / 2 + a1); ctx.restore()
        ctx.set_source_rgb(*ORANGE); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()


def cel(ctx, t, p=1.0, y1=H):
    """Cel de nit que gira lentament."""
    ctx.rectangle(0, 0, W, y1); ctx.set_source_rgba(*NIGHT, 0.92 * p); ctx.fill()
    import random
    rnd = random.Random(7)
    ctx.save(); ctx.translate(960, 1400); ctx.rotate(t * 0.02)
    for i in range(160):
        a = rnd.random() * 6.3; d = 400 + rnd.random() * 1500
        ctx.arc(math.cos(a) * d, math.sin(a) * d, 1.5 + rnd.random() * 3, 0, 6.3)
        ctx.set_source_rgba(*STAR, p * (0.5 + 0.5 * rnd.random())); ctx.fill()
    ctx.restore()


def terrats(ctx, y, color=INK, k=1.0):
    """Silueta de terrats d'una ciutat vella."""
    import random
    rnd = random.Random(3)
    x = -20
    ctx.move_to(-20, H + 10)
    while x < W + 40:
        w = 90 + rnd.random() * 140; h = 60 + rnd.random() * 180
        ctx.line_to(x, y - h * k); ctx.line_to(x + w, y - h * k); x += w
    ctx.line_to(W + 40, H + 10); ctx.close_path(); ctx.set_source_rgb(*color); ctx.fill()


def observador(ctx, x, y, s=1.0, color=NIGHT, inst=True):
    """Figura petita en silueta amb un instrument apuntat al cel (sense cara)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, -150, 22, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(-28, -125); ctx.line_to(28, -125); ctx.line_to(36, -20); ctx.line_to(-36, -20); ctx.close_path(); ctx.fill()
    ctx.rectangle(-30, -20, 22, 20); ctx.rectangle(8, -20, 22, 20); ctx.fill()
    if inst:
        ctx.move_to(60, 0); ctx.line_to(60, -90); ctx.set_line_width(6); ctx.stroke()
        ctx.arc(60, -110, 34, 0, 2 * math.pi); ctx.set_source_rgb(*color); ctx.set_line_width(8); ctx.stroke()
        ctx.move_to(40, -90); ctx.line_to(110, -190); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()


def tirs(ctx, x, y, r, n, biaix, p, color=BLUE, mitjana=True, llavor=5):
    """Diana amb n impactes; biaix (dx, dy) en fraccions de r; la creu de la mitjana."""
    import random
    rnd = random.Random(llavor)
    for i, rr in enumerate((r, r * 0.66, r * 0.33)):
        ctx.arc(x, y, rr, 0, 2 * math.pi); stroke_fill(ctx, CREAM if i % 2 == 0 else (0.93, 0.88, 0.78), INK, 4, volum=False)
    sx = sy = 0; k = 0
    for i in range(n):
        q = p * n - i
        if q <= 0:
            break
        dx = (rnd.gauss(0, 0.32) + biaix[0]) * r; dy = (rnd.gauss(0, 0.32) + biaix[1]) * r
        ctx.arc(x + dx, y + dy, 11 * spring(clamp(q)), 0, 2 * math.pi); stroke_fill(ctx, color, INK, 3, volum=False)
        sx += dx; sy += dy; k += 1
    if mitjana and k == n and p >= 1.0:
        mx, my = x + sx / k, y + sy / k
        ctx.move_to(mx - 30, my); ctx.line_to(mx + 30, my); ctx.move_to(mx, my - 30); ctx.line_to(mx, my + 30)
        ctx.set_source_rgb(*ORANGE); ctx.set_line_width(10); ctx.stroke()


def full(ctx, x, y, w, h, linies=8, k=1.0, gir=0.0, il=None, color=CREAM):
    """Full de paper amb ratlles de text; il: quantes ratlles il·luminades (float)."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.rotate(gir); ctx.scale(k, k)
    ctx.rectangle(-w / 2, -h / 2, w, h); stroke_fill(ctx, color, INK, 4)
    for i in range(linies):
        yy = -h / 2 + h * (i + 1) / (linies + 1); ll = w * (0.75 if i % 3 != 2 else 0.5)
        ctx.move_to(-w / 2 + w * 0.12, yy); ctx.line_to(-w / 2 + w * 0.12 + ll, yy)
        on = il is not None and i < il
        ctx.set_source_rgb(*(BLUE if on else SEPIA)); ctx.set_line_width(8 if on else 5); ctx.stroke()
    ctx.restore()


def capsa(ctx, x, y, w, h, k=1.0, oberta=0.0, color=(0.70, 0.55, 0.38)):
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ctx.rectangle(-w / 2, -h / 2, w, h); stroke_fill(ctx, color, INK, 6)
    ctx.save(); ctx.translate(-w / 2, -h / 2); ctx.rotate(-1.2 * oberta)
    ctx.rectangle(-10, -30, w + 20, 30); stroke_fill(ctx, color, INK, 6); ctx.restore()
    ctx.rectangle(-w * 0.18, -h * 0.1, w * 0.36, h * 0.2); stroke_fill(ctx, CREAM, INK, 4, volum=False)
    ctx.restore()


def regle_metre(ctx, x0, y, w, k=1.0, marques=(), colors=None):
    """Regle llarg amb marques (fraccions 0-1 de w)."""
    if k <= 0.01:
        return
    ctx.rectangle(x0, y - 40, w * k, 80); stroke_fill(ctx, CREAM, INK, 5)
    for i in range(0, 41):
        xx = x0 + w * k * i / 40
        ctx.move_to(xx, y - 40); ctx.line_to(xx, y - (10 if i % 5 else -10)); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    for i, m in enumerate(marques):
        xx = x0 + w * m
        ctx.move_to(xx, y - 80); ctx.line_to(xx, y + 80)
        ctx.set_source_rgb(*((colors or [RED] * 9)[i])); ctx.set_line_width(10); ctx.stroke()


def retrat(ctx, nom, x, y, h, t, obre=0.0, entrada=1.0, mirall=False):
    dibuixa(ctx, nom, x, y, h, t, entrada, balanceig=0.01, obertura=obre, mirall=mirall)
