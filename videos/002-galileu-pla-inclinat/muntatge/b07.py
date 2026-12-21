"""Bloc 7. Dos dits i el buit."""
from escenes import *

PV = temps.parla(7, "salviati")
PI = temps.parla(7, "simplicio")


def dits(ctx, t, d):  # «Salviati admet que la bala gran avança la petita dos dits…»
    ctx.move_to(200, 900); ctx.line_to(1720, 900); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    bola(ctx, 860, 866, 34, (0.35, 0.33, 0.32)); bola(ctx, 1060, 830 - 0 * t, 14, (0.35, 0.33, 0.32))
    lupa(ctx, 960, 820, 230, ease(t / 0.6))
    if t > 0.8:
        text(ctx, "2 DITA", 960, 560, 60, ORANGE, contorn=CREAM)
    q = ara() - temps.quan(7, "sobretot de la resistència")
    if q > 0:
        medi(ctx, 300, 200, 1600, 860, 1.5, t, esborra=clamp(q / 2.0))


def salviati(ctx, t, d):  # Salviati: «Vaig arribar a pensar que…»
    figura(ctx, "salviati", 460, 560, 820, t, obre=PV(ara()))
    retol(ctx, "SALVIATI", 460, 1010, t - 0.3, 44, INK)
    caixa_buida(ctx, 1300, 540, 560, 720, ease(t / 0.5))
    s = clamp((t - 0.8) / 2.0)
    caiguda(ctx, 1220, 230, 840, s, 32); caiguda(ctx, 1380, 230, 840, s, 14)


def parells_(ctx, t, d):  # «És la conclusió que Aristòtil considerava impossible…»
    caixa_buida(ctx, 480, 560, 640, 760, 1.0); caixa_buida(ctx, 1440, 560, 640, 760, 1.0)
    dibuixa(ctx, "aristotil", 480, 600, 600, t); segell(ctx, 480, 240, "IMPOSSIBLE", 1.0, 50, ORANGE)
    figura(ctx, "salviati", 1440, 600, 680, t); pregunta(ctx, 1440, 230, 140, 1.0)
    q = ara() - temps.quan(7, "l'extreu")
    if q > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp(q / 0.4)); ctx.fill()
        medi(ctx, 400, 100, 1500, 620, 0.6, t)
        s = clamp((q - 0.4) / 2.0)
        caiguda(ctx, 840, 140, 620, s, 30, GOLD); caiguda(ctx, 1080, 140, 620, s * 0.99, 30, COPPER)
        text(ctx, "Au", 840, 100, 48, INK, contorn=CREAM); text(ctx, "Cu", 1080, 100, 48, INK, contorn=CREAM)
        caixa_buida(ctx, 960, 820, 500, 320, clamp(q - 1.5))
        if q > 2.0:
            ctx.set_dash([10, 14]); ctx.move_to(840, 660); ctx.line_to(840, 950); ctx.move_to(1080, 660); ctx.line_to(1080, 950)
            ctx.set_source_rgb(*BLUE); ctx.set_line_width(6); ctx.stroke(); ctx.set_dash([])


def simplicio(ctx, t, d):  # «Simplicio s'hi resisteix:» + cita
    figura(ctx, "simplicio", 800, 560, 860, t, obre=PI(ara()))
    retol(ctx, "SIMPLICIO", 800, 1010, t - 0.3, 44, INK)
    ctx.arc(1240, 560, 60, 0, 6.3); stroke_fill(ctx, CREAM, INK, 4, volum=False)  # floc de llana
    for i in range(10):
        a = i * 0.63; ctx.arc(1240 + 50 * math.cos(a), 560 + 50 * math.sin(a), 22, 0, 6.3); stroke_fill(ctx, CREAM, INK, 3, volum=False)
    ctx.rectangle(1400, 520, 120, 80); stroke_fill(ctx, (0.45, 0.47, 0.52), INK, 5)  # plom


def autor(ctx, t, d):  # «És un diàleg on Galileu escriu les rèpliques de tots tres…»
    for nom, x, h in (("salviati", 420, 640), ("simplicio", 960, 680), ("sagredo", 1500, 420)):
        figura(ctx, nom, x, 620, h, t)
    q = ara() - temps.quan(7, "Segons els historiadors")
    x = 300 + 1300 * clamp(t / 3.0)
    if q > 0:
        x = -400  # la ploma ja ha passat
    ctx.save(); ctx.translate(x, 200); ctx.rotate(-0.6)
    ctx.move_to(0, 0); ctx.curve_to(60, -120, 30, -240, 10, -300); ctx.curve_to(-20, -200, -40, -100, 0, 0)
    stroke_fill(ctx, CREAM, INK, 5); ctx.restore()
    if q > 0:
        figura(ctx, "galileu", 1240, 190, 260, t, entrada=clamp(q / 0.5))  # sobre Simplicio: les seves idees
        fletxa(ctx, 1150, 250, 1040, 300, clamp((q - 0.5) / 0.4), ORANGE, 6)
        retol(ctx, "YOUNG GALILEO'S IDEAS", 1560, 130, q - 0.4, 40, ORANGE)


ANCORES = [("", dits), ("Vaig arribar", salviati), ("És la conclusió", parells_), ("Simplicio s'hi resisteix", simplicio),
           ("És un diàleg on", autor)]

if __name__ == "__main__":
    executa(7, ANCORES, "b07")
