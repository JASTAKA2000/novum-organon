"""Bloc 13. Tancament."""
from escenes import *


def eines(ctx, t, d):  # «Aquest canal es diu Novum Organum, però no perquè Bacon tingués l'eina bona…»
    parells(ctx, t, h=560, y=500)
    h = 360
    arxiu(ctx, "I22.jpg", 0, (0, 0, 1, 1), (0, 0, 1, 1), marc=(860 - h * 0.68 / 2 - 90, 720, h * 0.68 * 0.6, h * 0.6))
    arxiu(ctx, I1, 0, (0, 0, 1, 1), (0, 0, 1, 1), marc=(1060 - h * 0.658 * 0.3 + 40, 720, h * 0.658 * 0.6, h * 0.6))
    retol(ctx, "Novum Organum", W / 2, 120, t - 0.3, 56)


def vaixell(ctx, t, d):  # «El vaixell de la portada és la història que Bacon explicava de si mateix…»
    arxiu(ctx, I1, 0, (0.0, 0.0, 1.0, 1.0), (0.0, 0.0, 1.0, 1.0), marc=(200, 80, 600, 900))
    dibuixa(ctx, "justicia", 1380, 520, 700, t, (t - 4.0) / 0.5, balanceig=0.0)
    retol(ctx, "Gains and losses", 1380, 980, t - 6.0, 46, ORANGE)


def galileu(ctx, t, d):  # «Al proper vídeo, l'altra tradició, la matemàtica: Galileu i el pla inclinat.»
    arxiu(ctx, "I62.jpg", t / d, (0, 0, 1, 1), (0.1, 0.1, 0.9, 0.9), marc=(560, 100, 800, 760))
    retol(ctx, "Next: Galileo", W / 2, 960, t - 0.6, 56, BLUE)


def pregunta(ctx, t, d):  # «Quan diem que avui entenem millor la natura, amb quin regle ho mesurem?»
    regles(ctx, W / 2, 520, t, t / 0.8)
    k = spring((t - 2.5) / 0.5)
    if k > 0.01:
        ctx.save(); ctx.translate(W / 2, 260); ctx.scale(k, k); text(ctx, "?", 0, 100, 280, ORANGE, contorn=CREAM); ctx.restore()


ANCORES = [("", eines), ("El vaixell de la portada", vaixell), ("Al proper vídeo", galileu), ("Quan diem", pregunta)]

if __name__ == "__main__":
    executa(13, ANCORES, "b13")
