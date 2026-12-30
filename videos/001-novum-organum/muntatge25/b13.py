"""Bloc 13. Cierre."""
from comuns001 import *

def eines(ctx, t, d):
    titol(ctx, "NOVUM ORGANUM", W * 0.5, H * 0.4, t, 80, CREMA)
    titol(ctx, "WE ALSO THINK WITH TOOLS", W * 0.5, H * 0.56, t - 0.8, 44, SEPIA)


def seguent(ctx, t, d):
    titol(ctx, "NEXT: GALILEO", W * 0.5, H * 0.45, t, 70, CREMA)


def regla(ctx, t, d):
    titol(ctx, "WHICH RULE?", W * 0.5, H * 0.4, t, 90, CREMA)


ANCORES = [
    ("", diagrama(eines, fons="mar_fons", velet=0.35)),
    ("El barco de la portada", full("I1", None, de=(0.5, 0.55, 1.1), a=(0.5, 0.5, 1.3))),
    ("En el próximo vídeo", diagrama(seguent)),
    ("Cuando decimos", diagrama(regla, fons="mar_columnes", velet=0.3)),
]
if __name__ == "__main__":
    executa(13, ANCORES, "b13")
