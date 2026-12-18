"""Bloc 9. Dues tradicions, segons Kuhn (branques paral·leles, cap no va cap a l'altra)."""
from escenes import *


def branca(ctx, y, c, p):
    ctx.move_to(160, y); ctx.line_to(160 + 1600 * clamp(p), y); ctx.set_source_rgb(*c); ctx.set_line_width(18)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


def dues(ctx, t, d):  # «El 1976, Kuhn va proposar que al segle XVII convivien dues tradicions…»
    t0 = ara() - t
    a_cl = temps.quan(9, "Les ciències clàssiques") - t0
    a_bc = temps.quan(9, "Les baconianes") - t0
    a_es = temps.quan(9, "Baconianes per l'estil") - t0
    retol(ctx, "1976", 160, 110, t - 0.3, 50, ORANGE)
    retol(ctx, "Kuhn: two traditions", W / 2, 110, t - 0.8, 50)
    branca(ctx, 470, ORANGE, (t - a_cl) / 1.0)
    branca(ctx, 900, BLUE, (t - a_bc) / 1.0)
    retol(ctx, "Classical", 330, 330, t - a_cl, 44, ORANGE)
    retol(ctx, "Baconian", 330, 760, t - a_bc, 44, BLUE)
    for i, (f, c) in enumerate((("I42.png", (0.05, 0.05, 0.95, 0.95)), ("I62.jpg", (0, 0, 1, 1)))):
        k = fosa_in(t, a_cl + 1.5 + 0.7 * i)
        if k > 0.01:
            arxiu(ctx, f, 0, c, c, marc=(760 + 460 * i, 260, 320 * k, 320 * k))
    for i, (f, c) in enumerate((("I15.jpg", (0.05, 0.05, 0.95, 0.90)), ("I71.jpg", (0.02, 0.02, 0.98, 0.98)))):
        k = fosa_in(t, a_bc + 1.5 + 0.7 * i)
        if k > 0.01:
            arxiu(ctx, f, 0, c, c, marc=(760 + 460 * i, 690, 380 * k, 300 * k))
    retol(ctx, "By style, not by descent", W / 2, 1030, t - a_es, 42, SEPIA)


def fangar(ctx, t, d):  # «Kuhn veia les històries naturals baconianes com un fangar de fets…»
    pila(ctx, W / 2, 620, 12, t, 1.0, desordre=0.8, enfonsa=ease((t - 1.5) / 2.5))
    retol(ctx, "Morass", W / 2, 200, t - 1.4, 60, ORANGE)
    retol(ctx, "Kuhn, 1962", W / 2, 960, t - 0.3, 40)


def lugg(ctx, t, d):  # «És una tesi discutida. Andrew Lugg la va trobar massa neta…»
    for y, c in ((420, ORANGE), (700, BLUE)):
        ctx.move_to(160, y); ctx.line_to(1760, y); ctx.set_source_rgb(*c); ctx.set_line_width(18); ctx.stroke()
    for i in range(5):
        x = 360 + 320 * i
        q = ease((t - 2.0 - 0.4 * i) / 0.8)
        ctx.move_to(x, 420); ctx.line_to(x, 420 + 280 * q); ctx.set_source_rgba(*INK, 0.6); ctx.set_line_width(6)
        ctx.set_dash([12, 10]); ctx.stroke(); ctx.set_dash([])
    retol(ctx, "Disputed", W / 2, 180, t - 0.2, 54, ORANGE)
    retol(ctx, "Lugg, 1979: too neat", W / 2, 900, t - 1.2, 46)


ANCORES = [("", dues), ("Kuhn veia", fangar), ("És una tesi discutida", lugg)]

if __name__ == "__main__":
    executa(9, ANCORES, "b09")
