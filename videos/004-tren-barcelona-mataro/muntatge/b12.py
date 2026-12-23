"""Bloc 12. Tancament: qui surt a la medalla.

Tot Codi: els quatre documents redibuixats (medalla de 1848, Gaceta, memòria, pedestal), el mapa I13 amb una lupa
sobre la costa (I11), el pedestal buit amb les quatre icones i l'anunci del vídeo 005.
"""
from b09 import *
from b10 import memoria, barca
from b11 import pedestal


def quatre(ctx, t, d):  # «Una medalla, un diari, una memòria i un monument: cada un tria qui surt a la imatge.»
    frases = ("Una medalla", "un diari", "una memòria", "un monument")
    rotols = ("SOCIETY", "FOUNDERS", "COMPANY", "ONE MAN")
    xs = (300, 740, 1180, 1620)
    q_tria = ara() - temps.quan(12, "cada un tria")
    for i, (fr, rt, x) in enumerate(zip(frases, rotols, xs)):
        q = ara() - temps.quan(12, fr) + (0.3 if i == 0 else 0)
        k = spring(clamp(q / 0.4)) if q > 0 else 0
        if k <= 0.01:
            continue
        actiu = q_tria > 0 or (i == 3) or (ara() < temps.quan(12, frases[i + 1]) if i < 3 else True)
        if actiu:   # s'il·lumina quan la veu l'anomena
            ctx.arc(x, 500, 210, 0, 2 * math.pi); ctx.set_source_rgba(*GOLD, 0.22); ctx.fill()
        if i == 0:
            medalla_1848(ctx, x, 500, 160, "revers", k, il=1.0)
        elif i == 1:
            gaceta(ctx, x, 500, 250, 330, k, il=12)
        elif i == 2:
            memoria(ctx, x, 500, 250, 340, k, il=None)
        else:
            pedestal(ctx, x, 700, 120, k)
        retol(ctx, rt, x, 840, q - 0.3, 44, VERD if i < 3 else ORANGE)
    if q_tria > 0:   # cada un emmarca només una part
        for x in xs:
            ctx.rectangle(x - 190, 290, 380, 420); ctx.set_source_rgba(*INK, 0.7 * clamp(q_tria / 0.4))
            ctx.set_line_width(5); ctx.set_dash([18, 12]); ctx.stroke(); ctx.set_dash([])


