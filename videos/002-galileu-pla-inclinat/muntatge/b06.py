"""Bloc 6. Ni un pam."""
from escenes import *

PS = temps.parla(6, "sagredo")
PI = temps.parla(6, "simplicio")


def sagredo(ctx, t, d):  # «Als Discorsi, Sagredo diu…» + cita
    lamina(ctx, "I37.jpg", (0.0, 0.0, 1.0, 1.0), (980, 140, 800, 610), t, d=d)
    figura(ctx, "sagredo", 520, 560, 560, t, obre=PS(ara()), entrada=clamp(t / 0.4))
    retol(ctx, "SAGREDO", 520, 900, t - 0.3, 44, INK)
    q = ara() - temps.quan(6, "Una bala")
    if q > 0:
        s = clamp((q - 0.5) / 3.0)
        caiguda(ctx, 1240, 790, 1020, s, 26, (0.35, 0.33, 0.32)); caiguda(ctx, 1520, 790, 1020, s, 10, (0.35, 0.33, 0.32))
        text(ctx, "100-200", 1240, 990, 44, INK, contorn=CREAM); text(ctx, "1/2", 1520, 990, 44, INK, contorn=CREAM)


def lligats(ctx, t, d):  # «Tot seguit, Salviati proposa un experiment mental…»
    figura(ctx, "salviati", 360, 560, 820, t)
    retol(ctx, "SALVIATI", 360, 1010, t - 0.3, 44, INK)
    k = ease((t - 1.0) / 0.8)
    bola(ctx, 1000, 520, 70, (0.4, 0.38, 0.36)); bola(ctx, 1300, 520, 30, (0.4, 0.38, 0.36))
    if k > 0:
        ctx.move_to(1070, 520); ctx.curve_to(1150, 470 - 30 * k, 1200, 470 - 30 * k, 1270, 520)
        ctx.set_source_rgb(*WOOD); ctx.set_line_width(10); ctx.stroke()
    q = ara() - temps.quan(6, "Si el cos pesant")
    if q > 0:
        fletxa(ctx, 1150, 680, 1150, 760, clamp(q / 0.5), BLUE, 12)
    q2 = ara() - temps.quan(6, "Però junts")
    if q2 > 0:
        fletxa(ctx, 1280, 680, 1280, 940, clamp(q2 / 0.5), ORANGE, 12)
    q3 = ara() - temps.quan(6, "Contradicció")
    if q3 > 0:
        ctx.save(); ctx.translate(1215, 820); ctx.scale(spring(q3 / 0.3), spring(q3 / 0.3))
        for i in range(8):
            a = i * 0.785; ctx.move_to(10 * math.cos(a), 10 * math.sin(a)); ctx.line_to(40 * math.cos(a), 40 * math.sin(a))
        ctx.set_source_rgb(*ORANGE); ctx.set_line_width(6); ctx.stroke(); ctx.restore()
    retol(ctx, "THOUGHT EXPERIMENT", 1150, 200, t - 0.6, 50, BLUE)


def simplicio(ctx, t, d):  # «Simplicio dubta:» + cita
    dibuixa(ctx, "aristotil", 1400, 520, 520, t)
    figura(ctx, "simplicio", 760, 560, 860, t, obre=PI(ara()), entrada=clamp(t / 0.4))
    retol(ctx, "SIMPLICIO", 760, 1010, t - 0.3, 44, INK)
    bola(ctx, 1150, 860, 10, (0.35, 0.33, 0.32)); bola(ctx, 1260, 840, 40, (0.35, 0.33, 0.32))


ANCORES = [("", sagredo), ("Tot seguit", lligats), ("Simplicio dubta", simplicio)]

if __name__ == "__main__":
    executa(6, ANCORES, "b06")
