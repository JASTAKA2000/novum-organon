"""Bloc 6. Londres hace de árbitro."""
from comuns005 import *

def prova(ctx, t, d):
    titol(ctx, "EXPERIMENT", W * 0.3, H * 0.35, t, 60, VERD)
    titol(ctx, "TEST", W * 0.7, H * 0.35, t - 0.6, 60, BLAU)
    fil(ctx, [(W * 0.3, H * 0.5), (W * 0.45, H * 0.6)], (t - 1) / 1, VERD)
    fil(ctx, [(W * 0.7, H * 0.5), (W * 0.55, H * 0.6)], (t - 1.4) / 1, BLAU)
    pregunta(ctx, W * 0.5, H * 0.7, t - 2.2, 120)


ANCORES = [
    ("", full("I12", "ROYAL SOCIETY, LONDON", de=(0.3, 0.5, 1.05), a=(0.55, 0.47, 1.15))),
    ("Joseph Banks", quadre("I13", "JOSEPH BANKS", a=(0.5, 0.45, 1.15))),
    ("La frase no dice", diagrama(prova)),
]
if __name__ == "__main__":
    executa(6, ANCORES, "b06")
