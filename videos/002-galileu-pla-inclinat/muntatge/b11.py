"""Bloc 11. Cent vegades."""
from escenes import *

PV = temps.parla(11, "salviati")


def cent(ctx, t, d):  # «Salviati assegura que la regla dels quadrats…» + cita
    figura(ctx, "salviati", 420, 560, 820, t, obre=PV(ara()))
    retol(ctx, "SALVIATI", 420, 1010, t - 0.3, 44, INK)
    s = (t * 0.6) % 1
    for j, (llarg, alt) in enumerate(((900, 260), (900, 180), (900, 120))):
        pla_inclinat(ctx, 1760, 420 + j * 230, llarg, alt, 1.0, bola_s=((s + j * 0.33) % 1) ** 2)
    n = min(100, int(t / max(1.0, d - 0.5) * 100))
    text(ctx, str(n), 1500, 140, 90, BLUE if n < 100 else GREY, contorn=CREAM)


def experiencia(ctx, t, d):  # «Experiència, aquí, no vol dir un experiment amb data i testimonis…»
    ctx.move_to(960, 120); ctx.line_to(960, 960)
    q0 = ara() - temps.quan(11, "massa net")
    ctx.set_source_rgba(*INK, 1 - 0.6 * clamp(q0 / 1.0) if q0 > 0 else 1); ctx.set_line_width(8); ctx.stroke()
    sy = 600 - 200 * abs(math.sin(t * 0.8))
    ctx.arc(520, sy, 90, 0, 6.3); stroke_fill(ctx, GOLD, INK, 5)
    ctx.move_to(200, 680); ctx.line_to(840, 680); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    retol(ctx, "EXPERIENCE", 520, 860, t - 0.4, 50, ORANGE)
    targeta(ctx, 1420, 520, 560, 560, [("PLACE:", INK), ("DATE:", INK), ("WITNESSES:", INK)], ease((t - 0.6) / 0.5), mida=48)


def confirma(ctx, t, d):  # «L'Enciclopèdia de Filosofia de Stanford avisa…»
    lamina(ctx, "I2.jpg", (0.05, 0.03, 0.95, 0.97), (260, 140, 520, 760), t, d=d)
    fletxa(ctx, 820, 520, 1100, 520, ease((t - 0.6) / 0.6), BLUE, 12)
    pla_inclinat(ctx, 1700, 700, 560, 180, 1.0, bola_s=0.7)
    if t > 1.4:
        ok(ctx, 1500, 400, 110)
    retol(ctx, "CONFIRMATION", 1420, 900, t - 1.2, 50, BLUE)


def kuhn(ctx, t, d):  # «Kuhn ho deia de les ciències clàssiques…»
    q = ara() - temps.quan(11, "Andrew Lugg")
    nitid = 1 - 0.7 * clamp(q / 1.5) if q > 0 else 1
    for i, (nom, c, y) in enumerate((("CLASSICAL", BLUE, 380), ("BACONIAN", ORANGE, 700))):
        ratlla(ctx, 260, y, 1660, y, ease(t / 0.8), c)
        retol(ctx, nom, 360, y - 80, t - 0.4, 44, c)
    ctx.move_to(200, 540); ctx.line_to(1720, 540); ctx.set_dash([20, 16]); ctx.set_source_rgba(*INK, nitid)
    ctx.set_line_width(6); ctx.stroke(); ctx.set_dash([])
    pla_inclinat(ctx, 1160, 360, 260, 80, ease((t - 0.8) / 0.6), bola_s=0.5)
    retol(ctx, "KUHN", 1560, 160, t - 0.6, 50, INK)
    if q > 0:
        x = 900 + 0 * q; y = 700 - 320 * clamp(q / 1.2)
        ctx.arc(x, y, 30, 0, 6.3); stroke_fill(ctx, ORANGE, INK, 4)   # experiment cap a la clàssica
        y2 = 380 + 320 * clamp(q / 1.2)
        ctx.rectangle(1300, y2 - 26, 52, 52); stroke_fill(ctx, BLUE, INK, 4)  # concepte cap a la baconiana


ANCORES = [("", cent), ("Experiència, aquí", experiencia), ("L'Enciclopèdia", confirma), ("Kuhn ho deia", kuhn)]

if __name__ == "__main__":
    executa(11, ANCORES, "b11")
