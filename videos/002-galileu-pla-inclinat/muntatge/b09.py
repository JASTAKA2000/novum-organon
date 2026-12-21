"""Bloc 9. Un rellotge d'aigua."""
from escenes import *


def rellotge(ctx, t, d):  # «L'aparell no mesura segons. Mesura aigua…»
    ctx.rectangle(1300, 140, 300, 220); stroke_fill(ctx, CREAM, INK, 6)
    ctx.rectangle(1306, 200, 288, 154); ctx.set_source_rgb(*WATER); ctx.fill()
    a0 = temps.quan(9, "Mentre la bola") if True else 0
    q = ara() - a0
    corre = 0 < q < 3.2
    s = clamp(q / 3.2)
    pla_inclinat(ctx, 1100, 860, 900, 300, 1.0, bola_s=s * s)
    rajoli(ctx, 1450, 360, 760, corre, t)
    got(ctx, 1450, 900, 0.65 * s)
    q2 = ara() - temps.quan(9, "Després, l'aigua")
    if q2 > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp(q2 / 0.4)); ctx.fill()
        lamina(ctx, "I59.jpg", (0.0, 0.0, 1.0, 1.0), (140, 160, 620, 760), q2, d=6)
        balanca(ctx, 1260, 360, -0.6 + 1.0 * ease((q2 - 0.8) / 1.0), ease((q2 - 0.3) / 0.5),
                plats=(lambda c: got(c, 0, -2, 0.3, 70, 90), lambda c: got(c, 0, -2, 0.6, 70, 90)))
        q3 = ara() - temps.quan(9, "La relació entre")
        retol(ctx, "1 : 2", 1260, 980, q3, 64, BLUE)


def pols(ctx, t, d):  # «Salviati assegura que, en repetir les proves…»
    lamina(ctx, "I61.jpg", (0.0, 0.0, 1.0, 1.0), (140, 140, 560, 800), t, d=d)
    x0 = 820
    ctx.move_to(x0, 540)
    for i in range(400):
        x = x0 + i * 2.4
        ph = (i % 100) / 100
        y = 540 - (160 * math.exp(-((ph - 0.3) * 18) ** 2) - 60 * math.exp(-((ph - 0.42) * 20) ** 2))
        ctx.line_to(x, y)
    ctx.set_source_rgb(*ORANGE); ctx.set_line_width(7); ctx.stroke()
    q = ara() - temps.quan(9, "la diferència")
    if q > 0:
        for k in range(10):
            xx = x0 + 240 + k * 24
            ctx.rectangle(xx, 700, 20, 40); stroke_fill(ctx, BLUE if k == 0 and q > 0.8 else CREAM, INK, 3, volum=False)
        retol(ctx, "1/10", x0 + 360, 820, q - 0.8, 56, BLUE)
    q2 = ara() - temps.quan(9, "El temps es converteix")
    if q2 > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp(q2 / 0.4)); ctx.fill()
        balanca(ctx, 960, 360, 0.0, 1.0, plats=(lambda c: got(c, 0, -2, 0.5, 70, 90), None))


ANCORES = [("", rellotge), ("Salviati assegura", pols)]

if __name__ == "__main__":
    executa(9, ANCORES, "b09")
