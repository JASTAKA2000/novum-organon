"""Bloc 10. La pila a favor de Galvani."""
from comuns005 import *

PV = temps.parla(10, "alessandro-volta")
PA = temps.parla(10, "giovanni-aldini")


def nebot(ctx, t, d):
    titol(ctx, "GALVANI", W * 0.5, H * 0.3, t, 60, VERD)
    fil(ctx, [(W * 0.5, H * 0.36), (W * 0.5, H * 0.58)], (t - 0.5) / 0.8, VERD, 8)
    titol(ctx, "ALDINI", W * 0.5, H * 0.68, t - 1.2, 60, VERD)
    titol(ctx, "NEPHEW", W * 0.5, H * 0.82, t - 1.6, 40, SEPIA)


def london(ctx, t, d):
    titol(ctx, "LONDON, 1803", W * 0.5, H * 0.45, t, 80, CREMA)
    titol(ctx, "GALVANISM", W * 0.5, H * 0.62, t - 0.6, 56, VERD)


ANCORES = [
    ("", quadre("I7", "ALESSANDRO VOLTA", parla=PV)),
    ("El principal defensor", quadre("I17", "GIOVANNI ALDINI")),
    ("Defiende el galvanismo", diagrama(nebot)),
    ("En 1803 publica", diagrama(london)),
    ("En vez de destruir", quadre("I17", "GIOVANNI ALDINI", parla=PA)),
    ("Para Volta, la pila", objecte("pila", fx=dos(continu(W * 0.45, H * 0.45, BLAU), continu(W * 0.58, H * 0.5, VERD)))),
    ("Pasa lo mismo", balanca_quieta()),
]
if __name__ == "__main__":
    executa(10, ANCORES, "b10")
