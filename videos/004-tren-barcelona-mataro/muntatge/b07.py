"""Bloc 7. L'Estat posa les regles. (Peces comunes: b05.py.)

Les pàgines de la *Gaceta de Madrid* es redibuixen amb codi (revisió 14: les reproduccions del BOE encara no
estan aprovades): paper, capçalera i columnes de text simulat. La frase de la comissió NO surt escrita en
pantalla (cal comprovar l'OCR a la imatge abans, segons el guió); només la paraula «militar» al final.
"""
import random
from b05 import *

Q7 = lambda f: temps.quan(7, f)
PS = temps.parla(7, "comissio-subercase")
CITA0, CITA1 = 12.96, 28.8      # tram de la veu de la comissió (07-l-estat-posa-les-regles.json)


def gaceta(ctx, x, y, w, h, k=1.0, llavor=1, il=None, pols=0.0, signatures=False, art6=0.0, gir=0.0):
    """Pàgina de la Gaceta redibuixada: capçalera, dues columnes de text simulat.

    il: quantes línies (en ordre de lectura) estan il·luminades; pols 0-1: gruix de la línia que es llegeix.
    signatures: tres signatures al peu (16-2-1845). art6 0-1: encercla l'article 6 (19-1-1845).
    """
    if k <= 0.01:
        return
    rnd = random.Random(llavor)
    ctx.save(); ctx.translate(x, y); ctx.rotate(gir); ctx.scale(k, k); ctx.translate(-w / 2, -h / 2)
    ctx.rectangle(0, 0, w, h); stroke_fill(ctx, (0.97, 0.95, 0.89), INK, 4, volum=False)
    mida = w * 0.075
    text(ctx, "GACETA DE MADRID", w / 2, 40 + mida, mida, INK)
    for yy in (60 + mida * 1.25, 68 + mida * 1.25):
        ctx.move_to(40, yy); ctx.line_to(w - 40, yy)
    ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    top = 100 + mida * 1.25
    peu = h - (300 if signatures else 60)
    cw = (w - 120) / 2
    ctx.move_to(w / 2, top); ctx.line_to(w / 2, peu); ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(2); ctx.stroke()
    n = 0; pas = 26
    for c in range(2):
        x0 = 40 + c * (cw + 40)
        yy = top + 10
        while yy < peu - 10:
            par = rnd.random() < 0.12
            ll = cw * (0.35 + 0.4 * rnd.random()) if par else cw * (0.94 + 0.06 * rnd.random())
            on = il is not None and n < il
            cur = il is not None and n == int(il)
            ctx.move_to(x0 + (24 if rnd.random() < 0.1 else 0), yy); ctx.line_to(x0 + ll, yy)
            if on:
                ctx.set_source_rgb(*VERD); ctx.set_line_width(9)
            elif cur:
                ctx.set_source_rgb(*VERD); ctx.set_line_width(5 + 6 * pols)
            else:
                ctx.set_source_rgba(*INK, 0.45); ctx.set_line_width(6)
            ctx.stroke()
            if art6 > 0 and c == 0 and 0.42 * peu < yy < 0.42 * peu + pas:
                ya = yy
            yy += pas; n += 1
    if art6 > 0:
        ya = top + 10 + pas * int((0.42 * peu - top) / pas)
        encercla(ctx, 40, ya - pas * 0.8, 40 + cw, ya + pas * 1.6, art6, BRASA, 8)
    if signatures:
        for i in range(3):
            sx, sy = w * (0.22 + 0.28 * i), h - 190
            ctx.move_to(sx - 90, sy)
            for j in range(8):
                ctx.curve_to(sx - 90 + j * 24 + 8, sy - 30 * rnd.random() - 10, sx - 90 + j * 24 + 16, sy + 20 * rnd.random(),
                             sx - 90 + (j + 1) * 24, sy - 6)
            ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
            ctx.move_to(sx - 100, sy + 30); ctx.line_to(sx + 110, sy + 50); ctx.set_line_width(3); ctx.stroke()
        for i, nom in enumerate(("Juan Subercase", "Calixto de Santa Cruz", "José Subercase")):
            text(ctx, nom, w * (0.22 + 0.28 * i), h - 80, 24, INK)
    ctx.restore()


def pregunta_via(ctx, t, d):  # «Qui decideix com ha de ser un ferrocarril?»
    via_planta(ctx, 200, 1720, 640, 160, ease(t / 1.4))
    pregunta(ctx, 960, 320, 260, t - 0.5, BRASA)


