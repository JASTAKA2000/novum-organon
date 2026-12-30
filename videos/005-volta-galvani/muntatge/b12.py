"""Bloc 12. ¿Quién tenía razón?"""
from comuns005 import *

def corona(ctx, t, d):
    titol(ctx, "THE USUAL STORY", W * 0.5, H * 0.85, t - 0.5, 56, OR)


def pera(ctx, t, d):
    titol(ctx, "PERA, 1986", W * 0.5, H * 0.2, t, 60, CREMA)
    titol(ctx, "LIVING ORGANS", W * 0.3, H * 0.5, t - 0.8, 50, VERD)
    titol(ctx, "PHYSICAL APPARATUS", W * 0.7, H * 0.5, t - 1.4, 50, BLAU)


def equivalent(ctx, t, d):
    columnes(ctx, t, ("GALVANI", VERD), ("VOLTA", BLAU))
    titol(ctx, "EQUIVALENT", W * 0.5, H * 0.15, t - 1.5, 60, CREMA)


def dialectica(ctx, t, d):
    titol(ctx, "DIALECTIC", W * 0.5, H * 0.45, t, 100, CREMA)


def bresadola(ctx, t, d):
    titol(ctx, "BRESADOLA, 2008", W * 0.5, H * 0.2, t, 56, CREMA)
    k = ease(clamp((t - 0.5) / 2))
    llum(ctx, W * (0.25 + 0.15 * k), H * 0.55, 300, VERD, 0.8); llum(ctx, W * (0.75 - 0.15 * k), H * 0.55, 300, BLAU, 0.8)


def piccolino(ctx, t, d):
    titol(ctx, "PICCOLINO, 1998", W * 0.5, H * 0.45, t, 80, CREMA)


def tercera(ctx, t, d):
    for i, c in enumerate((VERD, BLAU, CREMA)):
        fil(ctx, [(W * 0.5, H * 0.85), (W * 0.5, H * 0.6), (W * (0.25 + 0.25 * i), H * 0.3)], (t - 0.3 * i) / 1.5, c, 8)
    titol(ctx, "A THIRD ANSWER", W * 0.5, H * 0.18, t - 2.0, 50, CREMA)


ANCORES = [
    ("", quadre("I7", None, extra=corona)),
    ("Marcello Pera", diagrama(pera)),
    ("Pero las dos teorías", diagrama(equivalent)),
    ("La primera preferencia", diagrama(dialectica)),
    ("Bresadola discrepa", diagrama(bresadola)),
    ("El saber del siglo", diagrama(tercera)),
    ("Piccolino", diagrama(piccolino)),
]
if __name__ == "__main__":
    executa(12, ANCORES, "b12")
