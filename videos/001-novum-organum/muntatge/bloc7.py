"""Bloc 7. Una casa per a la ciència (projecte inacabat, Nova Atlàntida, Casa de Salomó, Royal Society)."""
import math, sys
from comu import *
from dibuix import *
from titella import bacon

I7 = "I7-sprat-royal-society.jpg"


def parts(ctx, t, d):  # «Bacon no va arribar a acabar ... sis parts ... el Novum Organum ... dos llibres.»
    for i in range(6):
        k = spring((t - 3.2 - 0.15 * i) / 0.45)
        if k <= 0:
            continue
        x = 260 + 280 * i
        ctx.save(); ctx.translate(x, 560); ctx.scale(k, k)
        ctx.rectangle(-110, -170, 220, 340); stroke_fill(ctx, CREAM, INK, 7)
        text(ctx, str(i + 1), 0, -80, 80, BLUE if i == 1 else INK)
        omple = (0.25, 0.4, 0.1, 0.2, 0.05, 0.15)[i] * ease((t - 4.0) / 1.0)
        ctx.rectangle(-80, 120 - 180 * omple, 160, 180 * omple); ctx.set_source_rgb(*(ORANGE if i == 1 else SEPIA)); ctx.fill()
        ctx.rectangle(-80, -60, 160, 180); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.restore()
    retol(ctx, "The Great Instauration: 6 parts", W / 2, 180, t - 0.4, 54)
    if t > 6.6:
        encercla(ctx, 420, 370, 660, 760, (t - 6.8) / 0.6, BLUE)
        retol(ctx, "Novum Organum: 2 books", 540, 900, t - 7.2, 46, BLUE)


def atlantida(ctx, t, d):  # «Però va deixar escrita una altra obra, que es va publicar poc després de la seva mort: la Nova Atlàntida.»
    k = spring((t - 0.2) / 0.5)
    ctx.save(); ctx.translate(W / 2, 560); ctx.scale(k + 0.001, k + 0.001); ctx.rotate(-0.03)
    ctx.rectangle(-300 + 14, -400 + 18, 600, 800); ctx.set_source_rgba(*INK, 0.25); ctx.fill()
    ctx.rectangle(-300, -400, 600, 800); stroke_fill(ctx, CREAM, INK, 7)          # portada recreada (dibuix)
    ctx.rectangle(-260, -360, 520, 720); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    text(ctx, "NEW", 0, -170, 90, INK); text(ctx, "ATLANTIS", 0, -60, 90, BLUE)
    ctx.move_to(-150, 20); ctx.line_to(150, 20); ctx.set_line_width(4); ctx.stroke()
    text(ctx, "1627", 0, 260, 64, INK)
    ctx.restore()
    retol(ctx, "Drawing, not the original page", 1520, 960, t - 0.8, 36, SEPIA)
    retol(ctx, "Published after his death", 420, 200, t - 1.6, 44, ORANGE)


def illa(ctx, t, d):  # «És una utopia. Uns navegants arriben a una illa desconeguda on hi ha ... la Casa de Salomó.»
    ctx.rectangle(0, 640, W, 440); ctx.set_source_rgb(*SEA); ctx.fill()
    ctx.move_to(0, 640); ctx.line_to(W, 640); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(980, 640); ctx.curve_to(1100, 380, 1700, 360, 1900, 640); ctx.close_path(); stroke_fill(ctx, LAND, INK, 7)
    k = spring((t - 2.4) / 0.6)
    if k > 0:  # la Casa de Salomó
        ctx.save(); ctx.translate(1450, 520); ctx.scale(k, k)
        ctx.rectangle(-170, -120, 340, 160); stroke_fill(ctx, CREAM, INK, 7)
        ctx.move_to(-200, -120); ctx.line_to(0, -230); ctx.line_to(200, -120); ctx.close_path(); stroke_fill(ctx, ORANGE, INK, 7)
        for x in (-110, -40, 30, 100):
            ctx.rectangle(x, -80, 30, 100); stroke_fill(ctx, BLUE, INK, 4)
        ctx.restore()
    vaixell(ctx, 300 + 380 * ease(t / d), 660, 0.4, t, 0.04 * math.sin(t * 2.6))
    onades(ctx, t, [(760, 10, 1.6), (900, 16, 2.3)])
    retol(ctx, "Utopia", 380, 200, t - 0.1, 56, ORANGE)
    retol(ctx, "Salomon's House", 1450, 200, t - 3.0, 56)


