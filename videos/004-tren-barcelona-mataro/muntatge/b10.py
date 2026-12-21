"""Bloc 10. Qui hi guanya i qui hi perd.

Tot Codi (l'hostal, el traginer, les barques i la memòria de la companyia, en lloc d'IA i de la portada I3, que no
té permís de la Diputació). Peces comunes: b09.py.
"""
from b09 import *


def vago(ctx, x, y, s=1.0):
    """Vagó de mercaderies petit (la càrrega, al principi, era poca)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-90, -120, 180, 70); stroke_fill(ctx, FUSTA, INK, 5)
    ctx.rectangle(-60, -150, 70, 30); stroke_fill(ctx, SEPIA, INK, 4, volum=False)
    roda(ctx, -50, -30, 26, 0); roda(ctx, 50, -30, 26, 0)
    ctx.restore()


def viatgers(ctx, t, d):  # «El 1849 el tren porta més de 680.000 viatgers…»
    n = int(682025 * ease(t / 3.2))
    k = spring(clamp(t / 0.4))
    ctx.save(); ctx.translate(960, 470); ctx.scale(k, k)
    ctx.rectangle(-460, -130, 920, 220); stroke_fill(ctx, CREAM, INK, 6, volum=False)
    text(ctx, f"{n:,}", 0, 40, 150, INK)
    ctx.restore()
    for i in range(7):   # viatgers en siluetes, molts
        q = t - 0.6 - i * 0.15
        if q > 0:
            silueta(ctx, 560 + i * 60, 860, 130 * spring(clamp(q / 0.4)), VERD)
    via(ctx, 1080, 1560, 870)
    vago(ctx, 1320, 870, 0.55)
    retol(ctx, "1849", 960, 160, t - 0.3, 60, VERD)
    text(ctx, "PERE PASCUAL", 960, 1010, 30, INK)


def accions(ctx, x0, y0, n, k=1.0, cols=6, mida=70):
    """Quadradets verds: les accions."""
    for i in range(n):
        q = k * n - i
        if q <= 0:
            break
        s = mida * spring(clamp(q))
        cx, cy = x0 + (i % cols) * (mida + 12), y0 - (i // cols) * (mida + 12)
        ctx.rectangle(cx - s / 2, cy - s / 2, s, s); stroke_fill(ctx, VERD, INK, 4, volum=False)


def dividend(ctx, t, d):  # «Segons Roser Galí, aquell any els accionistes cobren un dividend del vuit per cent»
    accions(ctx, 1040, 820, 24, clamp(t / 1.2))
    s = ease((t - 1.2) / 1.4)
    x, y = 520 + 560 * s, 420 + 120 * s - 160 * math.sin(math.pi * s)
    ctx.arc(x, y, 130, 0, 2 * math.pi); stroke_fill(ctx, GOLD, INK, 6)
    ctx.arc(x, y, 104, 0, 2 * math.pi); ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(3); ctx.stroke()
    text(ctx, "8 %", x, y + 28, 80, INK)
    retol(ctx, "SHAREHOLDERS, 1849", 1290, 160, t - 0.8, 48, VERD)
    text(ctx, "ROSER GALÍ", 960, 1010, 30, INK)


def hostal(ctx, x, y, k=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ctx.rectangle(-230, -260, 460, 260); stroke_fill(ctx, CREAM, INK, 6)
    ctx.move_to(-260, -260); ctx.line_to(0, -380); ctx.line_to(260, -260); ctx.close_path(); stroke_fill(ctx, (0.70, 0.30, 0.22), INK, 6)
    ctx.rectangle(-50, -150, 100, 150); stroke_fill(ctx, FUSTA, INK, 5)
    for xx in (-160, 110):
        ctx.rectangle(xx, -200, 60, 60); stroke_fill(ctx, SEPIA, INK, 4, volum=False)
    ctx.move_to(230, -200); ctx.line_to(330, -200); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.rectangle(270, -200, 60, 70); stroke_fill(ctx, GOLD, INK, 4, volum=False)   # rètol de l'hostal, sense lletres
    ctx.restore()


def carro(ctx, x, y, s=1.0, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-150, -150, 260, 80); stroke_fill(ctx, FUSTA, INK, 6)
    ctx.move_to(110, -110); ctx.line_to(260, -100); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    roda(ctx, -20, -60, 60, 0)
    ctx.restore()


def perdedors(ctx, t, d):  # «Qui hi perd? Hostalers, botiguers de gra, constructors de carros i traginers…»
    q = ara() - temps.quan(10, "Hostalers")
    if q <= 0:
        pregunta(ctx, 960, 520, 360, t, ORANGE)
        return
    # el Camí Ral, buit, i la via que passa per dalt
    ctx.move_to(-40, 900); ctx.curve_to(600, 820, 1200, 960, W + 40, 880); ctx.line_to(W + 40, 1000)
    ctx.curve_to(1200, 1060, 600, 920, -40, 1000); ctx.close_path(); stroke_fill(ctx, TERRA_, INK, 4, volum=False)
    via(ctx, -40, W + 40, 300, ease(q / 1.2), VERD)
    hostal(ctx, 520, 820, spring(clamp(q / 0.4)))
    for i in range(3):   # sacs de gra a la porta
        qq = q - 0.8 - i * 0.2
        if qq > 0:
            ctx.save(); ctx.translate(820 + i * 70, 830); ctx.scale(spring(clamp(qq / 0.3)), spring(clamp(qq / 0.3)))
            ctx.move_to(-28, 0); ctx.curve_to(-40, -60, -20, -80, 0, -80); ctx.curve_to(20, -80, 40, -60, 28, 0); ctx.close_path()
            stroke_fill(ctx, (0.85, 0.75, 0.50), INK, 4); ctx.restore()
    s = ease((q - 1.6) / 2.0)
    carro(ctx, 1900 - 500 * s, 940, 1.0)
    silueta(ctx, 1900 - 500 * s + 330, 940, 220, INK)
    if s >= 1:   # el traginer s'atura i mira la via
        ctx.move_to(1730, 740); ctx.line_to(1700, 360); ctx.set_source_rgb(*ORANGE); ctx.set_line_width(5)
        ctx.set_dash([10, 12]); ctx.stroke(); ctx.set_dash([])
    retol(ctx, "CAMÍ RAL", 360, 140, q - 0.6, 50, INK)


def barca(ctx, x, y, s=1.0, color=(0.30, 0.45, 0.65), gir=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(gir); ctx.scale(s, s)
    ctx.move_to(-160, -60); ctx.line_to(160, -60); ctx.curve_to(130, 10, 80, 20, 0, 20); ctx.curve_to(-80, 20, -130, 10, -160, -60)
    ctx.close_path(); stroke_fill(ctx, color, INK, 6)
    ctx.move_to(0, -60); ctx.line_to(0, -230); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()


def platja(ctx, t, q_via):
    """Platja de Mataró: sorra, mar, barques varades, la drassana i una via que s'hi acosta (q_via 0-1)."""
    ctx.rectangle(-40, 640, W + 80, 260); ctx.set_source_rgb(0.92, 0.84, 0.62); ctx.fill()
    mar(ctx, 900, t)
    # drassana: un cobert de fusta
    ctx.rectangle(1380, 470, 420, 220); stroke_fill(ctx, CREAM, INK, 5)
    ctx.move_to(1360, 470); ctx.line_to(1590, 380); ctx.line_to(1820, 470); ctx.close_path(); stroke_fill(ctx, FUSTA, INK, 5)
    for i, (x, c, g) in enumerate(((520, (0.30, 0.45, 0.65), -0.04), (880, (0.70, 0.30, 0.22), 0.03), (1180, VERD, -0.02))):
        barca(ctx, x, 800, 0.85, c, g)
    via(ctx, -40, -40 + 1300 * q_via, 610, 1.0, VERD)


