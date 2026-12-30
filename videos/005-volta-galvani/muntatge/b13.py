"""Bloc 13. Una lectura con Kuhn."""
from comuns005 import *

def lectura(ctx, t, d):
    titol(ctx, "OUR READING", W * 0.5, H * 0.45, t, 90, CREMA)


def paradigmes(ctx, t, d):
    titol(ctx, "PARADIGMS", W * 0.5, H * 0.2, t, 70, CREMA)
    for i, s in enumerate(("ACCURACY", "CONSISTENCY", "SIMPLICITY")):
        titol(ctx, s, W * 0.5, H * (0.42 + 0.12 * i), t - 1 - 0.5 * i, 46, SEPIA)


def incommensurable(ctx, t, d):
    titol(ctx, "INCOMMENSURABLE", W * 0.5, H * 0.2, t, 64, CREMA)
    columnes(ctx, t - 0.6, ("GALVANI", VERD), ("VOLTA", BLAU), 0.45)


def obert(ctx, t, d):
    titol(ctx, "AN OPEN DEBATE", W * 0.5, H * 0.45, t, 80, CREMA)
    pregunta(ctx, W * 0.5, H * 0.75, t - 0.8, 110)


ANCORES = [
    ("", diagrama(lectura)),
    ("Para Thomas Kuhn", diagrama(paradigmes)),
    ("Dos paradigmas pueden", diagrama(incommensurable)),
    ("La tesis de Pera", balanca_quieta()),
    ("Es un debate abierto", diagrama(obert)),
]
if __name__ == "__main__":
    executa(13, ANCORES, "b13")
