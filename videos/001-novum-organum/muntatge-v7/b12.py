"""Bloc 12. Un llegat en disputa."""
from escenes import *


def frankfurt(ctx, t, d):  # «Al segle XX, els filòsofs de l'Escola de Frankfurt…»
    arxiu(ctx, "I50.jpg", t / d, (0.0, 0.0, 1.0, 1.0), (0.10, 0.10, 0.80, 0.85))
    retol(ctx, "20th century", W / 2, 150, t - 0.3, 56, ORANGE)
    retol(ctx, "Frankfurt School", W / 2, 320, t - 1.6, 50)
    retol(ctx, "Domination of nature", W / 2, 930, t - 4.0, 48, BLUE)


def pesic(ctx, t, d):  # «El 1999, a la revista Isis, Peter Pesic…» + Proteu
    t0 = ara() - t
    ap = temps.quan(12, "Bacon compara") - t0
    if t < ap:
        isis(ctx, 600, 540, "1999", spring(t / 0.5))
        retol(ctx, "Peter Pesic", 1300, 420, t - 1.4, 50)
        retol(ctx, "Not torture", 1300, 620, t - 3.0, 48, BLUE)
    else:
        arxiu(ctx, "I76.jpg", (t - ap) / 8, (0.10, 0.18, 0.90, 0.60), (0.20, 0.25, 0.80, 0.55), marc=(160, 140, 900, 760))
        retol(ctx, "Proteus (Alciato, 1566)", 610, 1000, t - ap - 0.5, 36, SEPIA)
        retol(ctx, "Matter", 1420, 380, t - ap - 1.0, 50, ORANGE)
        retol(ctx, "A mutual struggle (Pesic)", 1420, 700, t - (temps.quan(12, "Per a Pesic") - t0), 42, BLUE)


def merchant(ctx, t, d):  # «El 2006, Carolyn Merchant… El 2008… acceptar discrepar.»
    t0 = ara() - t
    a8 = temps.quan(12, "El 2008") - t0
    ab = temps.quan(12, "judicis de bruixes") - t0
    ad = temps.quan(12, "Sobre moltes") - t0
    if t < a8:
        isis(ctx, 600, 540, "2006", spring(t / 0.5))
        retol(ctx, "Carolyn Merchant", 1300, 420, t - 1.2, 50)
        retol(ctx, "“the torture of nature”: not Bacon's words", 1300, 620, t - 3.0, 34, GREY)
    elif t < ad:
        if t < ab - 1.0:
            isis(ctx, 600, 540, "2008", spring((t - a8) / 0.5))
            retol(ctx, "“Brashly concluded”", 1300, 500, t - a8 - 1.5, 44, ORANGE)
        else:
            arxiu(ctx, "I16.png", 0, (0.0, 0.0, 1.0, 1.0), (0.0, 0.0, 1.0, 1.0), marc=(700, 80, 520, 900))
            ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*INK, 0.25); ctx.fill()
            retol(ctx, "Interrogations, witch trials", W / 2, 1010, t - ab + 0.6, 42, ORANGE)
    else:
        ctx.move_to(W / 2, 120); ctx.line_to(W / 2, 980); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
        retol(ctx, "Pesic", 520, 300, t - ad, 50, BLUE)
        retol(ctx, "Merchant", 1400, 300, t - ad - 0.3, 50, ORANGE)
        retol(ctx, "Agree to disagree", W / 2, 860, t - ad - 2.0, 56)


ANCORES = [("", frankfurt), ("El 1999", pesic), ("El 2006", merchant)]

if __name__ == "__main__":
    executa(12, ANCORES, "b12")