def mariners(ctx, t, d):  # «A Mataró, segons l'historiador Alfons Zarzoso, els mariners…»
    platja(ctx, t, 0.4 + 0.45 * ease(t / 5.0))
    qs = ara() - temps.quan(10, "Els donen suport")
    if qs <= 0:
        retol(ctx, "MATARÓ", 330, 140, t - 0.3, 54, INK)
    # aturada: una barrera on la via vol passar
    q = t - 3.0
    if q > 0:
        x = -40 + 1300 * (0.4 + 0.45 * ease(t / 5.0)) + 40
        ctx.move_to(x, 560); ctx.line_to(x, 660); ctx.set_source_rgb(*ORANGE); ctx.set_line_width(14)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    text(ctx, "ALFONS ZARZOSO", 960, 1050, 30, INK)
    if qs > 0:
        noms = ("TOWN COUNCIL", "CIVIL GOVERNOR", "NAVY", "DEVELOPMENT")
        frases = ("l'Ajuntament", "el governador civil", "Marina", "Foment")
        for i, (nom, fr) in enumerate(zip(noms, frases)):
            qq = ara() - temps.quan(10, fr)
            if qq > 0:
                targeta(ctx, 300 + i * 440, 330, 400, 110, [(nom, INK)], spring(clamp(qq / 0.4)), mida=34,
                        gir=0.02 * (i % 2 * 2 - 1))


