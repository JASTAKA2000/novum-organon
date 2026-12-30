"""Bloc 9. «Per primera vegada a Espanya».

També hi ha les peces que tornen als blocs 10, 11 i 12 (tren, fila de siluetes, Gaceta, medalla de 1848, mapes):
els altres blocs les importen d'aquí. Tot és Codi: les medalles del MNAC (I1, I2) i la Gaceta del BOE (I18) no
tenen permís, i es redibuixen sense copiar-ne la imatge (revisions/14-revisor-visual.md).
"""
import json
import os
from escenes import *
from dibuix import onades
from video import VEU

VERD = (0.10, 0.50, 0.47)        # verd de mar: la línia del tren i les accions
EMBER = ORANGE                   # taronja de brasa: la locomotora Mataró
FUSTA = (0.62, 0.45, 0.30)       # cotxes de fusta
TERRA_ = (0.90, 0.84, 0.70)

# Mostrar la frase original de la Gaceta («por primera vez se han verificado en España»): fonts.md (F39) demana
# comprovar-la a la imatge del BOE abans de posar-la en pantalla. Quan estigui comprovada, posar-ho a True.
ORIGINAL_COMPROVAT = False


# ---------- temps de les veus dels personatges ----------
def trams(bloc, qui):
    """[(inici, final)] dels fragments que diu un personatge, en segons del bloc."""
    carpeta = os.path.join(VEU, "ca")
    base = sorted(f for f in os.listdir(carpeta) if f.startswith(f"{bloc:02d}-") and f.endswith(".mp3"))[0]
    mapa = os.path.join(carpeta, base.replace(".mp3", ".json"))
    return [(s["inici"], s["final"]) for s in json.load(open(mapa, encoding="utf-8")) if s["qui"] == qui]


def avanc(tram):
    """0-1: quant ha avançat la veu dins d'un fragment (per il·luminar línies)."""
    a, b = tram
    return clamp((ara() - a) / (b - a))


# ---------- tren ----------
def via(ctx, x0, x1, y, p=1.0, color=INK):
    """Via vista de costat: travesses i un rail."""
    x1 = x0 + (x1 - x0) * clamp(p)
    for x in range(int(x0), int(x1), 46):
        ctx.rectangle(x, y + 4, 30, 12); ctx.set_source_rgb(*FUSTA); ctx.fill()
    ctx.move_to(x0, y); ctx.line_to(x1, y); ctx.set_source_rgb(*color); ctx.set_line_width(6); ctx.stroke()


