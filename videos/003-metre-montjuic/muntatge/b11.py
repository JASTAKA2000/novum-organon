"""Bloc 11. El que va fer Delambre."""
from escenes import *

PD = temps.parla(11, "delambre")


def memoria(ctx, t, d):  # «Delambre és qui escriu la memòria oficial…»
    # llibre gruixut (la memòria oficial; I2 de Gallica no és una imatge útil)
    k = spring(clamp(t / 0.4))
    ctx.save(); ctx.translate(700, 540); ctx.scale(k, k)
    ctx.rectangle(-260, -340, 520, 680); stroke_fill(ctx, NIGHT, INK, 6)
    ctx.rectangle(-200, -240, 400, 160); stroke_fill(ctx, CREAM, INK, 4, volum=False)
    ctx.restore()
    if k > 0.9:
        text(ctx, "BASE DU SYSTÈME", 700, 340, 34, INK); text(ctx, "MÉTRIQUE DÉCIMAL", 700, 384, 34, INK)
    retol(ctx, "OFFICIAL REPORT", 700, 960, t - 0.5, 48, NIGHT)
    q = ara() - temps.quan(11, "De la discrepància")
    if q > 0:
        s = ease(q / 1.2)
        full(ctx, 1000 + 500 * s, 520 + 160 * s, 220, 280, 6, 1.0, 0.2 * s)
        capsa(ctx, 1500, 800, 360, 220, spring(clamp(q / 0.4)), oberta=1 - s)
    q2 = ara() - temps.quan(11, "Però no en destrueix")
    if q2 > 0:
        segell(ctx, 1680, 560, "KEPT", q2, 60, BLUE)


def nota(ctx, t, d):  # «Ho deixa escrit en una nota…»
    retrat(ctx, "delambre", 520, 520, 820, t, PD(ara()))
    q = ara() - temps.quan(11, "He callat")
    if q > 0:
        targeta(ctx, 1360, 500, 760, 520, [("« J'ai tu", INK), ("soigneusement tout", INK), ("ce qui aurait pu", INK),
                                         ("altérer le moins du", INK), ("monde la bonne", INK), ("opinion… »", INK)], spring(clamp(q / 0.4)), mida=44)
        text(ctx, "DELAMBRE, HANDWRITTEN NOTE", 1360, 820, 30, SEPIA)
    else:
        full(ctx, 1360, 520, 420, 540, 9, spring(clamp(t / 0.4)), 0.03, il=t * 2)


def arxiu_alder(ctx, t, d):  # «Molt més tard, l'historiador Ken Alder…»
    lamina(ctx, "I39.png", (0.02, 0.02, 0.98, 0.98), (160, 160, 760, 520), t, d=d)
    for i in range(4):  # prestatges d'arxiu
        y = 220 + i * 190
        ctx.rectangle(1040, y, 720, 20); stroke_fill(ctx, WOOD, INK, 3, volum=False)
        for j in range(6):
            ctx.rectangle(1060 + j * 115, y - 140, 100, 140); stroke_fill(ctx, (0.70, 0.55, 0.38), INK, 3, volum=False)
    q = ara() - temps.quan(11, "I en una capsa")
    if q > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp(q / 0.3) * 0.9); ctx.fill()
        capsa(ctx, 960, 700, 520, 300, 1.0, oberta=ease(q / 0.8))
        for i in range(5):
            full(ctx, 860 + i * 50, 640 - 260 * ease((q - 0.6 - i * 0.12) / 0.6), 160, 110, 3, 1.0, 0.1 * (i - 2))
        retol(ctx, "LETTERS", 960, 200, q - 1.2, 54, NIGHT)


def tria(ctx, t, d):  # «Una memòria oficial també és una tria…»
    ctx.rectangle(420, 280, 480, 600); stroke_fill(ctx, CREAM, INK, 5)
    ctx.move_to(660, 280); ctx.line_to(660, 880); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    for i in range(6):
        ctx.move_to(450, 340 + i * 60); ctx.line_to(630, 340 + i * 60)
    ctx.set_source_rgb(*SEPIA); ctx.set_line_width(4); ctx.stroke()
    capsa(ctx, 1320, 660, 440, 440, spring(clamp((t - 0.3) / 0.4)))
    pila(ctx, 1320, 560, 7, t, spring(clamp((t - 0.5) / 0.4)))
    retol(ctx, "OFFICIAL", 660, 980, t - 0.6, 50, NIGHT)
    retol(ctx, "ARCHIVE", 1320, 980, t - 0.8, 50, ORANGE)


def mite(ctx, t, d):  # «A la divulgació, sovint es diu…»
    s = ease((t - 0.4) / 1.2)
    regle_metre(ctx, 300, 420, 1100 - 60 * s)
    for i in range(3):
        full(ctx, 600 + i * 40, 780, 160, 200, 5, 1.0, 0.1 * (i - 1))
    fletxa(ctx, 760, 760, 1340, 480, ease((t - 1.0) / 0.8), ORANGE, 9)
    pregunta(ctx, 1100, 560, 200, t - 1.8, ORANGE)
    retol(ctx, "POPULAR VERSION", 1460, 860, t - 0.8, 46, INK)


ANCORES = [("", memoria), ("Ho deixa escrit", nota), ("Molt més tard", arxiu_alder), ("Una memòria oficial", tria), ("A la divulgació", mite)]

if __name__ == "__main__":
    executa(11, ANCORES, "b11")
