"""Bloc 2. Un garbuix de mesures."""
from escenes import *

PA = temps.parla(2, "talleyrand")
P = Proj((2.3, 46.6), 110)


def mercat(ctx, t, d):  # «Tornem enrere. França, 1790…»
    ple(ctx, "I45.jpg", (0.04, 0.06, 0.96, 0.94), t, d=d)
    retol(ctx, "1790", 1700, 130, t - 0.4, 64, NIGHT)


def regles_mapa(ctx, t, d):
    mapa_fr(ctx, P, 0)
    import random
    rnd = random.Random(11)
    for i in range(16):
        lon = -1.0 + rnd.random() * 7.5; lat = 43.6 + rnd.random() * 6.5
        x, y = P(lon, lat)
        q = t - 0.2 - i * 0.08
        if q > 0:
            regle(ctx, x - 60, y, 80 + rnd.random() * 120, 20, (0.55 + rnd.random() * 0.3, 0.45 + rnd.random() * 0.2, 0.32), spring(q / 0.3), rnd.uniform(-0.3, 0.3))
    q = ara() - temps.quan(2, "Sovint deien")
    if q > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp(q / 0.4)); ctx.fill()
        if q > 0.4:
            # dos bous llauren (esquema): un camp amb solcs i el sol que travessa el cel
            ctx.rectangle(0, 620, W, 460); ctx.set_source_rgb(*LAND); ctx.fill()
            for k in range(8):
                ctx.move_to(0, 660 + k * 55); ctx.line_to(W * clamp((q - 0.4) / 3.0), 660 + k * 55)
            ctx.set_source_rgb(*SEPIA); ctx.set_line_width(6); ctx.stroke()
            s = clamp((q - 0.4) / 4.0)
            ctx.arc(200 + 1520 * s, 520 - 340 * math.sin(math.pi * s), 70, 0, 6.3); stroke_fill(ctx, (0.95, 0.75, 0.25), INK, 5)
            retol(ctx, "ONE DAY", 960, 960, q - 0.8, 60, BLUE)


def chatelet(ctx, t, d):  # «I eren poder…»
    lamina(ctx, "I43.jpg", (0.04, 0.30, 0.96, 0.95), (200, 120, 760, 820), t, d=d)
    retol(ctx, "PARIS STANDARD", 580, 960, t - 0.5, 48, INK)
    q = ara() - temps.quan(2, "La mida de la mesura")
    if q > -99:
        lamina(ctx, "I46.jpg", (0.10, 0.05, 0.95, 0.95), (1060, 200, 680, 460), t, d=d)
        # rasa i curulla
        for i, (x, munt) in enumerate(((1220, 0.0), (1560, 1.0))):
            k = spring(clamp((q - i * 0.4) / 0.4))
            if k <= 0.01:
                continue
            ctx.save(); ctx.translate(x, 900); ctx.scale(k, k)
            ctx.move_to(-110, -110); ctx.line_to(-90, 40); ctx.line_to(90, 40); ctx.line_to(110, -110); ctx.close_path()
            stroke_fill(ctx, WOOD, INK, 5)
            ctx.move_to(-110, -110)
            ctx.curve_to(-60, -110 - 90 * munt, 60, -110 - 90 * munt, 110, -110); ctx.close_path(); stroke_fill(ctx, GOLD, INK, 4, volum=False)
            ctx.restore()
            text(ctx, ("LEVEL", "HEAPED")[i], x, 1010, 40, INK)


def talleyrand(ctx, t, d):  # «Talleyrand, bisbe d'Autun…»
    retrat(ctx, "talleyrand-bust", 560, 520, 760, t, PA(ara()))
    text(ctx, "TALLEYRAND", 560, 990, 46, INK)
    q = ara() - temps.quan(2, "Un garbuix")
    if q > 0:
        targeta(ctx, 1380, 520, 760, 420, [("« Une telle", INK), ("bigarrure, qui est", INK), ("un piège de tous les", INK), ("instants pour la", INK), ("bonne foi… »", INK)], spring(clamp(q / 0.4)), mida=44)
        text(ctx, "TALLEYRAND, 1790", 1380, 800, 32, SEPIA)


def igualtat(ctx, t, d):  # «Per a Kula…»
    mapa_fr(ctx, P, 0)
    import random
    rnd = random.Random(11)
    s = ease(clamp((t - 0.5) / 1.6))
    cx, cy = P(2.3, 46.6)
    for i in range(16):
        lon = -1.0 + rnd.random() * 7.5; lat = 43.6 + rnd.random() * 6.5
        x, y = P(lon, lat); w = 80 + rnd.random() * 120
        c = (0.55 + rnd.random() * 0.3, 0.45 + rnd.random() * 0.2, 0.32); g = rnd.uniform(-0.3, 0.3)
        if s < 1:
            regle(ctx, x + (cx - 150 - x) * s - 60 * (1 - s), y + (cy - y) * s, w + (300 - w) * s, 20, c, 1 - s * 0.5, g * (1 - s))
    if s >= 1:
        regle(ctx, cx - 210, cy, 420, 20, NIGHT, spring(clamp((t - 2.1) / 0.4)))
        retol(ctx, "EQUAL MEASURE", cx, cy + 180, t - 2.3, 56, NIGHT)


ANCORES = [("", mercat), ("Les mesures canvien", regles_mapa), ("I eren poder", chatelet),
           ("Talleyrand, bisbe", talleyrand), ("Per a Kula", igualtat)]

if __name__ == "__main__":
    executa(2, ANCORES, "b02")
