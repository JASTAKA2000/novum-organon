"""Bloc 4. Els quatre ídols."""
import math, sys
from comu import *
from dibuix import *
from titella import bacon
from retalls import dibuixa

IDOLS = [("Tribe", BLUE, 0), ("Cave", ORANGE, 1), ("Marketplace", CREAM, 2), ("Theatre", SEPIA, 3)]


def terra(ctx, y=960):
    ctx.move_to(0, y); ctx.line_to(W, y); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()


def pregunta(ctx, t, d):  # «Abans de proposar el seu mètode, Bacon fa una cosa molt moderna: es pregunta per què ens equivoquem.»
    bacon(ctx, 620, 560, 1.15, t, 0.0, t / 0.8)
    k = spring((t - 4.0) / 0.5)
    if k > 0:
        ctx.save(); ctx.translate(1300, 380); ctx.scale(k, k)
        ctx.move_to(-230, -130); ctx.curve_to(-230, -210, 230, -210, 230, -130); ctx.line_to(230, 90)
        ctx.curve_to(230, 140, -120, 140, -160, 130); ctx.line_to(-260, 200); ctx.line_to(-220, 90); ctx.close_path()
        stroke_fill(ctx, CREAM, INK, 6)
        text(ctx, "Why do we", 0, -40, 52); text(ctx, "get it wrong?", 0, 40, 52, ORANGE)
        ctx.restore()





def idols(ctx, t, d):  # «La seva resposta són els ídols. Imatges falses que ens enganyen la ment.»
    dibuixa(ctx, "idol", 640, 560, 820 * spring(t / 0.5) + 1, t, 1.0, balanceig=0.03)
    retol(ctx, "Idols", 1300, 380, t - 0.6, 90)
    retol(ctx, "false images", 1300, 560, t - 2.6, 56, ORANGE)
    retol(ctx, "Cycladic figure, c. 2500 BC", 640, 1010, t - 0.8, 30, SEPIA)


def quatre(ctx, t, d):  # «N'identifica quatre.»
    for i, (nom, c, e) in enumerate(IDOLS):
        k = spring((t - 0.18 * i) / 0.45)
        if k > 0:
            mascara(ctx, 330 + 420 * i, 500, 1.2 * k, c, e, t)
            text(ctx, str(i + 1), 330 + 420 * i, 830, 80 * k, ORANGE, contorn=INK)





def tribu(ctx, t, d):  # «Els ídols de la tribu: els errors que compartim tots els humans.»
    arxiu(ctx, "I31.jpg", t / d, (0.0, 0.05, 1.0, 0.95), (0.10, 0.15, 0.90, 0.85))
    mascara(ctx, 230, 200, 0.6, BLUE, 0, t)
    retol(ctx, "Idols of the Tribe", W / 2, 1000, t - 0.5, 56, BLUE)


def mirall(ctx, t, d):  # «La nostra ment deforma el que percep, com un mirall que no és pla.»
    arxiu(ctx, "I32.jpg", t / d, (0.0, 0.0, 1.0, 1.0), (0.05, 0.0, 0.70, 1.0))
    retol(ctx, "A convex mirror (van Eyck, 1434)", W / 2, 1000, t - 0.8, 38, SEPIA)


def cova(ctx, t, d):  # «Els ídols de la cova: els errors de cadascú. El que creiem per com ens han educat...»
    arxiu(ctx, "I34.jpg", t / d, (0.0, 0.05, 1.0, 0.95), (0.15, 0.20, 0.85, 0.80))
    mascara(ctx, 230, 200, 0.6, ORANGE, 1, t)
    for i, (s, x) in enumerate((("Upbringing", 1580), ("Experience", 1600))):
        retol(ctx, s, x, 300 + 160 * i, t - 3.4 - 1.0 * i, 50, (BLUE, ORANGE)[i])
    retol(ctx, "Idols of the Cave", W / 2, 1000, t - 0.5, 56, ORANGE)





def mercat(ctx, t, d):  # «Els ídols del mercat: els errors que neixen de les paraules...»
    arxiu(ctx, "I36.jpg", t / d, (0.0, 0.05, 1.0, 0.95), (0.20, 0.30, 0.80, 0.80))
    mascara(ctx, 230, 200, 0.6, CREAM, 2, t)
    retol(ctx, "words", W / 2, 420, t - 1.7, 64, ORANGE)
    retol(ctx, "Idols of the Marketplace", W / 2, 1000, t - 0.5, 56)


def teatre(ctx, t, d):  # «I els ídols del teatre: els errors que hem après dels grans sistemes filosòfics...»
    arxiu(ctx, "I45.jpg", t / d, (0.0, 0.0, 1.0, 1.0), (0.08, 0.08, 0.92, 0.92), marc=(980, 110, 820, 820))
    dibuixa(ctx, "mascara", 520, 520, 600 * spring((t - 0.2) / 0.5) + 1, t)
    retol(ctx, "The four elements (1472)", 1390, 1000, t - 1.8, 36, SEPIA)
    retol(ctx, "Idols of the Theatre", 520, 960, t - 0.5, 56, SEPIA)


def llista(ctx, t, d):  # «Quatre segles després, encara és una bona llista de comprovació...»
    ctx.save(); ctx.translate(W / 2, 540); ctx.rotate(-0.02)
    ctx.rectangle(-430 + 14, -420 + 18, 860, 840); ctx.set_source_rgba(*INK, 0.25); ctx.fill()
    ctx.rectangle(-430, -420, 860, 840); stroke_fill(ctx, CREAM, INK, 7)
    text(ctx, "Before you believe it:", 0, -300, 50, BLUE)
    for i, (nom, c, _) in enumerate(IDOLS):
        y = -160 + 150 * i
        ctx.rectangle(-330, y - 45, 70, 70); stroke_fill(ctx, CREAM, INK, 6)
        text(ctx, nom, -220, y + 12, 56, INK, centre=False)
        p = ease((t - 1.0 - 0.7 * i) / 0.35)
        if p > 0:
            ctx.move_to(-320, y - 10); ctx.line_to(-320 + 30 * min(p * 2, 1), y + 15)
            if p > 0.5:
                ctx.line_to(-290 + 70 * (p - 0.5) * 2, y + 15 - 85 * (p - 0.5) * 2)
            ctx.set_source_rgb(*ORANGE); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()
    retol(ctx, "400 years later", 1560, 180, t - 0.3, 46, ORANGE)


PLANS = [(0.0, pregunta), (6.8, idols), (11.8, quatre), (13.4, tribu), (17.6, mirall), (21.7, cova), (28.3, mercat),
         (36.6, teatre), (46.1, llista)]
DURADA = 60.2
BLOC = Bloc(DURADA, PLANS)

if __name__ == "__main__":
    if sys.argv[1] == "fotos":
        BLOC.fotos(sys.argv[2:], "/tmp/b4")
    else:
        BLOC.render(sys.argv[2])
