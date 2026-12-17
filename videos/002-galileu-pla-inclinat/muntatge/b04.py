"""Bloc 4. Un llibre i tres veus."""
from escenes import *


def leiden(ctx, t, d):  # «El 1638, Galileu publica com estudiava la caiguda…»
    q = ara() - temps.quan(4, "Condemnat")
    if q < 0:
        lamina(ctx, "I1.jpg", (0.1, 0.05, 0.9, 0.8), (560, 80, 800, 900), t, d=d)
        retol(ctx, "1638", 1600, 160, t - 0.5, 70, BLUE)
        return
    mapa(ctx, 1.0, ["Florence", "Leiden"], ruta=["Florence", "Leiden"], pr=clamp((q - 0.6) / 1.6))
    x, y = LLOCS["Florence"]
    llibre_x = x + (LLOCS["Leiden"][0] - x) * clamp((q - 0.6) / 1.6)
    llibre_y = y + (LLOCS["Leiden"][1] - y) * clamp((q - 0.6) / 1.6)
    ctx.rectangle(llibre_x - 40, llibre_y + 20, 80, 100); stroke_fill(ctx, (0.55, 0.20, 0.15), INK, 5)
    if q < 0.6:
        ctx.arc(llibre_x, llibre_y + 70, 20, 0, 6.3); stroke_fill(ctx, (0.75, 0.15, 0.12), INK, 4)


def ciencies(ctx, t, d):  # «Hi presenta dues ciències noves…»
    lamina(ctx, "I2.jpg", (0.05, 0.03, 0.95, 0.97), (180, 90, 640, 900), t, d=d)
    lamina(ctx, "I38.jpg", (0.0, 0.0, 1.0, 1.0), (980, 140, 760, 460), t, d=d)
    s = clamp((t - 1.0) / 2.5)
    pla_inclinat(ctx, 1700, 960, 640, 200, 1.0, bola_s=s ** 2)
    q = ara() - temps.quan(4, "Ciència, aquí")
    if q > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp(q / 0.3)); ctx.fill()
        pts = [(760, 820), (1160, 820), (960, 420)]
        for i, (a, b) in enumerate(zip(pts, pts[1:] + pts[:1])):
            ratlla(ctx, a[0], a[1], b[0], b[1], (q - 0.3 - i * 0.5) / 0.5, BLUE)
        for (x, y) in pts:
            if q > 0.3:
                ctx.arc(x, y, 14, 0, 6.3); ctx.set_source_rgb(*INK); ctx.fill()
        retol(ctx, "DEMONSTRATION", 960, 950, q - 2.0, 50, INK)


def personatges(ctx, t, d):  # «El llibre és una conversa entre tres personatges…»
    lamina(ctx, "I2.jpg", (0.05, 0.03, 0.95, 0.97), (660, 100, 600, 880), t, d=d)
    retol(ctx, "CHARACTERS IN A BOOK", 960, 70, t - 0.3, 46, ORANGE)
    for nom, x, frase, h in (("salviati", 420, "Salviati", 700), ("simplicio", 960, "Simplicio", 720), ("sagredo", 1500, "Sagredo", 460)):
        q = ara() - temps.quan(4, frase)
        if q > 0:
            if nom == "simplicio":
                dibuixa(ctx, "aristotil", 1180, 620, 360, t, entrada=clamp(q / 0.5))
            figura(ctx, nom, x, 600, h, t, entrada=clamp(q / 0.5))
            retol(ctx, nom.upper(), x, 980, q - 0.3, 44, INK)


ANCORES = [("", leiden), ("Hi presenta", ciencies), ("El llibre és una conversa", personatges)]

if __name__ == "__main__":
    executa(4, ANCORES, "b04")
