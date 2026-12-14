"""Bloc 2. Qui era Francis Bacon."""
import math, sys
from comu import *
from dibuix import *
from titella import bacon

I1 = "I1-frontispici-Huntington.jpg"
I2 = "I2-bacon-bannerman-1784.jpg"
SENCER = (0.0, 0.0, 1.0, 1.0)


def terra(ctx, y=960):
    ctx.move_to(0, y); ctx.line_to(W, y); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()


def nom(ctx, t, d):  # «L'autor es deia Francis Bacon.»
    terra(ctx)
    bacon(ctx, W * 0.5, 520, 1.0, t, 0.0, (t - 0.05) / 0.8)
    retol(ctx, "Francis Bacon", 470, 300, t - 0.7, 60)
    retol(ctx, "1561–1626", 470, 400, t - 1.0, 44, ORANGE)


def flascons(ctx, x, y, s, color):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-30, -120); ctx.line_to(-30, -40); ctx.line_to(-100, 90); ctx.curve_to(-110, 120, -90, 130, -70, 130)
    ctx.line_to(70, 130); ctx.curve_to(90, 130, 110, 120, 100, 90); ctx.line_to(30, -40); ctx.line_to(30, -120)
    ctx.close_path(); stroke_fill(ctx, CREAM, INK, 7)
    ctx.move_to(-78, 50); ctx.line_to(78, 50); ctx.line_to(100, 90); ctx.curve_to(110, 120, 90, 130, 70, 130)
    ctx.line_to(-70, 130); ctx.curve_to(-90, 130, -110, 120, -100, 90); ctx.close_path(); stroke_fill(ctx, color, INK, 7)
    ctx.restore()


def no_laboratori(ctx, t, d):  # «No era un científic de laboratori.»
    for i, (x, c) in enumerate(((760, BLUE), (1000, ORANGE), (1200, SEA))):
        flascons(ctx, x, 560, 1.1 * spring((t - 0.1 * i) / 0.5), c)
    p = ease((t - 0.9) / 0.5)
    if p > 0:  # creu
        ctx.set_source_rgb(*ORANGE); ctx.set_line_width(34); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(620, 300); ctx.line_to(620 + 700 * p, 300 + 520 * p); ctx.stroke()
        if p >= 1:
            q = ease((t - 1.4) / 0.4)
            ctx.move_to(1320, 300); ctx.line_to(1320 - 700 * q, 300 + 520 * q); ctx.stroke()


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
    balanca(ctx, W / 2 - 900 * p, 560, 1.0, 0.1 * math.sin(t * 3))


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
    llibres_pila(ctx, W / 2, 860, 1.25, t)


SCIENCES = ["Astronomy", "Medicine", "Optics", "Mechanics", "Chemistry", "Natural history"]


def renovar(ctx, t, d):  # «Feia anys que somiava un projecte immens: renovar totes les ciències.»
    for i, s in enumerate(SCIENCES):
        x, y = 400 + (i % 3) * 560, 340 + (i // 3) * 400
        k = spring((t - 0.2 * i) / 0.45)
        if k > 0:
            ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.rotate(0.03 * math.sin(i * 3 + t))
            llibre_tancat(ctx, 0, 0, 0.95, s)
            ctx.restore()
    if t > 2.4:  # tots giren alhora: «renovar»
        pass


def llibre_tancat(ctx, x, y, s, titol):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-210 + 12, -150 + 14, 420, 300); ctx.set_source_rgba(*INK, 0.2); ctx.fill()
    ctx.rectangle(-210, -150, 420, 300); stroke_fill(ctx, CREAM, INK, 8)
    ctx.rectangle(-210, -150, 46, 300); stroke_fill(ctx, BLUE, INK, 8)
    text(ctx, titol, 25, 16, 44 if len(titol) > 10 else 52, INK)
    ctx.restore()


def instauracio(ctx, t, d):  # «Li va posar un nom solemne: la Gran Instauració.»
    arxiu(ctx, I1, t / d, (0.15, 0.12, 0.85, 0.45), (0.25, 0.26, 0.75, 0.42))
    retol(ctx, "The Great Instauration", W / 2, 930, t - 0.8, 64)


def pla(ctx, t, d):  # «El llibre del vaixell, la Instauratio magna, en presentava el pla»
    marc = (W / 2 - 345, 30, 690, 1020)
    arxiu(ctx, I1, 0, SENCER, SENCER, marc=marc)
    x0, y0 = punt_arxiu(I1, SENCER, marc, 0.28, 0.42); x1, y1 = punt_arxiu(I1, SENCER, marc, 0.70, 0.74)
    encercla(ctx, x0, y0, x1, y1, (t - 0.4) / 0.7)


