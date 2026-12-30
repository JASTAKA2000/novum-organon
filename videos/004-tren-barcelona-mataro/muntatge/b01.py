"""Bloc 1. Dues preguntes en una frase.

Aquest fitxer també té les peces que fan servir els blocs 2, 3 i 4 (colors del vídeo, mapa de l'Atlàntic I13,
locomotora Mataró, plec del dictamen, targeta de personatge i figures neutres). Els altres blocs fan
`from b01 import *`.
"""
from escenes import *

# ---------- colors del vídeo 004 (guió: verd de mar i taronja de brasa) ----------
VERD = (0.13, 0.50, 0.46)        # verd de mar: la línia del viatge, les accions
BRASA = (0.86, 0.36, 0.13)       # taronja de brasa: la locomotora Mataró
VERD_CLAR = (0.62, 0.80, 0.74)   # terres ressaltades al mapa
CEL_POSTA = (0.97, 0.82, 0.64)   # cel a contrallum (pla, sense degradat)
GRIS = (0.80, 0.76, 0.68)        # terres que no compten

# ---------- mapa de l'Atlàntic (I13), en longitud i latitud aproximades: no és un mapa exacte ----------
EUROPA = [(3.2, 42.4), (3.2, 43.1), (4.8, 43.4), (6.5, 43.1), (7.6, 43.8), (9.0, 44.4), (10.5, 43.8), (12.5, 44.2),
          (13.6, 45.6), (16.0, 44.0), (19.5, 41.8), (24.0, 40.0), (24.0, 58.0), (14.0, 58.0), (14.0, 54.2),
          (10.0, 54.2), (8.5, 53.6), (7.0, 53.5), (4.5, 52.5), (3.5, 51.3), (1.6, 50.9), (1.5, 50.1), (-1.3, 49.7),
          (-1.6, 48.7), (-4.7, 48.4), (-2.2, 47.1), (-1.2, 46.0), (-1.8, 43.4), (-8.0, 43.7), (-9.3, 43.0),
          (-8.8, 41.0), (-9.5, 39.4), (-8.8, 38.7), (-8.9, 37.0), (-7.4, 37.2), (-6.3, 36.8), (-5.6, 36.0),
          (-2.1, 36.7), (-0.8, 37.6), (0.2, 38.7), (-0.3, 39.5), (0.6, 40.6), (2.2, 41.35), (3.2, 41.9)]
ESPANYA = [(-1.8, 43.4), (-8.0, 43.7), (-9.3, 43.0), (-8.9, 42.1), (-8.2, 42.1), (-6.2, 41.6), (-6.9, 41.0),
           (-6.9, 40.2), (-7.0, 39.6), (-7.5, 39.6), (-7.0, 38.9), (-7.3, 38.2), (-7.5, 37.2), (-6.3, 36.8),
           (-5.6, 36.0), (-2.1, 36.7), (-0.8, 37.6), (0.2, 38.7), (-0.3, 39.5), (0.6, 40.6), (2.2, 41.35),
           (3.2, 41.9), (3.2, 42.4), (1.7, 42.5)]
MALLORCA = [(2.35, 39.55), (3.1, 39.95), (3.45, 39.7), (3.0, 39.3)]
GB_ = [(1.4, 51.2), (0.9, 50.8), (-1.5, 50.6), (-3.5, 50.3), (-5.7, 50.0), (-4.2, 51.2), (-3.0, 51.5), (-4.7, 51.7),
       (-4.5, 52.9), (-3.0, 53.4), (-3.2, 54.0), (-3.4, 54.9), (-5.0, 55.0), (-5.6, 56.5), (-5.0, 58.6), (-3.0, 58.6),
       (-2.0, 57.6), (-1.6, 55.6), (-0.1, 54.1), (0.2, 53.4), (1.7, 52.7), (1.6, 51.9)]
IRLANDA = [(-6.0, 52.2), (-6.2, 53.9), (-5.5, 54.6), (-6.5, 55.3), (-8.2, 55.2), (-10.0, 54.2), (-10.0, 52.0),
           (-9.5, 51.5), (-8.0, 51.6)]
