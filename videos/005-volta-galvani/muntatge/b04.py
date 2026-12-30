"""Bloc 4. La rana como detector."""
from comuns005 import *

def calendari(ctx, t, d):
    linia_temps(ctx, t, [("MARCH 1792", 0.0, None), ("MAY 1792", 0.5, VERD), ("24-11-1792", 1.0, BLAU)])
    titol(ctx, "ALDINI", W * 0.8, H * 0.75, t - 3.0, 50, VERD)


def detector(ctx, t, d):
    titol(ctx, "DETECTOR", W * 0.5, H * 0.18, t, 70, BLAU)
    fil(ctx, [(W * 0.3, H * 0.65), (W * 0.5, H * 0.45), (W * 0.7, H * 0.65)], (t - 0.5) / 1.2, BLAU, 10)


ANCORES = [
    ("", quadre("I7", "ALESSANDRO VOLTA, PAVIA")),
    ("En marzo de 1792", full("I8", "UNIVERSITY OF PAVIA")),
    ("En noviembre escribe", diagrama(calendari)),
    ("La lógica de Volta", objecte("taula_a", alterna="taula_b", periode=1.6, fx=espurna(W * 0.55, H * 0.6, BLAU, 1.6))),
    ("Es un detector", diagrama(detector, fons="taula_a", velet=0.35)),
]
if __name__ == "__main__":
    executa(4, ANCORES, "b04")
