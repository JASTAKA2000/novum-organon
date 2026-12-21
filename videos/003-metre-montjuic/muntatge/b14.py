"""Bloc 14. Tancament: un dubte a l'arxiu."""
from escenes import *

PLA28 = (0.13, 0.15, 0.87, 0.85)


def dos_punts(ctx, t, d):  # «Méchain es va guardar el dubte…»
    ple(ctx, "I28.jpg", PLA28, t, d=d)
    for (u, v), c in (((0.57, 0.575), RED), ((0.20, 0.65), RED)):
        x, y = punt_arxiu("I28.jpg", PLA28, None, u, v)
        ctx.arc(x, y, 24, 0, 6.3); stroke_fill(ctx, c, INK, 5)
    q = ara() - temps.quan(14, "Delambre el va treure")
    if q > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp(q / 0.3)); ctx.fill()
        capsa(ctx, 760, 660, 520, 320, 1.0, oberta=1 - ease(q / 1.0))
        for i in range(3):
            ctx.rectangle(1180, 520 + i * 70, 360, 60); stroke_fill(ctx, NIGHT, INK, 3)


def decisio(ctx, t, d):  # «Una mesura també és una decisió…»
    for i, (et, fr) in enumerate((("WHO", "qui mesura"), ("HOW", "amb quin"), ("HOW MUCH ERROR", "i quin error"))):
        q = ara() - temps.quan(14, fr)
        x = 420 + i * 540
        k = spring(clamp(q / 0.4)) if q > 0 else 0
        if k <= 0.01:
            continue
        ctx.save(); ctx.translate(x, 480); ctx.scale(k, k)
        if i == 0:
            observador(ctx, 0, 140, 1.2, BLUE)
        elif i == 1:
            ctx.arc(0, 0, 120, 0, 6.3); ctx.set_source_rgb(*NIGHT); ctx.set_line_width(14); ctx.stroke()
            ctx.move_to(-120, 0); ctx.line_to(120, 0); ctx.move_to(0, -120); ctx.line_to(0, 120); ctx.set_line_width(6); ctx.stroke()
        else:
            tirs(ctx, 0, 0, 140, 0, (0, 0), 1.0, mitjana=False)
            ctx.arc(0, 0, 170, 0, 6.3); ctx.set_source_rgb(*ORANGE); ctx.set_line_width(5); ctx.set_dash([10, 10]); ctx.stroke(); ctx.set_dash([])
        ctx.restore()
        retol(ctx, et, x, 800, q - 0.3, 48, INK)


def pregunta_final(ctx, t, d):  # «Delambre va decidir quin dubte…»
    ctx.rectangle(300, 300, 520, 520); stroke_fill(ctx, CREAM, INK, 5)
    ctx.move_to(560, 300); ctx.line_to(560, 820); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    capsa(ctx, 1460, 620, 460, 400)
    pila(ctx, 1460, 520, 6, t)
    q = ara() - temps.quan(14, "Avui, qui decideix")
    pregunta(ctx, 960, 560, 260, q, ORANGE)
    retol(ctx, "OFFICIAL", 560, 940, 1.0, 46, NIGHT)
    retol(ctx, "ARCHIVE", 1460, 940, 1.0, 46, ORANGE)


def proper(ctx, t, d):  # «Al proper vídeo…»
    s = ease((t - 0.2) / 1.5)
    for i in range(30):
        x = 140 + i * 60
        if x > 140 + 1640 * s:
            break
        ctx.rectangle(x, 600, 20, 120); ctx.set_source_rgb(*WOOD); ctx.fill()
    ctx.move_to(100, 630); ctx.line_to(100 + 1700 * s, 630); ctx.move_to(100, 690); ctx.line_to(100 + 1700 * s, 690)
    ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    retol(ctx, "NEXT", 960, 360, t - 0.8, 64, BLUE)


ANCORES = [("", dos_punts), ("Una mesura també", decisio), ("Delambre va decidir", pregunta_final), ("Al proper vídeo", proper)]

if __name__ == "__main__":
    executa(14, ANCORES, "b14")
