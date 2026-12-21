"""Bloc 12. Els papers de Florència."""
from escenes import *


def cronologia(ctx, t, d):  # «Quan es van fer aquestes proves? A Pàdua, cap al 1604…»
    xs = linia_anys(ctx, ["1592", "1604", "1609"], 900, min(2.0, t / 1.2))
    q = ara() - temps.quan(12, "Aquell any")
    if q > 0:
        lamina(ctx, "I49.jpg", (0.05, 0.05, 0.95, 0.95), (220, 120, 520, 640), q, d=6)
        targeta(ctx, 1260, 420, 760, 520, [], ease(q / 0.5), gir=0.02)
        ratlla(ctx, 960, 400, 960 + 500 * ease((q - 0.8) / 1.0), 400, 1.0, BLUE)   # velocitat
        text(ctx, "SPEED", 1060, 370, 36, BLUE)
        q9 = ara() - temps.quan(12, "Cap al 1609")
        cami = 1 - clamp(q9 / 0.8) if q9 > 0 else 1
        if cami > 0:
            ctx.move_to(960, 520); ctx.line_to(960 + 500 * ease((q - 0.8) / 1.0), 520)
            ctx.set_source_rgba(*ORANGE, cami); ctx.set_line_width(12); ctx.stroke()
            text(ctx, "DISTANCE", 1090, 490, 36, ORANGE)
    q2 = ara() - temps.quan(12, "Jürgen Renn")
    if q2 > 0:
        ctx.move_to(xs[1], 970); ctx.curve_to(xs[1], 1040, xs[0], 1040, xs[0], 970)
        ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        pregunta(ctx, xs[0], 1000, 90, q2 - 0.5)


def papers(ctx, t, d):  # «A Florència es conserven molts papers seus…»
    import random
    rnd = random.Random(4)
    ctx.rectangle(760, 640, 400, 300); stroke_fill(ctx, (0.55, 0.36, 0.22), INK, 6)
    for i in range(14):
        p = ease((t - 0.3 - i * 0.12) / 0.8)
        x = 960 + (rnd.random() - 0.5) * 1300 * p; y = 640 - rnd.random() * 520 * p
        ctx.save(); ctx.translate(x, y); ctx.rotate((rnd.random() - 0.5) * 1.2 * p)
        ctx.rectangle(-90, -120, 180, 240); stroke_fill(ctx, CREAM, INK, 3, volum=False)
        for j in range(5):
            ctx.move_to(-60, -80 + j * 36); ctx.curve_to(-20, -90 + j * 36, 20, -70 + j * 36, 60, -80 + j * 36)
        ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(3); ctx.stroke(); ctx.restore()
    q = ara() - temps.quan(12, "Stillman Drake")
    if q > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp(q / 0.4)); ctx.fill()
        pla_inclinat(ctx, 1500, 800, 1100, 280, 1.0, bola_s=((q * 0.4) % 1) ** 2)
        for k in range(6):
            x = 400 + k * 180
            on = int((q * 2.0) % 6) == k
            ctx.move_to(x, 560 + 50 * (1 - x / 1500)); ctx.line_to(x + 20, 440 + 50 * (1 - x / 1500))
            ctx.set_source_rgb(*(ORANGE if on else INK)); ctx.set_line_width(8 if on else 4); ctx.stroke()
        retol(ctx, "HYPOTHESIS", 960, 150, q - 0.5, 54, ORANGE)


ANCORES = [("", cronologia), ("A Florència", papers)]

if __name__ == "__main__":
    executa(12, ANCORES, "b12")
