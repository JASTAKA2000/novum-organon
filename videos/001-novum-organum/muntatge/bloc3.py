"""Bloc 3. El problema: llegir els antics (Aristòtil, el sil·logisme, l'Organon)."""
import math, sys
from comu import *
from dibuix import *

I1 = "I1-frontispici-Huntington.jpg"


def bust(ctx, x, y, s, t):
    """Bust d'Aristòtil de dibuix (marbre): cap, barba arrissada, pedestal."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(0.02 * math.sin(t * 1.5))
    marbre = (0.93, 0.91, 0.86)
    ctx.rectangle(-150, 260, 300, 60); stroke_fill(ctx, SEPIA, INK, 7)
    ctx.rectangle(-110, 200, 220, 64); stroke_fill(ctx, marbre, INK, 7)
    ctx.move_to(-170, 210); ctx.curve_to(-170, 90, -100, 60, 0, 60); ctx.curve_to(100, 60, 170, 90, 170, 210)
    ctx.close_path(); stroke_fill(ctx, marbre, INK, 7)                                   # espatlles
    ctx.save(); ctx.scale(1, 1.15); ctx.arc(0, -90, 105, 0, 2 * math.pi); ctx.restore(); stroke_fill(ctx, marbre, INK, 7)
    for i in range(7):  # barba de rínxols
        a = math.pi * (0.15 + 0.7 * i / 6)
        ctx.arc(95 * math.cos(a), -40 + 95 * math.sin(a) * 0.9, 34, 0, 2 * math.pi); stroke_fill(ctx, marbre, INK, 6)
    for i in range(6):  # cabell
        ctx.arc(-80 + 32 * i, -190 + 8 * abs(i - 2.5), 30, 0, 2 * math.pi); stroke_fill(ctx, marbre, INK, 6)
    ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for sx in (-1, 1):
        ctx.move_to(sx * 22 - 22 * (sx < 0), -95); ctx.line_to(sx * 58 - 0 * sx, -95); ctx.stroke()  # ulls tancats
    ctx.move_to(0, -80); ctx.line_to(-12, -30); ctx.line_to(8, -30); ctx.stroke()                       # nas
    ctx.restore()


def entendre(ctx, t, d):  # «Per entendre per què aquest llibre era tan important,»
    marc = (W / 2 - 300, 60, 600, 960)
    arxiu(ctx, I1, t / d, (0.0, 0.0, 1.0, 1.0), (0.05, 0.05, 0.95, 0.95), marc=marc)


def segle(ctx, t, d):  # «cal saber com s'estudiava la natura a principis del segle XVII.»
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(200, 620); ctx.line_to(200 + 1520 * ease(t / 0.8), 620); ctx.set_source_rgb(*INK); ctx.set_line_width(8)
    ctx.stroke()
    for i, a in enumerate(("1500", "1600", "1700")):
        x = 360 + 600 * i
        if t > 0.3 + 0.15 * i:
            ctx.move_to(x, 600); ctx.line_to(x, 640); ctx.stroke(); text(ctx, a, x, 720, 54)
    k = spring((t - 0.9) / 0.5)
    if k > 0:
        ctx.save(); ctx.translate(990, 500); ctx.scale(k, k)
        ctx.move_to(0, 80); ctx.line_to(-40, 10); ctx.line_to(40, 10); ctx.close_path(); stroke_fill(ctx, ORANGE, INK, 5)
        ctx.restore()
    retol(ctx, "Early 1600s", 990, 380, t - 1.1, 56, ORANGE)


def universitats(ctx, t, d):  # «A les universitats, la gran autoritat era Aristòtil, que havia viscut ...»
    bust(ctx, 700, 520, 1.3 * spring(t / 0.6), t)
    retol(ctx, "Aristotle", 1250, 330, t - 0.8, 66)
    retol(ctx, "384–322 BC", 1250, 470, t - 4.5, 50, ORANGE)
    retol(ctx, "~2,000 years earlier", 1250, 610, t - 5.4, 46)


def peix(ctx, x, y, s, c):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-90, 0); ctx.curve_to(-40, -60, 50, -60, 90, 0); ctx.curve_to(50, 60, -40, 60, -90, 0); ctx.close_path()
    stroke_fill(ctx, c, INK, 6)
    ctx.move_to(-90, 0); ctx.line_to(-150, -45); ctx.line_to(-150, 45); ctx.close_path(); stroke_fill(ctx, c, INK, 6)
    ctx.arc(50, -10, 8, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def planta(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 120); ctx.curve_to(10, 40, -10, -40, 0, -120); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    for k, sx in enumerate((-1, 1, -1, 1)):
        ctx.save(); ctx.translate(0, 80 - 60 * k); ctx.rotate(sx * 0.7); ctx.scale(1, 0.45)
        ctx.arc(sx * 55, 0, 55, 0, 2 * math.pi); ctx.restore(); stroke_fill(ctx, (0.45, 0.66, 0.36), INK, 6)
    ctx.restore()


def observava(ctx, t, d):  # «Aristòtil havia observat molt la natura.»
    bust(ctx, 520, 540, 1.1, t)
    peix(ctx, 1150, 420 + 12 * math.sin(t * 3), 1.2 * spring((t - 0.2) / 0.5), SEA)
    planta(ctx, 1500, 640, 1.3 * spring((t - 0.5) / 0.5))
    peix(ctx, 1200, 780 + 10 * math.sin(t * 3 + 1), 0.9 * spring((t - 0.8) / 0.5), ORANGE)


def estudiant(ctx, x, y, s, c, t, i):
    ctx.save(); ctx.translate(x, y + 4 * math.sin(t * 3 + i)); ctx.scale(s, s)
    ctx.move_to(-60, 120); ctx.curve_to(-70, 20, -40, -10, 0, -10); ctx.curve_to(40, -10, 70, 20, 60, 120); ctx.close_path()
    stroke_fill(ctx, c, INK, 6)
    ctx.arc(0, -60, 45, 0, 2 * math.pi); stroke_fill(ctx, (0.96, 0.86, 0.74), INK, 6)
    ctx.arc(0, -78, 46, math.pi, 2 * math.pi); stroke_fill(ctx, INK, INK, 4)  # birret
    ctx.restore()


def aula(ctx, t, d):  # «Però a les aules, saber volia dir sobretot llegir-lo, comentar-lo i discutir-lo.»
    ctx.rectangle(820, 420, 280, 360); stroke_fill(ctx, (0.52, 0.30, 0.18), INK, 7)           # càtedra
    ctx.move_to(780, 420); ctx.line_to(1140, 420); ctx.line_to(1100, 380); ctx.line_to(820, 380); ctx.close_path()
    stroke_fill(ctx, SEPIA, INK, 6)
    estudiant(ctx, 960, 290, 1.2, INK, t, 0)                                                 # mestre
    ctx.save(); ctx.translate(960, 360); ctx.rotate(-0.05)                                    # llibre obert
    ctx.move_to(-110, -40); ctx.line_to(0, -20); ctx.line_to(110, -40); ctx.line_to(110, 30); ctx.line_to(0, 45)
    ctx.line_to(-110, 30); ctx.close_path(); stroke_fill(ctx, CREAM, INK, 5); ctx.restore()
    for i, x in enumerate((260, 480, 1440, 1660)):
        estudiant(ctx, x, 830, 1.0, (BLUE, ORANGE, SEA, SEPIA)[i], t, i + 1)
    for i, (s, x) in enumerate((("Read", 380), ("Comment", 960), ("Debate", 1540))):
        retol(ctx, s, x, 950 if i != 1 else 1000, t - 1.2 - 1.2 * i, 50, (BLUE, ORANGE, BLUE)[i])


def sillogisme(ctx, t, d):  # «I l'eina principal per raonar era el sil·logisme.»
    retol(ctx, "Syllogism", W / 2, 540, t - 0.1, 110)


def funciona(ctx, t, d):  # «Funciona així: parteixes d'una veritat general i en dedueixes un cas concret.»
    k = spring(t / 0.5)
    ctx.arc(W / 2, 330, 210 * k, 0, 2 * math.pi); stroke_fill(ctx, SEA, INK, 7)
    if t > 0.5:
        text(ctx, "GENERAL", W / 2, 350, 56, INK)
    p = ease((t - 2.0) / 0.8)
    if p > 0:
        ctx.move_to(W / 2, 560); ctx.line_to(W / 2, 560 + 180 * p); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
        if p >= 1:
            ctx.move_to(W / 2 - 40, 720); ctx.line_to(W / 2, 770); ctx.line_to(W / 2 + 40, 720); ctx.stroke()
    q = spring((t - 2.8) / 0.5)
    if q > 0:
        ctx.arc(W / 2, 880, 90 * q, 0, 2 * math.pi); stroke_fill(ctx, ORANGE, INK, 7)
        text(ctx, "CASE", W / 2, 898, 44 * q, INK)


SIL = [("All men are mortal.", 0.0), ("Socrates is a man.", 2.2), ("So Socrates is mortal.", 4.0)]


def exemple(ctx, t, d):  # «Tots els homes són mortals. Sòcrates és un home. Per tant, Sòcrates és mortal.»
    for i, (s, t0) in enumerate(SIL):
        k = ease((t - t0) / 0.4)
        if k <= 0:
            continue
        y = 330 + 190 * i
        ctx.save(); ctx.translate((1 - k) * -80, 0)
        ctx.push_group(); text(ctx, s, W / 2, y, 84, INK if i < 2 else BLUE); ctx.pop_group_to_source(); ctx.paint_with_alpha(k)
        ctx.restore()
    if t > 4.0:
        ctx.move_to(560, 540); ctx.line_to(1360, 540); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()


def ordenar(ctx, t, d):  # «És una eina impecable per ordenar el que ja saps.»
    for f in range(3):
        y = 340 + 230 * f
        ctx.move_to(460, y + 70); ctx.line_to(1460, y + 70); ctx.set_source_rgb(*SEPIA); ctx.set_line_width(14); ctx.stroke()
        for i in range(9):
            k = spring((t - 0.05 * (f * 9 + i)) / 0.4)
            if k <= 0:
                continue
            h = 120 + 20 * ((i * 7 + f) % 3)
            ctx.save(); ctx.translate(520 + i * 105, y + 63); ctx.scale(1, k)
            ctx.rectangle(-38, -h, 76, h); stroke_fill(ctx, (BLUE, ORANGE, CREAM, SEA)[(i + f) % 4], INK, 5)
            ctx.restore()


def limit(ctx, t, d):  # «Però té un límit: comença per les veritats generals i baixa cap als casos.»
    ctx.arc(W / 2, 260, 170, 0, 2 * math.pi); stroke_fill(ctx, SEA, INK, 7); text(ctx, "GENERAL", W / 2, 280, 50)
    p = ease((t - 1.3) / 1.0)
    for i, x in enumerate((660, 960, 1260)):
        if p <= 0:
            continue
        ctx.move_to(W / 2, 440); ctx.line_to(W / 2 + (x - W / 2) * p, 440 + 280 * p)
        ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
        if p >= 1:
            ctx.arc(x, 820, 80, 0, 2 * math.pi); stroke_fill(ctx, ORANGE, INK, 6)
    retol(ctx, "Down only", 1500, 560, t - 2.4, 50, ORANGE)


def no_nova(ctx, t, d):  # «Segons Bacon, mai no et porta a descobrir una veritat general nova.»
    ctx.arc(W / 2, 260, 170, 0, 2 * math.pi); stroke_fill(ctx, SEA, INK, 7); text(ctx, "GENERAL", W / 2, 280, 50)
    for x in (660, 960, 1260):
        ctx.arc(x, 820, 80, 0, 2 * math.pi); stroke_fill(ctx, ORANGE, INK, 6)
    k = spring((t - 0.5) / 0.5)
    if k > 0:
        ctx.save(); ctx.translate(1550, 260); ctx.scale(k, k)
        ctx.set_dash([18, 14]); ctx.arc(0, 0, 150, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
        ctx.set_dash([]); text(ctx, "NEW?", 0, 18, 60, BLUE); ctx.restore()
    p = ease((t - 1.4) / 0.6)
    if p > 0:
        ctx.move_to(1260, 740); ctx.line_to(1260 + 200 * p, 740 - 300 * p); ctx.set_source_rgb(*INK); ctx.set_line_width(10)
        ctx.stroke()
    q = ease((t - 2.2) / 0.4)
    if q > 0:
        ctx.set_source_rgb(*ORANGE); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(1300, 450); ctx.line_to(1300 + 140 * q, 450 + 140 * q); ctx.stroke()
        ctx.move_to(1440, 450); ctx.line_to(1440 - 140 * q, 450 + 140 * q); ctx.stroke()
    retol(ctx, "Bacon", 420, 260, t - 0.2, 56)


def llibre_obert(ctx, x, y, s, titol, color=BLUE, sub=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-230 + 14, -300 + 18, 460, 600); ctx.set_source_rgba(*INK, 0.25); ctx.fill()
    ctx.rectangle(-230, -300, 460, 600); stroke_fill(ctx, (0.52, 0.30, 0.18) if color is None else color, INK, 8)
    ctx.rectangle(-190, -260, 380, 520); ctx.set_source_rgb(*CREAM); ctx.set_line_width(5); ctx.stroke()
    text(ctx, titol, 0, -20 if sub else 20, 64, CREAM)
    if sub:
        text(ctx, sub, 0, 70, 64, CREAM)
    ctx.restore()


def organon(ctx, t, d):  # «Els escrits de lògica d'Aristòtil es coneixien amb un nom grec: l'Organon.»
    bust(ctx, 520, 560, 1.0, t)
    llibre_obert(ctx, 1280, 540, 0.95 * spring((t - 0.4) / 0.5), "ORGANON", (0.52, 0.30, 0.18))
    retol(ctx, "Greek", 1280, 120, t - 2.4, 46, ORANGE)


def compas(ctx, x, y, s, obre):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgb(*INK)
    for sx in (-1, 1):
        ctx.move_to(0, -220); ctx.line_to(sx * 160 * obre, 220); ctx.set_line_width(30); ctx.stroke()
        ctx.move_to(0, -220); ctx.line_to(sx * 160 * obre, 220); ctx.set_source_rgb(*SEPIA); ctx.set_line_width(16)
        ctx.stroke(); ctx.set_source_rgb(*INK)
    ctx.arc(0, -220, 36, 0, 2 * math.pi); stroke_fill(ctx, ORANGE, INK, 7)
    ctx.restore()


def instrument(ctx, t, d):  # «Vol dir l'instrument. L'eina per pensar.»
    compas(ctx, W / 2, 560, 1.4, 1.0 + 0.2 * math.sin(t * 2.5))
    retol(ctx, "Organon = instrument", W / 2, 140, t - 0.2, 60)
    retol(ctx, "a tool for thinking", W / 2, 960, t - 1.8, 54, ORANGE)


def nova(ctx, t, d):  # «Bacon va decidir que calia una eina nova. ... Novum Organum. El nou instrument.»
    p = ease((t - 0.3) / 0.8)
    llibre_obert(ctx, W / 2 - 520 * p, 560 + 60 * p, 0.9 - 0.25 * p, "ORGANON", (0.52, 0.30, 0.18))
    if p >= 1:
        # raigs de llum darrere del llibre nou: el nou instrument
        q = ease((t - 3.0) / 0.8)
        if q > 0:
            ctx.save(); ctx.translate(W / 2 + 300, 540)
            for i in range(16):
                a = i * math.pi / 8 + t * 0.15
                ctx.move_to(260 * math.cos(a), 260 * math.sin(a)); ctx.line_to(420 * q * math.cos(a), 420 * q * math.sin(a))
                ctx.set_source_rgb(*ORANGE); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
            ctx.restore()
        k = spring((t - 1.2) / 0.6)
        if k > 0:
            llibre_obert(ctx, W / 2 + 300, 540, 0.95 * k, "NOVUM", BLUE, "ORGANUM")
    retol(ctx, "The new instrument", W / 2 + 300, 980, t - 7.0, 56, ORANGE)


PLANS = [(0.0, entendre), (3.3, segle), (7.4, universitats), (13.9, observava), (16.9, aula), (22.6, sillogisme),
         (25.9, funciona), (31.4, exemple), (38.3, ordenar), (41.6, limit), (46.7, no_nova), (51.2, organon),
         (56.1, instrument), (59.5, nova)]
DURADA = 73.1
BLOC = Bloc(DURADA, PLANS)

if __name__ == "__main__":
    if sys.argv[1] == "fotos":
        BLOC.fotos(sys.argv[2:], "/tmp/b3")
    else:
        BLOC.render(sys.argv[2])
