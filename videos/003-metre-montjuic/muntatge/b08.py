"""Bloc 8. La guerra tanca el castell."""
from escenes import *

P = Proj((1.6, 42.4), 330)


def guerra(ctx, t, d):  # «El març de 1793 esclata la guerra…»
    mapa_fr(ctx, P, t, llocs=("Barcelona",), pirineus=t)
    x0, _ = P(-1.8, 43.4); x1, _ = P(3.2, 42.4)
    pts = [P(-1.8, 43.4), P(0.0, 42.75), P(1.7, 42.5), P(3.1, 42.45)]
    s = ease((t - 0.6) / 1.2)
    ctx.move_to(*pts[0])
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        f = clamp(s * 3 - i)
        ctx.line_to(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
    ctx.set_source_rgb(*RED); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    retol(ctx, "1793", 1680, 130, t - 0.4, 60, RED)


def tancat(ctx, t, d):  # «El capità general deixa treballar Méchain…»
    mapa_fr(ctx, P, 9, llocs=("Barcelona",))
    pts = [P(-1.8, 43.4), P(0.0, 42.75), P(1.7, 42.5), P(3.1, 42.45)]
    ctx.move_to(*pts[0])
    for a in pts[1:]:
        ctx.line_to(*a)
    ctx.set_source_rgb(*RED); ctx.set_line_width(12); ctx.stroke()
    x, y = P(*CIUTATS["Barcelona"])
    r = 120 + 8 * math.sin(t * 4)
    ctx.arc(x, y, r, 0, 6.3); ctx.set_source_rgb(*NIGHT); ctx.set_line_width(6); ctx.set_dash([14, 10]); ctx.stroke(); ctx.set_dash([])
    yy = y - r - 40 * abs(math.sin(t * 2.0))
    fletxa(ctx, x, y, x, yy, 1.0, NIGHT, 8)
    q = ara() - temps.quan(8, "I perd Montjuïc")
    if q > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp(q / 0.3)); ctx.fill()
        lamina(ctx, "I9.jpg", (0.02, 0.02, 0.98, 0.98), (360, 140, 1200, 790), q, d=d)
        for i in range(9):  # reixes que es tanquen
            yb = 140 + 790 * ease((q - 0.6 - i * 0.04) / 0.5)
            xb = 400 + i * 140
            ctx.move_to(xb, 140); ctx.line_to(xb, yb); ctx.set_source_rgb(*INK); ctx.set_line_width(16); ctx.stroke()
        retol(ctx, "MILITARY USE", 960, 1000, q - 1.2, 52, RED)


def maquina(ctx, t, d):  # «Durant l'estada li passa un accident…»
    lamina(ctx, "I48.jpg", (0.05, 0.05, 0.95, 0.95), (300, 90, 620, 900), t, d=d)
    text(ctx, "WELLCOME COLLECTION", 610, 1030, 26, SEPIA)
    q = ara() - temps.quan(8, "Passa diversos mesos")
    if q > 0:
        # llit i Méchain embenat, fent comptes
        retrat(ctx, "mechain", 1200, 470, 620, t, entrada=clamp(q / 0.5))
        ctx.rectangle(1000, 640, 760, 180); stroke_fill(ctx, CREAM, INK, 5)
        ctx.rectangle(1000, 560, 40, 320); ctx.rectangle(1720, 600, 40, 280); ctx.set_source_rgb(*WOOD); ctx.fill()
        full(ctx, 1540, 470, 200, 260, 6, spring(clamp((q - 0.5) / 0.4)), 0.08, il=(q - 0.8) * 3)
        retol(ctx, "MONTHS", 1380, 940, q - 1.0, 48, INK)


def marti(ctx, t, d):  # «Antoni de Martí i Franquès…»
    retrat(ctx, "marti", 560, 480, 560, t)
    text(ctx, "MARTÍ I FRANQUÈS", 560, 900, 42, INK)
    P2 = Proj((1.75, 41.3), 900)
    ctx.save(); ctx.rectangle(1000, 160, 820, 760); ctx.clip()
    ctx.translate(320, 0)
    mapa_fr(ctx, P2, t, llocs=("Barcelona", "Altafulla"))
    ctx.restore()
    ctx.rectangle(1000, 160, 820, 760); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    retol(ctx, "ALTAFULLA", 1410, 1000, t - 0.8, 50, NIGHT)


ANCORES = [("", guerra), ("El capità general", tancat), ("Durant l'estada", maquina), ("Antoni de Martí", marti)]

if __name__ == "__main__":
    executa(8, ANCORES, "b08")
