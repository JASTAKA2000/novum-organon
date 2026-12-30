"""Bloc 9. Dos tradiciones, según Kuhn."""
from comuns001 import *

def tradicions(ctx, t, d):
    titol(ctx, "KUHN, 1976", W * 0.5, H * 0.18, t, 60, CREMA)
    titol(ctx, "CLASSICAL", W * 0.3, H * 0.45, t - 0.6, 60, ARIST)
    titol(ctx, "BACONIAN", W * 0.7, H * 0.45, t - 1.2, 60, BACON)
    titol(ctx, "ASTRONOMY", W * 0.3, H * 0.6, t - 1.8, 40, SEPIA)
    titol(ctx, "HEAT · MAGNETISM · CHEMISTRY", W * 0.7, H * 0.6, t - 2.4, 40, SEPIA)


def lugg(ctx, t, d):
    titol(ctx, "ANDREW LUGG", W * 0.5, H * 0.42, t, 70, CREMA)
    titol(ctx, "TOO SHARP A DIVIDE", W * 0.5, H * 0.58, t - 0.6, 44, SEPIA)


ANCORES = [
    ("", diagrama(tradicions)),
    ("Las ciencias clásicas", full("I41", None)),
    ("Las baconianas", full("I71", None)),
    ("Kuhn veía", full("I53", "A MORASS OF FACTS?")),
    ("Es una tesis discutida", diagrama(lugg)),
]
if __name__ == "__main__":
    executa(9, ANCORES, "b09")
