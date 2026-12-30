"""Intro i final del canal Novum Organum: iguals a tots els vídeos (text en anglès, sense veu).

Intro (6 s): s'alcen les columnes d'Hèrcules, el vaixell les travessa i surt el nom del canal.
Final (18 s): el vaixell s'allunya cap a la posta entre les columnes; la meitat dreta queda neta per als elements de la
pantalla final de YouTube (vídeo següent i subscripció), que s'hi posen a YouTube Studio.
"""
import math, sys
from comu import *
from dibuix import *

INTRO, FINAL = 6.0, 18.0
TAGLINE = "How we came to know what we know"


def sol_posta(ctx, x, y, r, p):
    """Sol que es pon (p: 0 alt, 1 tocant l'horitzó)."""
    ctx.save(); ctx.rectangle(0, 0, W, y); ctx.clip()
    for k, a in ((1.9, 0.10), (1.45, 0.18)):  # halo
        ctx.arc(x, y - 260 * (1 - p), r * k, 0, 2 * math.pi); ctx.set_source_rgba(*ORANGE, a); ctx.fill()
    ctx.arc(x, y - 260 * (1 - p), r, 0, 2 * math.pi); stroke_fill(ctx, ORANGE, INK, 6)
    ctx.restore()


def intro(ctx, t, d=INTRO):
    horitzo = 700
    ctx.rectangle(-60, horitzo, W + 120, H); omple_mar(ctx)
    ctx.move_to(-60, horitzo); ctx.line_to(W + 60, horitzo); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    onades(ctx, t, [(730, 5, 1.0), (790, 9, 1.4)])
    for i, x in enumerate((560, 1360)):
        columna(ctx, x, 360, 900, ease((t - 0.15 * i) / 0.7), 130)
    p = ease((t - 0.6) / 3.2)
    vaixell(ctx, W / 2, 720 + 200 * p + 5 * math.sin(t * 2.6), 0.18 + 0.62 * p, t, 0.04 * math.sin(t * 2.6 - 0.6))
    onades(ctx, t, [(960, 18, 2.5), (1050, 24, 3.2)])
    k = spring((t - 3.2) / 0.5)
    if k > 0:  # el nom, com un segell
        ctx.save(); ctx.translate(W / 2, 170); ctx.scale(k, k); ctx.rotate(-0.02)
        ctx.rectangle(-560 + 12, -110 + 16, 1120, 220); ctx.set_source_rgba(*INK, 0.25); ctx.fill()
        ctx.rectangle(-560, -110, 1120, 220); stroke_fill(ctx, CREAM, INK, 8)
        text(ctx, "NOVUM ORGANUM", 0, 38, 104, BLUE)
        ctx.restore()
    if t > 4.0:
        retol(ctx, TAGLINE, W / 2, 340, t - 4.0, 46, ORANGE)
    q = ease((t - (d - 0.45)) / 0.45)  # sortida: el paper tapa la pantalla d'esquerra a dreta
    if q > 0:
        ctx.rectangle(0, 0, W * q, H); ctx.set_source_surface(PAPER_SURF); ctx.fill()
        ctx.move_to(W * q, 0); ctx.line_to(W * q, H); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()


def final(ctx, t, d=FINAL):
    q = ease(t / 0.5)  # entrada: el paper es retira
    horitzo = 640
    p = ease(t / (d - 2))
    sol_posta(ctx, 560, horitzo, 110, p)
    for k in range(int(10 * ease((t - 6) / 6))):  # estels quan es fa fosc
        x, y = 120 + (k * 397) % 1000, 80 + (k * 211) % 420
        ctx.arc(x, y, 5, 0, 2 * math.pi); ctx.set_source_rgba(*INK, 0.5 + 0.3 * math.sin(t * 3 + k)); ctx.fill()
    ctx.rectangle(-60, horitzo, W + 120, H); omple_mar(ctx)
    ctx.move_to(-60, horitzo); ctx.line_to(W + 60, horitzo); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    onades(ctx, t, [(670, 5, 0.8), (720, 8, 1.1), (800, 12, 1.5)])
    columna(ctx, 230, 260, 880, 1.0, 110); columna(ctx, 890, 260, 880, 1.0, 110)
    vaixell(ctx, 560, 650 + 160 * (1 - p), 0.62 - 0.5 * p, t, 0.03 * math.sin(t * 2))
    onades(ctx, t, [(920, 16, 1.9), (1010, 22, 2.4)])
    # el nom del canal i la frase, a baix a l'esquerra; la meitat dreta queda neta per a la pantalla final
    if t > 1.0:
        k = spring((t - 1.0) / 0.5)
        ctx.save(); ctx.translate(560, 1000); ctx.scale(k, k)
        text(ctx, "NOVUM ORGANUM", 0, 0, 70, CREAM, contorn=INK)
        ctx.restore()
    if t > 1.6:
        retol(ctx, TAGLINE, 560, 120, t - 1.6, 40, BLUE)
    if q < 1:
        ctx.rectangle(W * q, 0, W * (1 - q), H); ctx.set_source_surface(PAPER_SURF); ctx.fill()


INTRO_BLOC = Bloc(INTRO, [(0.0, intro)])
FINAL_BLOC = Bloc(FINAL, [(0.0, final)])

if __name__ == "__main__":
    qui = INTRO_BLOC if sys.argv[1] == "intro" else FINAL_BLOC
    if sys.argv[2] == "fotos":
        qui.fotos(sys.argv[3:], f"/tmp/{sys.argv[1]}")
    else:
        qui.render(sys.argv[3])
