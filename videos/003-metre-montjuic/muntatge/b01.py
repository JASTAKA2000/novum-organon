"""Bloc 1. Ganxo: dues latituds per a una ciutat."""
from escenes import *

PLA28 = (0.13, 0.15, 0.87, 0.85)
FONDA, MONTJ = (0.57, 0.575), (0.20, 0.65)


def dos_punts(ctx, t, marc=None, sep=1.0, q=1.0):
    fx, fy = punt_arxiu("I28.jpg", PLA28, marc, *FONDA)
    mx, my = punt_arxiu("I28.jpg", PLA28, marc, *MONTJ)
    for (x, y), d in (((fx, fy), 0.0), ((mx, my), 0.25)):
        k = spring(clamp((q - d) / 0.3))
        ctx.arc(x, y, 22 * k, 0, 2 * math.pi); stroke_fill(ctx, RED, INK, 5)
    return (fx, fy), (mx, my)


def nit(ctx, t, d):  # «Pot una ciutat tenir dues latituds?»
    cel(ctx, t, 1.0)
    terrats(ctx, 1000, INK)
    observador(ctx, 1240, 820 - 40, 1.2, BLUE)
    pregunta(ctx, 1420, 380, 260, t - 1.0, ORANGE)


def fonda_montjuic(ctx, t, d):  # «Barcelona, hivern de 1793 a 1794…»
    ple(ctx, "I28.jpg", PLA28, t, d=d)
    dos_punts(ctx, t, q=t - 0.6)
    retol(ctx, "1793-1794", 1640, 140, t - 0.3, 56, NIGHT)
    (fx, fy), (mx, my) = dos_punts(ctx, t, q=9)
    text(ctx, "FONTANA D'OR", fx + 40, fy - 30, 38, INK, centre=False, contorn=CREAM)
    text(ctx, "MONTJUÏC", mx - 40, my - 40, 38, INK, centre=True, contorn=CREAM)


def no_quadren(ctx, t, d):  # «Un any abans ja l'havia mesurada des de Montjuïc…»
    ple(ctx, "I26.jpg", (0.05, 0.10, 0.95, 0.90), t * 0.6, d=d)
    q = ara() - temps.quan(1, "Ara, portades")
    if q > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp(q / 0.4)); ctx.fill()
        ple_a = clamp(q / 0.4)
        if ple_a >= 1:
            ple(ctx, "I28.jpg", PLA28, 0)
            (fx, fy), (mx, my) = dos_punts(ctx, 0)
            s = ease((q - 0.5) / 2.0)
            # el punt de la fonda viatja pels triangles i arriba una mica desplaçat
            vx, vy = mx + 70, my - 40
            pts = [(fx, fy), (fx - 300, fy + 160), (mx + 200, my + 60), (vx, vy)]
            ctx.move_to(*pts[0])
            for a in pts[1:]:
                ctx.line_to(*a)
            ctx.set_source_rgba(*NIGHT, 0.7); ctx.set_line_width(5); ctx.set_dash([14, 10]); ctx.stroke(); ctx.set_dash([])
            seg = min(2.999, s * 3); i = int(seg); f = seg - i
            x = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f; y = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f
            ctx.arc(x, y, 18, 0, 2 * math.pi); stroke_fill(ctx, BLUE, INK, 4)
            pregunta(ctx, (mx + vx) / 2 + 40, my - 140, 160, q - 2.6, ORANGE)


def mechain(ctx, t, d):  # «Es diu Pierre Méchain…»
    retrat(ctx, "mechain", 560, 560, 860, t)
    text(ctx, "PIERRE MÉCHAIN", 560, 1020, 46, INK)
    q = ara() - temps.quan(1, "La seva feina")
    globus(ctx, 1350, 540, 330, ease(q / 1.2), tros=(41.4, 51.0) if q > 1.4 else None, k=spring(clamp(q / 0.4)))
    retol(ctx, "METRE", 1350, 960, q - 1.6, 56, RED)


def qui_decideix(ctx, t, d):  # «Ens preguntarem qui decideix…»
    regle_metre(ctx, 360, 640, 1200, ease(t / 0.8))
    pregunta(ctx, 960, 420, 300, t - 0.6, BLUE)


ANCORES = [("", nit), ("Barcelona, hivern", fonda_montjuic), ("Un any abans", no_quadren),
           ("Es diu Pierre Méchain", mechain), ("Ens preguntarem", qui_decideix)]

if __name__ == "__main__":
    executa(1, ANCORES, "b01")
