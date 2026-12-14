"""Bloc 2. Qui era Francis Bacon."""
import math, sys
from comu import *
from dibuix import *
from titella import bacon
from retalls import dibuixa

I1 = "I1-frontispici-Huntington.jpg"
I2 = "I2-bacon-bannerman-1784.jpg"
SENCER = (0.0, 0.0, 1.0, 1.0)


def terra(ctx, y=960):
    ctx.move_to(0, y); ctx.line_to(W, y); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()


def nom(ctx, t, d):  # «L'autor es deia Francis Bacon.»
    bacon(ctx, W * 0.62, 560, 1.15, t, 0.0, (t - 0.05) / 0.8)
    retol(ctx, "Francis Bacon", 470, 360, t - 0.7, 64)
    retol(ctx, "1561–1626", 470, 480, t - 1.0, 46, ORANGE)


def flascons(ctx, x, y, s, color):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-30, -120); ctx.line_to(-30, -40); ctx.line_to(-100, 90); ctx.curve_to(-110, 120, -90, 130, -70, 130)
    ctx.line_to(70, 130); ctx.curve_to(90, 130, 110, 120, 100, 90); ctx.line_to(30, -40); ctx.line_to(30, -120)
    ctx.close_path(); stroke_fill(ctx, CREAM, INK, 7)
    ctx.move_to(-78, 50); ctx.line_to(78, 50); ctx.line_to(100, 90); ctx.curve_to(110, 120, 90, 130, 70, 130)
    ctx.line_to(-70, 130); ctx.curve_to(-90, 130, -110, 120, -100, 90); ctx.close_path(); stroke_fill(ctx, color, INK, 7)
    ctx.restore()


def no_laboratori(ctx, t, d):  # «No era un científic de laboratori.»
    arxiu(ctx, "I15.jpg", t / d, (0.0, 0.0, 1.0, 0.92), (0.15, 0.10, 0.85, 0.80), marc=(260, 90, 1400, 900))
    p = ease((t - 0.9) / 0.4)
    if p > 0:  # creu
        ctx.set_source_rgb(*ORANGE); ctx.set_line_width(34); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(560, 240); ctx.line_to(560 + 800 * p, 240 + 600 * p); ctx.stroke()
        q = ease((t - 1.3) / 0.4)
        if q > 0:
            ctx.move_to(1360, 240); ctx.line_to(1360 - 800 * q, 240 + 600 * q); ctx.stroke()


def canceller(ctx, t, d):  # «Era advocat i polític, i el 1618 va arribar ... canceller del regne.»
    arxiu(ctx, I2, t / d, (0.15, 0.05, 0.85, 0.75), (0.25, 0.08, 0.75, 0.55), marc=(140, 80, 640, 900))
    retol(ctx, "Lawyer", 1250, 260, t - 0.6, 56)
    retol(ctx, "Politician", 1350, 420, t - 1.2, 56)
    retol(ctx, "Lord Chancellor, 1618", 1300, 650, t - 3.4, 60, ORANGE)


def balanca(ctx, x, y, s, inc):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, -200); ctx.line_to(0, 200); ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke()
    ctx.rectangle(-110, 190, 220, 30); stroke_fill(ctx, SEPIA, INK, 6)
    ctx.save(); ctx.rotate(inc)
    ctx.move_to(-230, -170); ctx.line_to(230, -170); ctx.set_line_width(12); ctx.stroke()
    for sx in (-1, 1):
        ctx.save(); ctx.translate(sx * 230, -170); ctx.rotate(-inc)
        ctx.move_to(0, 0); ctx.line_to(-70, 140); ctx.move_to(0, 0); ctx.line_to(70, 140)
        ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        ctx.move_to(-95, 140); ctx.curve_to(-80, 200, 80, 200, 95, 140); ctx.close_path(); stroke_fill(ctx, ORANGE, INK, 6)
        ctx.restore()
    ctx.restore(); ctx.restore()


def obsessio(ctx, t, d):  # «Però la seva gran obsessió no era la política.»
    p = ease((t - 0.5) / 0.8)
    dibuixa(ctx, "justicia", W / 2 - 1100 * p, 560, 820, t)
    retol(ctx, "Politics", W / 2 - 1100 * p, 120, 1, 50, SEPIA)


def llibres_pila(ctx, x, y, s, t, n=7):
    cols = (BLUE, ORANGE, SEPIA, CREAM, SEA, (0.52, 0.30, 0.18), BLUE)
    for i in range(n):
        k = spring((t - 0.12 * i) / 0.45)
        if k <= 0:
            continue
        ctx.save(); ctx.translate(x + 14 * math.sin(i * 2.1), y - i * 62 * s - (1 - k) * 300); ctx.scale(s, s)
        ctx.rotate(0.04 * math.sin(i * 1.7))
        ctx.rectangle(-170 + (i % 3) * 12, -30, 340 - (i % 3) * 24, 58); stroke_fill(ctx, cols[i % len(cols)], INK, 6)
        ctx.restore()


def coneixement(ctx, t, d):  # «Era el coneixement.»
    arxiu(ctx, "I54.jpg", t / d, (0.05, 0.05, 0.95, 0.95), (0.30, 0.35, 0.95, 0.90), marc=(360, 60, 1200, 960))
    retol(ctx, "Knowledge", W / 2, 1000, t - 0.5, 60, BLUE)


