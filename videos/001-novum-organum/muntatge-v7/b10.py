"""Bloc 10. Què es guanya i què es perd (la balança no es decanta; el camí no té meta)."""
from escenes import *


def balanca(ctx, t, d, guanys=0, perdues=0):
    dibuixa(ctx, "justicia", W / 2, 520, 760, t, balanceig=0.0)


def guanya(ctx, t, d):  # «Què es guanya amb la filosofia experimental? Intervenir…»
    balanca(ctx, t, d)
    retol(ctx, "Gained", 400, 150, t - 0.5, 56, BLUE)
    for i, (n, a) in enumerate((("Intervening", "Intervenir"), ("Instruments, workshops", "treballar"), ("Singular facts", "registrar"))):
        ta = temps.quan(10, a) - (ara() - t)
        targeta(ctx, 400, 330 + 170 * i, 540, 120, [(n, BLUE)], spring((t - ta) / 0.4), mida=40)
    if t > 9.0:
        arxiu(ctx, "I71.jpg", 0, (0.02, 0.02, 0.98, 0.98), (0.02, 0.02, 0.98, 0.98), marc=(1300, 300, 480 * fosa_in(t, 9.0), 400))


def preu(ctx, t, d):  # «Però té un preu. Kuhn ho deia: en les revolucions hi ha pèrdues, a més de guanys.»
    balanca(ctx, t, d)
    retol(ctx, "Gained", 400, 300, 1, 56, BLUE)
    retol(ctx, "Lost", 1520, 300, t - 0.8, 56, ORANGE)
    retol(ctx, "Kuhn: losses as well as gains", W / 2, 1000, t - 2.0, 44)


def perd(ctx, t, d):  # «Es perd la pregunta «per a què?»…»
    t0 = ara() - t
    a1 = temps.quan(10, "Es perd la pregunta") - t0
    a2 = temps.quan(10, "Es perd un sistema") - t0
    a3 = temps.quan(10, "Es perd una manera") - t0
    a4 = temps.quan(10, "I, per als experimentalistes") - t0
    if t < a2:
        diana(ctx, 1500, 500, 170, spring((t - a1) / 0.4), "pregunta")
        retol(ctx, "Why? What for?", 1500, 780, t - a1 - 0.5, 48, ORANGE)
        retol(ctx, "Final causes leave physics", 600, 500, t - a1 - 2.0, 46)
    elif t < a3:
        peces(ctx, W / 2, 520, ease((t - a2 - 1.0) / 1.5), t)
        retol(ctx, "One system of causes", W / 2, 940, t - a2 - 0.3, 46, ORANGE)
    elif t < a4:
        for i, n in enumerate(("Colour", "Taste")):
            k = 1 - ease((t - a3 - 3.0) / 1.5)
            targeta(ctx, 600 + 700 * i, 420, 420, 160, [(n, ORANGE)], max(0.01, k), mida=54)
        for i, n in enumerate(("Size", "Shape", "Motion")):
            retol(ctx, n, 500 + 460 * i, 760, t - a3 - 4.0 - 0.5 * i, 50, BLUE)
        retol(ctx, "Descartes", W / 2, 140, t - a3 - 1.5, 46)
    else:
        targeta(ctx, W / 2, 520, 760, 420, [("An experiment", INK), ("", INK), ("Place  ·  Date  ·  Witnesses", GREY)],
                spring((t - a4) / 0.4), mida=46)
        retol(ctx, "English experimentalists", W / 2, 860, t - a4 - 0.6, 44, ORANGE)


def harvey(ctx, t, d):  # «Els criteris xoquen. William Harvey…»
    arxiu(ctx, "I74.jpg", 0, (0.10, 0.10, 0.90, 0.85), (0.10, 0.10, 0.90, 0.85), marc=(220, 120, 600, 840))
    retol(ctx, "William Harvey", 520, 1010, t - 0.6, 46)
    retol(ctx, "Circulation of the blood", 1380, 300, t - 2.0, 46, BLUE)
    diana(ctx, 1380, 600, 160, spring((t - 4.5) / 0.4), "pregunta")
    retol(ctx, "No final cause, no demonstration", 1380, 900, t - 7.0, 40, ORANGE)


def cami(ctx, t, d):  # «Kuhn mateix suggeria que potser calia renunciar a la idea…»
    p = ease(t / 6.0)
    ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)

    def br(x, y, a, n, l):
        if n == 0 or l < 20:
            return
        x2, y2 = x + l * math.cos(a), y + l * math.sin(a)
        ctx.move_to(x, y); ctx.line_to(x2, y2); ctx.stroke()
        br(x2, y2, a - 0.45, n - 1, l * 0.78); br(x2, y2, a + 0.45, n - 1, l * 0.78)
    br(180, 540, 0.0, 1 + int(p * 6), 300)
    retol(ctx, "Kuhn", 260, 160, t - 0.3, 48)
    retol(ctx, "Better at solving puzzles", 1300, 880, t - 9.0, 46, BLUE)
    retol(ctx, "No goal ahead", 1300, 1010, t - 13.0, 46, ORANGE)


ANCORES = [("", guanya), ("Però té un preu", preu), ("Es perd la pregunta", perd), ("Els criteris xoquen", harvey),
           ("Kuhn mateix suggeria", cami)]

if __name__ == "__main__":
    executa(10, ANCORES, "b10")
