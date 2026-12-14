"""Bloc 8. Una mort experimental (la història de la gallina i la neu, i per què és dubtosa)."""
import math, sys
from comu import *
from dibuix import *
from titella import bacon
from retalls import dibuixa

NEU = (0.97, 0.98, 1.0)


def flocs(ctx, t, n=70, vel=60, seed=3):
    import random
    r = random.Random(seed)
    for i in range(n):
        x0, y0, s = r.uniform(0, W), r.uniform(0, H), r.uniform(5, 12)
        x = (x0 + 25 * math.sin(t + i)) % W; y = (y0 + vel * t * (0.6 + s / 20)) % H
        ctx.arc(x, y, s, 0, 2 * math.pi); ctx.set_source_rgb(*NEU); ctx.fill_preserve()
        ctx.set_source_rgba(*INK, 0.6); ctx.set_line_width(2); ctx.stroke()


def highgate(ctx, t, d):  # «Francis Bacon va morir el 9 d'abril de 1626, a Highgate, al nord de Londres.»
    arxiu(ctx, "I55.jpg", t / d, (0.0, 0.0, 0.40, 1.0), (0.35, 0.0, 0.75, 1.0))
    p = ease((t - 1.6) / 0.6)
    if p > 0:  # Highgate queda al nord, fora de la vista
        ctx.set_dash([18, 12]); ctx.move_to(1300, 420); ctx.line_to(1300, 420 - 260 * p)
        ctx.set_source_rgb(*ORANGE); ctx.set_line_width(10); ctx.stroke(); ctx.set_dash([])
        if p >= 1:
            ctx.move_to(1260, 200); ctx.line_to(1300, 150); ctx.line_to(1340, 200); ctx.stroke()
    retol(ctx, "London, 1616 (Visscher)", 480, 980, t - 0.3, 36, SEPIA)
    retol(ctx, "Highgate (north)", 1300, 90, t - 2.2, 50, ORANGE)
    retol(ctx, "9 April 1626", 480, 160, t - 0.9, 56)





def paisatge_neu(ctx, t=0.0):
    arxiu(ctx, "I59.jpg", 0, (0.10, 0.05, 0.90, 0.95), (0.10, 0.05, 0.90, 0.95))


def historia(ctx, t, d):  # «I sobre la seva mort hi ha una història famosa. Segons aquesta història, un dia de neu...»
    arxiu(ctx, "I59.jpg", t / d, (0.0, 0.0, 1.0, 1.0), (0.25, 0.20, 0.85, 0.85))
    if t > 3.0:  # la carrossa
        k = ease((t - 3.0) / 1.0)
        arxiu(ctx, "I56.jpg", 0, (0.05, 0.25, 0.95, 0.90), (0.05, 0.25, 0.95, 0.90), marc=(1980 - 1000 * k, 560, 560, 400))
    flocs(ctx, t)
    retol(ctx, "A famous story", 400, 140, t - 0.2, 54, ORANGE)
    retol(ctx, "Reconstruction", 1640, 140, t - 0.6, 38, SEPIA)
    if t > 8.9:  # «la neu podria conservar la carn, com fa la sal?»
        k = spring((t - 8.9) / 0.5)
        ctx.save(); ctx.translate(560, 520); ctx.scale(k, k)
        ctx.move_to(-260, -120); ctx.curve_to(-260, -200, 260, -200, 260, -120); ctx.line_to(260, 80)
        ctx.curve_to(260, 140, -260, 140, -260, 80); ctx.close_path(); stroke_fill(ctx, CREAM, INK, 7)
        text(ctx, "Snow", -110, -20, 54, BLUE); text(ctx, "= Salt ?", 70, -20, 54, INK)
        text(ctx, "for meat", 0, 70, 46, SEPIA)
        ctx.restore()


def gallina(ctx, x, y, s, t, neu=0.0):
    if s <= 0.001:
        return
    dibuixa(ctx, "gallina", x, y, 420 * s, t)



def farcir(ctx, t, d):  # «Va fer aturar el carruatge, va comprar una gallina i va ajudar a farcir-la de neu.»
    paisatge_neu(ctx, t)
    gallina(ctx, W / 2, 600, 1.5 * spring((t - 0.6) / 0.5), t, ease((t - 2.0) / 1.5))
    flocs(ctx, t, 50, 40)
    retol(ctx, "Reconstruction", 1640, 140, 1, 38, SEPIA)


def refredat(ctx, t, d):  # «Es va refredar tant que va emmalaltir i ja no es va recuperar.»
    paisatge_neu(ctx, t)
    tremola = 6 * math.sin(t * 40) * (1 - ease((t - 2.5) / 1.5))
    bacon(ctx, W / 2 + tremola, 560, 1.1, t * 0.4, 0.0, 1.0, inclina=0.12 * ease((t - 2.0) / 1.5))
    flocs(ctx, t, 40, 50, 5)
    retol(ctx, "Reconstruction", 1640, 140, 1, 38, SEPIA)


