"""Bloc 14. La física de Galileu arriba a València."""
from escenes import *


def ruta(ctx, t, d):  # «I a casa nostra? Al segle disset…»
    mapa(ctx, 1.0, ["Leiden", "Florence", "Valencia"], ruta=["Florence", "Valencia"], pr=clamp((t - 0.5) / 1.8))
    fletxa(ctx, *LLOCS["Leiden"], *LLOCS["Valencia"], clamp((t - 0.8) / 1.8), BLUE, 6)
    retol(ctx, "1638", 1300, 200, t - 0.5, 56, BLUE)
    retol(ctx, "1707-1715", 420, 960, t - 2.2, 56, ORANGE)


def valencia(ctx, t, d):  # «A València, Tomàs Vicenç Tosca…»
    lamina(ctx, "I68.jpg", (0.0, 0.1, 1.0, 0.9), (120, 120, 1000, 420), t, d=d)
    lamina(ctx, "I66.jpg", (0.05, 0.05, 0.95, 0.95), (120, 600, 1000, 380), t, d=d)
    lamina(ctx, "I64.jpg", (0.05, 0.03, 0.95, 0.8), (1220, 140, 560, 760), t, d=d)
    retol(ctx, "TOSCA", 1500, 980, t - 0.6, 50, INK)


def compendio(ctx, t, d):  # «Hi tracta la caiguda lliure i els plans inclinats…»
    ctx.save(); ctx.translate(620, 560)
    ctx.rectangle(-380, -300, 760, 600); stroke_fill(ctx, CREAM, INK, 6)
    ctx.move_to(0, -300); ctx.line_to(0, 300); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    for j in range(8):
        for s in (-1, 1):
            ctx.move_to(s * 40, -240 + j * 62); ctx.line_to(s * 330, -240 + j * 62)
    ctx.set_source_rgba(*INK, 0.4); ctx.set_line_width(4); ctx.stroke(); ctx.restore()
    caiguda(ctx, 1300, 200, 520, clamp((t - 0.5) / 1.6), 28)
    pla_inclinat(ctx, 1700, 900, 520, 170, ease((t - 0.8) / 0.6), bola_s=0.5)
    q = ara() - temps.quan(14, "Amb Copèrnic")
    if q > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp(q / 0.4)); ctx.fill()
        lamina(ctx, "I69.jpg", (0.0, 0.0, 1.0, 1.0), (560, 120, 800, 820), q, d=6)
        ctx.rectangle(560, 120, 800, 820); ctx.set_source_rgba(0.55, 0.53, 0.50, 0.55 * clamp((q - 1.5) / 1.0)); ctx.fill()


ANCORES = [("", ruta), ("A València", valencia), ("Hi tracta", compendio)]

if __name__ == "__main__":
    executa(14, ANCORES, "b14")
