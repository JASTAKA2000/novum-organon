"""Bloc 6. Obeir la natura (aforisme, lema del frontispici, Colom)."""
import math, sys
from comu import *
from dibuix import *
from titella import bacon

I1 = "I1-frontispici-Huntington.jpg"
SENCER = (0.0, 0.0, 1.0, 1.0)


def pergami(ctx, x, y, w, h):
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.015)
    ctx.rectangle(-w / 2 + 14, -h / 2 + 18, w, h); ctx.set_source_rgba(*INK, 0.25); ctx.fill()
    ctx.rectangle(-w / 2, -h / 2, w, h); stroke_fill(ctx, CREAM, INK, 7)
    ctx.restore()


def escriu(ctx, s, x, y, mida, p, color=INK, font="NOArxiuNegre"):
    """Text que s'escriu lletra a lletra (p: 0-1)."""
    n = int(len(s) * clamp(p))
    if n:
        text(ctx, s[:n], x, y, mida, color, font, centre=False)


def frase(ctx, t, d):  # «Hi ha una frase del Novum Organum que resumeix tot el projecte. En llatí diu: ...»
    pergami(ctx, W / 2, 540, 1500, 640)
    text(ctx, "Novum Organum, I, 3", W / 2, 320, 44, SEPIA)
    escriu(ctx, "Natura enim non nisi", 330, 520, 96, (t - 5.0) / 1.4, BLUE)
    escriu(ctx, "parendo vincitur.", 330, 660, 96, (t - 6.4) / 1.2, BLUE)
    if t > 8.6:  # «La natura només es venç obeint-la»: el verb clau
        encercla(ctx, 320, 595, 1150, 690, (t - 8.8) / 0.7)
    retol(ctx, "Latin", 1560, 200, t - 4.0, 46, ORANGE)


def orella(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-40, 130); ctx.curve_to(-120, 60, -110, -150, 10, -160); ctx.curve_to(130, -160, 140, -20, 60, 40)
    ctx.curve_to(20, 70, 30, 130, -40, 130); ctx.close_path(); stroke_fill(ctx, (0.96, 0.86, 0.74), INK, 8)
    ctx.move_to(-20, 60); ctx.curve_to(-60, 0, -40, -90, 20, -90); ctx.curve_to(70, -90, 80, -30, 40, 0)
    ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()


def arbre(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-30, -40, 60, 240); stroke_fill(ctx, (0.52, 0.30, 0.18), INK, 7)
    for (dx, dy, r) in ((0, -170, 130), (-110, -90, 100), (110, -90, 100), (0, -60, 110)):
        ctx.arc(dx + 6 * math.sin(t * 1.5 + dx), dy, r, 0, 2 * math.pi); stroke_fill(ctx, (0.45, 0.66, 0.36), INK, 7)
    ctx.restore()


def escoltar(ctx, t, d):  # «Vol dir que, si volem dominar la natura, primer l'hem d'escoltar. Observar-la i posar-la a prova. ...»
    arbre(ctx, 1300, 640, 1.4, t)
    orella(ctx, 520, 520, 1.6 * spring(t / 0.5))
    for i in range(3):  # ones de so que van de l'arbre cap a l'orella
        r = 80 + ((t * 120 + i * 90) % 270)
        ctx.arc(1000, 520, r, math.pi - 0.5, math.pi + 0.5); ctx.set_source_rgba(*BLUE, 1 - (r - 80) / 270)
        ctx.set_line_width(9); ctx.stroke()
    retol(ctx, "Observe", 520, 900, t - 4.4, 50, BLUE)
    retol(ctx, "Test", 960, 980, t - 5.4, 50, ORANGE)
    if t > 6.7:  # «I no imposar-li el que ja creiem saber»
        k = spring((t - 6.7) / 0.5)
        ctx.save(); ctx.translate(1300, 260); ctx.scale(k, k)
        ctx.arc(0, 0, 110, 0, 2 * math.pi); stroke_fill(ctx, CREAM, ORANGE, 12)
        ctx.move_to(-78, 78); ctx.line_to(78, -78); ctx.set_source_rgb(*ORANGE); ctx.set_line_width(14); ctx.stroke()
        text(ctx, "!", 0, 30, 100, INK)
        ctx.restore()