def roda(ctx, x, y, r, gir):
    ctx.arc(x, y, r, 0, 2 * math.pi); stroke_fill(ctx, CREAM, INK, max(3, r * 0.12), volum=False)
    for i in range(6):
        a = gir + i * math.pi / 3
        ctx.move_to(x, y); ctx.line_to(x + r * 0.85 * math.cos(a), y + r * 0.85 * math.sin(a))
    ctx.set_source_rgb(*INK); ctx.set_line_width(max(2, r * 0.08)); ctx.stroke()
    ctx.arc(x, y, r * 0.18, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()


def locomotora(ctx, x, y, s=1.0, t=0.0, fum=True, gira=True):
    """La Mataró dibuixada (tipus Crewe, sense cabina), mirant a la dreta. (x, y): rail, sota la roda gran."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    g = -t * 6 if gira else 0
    ctx.rectangle(-190, -92, 380, 26); stroke_fill(ctx, INK, INK, 3)                 # bastidor
    ctx.rectangle(-150, -200, 290, 108); stroke_fill(ctx, EMBER, INK, 6)            # caldera
    for xx in (-90, -10, 70):
        ctx.move_to(xx, -200); ctx.line_to(xx, -92)
    ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    ctx.rectangle(140, -214, 40, 122); stroke_fill(ctx, EMBER, INK, 6)              # caixa de fum
    ctx.move_to(146, -214); ctx.line_to(152, -330); ctx.line_to(170, -330); ctx.line_to(176, -214); ctx.close_path()
    stroke_fill(ctx, INK, INK, 4)                                                    # xemeneia alta
    ctx.rectangle(140, -344, 42, 16); stroke_fill(ctx, INK, INK, 3)
    ctx.arc(-40, -214, 30, math.pi, 0); ctx.close_path(); stroke_fill(ctx, GOLD, INK, 5)  # dom
    ctx.rectangle(-200, -240, 50, 148); stroke_fill(ctx, EMBER, INK, 6)             # caixa de foc
    ctx.rectangle(-226, -170, 26, 70); stroke_fill(ctx, INK, INK, 3)                 # paravent
    roda(ctx, 0, -62, 62, g)                                                         # roda motriu gran
    roda(ctx, 140, -38, 38, g * 1.6); roda(ctx, -150, -38, 38, g * 1.6)
    ctx.restore()
    if fum:
        for i in range(5):
            ph = (t * 0.9 + i * 0.2) % 1.0
            cx = x + s * (161 - ph * 260); cy = y + s * (-360 - ph * 170)
            ctx.arc(cx, cy, s * (22 + 46 * ph), 0, 2 * math.pi)
            ctx.set_source_rgba(*CREAM, 0.85 * (1 - ph)); ctx.fill_preserve()
            ctx.set_source_rgba(*INK, 0.35 * (1 - ph)); ctx.set_line_width(3); ctx.stroke()


def tender(ctx, x, y, s=1.0, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-110, -170, 220, 100); stroke_fill(ctx, EMBER, INK, 6)
    ctx.rectangle(-120, -82, 240, 22); stroke_fill(ctx, INK, INK, 3)
    roda(ctx, -60, -36, 36, -t * 9); roda(ctx, 60, -36, 36, -t * 9)
    ctx.restore()


def cotxe(ctx, x, y, s=1.0, t=0.0, color=FUSTA):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-130, -210, 260, 140); stroke_fill(ctx, color, INK, 6)
    ctx.move_to(-140, -210); ctx.line_to(140, -210); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    for i in range(3):
        ctx.rectangle(-108 + i * 78, -188, 56, 54); stroke_fill(ctx, CREAM, INK, 4, volum=False)
    ctx.rectangle(-140, -82, 280, 20); stroke_fill(ctx, INK, INK, 3)
    roda(ctx, -70, -36, 36, -t * 9); roda(ctx, 70, -36, 36, -t * 9)
    ctx.restore()


def tren(ctx, x, y, s, t, n=3):
    """Locomotora al davant (dreta), tènder i n cotxes darrere."""
    locomotora(ctx, x, y, s, t)
    tender(ctx, x - 340 * s, y, s, t)
    for i in range(n):
        cotxe(ctx, x - (640 + i * 300) * s, y, s, t)


def mar(ctx, y, t):
    ctx.rectangle(-40, y, W + 80, H - y + 40); omple_mar(ctx)
    ctx.move_to(-40, y); ctx.line_to(W + 40, y); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    onades(ctx, t, [(y + 50, 5, 1.0), (y + 120, 8, 1.4), (y + 210, 11, 1.8)])


# ---------- persones sense cara ----------
def silueta(ctx, x, y, h, color=INK, alpha=1.0, contorn=False):
    """Figura dreta, sense trets (peus a y, alçada h)."""
    s = h / 180.0
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, -158, 22, 0, 2 * math.pi)
    ctx.move_to(-30, -128); ctx.line_to(30, -128); ctx.line_to(40, -40); ctx.line_to(-40, -40); ctx.close_path()
    ctx.rectangle(-30, -40, 24, 40); ctx.rectangle(6, -40, 24, 40)
    if contorn:
        ctx.set_source_rgba(*color, alpha); ctx.set_line_width(5 / s); ctx.stroke()
    else:
        ctx.set_source_rgba(*color, alpha); ctx.fill()
    ctx.restore()


def fila(ctx, cx, y, n, h, k=1.0, sep=None, color=SEPIA, gran=None, g=0.0, resta=1.0):
    """Fila de siluetes iguals. gran: índex de la que creix (g 0-1); resta: opacitat de les altres."""
    sep = sep or h * 0.62
    x0 = cx - (n - 1) * sep / 2
    for i in range(n):
        q = k * n - i * 0.6
        if q <= 0:
            continue
        kk = spring(clamp(q / 1.2))
        if i == gran:
            continue
        silueta(ctx, x0 + i * sep, y, h * kk, color, resta)
    if gran is not None and k > 0:
        xg = x0 + gran * sep
        e = ease(g)
        silueta(ctx, xg + (cx - xg) * e, y + 60 * e, h * (1 + 2.6 * e), color)


# ---------- la Gaceta de Madrid (redibuixada) ----------
def gaceta(ctx, x, y, w, h, k=1.0, il=None, gir=-0.015, data="13 OCTUBRE 1848"):
    """Plana d'època dibuixada: capçalera, tres columnes de text simulat; la de la notícia d'El Fomento, il·luminable.

    il: quantes línies de la notícia (columna del mig) estan il·luminades (float), o None.
    """
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.rotate(gir); ctx.scale(k, k)
    ctx.rectangle(-w / 2 + 12, -h / 2 + 14, w, h); ctx.set_source_rgba(*INK, 0.22); ctx.fill()
    ctx.rectangle(-w / 2, -h / 2, w, h); stroke_fill(ctx, CREAM, INK, 4, volum=False)
    m = w * 0.06
    text(ctx, "GACETA DE MADRID", 0, -h / 2 + 0.085 * h, w * 0.075, INK)
    ctx.move_to(-w / 2 + m, -h / 2 + 0.11 * h); ctx.line_to(w / 2 - m, -h / 2 + 0.11 * h)
    ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    text(ctx, data, 0, -h / 2 + 0.14 * h, w * 0.03, SEPIA)
    ctx.move_to(-w / 2 + m, -h / 2 + 0.155 * h); ctx.line_to(w / 2 - m, -h / 2 + 0.155 * h); ctx.stroke()
    cw = (w - 2 * m) / 3
    top, bot = -h / 2 + 0.19 * h, h / 2 - m
    pas = h * 0.032
    for c in range(3):
        x0 = -w / 2 + m + c * cw + 8
        n = int((bot - top) / pas)
        for i in range(n):
            yy = top + i * pas
            ll = (cw - 24) * (0.55 if (i * 7 + c * 3) % 9 == 0 else 1.0)
            noticia = c == 1 and 3 <= i < 3 + 12
            if c == 1 and i == 2:      # «(Del Fomento.)»
                text(ctx, "(Del Fomento.)", x0 + (cw - 16) / 2, yy + pas * 0.35, w * 0.028, INK)
                continue
            on = noticia and il is not None and (i - 3) < il
            if on:
                ctx.rectangle(x0 - 4, yy - pas * 0.45, ll + 8, pas * 0.9); ctx.set_source_rgba(*GOLD, 0.45); ctx.fill()
            ctx.move_to(x0, yy); ctx.line_to(x0 + ll, yy)
            ctx.set_source_rgb(*(INK if on else SEPIA)); ctx.set_line_width(pas * (0.32 if on else 0.24)); ctx.stroke()
        if c < 2:
            ctx.move_to(-w / 2 + m + (c + 1) * cw, top - pas); ctx.line_to(-w / 2 + m + (c + 1) * cw, bot)
            ctx.set_source_rgba(*INK, 0.6); ctx.set_line_width(2); ctx.stroke()
    ctx.restore()


def targeta_fomento(ctx, x, y, k=1.0):
    """El Fomento parla sense boca: targeta amb el nom (periodista anònim)."""
    targeta(ctx, x, y, 500, 250, [("EL FOMENTO", INK), ("", INK), ("BARCELONA · 1848", SEPIA)], k, mida=46)


# ---------- la medalla de 1848 (redibuixada, sense la foto del MNAC) ----------
def medalla_1848(ctx, x, y, r, cara="anvers", k=1.0, il=0.0, t=0.0, gir=0.0):
    """Disc de coure. anvers: el tren davant les autoritats; revers: la dedicatòria, «OPTIMAE SOCIETATI» (il 0-1)."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.rotate(gir); ctx.scale(k, k)
    ctx.arc(10, 14, r, 0, 2 * math.pi); ctx.set_source_rgba(*INK, 0.25); ctx.fill()
    ctx.arc(0, 0, r, 0, 2 * math.pi); stroke_fill(ctx, COPPER, INK, 6)
    ctx.arc(0, 0, r * 0.9, 0, 2 * math.pi); ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(3); ctx.stroke()
    if cara == "anvers":
        ctx.save(); ctx.arc(0, 0, r * 0.88, 0, 2 * math.pi); ctx.clip()
        # dosser i autoritats (siluetes petites, sense cares) i el tren davant
        ctx.move_to(-r * 0.7, -r * 0.42); ctx.line_to(r * 0.7, -r * 0.42); ctx.line_to(r * 0.6, -r * 0.55)
        ctx.line_to(-r * 0.6, -r * 0.55); ctx.close_path(); ctx.set_source_rgba(*INK, 0.45); ctx.fill()
        for i in range(9):
            silueta(ctx, -r * 0.6 + i * r * 0.15, -r * 0.06, r * 0.32, (0.45, 0.22, 0.12), 0.9)
        ctx.restore()
        locomotora(ctx, x * 0 + r * 0.18, r * 0.34, r / 760, 0, fum=False, gira=False)
        tender(ctx, r * 0.18 - 340 * r / 760, r * 0.34, r / 760)
        cotxe(ctx, r * 0.18 - 640 * r / 760, r * 0.34, r / 760)
        ctx.move_to(-r * 0.8, r * 0.36); ctx.line_to(r * 0.8, r * 0.36); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
        text(ctx, "XXVIII OCTOBRIS MDCCCXLVIII", 0, r * 0.58, r * 0.085, INK)
    else:
        if il > 0:
            ctx.rectangle(-r * 0.66, -r * 0.46, r * 1.32, r * 0.5); ctx.set_source_rgba(*GOLD, 0.55 * clamp(il)); ctx.fill()
        text(ctx, "OPTIMAE", 0, -r * 0.26, r * 0.19, INK if il <= 0 else (0.45, 0.10, 0.05))
        text(ctx, "SOCIETATI", 0, -r * 0.03, r * 0.19, INK if il <= 0 else (0.45, 0.10, 0.05))
        for i in range(3):   # la resta de la dedicatòria, simulada
            yy = r * (0.16 + i * 0.11); ll = r * (1.1 - 0.2 * i)
            ctx.move_to(-ll / 2, yy); ctx.line_to(ll / 2, yy)
        ctx.set_source_rgba(*INK, 0.55); ctx.set_line_width(r * 0.04); ctx.stroke()
        text(ctx, "BARCINONENSIS SENATUS", 0, r * 0.62, r * 0.085, INK)
    ctx.restore()


# ---------- mapes ----------
IBERIA = [(-9.3, 43.0), (-8.0, 43.7), (-5.5, 43.5), (-3.5, 43.4), (-1.8, 43.4), (0.0, 42.7), (1.7, 42.5), (3.2, 42.3),
          (3.2, 41.9), (2.2, 41.35), (1.0, 41.05), (0.2, 40.1), (-0.3, 39.5), (0.2, 38.8), (-0.6, 38.2), (-1.6, 37.3),
          (-2.2, 36.7), (-4.4, 36.7), (-5.6, 36.0), (-6.3, 36.8), (-7.4, 37.2), (-8.9, 37.0), (-8.8, 38.7), (-9.5, 38.8),
          (-8.9, 40.2), (-8.8, 41.9)]
CUBA = [(-84.9, 21.9), (-84.0, 22.7), (-82.5, 23.1), (-80.5, 23.1), (-78.0, 22.4), (-76.0, 21.2), (-74.2, 20.2),
        (-74.6, 19.9), (-77.5, 19.9), (-77.8, 20.7), (-79.5, 21.6), (-81.5, 22.0), (-83.0, 22.0)]
LLOCS = {"Havana": (-82.36, 23.13), "London": (-0.12, 51.5), "Madrid": (-3.70, 40.42), "Barcelona": (2.17, 41.38),
         "Mataro": (2.44, 41.54)}
PM = Proj((-40.0, 33.0), 27.0)     # Atlàntic: Cuba a l'esquerra, la península a la dreta


def poli(ctx, P, punts, color, alpha=1.0):
    ctx.move_to(*P(*punts[0]))
    for q in punts[1:]:
        ctx.line_to(*P(*q))
    ctx.close_path()
    if alpha >= 1:
        stroke_fill(ctx, color, INK, 4, volum=False)
    else:
        ctx.set_source_rgba(*color, alpha); ctx.fill_preserve(); ctx.set_source_rgba(*INK, alpha); ctx.set_line_width(4); ctx.stroke()


def mapa_atlantic(ctx, P=PM, cuba=1.0, franca=True):
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*SEA, 0.45); ctx.fill()
    ctx.save(); ctx.set_source_rgba(*SEPIA, 0.25); ctx.set_line_width(2)
    for k in range(-10, 4):
        x, _ = P(k * 10.0, 0); ctx.move_to(x, 0); ctx.line_to(x, H)
    for k in range(1, 7):
        _, yy = P(0, k * 10.0); ctx.move_to(0, yy); ctx.line_to(W, yy)
    ctx.stroke(); ctx.restore()
    if franca:
        poli(ctx, P, FRANCA, TERRA_); poli(ctx, P, GB, TERRA_)
    poli(ctx, P, IBERIA, LAND)
    poli(ctx, P, CUBA, LAND, cuba)