def estacio(ctx, t, d):  # «El desembre de 1855 hi ha accions violentes contra l'estació»
    via(ctx, -40, W + 40, 820)
    ctx.rectangle(560, 440, 800, 360); stroke_fill(ctx, CREAM, INK, 6)
    ctx.move_to(520, 440); ctx.line_to(960, 300); ctx.line_to(1400, 440); ctx.close_path(); stroke_fill(ctx, FUSTA, INK, 6)
    for i in range(4):
        ctx.rectangle(620 + i * 190, 520, 110, 180); stroke_fill(ctx, SEPIA, INK, 4, volum=False)
    retol(ctx, "20 DEC 1855", 960, 160, t - 0.3, 58, ORANGE)
    text(ctx, "MATARÓ STATION", 960, 950, 40, INK)


def memoria(ctx, x, y, w, h, k=1.0, il=None, gir=0.02):
    """Memòria de la companyia, redibuixada (sense la portada de la Diputació): títol i línies il·luminables."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.rotate(gir); ctx.scale(k, k)
    ctx.rectangle(-w / 2 + 12, -h / 2 + 14, w, h); ctx.set_source_rgba(*INK, 0.22); ctx.fill()
    ctx.rectangle(-w / 2, -h / 2, w, h); stroke_fill(ctx, CREAM, INK, 5, volum=False)
    ctx.rectangle(-w / 2 + 24, -h / 2 + 24, w - 48, h - 48); ctx.set_source_rgb(*INK); ctx.set_line_width(2); ctx.stroke()
    text(ctx, "MEMORIA", 0, -h / 2 + 0.17 * h, w * 0.14, INK)
    ctx.move_to(-w * 0.2, -h / 2 + 0.22 * h); ctx.line_to(w * 0.2, -h / 2 + 0.22 * h); ctx.set_line_width(3); ctx.stroke()
    n = 12
    for i in range(n):
        yy = -h / 2 + 0.30 * h + i * h * 0.05
        ll = w * (0.62 if i % 4 != 3 else 0.4)
        on = il is not None and i < il
        if on:
            ctx.rectangle(-ll / 2 - 4, yy - h * 0.018, ll + 8, h * 0.036); ctx.set_source_rgba(*GOLD, 0.45); ctx.fill()
        ctx.move_to(-ll / 2, yy); ctx.line_to(ll / 2, yy)
        ctx.set_source_rgb(*(INK if on else SEPIA)); ctx.set_line_width(h * (0.012 if on else 0.009)); ctx.stroke()
    # segell de la companyia: la locomotora taronja, petita
    locomotora(ctx, 30, h / 2 - 0.08 * h, w / 1400, 0, fum=False, gira=False)
    ctx.restore()


def companyia(ctx, t, d):  # «La memòria de la companyia d'aquell any diu:» + la cita
    tr = trams(10, "companyia-del-ferrocarril")[0]
    il = 12 * avanc(tr) if ara() >= tr[0] else None
    memoria(ctx, 640, 520, 600, 820, spring(clamp(t / 0.4)), il)
    text(ctx, "COMPANY REPORT", 640, 1010, 32, INK)
    targeta(ctx, 1400, 250, 560, 230, [("THE COMPANY", INK), ("", INK), ("ANNUAL REPORT · 1855", SEPIA)],
            spring(clamp((t - 0.5) / 0.4)), mida=42)
    if tr[0] <= ara() < tr[1]:
        for i in range(3):
            ph = (ara() * 1.4 + i / 3) % 1
            ctx.arc(1400, 380, 40 + 120 * ph, math.pi * 0.15, math.pi * 0.85)
            ctx.set_source_rgba(*VERD, 1 - ph); ctx.set_line_width(6); ctx.stroke()
    # «s'ha fet interminable… s'eternitzen»: un rellotge que no para i una pila de papers que creix
    q1 = ara() - temps.quan(10, "interminable")
    if q1 > 0:
        rellotge(ctx, 1260, 700, 120, (q1 * 0.6) % 1.0, spring(clamp(q1 / 0.4)))
    q2 = ara() - temps.quan(10, "es compliquen")
    if q2 > 0:
        pila(ctx, 1600, 800, min(9, 1 + int(q2 * 2.5)), t, spring(clamp(q2 / 0.4)) * 0.8, desordre=0.3)


def arenys(ctx, t, d):  # «Al final, la companyia compensa la drassana amb un terreny…»
    costa(ctx, PC)
    linia_costa(ctx, PC, 1.0)
    for nom, (lo, la) in ESTACIONS:
        x, y = PC(lo, la + 0.006); punt(ctx, x, y, 11)
    mx, my = PC(*ESTACIONS[-1][1])
    text(ctx, "MATARÓ", mx - 40, my - 50, 40, INK, contorn=CREAM)
    # el terreny vora la drassana es pinta de verd
    k = ease((t - 0.4) / 1.0)
    if k > 0:
        ctx.save(); ctx.translate(mx + 50, my + 40); ctx.rotate(-0.45)
        ctx.rectangle(-60 * k, -26, 120 * k, 52); stroke_fill(ctx, VERD, INK, 4, volum=False); ctx.restore()
        if k >= 1:
            text(ctx, "LAND", mx + 170, my + 110, 34, VERD, contorn=CREAM)
    q = ara() - temps.quan(10, "el gener de 1857")
    if q > 0:
        (xa, ya), (xb, yb) = PC(ESTACIONS[-1][1][0], ESTACIONS[-1][1][1] + 0.006), PC(ARENYS[0], ARENYS[1] + 0.004)
        s = ease(q / 1.4)
        ctx.move_to(xa, ya); ctx.line_to(xa + (xb - xa) * s, ya + (yb - ya) * s)
        ctx.set_source_rgb(*VERD); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        if s >= 1:
            punt(ctx, xb, yb, 13, CREAM)
        retol(ctx, "ARENYS, 1857", 1480, 160, q - 1.0, 54, VERD)
    else:
        bx, by = PC(*ESTACIONS[0][1])
        text(ctx, "BARCELONA", bx + 20, by + 70, 40, INK, contorn=CREAM)


def sense_veu(ctx, t, d):  # «Dels mariners, en canvi, no ens ha arribat cap frase…»
    for i in range(4):
        memoria(ctx, 600 + i * 30, 540 - i * 20, 420, 580, spring(clamp((t - i * 0.15) / 0.4)), None, 0.02 * (i - 1.5))
    k = spring(clamp((t - 0.8) / 0.4))
    if k > 0.01:
        ctx.save(); ctx.translate(1340, 520); ctx.rotate(-0.02); ctx.scale(k, k)
        ctx.rectangle(-210 + 12, -290 + 14, 420, 580); ctx.set_source_rgba(*INK, 0.22); ctx.fill()
        ctx.rectangle(-210, -290, 420, 580); stroke_fill(ctx, CREAM, INK, 5, volum=False)
        ctx.restore()
    retol(ctx, "SAILORS", 1340, 940, t - 1.3, 54, (0.30, 0.45, 0.65))


ANCORES = [("", viatgers), ("Segons Roser Galí", dividend), ("Qui hi perd", perdedors), ("A Mataró, segons", mariners),
           ("El desembre de 1855", estacio), ("La memòria de la companyia", companyia), ("Al final", arenys),
           ("Dels mariners", sense_veu)]

if __name__ == "__main__":
    executa(10, ANCORES, "b10")