AFRICA = [(-5.9, 35.8), (-2.0, 35.1), (3.0, 36.8), (10.0, 37.2), (11.0, 35.5), (10.0, 33.8), (20.0, 32.0),
          (24.0, 32.0), (24.0, -5.0), (10.0, -5.0), (9.5, 2.0), (9.0, 4.0), (5.0, 4.3), (0.0, 5.5), (-4.0, 5.2),
          (-7.5, 4.4), (-11.5, 6.9), (-13.3, 9.5), (-15.0, 11.0), (-16.7, 12.4), (-17.4, 14.7), (-16.5, 16.5),
          (-16.0, 19.0), (-17.0, 21.0), (-16.0, 23.8), (-14.5, 26.0), (-13.0, 27.7), (-9.8, 30.0), (-9.6, 32.5),
          (-8.5, 33.3), (-6.8, 34.1)]
AMERICA = [(-110.0, 60.0), (-64.0, 60.0), (-60.0, 55.0), (-56.0, 52.0), (-60.0, 48.0), (-66.0, 45.0), (-70.0, 43.5),
           (-70.0, 41.6), (-74.0, 40.5), (-75.5, 38.0), (-76.0, 35.0), (-78.0, 33.8), (-81.0, 31.5), (-80.2, 27.0),
           (-80.4, 25.2), (-81.8, 26.0), (-82.7, 28.0), (-84.0, 30.0), (-87.0, 30.4), (-89.5, 30.2), (-90.5, 29.2),
           (-94.0, 29.6), (-97.3, 27.5), (-97.6, 22.0), (-95.0, 18.6), (-91.5, 18.5), (-90.4, 21.0), (-87.0, 21.5),
           (-87.5, 18.5), (-88.3, 16.0), (-84.0, 15.8), (-83.2, 15.0), (-83.5, 11.0), (-81.5, 9.0), (-79.5, 9.4),
           (-77.5, 8.5), (-76.0, 9.5), (-75.0, 11.0), (-72.0, 11.8), (-71.6, 10.9), (-71.0, 11.5), (-70.0, 12.2),
           (-68.0, 10.6), (-64.0, 10.6), (-62.0, 10.7), (-60.5, 8.5), (-57.0, 6.0), (-52.0, 5.0), (-50.0, 2.0),
           (-45.0, -2.0), (-110.0, -2.0)]
CUBA = [(-84.95, 21.86), (-84.4, 22.4), (-83.9, 22.75), (-83.3, 22.95), (-82.8, 23.0), (-82.4, 23.15), (-81.9, 23.15),
        (-81.55, 23.05), (-81.2, 23.2), (-80.5, 23.0), (-79.8, 22.75), (-79.0, 22.6), (-78.0, 22.3), (-77.2, 21.7),
        (-76.0, 21.15), (-75.0, 20.7), (-74.15, 20.25), (-74.6, 20.0), (-75.8, 19.95), (-77.0, 19.9), (-77.7, 19.85),
        (-77.3, 20.4), (-77.8, 20.8), (-78.5, 21.5), (-79.5, 21.65), (-80.4, 22.05), (-81.2, 22.1), (-81.8, 22.25),
        (-82.0, 22.65), (-82.6, 22.7), (-83.1, 22.4), (-83.9, 22.1), (-84.5, 21.8)]
ESPANYOLA = [(-74.5, 19.8), (-72.8, 19.9), (-71.0, 19.9), (-68.4, 18.6), (-68.9, 18.2), (-71.4, 17.6), (-72.8, 18.1),
             (-74.4, 18.3)]
JAMAICA = [(-78.3, 18.4), (-76.2, 18.0), (-77.0, 17.7), (-78.2, 18.2)]
PUERTO_RICO = [(-67.2, 18.5), (-65.6, 18.4), (-65.6, 18.0), (-67.2, 17.95)]

LLOCS4 = {"Mataro": (2.44, 41.54), "Barcelona": (2.17, 41.38), "Havana": (-82.36, 23.13), "Maracaibo": (-71.64, 10.65),
          "London": (-0.12, 51.5), "Madrid": (-3.70, 40.42), "Bejucal": (-82.39, 22.93), "Guines": (-82.03, 22.84)}
NOMS4 = {"Mataro": "MATARÓ", "Havana": "HAVANA", "Maracaibo": "MARACAIBO", "London": "LONDON", "Madrid": "MADRID",
         "Barcelona": "BARCELONA", "Bejucal": "BEJUCAL", "Guines": "GÜINES"}

P_ATL = Proj((-37.0, 31.5), 22.0)     # Atlàntic sencer: de Cuba a Londres


def poligon(ctx, P, punts, color, gruix=4):
    ctx.move_to(*P(*punts[0]))
    for q in punts[1:]:
        ctx.line_to(*P(*q))
    ctx.close_path(); ctx.set_line_join(cairo.LINE_JOIN_ROUND); stroke_fill(ctx, color, INK, gruix, volum=False)


