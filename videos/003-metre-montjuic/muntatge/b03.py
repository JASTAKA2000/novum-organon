"""Bloc 3. El pèndol o la Terra."""
from escenes import *

PT = temps.parla(3, "talleyrand")
PC = temps.parla(3, "comissio-de-l-academia")


def pendol_45(ctx, t, d):  # «Talleyrand proposa una unitat natural…»
    pendol(ctx, 620, 200, 560, 0.35 * math.sin(t * math.pi))
    globus(ctx, 1380, 540, 300, 1.0, k=spring(clamp((t - 0.6) / 0.4)))
    if t > 1.4:
        ctx.save(); ctx.translate(1380, 540); ctx.scale(1, 1)
        yy = -300 * math.sin(math.radians(45))
        ctx.move_to(-300 * math.cos(math.radians(45)), yy); ctx.line_to(300 * math.cos(math.radians(45)), yy)
        ctx.set_source_rgb(*RED); ctx.set_line_width(10); ctx.stroke(); ctx.restore()
    retol(ctx, "45°", 1380, 120, t - 1.6, 64, RED)


def assemblea(ctx, t, d):  # «El maig de 1790…»
    ple(ctx, "I41.jpg", (0.05, 0.08, 0.95, 0.80), t, d=d)
    retol(ctx, "8 MAY 1790", 1620, 130, t - 0.4, 52, NIGHT)
    q = ara() - temps.quan(3, "I vol que")
    if q > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp(q / 0.4)); ctx.fill()
        if q > 0.4:
            P = Proj((1.2, 50.0), 260)
            mapa_fr(ctx, P, q, llocs=("Paris", "London"))
            (xa, ya), (xb, yb) = P(*CIUTATS["Paris"]), P(*CIUTATS["London"])
            ctx.move_to(xa, ya); ctx.line_to(xa + (xb - xa) * ease((q - 1.0) / 1.0), ya + (yb - ya) * ease((q - 1.0) / 1.0))
            ctx.set_source_rgb(*NIGHT); ctx.set_line_width(8); ctx.set_dash([4, 16]); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke(); ctx.set_dash([])


def savis(ctx, t, d):  # «El març de 1791, una comissió…»
    retrat(ctx, "talleyrand-bust", 260, 470, 520, t)
    xs = [(640, "I15.jpg", (0.02, 0.02, 0.98, 0.70), "BORDA"), (920, "I13.jpg", (0.10, 0.05, 0.90, 0.65), "LAPLACE"),
          (1200, None, None, "LAGRANGE"), (1480, None, None, "MONGE"), (1760, "I16.png", (0.15, 0.12, 0.85, 0.75), "CONDORCET")]
    for i, (x, nom, cx, et) in enumerate(xs):
        q = t - 0.4 - i * 0.25
        if q <= 0:
            continue
        k = spring(clamp(q / 0.4)); w, h = 220 * k, 290 * k
        if nom:
            arxiu(ctx, nom, 0, cx, cx, marc=(x - w / 2, 470 - h / 2, w, h))
        else:
            caixa_buida(ctx, x, 470, 220, 290, k)
        if k > 0.9:
            text(ctx, et, x, 680, 32, INK)
    retol(ctx, "1791", 960, 900, t - 1.8, 60, NIGHT)


def es_comprova(ctx, t, d):  # «Reconeix que el pèndol…»
    pendol(ctx, 560, 200, 520, 0.3 * math.sin(t * math.pi))
    for i in range(2):
        q = t - 1.0 - i * 0.8
        if q > 0:
            ok(ctx, 900 + i * 140, 300, 90 * spring(clamp(q / 0.3)), BLUE)
    q = ara() - temps.quan(3, "La llargada del pèndol")
    if q > 0:
        full(ctx, 1380, 520, 520, 700, 10, spring(clamp(q / 0.4)), 0.02, il=PC(ara()) * 10 + q * 1.5)
        text(ctx, "« The length of the pendulum has", 1380, 940, 30, INK)
        text(ctx, "appeared in general to merit preference »", 1380, 980, 30, INK)
        text(ctx, "TRANSL. JEFFERSON, 1791", 1380, 1030, 26, SEPIA)


