"""Bloc 4. Els quatre ídols."""
import math, sys
from comu import *
from dibuix import *
from titella import bacon

IDOLS = [("Tribe", BLUE, 0), ("Cave", ORANGE, 1), ("Marketplace", CREAM, 2), ("Theatre", SEPIA, 3)]


def terra(ctx, y=960):
    ctx.move_to(0, y); ctx.line_to(W, y); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()


def pregunta(ctx, t, d):  # «Abans de proposar el seu mètode, Bacon fa una cosa molt moderna: es pregunta per què ens equivoquem.»
    terra(ctx)
    bacon(ctx, 760, 520, 1.0, t, 0.0, t / 0.8)
    k = spring((t - 4.0) / 0.5)
    if k > 0:
        ctx.save(); ctx.translate(1250, 330); ctx.scale(k, k)
        ctx.move_to(-170, -110); ctx.curve_to(-170, -170, 170, -170, 170, -110); ctx.line_to(170, 80)
        ctx.curve_to(170, 120, -100, 120, -130, 110); ctx.line_to(-200, 170); ctx.line_to(-170, 80); ctx.close_path()
        stroke_fill(ctx, CREAM, INK, 7)
        text(ctx, "Why do we", 0, -40, 44); text(ctx, "get it wrong?", 0, 30, 44, ORANGE)
        ctx.restore()


