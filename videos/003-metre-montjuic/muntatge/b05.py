"""Bloc 5. Un instrument que promet un segon."""
from escenes import *


def cims(ctx, t, d):  # «No es recorre amb una cinta: es mesuren sobretot angles.»
    pts = [(420, 760), (1000, 360), (1500, 720)]
    for i, (x, y) in enumerate(pts):
        k = spring(clamp((t - i * 0.15) / 0.4))
        ctx.move_to(x - 200 * k, y + 160); ctx.line_to(x, y); ctx.line_to(x + 200 * k, y + 160); ctx.close_path()
        stroke_fill(ctx, LAND, INK, 5)
    for j, b in enumerate((1, 2)):
        s = ease((t - 0.9 - j * 0.3) / 0.8)
        (xa, ya), (xb, yb) = pts[0], pts[b]
        ctx.move_to(xa, ya); ctx.line_to(xa + (xb - xa) * s, ya + (yb - ya) * s)
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.set_dash([16, 10]); ctx.stroke(); ctx.set_dash([])
    if t > 2.0:
        a0 = math.atan2(pts[1][1] - 760, pts[1][0] - 420); a1 = math.atan2(pts[2][1] - 760, pts[2][0] - 420)
        ctx.move_to(420, 760); ctx.arc(420, 760, 220 * ease((t - 2.0) / 0.5), a0, a1); ctx.close_path()
        ctx.set_source_rgba(*NIGHT, 0.55); ctx.fill()


def triangles(ctx, t, d):  # «Així es construeix una cadena…»
    lamina(ctx, "I1.jpg", (0.02, 0.05, 0.98, 0.60), (420, 80, 1080, 760), t, d=d)
    retol(ctx, "TRIANGULATION", 960, 920, t - 0.6, 56, NIGHT)
    q = ara() - temps.quan(5, "En aquest arc")
    retol(ctx, "90+", 1600, 200, q, 70, RED)


def estrella(ctx, t, d):  # «La latitud de cada extrem…»
    cel(ctx, t, 1.0, 700)
    ctx.rectangle(0, 700, W, 380); ctx.set_source_rgb(*LAND); ctx.fill()
    ctx.move_to(0, 700); ctx.line_to(W, 700); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    observador(ctx, 760, 700, 1.4, BLUE, inst=False)
    sx, sy = 1400, 200
    for r, a in ((26, 1.0), (60, 0.25)):
        ctx.arc(sx, sy, r, 0, 6.3); ctx.set_source_rgba(*STAR, a); ctx.fill()
    s = ease((t - 0.6) / 0.8)
    ctx.move_to(840, 560); ctx.line_to(840 + (sx - 840) * s, 560 + (sy - 560) * s)
    ctx.set_source_rgb(*STAR); ctx.set_line_width(4); ctx.set_dash([10, 10]); ctx.stroke(); ctx.set_dash([])
    if t > 1.4:
        a = math.atan2(sy - 560, sx - 840)
        ctx.move_to(840, 560); ctx.arc(840, 560, 200 * ease((t - 1.4) / 0.5), a, 0); ctx.close_path()
        ctx.set_source_rgba(*ORANGE, 0.6); ctx.fill()
    retol(ctx, "LATITUDE", 1420, 900, t - 1.8, 56, NIGHT)


def cercle(ctx, t, d):  # «Per a tot això porten un instrument nou…»
    lamina(ctx, "I4b.jpg", (0.05, 0.03, 0.95, 0.97), (240, 90, 600, 900), t, d=d)
    lamina(ctx, "I3.jpg", (0.10, 0.05, 0.90, 0.90), (1080, 90, 600, 900), t, d=d)
    retol(ctx, "REPEATING CIRCLE", 960, 1010, t - 0.8, 50, NIGHT)


def mitjana(ctx, t, d):  # «Una sola lectura pot fallar…»
    lamina(ctx, "I4d.jpg", (0.05, 0.05, 0.95, 0.95), (160, 160, 560, 700), t, d=d)
    q = ara() - temps.quan(5, "Si repeteixes")
    if q > 0:
        tirs(ctx, 1260, 540, 320, 12, (0, 0), clamp(q / 3.0) if q < 3.4 else 1.0)
        retol(ctx, "AVERAGE", 1260, 960, q - 3.4, 54, ORANGE)


def segon_arc(ctx, t, d):  # «Segons l'historiador Ken Alder…»
    cx, cy, r = 960, 760, 620
    s = ease(t / 1.2)
    for i in range(61):
        a = math.pi + math.radians(1) * i * s
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        ctx.move_to(cx, cy); ctx.line_to(x, y)
    ctx.set_source_rgba(*INK, 0.25); ctx.set_line_width(1.5); ctx.stroke()
    ctx.arc(cx, cy, r, math.pi, math.pi + math.radians(60) * s); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    q = ara() - temps.quan(5, "Un segon d'arc")
    if q > 0:
        lupa(ctx, 520, 470, 170, spring(clamp(q / 0.4)))
        ctx.move_to(440, 470); ctx.line_to(600, 470); ctx.set_source_rgb(*ORANGE); ctx.set_line_width(12); ctx.stroke()
        retol(ctx, "1 ARC SECOND = 1/3,600°", 1300, 300, q - 0.8, 64, NIGHT)
    retol(ctx, "1 ARC SECOND", 960, 200, t - 0.5, 70, ORANGE) if q <= 0 else None


ANCORES = [("", cims), ("Així es construeix", triangles), ("La latitud de cada", estrella), ("Per a tot això", cercle),
           ("Una sola lectura", mitjana), ("Segons l'historiador Ken Alder", segon_arc)]

if __name__ == "__main__":
    executa(5, ANCORES, "b05")
