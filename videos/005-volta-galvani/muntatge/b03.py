"""Bloc 3. Una pequeña botella de Leiden."""
from comuns005 import *

def espiritus(ctx, t, d):
    titol(ctx, "ANIMAL SPIRITS", W * 0.5, H * 0.3, t, 70, CREMA)
    fil(ctx, [(W * 0.2, H * 0.6), (W * 0.4, H * 0.55), (W * 0.6, H * 0.65), (W * 0.8, H * 0.6)], t / 2, SEPIA, 10)


def electricidad(ctx, t, d):
    titol(ctx, "1782", W * 0.5, H * 0.25, t, 60, CREMA)
    fil(ctx, [(W * 0.2, H * 0.6), (W * 0.4, H * 0.55), (W * 0.6, H * 0.65), (W * 0.8, H * 0.6)], t / 1.5, VERD, 10)
    titol(ctx, "ANIMAL ELECTRICITY", W * 0.5, H * 0.82, t - 1.5, 60, VERD)


def bateria(ctx, t, d):
    titol(ctx, "HYPOTHESIS", W * 0.5, H * 0.2, t, 56, CREMA)
    for i in range(7):
        q = spring(clamp((t - 0.5 - i * 0.2) / 0.4)); x = W * (0.2 + i * 0.1)
        if q > 0:
            ctx.rectangle(x - 30, H * 0.65 - 120 * q, 60, 120 * q); ctx.set_source_rgba(*CREMA, 0.8); ctx.fill()
            ctx.rectangle(x - 22, H * 0.65 - 130 * q, 44, 14 * q); ctx.set_source_rgb(*VERD); ctx.fill()
    titol(ctx, "GERMAN TRANSLATION, 1894", W * 0.5, H * 0.85, t - 2.0, 40, SEPIA)


def portada(ctx, t, d):
    titol(ctx, "DE VIRIBUS ELECTRICITATIS", W * 0.5, H * 0.38, t, 64, CREMA)
    titol(ctx, "IN MOTU MUSCULARI", W * 0.5, H * 0.5, t - 0.3, 64, CREMA)
    titol(ctx, "1792", W * 0.5, H * 0.7, t - 0.9, 60, VERD)


def conductor(ctx, t, d):
    titol(ctx, "CONDUCTOR", W * 0.5, H * 0.2, t, 64, CREMA)
    fil(ctx, [(W * 0.25, H * 0.7), (W * 0.35, H * 0.4), (W * 0.65, H * 0.4), (W * 0.75, H * 0.7)], (t - 0.4) / 1.4, VERD, 9)


ANCORES = [
    ("", diagrama(espiritus)),
    ("Galvani sigue esa tradición", diagrama(electricidad)),
    ("Su modelo es la botella de Leiden", full("I5", None, a=(0.55, 0.52, 1.15))),
    ("un frasco que guarda", objecte("ampolla", "LEYDEN JAR", fx=espurna(W * 0.5, H * 0.25, VERD, 2.4))),
    ("Plantea, como", diagrama(bateria)),
    ("Del modelo se deduce", diagrama(conductor, fons="taula_a")),
    ("Lo publica en latín", diagrama(portada)),
]
if __name__ == "__main__":
    executa(3, ANCORES, "b03")
