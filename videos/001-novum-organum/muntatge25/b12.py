"""Bloc 12. Un legado en disputa."""
from comuns001 import *

def frankfurt(ctx, t, d):
    titol(ctx, "FRANKFURT SCHOOL", W * 0.5, H * 0.42, t, 70, CREMA)
    titol(ctx, "DOMINATION OF NATURE", W * 0.5, H * 0.58, t - 0.6, 46, SEPIA)


def pesic(ctx, t, d):
    titol(ctx, "PESIC, ISIS, 1999", W * 0.5, H * 0.86, t - 0.5, 44, CREMA)


def merchant(ctx, t, d):
    linia_temps(ctx, t, [("MERCHANT, 2006", 0.0, ARIST), ("MERCHANT, 2008", 0.5, ARIST), ("AGREE TO DISAGREE", 1.0, CREMA)], x0=W * 0.25, x1=W * 0.75)


ANCORES = [
    ("", diagrama(frankfurt)),
    ("En 1999", full("I76", "PROTEUS", extra=pesic)),
    ("En 2006", diagrama(merchant)),
]
if __name__ == "__main__":
    executa(12, ANCORES, "b12")
