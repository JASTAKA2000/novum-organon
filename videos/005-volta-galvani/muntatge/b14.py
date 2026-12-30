"""Bloc 14. Cierre."""
from comuns005 import *

def llocs(ctx, t, d):
    for i, (s, c) in enumerate((("BOLOGNA", VERD), ("PAVIA", BLAU), ("LONDON", CREMA), ("BARCELONA", CREMA))):
        titol(ctx, s, W * (0.2 + 0.2 * i), H * 0.5, t - 0.6 * i, 50, c)


def preguntes(ctx, t, d):
    for i, s in enumerate(("EXPERIMENTS?", "ACADEMIES?", "GOVERNMENTS?")):
        titol(ctx, s, W * 0.5, H * (0.35 + 0.15 * i), t - 1.0 - 0.8 * i, 60, CREMA)


ANCORES = [
    ("", diagrama(llocs, fons="mar_fons", velet=0.3)),
    ("Cuatro sitios", objecte("taula_a", alterna="taula_b", periode=1.8, fx=dos(espurna(W * 0.5, H * 0.6, VERD, 1.8), espurna(W * 0.56, H * 0.6, BLAU, 1.8, 0.5)))),
    ("Si la respuesta", diagrama(preguntes, fons="mar_columnes", velet=0.35)),
]
if __name__ == "__main__":
    executa(14, ANCORES, "b14")
