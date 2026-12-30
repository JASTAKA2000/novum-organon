"""Bloc 1. Gancho: un barco y dos columnas."""
from comuns001 import *

def cami(ctx, t, d):
    titol(ctx, "1620", W * 0.5, H * 0.2, t, 64, CREMA)


def pregunta_columnes(ctx, t, d):
    pregunta(ctx, W * 0.5, H * 0.3, t - 0.5, 180)


ANCORES = [
    ("", objecte("mar_columnes", None, de=(0.5, 0.55, 1.15), a=(0.5, 0.5, 1.0))),
    ("Es la portada", full("I1", "INSTAURATIO MAGNA, 1620")),
    ("Son las columnas de Hércules", full("I10", "PILLARS OF HERCULES", de=(0.42, 0.4, 1.2), a=(0.38, 0.36, 1.6))),
    ("Dentro está", full("I1", None, de=(0.5, 0.6, 1.4), a=(0.5, 0.45, 1.1))),
    ("El autor, Francis Bacon", quadre("I2", "FRANCIS BACON")),
    ("La imagen del barco", full("I48", "COLUMBUS", de=(0.4, 0.45, 1.1), a=(0.45, 0.5, 1.3))),
    ("Es propaganda", diagrama(pregunta_columnes, fons="mar_columnes", velet=0.35)),
]
if __name__ == "__main__":
    executa(1, ANCORES, "b01")
