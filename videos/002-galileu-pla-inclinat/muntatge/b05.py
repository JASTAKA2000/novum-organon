"""Bloc 5. Per què convencia Aristòtil."""
from escenes import *

PA = temps.parla(5, "aristotil")
ELEM = [("EARTH", LAND), ("WATER", WATER), ("AIR", CREAM), ("FIRE", ORANGE)]


def esferes(ctx, t, d):  # «Per a Aristòtil, cada element té un lloc natural…»
    lamina(ctx, "I35.jpg", (0.05, 0.05, 0.95, 0.95), (160, 160, 640, 760), t, d=d)
    for i, (nom, c) in reversed(list(enumerate(ELEM))):
        r = 120 + i * 90
        ctx.arc(1320, 560, r * ease((t - 0.5 - i * 0.2) / 0.5), 0, 6.3); stroke_fill(ctx, c, INK, 5, volum=False)
    s = clamp((t - 2.5) / 2.0)
    bola(ctx, 1320, 120 + 400 * s * s, 24, (0.5, 0.45, 0.40))
    ctx.save(); ctx.translate(1600, 860 - 400 * s); ctx.move_to(0, 0); ctx.curve_to(-30, -40, 0, -80, 0, -100)
    ctx.curve_to(0, -80, 30, -40, 0, 0); stroke_fill(ctx, ORANGE, INK, 4); ctx.restore()


def medis(ctx, t, d):  # «Aristòtil parteix del que veiem…»
    ctx.rectangle(1060, 420, 600, 560); ctx.set_source_rgba(*WATER, 0.35); ctx.fill()
    retol(ctx, "MEDIUM", 1360, 200, t - 0.5, 54, ORANGE)
    medi(ctx, 260, 120, 860, 980, 1.0, t); medi(ctx, 1060, 420, 1660, 980, 2.0, t)
    s = clamp(t / 2.5)
    caiguda(ctx, 560, 160, 920, s, 22, (0.5, 0.45, 0.40))
    y = 160 + 260 * min(1, s * 1.4) ** 2 if s < 0.7 else 420 + (s - 0.7) / 0.3 * 500 * 0.5
    bola(ctx, 1240, y, 22, (0.5, 0.45, 0.40))
    q = ara() - temps.quan(5, "I el més pesant")
    if q > 0:
        s2 = clamp(q / 2.0)
        bola(ctx, 1480, 440 + 500 * s2 * s2, 40, (0.5, 0.45, 0.40)); bola(ctx, 1580, 440 + 500 * (s2 * 0.7) ** 2, 18, (0.5, 0.45, 0.40))


def buit(ctx, t, d):  # «I sense medi? En el buit…»
    caixa_buida(ctx, 1240, 540, 600, 760, ease(t / 0.5))
    retol(ctx, "VOID", 1240, 120, t - 0.4, 56, INK)
    s = clamp((t - 1.0) / 2.0) % 1
    caiguda(ctx, 1160, 220, 860, s, 34); caiguda(ctx, 1320, 220, 860, s, 18)
    PA_t = PA(ara())
    dibuixa(ctx, "aristotil", 480, 560, 720, t, obertura=PA_t)
    q = ara() - temps.quan(5, "impossible")
    segell(ctx, 1240, 540, "IMPOSSIBLE", q, 70, ORANGE)


def pregunta_galileu(ctx, t, d):  # «Per a Aristòtil, aquest absurd prova que el buit no existeix…»
    caixa_buida(ctx, 960, 540, 600, 760)
    segell(ctx, 960, 540, "IMPOSSIBLE", 1.0, 70, ORANGE)
    q = ara() - temps.quan(5, "Galileu farà")
    if q > 0:
        ctx.rectangle(640, 140, 640, 800); ctx.set_source_rgba(*PAPER, clamp(q / 0.5)); ctx.fill()
        caixa_buida(ctx, 960, 540, 600, 760)
        pregunta(ctx, 960, 540, 420, q - 0.3, BLUE)


ANCORES = [("", esferes), ("Aristòtil parteix", medis), ("I sense medi", buit), ("Per a Aristòtil, aquest absurd", pregunta_galileu)]

if __name__ == "__main__":
    executa(5, ANCORES, "b05")
