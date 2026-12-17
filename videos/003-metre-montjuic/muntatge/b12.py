"""Bloc 12. D'on ve l'error del metre."""
from escenes import *

X0, WR = 260, 1400  # regle: l'objectiu és a X0 + WR


def regle_objectiu(ctx, t, d):  # «És cert que el metre de 1799…»
    regle_metre(ctx, X0, 500, WR, 1.0, marques=(1.0,), colors=[INK])
    s = ease((t - 0.5) / 1.2)
    ctx.rectangle(X0, 600, (WR - 60) * s, 60); stroke_fill(ctx, (0.80, 0.80, 0.82), INK, 4)
    text(ctx, "1799", X0 + 80, 700, 40, INK) if s > 0.5 else None
    text(ctx, "TODAY'S EARTH", X0 + WR, 400, 36, INK)
    retol(ctx, "ABOUT 0.2 mm", X0 + WR - 30, 840, t - 1.8, 50, RED)
    lupa(ctx, X0 + WR - 30, 630, 110, spring(clamp((t - 1.6) / 0.4)))


def pastis(ctx, t, d):  # «Segons un estudi de geodèsia del 2019…»
    s = ease((t - 0.3) / 1.0)
    ctx.move_to(620, 560); ctx.arc(620, 560, 340, -math.pi / 2, -math.pi / 2 + 2 * math.pi * 0.95 * s); ctx.close_path()
    stroke_fill(ctx, NIGHT, INK, 5, volum=False)
    q = ara() - temps.quan(12, "Desvien")
    retol(ctx, "95%", 620, 560, t - 1.2, 70, NIGHT)
    text(ctx, "GRAVITY", 620, 980, 40, INK) if t > 1.4 else None
    if q > 0:
        # plomada que s'aparta d'una vertical de referència
        ctx.move_to(1400, 160); ctx.line_to(1400, 900); ctx.set_source_rgb(*SEPIA); ctx.set_line_width(4); ctx.set_dash([12, 10]); ctx.stroke(); ctx.set_dash([])
        a = 0.08 * ease(q / 1.0)
        bx, by = 1400 + 640 * math.sin(a), 180 + 640 * math.cos(a)
        ctx.move_to(1400, 180); ctx.line_to(bx, by); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.move_to(bx - 30, by - 20); ctx.line_to(bx + 30, by - 20); ctx.line_to(bx, by + 50); ctx.close_path(); stroke_fill(ctx, BRONZE, INK, 4)
        retol(ctx, "PLUMB LINE", 1500, 980, q - 0.6, 46, INK)


def plomades(ctx, t, d):  # «Aleshores no hi havia manera…»
    P = Proj((2.3, 46.4), 70)
    ARC = ("Dunkerque", "Paris", "Rodez", "Barcelona")
    mapa_fr(ctx, P, 9, arc=ARC, pa=1.0)
    import random
    rnd = random.Random(4)
    pts = [P(*CIUTATS[c]) for c in ARC]
    for i in range(12):
        f = (i + 0.5) / 12 * 3; j = min(2, int(f)); g = f - j
        x = pts[j][0] + (pts[j + 1][0] - pts[j][0]) * g; y = pts[j][1] + (pts[j + 1][1] - pts[j][1]) * g
        a = rnd.uniform(-0.25, 0.25) * ease((t - 0.4 - i * 0.05) / 0.5)
        ctx.move_to(x, y - 40); ctx.line_to(x + 60 * math.sin(a), y - 40 + 60 * math.cos(a)); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
        bola(ctx, x + 60 * math.sin(a), y - 40 + 60 * math.cos(a), 8, BRONZE)


def petit(ctx, t, d):  # «Els errors de mesura dels dos astrònoms…»
    ctx.move_to(620, 560); ctx.arc(620, 560, 340, -math.pi / 2, -math.pi / 2 + 2 * math.pi * 0.95); ctx.close_path()
    stroke_fill(ctx, (0.80, 0.80, 0.84), INK, 4, volum=False)
    ctx.move_to(620, 560); ctx.arc(620, 560, 340, -math.pi / 2 - 2 * math.pi * 0.02, -math.pi / 2); ctx.close_path()
    stroke_fill(ctx, ORANGE, INK, 4, volum=False)
    lupa(ctx, 640, 230, 90, spring(clamp((t - 0.4) / 0.4)))
    retol(ctx, "LESS THAN 2%", 620, 980, t - 0.6, 50, ORANGE)
    q = ara() - temps.quan(12, "Sols, farien")
    if q > 0:
        regle_metre(ctx, 1080, 520, 640, 1.0, marques=(0.8,), colors=[INK])
        s = ease(q / 1.0)
        ctx.rectangle(1080, 620, 640 * (0.8 + 0.03 * s), 50); stroke_fill(ctx, ORANGE, INK, 3)
        retol(ctx, "SLIGHTLY LONG", 1400, 780, q - 0.8, 44, ORANGE)
    q2 = ara() - temps.quan(12, "L'estudi els descriu")
    if q2 > 0:
        retrat(ctx, "mechain", 1240, 300, 300, t, entrada=clamp(q2 / 0.5))
        retrat(ctx, "delambre", 1580, 300, 300, t, entrada=clamp((q2 - 0.2) / 0.5))


def tres_marques(ctx, t, d):  # «El metre provisional de 1793 s'hi acostava més…»
    regle_metre(ctx, X0, 480, WR, 1.0, marques=(1.0,), colors=[INK])
    s = ease((t - 0.3) / 0.8)
    for i, (f, et, c) in enumerate(((1.0 + 0.012, "1793", BLUE), (1.0 - 0.018, "1799", RED))):
        q = t - 0.3 - i * 0.6
        if q > 0:
            x = X0 + WR * f
            ctx.move_to(x, 380); ctx.line_to(x, 600); ctx.set_source_rgb(*c); ctx.set_line_width(10); ctx.stroke()
            retol(ctx, et, x + (60 if i == 0 else -60), 690 + i * 100, q, 44, c)
    q = ara() - temps.quan(12, "Però sortia")
    if q > 0:
        globus(ctx, 520, 820, 140, 0.0, k=spring(clamp(q / 0.4)))
        ctx.save(); ctx.translate(800, 820); ctx.rotate(0.3 * math.sin(t)); ctx.scale(spring(clamp((q - 0.3) / 0.4)), spring(clamp((q - 0.3) / 0.4)))
        ctx.rectangle(-70, -70, 140, 140); stroke_fill(ctx, CREAM, INK, 5)
        for (dx, dy) in ((-35, -35), (35, 35), (0, 0)):
            ctx.arc(dx, dy, 12, 0, 6.3); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.restore()
        retol(ctx, "BY CHANCE", 1150, 840, q - 1.0, 50, BLUE)


ANCORES = [("", regle_objectiu), ("Segons un estudi", pastis), ("Aleshores no hi havia", plomades),
           ("Els errors de mesura", petit), ("El metre provisional", tres_marques)]

if __name__ == "__main__":
    executa(12, ANCORES, "b12")
