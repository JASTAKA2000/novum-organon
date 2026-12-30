"""Bloc 6. Experiencia y experimento."""
from comuns001 import *

PB = temps.parla(6, "francis-bacon")


def experiencia(ctx, t, d):
    titol(ctx, "ALWAYS OR ALMOST ALWAYS", W * 0.3, H * 0.4, t, 46, ARIST)
    titol(ctx, "ONE EVENT, A DATE, WITNESSES", W * 0.7, H * 0.6, t - 1.0, 46, BACON)


def boyle(ctx, t, d):
    titol(ctx, "ROBERT BOYLE", W * 0.5, H * 0.4, t, 70, CREMA)
    titol(ctx, "PLACE · DATE · WITNESSES", W * 0.5, H * 0.56, t - 0.6, 44, BACON)


ANCORES = [
    ("", diagrama(experiencia)),
    ("Los secretos de la naturaleza", quadre("I2", "FRANCIS BACON", parla=PB)),
    ("El arte, aquí", full("I15", None)),
    ("Unas décadas después", diagrama(boyle)),
    ("Tampoco coinciden", full("I43", None)),
    ("Con razón se llama", full("I66", "VERITAS TEMPORIS FILIA")),
]
if __name__ == "__main__":
    executa(6, ANCORES, "b06")
