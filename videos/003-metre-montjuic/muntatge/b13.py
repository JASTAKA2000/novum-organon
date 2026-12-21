"""Bloc 13. Repetir no ho arregla tot."""
from escenes import *


def errors(ctx, t, d):  # «Recordeu la promesa del cercle repetidor.»
    q1 = ara() - temps.quan(13, "Funciona amb")
    if q1 > 0:
        tirs(ctx, 560, 520, 300, 12, (0, 0), clamp(q1 / 2.5) if q1 < 2.8 else 1.0)
    retol(ctx, "RANDOM", 560, 920, q1 - 0.5, 52, BLUE)
    q2 = ara() - temps.quan(13, "Però hi ha errors")
    if q2 > 0:
        tirs(ctx, 1360, 520, 300, 12, (0.45, -0.25), clamp(q2 / 2.5) if q2 < 2.8 else 1.0, color=RED, llavor=9)
        retol(ctx, "SYSTEMATIC", 1360, 920, q2 - 0.5, 52, RED)
    if q1 <= 0:
        lamina(ctx, "I4d.jpg", (0.05, 0.05, 0.95, 0.95), (700, 140, 520, 660), t, d=d)


def ombra(ctx, t, d):  # «I pesen més.»
    lamina(ctx, "I4d.jpg", (0.05, 0.05, 0.95, 0.95), (620, 100, 680, 860), t, d=d)
    ctx.rectangle(980, 360, 180, 300); ctx.set_source_rgba(*RED, 0.35 * ease(t / 0.6)); ctx.fill()


def minims(ctx, t, d):  # «Per a Ken Alder, el que deixa…»
    import random
    rnd = random.Random(2)
    pts = [(300 + i * 110, 820 - i * 46 + rnd.gauss(0, 50)) for i in range(13)]
    for i, (x, y) in enumerate(pts):
        if t - 0.2 - i * 0.05 > 0:
            ctx.arc(x, y, 12, 0, 6.3); stroke_fill(ctx, BLUE, INK, 3, volum=False)
    s = ease((t - 1.2) / 1.0)
    ctx.move_to(240, 846); ctx.line_to(240 + (1700 - 240) * s, 846 - (1700 - 240) * s * 46 / 110)
    ctx.set_source_rgb(*ORANGE); ctx.set_line_width(7); ctx.stroke()
    k = 1 - 0.6 * ease((t - 2.2) / 1.2)
    for (x, y) in pts:
        yl = 846 - (x - 240) * 46 / 110
        if s >= 1:
            ctx.move_to(x, yl); ctx.line_to(x, yl + (y - yl) * k); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    retol(ctx, "LEAST SQUARES", 1400, 160, t - 1.6, 54, ORANGE)


def fils(ctx, t, d):  # «Legendre els publica el 1805…»
    nus = (1440, 540)
    orig = [(300, 220, "LEGENDRE 1805", RED, "Legendre els publica"), (300, 540, "GAUSS", NIGHT, "Però Gauss"),
            (300, 860, "EARLIER METHODS", SEPIA, "i hi havia altres")]
    for x, y, et, c, fr in orig:
        q = ara() - temps.quan(13, fr)
        if q <= 0:
            continue
        s = ease(q / 1.2)
        ctx.move_to(x + 300, y)
        ctx.curve_to(x + 600, y, nus[0] - 400, nus[1], x + 300 + (nus[0] - x - 300) * s, y + (nus[1] - y) * s)
        ctx.set_source_rgb(*c); ctx.set_line_width(10); ctx.stroke()
        retol(ctx, et, x + 140, y, q, 40, c)
    q = ara() - temps.quan(13, "Tenen més d'un")
    if q > 0:
        ctx.arc(nus[0], nus[1], 50 * spring(clamp(q / 0.4)), 0, 6.3); stroke_fill(ctx, GOLD, INK, 5)


def barres(ctx, t, d):  # «Des del 1983…»
    q0 = ara() - temps.quan(13, "Però, segons Alder")
    if q0 <= 0:
        s = ease((t - 0.3) / 1.2)
        regle_metre(ctx, 260, 620, 1400)
        ctx.move_to(260, 480); ctx.line_to(260 + 1400 * s, 480); ctx.set_source_rgb(*GOLD); ctx.set_line_width(16); ctx.stroke()
        ctx.arc(260 + 1400 * s, 480, 24, 0, 6.3); ctx.set_source_rgb(*GOLD); ctx.fill()
        retol(ctx, "1983", 960, 240, t - 0.6, 64, NIGHT)
        retol(ctx, "SPEED OF LIGHT", 960, 860, t - 1.0, 48, INK)
        return
    anys = ["1799", "1889", "1960", "1983"]
    for i, a in enumerate(anys):
        q = q0 - i * 0.5
        if q <= 0:
            continue
        y = 200 + i * 200
        k = spring(clamp(q / 0.4))
        ctx.rectangle(500, y - 30, 1000 * k, 60); stroke_fill(ctx, CREAM, INK, 4)
        ctx.rectangle(500 + 1000 * k - 30, y - 30, 30, 60); ctx.set_source_rgb(*RED); ctx.fill()
        text(ctx, a, 420, y + 14, 40, INK)
        if i > 0:
            fletxa(ctx, 1560, y - 170, 1560, y - 40, clamp(q / 0.5), INK, 5)
    retol(ctx, "ABOUT 0.2 mm", 1700, 960, q0 - 2.0, 46, RED)


ANCORES = [("", errors), ("Per a Ken Alder", minims), ("Legendre els publica", fils), ("Des del 1983", barres)]

if __name__ == "__main__":
    executa(13, ANCORES, "b13")
