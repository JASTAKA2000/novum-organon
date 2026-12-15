"""Bloc 6. Experiència i experiment."""
from escenes import *

PB = temps.parla(6, "francis-bacon")


def partida(ctx, t, d):  # «Tots dos parlen d'experiència, però no volen dir el mateix…»
    ctx.move_to(W / 2, 80); ctx.line_to(W / 2, 1000); ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(6)
    ctx.set_dash([20, 14]); ctx.stroke(); ctx.set_dash([])
    aristotil(ctx, 480, 420, 520, t)
    bacon(ctx, 1440, 420, 520, t)
    retol(ctx, "Experience", W / 2, 100, t - 0.3, 56)
    if t > 3.0:
        arxiu(ctx, "I17.jpg", 0, (0.30, 0.25, 0.70, 0.60), (0.30, 0.25, 0.70, 0.60), marc=(230, 740, 500 * fosa_in(t, 3.0), 260))
        retol(ctx, "Always, or for the most part", 480, 1040, t - 3.6, 38, ORANGE)
        retol(ctx, "Received from books", 480, 700, t - 6.0, 36, ORANGE)


def vexacions(ctx, t, d):  # Bacon: «Els secrets de la natura es revelen més fàcilment sota les vexacions de l'art…»
    arxiu(ctx, "I15.jpg", t / d, (0.0, 0.0, 1.0, 0.92), (0.10, 0.10, 0.80, 0.80), marc=(120, 140, 1060, 800))
    bacon(ctx, 1560, 540, 680, t, PB(ara()))
    retol(ctx, "Nova Reperta, c. 1600", 650, 1010, t - 0.5, 32, SEPIA)


def informe(ctx, t, d):  # «L'art, aquí, és la intervenció humana. Unes dècades després… Boyle…»
    retol(ctx, "Art = human intervention", W / 2, 150, t - 0.2, 50, BLUE)
    t0 = ara() - t
    tb = temps.quan(6, "Unes dècades") - t0
    if t > tb:
        k = spring((t - tb) / 0.5)
        targeta(ctx, W / 2, 600, 820, 560, [("An experiment", INK), ("", INK), ("Place:", GREY), ("Date:", GREY), ("Witnesses:", GREY)],
                k, mida=50, gir=0.0)
        for i, (n, a) in enumerate((("a place", "lloc"), ("a day", "data"), ("named people", "sovint"))):
            if t > temps.quan(6, a) - t0:
                text(ctx, n, W / 2 + 140, 600 + 30 + i * 65 - 20 + 26, 44, BLUE)
        retol(ctx, "English experimentalists (Boyle)", W / 2, 960, t - tb - 0.8, 42, ORANGE)


def explicar(ctx, t, d):  # «Tampoc no coincideixen en què és explicar: Bacon rebutja les causes finals a la física…»
    ctx.move_to(W / 2, 80); ctx.line_to(W / 2, 1000); ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(6)
    ctx.set_dash([20, 14]); ctx.stroke(); ctx.set_dash([])
    retol(ctx, "Explanation", W / 2, 100, t - 0.2, 56)
    diana(ctx, 480, 420, 150, spring((t - 0.5) / 0.4), "llum")
    diana(ctx, 1440, 420, 150, spring((t - 1.5) / 0.4), "ratlla" if t > 2.5 else None)
    retol(ctx, "Purpose in physics", 480, 680, t - 1.0, 40, ORANGE)
    retol(ctx, "Not in physics", 1440, 680, t - 2.8, 40, BLUE)
    if t > 7.5:
        regles(ctx, W / 2, 870, t, (t - 7.5) / 0.6)


def lema(ctx, t, d):  # «Bacon reprèn un lema antic i hi afegeix una punta:» + cita
    targeta(ctx, 620, 420, 760, 260, [("Veritas filia temporis", INK), ("“Truth, daughter of time”", GREY)], spring(t / 0.5),
            mida=48, gir=-0.03)
    retol(ctx, "An old motto", 620, 640, t - 0.8, 42, SEPIA)
    bacon(ctx, 1480, 520, 660, t, PB(ara()))
    if t > 6.0:
        targeta(ctx, 620, 820, 760, 140, [("…not of authority", BLUE)], spring((t - 6.0) / 0.4), mida=48, gir=0.02)


ANCORES = [("", partida), ("Els secrets", vexacions), ("L'art, aquí", informe), ("Tampoc no coincideixen", explicar),
           ("Bacon reprèn", lema)]

if __name__ == "__main__":
    executa(6, ANCORES, "b06")
