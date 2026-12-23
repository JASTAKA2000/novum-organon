"""Bloc 8. L'excepció de Mataró. (Peces comunes: b05.py.)"""
from b05 import *

Q8 = lambda f: temps.quan(8, f)

# costa del Maresme, de Barcelona a Mataró (esquema a partir de Coello, 1862, I27; no és un mapa exacte)
COSTA = [(1.40, 40.95), (1.95, 41.25), (2.10, 41.33), (2.17, 41.375), (2.21, 41.40), (2.245, 41.435), (2.28, 41.46), (2.32, 41.477),
         (2.36, 41.49), (2.40, 41.505), (2.445, 41.535), (2.50, 41.56), (2.65, 41.62)]
LINIA = [(2.18, 41.388), (2.21, 41.41), (2.245, 41.443), (2.28, 41.468), (2.32, 41.485), (2.36, 41.498), (2.40, 41.513),
         (2.445, 41.545)]
PC_ = Proj((2.31, 41.47), 2600)
PI = Proj((-3.5, 40.0), 95)
XARXA = [(-1.79, 43.34), (-0.88, 41.65), (-0.38, 39.47), (-0.49, 38.35), (-5.98, 37.39), (-6.97, 38.88),
         (-8.40, 43.36), (-4.72, 41.65)]


def costa(ctx, P, p_linia=1.0, color=BRASA, gruix=12):
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*SEA, 0.45); ctx.fill()
    ctx.move_to(*P(*COSTA[0]))
    for q in COSTA[1:]:
        ctx.line_to(*P(*q))
    ctx.line_to(*P(2.65, 42.3)); ctx.line_to(*P(1.40, 42.3)); ctx.close_path(); stroke_fill(ctx, LAND, INK, 4, volum=False)
    pts = [P(*q) for q in LINIA]
    dashed(ctx, pts, color, gruix, (1, 0.01), p_linia)
    punt(ctx, *pts[0], "BARCELONA", 1.0, esquerra=True, dx=30, dy=50)
    punt(ctx, *pts[-1], "MATARÓ", 1.0 if p_linia >= 1 else 0.0, esquerra=True, dx=30, dy=-10)
    return pts


def mapa_costa(ctx, t, d):  # «El tren de Mataró es projecta amb un ample d'uns 1,44 metres…»
    pts = costa(ctx, PC_, ease((t - 0.3) / 3.0))
    retol(ctx, "1.44 m", 1500, 820, t - 1.0, 60, BRASA)
    q = ara() - Q8("el que permetria enllaçar")
    if q > 0:
        x, y = pts[-1]
        dashed(ctx, [(x, y), (x + 120, y - 220), (1820, 90)], BRASA, 10, (16, 16), ease(q / 1.0))
        targeta(ctx, 1640, 230, 300, 100, [("FRANCE", INK)], spring(clamp((q - 0.8) / 0.4)), mida=46)


def compas_(ctx, x, y, obre, llarg=360):
    """Compàs de puntes (dibuixat): (x, y) = frontissa; obre = angle d'obertura (radiants)."""
    for s in (-1, 1):
        a = math.pi / 2 + s * obre / 2
        ctx.move_to(x, y); ctx.line_to(x + llarg * math.cos(a), y + llarg * math.sin(a))
        ctx.set_source_rgb(*INK); ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        ctx.move_to(x, y); ctx.line_to(x + llarg * math.cos(a), y + llarg * math.sin(a))
        ctx.set_source_rgb(*BRONZE); ctx.set_line_width(8); ctx.stroke()
    ctx.arc(x, y, 22, 0, 6.3); stroke_fill(ctx, BRONZE, INK, 4)


