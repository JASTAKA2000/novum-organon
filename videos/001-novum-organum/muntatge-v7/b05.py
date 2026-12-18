"""Bloc 5. Quina inducció?"""
from escenes import *

PA = temps.parla(5, "aristotil")
PB = temps.parla(5, "francis-bacon")


def eines(ctx, t, d):  # «Els tractats de lògica d'Aristòtil es coneixien com l'Organon… Bacon en proposa un altre.»
    h = 760
    arxiu(ctx, "I22.jpg", 0, (0, 0, 1, 1), (0, 0, 1, 1), marc=(300, 120, h * 0.68, h))
    retol(ctx, "Organon", 560, 960, t - 0.6, 52, ORANGE)
    if t > 4.0:
        k = fosa_in(t, 4.0, 0.5)
        arxiu(ctx, I1, 0, (0, 0, 1, 1), (0, 0, 1, 1), marc=(1100, 120, h * 0.658 * k, h * k))
        retol(ctx, "Novum Organum", 1360, 960, t - 4.4, 52, BLUE)


def vies(ctx, t, d):  # «Tots dos diuen que els principis venen de la inducció. El desacord és quina…»
    aristotil(ctx, 420, 420, 440, t)
    bacon(ctx, 1500, 420, 440, t)
    pila(ctx, W / 2, 820, 8, t, spring((t - 0.6) / 0.5))
    retol(ctx, "Induction", W / 2, 180, t - 0.4, 56)
    retol(ctx, "Which one?", W / 2, 330, t - 2.4, 50, ORANGE)


def dues(ctx, t, d):  # Bacon: «La primera salta… La segona hi puja a poc a poc…»
    bacon(ctx, 1560, 520, 620, t, PB(ara()))
    bx, by = 380, 880
    pila(ctx, bx, by, 6, t)
    # via ràpida: un salt
    if t > 0.5:
        p = ease((t - 0.5) / 0.8)
        ctx.move_to(bx + 60, by - 120)
        ctx.curve_to(bx + 200, by - 700 * p, bx + 500, by - 760 * p, bx + 120 + 560 * p, by - 640 * p)
        ctx.set_source_rgb(*ORANGE); ctx.set_line_width(9); ctx.set_dash([18, 12]); ctx.stroke(); ctx.set_dash([])
    # via lenta: graons
    n = int(clamp((t - 4.0) / 4.0) * 8)
    for i in range(n):
        ctx.rectangle(bx + 160 + 70 * i, by - 120 - 70 * i, 70, 12); ctx.set_source_rgb(*BLUE); ctx.fill()
    targeta(ctx, 720, 160, 520, 110, ["Most general axioms"], spring((t - 1.0) / 0.4), mida=38)
    retol(ctx, "Bacon's scheme", 720, 1010, t - 0.3, 38, SEPIA)


def noms(ctx, t, d):  # «Bacon anomena la primera anticipació de la natura, precipitada. La segona…»
    bx, by = 380, 880
    pila(ctx, bx, by, 6, t)
    ctx.move_to(bx + 60, by - 120); ctx.curve_to(bx + 200, by - 700, bx + 500, by - 760, bx + 680, by - 640)
    ctx.set_source_rgb(*ORANGE); ctx.set_line_width(9); ctx.set_dash([18, 12]); ctx.stroke(); ctx.set_dash([])
    for i in range(8):
        ctx.rectangle(bx + 160 + 70 * i, by - 120 - 70 * i, 70, 12); ctx.set_source_rgb(*BLUE); ctx.fill()
    retol(ctx, "Anticipation of nature", 1350, 380, t - 0.5, 50, ORANGE)
    retol(ctx, "Interpretation of nature", 1350, 620, t - 3.0, 50, BLUE)


def animals(ctx, t, d):  # «Bacon admet que Aristòtil observava, als tractats d'animals…»
    arxiu(ctx, "I25.jpg", t / d, (0.0, 0.0, 1.0, 1.0), (0.15, 0.05, 0.85, 0.45), marc=(260, 100, 620, 880))
    arxiu(ctx, "I70.jpg", 0, (0.05, 0.05, 0.95, 0.95), (0.05, 0.05, 0.95, 0.95), marc=(1060, 200, 600, 760))
    retol(ctx, "Treatises on animals", 570, 1010, t - 0.5, 40)
    retol(ctx, "Bees", 1360, 1010, t - 3.5, 40, ORANGE)


def abelles(ctx, t, d):  # Aristòtil: «Si mai s'entenen, caldrà donar més crèdit a l'observació…»
    aristotil(ctx, 640, 540, 820, t, PA(ara()))
    arxiu(ctx, "I70.jpg", 0, (0.05, 0.05, 0.95, 0.95), (0.05, 0.05, 0.95, 0.95), marc=(1240, 260, 460, 580))
    retol(ctx, "Observation first", 1470, 930, t - 2.0, 44, ORANGE)


def ordre(ctx, t, d):  # «El problema, per a Bacon, és l'ordre: primer la conclusió, després l'experiència…»
    parells(ctx, t, h=560, y=480)
    targeta(ctx, 760, 920, 420, 110, [("1. Conclusion", ORANGE)], spring((t - 1.6) / 0.4), mida=40)
    targeta(ctx, 1220, 920, 420, 110, [("2. Experience", ORANGE)], spring((t - 2.6) / 0.4), mida=40)
    retol(ctx, "According to Bacon", W / 2, 110, t - 0.3, 40, BLUE)


def captiu(ctx, t, d):  # Bacon: «La passeja com un captiu en una processó.»
    arxiu(ctx, "I65.jpg", t / d, (0.0, 0.0, 1.0, 0.92), (0.10, 0.10, 0.70, 0.70), marc=(120, 140, 1060, 800))
    bacon(ctx, 1560, 540, 680, t, PB(ara()))
    retol(ctx, "A triumph with captives (16th c.)", 650, 1010, t - 0.5, 32, SEPIA)


ANCORES = [("", eines), ("Tots dos diuen", vies), ("La primera salta", dues), ("Bacon anomena", noms),
           ("Bacon admet", animals), ("Si mai", abelles), ("El problema", ordre), ("La passeja", captiu)]

if __name__ == "__main__":
    executa(5, ANCORES, "b05")
