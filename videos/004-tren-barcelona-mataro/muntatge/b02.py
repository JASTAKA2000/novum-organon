"""Bloc 2. L'Havana, 1837.

També té el mapa de Cuba (P_CUBA, mapa_cuba, via_cuba) que fa servir el bloc 3.
"""
from b01 import *

P_CUBA = Proj((-82.2, 22.95), 900.0)     # oest de Cuba: l'Havana, Bejucal i Güines (esquema, no és un mapa exacte)
CAIXA_I10 = (0.09, 0.12, 0.91, 0.88)     # I10 sencera (pla general: sense zoom sobre les figures)
CAIXA_I10D = (0.0, 0.0, 1.0, 1.0)        # I10d sencera


def mapa_cuba(ctx, P=P_CUBA, gruix=5):
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgb(0.86, 0.89, 0.88); ctx.fill()
    ctx.save(); ctx.set_source_rgba(*SEPIA, 0.25); ctx.set_line_width(2)
    for i in range(-10, 11):
        x, _ = P(-82.2 + i * 0.5, 0); ctx.move_to(x, 0); ctx.line_to(x, H)
        _, y = P(0, 22.95 + i * 0.5); ctx.move_to(0, y); ctx.line_to(W, y)
    ctx.stroke(); ctx.restore()
    poligon(ctx, P, CUBA, LAND, gruix)


def via_cuba(ctx, P, p1, p2, color=VERD, gruix=12):
    """Línia de l'Havana a Bejucal (p1 0-1) i de Bejucal a Güines (p2 0-1). Torna els tres punts."""
    h, b, g = (P(*LLOCS4[n]) for n in ("Havana", "Bejucal", "Guines"))
    tram1 = arc_punts(h, b, 0.12, 20)
    tram2 = arc_punts(b, g, -0.15, 20)
    traca(ctx, tram1, p1, color, gruix)
    if p1 >= 1:
        traca(ctx, tram2, p2, color, gruix)
    return h, b, g


def noms_cuba(ctx, P, q_h=1.0, q_b=1.0, q_g=0.0):
    lloc(ctx, P, "Havana", q_h, CREAM, dx=30, dy=-14)
    lloc(ctx, P, "Bejucal", q_b, CREAM, dx=-30, dy=12)
    lloc(ctx, P, "Guines", q_g, CREAM, dx=30, dy=14)


def primer_tram(ctx, t, d):  # «El 19 de novembre de 1837 s'obre a Cuba el primer tram d'una via fèrria…»
    mapa_cuba(ctx)
    via_cuba(ctx, P_CUBA, ease((t - 1.2) / 3.0), 0)
    noms_cuba(ctx, P_CUBA, t - 0.3, t - 4.0 + 0.6)
    retol(ctx, "19-11-1837", 330, 150, t - 0.5, 56, INK)


def guines(ctx, t, d):  # «Un any després, la línia arriba a Güines.»
    mapa_cuba(ctx)
    via_cuba(ctx, P_CUBA, 1.0, ease((t - 0.2) / 1.4))
    noms_cuba(ctx, P_CUBA, 1, 1, t - 1.4)
    retol(ctx, "1838", 330, 150, t - 0.3, 56, INK)
    # línia de temps sense paraules: tren a Cuba el 1837, buit fins al 1848 a la península
    q = t - 1.4
    if q > 0:
        y = 960
        ctx.rectangle(360, y - 70, 1200, 140); stroke_fill(ctx, CREAM, INK, 4, volum=False)
        ratlla(ctx, 560, y, 1360, y, ease(q / 0.8), GRIS)
        ctx.arc(560, y, 18 * spring(clamp(q / 0.3)), 0, 2 * math.pi); stroke_fill(ctx, VERD, INK, 4)
        text(ctx, "1837", 465, y + 14, 38, VERD)
        if q > 0.8:
            ctx.arc(1360, y, 18 * spring(clamp((q - 0.8) / 0.3)), 0, 2 * math.pi); stroke_fill(ctx, CREAM, INK, 4)
            text(ctx, "1848", 1450, y + 14, 38, INK)


