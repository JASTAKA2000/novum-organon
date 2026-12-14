"""Bloc 6. Obeir la natura (aforisme, lema del frontispici, Colom)."""
import math, sys
from comu import *
from dibuix import *
from titella import bacon
from retalls import dibuixa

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








def escoltar(ctx, t, d):  # «Vol dir que, si volem dominar la natura, primer l'hem d'escoltar. Observar-la i posar-la a prova. ...»
    arxiu(ctx, "I47.jpg", 0, (0.48, 0.30, 0.98, 0.80), (0.48, 0.30, 0.98, 0.80), marc=(980, 140, 820, 640))
    dibuixa(ctx, "orella", 520, 500, 620 * spring(t / 0.5) + 1, t)
    for i in range(3):  # ones de so de la natura cap a l'orella
        r = 80 + ((t * 120 + i * 90) % 270)
        ctx.arc(1000, 460, r, math.pi - 0.5, math.pi + 0.5); ctx.set_source_rgba(*BLUE, 1 - (r - 80) / 270)
        ctx.set_line_width(9); ctx.stroke()
    retol(ctx, "Observe", 520, 900, t - 4.4, 54, BLUE)
    retol(ctx, "Test", 960, 980, t - 5.4, 54, ORANGE)
    if t > 6.7:  # «I no imposar-li el que ja creiem saber»
        k = spring((t - 6.7) / 0.5)
        ctx.save(); ctx.translate(1390, 460); ctx.scale(k, k)
        ctx.arc(0, 0, 180, 0, 2 * math.pi); ctx.set_source_rgb(*ORANGE); ctx.set_line_width(16); ctx.stroke()
        ctx.move_to(-127, 127); ctx.line_to(127, -127); ctx.stroke()
        ctx.restore()
    retol(ctx, "Rembrandt, 1643", 1390, 840, t - 0.6, 32, SEPIA)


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





def colom(ctx, t, d):  # «Bacon es comparava amb Cristòfor Colom.»
    arxiu(ctx, "I48.png", t / d, (0.0, 0.0, 1.0, 0.90), (0.0, 0.05, 0.55, 0.60))
    retol(ctx, "Christopher Columbus", W / 2, 160, t - 0.6, 58)


def oest(ctx, t, d):  # «Abans de salpar, Colom va haver d'explicar per què creia que a l'oest hi havia terres noves.»
    arxiu(ctx, "I50.jpg", t / d, (0.0, 0.0, 1.0, 1.0), (0.05, 0.10, 0.75, 0.85))
    p = ease((t - 1.0) / 2.5)
    ctx.set_dash([22, 16]); ctx.move_to(1500, 600)
    ctx.curve_to(1300 - 200 * p, 540, 1000 - 300 * p, 520, 1500 - 1200 * p, 560); ctx.set_source_rgb(*ORANGE)
    ctx.set_line_width(10); ctx.stroke(); ctx.set_dash([])
    retol(ctx, "West", 420, 220, t - 0.8, 56, BLUE)
    retol(ctx, "Dieppe chart, 1601", 1600, 1000, t - 0.4, 32, SEPIA)


def coneixement(ctx, t, d):  # «Bacon feia el mateix amb el coneixement: donava raons per creure que encara quedava molt per descobrir.»
    arxiu(ctx, "I51.jpg", t / d, (0.0, 0.0, 1.0, 1.0), (0.30, 0.10, 1.0, 0.80), marc=(860, 120, 960, 680))
    bacon(ctx, 470, 540, 1.05, t, 0.0, 1.0)
    retol(ctx, "Terra Nova", 1340, 900, t - 1.6, 56, ORANGE)


PLANS = [(0.0, frase), (11.6, escoltar), (20.7, lema), (33.1, colom), (38.1, oest), (43.3, coneixement)]
DURADA = 54.3
BLOC = Bloc(DURADA, PLANS)

if __name__ == "__main__":
    if sys.argv[1] == "fotos":
        BLOC.fotos(sys.argv[2:], "/tmp/b6")
    else:
        BLOC.render(sys.argv[2])
