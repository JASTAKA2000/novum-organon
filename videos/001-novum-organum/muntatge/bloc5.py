"""Bloc 5. El nou instrument: anar a buscar els casos (cignes, taules de la calor, descartar)."""
import math, sys
from comu import *
from dibuix import *


def cercle(ctx, x, y, r, c, txt=None, mida=44):
    if r <= 0.5:
        return
    ctx.arc(x, y, r, 0, 2 * math.pi); stroke_fill(ctx, c, INK, 7)
    if txt:
        text(ctx, txt, x, y + mida * 0.35, mida)


def fletxa(ctx, x0, y0, x1, y1, p, c=INK, g=10):
    if p <= 0:
        return
    x, y = x0 + (x1 - x0) * p, y0 + (y1 - y0) * p
    ctx.move_to(x0, y0); ctx.line_to(x, y); ctx.set_source_rgb(*c); ctx.set_line_width(g)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    if p >= 0.98:
        a = math.atan2(y1 - y0, x1 - x0)
        ctx.move_to(x1 - 40 * math.cos(a - 0.5), y1 - 40 * math.sin(a - 0.5)); ctx.line_to(x1, y1)
        ctx.line_to(x1 - 40 * math.cos(a + 0.5), y1 - 40 * math.sin(a + 0.5)); ctx.stroke()


def invers(ctx, t, d):  # «I quin és el nou instrument? ... pujar des dels casos, pas a pas, fins a les veritats generals.»
    cercle(ctx, W / 2, 230, 160 * spring(t / 0.5), SEA, "GENERAL", 46)
    for i, x in enumerate((560, 960, 1360)):
        cercle(ctx, x, 880, 80 * spring((t - 0.2 - 0.1 * i) / 0.5), ORANGE)
    # abans: fletxa avall (sil·logisme), que es ratlla
    fletxa(ctx, 760, 420, 760, 760, ease((t - 2.6) / 0.6), SEPIA)
    if t > 3.6:
        q = ease((t - 3.6) / 0.3)
        ctx.move_to(700, 560); ctx.line_to(700 + 120 * q, 560 + 60 * q); ctx.set_source_rgb(*ORANGE); ctx.set_line_width(16); ctx.stroke()
    # ara: escala que puja des dels casos
    p = ease((t - 6.0) / 3.5)
    ctx.set_source_rgb(*BLUE); ctx.set_line_width(14); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    pts = [(1160, 790)]
    for k in range(5):
        x, y = pts[-1]; pts += [(x, y - 85), (x - 30, y - 85)] if k % 2 == 0 else [(x, y - 85), (x + 30, y - 85)]
    n = max(1, int(len(pts) * p))
    if p > 0:
        ctx.move_to(*pts[0])
        for q in pts[1:n]:
            ctx.line_to(*q)
        ctx.stroke()
    retol(ctx, "Step by step", 1520, 520, t - 7.5, 50, BLUE)


def compte(ctx, t, d):  # «Però compte. No n'hi ha prou de veure moltes vegades el mateix. ... cosa d'infants.»
    ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for g in range(6):  # marques de recompte
        for k in range(5):
            i = g * 5 + k
            if t < 0.6 + 0.12 * i:
                continue
            x = 300 + g * 230
            if k < 4:
                ctx.move_to(x + k * 36, 380); ctx.line_to(x + k * 36, 560)
            else:
                ctx.move_to(x - 20, 520); ctx.line_to(x + 140, 420)
            ctx.stroke()
    retol(ctx, "Just counting?", W / 2, 200, t - 1.0, 60)
    retol(ctx, "“Childish”", W / 2, 800, t - 3.9, 72, ORANGE)


def cigne(ctx, x, y, s, c, t, i):
    if s <= 0.001:
        return
    ctx.save(); ctx.translate(x, y + 6 * math.sin(t * 2 + i)); ctx.scale(s, s)
    ctx.move_to(-110, 0); ctx.curve_to(-110, 70, 100, 80, 120, 0); ctx.curve_to(60, 20, 0, -10, -30, -20)
    ctx.curve_to(-40, -60, -10, -150, 20, -150); ctx.curve_to(50, -150, 60, -130, 50, -110)
    ctx.curve_to(20, -120, 0, -80, 10, -30); ctx.curve_to(-40, -10, -90, -20, -110, 0); ctx.close_path()
    stroke_fill(ctx, c, INK, 7)
    ctx.move_to(48, -128); ctx.line_to(85, -120); ctx.line_to(50, -110); ctx.close_path(); stroke_fill(ctx, ORANGE, INK, 4)
    ctx.restore()