def sac(ctx, x, y, s, k=1.0):
    """Sac de sucre (sense marca)."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * k, s * k)
    ctx.move_to(-90, 120); ctx.curve_to(-120, 20, -100, -70, -60, -100); ctx.line_to(-40, -130); ctx.line_to(40, -130)
    ctx.line_to(60, -100); ctx.curve_to(100, -70, 120, 20, 90, 120); ctx.close_path()
    stroke_fill(ctx, (0.86, 0.76, 0.56), INK, 6)
    ctx.move_to(-55, -102); ctx.line_to(55, -102); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    for i in range(5):                      # grans de sucre que vessen
        ctx.rectangle(-20 + i * 12 - 4, -150 - (i % 2) * 14, 9, 9); stroke_fill(ctx, CREAM, INK, 2, volum=False)
    ctx.restore()


def sucre(ctx, t, d):  # «Segons l'historiador Eduardo Moyano, aquest ferrocarril va lligat al sucre.»
    lamina(ctx, "I10d.jpg", CAIXA_I10D, (140, 170, 1020, 630), t, zoom=0.015, d=d)
    text(ctx, "1857", 650, 880, 36, TINTA_PETITA)
    sac(ctx, 1480, 500, 1.4, spring(clamp((t - 0.6) / 0.4)))
    retol(ctx, "SUGAR", 1480, 820, t - 1.0, 56, INK)


def prestec(ctx, t, d):  # «Es paga amb un préstec fet a Londres, garantit per Espanya.»
    P = Proj((-40.0, 37.0), 24.0)
    mapa_atl(ctx, P)
    lx, ly = lloc(ctx, P, "London", t - 0.2, CREAM, dx=26, dy=-10)
    hx, hy = lloc(ctx, P, "Havana", t - 0.4, CREAM, dx=-30, dy=48)
    pts = arc_punts((lx, ly), (hx, hy), 0.18)
    s = ease((t - 0.8) / 2.2)
    fx, fy = traca(ctx, pts, s, GOLD, 7, [4, 16])
    if s > 0:
        ctx.arc(fx, fy, 34, 0, 2 * math.pi); stroke_fill(ctx, GOLD, INK, 5)
        ctx.arc(fx, fy, 20, 0, 2 * math.pi); ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(3); ctx.stroke()
    retol(ctx, "LONDON LOAN", 330, 150, t - 1.0, 54, INK)
    q = ara() - temps.quan(2, "garantit per Espanya")
    if q > 0:
        mx, my = P(*LLOCS4["Madrid"])
        ic_segell(ctx, mx - 40, my + 120, 60, spring(clamp(q / 0.35)))
        mid = pts[len(pts) // 3]
        ctx.move_to(mx - 40, my + 60); ctx.line_to(mx - 40 + (mid[0] - mx + 40) * ease((q - 0.3) / 0.6),
                                                  my + 60 + (mid[1] - my - 60) * ease((q - 0.3) / 0.6))
        ctx.set_source_rgb(*SEPIA); ctx.set_line_width(5); ctx.set_dash([4, 12]); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke(); ctx.set_dash([])


GRUPS = ["Tècnics", "jornalers", "presoners", "peons irlandesos", "canaris", "Africans", "I persones"]


def qui_construeix(ctx, t, d):  # «Qui el construeix? Tècnics estrangers, jornalers, presoners…»
    q0 = ara() - temps.quan(2, "Tècnics")
    if q0 < 0.9:   # el gravat del pont de l'Almendares, en pla general (sense zoom sobre les figures)
        lamina(ctx, "I10.jpg", CAIXA_I10, (260, 110, 1400, 860), t, zoom=0.01, d=d)
        if q0 > 0.5:
            ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp((q0 - 0.5) / 0.4)); ctx.fill()
        return
    fosc = ease((ara() - temps.quan(2, "infrahumanes") + 1.0) / 1.2)
    for i, frase in enumerate(GRUPS):
        q = ara() - temps.quan(2, frase)
        if i == 0:
            q = max(q, q0 - 0.9)
        if q <= 0:
            continue
        x = 200 + i * 253
        ultim = i == len(GRUPS) - 1
        for j in range(3):
            qq = q - j * 0.12
            if qq <= 0:
                continue
            col = tuple(SEPIA[c] + (INK[c] - SEPIA[c]) * 0.55 * fosc for c in range(3))
            if ultim:   # l'última fila no s'anima: apareix quieta
                persona(ctx, x, 470 + j * 230, 1.0, col, clamp(qq / 0.4))
            else:
                persona(ctx, x, 470 + j * 230, spring(clamp(qq / 0.35)), col)


ANCORES = [("", primer_tram), ("Un any després", guines), ("Segons l'historiador", sucre), ("Es paga", prestec),
           ("Qui el construeix", qui_construeix)]

if __name__ == "__main__":
    executa(2, ANCORES, "b02")
