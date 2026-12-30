"""Bloc 5. Un permís i un capital.

També hi ha les peces comunes dels blocs 5 a 8 (segell de cera, plec, accions, locomotora, via, mapes),
que b06, b07 i b08 importen d'aquí. Colors del vídeo (guió): verd de mar (accions, línia del mapa) i
taronja de brasa (la locomotora *Mataró*).
"""
from escenes import *

VERD = (0.11, 0.50, 0.46)      # verd de mar: accions i línia del mapa del viatge
BRASA = (0.86, 0.36, 0.13)     # taronja de brasa: la locomotora Mataró
CERA = (0.62, 0.17, 0.13)      # segell de cera de l'Estat
GRIS = (0.62, 0.60, 0.56)
FERRO = (0.30, 0.28, 0.27)
MONEDA = (0.86, 0.68, 0.25)


# ---------- peces comunes (blocs 5-8) ----------
def corona(ctx, x, y, s, color=CREAM):
    """Corona genèrica (sense cap escut concret)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-50, 30); ctx.line_to(-56, -22); ctx.line_to(-28, 4); ctx.line_to(0, -38); ctx.line_to(28, 4)
    ctx.line_to(56, -22); ctx.line_to(50, 30); ctx.close_path()
    ctx.set_source_rgb(*color); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    for px in (-56, 0, 56):
        ctx.arc(px, -22 if px else -38, 7, 0, 6.3); ctx.set_source_rgb(*color); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def segell_cera(ctx, x, y, r, p=1.0, marca="corona", color=CERA):
    """Segell de cera que cau (p 0-1): es fa gran i s'aixafa. marca: 'corona', un text curt o None."""
    if p <= 0:
        return
    k = 1 + 1.2 * (1 - ease(p / 0.3))
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    n = 14
    ctx.move_to(r, 0)
    for i in range(1, n * 2 + 1):
        a = math.pi * i / n; rr = r * (1.0 if i % 2 == 0 else 0.9)
        ctx.line_to(rr * math.cos(a), rr * math.sin(a))
    ctx.close_path(); stroke_fill(ctx, color, INK, 4)
    ctx.arc(0, 0, r * 0.68, 0, 6.3); ctx.set_source_rgba(*INK, 0.35); ctx.set_line_width(3); ctx.stroke()
    if marca == "corona":
        corona(ctx, 0, 4, r / 120, (0.85, 0.55, 0.45))
    elif marca:
        text(ctx, marca, 0, r * 0.3, r * 0.8, (0.98, 0.85, 0.78))
    ctx.restore()


def plec(ctx, x, y, w, h, k=1.0, gir=0.0, linies=9, il=None, color=CREAM):
    """Plec de paper doblegat (amb el plec marcat al mig) i ratlles de text simulat."""
    if k <= 0.01:
        return
    full(ctx, x, y, w, h, linies, k, gir, il, color)
    ctx.save(); ctx.translate(x, y); ctx.rotate(gir); ctx.scale(k, k)
    ctx.move_to(-w / 2, 0); ctx.line_to(w / 2, 0); ctx.set_source_rgba(*INK, 0.25); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(w / 2 - 50, -h / 2); ctx.line_to(w / 2, -h / 2 + 50); ctx.line_to(w / 2, -h / 2); ctx.close_path()
    ctx.set_source_rgb(*SEPIA); ctx.fill()
    ctx.restore()


def quadret(ctx, x, y, s, color=VERD, gruix=3):
    ctx.rectangle(x - s / 2, y - s / 2, s, s); stroke_fill(ctx, color, INK, gruix, volum=False)


def moneda(ctx, x, y, r=22):
    ctx.arc(x, y, r, 0, 6.3); stroke_fill(ctx, MONEDA, INK, 3)
    ctx.arc(x, y, r * 0.6, 0, 6.3); ctx.set_source_rgba(*INK, 0.35); ctx.set_line_width(2); ctx.stroke()


