"""Bloc 8. El órgano eléctrico artificial."""
from comuns005 import *

PV = temps.parla(8, "alessandro-volta")


def comparacio(ctx, t, d):
    titol(ctx, "DISCHARGE", W * 0.3, H * 0.25, t, 52, VERD)
    titol(ctx, "CONTINUOUS CURRENT", W * 0.7, H * 0.25, t - 0.6, 52, BLAU)
    k = clamp((t % 2.0) / 0.3); llum(ctx, W * 0.3, H * 0.55, 220, VERD, max(0, 1 - k))
    fil(ctx, [(W * 0.6, H * 0.55), (W * 0.8, H * 0.55)], 1, BLAU, 10)
    llum(ctx, W * 0.7 + 90 * math.sin(t * 3), H * 0.55, 120, BLAU, 0.8)


def fluid(ctx, t, d):
    titol(ctx, "ELECTRIC FLUID", W * 0.5, H * 0.2, t, 60, BLAU)
    fil(ctx, [(W * 0.15, H * 0.6), (W * 0.85, H * 0.6)], (t - 0.3) / 1.5, BLAU, 16)


ANCORES = [
    ("", full("I10", "NICHOLSON, 1797")),
    ("Lo forman cientos", full("I11", None)),
    ("A fines de 1799", objecte("pila", "1799", fx=continu(W * 0.5, H * 0.45))),
    ("que da corriente continua", diagrama(comparacio, fons="pila")),
    ("El 20 de marzo de 1800", full("I15", "20-3-1800")),
    ("Querría llamarle", quadre("I7", "ALESSANDRO VOLTA", parla=PV)),
    ("Lo compara con el órgano natural", objecte("pila_peix", fx=peix_pila)),
    ("Gozaría de una carga", quadre("I7", "ALESSANDRO VOLTA", parla=PV, de=(0.5, 0.45, 1.25), a=(0.5, 0.45, 1.4))),
    ("Fluido eléctrico", diagrama(fluid)),
    ("El aparato de quien negaba", objecte("pila_peix", fx=peix_pila, de=(0.4, 0.5, 1.2), a=(0.6, 0.5, 1.2))),
]
if __name__ == "__main__":
    executa(8, ANCORES, "b08")
