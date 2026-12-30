"""Bloc 5. ¿Qué inducción?"""
from comuns001 import *

PB = temps.parla(5, "francis-bacon")
PA = temps.parla(5, "aristotil")


def organon(ctx, t, d):
    titol(ctx, "ORGANON = TOOL", W * 0.5, H * 0.42, t, 76, ARIST)
    titol(ctx, "NOVUM ORGANUM", W * 0.5, H * 0.58, t - 0.8, 60, BACON)


def dues_vies(ctx, t, d):
    fil(ctx, [(W * 0.25, H * 0.8), (W * 0.25, H * 0.25)], (t - 0.3) / 0.5, ARIST, 8)
    pts = [(W * 0.7, H * 0.8)] + [(W * (0.7 + 0.0), H * (0.8 - 0.11 * k)) for k in range(1, 6)]
    fil(ctx, pts, (t - 1.0) / 3, BACON, 8)
    titol(ctx, "ANTICIPATION", W * 0.25, H * 0.9, t - 1.5, 42, ARIST)
    titol(ctx, "INTERPRETATION", W * 0.7, H * 0.9, t - 2.5, 42, BACON)


ANCORES = [
    ("", diagrama(organon)),
    ("La primera salta", quadre("I2", "FRANCIS BACON", parla=PB)),
    ("Bacon llama a la primera", diagrama(dues_vies)),
    ("Bacon admite", full("I25", None)),
    ("Si algún día", quadre("I22", "ARISTOTLE", parla=PA)),
    ("El problema, para Bacon", full("I64", None)),
    ("La pasea como", quadre("I2", "FRANCIS BACON", parla=PB, de=(0.5, 0.45, 1.2), a=(0.5, 0.45, 1.35))),
]
if __name__ == "__main__":
    executa(5, ANCORES, "b05")