def pic_pala(ctx, x, y, s=1.0, color=INK):
    """Icona de pic i pala creuats (els constructors)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-40, 40); ctx.line_to(36, -36); ctx.set_source_rgb(*WOOD); ctx.set_line_width(10); ctx.stroke_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(10, -52); ctx.curve_to(30, -46, 52, -30, 56, -8); ctx.set_source_rgb(*color); ctx.set_line_width(10); ctx.stroke()
    ctx.move_to(40, 40); ctx.line_to(-24, -24); ctx.set_source_rgb(*WOOD); ctx.set_line_width(10); ctx.stroke_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    ctx.save(); ctx.translate(-30, -30); ctx.rotate(math.pi / 4)
    ctx.rectangle(-16, -26, 32, 34); stroke_fill(ctx, color, INK, 3, volum=False); ctx.restore()
    ctx.restore()


def loco(ctx, x, y, s=1.0, color=BRASA, t=0.0, fum=True, roda=0.0):
    """Locomotora de 1848 (tipus 2-2-2 amb tènder), dibuixada; (x, y) = carril, al mig. s=1 → 760 px d'ample."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if fum:
        for i in range(3):
            q = (t * 0.6 + i / 3) % 1
            ctx.arc(250 - 120 * q, -330 - 160 * q, 26 + 40 * q, 0, 6.3); ctx.set_source_rgba(*CREAM, 0.9 * (1 - q)); ctx.fill_preserve()
            ctx.set_source_rgba(*INK, 0.5 * (1 - q)); ctx.set_line_width(3); ctx.stroke()
    ctx.rectangle(-380, -2, 760, 8); ctx.set_source_rgb(*INK); ctx.fill()                 # carril
    ctx.rectangle(-380, -150, 280, 100); stroke_fill(ctx, color, INK, 5)                  # tènder
    ctx.rectangle(-60, -175, 300, 110); stroke_fill(ctx, color, INK, 5)                   # caldera
    ctx.rectangle(-100, -215, 70, 150); stroke_fill(ctx, color, INK, 5)                   # fogar
    ctx.arc(-65, -230, 26, math.pi, 0); ctx.close_path(); stroke_fill(ctx, GOLD, INK, 4)   # dom
    ctx.move_to(222, -175); ctx.line_to(214, -300); ctx.line_to(250, -300); ctx.line_to(244, -175); ctx.close_path()
    stroke_fill(ctx, FERRO, INK, 4)                                                       # xemeneia
    ctx.rectangle(-390, -60, 780, 22); stroke_fill(ctx, FERRO, INK, 4)                    # bastidor
    ctx.rectangle(240, -175, 40, 115); stroke_fill(ctx, FERRO, INK, 4)                    # frontal
    for wx, wr in ((-310, 46), (-170, 46), (-60, 46), (100, 82), (250, 46)):
        ctx.arc(wx, -wr - 4, wr, 0, 6.3); stroke_fill(ctx, CREAM, INK, 5, volum=False)
        for j in range(4):
            a = roda + j * math.pi / 4
            ctx.move_to(wx + wr * 0.85 * math.cos(a), -wr - 4 + wr * 0.85 * math.sin(a))
            ctx.line_to(wx - wr * 0.85 * math.cos(a), -wr - 4 - wr * 0.85 * math.sin(a))
        ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
        ctx.arc(wx, -wr - 4, 8, 0, 6.3); ctx.fill()
    ctx.restore()


def via_lateral(ctx, x0, x1, y, p=1.0):
    """Via vista de costat (carril i travesses) que es dibuixa de x0 a x1."""
    xe = x0 + (x1 - x0) * clamp(p)
    if xe <= x0:
        return
    n = int((xe - x0) / 46)
    for i in range(n + 1):
        ctx.rectangle(x0 + i * 46, y + 4, 30, 14); stroke_fill(ctx, WOOD, INK, 2, volum=False)
    ctx.rectangle(x0, y - 4, xe - x0, 10); ctx.set_source_rgb(*INK); ctx.fill()


