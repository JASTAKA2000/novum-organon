"""Bloc 2. La leyenda y los cuadernos."""
from comuns005 import *

def leyenda(ctx, t, d):
    titol(ctx, "LEGEND", W * 0.5, H * 0.45, t, 96, CREMA)
    for i in range(5):
        x = W * 0.5 + (i - 2) * 60; y = H * 0.6 - ((t * 60 + i * 37) % 160)
        llum(ctx, x, y, 60, (1, 1, 1), 0.25)


def cuadernos(ctx, t, d):
    linia_temps(ctx, t, [("1780", 0.0, None), ("MACHINES", 0.3, None), ("SKY", 0.5, None), ("METALS", 0.72, BLAU), ("SEPT. 1786", 1.0, VERD)])


def dickens(ctx, t, d):
    titol(ctx, "1856", W * 0.5, H * 0.42, t, 110, CREMA)
    titol(ctx, "HOUSEHOLD WORDS", W * 0.5, H * 0.6, t - 0.5, 56, SEPIA)


def barana(ctx, t, d):
    """Recreació: potes penjades amb ganxos de llautó en una barana de ferro (sense làmina d'època que ho mostri)."""
    y = H * 0.32
    ctx.set_source_rgb(0.18, 0.17, 0.16); ctx.set_line_width(14); ctx.move_to(W * 0.12, y); ctx.line_to(W * 0.88, y); ctx.stroke()
    for i in range(9):
        x = W * (0.14 + i * 0.09); ctx.move_to(x, y); ctx.line_to(x, H * 0.78); ctx.set_line_width(8); ctx.stroke()
    for i in range(4):
        x = W * (0.24 + i * 0.17); q = clamp((t - 0.4 - i * 0.3) / 0.5)
        if q <= 0:
            continue
        ctx.set_source_rgb(0.85, 0.62, 0.3); ctx.set_line_width(5)
        ctx.move_to(x, y); ctx.curve_to(x + 18, y + 10, x + 18, y + 40, x, y + 50); ctx.stroke()
        sw = 0.12 * math.sin(t * 2.2 + i) + (0.35 if (t % 2.6) < 0.25 and t > 2 else 0)
        ctx.save(); ctx.translate(x, y + 50); ctx.rotate(sw)
        ctx.move_to(-10, 0); ctx.curve_to(-40, 90, -30, 170, -55, 240); ctx.line_to(-20, 240); ctx.curve_to(0, 160, 10, 90, 10, 0)
        ctx.close_path(); ctx.set_source_rgb(*VERD); ctx.fill(); ctx.restore()
        if (t % 2.6) < 0.25 and t > 2:
            llum(ctx, x, y, 120, BLAU, 0.6)
    titol(ctx, "SEPT. 1786", W * 0.5, H * 0.18, t, 56, CREMA)
    titol(ctx, "RECONSTRUCTION", W * 0.5, H * 0.9, t - 0.8, 32, SEPIA)


def camillo(ctx, t, d):
    titol(ctx, "NOTEBOOK", W * 0.3, H * 0.35, t, 64, CREMA)
    titol(ctx, "BOOK", W * 0.7, H * 0.35, t - 0.6, 64, CREMA)
    titol(ctx, "CAMILLO", W * 0.3, H * 0.6, t - 1.0, 54, VERD)
    llum(ctx, W * 0.3, H * 0.57, 220, VERD, 0.5 * clamp(t - 1.0))
    titol(ctx, "CHANCE?", W * 0.7, H * 0.6, t - 2.5, 54, SEPIA)


ANCORES = [
    ("", quadre("I1", "LUIGI GALVANI, BOLOGNA")),
    ("Hace carrera", full("I2", "1765", a=(0.55, 0.52, 1.15))),
    ("Según una leyenda", diagrama(leyenda)),
    ("En 1856", diagrama(dickens)),
    ("Los cuadernos de Galvani", diagrama(cuadernos)),
    ("En septiembre de 1786", diagrama(barana)),
    ("Los cuadernos nombran", diagrama(camillo)),
    ("El libro que publicará", full("I4", None, de=(0.35, 0.5, 1.1), a=(0.62, 0.45, 1.5))),
    ("Según Marco Piccolino", full("I6", None, de=(0.6, 0.5, 1.45), a=(0.45, 0.5, 1.1))),
]
if __name__ == "__main__":
    executa(2, ANCORES, "b02")