def sense_paraula(ctx, t, d):  # «Cap d'aquests documents no dona la paraula als traginers, als mariners…»
    mapa_atlantic(ctx, PM, cuba=1.0)
    pts = [PM(*LLOCS[n]) for n in ("Havana", "London", "Madrid", "Barcelona", "Mataro")]
    s = ease(t / 1.6)
    ctx.move_to(*pts[0])
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        f = clamp(s * 4 - i)
        if f <= 0:
            break
        ctx.line_to(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
    ctx.set_source_rgb(*VERD); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
    for (x, y) in pts:
        punt(ctx, x, y, 11)
    # lupa sobre la costa del Maresme: el Camí Ral i la platja de Mataró
    bx, by = PM(*LLOCS["Barcelona"])
    lx, ly, lr = 1340, 760, 230
    kz = spring(clamp((t - 0.6) / 0.5))
    if kz > 0.01:
        ctx.move_to(bx, by); ctx.line_to(lx, ly - lr * kz); ctx.set_source_rgba(*INK, 0.6); ctx.set_line_width(3); ctx.stroke()
        ctx.save(); ctx.arc(lx, ly, lr * kz, 0, 2 * math.pi); ctx.clip()
        P2 = Proj((2.33, 41.47), 1700)
        ctx.translate(lx - 960, ly - 540)
        costa(ctx, P2)
        linia_costa(ctx, P2, 1.0, gruix=8)
        ctx.restore()
        ctx.arc(lx, ly, lr * kz, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    # punts petits i sense nom: el Camí Ral, la platja de Mataró, el traç de Cuba
    P2 = Proj((2.33, 41.47), 1700)
    def a_lupa(lo, la):
        x, y = P2(lo, la); return x + lx - 960, y + ly - 540
    llums = [a_lupa(2.22, 41.44), a_lupa(2.33, 41.50), a_lupa(2.45, 41.528), PM(-82.6, 22.9), PM(-82.2, 22.7)]
    noms = ("traginers", "traginers", "mariners", "Cuba", "Cuba")
    for i, (x, y) in enumerate(llums):
        q = ara() - temps.quan(12, noms[i]) - (0.2 * (i % 2))
        if q > 0:
            r = 10 + 4 * math.sin(ara() * 5 + i)
            ctx.arc(x, y, r * spring(clamp(q / 0.3)), 0, 2 * math.pi); stroke_fill(ctx, ORANGE, INK, 3, volum=False)


def icona(ctx, i, x, y, k, on):
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ctx.arc(0, 0, 110, 0, 2 * math.pi); stroke_fill(ctx, GOLD if on else CREAM, INK, 5, volum=False)
    if i == 0:      # bombeta: la idea
        ctx.arc(0, -15, 45, math.pi * 0.8, math.pi * 2.2); ctx.line_to(20, 40); ctx.line_to(-20, 40); ctx.close_path()
        stroke_fill(ctx, CREAM, INK, 5, volum=False)
        ctx.rectangle(-20, 42, 40, 22); stroke_fill(ctx, SEPIA, INK, 4, volum=False)
    elif i == 1:    # pila de monedes: els diners
        for j in range(4):
            ctx.save(); ctx.scale(1, 0.35); ctx.arc(0, (50 - j * 30) / 0.35, 48, 0, 2 * math.pi); ctx.restore()
            stroke_fill(ctx, GOLD, INK, 4, volum=False)
    elif i == 2:    # pic: construir-la
        ctx.move_to(-40, 60); ctx.line_to(30, -40); ctx.set_source_rgb(*FUSTA); ctx.set_line_width(14); ctx.stroke()
        ctx.move_to(-30, -60); ctx.curve_to(20, -70, 60, -40, 70, 0); ctx.curve_to(50, -30, 20, -45, -30, -60)
        ctx.close_path(); stroke_fill(ctx, GREY, INK, 4, volum=False)
    else:           # barca: qui hi va perdre
        barca(ctx, 0, 40, 0.42, (0.30, 0.45, 0.65))
    ctx.restore()


def pedestal_buit(ctx, t, d):  # «Quan una ciutat dedica un monument… qui va tenir la idea, … o qui hi va perdre?»
    pedestal(ctx, 960, 900, 300, spring(clamp(t / 0.4)), figura=False)
    frases = ("qui va tenir la idea", "qui hi va posar els diners", "qui la va construir", "o qui hi va perdre")
    pos = ((480, 430), (800, 260), (1120, 260), (1440, 430))
    actiu = -1
    for i, fr in enumerate(frases):
        if ara() >= temps.quan(12, fr):
            actiu = i
    for i, (fr, (x, y)) in enumerate(zip(frases, pos)):
        q = ara() - temps.quan(12, fr)
        k = spring(clamp((t - 0.6 - i * 0.2) / 0.4))
        icona(ctx, i, x, y, k * (1.15 if i == actiu else 1.0), i == actiu)
    q = ara() - temps.quan(12, "o qui hi va perdre") - 0.5
    pregunta(ctx, 960, 740, 200, q, ORANGE)


def granota(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sx in (-1, 1):   # potes de darrere
        ctx.move_to(sx * 60, 40); ctx.curve_to(sx * 170, 20, sx * 190, 110, sx * 120, 120); ctx.line_to(sx * 40, 110)
        ctx.close_path(); stroke_fill(ctx, GREEN, INK, 5)
    ctx.save(); ctx.scale(1, 0.75); ctx.arc(0, 40, 110, 0, 2 * math.pi); ctx.restore(); stroke_fill(ctx, GREEN, INK, 6)
    for sx in (-1, 1):
        ctx.arc(sx * 50, -38, 26, 0, 2 * math.pi); stroke_fill(ctx, GREEN, INK, 5)
        ctx.arc(sx * 50, -38, 9, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def proper(ctx, t, d):  # «El proper vídeo: Volta contra Galvani.»
    k = spring(clamp(t / 0.5))
    granota(ctx, 960, 600, 1.1 * k)
    for i, (x, nom, c) in enumerate(((420, "VOLTA", BLUE), (1500, "GALVANI", ORANGE))):
        kk = spring(clamp((t - 0.4 - i * 0.2) / 0.4))
        silueta(ctx, x, 820, 380 * kk, INK)
        if kk > 0.9:
            text(ctx, nom, x, 900, 48, c)
    retol(ctx, "NEXT", 960, 180, t - 0.8, 64, BLUE)


ANCORES = [("", quatre), ("Cap d'aquests documents", sense_paraula), ("Quan una ciutat", pedestal_buit),
           ("El proper vídeo", proper)]

if __name__ == "__main__":
    executa(12, ANCORES, "b12")
