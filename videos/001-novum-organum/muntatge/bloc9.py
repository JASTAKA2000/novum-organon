"""Bloc 9. Tancament: per què aquest canal."""
import math, sys
import cairocffi as cairo
from comu import *
from dibuix import *
from retalls import dibuixa
from titella import bacon

LOGO = cairo.ImageSurface.create_from_png("/home/claude/pilot/Logo Novum Organum.png")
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
    if k > 0.01:
        llibre(ctx, W / 2, 450, 1.35 * k)
    retol(ctx, "Novum Organum", W / 2, 880, t - 0.5, 72)
    retol(ctx, "Aristotle's tool, made new", W / 2, 1000, t - 4.4, 44, ORANGE)


def saber(ctx, t, d):  # «Aquí explicarem com hem arribat a saber el que sabem. Qui ho va descobrir, amb quines eines, ...»
    retol(ctx, "How we came to know what we know", W / 2, 200, t - 0.2, 62)
    for i, s in enumerate(("Who", "With what tools", "What people thought")):
        k = spring((t - 3.2 - 0.9 * i) / 0.5)
        if k <= 0:
            continue
        x = 420 + 540 * i
        if i == 0:
            bacon(ctx, x, 600, 0.55 * k, t)
        elif i == 1:
            dibuixa(ctx, "lent", x, 580, 400 * k, t)
        else:
            w, h = 440 * k, 320 * k
            arxiu(ctx, "I36.jpg", 0, (0.2, 0.3, 0.8, 0.8), (0.2, 0.3, 0.8, 0.8), marc=(x - w / 2, 580 - h / 2, w, h))
        text(ctx, s, x, 860, 48)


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
    if t > 1.0:  # una làmina de mecànica de l'època, al costat de l'esquema
        k = spring((t - 1.0) / 0.5)
        w, h = 520 * k, 380 * k
        if w > 4:
            arxiu(ctx, "I62.jpg", 0, (0, 0, 1, 1), (0, 0, 1, 1), marc=(1640 - w / 2, 300 - h / 2, w, h))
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
