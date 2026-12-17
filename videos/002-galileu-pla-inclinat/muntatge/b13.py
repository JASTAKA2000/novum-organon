"""Bloc 13. L'experiment, a judici."""
from escenes import *


def silueta(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, -220, 70, 0, 6.3); ctx.move_to(-130, 120); ctx.curve_to(-140, -120, 140, -120, 130, 120); ctx.close_path()
    ctx.set_source_rgba(*INK, 0.85); ctx.fill(); ctx.restore()


def koyre(ctx, t, d):  # «Al segle vint, l'historiador Alexandre Koyré…»
    for i in range(6):
        ctx.rectangle(160, 120 + i * 140, 1600, 18); ctx.set_source_rgb(*WOOD); ctx.fill()
        for j in range(30):
            ctx.rectangle(180 + j * 52, 60 + i * 140, 40, 60); ctx.set_source_rgba(*(0.5 + 0.03 * (j % 5), 0.3, 0.2), 0.8); ctx.fill()
    silueta(ctx, 760, 760, 1.4)
    ctx.rectangle(1040, 560, 360, 240); stroke_fill(ctx, CREAM, INK, 5)
    pla_inclinat(ctx, 1360, 760, 280, 90, 1.0, canal=False)
    pregunta(ctx, 1220, 520, 180, t - 0.8, ORANGE)


def settle(ctx, t, d):  # «El 1961, un estudiant de postgrau, Thomas Settle…»
    retol(ctx, "1961", 260, 140, t - 0.3, 64, BLUE)
    ctx.rectangle(200, 760, 1520, 40); stroke_fill(ctx, WOOD, INK, 5)
    pla_inclinat(ctx, 1600, 740, 1300, 220, ease(t / 1.0), bola_s=((t * 0.35) % 1) ** 2)
    for x in (420, 900, 1380):
        silueta(ctx, x, 980, 0.6)
    q = ara() - temps.quan(13, "Va obtenir")
    if q > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp(q / 0.4)); ctx.fill()
        balanca(ctx, 600, 360, 0.05, 1.0)
        balanca(ctx, 1320, 360, -0.05, 1.0)
        for dy in (-22, 22):
            ctx.move_to(890, 600 + dy)
            for i in range(29):
                ctx.line_to(890 + i * 5, 600 + dy + 12 * math.sin(i * 0.45))
            ctx.set_source_rgb(*BLUE); ctx.set_line_width(12); ctx.stroke()
    q2 = ara() - temps.quan(13, "Segons Settle")
    if q2 > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp(q2 / 0.4)); ctx.fill()
        text(ctx, "g", 520, 640, 320, INK, contorn=CREAM)
        ratlla(ctx, 380, 700, 680, 400, (q2 - 0.8) / 0.4, ORANGE)
        for i, n in enumerate((1, 4, 9)):
            ctx.rectangle(960, 340 + i * 140, 70 * n * ease((q2 - 1.2 - i * 0.3) / 0.4), 70); stroke_fill(ctx, BLUE, INK, 4, volum=False)
        retol(ctx, "PROPORTIONS", 1300, 860, q2 - 2.0, 50, BLUE)


def judici(ctx, t, d):  # «Settle va mostrar que l'aparell podia funcionar…»
    pla_inclinat(ctx, 1100, 760, 800, 240, 1.0, bola_s=0.8)
    ok(ctx, 760, 460, 120)
    k = 1 - 0.5 * clamp((t - 1.0) / 1.5)
    pregunta(ctx, 1500, 460, 300 * k, 1.0, ORANGE)


ANCORES = [("", koyre), ("El 1961", settle), ("Settle va mostrar", judici)]

if __name__ == "__main__":
    executa(13, ANCORES, "b13")
