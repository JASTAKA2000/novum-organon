"""Bloc 11. Una mort, i un sant patró."""
from escenes import *

PC = temps.parla(11, "abraham-cowley")
PU = temps.parla(11, "john-aubrey")


def aubrey(ctx, x, y, t, obre=0.0, k=1.0):
    """Aubrey no té retrat fiable: targeta amb el nom i una ploma que escriu quan parla."""
    targeta(ctx, x, y, 520, 300, [("John Aubrey", INK), ("biographer", GREY)], k, mida=50)
    if k > 0.5:
        a = 0.25 * obre
        ctx.save(); ctx.translate(x + 330, y + 120); ctx.rotate(-0.7 + a)
        ctx.move_to(0, 0); ctx.line_to(0, -220); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        ctx.move_to(0, -220); ctx.curve_to(40, -160, 40, -60, 0, -10); ctx.curve_to(-30, -80, -30, -170, 0, -220)
        stroke_fill(ctx, CREAM, INK, 4, volum=False)
        ctx.restore()


def mort(ctx, t, d):  # «Bacon mor el 1626. Segons el biògraf John Aubrey, que ho va sentir de Thomas Hobbes…»
    arxiu(ctx, "I55.jpg", t / d, (0.0, 0.0, 0.40, 1.0), (0.25, 0.0, 0.65, 1.0))
    retol(ctx, "1626", 1700, 160, t - 0.4, 60, ORANGE)
    if t > 2.0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, 0.85 * fosa_in(t, 2.0)); ctx.fill()
        aubrey(ctx, 600, 520, t, 0, spring((t - 2.2) / 0.5))
        dibuixa(ctx, "hobbes", 1380, 520, 640, t, (t - 4.0) / 0.5)
        retol(ctx, "Thomas Hobbes", 1380, 920, t - 4.6, 44)


def gallina(ctx, t, d):  # «…va morir per provar un experiment: farcir una gallina de neu…»
    arxiu(ctx, "I59.jpg", t / d, (0.0, 0.0, 1.0, 1.0), (0.20, 0.15, 0.80, 0.80))
    arxiu(ctx, "I56.jpg", 0, (0.05, 0.25, 0.95, 0.90), (0.05, 0.25, 0.95, 0.90), marc=(1260, 560, 520, 380))
    dibuixa(ctx, "gallina", 620, 640, 460, t, t / 0.5)
    retol(ctx, "Reconstruction", 1640, 120, t - 0.3, 40, SEPIA)
    if t > 4.5:
        k = spring((t - 4.5) / 0.4)
        ctx.save(); ctx.translate(900, 300); ctx.scale(k, k); text(ctx, "?", 0, 100, 300, ORANGE, contorn=CREAM); ctx.restore()
        retol(ctx, "One second-hand source", 900, 960, t - 5.0, 44, ORANGE)


def societat(ctx, t, d):  # «El 1660 es funda la Royal Society… El 1667, Thomas Sprat… sant patró…»
    t0 = ara() - t
    a67 = temps.quan(11, "El 1667") - t0
    ap = temps.quan(11, "sant patró") - t0
    p = ease((t - ap) / 2.0)
    c0, c1 = (0.0, 0.0, 1.0, 1.0), (0.10, 0.25, 0.45, 0.75)
    arxiu(ctx, "I7.jpg", p, c0, c1, marc=(560, 60, 800, 960))
    retol(ctx, "1660", 300, 200, t - 0.3, 56, ORANGE)
    retol(ctx, "1667", 300, 360, t - a67, 56, ORANGE)
    retol(ctx, "Sprat's History", 300, 520, t - a67 - 0.8, 42)
    retol(ctx, "To attract patrons (Fara)", 1640, 700, t - a67 - 4.0, 38, BLUE)
    retol(ctx, "Patron saint", 1640, 860, t - ap, 46, ORANGE)


def cowley(ctx, t, d):  # «El llibre s'obre amb una oda del poeta Abraham Cowley…» + cita
    dibuixa(ctx, "cowley", 560, 540, 820, t, t / 0.5, balanceig=0.01, obertura=PC(ara()))
    retol(ctx, "Abraham Cowley", 560, 1010, t - 0.6, 44)
    tc = temps.quan(11, "Bacon, com Moisès") - (ara() - t)
    if t > tc:
        arxiu(ctx, "I75.jpg", (t - tc) / 6, (0.0, 0.0, 1.0, 1.0), (0.0, 0.0, 0.6, 1.0), marc=(1060, 200, 720, 560))
        retol(ctx, "Moses (Bible, 1670)", 1420, 860, t - tc - 0.5, 36, SEPIA)


def admiradors(ctx, t, d):  # «És el vaixell de la portada, ara explicat pels seus admiradors.»
    arxiu(ctx, I1, t / d, (0.15, 0.40, 0.85, 0.80), (0.20, 0.45, 0.80, 0.78))
    retol(ctx, "Bacon's story, retold by admirers", W / 2, 140, t - 0.3, 50, BLUE)


def harvey(ctx, t, d):  # «William Harvey, l'aristotèlic, havia estat el metge de Bacon…» + Aubrey
    arxiu(ctx, "I74.jpg", 0, (0.10, 0.10, 0.90, 0.85), (0.10, 0.10, 0.90, 0.85), marc=(200, 120, 600, 840))
    retol(ctx, "William Harvey", 500, 1010, t - 0.5, 44)
    retol(ctx, "Bacon's physician", 500, 160, t - 2.0, 40, ORANGE)
    ta = temps.quan(11, "Escriu filosofia") - (ara() - t)
    if t > ta - 1.5:
        aubrey(ctx, 1380, 540, t, PU(ara()), spring((t - ta + 1.5) / 0.4))


ANCORES = [("", mort), ("va morir per provar", gallina), ("El 1660", societat), ("El llibre s'obre", cowley),
           ("És el vaixell", admiradors), ("William Harvey", harvey)]

if __name__ == "__main__":
    executa(11, ANCORES, "b11")