def mapa_atl(ctx, P=P_ATL, espanya=None, colonies=None, gruix=4):
    """Mapa esquemàtic de l'Atlàntic (I13). espanya/colonies: color de la península i de Cuba i Puerto Rico."""
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgb(0.86, 0.89, 0.88); ctx.fill()       # mar pla, de paper
    ctx.save(); ctx.set_source_rgba(*SEPIA, 0.25); ctx.set_line_width(2)
    for lon in range(-120, 40, 10):
        x, _ = P(lon, 0); ctx.move_to(x, 0); ctx.line_to(x, H)
    for lat in range(-10, 70, 10):
        _, y = P(0, lat); ctx.move_to(0, y); ctx.line_to(W, y)
    ctx.stroke(); ctx.restore()
    for terra_ in (AMERICA, AFRICA, EUROPA, GB_, IRLANDA, ESPANYOLA, JAMAICA):
        poligon(ctx, P, terra_, LAND, gruix)
    poligon(ctx, P, ESPANYA, espanya or LAND, gruix); poligon(ctx, P, MALLORCA, espanya or LAND, gruix)
    poligon(ctx, P, CUBA, colonies or LAND, gruix); poligon(ctx, P, PUERTO_RICO, colonies or LAND, gruix)


def lloc(ctx, P, nom, q=1.0, color=CREAM, etiqueta=True, dx=26, dy=12, mida=36, r=13):
    """Punt d'un lloc al mapa, que apareix amb un rebot (q 0-1); torna on és."""
    x, y = P(*LLOCS4[nom])
    if q <= 0:
        return x, y
    ctx.arc(x, y, r * spring(q / 0.3), 0, 2 * math.pi); stroke_fill(ctx, color, INK, 4)
    if etiqueta and q > 0.3:
        e = text(ctx, NOMS4[nom], x + dx, y + dy, mida, INK, centre=False, contorn=CREAM) if dx >= 0 else None
        if dx < 0:
            ctx.select_font_face("NOArxiuNegre"); ctx.set_font_size(mida)
            w = ctx.text_extents(NOMS4[nom])[4]
            text(ctx, NOMS4[nom], x + dx - w, y + dy, mida, INK, centre=False, contorn=CREAM)
    return x, y


def arc_punts(a, b, alt=0.25, n=40):
    """Punts d'una corba suau de a a b (alt: quant s'aixeca, en fracció de la distància)."""
    (xa, ya), (xb, yb) = a, b
    mx, my = (xa + xb) / 2, (ya + yb) / 2
    dx, dy = xb - xa, yb - ya
    cx, cy = mx + dy * alt, my - dx * alt
    pts = []
    for i in range(n + 1):
        s = i / n
        pts.append(((1 - s) ** 2 * xa + 2 * (1 - s) * s * cx + s * s * xb, (1 - s) ** 2 * ya + 2 * (1 - s) * s * cy + s * s * yb))
    return pts


def traca(ctx, pts, p, color=VERD, gruix=10, guions=None):
    """Dibuixa la fracció p d'una polilínia. Torna el punt final."""
    p = clamp(p)
    if p <= 0:
        return pts[0]
    n = len(pts) - 1
    seg = p * n; i = min(int(seg), n - 1); f = seg - i
    ctx.move_to(*pts[0])
    for q in pts[1:i + 1]:
        ctx.line_to(*q)
    fx, fy = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f
    ctx.line_to(fx, fy)
    ctx.set_source_rgb(*color); ctx.set_line_width(gruix); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    if guions:
        ctx.set_dash(guions)
    ctx.stroke(); ctx.set_dash([])
    return fx, fy


# ---------- la locomotora Mataró (taronja de brasa, de perfil, tipus Crewe) ----------
def roda(ctx, x, y, r, ang, color=INK):
    ctx.arc(x, y, r, 0, 2 * math.pi); stroke_fill(ctx, (0.30, 0.24, 0.20), INK, max(3, r * 0.08), volum=False)
    ctx.arc(x, y, r * 0.8, 0, 2 * math.pi); ctx.set_source_rgb(*BRASA); ctx.set_line_width(max(2, r * 0.06)); ctx.stroke()
    for i in range(8 if r > 60 else 6):
        a = ang + i * math.pi / (4 if r > 60 else 3)
        ctx.move_to(x, y); ctx.line_to(x + r * 0.8 * math.cos(a), y + r * 0.8 * math.sin(a))
    ctx.set_source_rgb(*CREAM); ctx.set_line_width(max(2, r * 0.07)); ctx.stroke()
    ctx.arc(x, y, r * 0.16, 0, 2 * math.pi); stroke_fill(ctx, BRASA, INK, 3, volum=False)