def via_planta(ctx, x0, x1, y, ample, p=1.0, color=INK, travesses=WOOD):
    """Via vista des de dalt: dos rails separats «ample» px, amb travesses."""
    xe = x0 + (x1 - x0) * clamp(p)
    if xe <= x0:
        return
    n = int((xe - x0) / 50)
    for i in range(n + 1):
        ctx.rectangle(x0 + i * 50, y - ample / 2 - 30, 24, ample + 60); stroke_fill(ctx, travesses, INK, 2, volum=False)
    for s in (-1, 1):
        ctx.rectangle(x0, y + s * ample / 2 - 6, xe - x0, 12); stroke_fill(ctx, color, INK, 2, volum=False)


def aprox(ctx, x, y, s=40, color=INK):
    """El signe ≈ dibuixat (la font del canal no el té). (x, y): centre."""
    for dy in (-s * 0.22, s * 0.22):
        ctx.move_to(x - s * 0.5, y + dy + s * 0.06)
        ctx.curve_to(x - s * 0.2, y + dy - s * 0.25, x + s * 0.1, y + dy + s * 0.3, x + s * 0.5, y + dy - s * 0.08)
    ctx.set_source_rgb(*color); ctx.set_line_width(s * 0.13); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


def silueta(ctx, x, y, s=1.0, color=INK):
    """Figura humana sense cara, en silueta (personatges sense retrat)."""
    observador(ctx, x, y, s, color, inst=False)


def logo_companyia(ctx, x, y, s=1.0, k=1.0):
    """Logotip neutre de la companyia: la locomotora taronja dins d'una placa crema."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * k, s * k)
    ctx.rectangle(-170, -120, 340, 220); stroke_fill(ctx, CREAM, INK, 5, volum=False)
    loco(ctx, 0, 70, 0.38, BRASA, fum=False)
    ctx.restore()


def segell_estat(ctx, x, y, s=1.0, k=1.0, marca="corona"):
    """Segell de l'Estat (sempre el mateix: cera vermella amb corona)."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * k, s * k)
    segell_cera(ctx, 0, 0, 110, 1.0, marca)
    ctx.restore()


