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


def pendol(ctx, t, d):
    for i, (s, c) in enumerate((("FALLING WITH DIFFICULTY", ARIST), ("PENDULUM", CREMA))):
        x = W * (0.33 + 0.34 * i); a = 0.35 * math.sin(t * 2.2)
        bx, by = x + 300 * math.sin(a), H * 0.25 + 300 * math.cos(a)
        ctx.set_source_rgba(*SEPIA, 0.9); ctx.set_line_width(4); ctx.move_to(x, H * 0.25); ctx.line_to(bx, by); ctx.stroke()
        llum(ctx, bx, by, 70, c, 0.9)
        titol(ctx, s, x, H * 0.88, t - 0.5 - 0.4 * i, 40, c)


ANCORES = [
    ("", diagrama(causes)),
    ("Moverse es", full("I27", None)),
    ("Cada elemento", diagrama(llocs)),
    ("Por eso, según Kuhn", diagrama(pendol)),
]
if __name__ == "__main__":
    executa(4, ANCORES, "b04")