def perfecta(ctx, t, d):  # «És una història perfecta. Potser massa perfecta.»
    paisatge_neu(ctx, t)
    gallina(ctx, 760, 600, 1.2, t, 1.0)
    k = spring((t - 2.3) / 0.4)
    if k > 0:
        ctx.save(); ctx.translate(1260, 420); ctx.scale(k, k); ctx.rotate(0.25)
        ctx.arc(0, 0, 170, 0, 2 * math.pi); ctx.set_source_rgba(*CREAM, 0.85); ctx.fill_preserve()
        ctx.set_source_rgb(*ORANGE); ctx.set_line_width(14); ctx.stroke()
        text(ctx, "TOO", 0, -10, 70, ORANGE); text(ctx, "PERFECT?", 0, 64, 50, ORANGE)
        ctx.restore()


def targeta(ctx, x, y, nom, sub, k, c=BLUE):
    """Targeta de persona: el retrat si n'hi ha un de fiable; si no, només el nom."""
    if k <= 0:
        return
    if nom.startswith("Thomas Hobbes") or nom == "Hobbes":
        dibuixa(ctx, "hobbes", x, y - 30, 420 * k, 0, balanceig=0)
        text(ctx, nom, x, y + 240, 50 * k, INK, contorn=CREAM)
        if sub:
            text(ctx, sub, x, y + 290, 34 * k, SEPIA)
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.rotate(-0.02)
    ctx.rectangle(-230, -150, 460, 300); stroke_fill(ctx, CREAM, INK, 7)
    text(ctx, nom, 0, 0, 56); text(ctx, sub, 0, 70, 36, SEPIA)
    ctx.restore()


def aubrey(ctx, t, d):  # «La va escriure John Aubrey ... Ell la va sentir de Thomas Hobbes, que havia treballat per a Bacon.»
    targeta(ctx, 1300, 540, "John Aubrey", "biographer", spring(t / 0.5), ORANGE)
    if t > 1.5:
        retol(ctx, "Brief Lives", 1300, 820, t - 1.6, 46, SEPIA)
    if t > 4.5:
        p = ease((t - 4.5) / 0.8)
        targeta(ctx, 560, 540, "Thomas Hobbes", "worked for Bacon", spring((t - 4.5) / 0.5), BLUE)
        ctx.move_to(800, 540); ctx.line_to(800 + 250 * p, 540); ctx.set_source_rgb(*INK); ctx.set_line_width(10)
        ctx.stroke()
        if p >= 1:
            ctx.move_to(1020, 510); ctx.line_to(1055, 540); ctx.line_to(1020, 570); ctx.stroke()
        retol(ctx, "told the story to", 925, 420, t - 5.2, 34, SEPIA)


def segona_ma(ctx, t, d):  # «És l'única font que parla de la gallina, i és de segona mà: alguns la donen per bona, d'altres en dubten.»
    targeta(ctx, 420, 420, "Hobbes", "", 0.7, BLUE)
    targeta(ctx, 960, 420, "Aubrey", "", 0.7, ORANGE)
    ctx.move_to(590, 420); ctx.line_to(780, 420); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    retol(ctx, "Only source", 1500, 300, t - 0.2, 50, ORANGE)
    retol(ctx, "Second-hand", 1500, 450, t - 1.6, 50)
    for i, (s, c) in enumerate((("Some believe it", BLUE), ("Others doubt it", ORANGE))):
        retol(ctx, s, 640 + 680 * i, 840, t - 4.6 - 2.0 * i, 48, c)


def recordar(ctx, t, d):  # «Però fixa't en una cosa: ... la gent va voler recordar Bacon així. Fent un experiment fins al final.»
    paisatge_neu(ctx, t)
    bacon(ctx, 700, 540, 1.0, t, 0.0, 1.0)
    gallina(ctx, 1300, 760, 0.9, t, 1.0)
    flocs(ctx, t, 40, 35, 9)
    retol(ctx, "Experimenting to the end", 1380, 300, t - 2.8, 54, BLUE)
    retol(ctx, "Reconstruction", 1640, 980, 1, 36, SEPIA)


PLANS = [(0.0, highgate), (6.2, historia), (18.7, farcir), (23.7, refredat), (28.0, perfecta), (32.6, aubrey),
         (43.2, segona_ma), (51.7, recordar)]
DURADA = 61.4
BLOC = Bloc(DURADA, PLANS)

if __name__ == "__main__":
    if sys.argv[1] == "fotos":
        BLOC.fotos(sys.argv[2:], "/tmp/b8")
    else:
        BLOC.render(sys.argv[2])