def dashed(ctx, pts, color=INK, gruix=6, dash=(14, 14), p=1.0):
    if p <= 0 or len(pts) < 2:
        return
    tot = sum(math.dist(a, b) for a, b in zip(pts, pts[1:])); fins = tot * clamp(p); fet = 0
    ctx.move_to(*pts[0])
    for a, b in zip(pts, pts[1:]):
        l = math.dist(a, b)
        if fet + l >= fins:
            f = (fins - fet) / l if l else 0
            ctx.line_to(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f); break
        ctx.line_to(*b); fet += l
    ctx.set_source_rgb(*color); ctx.set_line_width(gruix); ctx.set_dash(list(dash)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke(); ctx.set_dash([])


# esquemes de costa en longitud i latitud (no són mapes exactes)
IBERIA = [(-9.3, 43.1), (-8.0, 43.75), (-5.0, 43.55), (-1.8, 43.4), (0.7, 42.8), (3.2, 42.4), (3.2, 41.9), (2.2, 41.35),
          (0.9, 41.0), (0.2, 40.2), (-0.3, 39.5), (0.2, 38.8), (-0.7, 37.6), (-2.1, 36.7), (-4.4, 36.7), (-5.6, 36.0),
          (-6.4, 36.8), (-7.4, 37.2), (-8.9, 37.0), (-8.8, 38.7), (-9.5, 38.8), (-8.9, 40.2), (-8.8, 42.0)]
AFRICA_N = [(-5.9, 35.8), (-1.0, 35.2), (10.0, 37.2), (11.0, 33.0), (20.0, 31.0), (32.0, 31.0), (32.0, 5.0), (-8.0, 4.5),
            (-17.0, 14.7), (-16.5, 19.5), (-17.0, 21.0), (-16.0, 24.0), (-13.0, 27.7), (-9.8, 30.0), (-9.6, 32.5),
            (-6.8, 34.0)]
EUROPA = [(-1.8, 43.4), (-1.2, 46.0), (-2.2, 47.1), (-4.7, 48.4), (-1.6, 48.7), (-1.3, 49.7), (1.5, 50.1), (4.0, 51.5),
          (8.5, 54.0), (12.0, 56.0), (20.0, 58.0), (30.0, 60.0), (30.0, 40.0), (20.0, 40.0), (12.0, 44.0), (8.0, 44.0),
          (3.2, 43.1), (3.1, 42.45), (0.7, 42.8)]
AMERICA = [(-97.0, 26.0), (-97.4, 22.0), (-96.0, 19.0), (-94.5, 18.2), (-91.0, 18.6), (-90.4, 21.0), (-87.0, 21.5),
           (-87.6, 18.0), (-88.0, 16.0), (-83.3, 15.0), (-83.6, 11.0), (-77.4, 8.5), (-75.5, 10.5), (-71.6, 12.4),
           (-62.0, 10.7), (-60.0, 8.0), (-50.0, 0.0), (-35.0, -5.0), (-120.0, -5.0), (-120.0, 60.0), (-60.0, 60.0),
           (-60.0, 47.0), (-64.0, 46.0), (-66.9, 44.8), (-70.6, 43.0), (-70.0, 41.6), (-74.0, 40.6), (-75.9, 37.0),
           (-76.0, 35.0), (-80.8, 32.0), (-81.0, 30.0), (-80.1, 26.5), (-81.2, 25.2), (-82.8, 27.8), (-85.0, 29.7),
           (-89.0, 30.2), (-94.0, 29.6), (-97.5, 28.0)]
CUBA = [(-84.9, 21.9), (-82.6, 23.1), (-80.5, 23.1), (-77.5, 21.8), (-75.6, 21.0), (-74.1, 20.2), (-77.7, 19.9),
        (-78.5, 21.5), (-81.0, 22.0), (-83.2, 22.0)]
GB_ = GB
LLOCS4 = {"Barcelona": (2.17, 41.38), "London": (-0.12, 51.5), "Havana": (-82.36, 23.13), "Madrid": (-3.70, 40.42),
          "Mataro": (2.445, 41.54)}


def terres(ctx, P, polis, color=LAND, mar=True):
    if mar:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*SEA, 0.35); ctx.fill()
    ctx.save(); ctx.set_source_rgba(*SEPIA, 0.22); ctx.set_line_width(2)
    for k in range(-40, 41):
        x, _ = P(k * 5.0, 0); ctx.move_to(x, 0); ctx.line_to(x, H)
        _, y = P(0, k * 5.0); ctx.move_to(0, y); ctx.line_to(W, y)
    ctx.stroke(); ctx.restore()
    for pol in polis:
        ctx.move_to(*P(*pol[0]))
        for q in pol[1:]:
            ctx.line_to(*P(*q))
        ctx.close_path(); stroke_fill(ctx, color, INK, 4, volum=False)


def punt(ctx, x, y, nom=None, k=1.0, dx=26, dy=12, mida=36, color=CREAM, esquerra=False):
    if k <= 0:
        return
    ctx.arc(x, y, 14 * spring(clamp(k)), 0, 2 * math.pi); stroke_fill(ctx, color, INK, 4)
    if nom and k > 0.5:
        if esquerra:
            ctx.select_font_face("NOArxiuNegre"); ctx.set_font_size(mida); w = ctx.text_extents(nom)[4]
            text(ctx, nom, x - dx - w, y + dy, mida, INK, centre=False, contorn=CREAM)
        else:
            text(ctx, nom, x + dx, y + dy, mida, INK, centre=False, contorn=CREAM)