def novum(ctx, t, d):  # «i contenia la part més important: el Novum Organum.»
    k = spring(t / 0.5)
    ctx.save(); ctx.translate(W / 2, 560); ctx.scale(k + 0.001, k + 0.001)
    ctx.move_to(-590, -345); ctx.line_to(0, -305); ctx.line_to(590, -345); ctx.line_to(590, 345); ctx.line_to(0, 385)
    ctx.line_to(-590, 345); ctx.close_path(); stroke_fill(ctx, BLUE, INK, 8)                # coberta blava (Novum Organum)
    ctx.move_to(-560, -320); ctx.line_to(0, -280); ctx.line_to(560, -320); ctx.line_to(560, 320); ctx.line_to(0, 360)
    ctx.line_to(-560, 320); ctx.close_path(); stroke_fill(ctx, CREAM, INK, 8)
    ctx.move_to(0, -280); ctx.line_to(0, 360); ctx.set_line_width(6); ctx.stroke()
    ctx.set_source_rgb(*SEPIA); ctx.set_line_width(5)
    for j in range(9):
        ctx.move_to(-480, -200 + j * 55); ctx.line_to(-80, -195 + j * 55); ctx.stroke()
    text(ctx, "NOVUM", 280, -40, 78, BLUE); text(ctx, "ORGANUM", 280, 50, 78, BLUE)
    ctx.restore()
    encercla(ctx, W / 2 + 70, 400, W / 2 + 490, 640, (t - 1.0) / 0.6)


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
    for i in range(3):
        k = spring((t - 0.2 * i) / 0.45)
        if k <= 0:
            continue
        x = 700 + 260 * i
        ctx.save(); ctx.translate(x, 600); ctx.scale(k, k)
        ctx.move_to(-110, 120); ctx.curve_to(-160, 0, -90, -80, -40, -100); ctx.line_to(40, -100)
        ctx.curve_to(90, -80, 160, 0, 110, 120); ctx.close_path(); stroke_fill(ctx, (0.80, 0.66, 0.40), INK, 7)
        ctx.move_to(-45, -100); ctx.line_to(-60, -140); ctx.line_to(60, -140); ctx.line_to(45, -100)
        ctx.set_line_width(7); ctx.stroke()
        ctx.restore()
    retol(ctx, "Bribery", W / 2, 230, t - 0.9, 64, ORANGE)


def confessa(ctx, t, d):  # «Bacon va confessar»
    terra(ctx)
    bacon(ctx, W * 0.5, 520, 1.0, t * 0.5, 0.0, 1.0, inclina=0.18 * ease(t / 0.8))


def torre(ctx, t, d):  # «i va passar un temps breu tancat a la Torre de Londres.»
    k = ease(t / 0.8)
    ctx.save(); ctx.translate(W / 2, 960)
    ctx.rectangle(-620, -440 * k, 1240, 440 * k); stroke_fill(ctx, (0.86, 0.82, 0.72), INK, 8)
    for x in (-620, 380):  # torres de les cantonades
        ctx.rectangle(x, -640 * k, 240, 640 * k); stroke_fill(ctx, (0.80, 0.76, 0.66), INK, 8)
        ctx.move_to(x + 120, -640 * k); ctx.line_to(x + 120, -760 * k); ctx.set_line_width(6); ctx.stroke()
        ctx.move_to(x + 120, -760 * k); ctx.line_to(x + 190, -735 * k); ctx.line_to(x + 120, -710 * k); ctx.close_path()
        stroke_fill(ctx, BLUE, INK, 4)
    for x in range(-620, 620, 80):  # merlets
        ctx.rectangle(x, -470 * k, 44, 30 * k); stroke_fill(ctx, (0.86, 0.82, 0.72), INK, 6)
    ctx.restore()
    q = ease((t - 0.9) / 0.5)
    if q > 0:  # finestra amb reixes
        ctx.rectangle(W / 2 - 90, 620, 180, 220 * q); stroke_fill(ctx, INK, INK, 6)
        ctx.set_source_rgb(*SEPIA); ctx.set_line_width(10)
        for x in (-45, 0, 45):
            ctx.move_to(W / 2 + x, 620); ctx.line_to(W / 2 + x, 620 + 220 * q); ctx.stroke()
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
