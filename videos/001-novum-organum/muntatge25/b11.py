"""Bloc 11. Una muerte, y un santo patrón."""
from comuns001 import *

PC = temps.parla(11, "abraham-cowley")
PJ = temps.parla(11, "john-aubrey")


def fara(ctx, t, d):
    titol(ctx, "SPRAT, 1667", W * 0.5, H * 0.38, t, 70, CREMA)
    titol(ctx, "PATRON SAINT", W * 0.5, H * 0.55, t - 0.6, 56, BACON)
    titol(ctx, "PATRICIA FARA", W * 0.5, H * 0.7, t - 1.2, 40, SEPIA)


def aubrey(ctx, t, d):
    o = PJ(ara())
    ctx.rectangle(W * 0.3, H * 0.3, W * 0.4, H * 0.32); ctx.set_source_rgba(*CREMA, 0.92); ctx.fill()
    text(ctx, "JOHN AUBREY", W * 0.5, H * 0.48, 72, (0.14, 0.11, 0.08))
    llum(ctx, W * 0.5, H * 0.46, 380, (1.0, 0.9, 0.7), 0.15 + 0.5 * o)


ANCORES = [
    ("", quadre("I2", "1626")),
    ("murió por probar", full("I58", "ONE SOURCE, SECOND-HAND")),
    ("En 1660 se funda", full("I7", "ROYAL SOCIETY, 1660")),
    ("En 1667, Thomas Sprat", diagrama(fara)),
    ("El libro se abre", quadre("I73", "ABRAHAM COWLEY", parla=PC)),
    ("Es el barco", objecte("mar_columnes")),
    ("William Harvey, el aristotélico", quadre("I74", "WILLIAM HARVEY")),
    ("Escribe filosofía", diagrama(aubrey)),
]
if __name__ == "__main__":
    executa(11, ANCORES, "b11")
