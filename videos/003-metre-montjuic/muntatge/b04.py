"""Bloc 4. De Dunkerque a Barcelona."""
from escenes import *

P = Proj((2.3, 46.1), 90)
ARC = ("Dunkerque", "Paris", "Rodez", "Barcelona")


def tram(ctx, t, d):  # «El tros triat va de Dunkerque a Barcelona…»
    mapa_fr(ctx, P, t, llocs=ARC, arc=ARC, pa=ease((t - 0.8) / 2.5))
    lamina(ctx, "I36.jpg", (0.10, 0.15, 0.90, 0.75), (1240, 120, 520, 330), t, d=d) if t > 3.4 else None
    if t > 4.4:
        lamina(ctx, "I38.jpg", (0.15, 0.25, 0.85, 0.70), (1240, 520, 520, 330), t, d=d)


def nord(ctx, t, d):  # «Jean-Baptiste Delambre agafa el nord…»
    mapa_fr(ctx, P, 9, llocs=ARC, arc=ARC, pa=1.0)
    mapa_fr(ctx, P, 9, arc=ARC[:3], pa=ease((t - 0.5) / 1.6), color=NIGHT, gruix=16, noms=False) if False else None
    pts = [P(*CIUTATS[c]) for c in ARC[:3]]
    s = ease((t - 0.5) / 1.6)
    ctx.move_to(*pts[0])
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        f = clamp(s * 2 - i)
        ctx.line_to(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
    ctx.set_source_rgb(*NIGHT); ctx.set_line_width(18); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    retrat(ctx, "delambre", 1450, 420, 620, t, entrada=clamp(t / 0.5))
    text(ctx, "DELAMBRE", 1450, 790, 44, INK)
    retol(ctx, "741 km", 1450, 900, t - 1.6, 60, NIGHT)


def sud(ctx, t, d):  # «Pierre Méchain agafa el sud…»
    mapa_fr(ctx, P, 9, llocs=ARC, arc=ARC, pa=1.0, pirineus=t - 1.2)
    pts = [P(*CIUTATS[c]) for c in ARC]
    ctx.move_to(*pts[0]); ctx.line_to(*pts[1]); ctx.line_to(*pts[2])
    ctx.set_source_rgb(*NIGHT); ctx.set_line_width(18); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    s = ease((t - 0.3) / 1.2)
    (xa, ya), (xb, yb) = pts[2], pts[3]
    ctx.move_to(xa, ya); ctx.line_to(xa + (xb - xa) * s, ya + (yb - ya) * s)
    ctx.set_source_rgb(*RED); ctx.set_line_width(18); ctx.stroke()
    lamina(ctx, "I40.jpg", (0.20, 0.10, 0.85, 0.90), (xa - 380, ya - 120, 220, 220), 0) if 0.2 < t < 1.6 else None
    retrat(ctx, "mechain", 1450, 420, 640, t, entrada=clamp((t - 0.2) / 0.5))
    text(ctx, "MÉCHAIN", 1450, 790, 44, INK)
    retol(ctx, "331 km", 1450, 900, t - 1.4, 60, RED)
    retol(ctx, "1792", 1700, 120, t - 2.6, 52, INK)


ANCORES = [("", tram), ("Jean-Baptiste Delambre", nord), ("Pierre Méchain agafa", sud)]

if __name__ == "__main__":
    executa(4, ANCORES, "b04")
