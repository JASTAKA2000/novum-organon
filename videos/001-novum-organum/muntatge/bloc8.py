"""Bloc 8. Una mort experimental (la història de la gallina i la neu, i per què és dubtosa)."""
import math, sys
from comu import *
from dibuix import *
from titella import bacon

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
    ctx.move_to(200, 760); ctx.curve_to(600, 700, 1200, 820, 1720, 740); ctx.set_source_rgb(*SEA); ctx.set_line_width(40)
    ctx.stroke()                                                                   # el Tàmesi
    for i in range(14):  # Londres
        x = 520 + i * 60; h = 60 + 40 * ((i * 5) % 3)
        ctx.rectangle(x, 700 - h, 46, h); stroke_fill(ctx, CREAM, INK, 5)
    ctx.move_to(950, 600); ctx.line_to(950, 480); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    retol(ctx, "London", 900, 850, t - 0.3, 50)
    k = spring((t - 1.6) / 0.5)
    if k > 0:  # marca a Highgate, al nord
        ctx.save(); ctx.translate(980, 250); ctx.scale(k, k)
        ctx.move_to(0, 80); ctx.curve_to(-70, 0, -60, -80, 0, -80); ctx.curve_to(60, -80, 70, 0, 0, 80); ctx.close_path()
        stroke_fill(ctx, ORANGE, INK, 7); ctx.arc(0, -25, 22, 0, 2 * math.pi); stroke_fill(ctx, CREAM, INK, 5)
        ctx.restore()
        fletxa = ease((t - 2.0) / 0.6)
        ctx.set_dash([16, 12]); ctx.move_to(960, 470); ctx.line_to(970, 470 - 130 * fletxa)
        ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke(); ctx.set_dash([])
    retol(ctx, "Highgate", 1280, 240, t - 2.2, 54, ORANGE)
    retol(ctx, "9 April 1626", 1280, 380, t - 0.9, 50)


def carruatge(ctx, x, y, s, t, mou=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-180, -200, 300, 170); stroke_fill(ctx, (0.30, 0.20, 0.14), INK, 7)
    ctx.rectangle(-140, -170, 90, 80); stroke_fill(ctx, (0.96, 0.92, 0.70), INK, 5)
    ctx.move_to(-200, -200); ctx.curve_to(-150, -250, 90, -250, 140, -200); ctx.close_path(); stroke_fill(ctx, (0.30, 0.20, 0.14), INK, 7)
    for wx in (-120, 70):
        ctx.save(); ctx.translate(wx, 0); ctx.rotate(t * 3 if mou else 0)
        ctx.arc(0, 0, 55, 0, 2 * math.pi); stroke_fill(ctx, (0.52, 0.30, 0.18), INK, 7)
        for a in range(4):
            ctx.move_to(0, 0); ctx.line_to(55 * math.cos(a * math.pi / 4), 55 * math.sin(a * math.pi / 4))
            ctx.move_to(0, 0); ctx.line_to(-55 * math.cos(a * math.pi / 4), -55 * math.sin(a * math.pi / 4))
        ctx.set_line_width(5); ctx.stroke(); ctx.restore()
    ctx.move_to(120, -80); ctx.line_to(330, -80); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    # cavall esquemàtic
    ctx.save(); ctx.translate(420, -100)
    ctx.move_to(-110, 0); ctx.curve_to(-110, -70, 80, -70, 90, 0); ctx.curve_to(80, 40, -100, 40, -110, 0); ctx.close_path()
    stroke_fill(ctx, (0.60, 0.42, 0.28), INK, 7)
    ctx.move_to(60, -30); ctx.line_to(130, -130); ctx.line_to(170, -110); ctx.line_to(110, -10); ctx.close_path()
    stroke_fill(ctx, (0.60, 0.42, 0.28), INK, 7)
    for lx in (-80, -40, 30, 70):
        ph = math.sin(t * 8 + lx) * 20 if mou else 0
        ctx.move_to(lx, 25); ctx.line_to(lx + ph, 110); ctx.set_line_width(12); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.restore()
    ctx.restore()


def paisatge_neu(ctx):
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgb(0.86, 0.88, 0.92); ctx.fill()
    ctx.move_to(0, 760); ctx.curve_to(500, 700, 1300, 800, W, 730); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path()
    stroke_fill(ctx, NEU, INK, 6)


