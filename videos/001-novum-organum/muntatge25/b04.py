"""Bloc 4. Explicar es dar las causas."""
from comuns001 import *

def causes(ctx, t, d):
    titol(ctx, "FOUR CAUSES", W * 0.5, H * 0.18, t, 64, ARIST)
    for i, s in enumerate(("MATERIAL", "FORMAL", "EFFICIENT", "FINAL")):
        titol(ctx, s, W * (0.2 + 0.2 * i), H * 0.52, t - 0.6 - 0.6 * i, 46, CREMA)


def llocs(ctx, t, d):
    titol(ctx, "NATURAL PLACE", W * 0.5, H * 0.18, t, 60, CREMA)
    k = ease(clamp((t - 0.5) / 2))
    llum(ctx, W * 0.35, H * (0.35 + 0.35 * k), 90, SEPIA, 0.9)
    llum(ctx, W * 0.65, H * (0.7 - 0.35 * k), 110, ARIST, 0.9)
    titol(ctx, "STONE", W * 0.35, H * 0.9, t - 0.4, 40, SEPIA)
    titol(ctx, "FLAME", W * 0.65, H * 0.9, t - 0.6, 40, ARIST)


ANCORES = [
    ("", diagrama(causes)),
    ("Moverse es", full("I27", None)),
    ("Cada elemento", diagrama(llocs)),
    ("Por eso, según Kuhn", full("I45", "PENDULUM OR FALL?")),
]
if __name__ == "__main__":
    executa(4, ANCORES, "b04")
