"""Bloc 9. Tancament: per què aquest canal."""
import math, sys
import cairocffi as cairo
from comu import *
from dibuix import *

LOGO = cairo.ImageSurface.create_from_png(__import__("os").path.join(__import__("os").path.dirname(__file__), "logo.png"))
PROGRAMA = [("Doubt authority", BLUE), ("Watch your own errors", ORANGE), ("Seek the cases against you", BLUE),
            ("Work as a team", ORANGE)]


def programa(ctx, t, d):  # «posar per escrit un programa: dubtar de les autoritats, vigilar ..., treballar en equip.»
    ctx.save(); ctx.translate(W / 2, 540); ctx.rotate(-0.015)
    ctx.rectangle(-560 + 14, -440 + 18, 1120, 880); ctx.set_source_rgba(*INK, 0.25); ctx.fill()
    ctx.rectangle(-560, -440, 1120, 880); stroke_fill(ctx, CREAM, INK, 7)
    text(ctx, "Bacon's programme", 0, -320, 60, INK)
    for i, (s, c) in enumerate(PROGRAMA):
        t0 = (3.6, 4.9, 6.4, 8.6)[i]
        k = ease((t - t0) / 0.35)
        if k <= 0:
            continue
        y = -170 + 140 * i
        ctx.arc(-440, y - 18, 30 * spring((t - t0) / 0.4), 0, 2 * math.pi); stroke_fill(ctx, c, INK, 5)
        ctx.push_group(); text(ctx, s, -380, y, 56, INK, centre=False); ctx.pop_group_to_source(); ctx.paint_with_alpha(k)
    ctx.restore()


def canal(ctx, t, d):  # «Aquest canal es diu Novum Organum per això. Com el llibre de Bacon: l'eina d'Aristòtil, feta de nou.»
    k = spring(t / 0.6)
    s = 0.62 * k
    if s > 0.001:
        ctx.save(); ctx.translate(W / 2, 470); ctx.scale(s, s)
        ctx.set_source_surface(LOGO, -LOGO.get_width() / 2, -LOGO.get_height() / 2); ctx.paint(); ctx.restore()
    retol(ctx, "Novum Organum", W / 2, 880, t - 0.5, 72)
    retol(ctx, "Aristotle's tool, made new", W / 2, 1000, t - 4.4, 44, ORANGE)


def saber(ctx, t, d):  # «Aquí explicarem com hem arribat a saber el que sabem. Qui ho va descobrir, amb quines eines, ...»
    retol(ctx, "How we came to know what we know", W / 2, 220, t - 0.2, 62)
    icones = [("Who", BLUE), ("With what tools", ORANGE), ("What people thought", BLUE)]
    for i, (s, c) in enumerate(icones):
        k = spring((t - 3.2 - 0.9 * i) / 0.5)
        if k <= 0:
            continue
        x = 420 + 540 * i
        ctx.save(); ctx.translate(x, 600); ctx.scale(k, k)
        ctx.arc(0, 0, 130, 0, 2 * math.pi); stroke_fill(ctx, c, INK, 8)
        if i == 0:  # una persona
            ctx.arc(0, -35, 40, 0, 2 * math.pi); stroke_fill(ctx, CREAM, INK, 6)
            ctx.move_to(-60, 80); ctx.curve_to(-60, 10, 60, 10, 60, 80); ctx.close_path(); stroke_fill(ctx, CREAM, INK, 6)
        elif i == 1:  # una eina (compàs)
            ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(0, -80); ctx.line_to(-55, 80); ctx.move_to(0, -80); ctx.line_to(55, 80); ctx.stroke()
            ctx.arc(0, -80, 18, 0, 2 * math.pi); stroke_fill(ctx, CREAM, INK, 5)
        else:  # gent de l'època
            for j, dx in enumerate((-55, 0, 55)):
                ctx.arc(dx, -20 + 10 * (j % 2), 28, 0, 2 * math.pi); stroke_fill(ctx, CREAM, INK, 5)
                ctx.move_to(dx - 35, 70); ctx.curve_to(dx - 35, 20, dx + 35, 20, dx + 35, 70); ctx.close_path()
                stroke_fill(ctx, CREAM, INK, 5)
        ctx.restore()
        text(ctx, s, x, 830, 48)


def pla_inclinat(ctx, t, d):  # «I començarem per un contemporani de Bacon ... un italià que deixava rodolar boles per un pla inclinat. Galileu.»
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(300, 880); ctx.line_to(1620, 880); ctx.line_to(300, 420); ctx.close_path(); stroke_fill(ctx, (0.80, 0.66, 0.40), INK, 8)
    ctx.move_to(300, 400); ctx.line_to(1620, 860); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    # la bola roda (accelera)
    tt = (t - 5.5) % 3.0 if t > 5.5 else 0
    s = 0.5 * 1.0 * tt ** 2 / 4.5
    s = min(s, 1.0)
    x = 330 + 1240 * s; y = 395 + 445 * s
    ctx.arc(x, y - 42, 42, 0, 2 * math.pi); stroke_fill(ctx, BLUE, INK, 6)
    ctx.save(); ctx.translate(x, y - 42); ctx.rotate(s * 30); ctx.move_to(-30, 0); ctx.line_to(30, 0)
    ctx.set_source_rgb(*CREAM); ctx.set_line_width(6); ctx.stroke(); ctx.restore()
    retol(ctx, "Italy", 520, 220, t - 5.8, 50, ORANGE)
    retol(ctx, "Galileo", W / 2, 180, t - 9.4, 80, BLUE)
    if t > 10.6:  # «Ens veiem al vídeo següent.»
        retol(ctx, "Next video", 1500, 320, t - 10.7, 50, ORANGE)


def adeu(ctx, t, d):  # final: el vaixell s'allunya cap a l'horitzó
    mar_obert(ctx, t + 10, 1 - ease(t / max(d, 1)), columnes=True)


PLANS = [(0.0, programa), (10.2, canal), (17.0, saber), (24.7, pla_inclinat), (36.6, adeu)]
DURADA = 40.2
BLOC = Bloc(DURADA, PLANS)

if __name__ == "__main__":
    if sys.argv[1] == "fotos":
        BLOC.fotos(sys.argv[2:], "/tmp/b9")
    else:
        BLOC.render(sys.argv[2])
