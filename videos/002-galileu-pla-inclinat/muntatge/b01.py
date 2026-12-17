"""Bloc 1. Ganxo: la torre i el tauló."""
from escenes import *


def torre(ctx, t, d):  # «Dues boles cauen des del campanar de Pisa…»
    lamina(ctx, "I29.jpg", (0.05, 0.02, 0.95, 0.98), (560, 40, 800, 1000), t, d=d)
    s = clamp((t - 0.6) / 2.2)
    caiguda(ctx, 900, 160, 930, s, 30, BRONZE); caiguda(ctx, 1010, 160, 930, s, 16, BRONZE)
    q = ara() - temps.quan(1, "Toquen a terra")
    if q > 0:
        dibuixa(ctx, "aristotil", 300, 600, 520, t, entrada=clamp(q / 0.5))
        retol(ctx, "1589?", 1600, 200, q - 0.6, 64, ORANGE)
    q2 = ara() - temps.quan(1, "Però potser")
    pregunta(ctx, 1600, 560, 360, q2)


def taulo(ctx, t, d):  # «El que Galileu sí que va deixar escrit…»
    pla_inclinat(ctx, 1300, 800, 1000, 300, t / 1.0, bola_s=clamp((t - 1.2) / 3.0) ** 2)
    nivell = clamp((t - 1.2) / 3.0)
    ctx.rectangle(1480, 380, 180, 140); stroke_fill(ctx, CREAM, INK, 5)
    rajoli(ctx, 1570, 520, 790, 1.2 < t < 4.2, t)
    got(ctx, 1570, 940, nivell * 0.7)
    q = ara() - temps.quan(1, "Com va estudiar")
    if q > 0:
        pregunta(ctx, 420, 300, 260, q)


ANCORES = [("", torre), ("El que Galileu", taulo)]

if __name__ == "__main__":
    executa(1, ANCORES, "b01")
