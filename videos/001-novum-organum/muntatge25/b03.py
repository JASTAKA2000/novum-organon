"""Bloc 3. Por qué convencía Aristóteles."""
from comuns001 import *

PA = temps.parla(3, "aristotil")


def aristotelismes(ctx, t, d):
    titol(ctx, "ARISTOTELIANISMS", W * 0.5, H * 0.42, t, 76, ARIST)
    titol(ctx, "PARIS · SALAMANCA · JESUIT COLLEGES", W * 0.5, H * 0.58, t - 0.6, 40, SEPIA)


def induccio(ctx, t, d):
    titol(ctx, "CASES", W * 0.5, H * 0.75, t, 50, CREMA)
    fil(ctx, [(W * 0.5, H * 0.68), (W * 0.5, H * 0.38)], (t - 0.4) / 1.0, ARIST, 8)
    titol(ctx, "PRINCIPLES", W * 0.5, H * 0.3, t - 1.2, 56, ARIST)
    titol(ctx, "SYLLOGISM", W * 0.75, H * 0.52, t - 2.2, 44, SEPIA)


ANCORES = [
    ("", full("I24", "BOLOGNA, 14TH CENTURY")),
    ("Pero no era un bloque", diagrama(aristotelismes)),
    ("Por qué convencía", full("I45", None)),
    ("De la memoria", quadre("I22", "ARISTOTLE", parla=PA)),
    ("La inducción va", diagrama(induccio)),
]
if __name__ == "__main__":
    executa(3, ANCORES, "b03")