def savis(ctx, t, d, grups=None):
    for i in range(36):
        k = spring((t - 0.03 * i) / 0.4)
        if k <= 0:
            continue
        x = 360 + (i % 12) * 110; y = 360 + (i // 12) * 200
        c = (CREAM, SEPIA, SEA)[i // 12]
        if grups == "llum" and i < 12:
            c = ORANGE
        if grups == "interprets" and 12 <= i < 24:
            c = BLUE
        ctx.save(); ctx.translate(x, y + 4 * math.sin(t * 3 + i)); ctx.scale(0.8 * k, 0.8 * k)
        ctx.move_to(-40, 90); ctx.curve_to(-46, 10, -24, -8, 0, -8); ctx.curve_to(24, -8, 46, 10, 40, 90); ctx.close_path()
        stroke_fill(ctx, c, INK, 5)
        ctx.arc(0, -44, 32, 0, 2 * math.pi); stroke_fill(ctx, (0.96, 0.86, 0.74), INK, 5)
        ctx.restore()


def trentasis(ctx, t, d):  # «És un lloc dedicat a investigar la natura, amb trenta-sis savis, cadascun amb una feina.»
    savis(ctx, t, d)
    retol(ctx, "36 fellows", W / 2, 150, t - 1.2, 60)


def mercaders(ctx, t, d):  # «Uns viatgen a buscar coneixements: Bacon els anomena els mercaders de llum.»
    savis(ctx, 9, d, "llum")
    for i in range(12):  # llums que es mouen cap enfora
        x = 360 + i * 110 + 30 * math.sin(t * 2 + i); y = 300 - 40 * ease(t / 1.5)
        ctx.arc(x, y, 14, 0, 2 * math.pi); ctx.set_source_rgb(0.98, 0.82, 0.35); ctx.fill()
    retol(ctx, "Merchants of Light", W / 2, 150, t - 2.2, 60, ORANGE)


def interprets(ctx, t, d):  # «Uns altres en treuen les conclusions: els intèrprets de la natura.»
    savis(ctx, 9, d, "interprets")
    retol(ctx, "Interpreters of Nature", W / 2, 150, t - 2.2, 60, BLUE)


def equip(ctx, t, d):  # «Una ciència feta en equip, amb tasques repartides. Avui ens sembla normal. Llavors era una utopia.»
    pts = [(960 + 380 * math.cos(i * math.pi / 3 + 0.3), 540 + 300 * math.sin(i * math.pi / 3 + 0.3)) for i in range(6)]
    p = ease(t / 1.5)
    ctx.set_source_rgb(*SEPIA); ctx.set_line_width(6)
    for i in range(6):
        for j in range(i + 1, 6):
            if (i + j) % 2:
                (x0, y0), (x1, y1) = pts[i], pts[j]
                ctx.move_to(x0, y0); ctx.line_to(x0 + (x1 - x0) * p, y0 + (y1 - y0) * p); ctx.stroke()
    for i, (x, y) in enumerate(pts):
        ctx.arc(x, y, 70, 0, 2 * math.pi); stroke_fill(ctx, (BLUE, ORANGE, SEA, SEPIA, CREAM, BLUE)[i], INK, 7)
    retol(ctx, "Teamwork", W / 2, 540, t - 0.5, 64)
    retol(ctx, "Then: a utopia", W / 2, 1000, t - 5.4, 50, ORANGE)


def anys(ctx, t, d):  # «El 1660, trenta-quatre anys després de la seva mort, es va fundar a Londres la Royal Society...»
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(260, 620); ctx.line_to(1660, 620); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    for x, a in ((460, "1626"), (1460, "1660")):
        ctx.move_to(x, 600); ctx.line_to(x, 640); ctx.stroke(); text(ctx, a, x, 720, 60)
    p = ease((t - 0.6) / 1.2)
    ctx.move_to(460, 560); ctx.curve_to(760, 400 - 60 * p, 1160, 400 - 60 * p, 460 + 1000 * p, 560)
    ctx.set_source_rgb(*ORANGE); ctx.set_line_width(10); ctx.set_dash([20, 14]); ctx.stroke(); ctx.set_dash([])
    retol(ctx, "34 years", 960, 330, t - 1.6, 52, ORANGE)
    retol(ctx, "Royal Society, London", 1460, 880, t - 3.0, 52)


def referent(ctx, t, d):  # «Bacon era un dels seus grans referents. Va ser el moment de més prestigi de la seva obra.»
    marc = (W / 2 - 360, 30, 720, 1020)
    p = ease((t - 0.8) / 3.0)
    c0, c1 = (0.0, 0.0, 1.0, 1.0), (0.52, 0.36, 0.98, 0.92)
    caixa = [c0[i] + (c1[i] - c0[i]) * p for i in range(4)]
    arxiu(ctx, I7, 0, caixa, caixa, marc=marc)
    retol(ctx, "Francis Bacon", 1580, 400, t - 2.0, 50)
    retol(ctx, "“Artium Instaurator”", 1580, 540, t - 2.6, 40, ORANGE)
    retol(ctx, "Sprat, 1667", 330, 900, t - 0.6, 40, SEPIA)


PLANS = [(0.0, parts), (11.3, atlantida), (17.4, illa), (24.8, trentasis), (30.4, mercaders), (35.4, interprets),
         (39.8, equip), (47.5, anys), (56.7, referent)]
DURADA = 66.6
BLOC = Bloc(DURADA, PLANS)

if __name__ == "__main__":
    if sys.argv[1] == "fotos":
        BLOC.fotos(sys.argv[2:], "/tmp/b7")
    else:
        BLOC.render(sys.argv[2])