def lema(ctx, t, d):  # «I aquí tornem al vaixell de la portada. Sota el vaixell hi ha un lema en llatí...»
    p = ease((t - 1.0) / 2.5)
    c0, c1 = (0.0, 0.0, 1.0, 1.0), (0.14, 0.62, 0.86, 0.92)
    caixa = [c0[i] + (c1[i] - c0[i]) * p for i in range(4)]
    arxiu(ctx, I1, 0, caixa, caixa)
    if t > 6.7:  # el lema
        x0, y0 = punt_arxiu(I1, caixa, None, 0.22, 0.855); x1, y1 = punt_arxiu(I1, caixa, None, 0.74, 0.885)
        encercla(ctx, x0, y0, x1, y1, (t - 6.8) / 0.7)
        retol(ctx, "Inspired by the Book of Daniel", 1400, 160, t - 3.0, 44, ORANGE)
    elif t > 2.4:
        retol(ctx, "Inspired by the Book of Daniel", 1400, 160, t - 3.0, 44, ORANGE)
    if t > 10.2:  # «Molts aniran d'una banda a l'altra, i el coneixement augmentarà.»
        retol(ctx, "Many will travel, and knowledge will grow", W / 2, 930, t - 10.3, 46)


def nau(ctx, x, y, s, t, i=0):
    vaixell(ctx, x, y, s, t + i, 0.04 * math.sin(t * 2.6 + i), (0.52, 0.30, 0.18))  # les naus de Colom: un altre color


def colom(ctx, t, d):  # «Bacon es comparava amb Cristòfor Colom.»
    ctx.rectangle(0, 620, W, 460); omple_mar(ctx)
    ctx.move_to(0, 620); ctx.line_to(W, 620); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    onades(ctx, t, [(680, 6, 1.2), (780, 10, 1.6)])
    for i, (x, s) in enumerate(((620, 0.42), (980, 0.55), (1340, 0.42))):
        nau(ctx, x - 40 * t, 650 + 30 * (i % 2) + 5 * math.sin(t * 2 + i), s * spring((t - 0.2 * i) / 0.5), t, i)
    onades(ctx, t, [(930, 16, 2.3), (1020, 22, 3.0)])
    retol(ctx, "Christopher Columbus", W / 2, 160, t - 0.6, 56)


def oest(ctx, t, d):  # «Abans de salpar, Colom va haver d'explicar per què creia que a l'oest hi havia terres noves.»
    mapa_estret(ctx, t, zoom=0.35, focus=(400, 560), mostra_columnes=1.0)
    p = ease((t - 1.0) / 2.5)
    ctx.set_dash([22, 16]); ctx.move_to(1100, 560)
    ctx.curve_to(900 - 200 * p, 520, 700 - 300 * p, 520, 1100 - 900 * p, 540); ctx.set_source_rgb(*ORANGE)
    ctx.set_line_width(10); ctx.stroke(); ctx.set_dash([])
    k = spring((t - 3.2) / 0.5)
    if k > 0:
        ctx.save(); ctx.translate(140, 540); ctx.scale(k, k); text(ctx, "?", 0, 60, 200, CREAM, contorn=INK); ctx.restore()
    retol(ctx, "West", 420, 220, t - 0.8, 52, BLUE)


def coneixement(ctx, t, d):  # «Bacon feia el mateix amb el coneixement: donava raons per creure que encara quedava molt per descobrir.»
    ctx.rectangle(0, 680, W, 400); omple_mar(ctx)
    ctx.move_to(0, 680); ctx.line_to(W, 680); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    for i, (x, s) in enumerate(((1250, 0.8), (1500, 0.6), (1720, 0.9))):  # illes noves a l'horitzó
        k = spring((t - 2.2 - 0.3 * i) / 0.5)
        if k > 0:
            ctx.save(); ctx.translate(x, 680); ctx.scale(s * k, s * k)
            ctx.move_to(-150, 0); ctx.curve_to(-100, -110, 100, -110, 150, 0); ctx.close_path(); stroke_fill(ctx, LAND, INK, 6)
            text(ctx, "?", 0, -20, 90, BLUE); ctx.restore()
    onades(ctx, t, [(860, 14, 2.0), (980, 20, 2.8)], 900)
    ctx.move_to(-20, 1100); ctx.line_to(-20, 840); ctx.line_to(760, 840); ctx.curve_to(840, 880, 860, 1000, 900, 1100)
    ctx.close_path(); stroke_fill(ctx, LAND, INK, 7)                                     # el moll on és Bacon
    bacon(ctx, 420, 478, 0.85, t, 0.6 + 0.4 * math.sin(t), 1.0)


PLANS = [(0.0, frase), (11.6, escoltar), (20.7, lema), (33.1, colom), (38.1, oest), (43.3, coneixement)]
DURADA = 54.3
BLOC = Bloc(DURADA, PLANS)

if __name__ == "__main__":
    if sys.argv[1] == "fotos":
        BLOC.fotos(sys.argv[2:], "/tmp/b6")
    else:
        BLOC.render(sys.argv[2])