def cignes(ctx, t, d):  # «Posem un exemple que no és seu ... si cada cigne que veus és blanc ...»
    ctx.rectangle(0, 700, W, 380); ctx.set_source_rgb(*SEA); ctx.fill()
    ctx.move_to(0, 700); ctx.line_to(W, 700); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    for i in range(7):
        cigne(ctx, 220 + i * 240, 760 + 60 * (i % 2), 0.9 * spring((t - 0.3 - 0.25 * i) / 0.5), CREAM, t, i)
    retol(ctx, "Not Bacon's example", 420, 160, t - 0.4, 44, SEPIA)
    retol(ctx, "All swans are white?", 1300, 300, t - 3.6, 58)
    if t > 6.8:  # el cigne negre
        cigne(ctx, 1500, 950, 1.0 * spring((t - 6.8) / 0.5), INK, t, 9)


def buscar(ctx, t, d):  # «La idea de Bacon és buscar també on la cosa no apareix. I proposa fer taules.»
    x = 700 + 500 * math.sin(t * 0.9); y = 520 + 120 * math.sin(t * 1.4)
    ctx.arc(x, y, 150, 0, 2 * math.pi); stroke_fill(ctx, (0.92, 0.95, 1.0), INK, 12)
    ctx.move_to(x + 105, y + 105); ctx.line_to(x + 260, y + 260); ctx.set_source_rgb(*INK); ctx.set_line_width(40)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    retol(ctx, "Where is it missing?", W / 2, 150, t - 0.5, 58, ORANGE)
    retol(ctx, "Tables", W / 2, 960, t - 3.9, 60)