def informe(ctx, t, d):  # «El 1844, una comissió d'enginyers de camins…» (Gaceta del 16-2-1845, fins a les signatures)
    s = inout((t - 1.0) / max(1.0, d - 2.5))
    gaceta(ctx, 760, 760 - 900 * s, 980, 1400, 1.0, llavor=3, signatures=True)
    retol(ctx, "2 NOVEMBER 1844", 1560, 160, t - 0.4, 50, CERA)
    q = ara() - Q7("lliura un informe")
    if q > 0:   # l'informe va a la Direcció General (segell de l'Estat)
        segell_estat(ctx, 1560, 560, 1.0, spring(clamp(q / 0.4)))
        if q > 0.6:
            fletxa(ctx, 1270, 640, 1430, 590, ease((q - 0.6) / 0.6), INK, 8)


def parla_comissio(ctx, t, d):  # «Hi defensa el paper de l'Estat:» + la cita (la pàgina «parla»: línies que s'il·luminen)
    a = ara()
    prog = clamp((a - CITA0) / (CITA1 - CITA0))
    gaceta(ctx, 1240, 560, 820, 980, spring(clamp(t / 0.4)), llavor=7, il=prog * 52 if a > CITA0 else None, pols=PS(a))
    targeta(ctx, 470, 470, 620, 230, [("SUBERCASE", INK), ("COMMISSION", INK), ("1844", CERA)],
            spring(clamp((t - 0.2) / 0.4)), mida=50)
    segell_estat(ctx, 470, 760, 0.9, spring(clamp((t - 0.6) / 0.4)))