def error_planol(ctx, t, d):  # «Segons Moreno, per un error de Subercase»
    ctx.rectangle(0, 620, W, 460); stroke_fill(ctx, WOOD, INK, 4, volum=False)
    ctx.save(); ctx.translate(960, 600); ctx.rotate(-0.03)
    ctx.rectangle(-700, -330, 1400, 640); stroke_fill(ctx, (0.90, 0.93, 0.95), INK, 5, volum=False)
    ctx.set_source_rgba(*BLUE, 0.25); ctx.set_line_width(2)
    for i in range(1, 14):
        ctx.move_to(-700 + i * 100, -330); ctx.line_to(-700 + i * 100, 310)
    for j in range(1, 7):
        ctx.move_to(-700, -330 + j * 92); ctx.line_to(700, -330 + j * 92)
    ctx.stroke()
    via_planta(ctx, -620, 620, 40, 110, 1.0, INK, (0.90, 0.93, 0.95))
    ctx.move_to(200, -50); ctx.line_to(200, 130); ctx.move_to(170, -15); ctx.line_to(230, -15); ctx.move_to(170, 95)
    ctx.line_to(230, 95); ctx.set_source_rgb(*BRASA); ctx.set_line_width(6); ctx.stroke()   # la mesura
    ctx.restore()
    s = inout((t - 0.3) / 2.2)
    compas_(ctx, 360 + 1200 * s, 240 - 30 * math.sin(math.pi * s), 0.32)
    retol(ctx, "ERROR?", 760, 140, t - 0.6, 60, CERA)
    targeta(ctx, 1240, 140, 300, 90, [("MORENO", INK)], spring(clamp((t - 0.9) / 0.4)), mida=40)


def rellotge(ctx, x, y, r, t):
    ctx.arc(x, y, r, 0, 6.3); stroke_fill(ctx, CREAM, INK, 6, volum=False)
    for a, l in ((t * 2.0, 0.8), (t * 0.3, 0.55)):
        ctx.move_to(x, y); ctx.line_to(x + r * l * math.sin(a), y - r * l * math.cos(a))
        ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


def mantenir(ctx, t, d):  # «La companyia el vol mantenir, per no perdre temps ni diners»
    via_planta(ctx, 160, 1100, 760, 150, ease(t / 0.8), BRASA)
    logo_companyia(ctx, 620, 400, 1.1, spring(clamp((t - 0.2) / 0.4)))
    text(ctx, "1.44 m", 1180, 776, 44, BRASA, centre=False, contorn=CREAM) if t > 0.8 else None
    q = ara() - Q8("per no perdre temps")
    if q > 0:
        rellotge(ctx, 1380, 400, 120 * spring(clamp(q / 0.4)), t)
        for i in range(6):
            if q - 0.6 - i * 0.12 > 0:
                moneda(ctx, 1640, 520 - i * 26, 44)


def excepcio(ctx, t, d):  # «El 1847, el Govern ho accepta sense dir-ho, com una excepció»
    segell_estat(ctx, 480, 520, 1.3, spring(clamp(t / 0.4)))
    logo_companyia(ctx, 1440, 520, 1.1, spring(clamp((t - 0.2) / 0.4)))
    q = ara() - Q8("el Govern ho accepta")
    if q > 0:   # un plec en blanc: s'accepta sense dir-ho
        s = ease(q / 1.0)
        plec(ctx, 1200 - 500 * s, 760, 200, 250, 1.0, 0.05, 0)
        if q > 1.0:
            segell_cera(ctx, 700, 830, 40, (q - 1.0) / 0.6, None)
    retols(ctx, [(Q8("El 1847"), "1847", CERA), (Q8("com una excepció"), "EXCEPTION", BRASA)], 960, 160)


