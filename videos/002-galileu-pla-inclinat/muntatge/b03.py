"""Bloc 3. Matemàtic o filòsof."""
from escenes import *

PG = temps.parla(3, "galileu-galilei")


def catedres(ctx, t, d):  # «Qui tenia autoritat per parlar de la caiguda?…»
    cadira(ctx, 620, 860, 420, ease(t / 0.8), (0.70, 0.52, 0.34), "PHILOSOPHER")
    diana(ctx, 620, 330, 90, ease((t - 0.8) / 0.5))
    cadira(ctx, 1300, 860, 220, ease((t - 0.4) / 0.8), (0.70, 0.52, 0.34), "MATHEMATICIAN")
    q = ara() - temps.quan(3, "Galileu era matemàtic")
    if q > 0:  # compàs
        ctx.save(); ctx.translate(1300, 560); ctx.scale(spring(q / 0.4), spring(q / 0.4))
        ctx.move_to(0, -90); ctx.line_to(-60, 90); ctx.move_to(0, -90); ctx.line_to(60, 90)
        ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke(); ctx.arc(0, -90, 16, 0, 6.3); ctx.fill()
        ctx.restore()
    q2 = ara() - temps.quan(3, "A Pisa cobrava")
    if q2 > 0:
        for i in range(3):
            yy = 120 + min(1, max(0, q2 - i * 0.3)) * 520
            ctx.arc(1580 + i * 30, yy, 26, 0, 6.3); stroke_fill(ctx, GOLD, INK, 4)
        ctx.move_to(1520, 700); ctx.curve_to(1500, 820, 1700, 820, 1680, 700); ctx.close_path(); stroke_fill(ctx, WOOD, INK, 5)


def padua(ctx, t, d):  # «El 1610, Galileu ja fa anys que és professor a Pàdua…»
    ple(ctx, "I52.jpg", (0.0, 0.05, 1.0, 0.95), t, d=d * 0.5)
    retol(ctx, "1610", 1640, 160, t - 0.5, 70, BLUE)
    q = ara() - temps.quan(3, "Dedica als Mèdici")
    if q > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp(q / 0.4)); ctx.fill()
        ctx.arc(960, 540, 120, 0, 6.3); stroke_fill(ctx, (0.85, 0.70, 0.50), INK, 6)
        for i in range(4):
            a = q * 0.8 + i * 1.57; r = 240 + 40 * (i % 2)
            ctx.arc(960 + r * math.cos(a), 540 + 0.35 * r * math.sin(a), 20, 0, 6.3); stroke_fill(ctx, GOLD, INK, 4)


def titol(ctx, t, d):  # Galileu: «Voldria que, a més del nom de matemàtic…»
    figura(ctx, "galileu", 560, 560, 820, t, obre=PG(ara()), entrada=clamp(t / 0.4))
    retol(ctx, "GALILEO GALILEI", 560, 1010, t - 0.4, 44, INK)
    lamina(ctx, "I52.jpg", (0.3, 0.2, 0.7, 0.8), (1100, 240, 640, 520), t, d=d)


def filosof(ctx, t, d):  # «El títol de filòsof dona autoritat…»
    cadira(ctx, 960, 860, 420, 1.0, (0.70, 0.52, 0.34), "PHILOSOPHER AND MATHEMATICIAN")
    diana(ctx, 860, 330, 90, 1.0, "llum")
    k = ease(t / 1.0)
    ctx.save(); ctx.translate(1300 - 240 * k, 620 - 290 * k)
    ctx.move_to(0, -90); ctx.line_to(-60, 90); ctx.move_to(0, -90); ctx.line_to(60, 90)
    ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke(); ctx.restore()


ANCORES = [("", catedres), ("El 1610", padua), ("Voldria", titol), ("El títol de filòsof", filosof)]

if __name__ == "__main__":
    executa(3, ANCORES, "b03")
