"""Bloc 4. La Junta i l'altra Barcelona.

La Junta de Comerç parla sense boca (veu col·lectiva): la pila de plecs a la Llotja s'il·lumina mentre parla, amb la
targeta «JUNTA DE COMERÇ · 1841». El mapa del tràfic no té vaixells ni persones: només tres línies discontínues.
"""
from b03 import *

PJ = temps.parla(4, "junta-de-comerc")
P_IBER = Proj((-1.2, 40.6), 150.0)
P_TRAFIC = Proj((-45.0, 17.5), 32.0)


def pila_llum(ctx, x, y, n, t, llum=0.0, k=1.0):
    """Pila de plecs que s'il·lumina mentre parla la Junta."""
    if llum > 0.02:
        for j in range(3):
            ctx.arc(x, y - n * 8, 170 + 26 * j + 40 * llum, 0, 2 * math.pi)
            ctx.set_source_rgba(*GOLD, 0.30 * llum * (1 - j / 3)); ctx.set_line_width(10); ctx.stroke()
    pila(ctx, x, y, n, t, k)
    if k > 0.9:   # segell sèpia al plec de dalt
        c = tuple(SEPIA[i] + (GOLD[i] - SEPIA[i]) * clamp(llum) for i in range(3))
        ctx.arc(x + 70, y - (n - 1) * 16 + 20, 26, 0, 2 * math.pi); stroke_fill(ctx, c, INK, 4)


def unanimitat(ctx, t, d):  # «La Junta de Comerç fa seves, per unanimitat, les conclusions dels informes…»
    lamina(ctx, "I20.jpg", CAIXA_I20, (110, 170, 1040, 720), t, zoom=0.02, d=d)
    pila_llum(ctx, 1480, 560, 6, t, 0.0, spring(clamp((t - 0.3) / 0.4)))
    q = ara() - temps.quan(4, "per unanimitat")
    for i in range(7):                        # set marques iguals: tots d'acord
        qq = q - 0.3 - i * 0.12
        if qq > 0:
            ok(ctx, 1240 + i * 80, 860, 54 * spring(clamp(qq / 0.3)), VERD)


def espartero(ctx, t, d):  # «…i les envia al regent Espartero.»
    mapa_atl(ctx, P_IBER)
    bx, by = P_IBER(2.17, 41.38); mx, my = P_IBER(-3.70, 40.42)
    for (x, y), nom, dx in (((bx, by), "BARCELONA", 30), ((mx, my), "MADRID", -230)):
        ctx.arc(x, y, 14, 0, 2 * math.pi); stroke_fill(ctx, CREAM, INK, 4)
        text(ctx, nom, x + dx, y + 50, 38, INK, centre=False, contorn=CREAM)
    s = ease((t - 0.2) / 1.4)
    pts = arc_punts((bx, by), (mx, my), 0.15)
    fx, fy = traca(ctx, pts, s, SEPIA, 5, [4, 14])
    plec(ctx, fx, fy - 40, 120, 84, 1.0, gir=-0.1)
    retol(ctx, "22-6-1841", 330, 150, t - 0.3, 56, INK)
    if s > 0.9:
        text(ctx, "ESPARTERO", mx, my - 130, 46, INK, contorn=CREAM)


def comissio(ctx, t, d):  # «Una comissió de la Junta, on també hi ha Biada, explica el seu neguit:»
    for i in range(7):                        # set membres; un d'ells, Biada
        q = t - 0.2 - i * 0.15
        if q <= 0:
            continue
        x = 220 + i * 247
        k = spring(clamp(q / 0.35))
        biada = i == 3
        targeta(ctx, x, 560, 210, 280, [("BIADA", INK)] if biada and t > 1.6 else [], k, mida=40,
                gir=0.02 * math.sin(i * 2.1), fons_=CREAM)
        if not (biada and t > 1.6):
            ctx.save(); ctx.translate(x, 560)
            for j in range(3):
                ctx.move_to(-60, -40 + j * 40); ctx.line_to(60 - 30 * (j % 2), -40 + j * 40)
            ctx.set_source_rgba(*SEPIA, 0.8 * k); ctx.set_line_width(5); ctx.stroke(); ctx.restore()
    if t > 1.6:
        encercla(ctx, 220 + 3 * 247 - 105, 420, 220 + 3 * 247 + 105, 700, (t - 1.6) / 0.6, VERD, 8)


CITA_JUNTA = ["« temor de que nuestro Congreso se empeñe", "inconsideradamente en la cuestión de esclavitud »"]


def parla_junta(ctx, t, d):  # Junta de Comerç: «El temor que el nostre Congrés s'entesti…»
    targeta_nom(ctx, 960, 120, "JUNTA DE COMERÇ", "1841", 1.0, mida=46)
    lamina(ctx, "I20.jpg", CAIXA_I20, (150, 250, 760, 500), t, zoom=0.02, d=d)
    ctx.save(); ctx.translate(1420, 600); ctx.scale(1.5, 1.5); ctx.translate(-1420, -600)
    pila_llum(ctx, 1420, 600, 6, t, PJ(ara()), 1.0)
    ctx.restore()
    for i, l in enumerate(CITA_JUNTA):
        q = t - 0.3 - i * 0.5
        if q > 0:
            ctx.save(); ctx.push_group()
            text(ctx, l, 960, 875 + i * 72, 48, INK)
            ctx.pop_group_to_source(); ctx.paint_with_alpha(clamp(q / 0.4)); ctx.restore()
    if t > 1.4:
        text(ctx, "TRANSCR. RODRIGO, 2021", 960, 1040, 30, TINTA_PETITA)


