"""Dibuixos de l'estil del canal per al vídeo 001 (traç gruixut, colors plans)."""
import math
import cairocffi as cairo
from comu import W, H, INK, SEPIA, BLUE, SEA, ORANGE, CREAM, LAND, PAPER, stroke_fill, ease, spring, inout, text, omple_mar


def columna(ctx, x, top, bot, revela=1.0, amplada=120, color=None, costat="e"):
    """Columna d'Hèrcules retallada del frontispici de 1620 (s'alça des de baix amb «revela»)."""
    from retalls import dibuixa
    if revela <= 0:
        return
    ctx.save(); ctx.rectangle(0, bot - (bot - top + 40) * revela, W, H); ctx.clip()
    dibuixa(ctx, "columna-" + costat, x, (top + bot) / 2, bot - top, balanceig=0)
    ctx.restore()


def vela(ctx, x0, y0, x1, y1, b):
    ctx.move_to(x0, y0)
    ctx.curve_to(x0 + 10, y0 + (y1 - y0) * 0.5, x0 + 10, y1 - 10, x0 - 4, y1)
    ctx.curve_to((x0 + x1) / 2, y1 + b, (x0 + x1) / 2, y1 + b, x1 + 4, y1)
    ctx.curve_to(x1 - 10, y1 - 10, x1 - 10, y0 + (y1 - y0) * 0.5, x1, y0)
    ctx.curve_to((x0 + x1) / 2, y0 + b * 0.35, (x0 + x1) / 2, y0 + b * 0.35, x0, y0)
    ctx.close_path(); stroke_fill(ctx, CREAM, INK, 6)


def vaixell(ctx, cx, wy, s, t, incl=0.0, buc=None):
    """El vaixell del frontispici de 1620, retallat. wy: línia de flotació; s=1 → 640 px d'alt."""
    from retalls import dibuixa
    if s <= 0.001:
        return
    h = 640 * s
    ctx.save(); ctx.translate(cx, wy); ctx.rotate(incl); ctx.translate(-cx, -wy)
    dibuixa(ctx, "vaixell", cx, wy - h * 0.42, h, t, balanceig=0)
    ctx.restore()


def onades(ctx, t, files, x0=-20, x1=None):
    """Onades a la manera d'un gravat: grups de línies fines i ondulades (no traços gruixuts)."""
    x1 = x1 or W + 40
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for y, a, sp in files:
        n = 5
        for k in range(n):
            yy = y + (k - n / 2) * max(4, a * 0.55)
            amp = a * (0.45 + 0.1 * k)
            ctx.move_to(x0, yy)
            for x in range(int(x0), int(x1), 14):
                ctx.line_to(x, yy + amp * math.sin(x / (55 + a * 4) + t * sp + k * 0.5))
            ctx.set_source_rgba(*INK, 0.55 - 0.07 * abs(k - 2)); ctx.set_line_width(1.6 + a / 14); ctx.stroke()


def gavina(ctx, x, y, t, s=1.0):
    f = 18 * math.sin(t * 9) * s
    ctx.move_to(x - 30 * s, y - f); ctx.curve_to(x - 15 * s, y - 14 * s, x - 5 * s, y - 6 * s, x, y)
    ctx.curve_to(x + 5 * s, y - 6 * s, x + 15 * s, y - 14 * s, x + 30 * s, y - f)
    ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()


def mar_obert(ctx, t, p, horitzo=640, sol=True, columnes=True, vaixell_p=None):
    """El vaixell passa entre les columnes i surt a mar obert (p: 0-1 progrés del vaixell)."""
    if sol:
        ctx.save(); ctx.rectangle(0, 0, W, horitzo); ctx.clip()
        ctx.arc(W / 2, horitzo, 130, 0, 2 * math.pi); stroke_fill(ctx, ORANGE, INK, 6); ctx.restore()
    for k, (x, y) in enumerate(((620, 260), (1300, 210), (1450, 330))):
        gavina(ctx, x + 40 * math.sin(t * 0.5 + k), y + 10 * math.sin(t * 0.8 + k), t + k)
    ctx.rectangle(-60, horitzo, W + 120, H); omple_mar(ctx)
    ctx.move_to(-60, horitzo); ctx.line_to(W + 60, horitzo); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    onades(ctx, t, [(670, 5, 1.0), (720, 8, 1.4), (800, 12, 1.9)])
    vp = p if vaixell_p is None else vaixell_p
    s = 0.22 + 0.55 * vp
    if columnes:
        columna(ctx, 430, 150, 860, 1.0, 140, costat="e"); columna(ctx, 1490, 150, 860, 1.0, 140, costat="d")
    vaixell(ctx, W / 2, 660 + 160 * vp + 6 * math.sin(t * 2.6), s, t, 0.04 * math.sin(t * 2.6 - 0.6))
    onades(ctx, t, [(930, 18, 2.5), (1030, 24, 3.2)])


