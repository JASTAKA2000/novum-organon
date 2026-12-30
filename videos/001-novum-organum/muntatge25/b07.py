"""Bloc 7. Los ídolos de la mente."""
from comuns001 import *

def idols(ctx, t, d):
    for i, s in enumerate(("TRIBE", "CAVE", "MARKETPLACE", "THEATRE")):
        titol(ctx, s, W * (0.2 + 0.2 * i), H * 0.5, t - 0.6 * i, 54, CREMA)
    titol(ctx, "IDOLS", W * 0.5, H * 0.2, t, 70, BACON)


ANCORES = [
    ("", diagrama(idols)),
    ("Los de la tribu", full("I12", "TRIBE")),
    ("y los de la caverna", full("I34", "CAVE")),
    ("la del mercado", full("I36", "MARKETPLACE")),
    ("y la del teatro", full("I13", "THEATRE")),
    ("La lista también es un arma", diagrama(idols)),
]
if __name__ == "__main__":
    executa(7, ANCORES, "b07")
