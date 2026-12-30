"""Bloc 5. Experimentos que no deciden."""
from comuns005 import *

def anonim(ctx, t, d):
    titol(ctx, "ANONYMOUS", W * 0.5, H * 0.4, t, 80, CREMA)
    titol(ctx, "1794", W * 0.5, H * 0.58, t - 0.5, 60, VERD)


def repte(ctx, t, d):
    titol(ctx, "DEC. 1795", W * 0.5, H * 0.25, t, 60, CREMA)
    for i in range(2):
        q = ease(clamp((t - 0.6 - i * 0.3) / 0.8))
        ctx.rectangle(W * (0.38 + 0.18 * i) - 40, H * 0.65 - 260 * q, 80, 260 * q); ctx.set_source_rgba(*SEPIA, 0.9); ctx.fill()
    titol(ctx, "SAME CONDUCTORS", W * 0.5, H * 0.82, t - 1.4, 46, BLAU)


ANCORES = [
    ("", objecte("taula_c", "NO METAL", fx=espurna(W * 0.5, H * 0.6, VERD, 1.4))),
    ("En 1794", diagrama(anonim)),
    ("En diciembre de 1795", diagrama(repte)),
    ("Según Bresadola, Galvani responde", objecte("granotes", "1797", fx=espurna(W * 0.5, H * 0.6, VERD, 1.2))),
    ("También estudia el torpedo", full("I10", "TORPEDO")),
    ("Volta no ve motivo", balanca_quieta()),
]
if __name__ == "__main__":
    executa(5, ANCORES, "b05")
