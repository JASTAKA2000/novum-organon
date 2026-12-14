"""Bloc 7. Els ídols de la ment."""
from escenes import *

IDOLS = (("Tribe", "I31.jpg", BLUE, (0.10, 0.15, 0.90, 0.85)), ("Cave", "I34.jpg", ORANGE, (0.15, 0.20, 0.85, 0.80)),
         ("Marketplace", "I36.jpg", CREAM, (0.20, 0.30, 0.80, 0.80)), ("Theatre", "I13.jpg", SEPIA, (0.10, 0.05, 0.90, 0.95)))


def lamina(ctx, i, x, y, k):
    nom, f, c, caixa = IDOLS[i]
    if k <= 0.01:
        return
    w, h = 360 * k, 260 * k
    ctx.rectangle(x - w / 2 - 14, y - h / 2 - 14, w + 28, h + 28); ctx.set_source_rgb(*c); ctx.fill()
    arxiu(ctx, f, 0, caixa, caixa, marc=(x - w / 2, y - h / 2, w, h))


def ment(ctx, t, d):  # «Per a Bacon, hi ha falses nocions que ocupen la ment: quatre menes d'ídols…»
    bacon(ctx, W / 2, 520, 760, t)
    retol(ctx, "Idols of the mind", W / 2, 110, t - 0.5, 56)
    # dins: tribu i cova; de fora: mercat i teatre
    q = ara()
    a0, a1, a2, a3 = (temps.quan(7, f) for f in ("Els de la tribu", "els de la cova", "la del mercat", "la del teatre"))
    lamina(ctx, 0, 380, 400, spring((q - a0) / 0.4)); retol(ctx, "Tribe", 380, 580, q - a0 - 0.3, 40, BLUE)
    lamina(ctx, 1, 380, 760, spring((q - a1) / 0.4)); retol(ctx, "Cave", 380, 940, q - a1 - 0.3, 40, ORANGE)
    for j, (i, a) in enumerate(((2, a2 - q + t), (3, a3 - q + t))):
        p = ease((t - a) / 0.8)
        x = 1540 + 400 * (1 - p)
        lamina(ctx, i, x, 400 + 360 * j, spring((t - a) / 0.4))
        retol(ctx, IDOLS[i][0], x, 580 + 360 * j, t - a - 0.4, 40, INK)
    retol(ctx, "From outside", 1540, 1030, q - temps.quan(7, "Dues menes"), 36, SEPIA)


def arma(ctx, t, d):  # «Els del teatre apunten, entre d'altres, a Aristòtil. La llista també és una arma…»
    aristotil(ctx, 1380, 540, 720, t)
    dibuixa(ctx, "mascara", 560 + 140 * ease(t / 1.0), 520, 360, t, gir=0.1)
    retol(ctx, "Idols of the theatre", 560, 820, t - 0.4, 46, SEPIA)
    retol(ctx, "Who decides what is theatre?", W / 2, 140, t - 3.0, 48, ORANGE)


ANCORES = [("", ment), ("Els del teatre", arma)]

if __name__ == "__main__":
    executa(7, ANCORES, "b07")