def punt(ctx, x, y, r=12, color=CREAM, k=1.0):
    if k <= 0.01:
        return
    ctx.arc(x, y, r * k, 0, 2 * math.pi); stroke_fill(ctx, color, INK, 4, volum=False)


# costa del Maresme (I11, esquema; no és un mapa exacte)
PC = Proj((2.34, 41.47), 2500)
COSTA = [(1.95, 41.20), (2.10, 41.31), (2.17, 41.365), (2.21, 41.40), (2.25, 41.437), (2.28, 41.458), (2.32, 41.472),
         (2.36, 41.483), (2.40, 41.500), (2.445, 41.528), (2.50, 41.553), (2.55, 41.572), (2.62, 41.600), (2.75, 41.650)]
ESTACIONS = [("BARCELONA", (2.185, 41.385)), ("BADALONA", (2.247, 41.447)), ("MONTGAT", (2.279, 41.468)),
             ("MASNOU", (2.318, 41.481)), ("PREMIÀ", (2.357, 41.492)), ("VILASSAR", (2.393, 41.508)),
             ("MATARÓ", (2.440, 41.540))]
ARENYS = (2.545, 41.582)


def costa(ctx, P=PC):
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*SEA, 0.55); ctx.fill()
    ctx.move_to(*P(*COSTA[0]))
    for q in COSTA[1:]:
        ctx.line_to(*P(*q))
    ctx.line_to(W + 40, -40); ctx.line_to(-40, -40); ctx.line_to(-40, P(*COSTA[0])[1]); ctx.close_path()
    stroke_fill(ctx, LAND, INK, 5, volum=False)


