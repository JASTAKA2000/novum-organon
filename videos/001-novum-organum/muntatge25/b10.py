"""Bloc 10. Qué se gana y qué se pierde."""
from comuns001 import *

def guanys(ctx, t, d):
    titol(ctx, "GAINS", W * 0.5, H * 0.2, t, 64, BACON)
    for i, s in enumerate(("INTERVENTION", "INSTRUMENTS", "SINGLE FACTS")):
        titol(ctx, s, W * 0.5, H * (0.42 + 0.12 * i), t - 0.6 - 0.5 * i, 46, CREMA)


def perdues(ctx, t, d):
    titol(ctx, "LOSSES", W * 0.5, H * 0.2, t, 64, ARIST)
    for i, s in enumerate(("WHAT FOR?", "ONE SYSTEM", "QUALITIES", "EVERYONE'S EXPERIENCE")):
        titol(ctx, s, W * 0.5, H * (0.38 + 0.12 * i), t - 0.6 - 1.5 * i, 46, CREMA)


def harvey_t(ctx, t, d):
    titol(ctx, "CRITICS: NO FINAL CAUSE, NO DEMONSTRATION", W * 0.5, H * 0.86, t - 0.8, 40, ARIST)


def trencaclosques(ctx, t, d):
    titol(ctx, "MORE PUZZLES SOLVED", W * 0.5, H * 0.42, t, 64, CREMA)
    titol(ctx, "NO GOAL", W * 0.5, H * 0.58, t - 0.8, 56, SEPIA)


ANCORES = [
    ("", diagrama(guanys)),
    ("Pero tiene un precio", diagrama(perdues)),
    ("Los criterios chocan", quadre("I74", "WILLIAM HARVEY", extra=harvey_t)),
    ("El propio Kuhn sugería", diagrama(trencaclosques)),
]
if __name__ == "__main__":
    executa(10, ANCORES, "b10")