def fabrica(ctx, x, y, s, t, k=1.0):
    """Petita fàbrica de vapor (una empresa)."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * k, s * k)
    for i in range(3):
        q = (t * 0.5 + i / 3) % 1
        ctx.arc(60 + 30 * q, -230 - 120 * q, 18 + 26 * q, 0, 6.3); ctx.set_source_rgba(*GRIS, 0.8 * (1 - q)); ctx.fill()
    ctx.rectangle(40, -210, 40, 120); stroke_fill(ctx, (0.62, 0.36, 0.28), INK, 4)
    ctx.move_to(-90, 0); ctx.line_to(-90, -90); ctx.line_to(-45, -130); ctx.line_to(0, -90); ctx.line_to(45, -130)
    ctx.line_to(90, -90); ctx.line_to(90, 0); ctx.close_path(); stroke_fill(ctx, (0.80, 0.62, 0.45), INK, 4)
    for i in range(3):
        ctx.rectangle(-70 + i * 50, -60, 30, 30); stroke_fill(ctx, CREAM, INK, 3, volum=False)
    ctx.restore()


def monopoli(ctx, t, d):  # «Un monopoli és un servei en mans d'una sola empresa…»
    c = (960, 560)
    branques = [(300, 300), (1620, 300), (960, 960)]
    for i, (bx, by) in enumerate(branques):
        e = ease((t - 0.2 * i) / 1.0)
        ctx.move_to(*c); ctx.line_to(c[0] + (bx - c[0]) * e, c[1] + (by - c[1]) * e)
        ctx.set_source_rgb(*INK); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        ctx.move_to(*c); ctx.line_to(c[0] + (bx - c[0]) * e, c[1] + (by - c[1]) * e)
        ctx.set_source_rgb(*WOOD); ctx.set_line_width(10); ctx.set_dash([8, 18]); ctx.stroke(); ctx.set_dash([])
    segell_estat(ctx, c[0], c[1], 1.0, spring(clamp((t - 0.6) / 0.4)))
    poques = ara() - Q7("La comissió hi inclou")
    estira = 18 * math.sin(t * 4)
    fabrica(ctx, 300 - 40 + estira, 300 + 40, 1.0, t, spring(clamp((t - 1.0) / 0.4)))
    for i, (bx, by) in enumerate(branques[1:]):
        fabrica(ctx, bx + (40 if i == 0 else 0) - estira * 0.6, by + (40 if i == 0 else 60), 1.0, t + i,
                spring(clamp((poques - 0.2 - 0.3 * i) / 0.4)))
    retol(ctx, "MONOPOLY", 960, 140, t - 0.4, 56, CERA)


def amples(ctx, t, d):  # «L'informe també proposa l'ample de via…»
    esc = 300   # px per metre
    yA, yB = 400, 760
    sis = Q7("sis peus castellans"); uns = Q7("uns 1,67")
    via_planta(ctx, 160, 1380, yA, 1.44 * esc * 0.5, ease(t / 1.0), GRIS)
    qb = ara() - sis
    via_planta(ctx, 160, 1380, yB, 1.67 * esc * 0.5, ease(qb / 1.0) if qb > 0 else 0.0, INK)
    # cotes (la distància entre rails)
    def cota(x, y, a, p, color):
        if p <= 0:
            return
        h = a / 2 * ease(p)
        ctx.move_to(x, y - h); ctx.line_to(x, y + h); ctx.set_source_rgb(*color); ctx.set_line_width(6); ctx.stroke()
        for s in (-1, 1):
            ctx.move_to(x - 18, y + s * h); ctx.line_to(x + 18, y + s * h); ctx.stroke()
    cota(1470, yA, 1.44 * esc * 0.5 + 12, t - 0.8, GRIS)
    if t > 1.0:
        text(ctx, "1.44 m", 1520, yA + 16, 48, (0.40, 0.38, 0.35), centre=False, contorn=CREAM)
    cota(1470, yB, 1.67 * esc * 0.5 + 12, qb - 0.6, BRASA)
    qu = ara() - uns
    if qu > 0:
        aprox(ctx, 1540, yB, 44, BRASA)
        text(ctx, "1.67 m", 1580, yB + 16, 48, BRASA, centre=False, contorn=CREAM)
    retol(ctx, "6 CASTILIAN FEET", 770, 180, qb - 0.2, 54, BRASA)


def reial_ordre(ctx, t, d):  # «Una reial ordre de 1844 el fa obligatori» (Gaceta del 19-1-1845, article 6)
    gaceta(ctx, 760, 560, 860, 1020, spring(clamp(t / 0.4)), llavor=11, art6=(t - 0.8) / 1.0)
    retol(ctx, "31 DECEMBER 1844", 1500, 200, t - 0.4, 50, CERA)
    segell_estat(ctx, 1500, 620, 1.1, spring(clamp((t - 1.4) / 0.4)), "6")


def caldera_front(ctx, x, yr, r, ample, cap, k=1.0):
    """Caldera vista de cara damunt de dos rails (separats «ample» px). cap: si hi cap o no."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, yr); ctx.scale(k, k)
    ctx.rectangle(-ample / 2 - 70, 14, ample + 140, 34); stroke_fill(ctx, WOOD, INK, 3, volum=False)
    for s in (-1, 1):
        ctx.rectangle(s * ample / 2 - 14, -26, 28, 40); stroke_fill(ctx, FERRO, INK, 3, volum=False)
    for s in (-1, 1):   # rodes
        ctx.rectangle(s * ample / 2 - 12, -150, 24, 124); stroke_fill(ctx, CREAM, INK, 4, volum=False)
    ctx.arc(0, -150 - r, r, 0, 6.3); stroke_fill(ctx, BRASA, INK, 6)
    ctx.restore()
    if not cap:   # el que sobresurt dels rails
        for s in (-1, 1):
            ctx.move_to(x + s * ample / 2, yr - 150 - 2 * r - 30); ctx.line_to(x + s * ample / 2, yr + 60)
        ctx.set_source_rgb(*CERA); ctx.set_line_width(5); ctx.set_dash([12, 10]); ctx.stroke(); ctx.set_dash([])


def muntanyes(ctx, p, y=820):
    for i in range(7):
        q = clamp((p - i * 0.08) / 0.4)
        if q <= 0:
            continue
        x = 140 + i * 280; h = (260 + 120 * math.sin(i * 1.7)) * spring(q)
        ctx.move_to(x - 230, y); ctx.line_to(x, y - h); ctx.line_to(x + 230, y); ctx.close_path()
        stroke_fill(ctx, (0.80, 0.74, 0.62), INK, 4, volum=False)


def calderes(ctx, t, d):  # «Per què tan ample? Per a la comissió, un país muntanyós…»
    pregunta(ctx, 960, 300, 200, t - 0.2, BRASA) if ara() < Q7("un país muntanyós") else None
    qm = ara() - Q7("un país muntanyós")
    if qm > 0:
        muntanyes(ctx, qm / 1.2)
    qc = ara() - Q7("amb calderes grans")
    if qc > 0:
        caldera_front(ctx, 620, 900, 175, 300, False, spring(clamp(qc / 0.4)))
        caldera_front(ctx, 1300, 900, 175, 348, True, spring(clamp((qc - 1.0) / 0.4)))
    qv = ara() - Q7("i per tant una via")
    if qv > 0:
        ok(ctx, 1300, 280, 110 * spring(clamp(qv / 0.3)), VERD)


