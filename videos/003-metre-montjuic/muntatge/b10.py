"""Bloc 10. El metre no espera."""
from escenes import *

ANYS = ["1793", "1798", "1799", "1804"]


def provisional(ctx, t, d):  # «Mentrestant, l'1 d'agost de 1793…»
    linia_anys(ctx, ANYS, 960, 1.0, actius=1)
    full(ctx, 960, 420, 460, 600, 10, spring(clamp(t / 0.4)), -0.02)
    regle(ctx, 960, 420, 340, 17, CREAM, spring(clamp((t - 0.6) / 0.4)))
    retol(ctx, "PROVISIONAL METRE", 960, 140, t - 0.3, 50, NIGHT)
    retol(ctx, "1 AUGUST 1793", 960, 790, t - 0.6, 50, NIGHT)


def esfera(ctx, t, d):  # «Es calcula amb dades antigues…»
    q = ara() - temps.quan(10, "Ja se sabia")
    a = ease(q / 0.8) if q > 0 else 0.0
    globus(ctx, 620, 520, 320, 0.0, aixafa=a * 2.5)
    retol(ctx, "SPHERE" if q <= 0 else "FLATTENED", 620, 940, t - 0.6, 54, NIGHT if q <= 0 else ORANGE)
    if q > 0.6:
        P = Proj((-20, 20), 9)
        for i, (lon, lat, et, anys) in enumerate(((24, 66.5, "LAPLAND", "1736-1737"), (-78.5, -0.2, "EQUATOR", "1735-1744"))):
            k = spring(clamp((q - 0.8 - i * 0.4) / 0.4))
            x, y = 1400 + i * 0, 300 + i * 420
            targeta(ctx, x, y, 520, 240, [(et, INK), (anys, BLUE)], k, mida=46)


def academies(ctx, t, d):  # «Una setmana després, la Convenció…»
    s = ease((t - 0.6) / 0.8)
    ctx.rectangle(260, 200, 600, 700); stroke_fill(ctx, WOOD, INK, 6)
    ctx.save(); ctx.translate(260, 200); ctx.scale(1 - 0.85 * (1 - s), 1)
    ctx.rectangle(0, 0, 600, 700); stroke_fill(ctx, (0.55, 0.40, 0.26), INK, 6); ctx.restore()
    text(ctx, "ACADÉMIE DES SCIENCES", 560, 160, 40, INK)
    retol(ctx, "8 AUGUST 1793", 560, 980, t - 1.0, 48, RED)
    q = ara() - temps.quan(10, "Una comissió temporal")
    if q > 0:
        ctx.rectangle(1100, 560, 560, 120); stroke_fill(ctx, WOOD, INK, 5)
        for i in range(12):
            x = 1130 + (i % 6) * 100; y = 500 if i < 6 else 740
            ctx.rectangle(x, y, 60, 60); stroke_fill(ctx, CREAM, INK, 3, volum=False) if q - i * 0.06 > 0 else None
        retol(ctx, "TEMPORARY COMMISSION", 1380, 920, q - 0.6, 44, NIGHT)