def cap(ctx, x, y, s):
    """Silueta de cap de perfil (la ment)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-150, 260); ctx.line_to(-150, 120); ctx.curve_to(-260, 0, -240, -260, 0, -280)
    ctx.curve_to(200, -290, 250, -120, 230, -40); ctx.line_to(280, 40); ctx.line_to(230, 60); ctx.line_to(240, 120)
    ctx.curve_to(230, 170, 150, 160, 130, 170); ctx.line_to(130, 260); ctx.close_path(); stroke_fill(ctx, SEA, INK, 8)
    ctx.restore()


def idols(ctx, t, d):  # «La seva resposta són els ídols. Imatges falses que ens enganyen la ment.»
    cap(ctx, W / 2, 560, 1.4)
    for i, (_, c, e) in enumerate(IDOLS):
        k = spring((t - 0.4 - 0.25 * i) / 0.5)
        if k > 0:
            mascara(ctx, W / 2 - 120 + 150 * (i % 2) - 40, 380 + 210 * (i // 2), 0.62 * k, c, e, t)
    retol(ctx, "Idols", 420, 200, t - 0.6, 72)
    retol(ctx, "false images", 420, 340, t - 2.6, 48, ORANGE)


def quatre(ctx, t, d):  # «N'identifica quatre.»
    for i, (nom, c, e) in enumerate(IDOLS):
        k = spring((t - 0.18 * i) / 0.45)
        if k > 0:
            mascara(ctx, 330 + 420 * i, 500, 1.2 * k, c, e, t)
            text(ctx, str(i + 1), 330 + 420 * i, 830, 80 * k, ORANGE, contorn=INK)


def persona(ctx, x, y, s, c, t, i):
    if s <= 0.001:
        return
    ctx.save(); ctx.translate(x, y + 5 * math.sin(t * 3 + i * 1.3)); ctx.scale(s, s)
    ctx.move_to(-50, 110); ctx.curve_to(-58, 10, -30, -10, 0, -10); ctx.curve_to(30, -10, 58, 10, 50, 110)
    ctx.close_path(); stroke_fill(ctx, c, INK, 6)
    ctx.arc(0, -55, 40, 0, 2 * math.pi); stroke_fill(ctx, (0.96, 0.86, 0.74), INK, 6)
    ctx.restore()


def tribu(ctx, t, d):  # «Els ídols de la tribu: els errors que compartim tots els humans.»
    cols = (BLUE, ORANGE, SEA, SEPIA, CREAM)
    for f in range(3):
        for i in range(9):
            k = spring((t - 1.4 - 0.03 * (f * 9 + i)) / 0.4)
            if k > 0:
                persona(ctx, 260 + i * 175 + 60 * (f % 2), 520 + f * 170, 0.95 * k, cols[(i + f) % 5], t, f * 9 + i)
    mascara(ctx, W / 2, 220, 0.75 * spring(t / 0.5), BLUE, 0, t)
    retol(ctx, "Idols of the Tribe", W / 2, 1010, t - 0.5, 50)


def mirall(ctx, t, d):  # «La nostra ment deforma el que percep, com un mirall que no és pla.»
    persona(ctx, 520, 560, 2.2, BLUE, t, 0)
    ctx.save(); ctx.translate(1180, 560)                       # mirall corbat
    ctx.move_to(-40, -380); ctx.curve_to(80, -120, 80, 120, -40, 380); ctx.line_to(10, 380)
    ctx.curve_to(130, 120, 130, -120, 10, -380); ctx.close_path(); stroke_fill(ctx, SEA, INK, 8)
    ctx.restore()
    w = 0.5 + 0.5 * ease((t - 0.6) / 1.2)                      # reflex deformat
    ctx.save(); ctx.translate(1500, 600); ctx.scale(2.2 * (1 + 0.9 * w + 0.15 * math.sin(t * 2.3)),
                                                    2.2 * (1 - 0.45 * w + 0.1 * math.sin(t * 1.9)))
    ctx.rotate(0.15 * w * math.sin(t * 1.3)); persona(ctx, 0, 0, 1, BLUE, t, 0); ctx.restore()


def cova(ctx, t, d):  # «Els ídols de la cova: els errors de cadascú. El que creiem per com ens han educat...»
    ctx.move_to(160, 960); ctx.curve_to(160, 260, 560, 140, 960, 140); ctx.curve_to(1360, 140, 1760, 260, 1760, 960)
    ctx.close_path(); stroke_fill(ctx, (0.55, 0.48, 0.40), INK, 8)
    ctx.move_to(520, 960); ctx.curve_to(520, 480, 700, 380, 960, 380); ctx.curve_to(1220, 380, 1400, 480, 1400, 960)
    ctx.close_path(); stroke_fill(ctx, INK, INK, 6)
    k = ease((t - 0.3) / 0.6)
    ctx.arc(1180, 560, 90 * k, 0, 2 * math.pi); ctx.set_source_rgba(*ORANGE, 0.35); ctx.fill()   # llum de foc
    persona(ctx, 900, 800, 1.3 * k, ORANGE, t, 0)
    mascara(ctx, 960, 230, 0.55 * spring(t / 0.5), ORANGE, 1, t)
    for i, (s, x) in enumerate((("Upbringing", 1580), ("Experience", 1600))):
        retol(ctx, s, x, 440 + 180 * i, t - 3.4 - 1.0 * i, 46, (BLUE, ORANGE)[i])
    retol(ctx, "Idols of the Cave", W / 2, 1010, t - 0.5, 50)


def bombolla(ctx, x, y, s, txt, t0, t):
    k = spring((t - t0) / 0.45)
    if k <= 0:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * k, s * k)
    ctx.move_to(-170, -80); ctx.curve_to(-170, -130, 170, -130, 170, -80); ctx.line_to(170, 40)
    ctx.curve_to(170, 80, 0, 80, -40, 80); ctx.line_to(-90, 140); ctx.line_to(-80, 80); ctx.curve_to(-170, 80, -170, 60, -170, 40)
    ctx.close_path(); stroke_fill(ctx, CREAM, INK, 6)
    text(ctx, txt, 0, 10, 54, INK)
    ctx.restore()


def mercat(ctx, t, d):  # «Els ídols del mercat: els errors que neixen de les paraules...»
    for i, x in enumerate((420, 960, 1500)):  # parades
        ctx.rectangle(x - 200, 640, 400, 240); stroke_fill(ctx, (0.52, 0.30, 0.18), INK, 7)
        for j in range(5):
            ctx.move_to(x - 230 + j * 92, 520); ctx.line_to(x - 230 + (j + 1) * 92, 520); ctx.line_to(x - 230 + (j + 0.5) * 92, 600)
            ctx.close_path(); stroke_fill(ctx, (ORANGE, CREAM)[j % 2], INK, 5)
        ctx.move_to(x - 200, 520); ctx.line_to(x - 200, 640); ctx.move_to(x + 200, 520); ctx.line_to(x + 200, 640)
        ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    mascara(ctx, W / 2, 230, 0.55 * spring(t / 0.5), CREAM, 2, t)
    bombolla(ctx, 450, 300, 0.9, "#@%?", 2.0, t)
    bombolla(ctx, 1470, 300, 0.9, "?!&*", 4.0, t)
    retol(ctx, "Idols of the Marketplace", W / 2, 1010, t - 0.5, 50)
    retol(ctx, "words", W / 2, 470, t - 1.7, 52, ORANGE)


def teatre(ctx, t, d):  # «I els ídols del teatre: els errors que hem après dels grans sistemes filosòfics...»
    ctx.rectangle(260, 760, 1400, 120); stroke_fill(ctx, (0.52, 0.30, 0.18), INK, 8)           # escenari
    obre = ease((t - 0.4) / 1.0)
    for sx in (-1, 1):  # cortines
        x0 = W / 2 + sx * (40 + 560 * obre)
        ctx.move_to(W / 2 + sx * 760, 120); ctx.line_to(x0, 120); ctx.curve_to(x0, 400, x0 + sx * 40, 600, x0 + sx * 10, 760)
        ctx.line_to(W / 2 + sx * 760, 760); ctx.close_path(); stroke_fill(ctx, (0.70, 0.16, 0.14), INK, 8)
    ctx.rectangle(200, 80, 1520, 80); stroke_fill(ctx, (0.70, 0.16, 0.14), INK, 8)
    if obre > 0.3:  # un «sistema»: esferes que giren, com un model del món
        ctx.save(); ctx.translate(W / 2, 470)
        ctx.arc(0, 0, 60, 0, 2 * math.pi); stroke_fill(ctx, ORANGE, INK, 6)
        for r, sp, c in ((140, 1.0, BLUE), (220, 0.6, SEA)):
            ctx.save(); ctx.scale(1, 0.4); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
            a = t * sp
            ctx.arc(r * math.cos(a), 0.4 * r * math.sin(a), 26, 0, 2 * math.pi); stroke_fill(ctx, c, INK, 5)
        ctx.restore()
    mascara(ctx, 1640, 300, 0.5 * spring((t - 0.2) / 0.5), SEPIA, 3, t)
    retol(ctx, "Idols of the Theatre", W / 2, 1010, t - 0.5, 50)


def llista(ctx, t, d):  # «Quatre segles després, encara és una bona llista de comprovació...»
    ctx.save(); ctx.translate(W / 2, 540); ctx.rotate(-0.02)
    ctx.rectangle(-430 + 14, -420 + 18, 860, 840); ctx.set_source_rgba(*INK, 0.25); ctx.fill()
    ctx.rectangle(-430, -420, 860, 840); stroke_fill(ctx, CREAM, INK, 7)
    text(ctx, "Before you believe it:", 0, -300, 50, BLUE)
    for i, (nom, c, _) in enumerate(IDOLS):
        y = -160 + 150 * i
        ctx.rectangle(-330, y - 45, 70, 70); stroke_fill(ctx, CREAM, INK, 6)
        text(ctx, nom, -220, y + 12, 56, INK, centre=False)
        p = ease((t - 1.0 - 0.7 * i) / 0.35)
        if p > 0:
            ctx.move_to(-320, y - 10); ctx.line_to(-320 + 30 * min(p * 2, 1), y + 15)
            if p > 0.5:
                ctx.line_to(-290 + 70 * (p - 0.5) * 2, y + 15 - 85 * (p - 0.5) * 2)
            ctx.set_source_rgb(*ORANGE); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()
    retol(ctx, "400 years later", 1560, 180, t - 0.3, 46, ORANGE)


PLANS = [(0.0, pregunta), (6.8, idols), (11.8, quatre), (13.4, tribu), (17.6, mirall), (21.7, cova), (28.3, mercat),
         (36.6, teatre), (46.1, llista)]
DURADA = 60.2
BLOC = Bloc(DURADA, PLANS)

if __name__ == "__main__":
    if sys.argv[1] == "fotos":
        BLOC.fotos(sys.argv[2:], "/tmp/b4")
    else:
        BLOC.render(sys.argv[2])
