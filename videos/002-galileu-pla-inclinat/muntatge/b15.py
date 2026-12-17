"""Bloc 15. Tancament."""
from escenes import *


def torre(ctx, t, d):  # «Tornem a la torre…»
    ctx.push_group()
    lamina(ctx, "I29.jpg", (0.05, 0.02, 0.95, 0.98), (560, 40, 800, 1000), 0)
    bola(ctx, 900, 400, 30); bola(ctx, 1010, 400, 16)
    ctx.pop_group_to_source(); ctx.paint_with_alpha(1 - 0.6 * clamp(t / 2.0))
    q = ara() - temps.quan(15, "Però els Discorsi")
    if q > 0:
        for nom, x, h in (("salviati", 420, 640), ("simplicio", 960, 680), ("sagredo", 1500, 420)):
            figura(ctx, nom, x, 620, h, t, entrada=clamp(q / 0.5))
        x = 300 + 1300 * clamp(q / 2.5)
        ctx.save(); ctx.translate(x, 200); ctx.rotate(-0.6)
        ctx.move_to(0, 0); ctx.curve_to(60, -120, 30, -240, 10, -300); ctx.curve_to(-20, -200, -40, -100, 0, 0)
        stroke_fill(ctx, CREAM, INK, 5); ctx.restore()


def dues_lectures(ctx, t, d):  # «En aquells dos dits de diferència…»
    ctx.move_to(660, 760); ctx.line_to(1260, 760); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    bola(ctx, 900, 726, 34, (0.35, 0.33, 0.32)); bola(ctx, 1020, 746, 14, (0.35, 0.33, 0.32))
    lupa(ctx, 960, 680, 220, 1.0)
    dibuixa(ctx, "aristotil", 300, 520, 560, t)
    retol(ctx, "WEIGHT", 300, 900, t - 0.5, 50, ORANGE)
    q = ara() - temps.quan(15, "Salviati hi veu")
    if q > 0:
        figura(ctx, "salviati", 1620, 520, 640, t, entrada=clamp(q / 0.4))
        medi(ctx, 1460, 200, 1800, 820, 0.6, t)
        retol(ctx, "MEDIUM", 1620, 900, q - 0.4, 50, BLUE)
    q2 = ara() - temps.quan(15, "Dos paradigmes")
    retol(ctx, "PARADIGM", 960, 150, q2, 60, INK)


def proper(ctx, t, d):  # «Al proper vídeo, el metre…»
    ctx.move_to(200, 820); ctx.curve_to(600, 560, 1000, 540, 1300, 700); ctx.line_to(1720, 760); ctx.line_to(1720, 1000)
    ctx.line_to(200, 1000); ctx.close_path(); stroke_fill(ctx, LAND, INK, 6)
    k = ease(t / 0.8)
    regle(ctx, 960, 420, 1000 * k, 100, CREAM, 1.0)
    if t > 0.8:
        ctx.move_to(1265, 380); ctx.line_to(1275, 440); ctx.set_source_rgb(*ORANGE); ctx.set_line_width(10); ctx.stroke()
    retol(ctx, "NEXT: THE METRE", 960, 220, t - 0.6, 58, BLUE)


def final_q(ctx, t, d):  # «Qui decideix quina part d'una mesura és soroll?»
    ctx.move_to(560, 700); ctx.line_to(1360, 700); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    bola(ctx, 880, 666, 34, (0.35, 0.33, 0.32)); bola(ctx, 1040, 686, 14, (0.35, 0.33, 0.32))
    lupa(ctx, 960, 560, 260, 1.0)
    pregunta(ctx, 960, 560, 240, t - 0.3, ORANGE)


ANCORES = [("", torre), ("En aquells dos dits", dues_lectures), ("Al proper vídeo", proper), ("Qui decideix", final_q)]

if __name__ == "__main__":
    executa(15, ANCORES, "b15")