SCIENCES = ["Astronomy", "Medicine", "Optics", "Mechanics", "Chemistry", "Natural history"]


LAMINES = [("I14.jpg", (0.05, 0.15, 0.95, 0.95), "Alchemy"), ("I41.jpg", (0.1, 0.05, 0.9, 0.95), "Astronomy"),
           ("I46.png", (0.0, 0.0, 1.0, 1.0), "Medicine"), ("I25.jpg", (0.25, 0.05, 0.85, 0.40), "Natural history"),
           ("I40.jpg", (0.1, 0.0, 0.9, 1.0), "Optics"), ("I62.jpg", (0.0, 0.0, 1.0, 1.0), "Mechanics")]


def renovar(ctx, t, d):  # «Feia anys que somiava un projecte immens: renovar totes les ciències.»
    for i, (nom, caixa, s) in enumerate(LAMINES):
        k = spring((t - 0.25 * i) / 0.45)
        if k <= 0:
            continue
        x, y = 360 + (i % 3) * 600, 300 + (i // 3) * 430
        w, h = 480 * k, 340 * k
        ctx.save(); ctx.translate(x, y); ctx.rotate(0.04 * math.sin(i * 3)); ctx.translate(-x, -y)
        arxiu(ctx, nom, 0, caixa, caixa, marc=(x - w / 2, y - h / 2, w, h))
        ctx.restore()
        text(ctx, s, x, y + 230, 42 * k)





def instauracio(ctx, t, d):  # «Li va posar un nom solemne: la Gran Instauració.»
    arxiu(ctx, I1, t / d, (0.15, 0.12, 0.85, 0.45), (0.25, 0.26, 0.75, 0.42))
    retol(ctx, "The Great Instauration", W / 2, 930, t - 0.8, 64)


def pla(ctx, t, d):  # «El llibre del vaixell, la Instauratio magna, en presentava el pla»
    marc = (W / 2 - 345, 30, 690, 1020)
    arxiu(ctx, I1, 0, SENCER, SENCER, marc=marc)
    x0, y0 = punt_arxiu(I1, SENCER, marc, 0.28, 0.42); x1, y1 = punt_arxiu(I1, SENCER, marc, 0.70, 0.74)
    encercla(ctx, x0, y0, x1, y1, (t - 0.4) / 0.7)


def novum(ctx, t, d):  # «i contenia la part més important: el Novum Organum.»
    llibre(ctx, W / 2 - 300, 540, 1.6 * spring(t / 0.5) + 0.001)
    retol(ctx, "Novum Organum", 1380, 440, t - 0.8, 70, BLUE)
    retol(ctx, "Part 2", 1380, 590, t - 1.4, 48, ORANGE)


def caiguda(ctx, t, d):  # «Un any després, el 1621, la seva carrera política es va enfonsar.»
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(260, 900); ctx.line_to(1660, 900); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    for x, a in ((560, "1618"), (1360, "1621")):
        ctx.move_to(x, 885); ctx.line_to(x, 915); ctx.stroke(); text(ctx, a, x, 980, 50)
    p = ease(t / 1.2); q = ease((t - 1.0) / 0.6)
    ctx.move_to(360, 760); ctx.line_to(360 + 200 * p, 760 - 420 * p)
    if p >= 1:
        ctx.line_to(560 + 800 * q, 340 + 0 * q)
        if q >= 1:
            ctx.line_to(1360 + 120 * ease((t - 1.6) / 0.4), 340 + 480 * ease((t - 1.6) / 0.4))
    ctx.set_source_rgb(*ORANGE); ctx.set_line_width(18); ctx.stroke()


def suborns(ctx, t, d):  # «El Parlament el va acusar d'acceptar suborns.»
    arxiu(ctx, "I19.jpg", t / d, (0.2, 0.2, 0.8, 0.8), (0.3, 0.3, 0.7, 0.7))
    retol(ctx, "Bribery", W / 2, 160, t - 0.9, 70, ORANGE)


def confessa(ctx, t, d):  # «Bacon va confessar»
    bacon(ctx, W * 0.5, 560, 1.15, t * 0.5, 0.0, 1.0, inclina=0.12 * ease(t / 0.8))


def torre(ctx, t, d):  # «i va passar un temps breu tancat a la Torre de Londres.»
    arxiu(ctx, "I18.jpg", t / d, (0.05, 0.10, 0.95, 0.80), (0.20, 0.15, 0.80, 0.65))
    retol(ctx, "Tower of London, 1621", W / 2, 150, t - 0.7, 58)


PLANS = [(0.0, nom), (2.6, no_laboratori), (4.7, canceller), (10.9, obsessio), (12.6, coneixement), (15.6, renovar),
         (22.4, instauracio), (24.1, pla), (28.8, novum), (32.2, caiguda), (34.3, suborns), (36.9, confessa),
         (39.2, torre)]
DURADA = 50.2
BLOC = Bloc(DURADA, PLANS)

if __name__ == "__main__":
    if sys.argv[1] == "fotos":
        BLOC.fotos(sys.argv[2:], "/tmp/b2")
    else:
        BLOC.render(sys.argv[2])