def retols(ctx, llista, x, y, mida=54, color=INK):
    """Una sola capa de text: [(inici_absolut, text, color)]; es mostra només l'últim que ha començat."""
    act = None
    for i, (a, s, c) in enumerate(llista):
        if ara() >= a:
            act = (a, s, c)
    if act:
        retol(ctx, act[1], x, y, ara() - act[0], mida, act[2] or color)


# ---------- plans del bloc 5 ----------
Q = lambda f: temps.quan(5, f)


def concessio(ctx, t, d):  # «Per fer un ferrocarril cal una concessió…»
    plec(ctx, 640, 560, 520, 680, spring(clamp(t / 0.4)), -0.03, 10)
    segell_cera(ctx, 640, 790, 90, (t - 0.9) / 1.0)
    q = ara() - Q("un permís de l'Estat")
    if q > 0.3:
        via_lateral(ctx, 1080, 1800, 720, ease((q - 0.3) / 1.4))
        if q > 1.9:
            s = ease((q - 1.9) / 2.5)
            loco(ctx, 1150 + 500 * s, 716, 0.42, BRASA, t, roda=-s * 12)
    retols(ctx, [(Q("el 23 d'agost"), "23 AUGUST 1843", CERA)], 1400, 200)


def roca_londres(ctx, t, d):  # «Josep Maria Roca, un comerciant establert a Londres»
    P = Proj((0.9, 46.3), 92)
    terres(ctx, P, [IBERIA, EUROPA, GB, AFRICA_N])
    (xb, yb), (xl, yl) = P(*LLOCS4["Barcelona"]), P(*LLOCS4["London"])
    s = ease((t - 0.3) / 1.4)
    ctx.move_to(xb, yb); ctx.line_to(xb + (xl - xb) * s, yb + (yl - yb) * s)
    ctx.set_source_rgb(*VERD); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    punt(ctx, xb, yb, "BARCELONA", t / 0.3)
    if s >= 1:
        g = 1 + 0.15 * math.sin(t * 5)
        ctx.arc(xl, yl, 46 * g, 0, 6.3); ctx.set_source_rgba(*VERD, 0.3); ctx.fill()
    punt(ctx, xl, yl, "LONDON", t / 0.3, color=VERD if s >= 1 else CREAM)
    retol(ctx, "ROCA", 1420, 200, t - 1.6, 60, VERD)


def papers(ctx, t, d):  # «És el nom que surt als papers de l'època…»
    ctx.save(); ctx.translate(600, 600); ctx.scale(1.6, 1.6); ctx.translate(-600, -600)
    pila(ctx, 600, 600, 6, t, spring(clamp(t / 0.4)))
    ctx.restore()
    segell(ctx, 600, 470, "ROCA", t - 0.6, 64, CERA, -0.08)
    targeta(ctx, 600, 820, 340, 100, [("1843-1845", INK)], spring(clamp((t - 0.8) / 0.4)), mida=44)
    q = ara() - Q("Alguns relats posteriors")
    if q > 0:
        k = spring(clamp(q / 0.4))
        ctx.save(); ctx.translate(1340, 540); ctx.rotate(0.03); ctx.scale(k, k)
        ctx.rectangle(-190, -250, 380, 500); stroke_fill(ctx, (0.40, 0.46, 0.58), INK, 6)
        ctx.rectangle(-150, -170, 300, 120); stroke_fill(ctx, CREAM, INK, 4, volum=False)
        ctx.rectangle(-190, -250, 34, 500); ctx.set_source_rgba(*INK, 0.3); ctx.fill()
        ctx.restore()
        if k > 0.9:
            text(ctx, "BIADA", 1340 + 5, 452, 54, INK)
            targeta(ctx, 1340, 900, 480, 100, [("LATER ACCOUNTS", INK)], spring(clamp((q - 0.6) / 0.4)), mida=44)