# ---------- mapa de l'estret de Gibraltar ----------
ESPANYA = [(-3500, -3000), (-760, -3000), (-740, -800), (-700, 120), (-660, 300), (-600, 370), (-420, 330),
           (-200, 320), (0, 330), (200, 330), (420, 370), (620, 400), (800, 430), (900, 450), (960, 470), (975, 520), (1000, 470),
           (1080, 440), (1250, 420), (1450, 390), (1700, 350), (1970, 320), (2600, 300), (3600, 260),
           (3600, -3000)]
AFRICA = [(-3500, 3500), (-560, 3500), (-480, 2200), (-380, 1500), (-260, 1100), (-120, 930), (60, 860),
          (300, 790), (600, 720), (820, 680), (940, 660), (1010, 650), (1030, 610), (1050, 640), (1150, 670),
          (1350, 700), (1600, 730), (1970, 760), (2600, 780), (3600, 820),
          (3600, 3500)]


def terra(ctx, punts, color=LAND):
    ctx.move_to(*punts[0])
    for p in punts[1:]:
        ctx.line_to(*p)
    ctx.close_path(); ctx.set_line_join(cairo.LINE_JOIN_ROUND); stroke_fill(ctx, color, INK, 6)


def mapa_estret(ctx, t, zoom=1.0, focus=(990, 560), mostra_columnes=1.0, desconegut=0.0):
    ctx.save()
    ctx.translate(W / 2, H / 2); ctx.scale(zoom, zoom); ctx.translate(-focus[0], -focus[1])
    ctx.rectangle(-2000, -2000, 6000, 6000); omple_mar(ctx)
    onades(ctx, t, [(560 + 80 * k, 4, 0.8 + 0.2 * k) for k in range(-6, 8)], -1200, 3200)
    if desconegut > 0:  # l'oceà desconegut, a l'oest
        g = cairo.LinearGradient(500, 0, 960, 0)
        g.add_color_stop_rgba(0, *INK, 0.45 * desconegut); g.add_color_stop_rgba(1, *INK, 0)
        ctx.rectangle(-4000, -4000, 4960, 9000); ctx.set_source(g); ctx.fill()
    terra(ctx, ESPANYA)
    terra(ctx, AFRICA)
    if mostra_columnes > 0:
        for (x, y) in ((975, 480), (1030, 620)):
            ctx.save(); ctx.translate(x, y); s = 0.42 * spring(mostra_columnes) / max(zoom, 0.6) ** 0.5; ctx.scale(s, s)
            columna(ctx, 0, -420, 0, 1.0, 110); ctx.restore()
    ctx.restore()


# ---------- llibre ----------
def llibre(ctx, x, y, s, titol=None, sub=None, any_=None):
    """El llibre de 1620: la portada real (frontispici de la Instauratio magna) com una làmina."""
    from comu import arxiu
    h = 560 * s; w = h * 0.658
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.03); ctx.translate(-x, -y)
    arxiu(ctx, "I1-frontispici-Huntington.jpg", 0, (0, 0, 1, 1), (0, 0, 1, 1), marc=(x - w / 2, y - h / 2, w, h))
    ctx.restore()


# ---------- màscares (els quatre ídols) ----------
IDOL_IMG = {0: ("I31.jpg", (0.05, 0.10, 0.95, 0.95)), 1: ("I34.jpg", (0.10, 0.10, 0.90, 0.90)),
            2: ("I36.jpg", (0.05, 0.15, 0.95, 0.90)), 3: None}


def mascara(ctx, x, y, s, color, expr=0, t=0.0):
    """Els quatre ídols com a làmines d'arxiu amb vora del color de l'ídol (tribu, cova, mercat, teatre)."""
    from comu import arxiu
    from retalls import dibuixa
    if s <= 0.001:
        return
    if IDOL_IMG.get(expr) is None:  # teatre: la màscara antiga
        dibuixa(ctx, "mascara", x, y, 300 * s, t)
        return
    nom, caixa = IDOL_IMG[expr]
    w, h = 300 * s, 230 * s
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.04 * math.sin(t * 2 + x))
    ctx.rectangle(-w / 2 - 12, -h / 2 - 12, w + 24, h + 24); stroke_fill(ctx, color, INK, 5)
    ctx.translate(-x, -y)
    arxiu(ctx, nom, 0, caixa, caixa, marc=(x - w / 2, y - h / 2, w, h))
    ctx.restore()