def historia(ctx, t, d):  # «I sobre la seva mort hi ha una història famosa. Segons aquesta història, un dia de neu...»
    paisatge_neu(ctx)
    carruatge(ctx, -300 + 140 * t, 880, 0.9, t, t < 8.5)
    flocs(ctx, t)
    retol(ctx, "A famous story", 400, 140, t - 0.2, 50, ORANGE)
    retol(ctx, "Reconstruction", 1640, 140, t - 0.6, 38, SEPIA)
    if t > 8.9:  # «la neu podria conservar la carn, com fa la sal?»
        k = spring((t - 8.9) / 0.5)
        ctx.save(); ctx.translate(1300, 400); ctx.scale(k, k)
        ctx.move_to(-260, -120); ctx.curve_to(-260, -200, 260, -200, 260, -120); ctx.line_to(260, 80)
        ctx.curve_to(260, 140, -260, 140, -260, 80); ctx.close_path(); stroke_fill(ctx, CREAM, INK, 7)
        for r in (20, 12):
            ctx.arc(-200 - r * 3, 170 + r * 2, r, 0, 2 * math.pi); stroke_fill(ctx, CREAM, INK, 5)
        text(ctx, "Snow", -110, -20, 54, BLUE); text(ctx, "= Salt ?", 70, -20, 54, INK)
        text(ctx, "for meat", 0, 70, 46, SEPIA)
        ctx.restore()


def gallina(ctx, x, y, s, t, neu=0.0):
    if s <= 0.001:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(0.05 * math.sin(t * 4))
    ctx.move_to(-120, 0); ctx.curve_to(-140, -90, 40, -110, 90, -60); ctx.curve_to(130, -100, 150, -140, 140, -170)
    ctx.curve_to(170, -170, 190, -140, 170, -110); ctx.curve_to(170, -40, 130, 60, 20, 70); ctx.curve_to(-70, 70, -110, 40, -120, 0)
    ctx.close_path(); stroke_fill(ctx, CREAM, INK, 7)
    ctx.move_to(-120, -10); ctx.line_to(-180, -70); ctx.line_to(-170, 10); ctx.close_path(); stroke_fill(ctx, CREAM, INK, 6)
    ctx.move_to(150, -165); ctx.line_to(165, -200); ctx.line_to(178, -165); ctx.close_path(); stroke_fill(ctx, (0.85, 0.2, 0.15), INK, 4)
    ctx.move_to(175, -140); ctx.line_to(210, -132); ctx.line_to(175, -122); ctx.close_path(); stroke_fill(ctx, ORANGE, INK, 4)
    ctx.arc(160, -145, 6, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    if neu > 0:
        for i in range(int(8 * neu)):
            ctx.arc(-60 + 20 * i, -10 + 15 * math.sin(i), 22, 0, 2 * math.pi); stroke_fill(ctx, NEU, INK, 4)
    ctx.restore()


def farcir(ctx, t, d):  # «Va fer aturar el carruatge, va comprar una gallina i va ajudar a farcir-la de neu.»
    paisatge_neu(ctx)
    carruatge(ctx, 400, 880, 0.75, t, False)
    gallina(ctx, 1300, 760, 1.2 * spring((t - 1.4) / 0.5), t, ease((t - 3.0) / 1.5))
    flocs(ctx, t, 50, 40)
    retol(ctx, "Reconstruction", 1640, 140, 1, 38, SEPIA)


def refredat(ctx, t, d):  # «Es va refredar tant que va emmalaltir i ja no es va recuperar.»
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgb(0.84, 0.88, 0.95); ctx.fill()
    ctx.move_to(0, 960); ctx.line_to(W, 960); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    tremola = 6 * math.sin(t * 40) * (1 - ease((t - 2.5) / 1.5))
    bacon(ctx, W / 2 + tremola, 520, 1.0, t * 0.4, 0.0, 1.0, inclina=0.15 * ease((t - 2.0) / 1.5))
    flocs(ctx, t, 40, 50, 5)
    retol(ctx, "Reconstruction", 1640, 140, 1, 38, SEPIA)


def perfecta(ctx, t, d):  # «És una història perfecta. Potser massa perfecta.»
    llibre(ctx, W / 2, 540, 1.0, "A PERFECT", "STORY", "")
    k = spring((t - 2.3) / 0.4)
    if k > 0:
        ctx.save(); ctx.translate(W / 2 + 260, 380); ctx.scale(k, k); ctx.rotate(0.25)
        ctx.arc(0, 0, 150, 0, 2 * math.pi); ctx.set_source_rgb(*ORANGE); ctx.set_line_width(14); ctx.stroke()
        text(ctx, "TOO", 0, -10, 64, ORANGE); text(ctx, "PERFECT?", 0, 60, 46, ORANGE)
        ctx.restore()


def targeta(ctx, x, y, nom, sub, k, c=BLUE):
    if k <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.rotate(-0.02)
    ctx.rectangle(-230 + 10, -150 + 14, 460, 300); ctx.set_source_rgba(*INK, 0.25); ctx.fill()
    ctx.rectangle(-230, -150, 460, 300); stroke_fill(ctx, CREAM, INK, 7)
    ctx.arc(0, -55, 55, 0, 2 * math.pi); stroke_fill(ctx, c, INK, 6)       # silueta sense cara: no hi ha retrat
    text(ctx, nom, 0, 60, 50); text(ctx, sub, 0, 115, 34, SEPIA)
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
    paisatge_neu(ctx)
    bacon(ctx, 760, 500, 0.95, t, 0.3 + 0.3 * math.sin(t * 1.5), 1.0)
    gallina(ctx, 1260, 820, 0.9, t, 1.0)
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