def escriptura(ctx, t, d):  # «El 1845 neix la companyia…» (I19: només la línia de baix, on comença l'escriptura)
    lamina(ctx, "I19.jpg", (0.02, 0.845, 0.98, 1.0), (200, 300, 1520, 400), t, zoom=0.03, d=d)
    retol(ctx, "6 JUNE 1845", 960, 900, t - 0.4, 56, INK)


def accions(ctx, t, d):  # «una societat per accions: cada acció és un tros del capital…»
    x0, y0, n, m, s = 330, 300, 8, 6, 74
    sol = Q("cada acció és un tros")
    q = ara() - sol
    for i in range(n):
        for j in range(m):
            k = spring(clamp((t - 0.05 * (i + j)) / 0.3))
            if i == n - 1 and j == 0 and q > 0:
                continue
            if k > 0:
                quadret(ctx, x0 + i * s, y0 + j * s, (s - 10) * k)
    if q > 0:
        e = ease(q / 0.8)
        x, y = x0 + (n - 1) * s + 640 * e, y0 + 100 * e
        quadret(ctx, x, y, (s - 10) * (1 + 1.6 * e))
        qb = ara() - Q("dona dret a una part")
        for i in range(5):
            qq = qb - 0.2 - i * 0.25
            if qq > 0:
                yy = 820 - 300 * ease(qq / 0.6)
                moneda(ctx, x + 220 + (i % 2) * 40, max(yy, y + 60 + i * 30 - 60), 24)
        if qb > 0:
            ctx.rectangle(1460, 760, 360, 140); stroke_fill(ctx, CREAM, INK, 4, volum=False)
            for i in range(6):
                moneda(ctx, 1520 + i * 48, 830, 22)
    retols(ctx, [(sol - 1.5, "JOINT-STOCK COMPANY", INK), (sol, "SHARE", VERD), (Q("dona dret a una part"), "PROFITS", INK)],
           960, 150)


def cessio(ctx, t, d):  # «Roca li cedeix la concessió, a canvi de dirigir-la i d'una part dels guanys»
    targeta(ctx, 380, 300, 360, 150, [("ROCA", VERD)], spring(clamp(t / 0.4)), mida=60)
    logo_companyia(ctx, 1500, 300, 1.0, spring(clamp((t - 0.2) / 0.4)))
    s = ease((t - 0.6) / 1.2)
    plec(ctx, 560 + 720 * s, 300 - 120 * math.sin(math.pi * s), 140, 180, 1.0, 0.1 - 0.2 * s, 5)
    if s > 0.98:
        segell_cera(ctx, 1290, 330, 34, 1.0, None)
    q = ara() - Q("a canvi de dirigir-la")
    if q > 0:
        # columna de beneficis: fins a la línia del 6 %, i el que passa per sobre
        x, yb, w = 960, 960, 260
        h = 480 * ease(q / 0.8)
        ctx.rectangle(x - w / 2, yb - h, w, h); stroke_fill(ctx, MONEDA, INK, 5)
        if q > 0.9:
            y6 = yb - 300
            ctx.move_to(x - w / 2 - 60, y6); ctx.line_to(x + w / 2 + 60, y6)
            ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.set_dash([16, 12]); ctx.stroke(); ctx.set_dash([])
            text(ctx, "6 %", x - w / 2 - 140, y6 + 16, 44, INK, centre=True)
        if q > 1.4:
            e = ease((q - 1.4) / 1.2)
            sx, sy = x + (380 - x) * e, (yb - 480 + 9) + (400 - (yb - 480 + 9)) * e
            ctx.rectangle(sx - 30, sy, 60, 18 * 1.0); stroke_fill(ctx, MONEDA, INK, 4)
            retol(ctx, "10 %", sx + 170, sy + 70, q - 1.6, 48, VERD)