def final_arc(ctx, t, d):  # «La mesura de l'arc s'acaba el 1798…»
    linia_anys(ctx, ANYS, 960, 1.0, actius=2 if ara() < temps.quan(10, "L'any següent") else 3)
    q = ara() - temps.quan(10, "L'any següent")
    if q <= 0:
        P = Proj((2.3, 46.4), 70)
        ARC = ("Dunkerque", "Paris", "Rodez", "Barcelona")
        ctx.save(); ctx.translate(0, -60)
        mapa_fr(ctx, P, 9, llocs=ARC, arc=ARC, pa=1.0)
        ctx.restore()
        ok(ctx, 1300, 400, 120 * spring(clamp((t - 0.8) / 0.3)), BLUE) if t > 0.8 else None
    if q > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp(q / 0.3)); ctx.fill()
        linia_anys(ctx, ANYS, 960, 1.0, actius=3)
        ctx.arc(960, 480, 280, 0, 6.3); stroke_fill(ctx, WOOD, INK, 6)
        for i in range(10):
            a = 2 * math.pi * i / 10 - math.pi / 2
            x, y = 960 + 360 * math.cos(a), 480 + 330 * math.sin(a)
            on = i in (2, 3) and ara() > temps.quan(10, "Per Espanya")
            buida = i == 7 and ara() > temps.quan(10, "Els britànics")
            ctx.rectangle(x - 40, y - 40, 80, 80); stroke_fill(ctx, (ORANGE if on else (CREAM if not buida else PAPER)), INK, 4, volum=False)
        if ara() > temps.quan(10, "Per Espanya"):
            retol(ctx, "SPAIN", 1440, 300, ara() - temps.quan(10, "Per Espanya"), 44, ORANGE)
        if ara() > temps.quan(10, "Els britànics"):
            retol(ctx, "BRITAIN", 640, 640, ara() - temps.quan(10, "Els britànics"), 44, GREY)
        retol(ctx, "PARIS, 1798-1799", 960, 480, q - 0.5, 44, NIGHT)
        qb = ara() - temps.quan(10, "en una barra")
        if 0 < qb < 3.5:
            lamina(ctx, "I11.png", (0.0, 0.25, 1.0, 0.75), (260, 820 - 200 * ease(qb / 0.5), 1400, 170), qb)
            retol(ctx, "1799", 1600, 760 - 200 * ease(qb / 0.5), qb - 0.4, 48, NIGHT)


def peru(ctx, t, d):  # «Amb les dades noves soles…»
    tr = 14 * math.sin(t * 20) * (1 - clamp((ara() - temps.quan(10, "Es resol")) / 0.8))
    ctx.save(); ctx.translate(760 + tr, 520); ctx.scale(1.0, 0.6 + 0.04 * math.sin(t * 9))
    ctx.arc(0, 0, 340, 0, 6.3); ctx.restore(); stroke_fill(ctx, SEA, INK, 6, volum=False)
    q = ara() - temps.quan(10, "Es resol")
    if q > 0:
        ctx.arc(1420, 520, 200, math.pi * 1.1, math.pi * 1.9); ctx.set_source_rgb(*RED); ctx.set_line_width(14); ctx.stroke()
        retol(ctx, "PERU", 1420, 640, q - 0.2, 54, RED)
        ok(ctx, 760, 520, 120 * spring(clamp((q - 0.8) / 0.3)), BLUE) if q > 0.8 else None
    else:
        pregunta(ctx, 760, 520, 220, t - 0.4, ORANGE)


def barra(ctx, t, d):  # (dins de peru, la barra de 1799 apareix al final del bloc de dades)
    pass


def castello(ctx, t, d):  # «Méchain mor el 1804…»
    P = Proj((1.2, 41.2), 260)
    mapa_fr(ctx, P, 9, llocs=("Barcelona", "Montsia", "Castello"), arc=("Barcelona", "Montsia", "Castello"), pa=ease(t / 1.4))
    lamina(ctx, "I35.jpg", (0.05, 0.10, 0.95, 0.80), (1160, 160, 620, 420), t, d=d) if t > 1.4 else None
    retol(ctx, "1804", 1470, 660, t - 1.8, 60, RED)


def delambre_papers(ctx, t, d):  # «Delambre hereta els seus papers…»
    retrat(ctx, "delambre", 420, 520, 640, t)
    for i in range(4):
        full(ctx, 1100 + i * 50, 520 - i * 20, 220, 280, 6, 1.0, 0.1 * (i - 2))
    for i in range(3):
        ctx.rectangle(1460, 380 + i * 60, 260, 50); stroke_fill(ctx, NIGHT, INK, 3)
    q = ara() - temps.quan(10, "Quan ho descobreix")
    if q > 0:
        lamina(ctx, "I23.jpg", (0.05, 0.05, 0.95, 0.75), (1000, 160, 600, 700), q, d=d)
        retol(ctx, "LAW", 1300, 940, q - 0.4, 56, RED)


ANCORES = [("", provisional), ("Es calcula", esfera), ("Una setmana després", academies), ("La mesura de l'arc", final_arc),
           ("Amb les dades noves", peru), ("Méchain mor", castello), ("Delambre hereta", delambre_papers)]

if __name__ == "__main__":
    executa(10, ANCORES, "b10")
