"""Bloc 7. Jurar o no jurar."""
from comuns005 import *

def cisalpina(ctx, t, d):
    titol(ctx, "CISALPINE REPUBLIC", W * 0.5, H * 0.45, t, 72, CREMA)
    titol(ctx, "1797", W * 0.5, H * 0.6, t - 0.6, 50, SEPIA)


def jurament(ctx, t, d):
    titol(ctx, "1798", W * 0.5, H * 0.22, t, 60, CREMA)
    titol(ctx, "OATH", W * 0.5, H * 0.45, t - 0.5, 110, OR)
    titol(ctx, "RECONSTRUCTION", W * 0.5, H * 0.88, t - 1.0, 32, SEPIA)


def data(ctx, t, d):
    titol(ctx, "4-12-1798", W * 0.5, H * 0.85, t - 0.5, 60, CREMA)


ANCORES = [
    ("", diagrama(cisalpina)),
    ("En 1798 se exige", diagrama(jurament)),
    ("Galvani se niega", quadre("I1", None)),
    ("Según los historiadores, Volta", quadre("I7", "OATH")),
    ("Galvani muere", quadre("I1", None, de=(0.5, 0.45, 1.3), a=(0.5, 0.45, 1.05), extra=data)),
]
if __name__ == "__main__":
    executa(7, ANCORES, "b07")