def corts(ctx, x, y, s=1.0, k=1.0):
    """Edifici de les Corts (esquema: frontó i columnes)."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * k, s * k)
    ctx.move_to(-260, -200); ctx.line_to(0, -320); ctx.line_to(260, -200); ctx.close_path(); stroke_fill(ctx, CREAM, INK, 5)
    ctx.rectangle(-270, -200, 540, 30); stroke_fill(ctx, CREAM, INK, 5, volum=False)
    for i in range(6):
        ctx.rectangle(-230 + i * 86, -170, 40, 230); stroke_fill(ctx, CREAM, INK, 4, volum=False)
    ctx.rectangle(-290, 60, 580, 40); stroke_fill(ctx, CREAM, INK, 5, volum=False)
    ctx.restore()


def llei(ctx, t, d):  # «Però la norma general és de sis peus, i el 1848 es presenta a les Corts un projecte de llei…»
    segell_estat(ctx, 420, 560, 1.4, spring(clamp(t / 0.4)), "6")
    q = ara() - Q8("i el 1848 es presenta")
    if q > 0:
        corts(ctx, 1440, 640, 1.0, spring(clamp(q / 0.4)))
        if q > 0.6:
            targeta(ctx, 1440, 860, 320, 90, [("CORTES", INK)], spring(clamp((q - 0.6) / 0.4)), mida=40)
        s = ease((q - 0.8) / 1.4)
        if q > 0.8:
            plec(ctx, 600 + 700 * s, 560 - 180 * math.sin(math.pi * s), 160, 200, 1.0, 0.1 - 0.2 * s, 6)
    retols(ctx, [(0.0, "6 CASTILIAN FEET", INK), (Q8("i el 1848 es presenta") + 0.3, "1848 BILL", CERA)], 960, 160)


def lupa_amples(ctx, x, y, r, e_mat, k=1.0):
    """Detall ampliat de Barcelona: la via grisa ampla arriba i la taronja (1,44 m) no hi encaixa. e_mat 0-1: s'eixampla."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ctx.arc(0, 0, r, 0, 6.3); stroke_fill(ctx, CREAM, INK, 6, volum=False)
    ctx.save(); ctx.arc(0, 0, r - 4, 0, 6.3); ctx.clip()
    via_planta(ctx, -r, -14, 0, 170, 1.0, GRIS)
    via_planta(ctx, 14, r, 0, 100 + 70 * e_mat, 1.0, BRASA if e_mat < 1 else GRIS)
    ctx.restore()
    ctx.restore()


def xarxa(ctx, t, d, e_mat=0.0, p=None):
    terres(ctx, PI, [IBERIA, AFRICA_N, EUROPA])
    m = PI(*LLOCS4["Madrid"])
    pr = ease(t / 1.6) if p is None else p
    for i, c in enumerate(XARXA + [(2.17, 41.38)]):
        q = clamp(pr * 1.4 - i * 0.05)
        if q <= 0:
            continue
        b = PI(*c)
        if i == len(XARXA):   # la de Barcelona, passant per Saragossa
            a = PI(*XARXA[1]); ctx.move_to(*a)
        else:
            ctx.move_to(*m)
            a = m
        ctx.line_to(a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q)
        ctx.set_source_rgb(*GRIS); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    punt(ctx, *m, "MADRID", 1.0, color=GRIS)
    xb, yb = PI(*LLOCS4["Barcelona"]); xm, ym = PI(*LLOCS4["Mataro"])
    ctx.move_to(xb, yb); ctx.line_to(xm + 20, ym - 14)
    ctx.set_source_rgb(*(BRASA if e_mat < 1 else GRIS)); ctx.set_line_width(14); ctx.stroke()
    punt(ctx, xm + 20, ym - 14, "MATARÓ", 1.0, color=BRASA if e_mat < 1 else GRIS, dy=-10)
    return xb, yb


def generalitza(ctx, t, d):  # «…un projecte de llei que la generalitza»
    xb, yb = xarxa(ctx, t, d)
    if t > 0.5:
        text(ctx, "1.67 m", 760, 500, 44, INK, contorn=CREAM)
        text(ctx, "1.44 m", xb + 110, yb + 80, 44, BRASA, contorn=CREAM)


def peticio(ctx, t, d):  # «Segons Xavier Nubiola, el febrer de 1848 el director de la companyia demana al Govern de passar-hi»
    logo_companyia(ctx, 1440, 520, 1.1, spring(clamp(t / 0.4)))
    segell_estat(ctx, 480, 520, 1.3, spring(clamp((t - 0.2) / 0.4)), "6")
    q = ara() - Q8("el director de la companyia")
    if q > 0:
        s = ease((q - 0.3) / 1.6)
        plec(ctx, 1240 - 560 * s, 520 - 200 * math.sin(math.pi * s), 180, 230, 1.0, -0.1 + 0.2 * s, 6)
    retols(ctx, [(Q8("el febrer de 1848"), "FEBRUARY 1848", CERA)], 960, 160)
    targeta(ctx, 960, 900, 340, 90, [("NUBIOLA", INK)], spring(clamp((t - 0.6) / 0.4)), mida=40)


