"""Bloc 1. Una rana, dos lecturas (ganxo, abans de la intro)."""
from comuns005 import *

def dues_lectures(ctx, t, d):
    titol(ctx, "ANIMAL", W * 0.3, H * 0.3, t, 70, VERD)
    titol(ctx, "METALS", W * 0.7, H * 0.3, t - 0.8, 70, BLAU)
    fil(ctx, [(W * 0.5, H * 0.62), (W * 0.42, H * 0.5), (W * 0.3, H * 0.4)], (t - 0.3) / 1.2, VERD)
    fil(ctx, [(W * 0.5, H * 0.62), (W * 0.58, H * 0.5), (W * 0.7, H * 0.4)], (t - 1.1) / 1.2, BLAU)
    llum(ctx, W * 0.5, H * 0.66, 160, CREMA, 0.6)
    titol(ctx, "DETECTOR", W * 0.7, H * 0.82, t - 3.0, 46, BLAU)


def anys(ctx, t, d):
    linia_temps(ctx, t, [("1791", 0.0, VERD), ("1794", 0.33, VERD), ("1797", 0.66, VERD), ("1800", 1.0, BLAU)])
    for i in range(6):
        q = clamp((t - 1.5 - i * 0.35) / 0.6)
        x0, x1 = (260, W - 260) if i % 2 == 0 else (W - 260, 260)
        fil(ctx, [(x0, H * 0.62 + i * 14), (x0 + (x1 - x0) * q, H * 0.62 + i * 14)], 1, VERD if i % 2 == 0 else BLAU, 5)


def pregunta_final(ctx, t, d):
    pregunta(ctx, W * 0.5, H * 0.18, t - 0.8, 160)


ANCORES = [
    ("", objecte("taula_a", alterna="taula_b", periode=1.3, de=(0.55, 0.55, 1.15), a=(0.5, 0.5, 1.4),
                 fx=espurna(W * 0.55, H * 0.6, BLAU, 1.3))),
    ("Dos hombres lo miran", diagrama(dues_lectures, fons="taula_a", velet=0.35)),
    ("Durante años", diagrama(anys)),
    ("Si los hechos no deciden", diagrama(pregunta_final, fons="balanca", velet=0.15, de=(0.5, 0.5, 1.0), a=(0.5, 0.48, 1.15))),
]
if __name__ == "__main__":
    executa(1, ANCORES, "b01")