def sol(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(t * 0.4)
    for i in range(12):
        a = i * math.pi / 6
        ctx.move_to(70 * math.cos(a), 70 * math.sin(a)); ctx.line_to(110 * math.cos(a), 110 * math.sin(a))
    ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.arc(0, 0, 58, 0, 2 * math.pi); stroke_fill(ctx, ORANGE, INK, 7)
    ctx.restore()


def lluna(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, 0, 80, 0.6, 2 * math.pi - 0.6); ctx.arc_negative(45, 0, 65, 2 * math.pi - 1.25, 1.25)
    ctx.close_path(); stroke_fill(ctx, (0.96, 0.92, 0.70), INK, 7)
    ctx.restore()


def flama(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 60); ctx.curve_to(-60, 50, -55, -20, 0, -90); ctx.curve_to(55, -20, 60, 50, 0, 60); ctx.close_path()
    stroke_fill(ctx, ORANGE, INK, 6)
    ctx.move_to(0, 50); ctx.curve_to(-28, 45, -25, 5, 0, -30); ctx.curve_to(25, 5, 28, 45, 0, 50); ctx.close_path()
    ctx.set_source_rgb(0.98, 0.82, 0.35); ctx.fill(); ctx.restore()


TAULES = [("Presence", 1.4), ("Absence", 9.7), ("Degrees", 20.2)]


def taules(ctx, t, d):  # «Agafem el seu exemple: la calor. ... la de presència ... d'absència ... de graus.»
    retol(ctx, "Heat", W / 2, 120, t - 0.2, 64, ORANGE)
    for i, (nom, t0) in enumerate(TAULES):
        k = spring((t - t0) / 0.5)
        if k <= 0:
            continue
        x = 380 + 580 * i
        ctx.save(); ctx.translate(x, 600); ctx.scale(k, k)
        ctx.rectangle(-250, -330, 500, 660); stroke_fill(ctx, CREAM, INK, 7)
        ctx.rectangle(-250, -330, 500, 110); stroke_fill(ctx, (BLUE, SEPIA, ORANGE)[i], INK, 7)
        text(ctx, nom, 0, -258, 54, CREAM)
        for j in range(4):
            ctx.move_to(-230, -120 + 120 * j); ctx.line_to(230, -120 + 120 * j)
        ctx.set_source_rgb(*SEPIA); ctx.set_line_width(4); ctx.stroke()
        ctx.restore()
    if t > 7.4:
        sol(ctx, 380, 520, 0.9 * spring((t - 7.4) / 0.5), t)
    if t > 15.5:
        lluna(ctx, 960, 520, 0.9 * spring((t - 15.5) / 0.5))
        if t > 17.8:  # «també fan llum, però no escalfen»
            for a in range(5):
                ctx.move_to(960 + 110 * math.cos(a * 0.6 - 1.2), 520 + 110 * math.sin(a * 0.6 - 1.2))
                ctx.line_to(960 + 150 * math.cos(a * 0.6 - 1.2), 520 + 150 * math.sin(a * 0.6 - 1.2))
            ctx.set_source_rgb(*SEPIA); ctx.set_line_width(7); ctx.stroke()
            retol(ctx, "light, no heat", 960, 760, t - 17.9, 40, SEPIA)
    if t > 21.0:
        for j, s in enumerate((0.45, 0.75, 1.05)):
            flama(ctx, 1420 + 120 * j, 560 - 20 * j, s * spring((t - 21.0 - 0.3 * j) / 0.4))


CANDIDATS = ["Light", "?", "?", "?"]  # només la llum surt al guió: la resta, sense nom


def descartar(ctx, t, d):  # «Ara compara. ... la llum no pot ser la causa ... Ja la pots descartar. Així, eliminant ...»
    retol(ctx, "Cause of heat?", W / 2, 140, t - 0.2, 60, ORANGE)
    for i, nom in enumerate(CANDIDATS):
        x = 330 + 420 * i
        fora = {0: 6.0, 1: 8.6, 2: 9.4}.get(i)
        dy = 0 if fora is None else 900 * ease((t - fora - 0.6) / 0.6) ** 2
        ctx.save(); ctx.translate(x, 560 + dy); ctx.rotate(0.03 * (i - 1.5) + (0.4 * ease((t - (fora or 99) - 0.6) / 0.6)))
        ctx.rectangle(-170, -110, 340, 220); stroke_fill(ctx, CREAM, INK, 7)
        text(ctx, nom, 0, 18, 56)
        if fora is not None and t > fora:
            q = ease((t - fora) / 0.4)
            ctx.move_to(-150, 0); ctx.line_to(-150 + 300 * q, 0); ctx.set_source_rgb(*ORANGE); ctx.set_line_width(16); ctx.stroke()
        ctx.restore()
    if t > 1.5:
        lluna(ctx, 330, 300, 0.6 * spring((t - 1.5) / 0.4))


def clau(ctx, t, d):  # «Aquesta idea de descartar és la clau.»
    k = spring(t / 0.5)
    ctx.save(); ctx.translate(W / 2, 540); ctx.scale(1.5 * k + 0.001, 1.5 * k + 0.001); ctx.rotate(-0.4 + 0.1 * math.sin(t * 2))
    ctx.arc(-200, 0, 110, 0, 2 * math.pi); ctx.arc_negative(-200, 0, 50, 2 * math.pi, 0); stroke_fill(ctx, ORANGE, INK, 8)
    ctx.rectangle(-95, -28, 380, 56); stroke_fill(ctx, ORANGE, INK, 8)
    for x in (180, 250):
        ctx.rectangle(x, 28, 40, 70); stroke_fill(ctx, ORANGE, INK, 7)
    ctx.restore()
    retol(ctx, "Rule things out", W / 2, 940, t - 0.6, 60)


def contraexemple(ctx, t, d):  # «No es tracta d'acumular exemples que et donin la raó. Es tracta de buscar els que te la podrien treure.»
    for i in range(14):
        k = spring((t - 0.08 * i) / 0.4)
        if k <= 0:
            continue
        x = 200 + (i % 7) * 140; y = 420 + (i // 7) * 170
        ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
        ctx.rectangle(-55, -70, 110, 140); stroke_fill(ctx, CREAM, INK, 5)
        ctx.move_to(-25, 0); ctx.line_to(-5, 25); ctx.line_to(30, -25); ctx.set_source_rgb(0.25, 0.55, 0.3)
        ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        ctx.restore()
    p = ease((t - 2.4) / 0.6)
    if p > 0:  # se n'emporten la importància: un sol contraexemple
        ctx.push_group()
        ctx.rectangle(160, 340, 950, 340); ctx.set_source_rgba(*PAPER, 0.6); ctx.fill()
        ctx.pop_group_to_source(); ctx.paint_with_alpha(p)
    k = spring((t - 2.8) / 0.5)
    if k > 0:
        ctx.save(); ctx.translate(1450, 520); ctx.scale(1.6 * k, 1.6 * k); ctx.rotate(0.06)
        ctx.rectangle(-75, -95, 150, 190); stroke_fill(ctx, CREAM, ORANGE, 8)
        ctx.set_source_rgb(*ORANGE); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(-35, -35); ctx.line_to(35, 35); ctx.move_to(35, -35); ctx.line_to(-35, 35); ctx.stroke()
        ctx.restore()
    retol(ctx, "Look for this one", 1450, 880, t - 3.3, 50, ORANGE)


PLANS = [(0.0, invers), (13.5, compte), (22.3, cignes), (30.8, buscar), (36.8, taules), (63.0, descartar),
         (74.8, clau), (77.4, contraexemple)]
DURADA = 89.2
BLOC = Bloc(DURADA, PLANS)

if __name__ == "__main__":
    if sys.argv[1] == "fotos":
        BLOC.fotos(sys.argv[2:], "/tmp/b5")
    else:
        BLOC.render(sys.argv[2])
