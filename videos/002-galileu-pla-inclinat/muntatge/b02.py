"""Bloc 2. L'únic narrador de la torre."""
from escenes import *

PV = temps.parla(2, "vincenzo-viviani")


def narrador(ctx, t, d):  # «Aquesta escena té un sol narrador, Vincenzo Viviani…»
    figura(ctx, "viviani", 560, 560, 760, t, entrada=clamp(t / 0.5))
    retol(ctx, "VINCENZO VIVIANI", 560, 990, t - 0.6, 46, INK)


def relat(ctx, t, d):  # Viviani: «Demostrant-ho amb experiències repetides…»
    figura(ctx, "viviani", 420, 580, 720, t, obre=PV(ara()))
    ctx.rectangle(860, 150, 960, 780); stroke_fill(ctx, (0.93, 0.87, 0.72), INK, 6)
    lamina(ctx, "I29.jpg", (0.25, 0.05, 0.75, 0.75), (900, 190, 420, 700), t, d=d)
    lamina(ctx, "I52.jpg", (0.0, 0.82, 0.5, 1.0), (1340, 480, 440, 410), t, d=d)
    s = clamp((t - 1.0) / 2.0)
    caiguda(ctx, 1080, 240, 860, s, 20); caiguda(ctx, 1140, 240, 860, s, 12)
    retol(ctx, "VIVIANI'S ACCOUNT", 1340, 140, t - 0.5, 40, ORANGE)


def anys(ctx, t, d):  # «Galileu és professor a Pisa des del 1589…»
    xs = linia_anys(ctx, ["1589", "1639", "1654", "1717"], 560, t / 2.0)
    q = ara() - temps.quan(2, "cinquanta anys")
    if q > 0:
        ctx.move_to(xs[0], 640); ctx.curve_to(xs[0], 760, xs[1], 760, xs[1], 640)
        ctx.set_source_rgb(*ORANGE); ctx.set_line_width(8); ctx.stroke()
        text(ctx, "50", (xs[0] + xs[1]) / 2, 820, 70, ORANGE, contorn=CREAM)
    q2 = ara() - temps.quan(2, "No ho podia")
    if q2 > 0:  # ull ratllat sobre el 1589
        x = xs[0]; ctx.save(); ctx.translate(x, 340); ctx.scale(spring(q2 / 0.3), 1)
        ctx.move_to(-70, 0); ctx.curve_to(-30, -50, 30, -50, 70, 0); ctx.curve_to(30, 50, -30, 50, -70, 0)
        stroke_fill(ctx, CREAM, INK, 6, volum=False); ctx.arc(0, 0, 18, 0, 6.3); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.move_to(-80, 50); ctx.line_to(80, -50); ctx.set_source_rgb(*ORANGE); ctx.set_line_width(12); ctx.stroke()
        ctx.restore()


def carta(ctx, t, d):  # «Escriu el 1654, en forma de carta…»
    lamina(ctx, "I25.jpg", (0.1, 0.02, 0.9, 0.75), (300, 120, 620, 820), t, d=d)
    targeta(ctx, 1340, 560, 520, 340, [("1654", BLUE), ("", INK), ("LETTER", INK)], ease(t / 0.6), mida=60, gir=0.04)
    q = ara() - temps.quan(2, "És un deixeble")
    if q > 0:
        lamina(ctx, "I18.jpg", (0.05, 0.03, 0.95, 0.97), (1120, 140, 460, 820), q, d=6)
        ctx.rectangle(1080, 960, 540, 70); stroke_fill(ctx, (0.82, 0.78, 0.70), INK, 6)  # pedestal


ANCORES = [("", narrador), ("Demostrant", relat), ("Galileu és professor", anys), ("Escriu el 1654", carta)]

if __name__ == "__main__":
    executa(2, ANCORES, "b02")