def linia_costa(ctx, P, p, color=VERD, fins=ESTACIONS[-1][1], gruix=12):
    """La línia del tren, de Barcelona a Mataró (o més enllà), dibuixada fins a p (0-1)."""
    pts = [P(lo, la + 0.006) for _, (lo, la) in ESTACIONS]
    if fins != ESTACIONS[-1][1]:
        pts.append(P(fins[0], fins[1] + 0.004))
    n = len(pts) - 1
    ctx.move_to(*pts[0])
    for i in range(n):
        f = clamp(p * n - i)
        if f <= 0:
            break
        (xa, ya), (xb, yb) = pts[i], pts[i + 1]
        ctx.line_to(xa + (xb - xa) * f, ya + (yb - ya) * f)
    ctx.set_source_rgb(*color); ctx.set_line_width(gruix); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()


# ---------- plans del bloc 9 ----------
def calendari(ctx, x, y, dia, mes, k=1.0, gir=0.0, color=VERD):
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.rotate(gir); ctx.scale(k, k)
    ctx.rectangle(-170, -200, 340, 400); stroke_fill(ctx, CREAM, INK, 6, volum=False)
    ctx.rectangle(-170, -200, 340, 100); stroke_fill(ctx, color, INK, 6, volum=False)
    text(ctx, mes, 0, -132, 52, CREAM)
    text(ctx, dia, 0, 90, 170, INK)
    text(ctx, "1848", 0, 160, 40, SEPIA)
    for xx in (-90, 90):
        ctx.arc(xx, -200, 14, 0, 2 * math.pi); stroke_fill(ctx, INK, INK, 3)
    ctx.restore()


