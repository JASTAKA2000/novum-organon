"""Peces comunes del vídeo 001 (esborrany 7): retalls que parlen, esquemes i targetes.

Regles del canal: personatges i objectes surten d'imatges d'arxiu; només es dibuixen esquemes (línies, regles,
caixes, rètols). Aristòtil i Bacon sempre a la mateixa alçada; cap fletxa ni escala que vagi de l'un a l'altre.
Colors fixos: Bacon i el Novum Organum, BLUE; Aristòtil i l'Organon, ORANGE.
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
I1 = "I1-frontispici-Huntington.jpg"


# ---------- personatges ----------
import comu as _comu


def ara():
    """Temps absolut dins del bloc (per sincronitzar la boca amb la veu)."""
    return _comu.TABS

def aristotil(ctx, x, y, h, t, obre=0.0, entrada=1.0):
    dibuixa(ctx, "aristotil", x, y, h, t, entrada, balanceig=0.01, obertura=obre)


def bacon(ctx, x, y, h, t, obre=0.0, entrada=1.0):
    dibuixa(ctx, "bacon-bust", x, y, h, t, entrada, balanceig=0.012, obertura=obre)


def parells(ctx, t, obre_a=0.0, obre_b=0.0, h=640, y=560):
    """Aristòtil a l'esquerra i Bacon a la dreta, a la mateixa alçada."""
    aristotil(ctx, 560, y, h, t, obre_a)
    bacon(ctx, 1360, y, h, t, obre_b)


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
