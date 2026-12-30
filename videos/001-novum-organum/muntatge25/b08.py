"""Bloc 8. El calor, y tres animales."""
from comuns001 import *

PB = temps.parla(8, "francis-bacon")


def taules(ctx, t, d):
    titol(ctx, "HEAT", W * 0.5, H * 0.18, t, 64, ARIST)
    for i, s in enumerate(("PRESENCE", "ABSENCE", "DEGREES")):
        titol(ctx, s, W * (0.25 + 0.25 * i), H * 0.5, t - 0.6 - 0.6 * i, 50, CREMA)
    titol(ctx, "EXCLUSION", W * 0.5, H * 0.75, t - 3, 56, BACON)


ANCORES = [
    ("", diagrama(lambda c, t, d: titol(c, "ELIMINATION", W * 0.5, H * 0.45, t, 80, BACON))),
    ("El ejemplo es el calor", diagrama(taules)),
    ("Bacon lo resume", quadre("I2", "FRANCIS BACON")),
    ("Los hombres de experimento son", full("I69", "ANT AND SPIDER")),
    ("La abeja toma", full("I70", "BEE")),
    ("recoge el material", full("I63", None)),
]
if __name__ == "__main__":
    executa(8, ANCORES, "b08")
