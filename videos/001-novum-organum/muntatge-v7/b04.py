"""Bloc 4. Explicar és donar les causes."""
from escenes import *


def causes(ctx, t, d):  # «I què vol dir explicar? Donar les causes. N'hi ha quatre…»
    dibuixa(ctx, "idol", W / 2, 540, 620, t, t / 0.5)
    pos = ((470, 300, "Matter", "material"), (1450, 300, "Form", "formal"), (470, 780, "Agent", "eficient"),
           (1450, 780, "Purpose", "final"))
    for i, (x, y, n, _) in enumerate(pos):
        retol(ctx, n, x, y, t - 3.4 - 2.2 * i, 56, ORANGE if i < 3 else GREEN)
    if t > 3.4 + 6.6:
        diana(ctx, 1700, 780, 70, spring((t - 10.0) / 0.4))
    retol(ctx, "Cycladic figure, c. 2500 BC", W / 2, 1010, t - 0.5, 30, SEPIA)


def canvi(ctx, t, d):  # «Moure's és una mena de canvi, com créixer o madurar.»
    retol(ctx, "Change", W / 2, 180, t - 0.1, 62)
    for i, n in enumerate(("Moving", "Growing", "Ripening")):
        x = 420 + 540 * i
        if i == 0:
            ctx.arc(x - 150 + 300 * ease((t - 0.4) / 1.6), 560, 60, 0, 2 * math.pi); stroke_fill(ctx, SEPIA, INK, 5)
        elif i == 1:
            dibuixa(ctx, "planta", x, 620 - 100 * ease((t - 0.8) / 1.6), 160 + 260 * ease((t - 0.8) / 1.6), t)
        else:
            q = ease((t - 1.2) / 1.6)
            ctx.arc(x, 560, 90, 0, 2 * math.pi); stroke_fill(ctx, (0.45 + 0.45 * q, 0.65 - 0.3 * q, 0.25), INK, 5)
        retol(ctx, n, x, 820, t - 0.4 - 0.4 * i, 46, ORANGE)


def elements(ctx, t, d):  # «Cada element té el seu lloc natural: el pesant va avall, el lleuger amunt.»
    arxiu(ctx, "I45.jpg", t / d, (0.0, 0.0, 1.0, 1.0), (0.08, 0.08, 0.92, 0.92), marc=(160, 140, 760, 760))
    cx, cy = 1400, 540
    for r, c in ((380, (0.93, 0.55, 0.30)), (290, (0.80, 0.88, 0.95)), (200, SEA), (110, LAND)):
        ctx.arc(cx, cy, r, 0, 2 * math.pi); stroke_fill(ctx, c, INK, 5, volum=False)
    for n, y in (("Fire", cy - 335), ("Air", cy - 245), ("Water", cy - 155), ("Earth", cy + 10)):
        text(ctx, n, cx, y, 36, INK)
    retol(ctx, "The four elements (1472)", 540, 1000, t - 0.3, 34, SEPIA)


def pedra(ctx, t, d):  # «La pedra cau, la flama puja: una experiència comuna…»
    cx, cy = 960, 540
    for r, c in ((420, (0.93, 0.55, 0.30)), (320, (0.80, 0.88, 0.95)), (220, SEA), (120, LAND)):
        ctx.arc(cx, cy, r, 0, 2 * math.pi); stroke_fill(ctx, c, INK, 5, volum=False)
    y = 180 + 300 * ease((t % 3.2) / 1.6)
    ctx.arc(cx - 40, y, 36, 0, 2 * math.pi); stroke_fill(ctx, GREY, INK, 5)
    fy = 360 - 220 * ease((t % 3.2) / 1.6)
    arxiu(ctx, "I44.jpg", 0, (0.18, 0.40, 0.55, 0.62), (0.18, 0.40, 0.55, 0.62), marc=(cx + 120, fy, 180, 160))
    if t > 3.0:
        k = (t - 3.0)
        arxiu(ctx, "I43.jpg", 0, (0.25, 0.10, 0.75, 0.45), (0.25, 0.10, 0.75, 0.45),
              marc=(1500, 200, 300 * fosa_in(t, 3.0), 300 * fosa_in(t, 3.0)))
        arxiu(ctx, "I41.jpg", 0, (0.08, 0.08, 0.92, 0.92), (0.08, 0.08, 0.92, 0.92),
              marc=(1500, 580, 300 * fosa_in(t, 3.6), 300 * fosa_in(t, 3.6)))
        retol(ctx, "Common experience", 400, 960, k - 0.5, 48, ORANGE)


def pendol(ctx, t, d):  # «Per això, segons Kuhn, on Galileu hi veia un pèndol, un aristotèlic hi veia…»
    for i, x in enumerate((600, 1320)):
        a = 0.5 * math.sin(t * 2.2)
        px, py = x + 360 * math.sin(a), 220 + 360 * math.cos(a)
        ctx.move_to(x, 220); ctx.line_to(px, py); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        ctx.arc(px, py, 46, 0, 2 * math.pi); stroke_fill(ctx, GREY, INK, 5)
        ctx.move_to(x - 120, 220); ctx.line_to(x + 120, 220); ctx.set_line_width(12); ctx.stroke()
        if i == 0:
            fletxa(ctx, px, py + 60, px, py + 200, 1, ORANGE, 8)
        else:
            ctx.arc(x, 220, 360, math.pi / 2 - 0.5, math.pi / 2 + 0.5); ctx.set_dash([14, 12])
            ctx.set_source_rgb(*BLUE); ctx.set_line_width(6); ctx.stroke(); ctx.set_dash([])
    retol(ctx, "Falling with difficulty", 600, 900, t - 3.4, 44, ORANGE)
    retol(ctx, "A pendulum", 1320, 900, t - 1.4, 44, BLUE)
    retol(ctx, "Kuhn", W / 2, 110, t - 0.4, 44)
    if t > 1.2:
        arxiu(ctx, "I62.jpg", 0, (0, 0, 1, 1), (0, 0, 1, 1), marc=(1640, 820, 240 * fosa_in(t, 1.2), 200 * fosa_in(t, 1.2)))


ANCORES = [("", causes), ("Moure's", canvi), ("Cada element", elements), ("La pedra cau", pedra), ("Per això", pendol)]

if __name__ == "__main__":
    executa(4, ANCORES, "b04")
