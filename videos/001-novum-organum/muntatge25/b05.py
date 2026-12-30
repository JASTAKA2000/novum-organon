"""Bloc 5. ¿Qué inducción?"""
from comuns001 import *

PB = temps.parla(5, "francis-bacon")
PA = temps.parla(5, "aristotil")


def organon(ctx, t, d):
    titol(ctx, "ORGANON = TOOL", W * 0.5, H * 0.42, t, 76, ARIST)
    titol(ctx, "NOVUM ORGANUM", W * 0.5, H * 0.58, t - 0.8, 60, BACON)


def dues_vies(ctx, t, d):
    fil(ctx, [(W * 0.25, H * 0.8), (W * 0.25, H * 0.25)], (t - 0.3) / 0.5, SEPIA, 8)
    pts = [(W * 0.62, H * 0.8)]
    for k in range(1, 6):
        pts += [(W * (0.62 + 0.03 * (k - 1)), H * (0.8 - 0.11 * k)), (W * (0.62 + 0.03 * k), H * (0.8 - 0.11 * k))]
    fil(ctx, pts, (t - 1.0) / 3, CREMA, 8)
    titol(ctx, "ANTICIPATION", W * 0.25, H * 0.9, t - 1.5, 42, CREMA)
    titol(ctx, "INTERPRETATION", W * 0.7, H * 0.9, t - 2.5, 42, CREMA)


ANCORES = [
    ("", diagrama(organon)),
    ("La primera salta", quadre("I2", "FRANCIS BACON", parla=PB)),
    ("Bacon llama a la primera", diagrama(dues_vies)),
    ("Bacon admite", full("I25", None)),
    ("Si algún día", quadre("I22", "ARISTOTLE", parla=PA)),
    ("El problema, para Bacon", quadre("I2", "FRANCIS BACON", de=(0.5, 0.45, 1.2), a=(0.5, 0.45, 1.35))),
    ("La pasea como", full("I64", None, de=(0.30, 0.55, 1.15), a=(0.28, 0.55, 1.5))),
]
if __name__ == "__main__":
    executa(5, ANCORES, "b05")
