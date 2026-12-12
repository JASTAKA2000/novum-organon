"""Bloc 1. Ganxo (Londres, 1620: el vaixell que travessa les columnes)."""
import math, sys
from comu import *
from dibuix import *

I1 = "I1-frontispici-Huntington.jpg"
SENCER = (0.0, 0.0, 1.0, 1.0)


def londres(ctx, t, d):  # «Londres, octubre de 1620.»
    arxiu(ctx, I1, t / d, (0.05, 0.86, 0.95, 1.0), (0.12, 0.87, 0.88, 0.99))
    retol(ctx, "London, October 1620", W / 2, 180, t - 0.3, 64)


def llibre_surt(ctx, t, d):  # «Surt de la impremta un llibre escrit en llatí.»
    k = spring(t / 0.6)
    llibre(ctx, W / 2, 560 + (1 - k) * 600, 1.05)
    retol(ctx, "Latin", W / 2 + 330, 300, t - 1.0, 48, ORANGE)


def portada(ctx, t, d):  # «A la portada hi ha un vaixell amb les veles plenes.»
    arxiu(ctx, I1, t / d, (0.0, 0.08, 1.0, 0.98), (0.22, 0.38, 0.76, 0.75), marc=(560, 40, 800, 1000))


def travessa(ctx, t, d):  # «Passa entre dues columnes enormes i surt a mar obert.»
    mar_obert(ctx, t, ease(t / (d + 1.5)))


def columnes_nom(ctx, t, d):  # «Aquelles dues columnes tenien nom.»
    marc = (W / 2 - 345, 30, 690, 1020)
    arxiu(ctx, I1, 0, SENCER, SENCER, marc=marc)
    for i, (u0, u1) in enumerate(((0.05, 0.22), (0.78, 0.95))):
        x0, y0 = punt_arxiu(I1, SENCER, marc, u0, 0.10); x1, y1 = punt_arxiu(I1, SENCER, marc, u1, 0.76)
        encercla(ctx, x0, y0, x1, y1, (t - 0.2 - 0.5 * i) / 0.7)


def estret(ctx, t, d):  # «Eren les columnes d'Hèrcules, a l'estret de Gibraltar.»
    mapa_estret(ctx, t, zoom=1.25 - 0.15 * ease(t / d), mostra_columnes=(t - 0.4) / 0.6)
    retol(ctx, "Pillars of Hercules", 990, 150, t - 0.9, 52)
    retol(ctx, "Strait of Gibraltar", 990, 960, t - 1.8, 44, ORANGE)


def final_mon(ctx, t, d):  # «Durant segles havien marcat el final del món conegut.»
    z = 1.0 - 0.45 * ease(t / 1.6)
    mapa_estret(ctx, t, zoom=z, focus=(990 - 400 * ease(t / 1.6), 560), mostra_columnes=1.0)
    retol(ctx, "End of the known world", W / 2, 150, t - 1.2, 52)


def desconegut(ctx, t, d):  # «Més enllà començava allò desconegut.»
    mapa_estret(ctx, t, zoom=0.55, focus=(590, 560), desconegut=ease(t / 1.2))
    k = spring((t - 0.6) / 0.5)
    if k > 0:
        ctx.save(); ctx.translate(380, 560); ctx.scale(k, k)
        text(ctx, "?", 0, 80, 260, CREAM, contorn=INK); ctx.restore()


def coneixement(ctx, t, d):  # «El coneixement també té unes columnes d'Hèrcules.»
    columna(ctx, 640, 230, 930, ease(t / 0.8), 140); columna(ctx, 1280, 230, 930, ease((t - 0.2) / 0.8), 140)
    for i, (x, c) in enumerate(((640, BLUE), (1280, ORANGE))):  # llibres a sobre de les columnes
        k = spring((t - 0.9 - 0.2 * i) / 0.5)
        if k > 0:
            ctx.save(); ctx.translate(x, 205 - 40 * (1 - k)); ctx.scale(k, k)
            for j in range(3):
                ctx.rectangle(-75 + 6 * j, -26 - 30 * j, 150 - 12 * j, 28); stroke_fill(ctx, (c, SEPIA, CREAM)[j], INK, 5)
            ctx.restore()
    retol(ctx, "Knowledge", W / 2, 520, t - 1.6, 60)


def hora(ctx, t, d):  # «I ha arribat l'hora de travessar-les.»
    mar_obert(ctx, t + 4, 0.3 + 0.7 * ease(t / d))


def historia(ctx, t, d):  # «Aquest vaixell té una història.»
    arxiu(ctx, I1, t / d, (0.25, 0.40, 0.74, 0.74), (0.30, 0.44, 0.68, 0.70))


def trampes(ctx, t, d):  # «I les trampes que el seu autor va trobar a la nostra ment encara ens enganyen avui.»
    for i, c in enumerate((BLUE, ORANGE, CREAM, SEPIA)):
        k = spring((t - 0.25 * i) / 0.5)
        if k > 0:
            mascara(ctx, 390 + 380 * i, 540 + 30 * math.sin(t * 2 + i), 1.25 * k, c, i, t)


# inicis segons les pauses de la veu catalana (silencedetect)
PLANS = [(0.0, londres), (3.1, llibre_surt), (6.0, portada), (9.1, travessa), (12.7, columnes_nom), (15.1, estret),
         (18.5, final_mon), (21.8, desconegut), (24.9, coneixement), (31.2, hora), (33.5, historia), (35.5, trampes)]
DURADA = 42.2
BLOC = Bloc(DURADA, PLANS)

if __name__ == "__main__":
    if sys.argv[1] == "fotos":
        BLOC.fotos(sys.argv[2:], "/tmp/b1")
    else:
        BLOC.render(sys.argv[2])
