"""Bloc 9. París, 1801."""
from comuns005 import *

def honors(ctx, t, d):
    linia_temps(ctx, t, [("1801", 0.0, OR), ("SENATOR, 1809", 0.5, OR), ("COUNT, 1810", 1.0, OR)], x0=W * 0.33, x1=W * 0.67)


ANCORES = [
    ("", full("I16", "NATIONAL INSTITUTE, PARIS")),
    ("Bonaparte asiste", objecte("pila", "7-11-1801", fx=continu(W * 0.5, H * 0.45))),
    ("Será senador", diagrama(honors)),
    ("El mismo poder", quadre("I1", None)),
    ("Una medalla no es", balanca_quieta("GOLD MEDAL", medalla=True, tremola=True)),
]
if __name__ == "__main__":
    executa(9, ANCORES, "b09")