def experts(ctx, t, d):  # «Avui, Rafael Barquín troba feble l'argument… i Jesús Moreno hi veu un error greu»
    for i, (x, nom) in enumerate(((560, "BARQUÍN"), (1360, "MORENO"))):
        q = t - 0.2 - i * 0.3
        if i == 1:
            q = ara() - Q7("i Jesús Moreno") + 0.2
        if q <= 0:
            continue
        k = spring(clamp(q / 0.4))
        silueta(ctx, x, 860, 2.4 * k, INK)
        targeta(ctx, x, 960, 360, 100, [(nom, INK)], k, mida=46)
    qc = ara() - Q7("perquè les calderes")
    if qc > 0:   # les calderes canvien de seguida
        r = 110 - 50 * ease((qc - 0.4) / 1.0)
        ctx.arc(560, 260, r, 0, 6.3); stroke_fill(ctx, BRASA, INK, 5)
        fletxa(ctx, 700, 260, 820, 260, ease(qc / 0.4), INK, 8)
        pregunta(ctx, 900, 280, 150, qc - 0.6, INK)
    qe = ara() - Q7("hi veu un error greu")
    if qe > 0:
        segell(ctx, 1360, 300, "ERROR", qe, 70, CERA)


def soldat(ctx, x, y, s=1.0):
    """Soldat de joguina, dibuixat (sense cara)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-40, -170, 80, 110); stroke_fill(ctx, (0.25, 0.32, 0.55), INK, 4)
    ctx.rectangle(-36, -60, 30, 60); ctx.rectangle(6, -60, 30, 60); stroke_fill(ctx, (0.85, 0.82, 0.75), INK, 4, volum=False)
    ctx.arc(0, -200, 30, 0, 6.3); stroke_fill(ctx, (0.93, 0.82, 0.70), INK, 4, volum=False)
    ctx.rectangle(-30, -290, 60, 70); stroke_fill(ctx, INK, INK, 4, volum=False)
    ctx.move_to(58, -10); ctx.line_to(58, -260); ctx.set_source_rgb(*WOOD); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()


def mite(ctx, t, d):  # «Que l'ample es triés per frenar una invasió francesa és… un mite posterior»
    frase = ara() - Q7("La frase de la comissió")
    if frase <= 0:
        via_planta(ctx, 200, 1720, 820, 160, 1.0)
        for i in range(3):
            soldat(ctx, 760 + i * 200, 720, 1.2 * spring(clamp((t - 0.3 - i * 0.15) / 0.3)))
        qx = ara() - Q7("un mite posterior")
        if qx > 0:
            ratlla(ctx, 600, 320, 1360, 780, ease(qx / 0.4), CERA)
            ratlla(ctx, 1360, 320, 600, 780, ease((qx - 0.3) / 0.4), CERA)
        retol(ctx, "MYTH", 960, 150, qx - 0.4, 64, CERA)
        return
    # la paraula «militar» de la frase de la comissió, separada de l'esquema de l'ample
    k = spring(clamp(frase / 0.4))
    gaceta(ctx, 520, 560, 640, 820, k, llavor=7)
    if k > 0.9:
        ctx.rectangle(330, 520, 380, 90); stroke_fill(ctx, CREAM, VERD, 6, volum=False)
        text(ctx, "militar", 520, 582, 54, VERD)
    dashed(ctx, [(960, 120), (960, 1000)], INK, 6, (14, 14), ease((frase - 0.6) / 0.8))
    via_planta(ctx, 1150, 1750, 560, 1.67 * 150, ease((frase - 0.3) / 0.8), INK)
    if frase > 1.2:
        aprox(ctx, 1352, 360, 34, BRASA)
        text(ctx, "1.67 m", 1450, 374, 40, BRASA, contorn=CREAM)


ANCORES = [("", pregunta_via), ("El 1844", informe), ("Hi defensa el paper", parla_comissio),
           ("Un monopoli és un servei", monopoli), ("L'informe també proposa", amples),
           ("Una reial ordre", reial_ordre), ("Per què tan ample", calderes), ("Avui, Rafael Barquín", experts),
           ("Que l'ample es triés", mite)]

if __name__ == "__main__":
    executa(7, ANCORES, "b07")