def segon(ctx, t, d):  # «Però el pèndol depèn del segon…»
    n = 60; s = ease(t / 1.6)
    for i in range(n):
        a0 = -math.pi / 2 + 2 * math.pi * i / n
        if i / n > s:
            break
        ctx.move_to(700, 540); ctx.arc(700, 540, 340, a0, a0 + 2 * math.pi / n); ctx.close_path()
        ctx.set_source_rgb(*(ORANGE if i == 0 and t > 2.0 else (CREAM if i % 2 else (0.90, 0.84, 0.72)))); ctx.fill()
    ctx.arc(700, 540, 340, 0, 6.3); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    retol(ctx, "1/86,400", 700, 960, t - 2.2, 56, ORANGE)
    q = ara() - temps.quan(3, "Una divisió arbitrària")
    if q > 0:
        full(ctx, 1440, 520, 480, 640, 9, spring(clamp(q / 0.4)), -0.02, il=q * 2.5)


def balanca_terra(ctx, t, d):  # «La comissió proposa la Terra…»
    inc = -0.25 * ease((t - 0.8) / 1.2)
    balanca(ctx, 960, 420, inc)
    # sobre els plats: un pèndol petit i una Terra petita, de la mateixa mida
    dy = 300 * math.sin(inc)
    pendol(ctx, 660, 380 - dy - 120, 90, 0.2 * math.sin(t * 3), k=0.9)
    globus(ctx, 1260, 460 + dy - 80, 70, 1.0)
    q = ara() - temps.quan(3, "La unitat serà")
    if q > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp(q / 0.4)); ctx.fill()
        if q > 0.4:
            globus(ctx, 760, 540, 380, ease((q - 0.4) / 1.4))
            for i in range(10):
                if q - 1.8 - i * 0.12 > 0:
                    a = math.pi / 2 * (i + 1) / 10
                    ctx.save(); ctx.translate(760, 540); ctx.scale(0.35, 1)
                    x, y = 380 * math.sin(a), -380 * math.cos(a); ctx.restore()
                    ctx.arc(760 + x * 0.35, 540 + y, 10, 0, 6.3); stroke_fill(ctx, CREAM, INK, 3, volum=False)
            retol(ctx, "1/10,000,000", 1450, 540, q - 3.0, 64, RED)


def nacions(ctx, t, d):  # «I la defensa així…»
    globus(ctx, 960, 560, 300, 1.0)
    PCt = PC(ara())
    cols = [BLUE, ORANGE, GREEN, RED, GOLD, NIGHT, SEPIA, (0.55, 0.35, 0.60)]
    for i in range(12):
        a = 2 * math.pi * i / 12 + t * 0.05; q = t - 0.4 - i * 0.08
        if q <= 0:
            continue
        x, y = 960 + math.cos(a) * 440, 560 + math.sin(a) * 400
        k = spring(clamp(q / 0.3))
        ctx.move_to(x, y + 60 * k); ctx.line_to(x, y - 60 * k); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.rectangle(x, y - 60 * k, 70 * k, 44 * k); stroke_fill(ctx, cols[i % len(cols)], INK, 3, volum=False)
    full(ctx, 960, 560, 0, 0, 0, 0)


def aprova(ctx, t, d):  # «El 26 de març…»
    ple(ctx, "I41.jpg", (0.05, 0.08, 0.95, 0.80), t, d=d)
    retol(ctx, "26 MARCH 1791", 1580, 130, t - 0.4, 52, NIGHT)
    q = ara() - temps.quan(3, "Alguns diputats")
    for i in range(6):
        qq = q - i * 0.1
        if qq > 0:
            x = 500 + i * 180; y = 760 + 8 * math.sin(t * 30 + i)
            ctx.arc(x, y, 34 * spring(clamp(qq / 0.3)), 0, 6.3); stroke_fill(ctx, GOLD, INK, 4)
    q2 = ara() - temps.quan(3, "Un altre, Goupil")
    if q2 > 0:
        full(ctx, 700 + 600 * ease(q2 / 1.5), 400, 200, 260, 6, 1.0, 0.1)
        retol(ctx, "LEAVE IT TO EXPERTS", 1500, 920, q2 - 1.6, 48, INK)


ANCORES = [("", pendol_45), ("El maig de 1790", assemblea), ("El març de 1791", savis), ("Reconeix que", es_comprova),
           ("Però el pèndol", segon), ("La comissió proposa", balanca_terra), ("I la defensa", nacions), ("El 26 de març", aprova)]

if __name__ == "__main__":
    executa(3, ANCORES, "b03")