def locomotora(ctx, x, y, s, t, color=BRASA, vel=1.0):
    """La Mataró de perfil, mirant a la dreta. (x, y): punt de contacte amb el rail, al centre. s=1: 520 px de llarg."""
    if s <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ang = t * 3.0 * vel
    ctx.rectangle(-250, -78, 510, 26); stroke_fill(ctx, (0.30, 0.24, 0.20), INK, 5, volum=False)        # bastidor
    ctx.rectangle(-215, -265, 22, 190); stroke_fill(ctx, CREAM, INK, 5, volum=False)                     # paravents
    ctx.rectangle(-195, -215, 60, 140); stroke_fill(ctx, color, INK, 5)                                  # caixa de foc
    ctx.move_to(-140, -190); ctx.line_to(205, -190); ctx.line_to(205, -80); ctx.line_to(-140, -80); ctx.close_path()
    stroke_fill(ctx, color, INK, 6)                                                                    # caldera
    for bx in (-60, 40, 130):
        ctx.move_to(bx, -190); ctx.line_to(bx, -80); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(200, -200, 45, 125); stroke_fill(ctx, (0.30, 0.24, 0.20), INK, 5, volum=False)        # caixa de fums
    ctx.rectangle(206, -330, 30, 132); stroke_fill(ctx, INK, INK, 4, volum=False)                       # xemeneia
    ctx.rectangle(196, -346, 50, 18); stroke_fill(ctx, INK, INK, 4, volum=False)
    ctx.move_to(10, -190); ctx.arc(40, -190, 30, math.pi, 2 * math.pi); ctx.close_path(); stroke_fill(ctx, GOLD, INK, 4)  # dom
    ctx.move_to(-95, 0 - 95); ctx.arc(10, -95, 105, math.pi, 2 * math.pi); ctx.close_path(); stroke_fill(ctx, color, INK, 5)  # cobreroda
    roda(ctx, -165, -52, 52, ang * 1.8)
    roda(ctx, 165, -52, 52, ang * 1.8)
    roda(ctx, 10, -95, 95, ang)
    bx, by = 10 + 55 * math.cos(ang), -95 + 55 * math.sin(ang)                                          # biela
    ctx.move_to(bx, by); ctx.line_to(210, -110); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    for yy in (-70, -50):
        ctx.rectangle(256, yy - 8, 22, 16); stroke_fill(ctx, INK, INK, 2, volum=False)                  # topalls
    ctx.restore()


def bufada(ctx, x, y, r, a=1.0):
    if r <= 1 or a <= 0.01:
        return
    ctx.save(); ctx.push_group()
    for dx, dy, k in ((0, 0, 1.0), (-r * 0.6, r * 0.2, 0.7), (r * 0.6, r * 0.25, 0.65)):
        ctx.arc(x + dx, y + dy, r * k, 0, 2 * math.pi); stroke_fill(ctx, CREAM, INK, 4, volum=False)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()


def fum(ctx, x, y, s, t, n=6, vent=-1.0):
    """Bufades de fum que surten de la xemeneia (x, y) i se'n van cap enrere."""
    for i in range(n):
        f = ((t * 0.9 + i / n) % 1.0)
        bufada(ctx, x + vent * f * 320 * s, y - 40 * s - f * 160 * s, (22 + 50 * f) * s, 1 - f ** 2)


