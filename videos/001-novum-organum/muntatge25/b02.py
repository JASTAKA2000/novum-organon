"""Bloc 2. Una clave de lectura: el paradigma."""
from comuns001 import *

def kuhn(ctx, t, d):
    titol(ctx, "THOMAS KUHN", W * 0.5, H * 0.42, t, 80, CREMA)
    titol(ctx, "PHILOSOPHER AND HISTORIAN OF SCIENCE", W * 0.5, H * 0.56, t - 0.5, 36, SEPIA)


def regla(ctx, t, d):
    titol(ctx, "A SENSIBLE PERSON?", W * 0.5, H * 0.45, t, 70, CREMA)


def paradigma(ctx, t, d):
    titol(ctx, "PARADIGM, 1962", W * 0.5, H * 0.2, t, 64, CREMA)
    for i, s in enumerate(("QUESTIONS", "EVIDENCE", "EXPLANATION")):
        titol(ctx, s, W * (0.25 + 0.25 * i), H * 0.55, t - 0.8 - 0.5 * i, 46, SEPIA)


def inconmensurable(ctx, t, d):
    titol(ctx, "INCOMMENSURABILITY", W * 0.5, H * 0.2, t, 64, CREMA)
    columnes(ctx, t - 0.5, ("ARISTOTELIAN", ARIST), ("EXPERIMENTAL", BACON), 0.45)


def canvi(ctx, t, d):
    titol(ctx, "A CHANGE OF PARADIGM", W * 0.5, H * 0.4, t, 70, CREMA)
    titol(ctx, "NOT A STEP TO THE TRUTH", W * 0.5, H * 0.55, t - 0.8, 44, SEPIA)


ANCORES = [
    ("", diagrama(kuhn)),
    ("Kuhn proponía", diagrama(regla)),
    ("Desde 1962", diagrama(paradigma)),
    ("Kuhn lo llama", diagrama(inconmensurable)),
    ("Aquí leeremos", diagrama(canvi)),
    ("El propio Kuhn", full("I53", "SYLVA SYLVARUM, 1627")),
]
if __name__ == "__main__":
    executa(2, ANCORES, "b02")