def deu_mil(ctx, t, d):  # «De les deu mil accions, la meitat són per a accionistes britànics…»
    meitat = Q("la meitat són per a")
    gali = Q("Segons la historiadora Roser")
    qm, qg = ara() - meitat, ara() - gali
    x0, y0, s = 260, 250, 6.0          # 100 × 100 = 10.000 quadradets
    k = ease(t / 0.8)
    em = ease((qm - 0.4) / 1.4) if qm > 0 else 0.0
    files = int(100 * k)
    if files:
        ctx.rectangle(x0, y0, 50 * s, files * s); ctx.set_source_rgb(*CREAM); ctx.fill()
        ctx.rectangle(x0 + 50 * s + 700 * em, y0, 50 * s, files * s)
        ctx.set_source_rgb(*(VERD if qm > 0 else CREAM)); ctx.fill()
        ctx.set_source_rgba(*INK, 0.55); ctx.set_line_width(1.2)
        for i in range(101):
            xx = x0 + i * s + (700 * em if i > 50 else 0)
            ctx.move_to(xx, y0); ctx.line_to(xx, y0 + files * s)
            if i == 50 and em > 0:
                ctx.move_to(xx + 700 * em, y0); ctx.line_to(xx + 700 * em, y0 + files * s)
        for j in range(files + 1):
            ctx.move_to(x0, y0 + j * s); ctx.line_to(x0 + 50 * s, y0 + j * s)
            ctx.move_to(x0 + 50 * s + 700 * em, y0 + j * s); ctx.line_to(x0 + 100 * s + 700 * em, y0 + j * s)
        ctx.stroke()
        for xx in (x0, x0 + 50 * s + 700 * em):
            ctx.rectangle(xx, y0, 50 * s, files * s); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    if qm > 0:
        targeta(ctx, 1500, 880, 380, 120, [("LONDON", VERD)], spring(clamp((qm - 1.0) / 0.4)), mida=46)
    if qg > 0:   # les accions britàniques es tornen eines dels constructors
        for i in range(4):
            for j in range(8):
                qq = qg - 0.3 - (i + j) * 0.08
                if qq > 0:
                    cx, cy = x0 + 50 * s + 700 * em + 37 + i * 75, y0 + 37 + j * 75
                    ctx.rectangle(cx - 37, cy - 37, 75, 75); ctx.set_source_rgb(*CREAM); ctx.fill()
                    pic_pala(ctx, cx, cy, 0.55 * spring(clamp(qq / 0.3)), VERD)
    retols(ctx, [(0.0, "10,000", INK), (meitat, "5,000", VERD), (gali + 0.6, "BUILDERS", VERD)], 960, 140)


NOMS_JUNTA = ["RAMON MARESCH", "MIQUEL BIADA", "FRANCESC VIÑAS", "JOSEP RIBAS", "RAFAEL SABADELL", "JOSEP MARGARIT"]


def junta(ctx, t, d):  # «Biada és un dels sis directius…» (cap nom s'il·lumina)
    targeta(ctx, 960, 580, 900, 640, [(n, INK) for n in NOMS_JUNTA], spring(clamp(t / 0.4)), mida=50, gir=-0.01)
    retol(ctx, "6 DIRECTORS", 960, 150, t - 0.5, 54, INK)