# ---------- plec del dictamen (crema amb segell sèpia), targeta de personatge, figures neutres ----------
def plec(ctx, x, y, w, h, k=1.0, llum=0.0, obert=0.0, gir=-0.03, segell_=True):
    """Plec de paper tancat (obert=0) o desplegat (obert=1). llum 0-1: el segell s'il·lumina (quan parla)."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.rotate(gir); ctx.scale(k, k)
    ctx.rectangle(-w / 2, -h / 2, w, h); stroke_fill(ctx, CREAM, INK, 5)
    if obert < 0.5:
        ctx.move_to(-w / 2, -h / 2); ctx.line_to(0, h * 0.05); ctx.line_to(w / 2, -h / 2)
        ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        for i in range(3):
            yy = h * 0.18 + i * h * 0.09
            ctx.move_to(-w * 0.3, yy); ctx.line_to(w * (0.3 - 0.12 * (i % 2)), yy)
        ctx.set_source_rgba(*SEPIA, 0.8); ctx.set_line_width(5); ctx.stroke()
        sx, sy = 0, h * 0.05
    else:
        ctx.move_to(0, -h / 2); ctx.line_to(0, h / 2); ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(3); ctx.stroke()
        sx, sy = w * 0.36, h * 0.36
    if segell_:
        if llum > 0.02:
            for j in range(3):
                ctx.arc(sx, sy, 46 + 18 * j + 30 * llum, 0, 2 * math.pi)
                ctx.set_source_rgba(*GOLD, 0.35 * llum * (1 - j / 3)); ctx.set_line_width(8); ctx.stroke()
        c = tuple(SEPIA[i] + (GOLD[i] - SEPIA[i]) * clamp(llum) for i in range(3))
        ctx.arc(sx, sy, 42, 0, 2 * math.pi); stroke_fill(ctx, c, INK, 4)
        ctx.arc(sx, sy, 26, 0, 2 * math.pi); ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def targeta_nom(ctx, x, y, nom, any_, k=1.0, w=None, mida=46):
    """Targeta de paper d'època amb el nom i l'any del personatge (sense retrat)."""
    if k <= 0.01:
        return
    ctx.select_font_face("NOArxiuNegre"); ctx.set_font_size(mida)
    tw = ctx.text_extents(f"{nom} · {any_}")[4]
    targeta(ctx, x, y, w or tw + 90, mida * 2.4, [(f"{nom} · {any_}", INK)], k, mida=mida)


def persona(ctx, x, y, s=1.0, color=SEPIA, a=1.0):
    """Figura neutra de pictograma, sense cara ni trets. (x, y): peus."""
    if s <= 0.01 or a <= 0.01:
        return
    ctx.save(); ctx.push_group(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, -150, 26, 0, 2 * math.pi); stroke_fill(ctx, color, INK, 4, volum=False)
    ctx.move_to(-34, -118); ctx.line_to(34, -118); ctx.line_to(42, 0); ctx.line_to(-42, 0); ctx.close_path()
    stroke_fill(ctx, color, INK, 4, volum=False)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()


# ---------- icones ----------
def ic_segell(ctx, x, y, r, k=1.0, color=SEPIA):
    """Segell de l'Estat (sense escut concret): disc dentat amb una corona esquemàtica."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    n = 24
    for i in range(n + 1):
        a = 2 * math.pi * i / n; rr = r if i % 2 == 0 else r * 0.9
        (ctx.move_to if i == 0 else ctx.line_to)(rr * math.cos(a), rr * math.sin(a))
    ctx.close_path(); stroke_fill(ctx, color, INK, 4)
    ctx.move_to(-r * 0.45, r * 0.2); ctx.line_to(-r * 0.45, -r * 0.2); ctx.line_to(-r * 0.22, 0); ctx.line_to(0, -r * 0.35)
    ctx.line_to(r * 0.22, 0); ctx.line_to(r * 0.45, -r * 0.2); ctx.line_to(r * 0.45, r * 0.2); ctx.close_path()
    stroke_fill(ctx, GOLD, INK, 3, volum=False)
    ctx.restore()


def ic_monedes(ctx, x, y, r, k=1.0, n=4):
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    for i in range(n):
        ctx.save(); ctx.translate(0, -i * r * 0.32); ctx.scale(1, 0.38)
        ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.restore(); stroke_fill(ctx, GOLD, INK, 4, volum=False)
    ctx.restore()


def ic_compas(ctx, x, y, r, k=1.0):
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ctx.move_to(0, -r); ctx.line_to(-r * 0.55, r); ctx.move_to(0, -r); ctx.line_to(r * 0.55, r)
    ctx.move_to(-r * 0.3, r * 0.1); ctx.line_to(r * 0.3, r * 0.1)
    ctx.set_source_rgb(*INK); ctx.set_line_width(r * 0.14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.arc(0, -r, r * 0.16, 0, 2 * math.pi); stroke_fill(ctx, GOLD, INK, 3, volum=False)
    ctx.restore()


def ic_bitllet(ctx, x, y, r, k=1.0):
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.12); ctx.scale(k, k)
    ctx.rectangle(-r, -r * 0.55, 2 * r, 1.1 * r); stroke_fill(ctx, CREAM, INK, 4, volum=False)
    ctx.move_to(r * 0.45, -r * 0.55); ctx.line_to(r * 0.45, r * 0.55); ctx.set_dash([6, 6]); ctx.set_source_rgb(*INK)
    ctx.set_line_width(3); ctx.stroke(); ctx.set_dash([])
    for i in range(2):
        ctx.move_to(-r * 0.75, -r * 0.15 + i * r * 0.3); ctx.line_to(r * 0.25, -r * 0.15 + i * r * 0.3)
    ctx.set_source_rgb(*VERD); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