def rellotge(ctx, x, y, r, a, k=1.0):
    """Esfera amb una agulla que escombra fins a l'angle a (fracció de volta); el sector, en verd."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ctx.arc(0, 0, r, 0, 2 * math.pi); stroke_fill(ctx, CREAM, INK, 6, volum=False)
    if a > 0:
        ctx.move_to(0, 0); ctx.arc(0, 0, r * 0.9, -math.pi / 2, -math.pi / 2 + 2 * math.pi * a); ctx.close_path()
        ctx.set_source_rgba(*VERD, 0.55); ctx.fill()
    for i in range(12):
        an = i * math.pi / 6
        ctx.move_to(0.8 * r * math.cos(an), 0.8 * r * math.sin(an)); ctx.line_to(0.92 * r * math.cos(an), 0.92 * r * math.sin(an))
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    an = -math.pi / 2 + 2 * math.pi * a
    ctx.move_to(0, 0); ctx.line_to(0.75 * r * math.cos(an), 0.75 * r * math.sin(an)); ctx.set_line_width(9)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.arc(0, 0, 10, 0, 2 * math.pi); ctx.fill()
    ctx.restore()


def prova(ctx, t, d):  # «El 8 d'octubre de 1848, un tren de prova…»
    mar(ctx, 820, t)
    # andana i estació de Mataró, a la dreta, amb gent (siluetes sense cara)
    ctx.rectangle(1420, 560, 460, 220); stroke_fill(ctx, CREAM, INK, 5)
    ctx.move_to(1400, 560); ctx.line_to(1650, 470); ctx.line_to(1900, 560); ctx.close_path(); stroke_fill(ctx, FUSTA, INK, 5)
    for i in range(3):
        ctx.rectangle(1460 + i * 140, 620, 80, 110); stroke_fill(ctx, SEPIA, INK, 4, volum=False)
    for i in range(9):
        silueta(ctx, 1440 + i * 50, 790, 90 + 12 * math.sin(i * 2.1), INK, 0.85)
    via(ctx, -40, W + 40, 800)
    x = -300 + 1520 * ease(t / max(d - 0.5, 1.0))
    tren(ctx, x, 800, 0.62, t, n=4)
    q = ara() - temps.quan(9, "en menys d'una hora")
    if q <= 0:
        retol(ctx, "8 OCT 1848", 330, 130, t - 0.3, 56, INK)
    else:   # el rètol de la data deixa lloc al rellotge
        rellotge(ctx, 330, 240, 130, 0.92 * ease(q / 1.6), spring(clamp(q / 0.4)))
        if q > 1.6:
            text(ctx, "UNDER 1 HOUR", 330, 440, 40, INK, contorn=CREAM)


def fomento(ctx, t, d):  # «Un diari barceloní, El Fomento, ho celebra:» + la primera cita
    tr = trams(9, "el-fomento")[0]
    il = 12 * avanc(tr) if ara() >= tr[0] else None
    gaceta(ctx, 660, 540, 700, 900, spring(clamp(t / 0.4)), il)
    text(ctx, "GACETA DE MADRID, 13 OCT 1848", 660, 1040, 30, INK)
    targeta_fomento(ctx, 1420, 330, spring(clamp((t - 0.6) / 0.4)))
    # mentre parla, un petit indicador de veu (ones) sota la targeta: El Fomento no té boca
    if tr[0] <= ara() < tr[1]:
        for i in range(3):
            ph = (ara() * 1.4 + i / 3) % 1
            ctx.arc(1420, 470, 40 + 120 * ph, math.pi * 0.15, math.pi * 0.85)
            ctx.set_source_rgba(*VERD, 1 - ph); ctx.set_line_width(6); ctx.stroke()
    if ORIGINAL_COMPROVAT and ara() > tr[0] + 1.5:
        targeta(ctx, 1420, 760, 720, 200, [("« por primera vez se han", INK), ("verificado en España »", INK)],
                spring(clamp((ara() - tr[0] - 1.5) / 0.4)), mida=40, gir=0.015)


def espanya(ctx, t, d):  # «Per al diari, «Espanya» és la península…»
    q = ara() - temps.quan(9, "Cuba, que llavors")
    mapa_atlantic(ctx, PM, cuba=0.35 if q <= 0 else 0.35 + 0.65 * clamp(q / 0.5))
    # la paraula d'El Fomento cobreix la península, amb un marc
    xs = [PM(*p)[0] for p in IBERIA]; ys = [PM(*p)[1] for p in IBERIA]
    x0, x1, y0, y1 = min(xs) - 30, max(xs) + 30, min(ys) - 30, max(ys) + 30
    k = spring(clamp((t - 0.3) / 0.4))
    if k > 0.01:
        ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_source_rgb(*INK); ctx.set_line_width(5)
        ctx.set_dash([16, 10]); ctx.stroke(); ctx.set_dash([])
        ctx.save(); ctx.translate((x0 + x1) / 2, (y0 + y1) / 2); ctx.scale(k, k)
        ctx.restore()
        text(ctx, "« España »", (x0 + x1) / 2, y1 + 70 * k, 56 * k, INK, contorn=CREAM)
    if q > 0:
        cx, cy = PM(-79.5, 21.4)
        ctx.arc(cx, cy, 150 + 10 * math.sin(t * 4), 0, 2 * math.pi); ctx.set_source_rgba(*ORANGE, 0.18); ctx.fill()
        poli(ctx, PM, CUBA, ORANGE)
        retol(ctx, "1837", cx, cy - 190, q - 0.3, 56, ORANGE)


def fundadors(ctx, t, d):  # «El mèrit, per al diari, és dels fundadors…» i la segona cita
    tr = trams(9, "el-fomento")[1]
    fila(ctx, 960, 660, 9, 230, clamp(t / 1.2), sep=160, color=INK)
    retol(ctx, "FOUNDERS", 960, 160, t - 0.8, 56, VERD)
    q = ara() - tr[0]
    if q > 0:   # El Fomento parla amb la mateixa pàgina: la fila baixa i la pàgina torna
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp(q / 0.3)); ctx.fill()
        if q > 0.3:
            gaceta(ctx, 560, 470, 560, 720, 1.0, 12 * avanc(tr))
            targeta_fomento(ctx, 1380, 300, 1.0)
            fila(ctx, 1380, 860, 7, 170, 1.0, sep=110, color=INK)


def mor_biada(ctx, t, d):  # «Biada no veu la inauguració. Ha mort a Mataró el 2 d'abril…»
    q28 = ara() - temps.quan(9, "El 28 d'octubre")
    targeta(ctx, 560, 300, 560, 200, [("MIQUEL BIADA", INK), ("1789 – 1848", SEPIA)],
            spring(clamp((t - 0.2) / 0.4)), mida=48)
    if q28 <= 0:
        calendari(ctx, 560, 680, "2", "APRIL", spring(clamp((t - 1.2) / 0.4)))
        retol(ctx, "MATARÓ", 1300, 220, t - 2.4, 50, INK)
        # el tren, quiet a l'estació, encara sense estrenar
        via(ctx, 900, 1860, 820)
        tren(ctx, 1700, 820, 0.42, 0, n=2)
    else:
        # passen els fulls d'abril a octubre
        mesos = ["APRIL", "MAY", "JUNE", "JULY", "AUG.", "SEPT.", "OCT."]
        i = min(int(q28 / 0.22), len(mesos) - 1)
        dia = "2" if i == 0 else ("28" if i == len(mesos) - 1 else "")
        calendari(ctx, 560, 680, dia, mesos[i], 1.0, gir=0.03 * math.sin(i))
        if i == len(mesos) - 1:
            # benedicció i autoritats: un dosser amb siluetes, i el tren davant
            k = spring(clamp((q28 - 1.6) / 0.4))
            ctx.save(); ctx.translate(1340, 560); ctx.scale(k, k)
            ctx.move_to(-380, -260); ctx.line_to(380, -260); ctx.line_to(330, -330); ctx.line_to(-330, -330); ctx.close_path()
            stroke_fill(ctx, (0.70, 0.30, 0.22), INK, 5)
            for xx in (-360, 360):
                ctx.move_to(xx, -260); ctx.line_to(xx, 60); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
            for j in range(7):
                silueta(ctx, -270 + j * 90, 40, 180, INK)
            ctx.restore()
            via(ctx, 900, 1860, 900)
            tren(ctx, 1640, 900, 0.36, 0, n=2)
            retol(ctx, "28 OCT 1848", 1340, 140, q28 - 1.9, 52, INK)


def medalla(ctx, t, d):  # «L'Ajuntament de Barcelona en fa una medalla. La dedicatòria…»
    q = ara() - temps.quan(9, "La dedicatòria")
    if q <= 0:
        medalla_1848(ctx, 960, 520, 360, "anvers", spring(clamp(t / 0.5)), gir=0.04 * math.sin(t * 0.8))
        retol(ctx, "BARCELONA CITY COUNCIL", 960, 120, t - 0.6, 44, INK)
    else:
        # gira: l'escala horitzontal passa per zero i surt el revers
        f = clamp(q / 0.5)
        ctx.save(); ctx.translate(960, 520); ctx.scale(abs(1 - 2 * f) if f < 1 else 1, 1); ctx.translate(-960, -520)
        medalla_1848(ctx, 960, 520, 360, "anvers" if f < 0.5 else "revers", 1.0, il=clamp((q - 0.9) / 0.6))
        ctx.restore()
        if q > 1.5:
            retol(ctx, "TO THE SOCIETY", 960, 120, q - 1.5, 50, ORANGE)
    text(ctx, "RECONSTRUCTION", 960, 1010, 32, INK)


ANCORES = [("", prova), ("Un diari barceloní", fomento), ("Per al diari", espanya), ("El mèrit", fundadors),
           ("Biada no veu", mor_biada), ("L'Ajuntament de Barcelona", medalla)]

if __name__ == "__main__":
    executa(9, ANCORES, "b09")
