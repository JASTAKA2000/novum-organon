"""Bloc 9. La segona latitud."""
from escenes import *

PLA28 = (0.13, 0.15, 0.87, 0.85)
FONDA, MONTJ = (0.57, 0.575), (0.20, 0.65)


def terrat(ctx, t, d):  # «Sense Montjuïc, Méchain observa des d'on viu…»
    cel(ctx, t, 1.0)
    terrats(ctx, 980, INK)
    observador(ctx, 1000, 820, 1.4, BLUE)
    q = ara() - temps.quan(9, "S'allotja")
    if q > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp(q / 0.3)); ctx.fill()
        cx = (0.42, 0.45, 0.70, 0.68)
        lamina(ctx, "I28.jpg", cx, (260, 120, 1400, 820), 0)
        x, y = punt_arxiu("I28.jpg", cx, (260, 120, 1400, 820), *FONDA)
        ctx.arc(x, y, 24 * spring(clamp((q - 0.3) / 0.3)), 0, 6.3); stroke_fill(ctx, RED, INK, 5)
        retol(ctx, "FONTANA D'OR", x, y - 110, q - 0.6, 50, RED)


def segona(ctx, t, d):  # «L'hivern de 1793 a 1794…»
    cel(ctx, t, 1.0)
    terrats(ctx, 980, INK)
    observador(ctx, 1000, 820, 1.4, BLUE)
    retol(ctx, "1793-1794", 1600, 140, t - 0.3, 56, CREAM if False else NIGHT)
    q = ara() - temps.quan(9, "Amb uns quants")
    if q > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp(q / 0.3)); ctx.fill()
        ple(ctx, "I28.jpg", PLA28, 0)
        fx, fy = punt_arxiu("I28.jpg", PLA28, None, *FONDA); mx, my = punt_arxiu("I28.jpg", PLA28, None, *MONTJ)
        vx, vy = mx + 60, my - 34
        pts = [(fx, fy), (fx - 300, fy + 160), (mx + 200, my + 60), (vx, vy)]
        s = ease((q - 0.4) / 2.0)
        for i, (a, b) in enumerate(zip(pts, pts[1:])):
            f = clamp(s * 3 - i)
            if f > 0:
                ctx.move_to(*a); ctx.line_to(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
        ctx.set_source_rgb(*NIGHT); ctx.set_line_width(6); ctx.set_dash([14, 10]); ctx.stroke(); ctx.set_dash([])
        for (x, y) in ((fx, fy), (mx, my)):
            ctx.arc(x, y, 22, 0, 6.3); stroke_fill(ctx, RED, INK, 5)
        if s >= 1:
            ctx.arc(vx, vy, 22, 0, 6.3); stroke_fill(ctx, BLUE, INK, 5)
            encercla(ctx, mx - 30, my - 70, vx + 30, my + 30, (q - 2.5) / 0.8)


def xifres(ctx, t, d):  # «El març de 1794 fa els comptes…»
    retol(ctx, "MARCH 1794", 960, 120, t - 0.2, 52, NIGHT)
    for i, (et, c) in enumerate((("MONTJUÏC", RED), ("FONTANA D'OR", BLUE))):
        x = 620 + i * 680; k = spring(clamp((t - 0.4 - i * 0.3) / 0.4))
        targeta(ctx, x, 480, 560, 300, [(et, c)], k, mida=46)
        if k > 0.9:
            for j in range(5):
                ctx.rectangle(x - 230 + j * 92, 520, 72, 70); stroke_fill(ctx, CREAM, INK, 3, volum=False)
                ctx.rectangle(x - 230 + j * 92 + 14, 540, 44, 10 + (j == 4) * (14 if i else 30)); ctx.set_source_rgb(*(ORANGE if j == 4 else INK)); ctx.fill()
    q = ara() - temps.quan(9, "Segons els biògrafs")
    if q > 0:
        retol(ctx, "ABOUT 3 ARC SECONDS", 960, 860, q, 56, ORANGE)
        text(ctx, "ACCORDING TO HIS BIOGRAPHERS", 960, 960, 34, SEPIA)
    q2 = ara() - temps.quan(9, "Però l'instrument")
    if q2 > 0:
        retol(ctx, "PROMISED: 1", 1600, 960, q2, 44, NIGHT)


def amaga(ctx, t, d):  # «Méchain no ho diu a ningú…»
    pila(ctx, 1200, 820, 9, t, 1.0, 0.3)
    s = ease((t - 0.4) / 1.4)
    for i in range(3):
        full(ctx, 600 + (1200 - 600) * s, 600 + (760 - 600) * s - i * 30, 200, 260, 6, 1.0, 0.15 * (i - 1) * (1 - s))
    retrat(ctx, "mechain", 420, 520, 640, t)


def paradigma(ctx, t, d):  # «Per a Thomas Kuhn…»
    k = spring(clamp(t / 0.5))
    trem = 0.0
    q2 = ara() - temps.quan(9, "Només quan")
    if q2 > 0:
        trem = 6 * math.sin(t * 30) * clamp(q2 / 0.5)
    ctx.save(); ctx.translate(trem, 0)
    ctx.rectangle(260, 220, 820, 640); ctx.set_source_rgba(*CREAM, 0.6 * k); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    pregunta(ctx, 420, 520, 160, t - 0.4, BLUE)
    balanca(ctx, 670, 460, 0.0, 0.5 * k)
    regle(ctx, 930, 560, 200, 20, WOOD, k, -0.5)
    ctx.restore()
    retol(ctx, "KUHN", 670, 150, t - 0.6, 52, INK)
    retol(ctx, "NORMAL SCIENCE", 670, 940, t - 1.0, 48, NIGHT)
    q = ara() - temps.quan(9, "una discrepància")
    if q > 0:
        # agulla que no arriba a la marca; un cargol gira
        cx, cy = 1460, 620
        ctx.arc(cx, cy, 220, math.pi, 2 * math.pi); stroke_fill(ctx, CREAM, INK, 6, volum=False)
        ctx.move_to(cx, cy - 220); ctx.line_to(cx, cy - 170); ctx.set_source_rgb(*RED); ctx.set_line_width(8); ctx.stroke()
        a = -math.pi / 2 - 0.18 + 0.04 * math.sin(t * 3)
        ctx.move_to(cx, cy); ctx.line_to(cx + 200 * math.cos(a), cy + 200 * math.sin(a)); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
        ctx.save(); ctx.translate(cx + 240, cy + 60); ctx.rotate(t * 2)
        ctx.arc(0, 0, 34, 0, 6.3); stroke_fill(ctx, GREY, INK, 4); ctx.move_to(-24, 0); ctx.line_to(24, 0); ctx.stroke(); ctx.restore()
    if q2 > 0:
        retol(ctx, "ANOMALY?", 1460, 860, q2 - 0.3, 60, ORANGE)


def dos_camins(ctx, t, d):  # «La lectura és nostra…»
    cel(ctx, t, 1.0, 700)
    ctx.rectangle(0, 700, W, 380); ctx.set_source_rgb(*INK); ctx.fill()
    observador(ctx, 960, 720, 1.2, BLUE, inst=False)
    for sgn, et, c in ((-1, "ERROR", NIGHT), (1, "ANOMALY", ORANGE)):
        s = ease((t - 0.6) / 1.0)
        ctx.move_to(960, 740); ctx.line_to(960 + sgn * 600 * s, 740 + 300 * s); ctx.set_source_rgb(*CREAM); ctx.set_line_width(30); ctx.stroke()
        retol(ctx, et, 960 + sgn * 560, 960, t - 1.4, 50, c)


ANCORES = [("", terrat), ("L'hivern de 1793", segona), ("El març de 1794", xifres), ("Méchain no ho diu", amaga),
           ("Per a Thomas Kuhn", paradigma), ("La lectura és nostra", dos_camins)]

if __name__ == "__main__":
    executa(9, ANCORES, "b09")
