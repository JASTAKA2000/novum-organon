"""Dibuixos de l'estil del canal per al vídeo 001 (traç gruixut, colors plans)."""
import math
import cairocffi as cairo
from comu import W, H, INK, SEPIA, BLUE, SEA, ORANGE, CREAM, LAND, PAPER, stroke_fill, ease, spring, inout, text, omple_mar


def columna(ctx, x, top, bot, revela=1.0, amplada=120, color=(0.93, 0.89, 0.80)):
    w = amplada
    ctx.save()
    ctx.rectangle(0, bot - (bot - top + 80) * revela, W, H); ctx.clip()
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.rectangle(x - w / 2, top + 50, w, bot - top - 85); stroke_fill(ctx, color, INK, 6)
    ctx.set_line_width(3); ctx.set_source_rgb(*INK)
    for k in (-w / 3.4, 0, w / 3.4):
        ctx.move_to(x + k, top + 62); ctx.line_to(x + k, bot - 45); ctx.stroke()
    ctx.set_source_rgb(*SEPIA); ctx.set_line_width(2.5)
    for yy in range(int(top + 70), int(bot - 40), 16):
        ctx.move_to(x + w * 0.32, yy); ctx.line_to(x + w * 0.48, yy - 12); ctx.stroke()
    for (yy, ww, hh) in ((top, w + 50, 34), (top + 32, w + 26, 22), (bot - 38, w + 34, 26), (bot - 14, w + 60, 26)):
        ctx.rectangle(x - ww / 2, yy, ww, hh); stroke_fill(ctx, color, INK, 6)
    ctx.restore()


def vela(ctx, x0, y0, x1, y1, b):
    ctx.move_to(x0, y0)
    ctx.curve_to(x0 + 10, y0 + (y1 - y0) * 0.5, x0 + 10, y1 - 10, x0 - 4, y1)
    ctx.curve_to((x0 + x1) / 2, y1 + b, (x0 + x1) / 2, y1 + b, x1 + 4, y1)
    ctx.curve_to(x1 - 10, y1 - 10, x1 - 10, y0 + (y1 - y0) * 0.5, x1, y0)
    ctx.curve_to((x0 + x1) / 2, y0 + b * 0.35, (x0 + x1) / 2, y0 + b * 0.35, x0, y0)
    ctx.close_path(); stroke_fill(ctx, CREAM, INK, 6)


def vaixell(ctx, cx, wy, s, t, incl=0.0, buc=ORANGE):
    if s <= 0.001:
        return
    ctx.save(); ctx.translate(cx, wy); ctx.rotate(incl); ctx.scale(s, s)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    b = 26 + 10 * math.sin(t * 2.6)
    for mx, top in ((0, -500), (130, -400), (-150, -340)):
        ctx.move_to(mx, -40); ctx.line_to(mx, top); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    vela(ctx, -95, -460, 95, -320, b); vela(ctx, -110, -300, 110, -120, b * 1.2)
    vela(ctx, 60, -370, 200, -250, b * 0.8); vela(ctx, 50, -235, 215, -110, b)
    vela(ctx, -210, -310, -90, -200, b * 0.7)
    ph = t * 6
    ctx.move_to(0, -500)
    for i in range(9):
        ctx.line_to(i * 12, -500 + 6 * math.sin(ph + i * 0.7))
    for i in range(8, -1, -1):
        ctx.line_to(i * 12, -470 + 6 * math.sin(ph + i * 0.7))
    ctx.close_path(); stroke_fill(ctx, BLUE, INK, 4)
    ctx.move_to(-250, -95); ctx.line_to(-170, -95); ctx.line_to(-170, -55); ctx.line_to(230, -55)
    ctx.curve_to(220, 0, 170, 40, 120, 45); ctx.line_to(-170, 45)
    ctx.curve_to(-220, 30, -250, -20, -250, -95); ctx.close_path(); stroke_fill(ctx, buc, INK, 7)
    ctx.set_source_rgb(*INK)
    for k in range(5):
        ctx.arc(-110 + k * 60, -10, 9, 0, 2 * math.pi); ctx.fill()
    ctx.move_to(-240, -20); ctx.line_to(200, -20); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def onades(ctx, t, files, x0=-20, x1=None):
    x1 = x1 or W + 40
    for y, a, sp in files:
        ctx.move_to(x0, y)
        for x in range(int(x0), int(x1), 20):
            ctx.line_to(x, y + a * math.sin(x / (60 + a * 4) + t * sp))
        ctx.set_source_rgb(*INK); ctx.set_line_width(3 + a / 6); ctx.stroke()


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
        columna(ctx, 430, 150, 860, 1.0, 140); columna(ctx, 1490, 150, 860, 1.0, 140)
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
def llibre(ctx, x, y, s, titol="INSTAURATIO", sub="MAGNA", any_="1620"):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(-0.04)
    ctx.rectangle(-210 + 14, -280 + 18, 420, 560); ctx.set_source_rgba(*INK, 0.25); ctx.fill()
    ctx.rectangle(-210, -280, 420, 560); stroke_fill(ctx, (0.52, 0.30, 0.18), INK, 8)
    ctx.rectangle(-170, -240, 340, 480); ctx.set_source_rgb(0.78, 0.62, 0.34); ctx.set_line_width(5); ctx.stroke()
    text(ctx, titol, 0, -90, 40, CREAM); text(ctx, sub, 0, -40, 40, CREAM)
    text(ctx, any_, 0, 170, 46, (0.95, 0.80, 0.45))
    ctx.restore()


# ---------- màscares (els quatre ídols) ----------
def mascara(ctx, x, y, s, color, expr=0, t=0.0):
    if s <= 0.001:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(0.05 * math.sin(t * 2 + x))
    ctx.move_to(-110, -120); ctx.curve_to(-130, 40, -60, 150, 0, 160); ctx.curve_to(60, 150, 130, 40, 110, -120)
    ctx.curve_to(60, -150, -60, -150, -110, -120); ctx.close_path(); stroke_fill(ctx, color, INK, 8)
    ctx.set_source_rgb(*INK)
    for sx in (-1, 1):
        ctx.save(); ctx.translate(sx * 48, -30); ctx.scale(1, 0.6 if expr != 1 else 0.35)
        ctx.arc(0, 0, 26, 0, 2 * math.pi); ctx.restore(); ctx.fill()
    if expr == 0:  # boca recta
        ctx.move_to(-40, 75); ctx.line_to(40, 75)
    elif expr == 1:  # somriure
        ctx.move_to(-50, 60); ctx.curve_to(-20, 100, 20, 100, 50, 60)
    elif expr == 2:  # oberta
        ctx.arc(0, 75, 22, 0, 2 * math.pi)
    else:  # trista
        ctx.move_to(-50, 95); ctx.curve_to(-20, 60, 20, 60, 50, 95)
    ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()