def refer(ctx, t, d):  # «Cal refer la via que ja s'havia posat»
    e = inout((t - 0.6) / 1.6)
    a = 130 + 50 * e   # de 1,44 a 1,67 (proporció)
    via_planta(ctx, 160, 1760, 600, a, 1.0, BRASA if e < 1 else INK)
    for i in range(3):
        x = 500 + i * 460
        silueta(ctx, x, 600 - a / 2 - 50, 1.3, INK)
        silueta(ctx, x + 60, 600 + a / 2 + 250, 1.3, INK)
    retol(ctx, "FEBRUARY 1848", 960, 140, t - 0.3, 50, CERA)


def aillada(ctx, t, d):  # «Segons Moreno, la companyia no volia quedar aïllada»
    e = ease((t - 1.6) / 1.2)
    xarxa(ctx, t, d, e, p=1.0)
    lupa_amples(ctx, 1560, 700, 230, e, spring(clamp((t - 0.3) / 0.4)))
    xb, yb = PI(*LLOCS4["Barcelona"])
    ctx.move_to(xb + 20, yb + 10); ctx.line_to(1440, 520); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    targeta(ctx, 560, 160, 300, 90, [("MORENO", INK)], spring(clamp((t - 0.4) / 0.4)), mida=40)


def sense_font(ctx, t, d):  # «L'error i l'excepció només els coneixem per Moreno, que no en dona la font»
    ctx.save(); ctx.translate(820, 560); ctx.rotate(-0.02)
    ctx.rectangle(-360, -440, 720, 880); stroke_fill(ctx, CREAM, INK, 5, volum=False)
    for i in range(16):
        ctx.move_to(-300, -380 + i * 36); ctx.line_to(300 - 120 * (i % 4 == 3), -380 + i * 36)
    ctx.set_source_rgba(*INK, 0.45); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(-300, 240); ctx.line_to(-80, 240); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()
    targeta(ctx, 820, 70, 300, 90, [("MORENO", INK)], spring(clamp(t / 0.4)), mida=40)
    q = ara() - Q8("que no en dona la font")
    if q > 0:   # la nota al peu, buida
        caixa_buida(ctx, 820, 900, 600, 150, spring(clamp(q / 0.4)))
        pregunta(ctx, 820, 905, 110, q - 0.3, BRASA)
        retol(ctx, "NO SOURCE GIVEN", 1520, 560, q - 0.6, 50, CERA)


def negociacio(ctx, t, d):  # «Si és així, una mesura tècnica va ser també una negociació entre l'Estat i una empresa»
    segell_estat(ctx, 480, 540, 1.3, spring(clamp(t / 0.4)))
    logo_companyia(ctx, 1440, 540, 1.1, spring(clamp((t - 0.2) / 0.4)))
    q = ara() - Q8("una negociació")
    for i, (y, a, b) in enumerate(((470, 680, 1220), (630, 1220, 680))):
        p = ease((q - i * 0.5) / 0.8) if q > 0 else 0
        fletxa(ctx, a, y, b, y, p, INK if i == 0 else BRASA, 10)
    if t > 0.6:   # la mesura tècnica, entre tots dos
        aprox(ctx, 900, 860, 40, INK)
        text(ctx, "1.67 m", 1010, 876, 46, INK, contorn=CREAM)


ANCORES = [("", mapa_costa), ("Segons Moreno", error_planol), ("La companyia el vol", mantenir), ("El 1847", excepcio),
           ("Però la norma general", llei), ("un projecte de llei", generalitza), ("Segons Xavier Nubiola", peticio),
           ("Cal refer la via", refer), ("Segons Moreno, la companyia", aillada), ("L'error i l'excepció", sense_font),
           ("Si és així", negociacio)]

if __name__ == "__main__":
    executa(8, ANCORES, "b08")