def ic_carro(ctx, x, y, r, k=1.0):
    """Carro buit de traginer (qui hi perd)."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ctx.rectangle(-r, -r * 0.55, 1.6 * r, r * 0.55); stroke_fill(ctx, WOOD, INK, 4, volum=False)
    ctx.move_to(r * 0.6, -r * 0.3); ctx.line_to(r * 1.2, -r * 0.15); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.arc(-r * 0.2, r * 0.05, r * 0.42, 0, 2 * math.pi); stroke_fill(ctx, WOOD, INK, 4, volum=False)
    for i in range(6):
        a = i * math.pi / 3
        ctx.move_to(-r * 0.2, r * 0.05); ctx.line_to(-r * 0.2 + r * 0.4 * math.cos(a), r * 0.05 + r * 0.4 * math.sin(a))
    ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def pedestal(ctx, x, y, s=1.0, color=INK, k=1.0):
    """Pedestal sense escultura (no es reprodueix l'obra de 1948). (x, y): base."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s * k)
    ctx.rectangle(-150, -60, 300, 60); ctx.rectangle(-110, -300, 220, 240); ctx.rectangle(-135, -330, 270, 30)
    ctx.set_source_rgb(*color); ctx.fill()
    ctx.restore()


# ====================== plans del bloc 1 ======================
def interrogant_punts(cx, cy, R):
    """Punts al llarg d'un signe d'interrogació (per al fum): arc, tija i punt."""
    pts = []
    for i in range(9):
        a = math.radians(160 - i * 220 / 8)
        pts.append((cx + R * math.cos(a), cy - R * math.sin(a)))
    pts += [(cx + R * 0.15, cy + R * 0.85), (cx, cy + R * 1.35), (cx, cy + R * 2.0)]
    return pts


def fum_pregunta(ctx, t, d):  # «El 1948, per al centenari del tren…» (0-5 s: la pregunta del vídeo)
    ctx.rectangle(0, 660, W, H); omple_mar(ctx)
    ctx.move_to(0, 640); ctx.line_to(W, 600); ctx.line_to(W, 700); ctx.line_to(0, 740); ctx.close_path()
    stroke_fill(ctx, LAND, INK, 5, volum=False)                                    # la costa
    for k in range(3):
        yy = 790 + k * 95
        ctx.move_to(-20, yy)
        for xx in range(-20, W + 40, 40):
            ctx.line_to(xx, yy + 7 * math.sin(xx / 70 + t * 2 + k))
        ctx.set_source_rgba(*INK, 0.35); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(0, 690); ctx.line_to(W, 650); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()  # via
    for i in range(40):
        xx = i * 52; yy = 690 - 40 * xx / W
        ctx.move_to(xx, yy - 6); ctx.line_to(xx + 8, yy + 10); ctx.set_line_width(5); ctx.stroke()
    lx = -300 + 1100 * ease(t / 2.4)
    ly = 690 - 40 * lx / W
    s = 0.85
    ctx.save(); ctx.translate(lx, ly); ctx.rotate(-math.atan2(40, W)); ctx.translate(-lx, -ly)
    locomotora(ctx, lx, ly, s, t, vel=1.4 - ease(t / 2.6))
    ctx.restore()
    cx, cy = lx + 220 * s, ly - 346 * s
    # les bufades fan cua darrere la xemeneia i després dibuixen un interrogant
    pts = interrogant_punts(1300, 190, 120)
    q = ease((t - 1.1) / 1.6)
    for i, (px, py) in enumerate(pts):
        f = i / len(pts)
        tx, ty = cx - 60 - f * 700, cy - 30 - 80 * math.sin(f * 3)
        x = tx + (px - tx) * q; y = ty + (py - ty) * q
        r = (24 + 18 * f) * (1 - q) + (30 if i < len(pts) - 1 else 40) * q
        bufada(ctx, x, y, r, clamp((t - f * 0.9) / 0.3))


def monument(ctx, t, d):  # «…davant de l'estació de Mataró s'inaugura un monument…»
    z = 1 + 0.05 * ease(t / d)
    ctx.save(); ctx.translate(960, 540); ctx.scale(z, z); ctx.translate(-960, -540)
    ctx.rectangle(-100, -100, W + 200, H + 200); ctx.set_source_rgb(*CEL_POSTA); ctx.fill()
    ctx.arc(1560, 560, 150, 0, 2 * math.pi); ctx.set_source_rgb(0.99, 0.92, 0.78); ctx.fill()       # sol baix
    # l'estació, en silueta (edifici baix amb una marquesina)
    ctx.rectangle(-100, 520, 1300, 300); ctx.rectangle(-100, 470, 640, 60)
    ctx.move_to(600, 520); ctx.line_to(900, 460); ctx.line_to(1200, 520); ctx.close_path()
    ctx.rectangle(1200, 600, 900, 220)
    ctx.set_source_rgb(0.62, 0.48, 0.38); ctx.fill()
    for i in range(8):
        ctx.rectangle(60 + i * 140, 600, 60, 110); ctx.set_source_rgb(*CEL_POSTA); ctx.fill()
    ctx.rectangle(-100, 820, W + 200, 400); ctx.set_source_rgb(*INK); ctx.fill()                   # terra
    pedestal(ctx, 1150, 840, 1.25, INK, spring(clamp((t - 0.3) / 0.5)))
    ctx.restore()
    retol(ctx, "MATARÓ, 1948", 330, 150, t - 0.6, 56, INK)


CITA_A = "« el insigne Creador"
CITA_B = " del primer ferrocarril español »"
TINTA_PETITA = (0.45, 0.36, 0.26)


def _tros(ctx, w, tall_dreta, tall_esq, sep):
    """Contorn d'un tros de cinta; el costat tallat fa zig-zag."""
    ctx.move_to(-w / 2, -60); ctx.line_to(w / 2, -60)
    if tall_dreta:
        for i in range(7):
            ctx.line_to(w / 2 + (16 if i % 2 == 0 else 0) * sep, -60 + 120 * (i + 1) / 7)
    else:
        ctx.line_to(w / 2, 60)
    ctx.line_to(-w / 2, 60)
    if tall_esq:
        for i in range(7):
            ctx.line_to(-w / 2 + (16 if i % 2 == 0 else 0) * sep, 60 - 120 * (i + 1) / 7)
    ctx.close_path(); stroke_fill(ctx, CREAM, INK, 5, volum=False)


def cinta(ctx, t, d):  # «El president de la comissió del centenari el presenta com…»
    mida = 58
    ctx.select_font_face("NOArxiuNegre"); ctx.set_font_size(mida)
    wa, wb = ctx.text_extents(CITA_A)[4], ctx.text_extents(CITA_B)[4]
    marge = 50
    x0 = 960 - (wa + wb) / 2
    q = ara() - temps.quan(1, "Aquesta frase")            # «Aquesta frase amaga dues preguntes»: la cinta es parteix
    sep = ease(q / 0.9) if q > 0 else 0.0
    k = spring(clamp(t / 0.5))
    if sep <= 0:
        ctx.save(); ctx.translate(960, 520); ctx.rotate(-0.015); ctx.scale(k, k)
        ww = wa + wb + 2 * marge
        ctx.rectangle(-ww / 2, -60, ww, 120); stroke_fill(ctx, CREAM, INK, 5, volum=False)
        text(ctx, CITA_A + CITA_B, 0, mida * 0.36, mida, INK)
        ctx.restore()
        if k > 0.9:
            text(ctx, "LA VANGUARDIA, 1948", 960, 670, 40, TINTA_PETITA)
        return
    trossos = ((CITA_A, wa + marge, x0 - marge, -1, "Creador", BRASA), (CITA_B, wb + marge + 20, x0 + wa, 1, "español", VERD))
    for s_, w, xa, sg, paraula, col in trossos:
        cx, cy = xa + w / 2 + sg * 140 * sep, 520 + sg * 120 * sep
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(sg * 0.05 * sep - 0.015)
        _tros(ctx, w, sg < 0, sg > 0, sep)
        x_text = -w / 2 + (marge if sg < 0 else 20)
        text(ctx, s_, x_text, mida * 0.36, mida, INK, centre=False)
        ctx.select_font_face("NOArxiuNegre"); ctx.set_font_size(mida)
        i = s_.index(paraula)
        px0 = x_text + ctx.text_extents(s_[:i])[4]; px1 = px0 + ctx.text_extents(paraula)[4]
        ratlla(ctx, px0, 44, px1, 44, ease((q - 0.9) / 0.5), col)
        ctx.restore()
    pregunta(ctx, x0 + wa / 2 - 140, 300, 150, q - 1.3, BRASA)
    pregunta(ctx, x0 + wa + wb / 2 + 140, 800, 150, q - 1.5, VERD)


def quin_pais(ctx, t, d):  # «La primera: primer de quin país? Quan el tren de Mataró s'inaugura, el 1848…»
    mapa_atl(ctx)
    pregunta(ctx, 960, 470, 220, t - 0.3, VERD) if ara() < temps.quan(1, "Quan el tren") else None
    q1 = ara() - temps.quan(1, "Quan el tren")
    bx, by = lloc(ctx, P_ATL, "Barcelona", q1, VERD, etiqueta=False)
    if q1 > 0.2:
        retol(ctx, "1848", bx + 10, by - 90, q1 - 0.2, 46, INK)
    q2 = ara() - temps.quan(1, "ja fa gairebé")
    hx, hy = P_ATL(*LLOCS4["Havana"])
    if q2 > 0:
        pts = arc_punts((bx, by), (hx, hy), 0.22)
        traca(ctx, pts, ease(q2 / 1.4), VERD, 8, [4, 16])
        q3 = q2 - 1.3
        lloc(ctx, P_ATL, "Havana", q3, VERD, etiqueta=False)
        if q3 > 0.2:
            retol(ctx, "1837", hx, hy - 90, q3 - 0.2, 46, INK)


def dos_mapes(ctx, t, d):  # «La frase de 1948 compta amb el mapa d'Espanya de 1948, no amb el de 1848.»
    q = ara() - temps.quan(1, "no amb el de 1848")
    k = ease(clamp(q / 0.6))
    col = tuple(LAND[i] + (VERD_CLAR[i] - LAND[i]) * k for i in range(3))
    mapa_atl(ctx, espanya=VERD_CLAR, colonies=col)
    if q < 0:
        retol(ctx, "1948", 330, 150, t - 0.3, 64, INK)
    else:
        retol(ctx, "1848", 330, 150, q, 64, VERD)
        hx, hy = P_ATL(-79.5, 21.5)
        encercla(ctx, hx - 150, hy - 60, hx + 260, hy + 50, (q - 0.3) / 0.8, VERD, 8)


def una_figura(ctx, t, d):  # «La segona: un tren no el fa una sola persona.»
    sc = 1.0 - 0.45 * ease((t - 1.8) / 1.0)
    persona(ctx, 960, 540 + 160 * sc, 1.5 * sc, SEPIA)
    ics = [(ic_segell, 560, 300), (ic_monedes, 1360, 320), (ic_compas, 560, 760), (ic_bitllet, 1360, 760)]
    for i, (f, x, y) in enumerate(ics):
        q = t - 0.4 - i * 0.3
        if q > 0:
            f(ctx, x, y, 80, spring(clamp(q / 0.35)))


def preguntes(ctx, t, d):  # «Qui va decidir, qui va pagar, qui hi va perdre? I qui va triar…»
    items = [("Qui va decidir", ic_segell, "WHO DECIDED", 420, 400), ("qui va pagar", ic_monedes, "WHO PAID", 960, 400),
             ("qui hi va perdre", ic_carro, "WHO LOST", 1500, 400)]
    for frase, f, et, x, y in items:
        q = ara() - temps.quan(1, frase)
        if q > 0:
            ctx.arc(x, y, 150, 0, 2 * math.pi); stroke_fill(ctx, CREAM, INK, 5, volum=False)
            f(ctx, x, y + (20 if f is ic_monedes else 0), 85, spring(clamp(q / 0.35)))
            if q > 0.25:
                text(ctx, et, x, y + 220, 46, INK)
    q = ara() - temps.quan(1, "I qui va triar")
    if q > 0:
        ctx.arc(960, 820, 130, 0, 2 * math.pi); stroke_fill(ctx, VERD_CLAR, INK, 5, volum=False)
        pedestal(ctx, 960, 900, 0.48, INK, spring(clamp(q / 0.4)))
        pregunta(ctx, 960, 760, 90, q - 0.6, CREAM)
        if q > 0.3:
            text(ctx, "WHO IS REMEMBERED", 1420, 838, 46, INK)


ANCORES = [("", fum_pregunta), ("davant de l'estació", monument), ("El president", cinta), ("La primera", quin_pais),
           ("La frase de 1948", dos_mapes), ("La segona", una_figura), ("Qui va decidir", preguntes)]

if __name__ == "__main__":
    executa(1, ANCORES, "b01")