def muralla(ctx, y, k=1.0):
    """Silueta dibuixada de la Barcelona emmurallada (esquema, no és una vista exacta)."""
    import random
    rnd = random.Random(12)
    ctx.save(); ctx.translate(0, (1 - k) * 300)
    x = 120
    while x < 1800:   # teulades i campanars
        w = 60 + rnd.random() * 90; h = 60 + rnd.random() * 110
        ctx.rectangle(x, y - 120 - h, w, h + 40); stroke_fill(ctx, (0.80, 0.72, 0.58), INK, 3, volum=False)
        if rnd.random() < 0.15:
            ctx.rectangle(x + w / 2 - 18, y - 120 - h - 120, 36, 120); stroke_fill(ctx, (0.80, 0.72, 0.58), INK, 3, volum=False)
            ctx.move_to(x + w / 2 - 26, y - 240 - h); ctx.line_to(x + w / 2, y - 290 - h); ctx.line_to(x + w / 2 + 26, y - 240 - h)
            ctx.close_path(); stroke_fill(ctx, SEPIA, INK, 3, volum=False)
        x += w
    ctx.rectangle(100, y - 120, 1720, 160); stroke_fill(ctx, (0.74, 0.64, 0.50), INK, 5, volum=False)
    for i in range(43):
        ctx.rectangle(100 + i * 40, y - 150, 22, 30); stroke_fill(ctx, (0.74, 0.64, 0.50), INK, 3, volum=False)
    for tx in (160, 700, 1240, 1760):
        ctx.rectangle(tx - 60, y - 220, 120, 260); stroke_fill(ctx, (0.70, 0.60, 0.46), INK, 5, volum=False)
    ctx.restore()


def reparteix(ctx, t, d):  # «El 1846 encara en queden més de dues mil cinc-centes…»
    muralla(ctx, 1000, ease(t / 0.8))
    rep = Q("i se les reparteixen")
    q = ara() - rep
    e = ease((q - 0.2) / 1.4) if q > 0 else 0.0
    for n in range(60):
        i, j = n % 12, n // 12
        x0, y0 = 960 + (i - 5.5) * 46, 330 + j * 46
        px, py = 210 + i * 136, 700 - j * 34
        x, y = x0 + (px - x0) * e, y0 + (py - y0) * e
        k = spring(clamp((t - 0.6 - n * 0.01) / 0.3))
        if k > 0:
            quadret(ctx, x, y, 38 * k, CREAM, 3)
    retols(ctx, [(0.0, "1846", INK), (Q("encara en queden"), "2,568", INK), (rep + 0.3, "BARCELONA MERCHANTS", INK)],
           960, 150)


def pregunta_america(ctx, t, d):  # «Quina part del capital venia de fortunes fetes a Amèrica?»
    P = Proj((-40.0, 32.0), 15.5)
    terres(ctx, P, [AMERICA, CUBA, IBERIA, EUROPA, AFRICA_N, GB])
    (xh, yh), (xb, yb) = P(*LLOCS4["Havana"]), P(*LLOCS4["Barcelona"])
    pts = []
    for i in range(41):
        u = i / 40
        pts.append((xh + (xb - xh) * u, yh + (yb - yh) * u - 260 * math.sin(math.pi * u)))
    dashed(ctx, pts, VERD, 8, (4, 18), ease((t - 0.2) / 1.4))
    punt(ctx, xh, yh, "HAVANA", t / 0.3, esquerra=True, dy=50, dx=-60)
    punt(ctx, xb, yb, "BARCELONA", t / 0.3, dx=-40, dy=56)
    pregunta(ctx, (xh + xb) / 2, (yh + yb) / 2 - 300, 220, t - 1.4, BRASA)
    q = ara() - Q("Cap de les fonts")
    if q > 0:
        for i in range(4):
            qq = q - 0.2 - i * 0.2
            if qq > 0:
                full(ctx, 1260 + i * 130, 880, 110, 150, 4, spring(clamp(qq / 0.3)), 0.05 * (i - 1.5))
        retol(ctx, "NOT QUANTIFIED", 1450, 720, q - 1.2, 44, INK)


ANCORES = [("", concessio), ("Josep Maria Roca", roca_londres), ("És el nom que surt", papers),
           ("El 1845 neix", escriptura), ("una societat per accions", accions), ("Roca li cedeix", cessio),
           ("De les deu mil", deu_mil), ("Biada és un dels sis", junta), ("El 1846 encara", reparteix),
           ("Quina part del capital", pregunta_america)]

if __name__ == "__main__":
    executa(5, ANCORES, "b05")