def fullet(ctx, x, y, k=1.0, gir=0.04):
    """Fullet prim, sol, sense segell."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.rotate(gir); ctx.scale(k, k)
    ctx.rectangle(-130, -180, 260, 360); stroke_fill(ctx, (0.93, 0.93, 0.88), INK, 4)
    ctx.rectangle(-100, -140, 200, 40); stroke_fill(ctx, VERD_CLAR, INK, 3, volum=False)
    for j in range(7):
        ctx.move_to(-100, -60 + j * 34); ctx.line_to(100 - 40 * (j % 2), -60 + j * 34)
    ctx.set_source_rgba(*SEPIA, 0.8); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def dues_barcelones(ctx, t, d):  # «Però a la Barcelona de 1841 no tothom pensa igual…» fins a «…estava dividida.»
    retol(ctx, "BARCELONA, 1841", 360, 150, t - 0.4, 54, INK)
    q_div = ara() - temps.quan(4, "Segons el Museu")
    if q_div > 0:   # l'opinió, dividida: una ratlla que parteix el paper
        a = ease(q_div / 1.0)
        ctx.rectangle(0, 0, 960, H); ctx.set_source_rgba(*SEPIA, 0.12 * a); ctx.fill()
        ctx.rectangle(960, 0, 960, H); ctx.set_source_rgba(*VERD, 0.10 * a); ctx.fill()
        ctx.move_to(960, 60); ctx.line_to(960, 60 + 960 * a)
        ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.set_dash([18, 14]); ctx.stroke(); ctx.set_dash([])
    plec(ctx, 560, 560, 560, 400, spring(clamp((t - 0.2) / 0.4)))         # el plec de la Junta, amb segell gran
    q = ara() - temps.quan(4, "El mateix any")
    if q > 0:
        fullet(ctx, 1400, 560, spring(clamp(q / 0.4)))


def trafic(ctx, t, d):  # «Segons l'historiador Martín Rodrigo y Alharilla, Biada va participar en el tràfic il·legal…»
    z = 1 + 0.04 * ease(t / d)
    ctx.save(); ctx.translate(960, 540); ctx.scale(z, z); ctx.translate(-960, -540)
    mapa_atl(ctx, P_TRAFIC)
    trams = [((-13.6, 9.6), (-82.3, 23.0), -0.05, 0.40), ((-11.0, 7.2), (-81.0, 22.9), -0.14, 0.52),
             ((-7.0, 4.6), (-79.6, 22.6), -0.24, 0.64)]
    q0 = ara() - temps.quan(4, "a través dels vaixells")
    t30 = temps.quan(4, "el 1830"); t36 = temps.quan(4, "el 1836")
    for i, ((o, f, alt, fr), a) in enumerate(zip(trams, ("1830", "1834", "1836"))):
        qi = q0 - i * 0.9
        if qi <= 0:
            continue
        pts = arc_punts(P_TRAFIC(*o), P_TRAFIC(*f), alt)
        traca(ctx, pts, ease(qi / 1.4), INK, 4, [10, 12])
        ta = t30 if i == 0 else (t36 if i == 2 else (t30 + t36) / 2)
        if ara() > ta:
            mx, my = pts[int(len(pts) * fr)]
            text(ctx, a, mx, my - 20, 40, INK, contorn=CREAM)
    ctx.restore()
    q = ara() - temps.quan(4, "En diversos casos")
    if q > 0:
        targeta(ctx, 960, 960, 520, 110, [("GASPAR PRATS", INK)], spring(clamp(q / 0.4)), mida=44)


def directiu(ctx, t, d):  # «Ho expliquem perquè, el 1844, Biada serà un dels directius del tren de Mataró.»
    plec(ctx, 620, 540, 480, 340, 1.0)
    targeta_biada(ctx, 620, 860, 1.0, 40)
    q = t - 0.6                                           # la silueta d'una via
    if q > 0:
        k = ease(q / 1.2)
        ctx.save(); ctx.translate(1380, 1000)
        for j in range(9):
            f = j / 8
            if f > k:
                break
            yy = -f * 760; ww = 300 * (1 - 0.75 * f)
            ctx.move_to(-ww, yy); ctx.line_to(ww, yy); ctx.set_source_rgb(*WOOD); ctx.set_line_width(22 * (1 - 0.6 * f)); ctx.stroke()
        for sgn in (-1, 1):
            ctx.move_to(sgn * 220, 0); ctx.line_to(sgn * 220 * (1 - 0.75 * k), -760 * k)
            ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
        ctx.restore()
    retol(ctx, "1844", 330, 150, t - 0.4, 56, INK)


ANCORES = [("", unanimitat), ("les envia", espartero), ("Una comissió", comissio), ("El temor", parla_junta),
           ("Però a la Barcelona", dues_barcelones), ("Segons l'historiador", trafic), ("Ho expliquem", directiu)]

if __name__ == "__main__":
    executa(4, ANCORES, "b04")
