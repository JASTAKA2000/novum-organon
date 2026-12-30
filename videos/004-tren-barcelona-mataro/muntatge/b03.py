"""Bloc 3. Un dictamen de 1841.

Miquel Biada no té retrat lliure (I6 no es fa servir): parla sense boca, amb la targeta «MIQUEL BIADA · 1841» i el
plec del dictamen, que s'il·lumina mentre parla. La frase del «clima abrasador» no surt escrita (pendent de comprovar
al PDF); la dels «braços», sí, en l'original.
"""
from b02 import *

PB = temps.parla(3, "miquel-biada")
P_CARIB = Proj((-74.0, 20.5), 120.0)
CAIXA_I20 = (0.02, 0.03, 0.98, 0.97)


def targeta_biada(ctx, x, y, k=1.0, mida=46):
    targeta_nom(ctx, x, y, "MIQUEL BIADA", "1841", k, mida=mida)


def viatge(ctx, t, d):  # «A l'Havana viu un comerciant nascut a Mataró el 1789… El 1840 torna a Catalunya.»
    mapa_atl(ctx)
    m = lloc(ctx, P_ATL, "Mataro", t, CREAM, dx=24, dy=-16)
    mc = P_ATL(*LLOCS4["Maracaibo"]); h = P_ATL(*LLOCS4["Havana"])
    lloc(ctx, P_ATL, "Maracaibo", t - 1.6, CREAM, dx=26, dy=40)
    lloc(ctx, P_ATL, "Havana", t - 2.8, CREAM, dx=-30, dy=-20)
    anada = arc_punts(m, mc, -0.18) + arc_punts(mc, h, -0.25)[1:]
    q = ara() - temps.quan(3, "El 1840")
    if q < 0:
        fx, fy = traca(ctx, anada, ease((t - 0.6) / 2.6), VERD, 6, [4, 14])
        retol(ctx, "1789", 330, 150, t - 0.3, 56, INK)
    else:
        traca(ctx, anada, 1.0, VERD, 6, [4, 14])
        tornada = arc_punts(h, m, -0.2)
        fx, fy = traca(ctx, tornada, ease(q / 1.6), VERD, 9)
        retol(ctx, "1840", 330, 150, q, 56, INK)
    ctx.arc(fx, fy, 16, 0, 2 * math.pi); stroke_fill(ctx, VERD, INK, 4)


def vaixell_cofre(ctx, t, d):  # «És un indià: així es deia dels qui tornaven d'Amèrica amb fortuna.»
    ctx.rectangle(0, 640, W, H); omple_mar(ctx)
    ctx.move_to(0, 640); ctx.line_to(W, 640); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    for k in range(3):
        yy = 720 + k * 110
        ctx.move_to(-20, yy)
        for xx in range(-20, W + 40, 40):
            ctx.line_to(xx, yy + 7 * math.sin(xx / 70 + t * 2 + k))
        ctx.set_source_rgba(*INK, 0.35); ctx.set_line_width(3); ctx.stroke()
    ctx.rectangle(-20, 600, 560, 500); stroke_fill(ctx, WOOD, INK, 6, volum=False)          # el moll
    for i in range(5):
        ctx.move_to(40 + i * 110, 600); ctx.line_to(40 + i * 110, 1100)
    ctx.set_source_rgba(*INK, 0.4); ctx.set_line_width(3); ctx.stroke()
    x = 1560 - 560 * ease(t / 3.6); y = 690 + 6 * math.sin(t * 2.4)                           # el vaixell torna
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.02 * math.sin(t * 2.4))
    for mx, h in ((-90, 400), (100, 340)):
        ctx.move_to(mx, -40); ctx.line_to(mx, -40 - h); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
        for j in range(2):
            top = -40 - h + 30 + j * h * 0.45; bot = top + h * 0.38; ww = 130 - j * 10 + 20 * j
            ctx.move_to(mx - ww / 2, top); ctx.line_to(mx + ww / 2, top)
            ctx.curve_to(mx + ww / 2 - 24, top + (bot - top) * 0.5, mx + ww / 2 - 10, bot, mx + ww / 2 + 8, bot)
            ctx.line_to(mx - ww / 2 - 8, bot)
            ctx.curve_to(mx - ww / 2 + 10, bot, mx - ww / 2 + 24, top + (bot - top) * 0.5, mx - ww / 2, top)
            ctx.close_path(); stroke_fill(ctx, CREAM, INK, 5)
    ctx.move_to(-250, -40); ctx.line_to(260, -40); ctx.line_to(190, 50); ctx.line_to(-200, 50); ctx.close_path()
    stroke_fill(ctx, (0.55, 0.38, 0.24), INK, 6)                                              # buc marró
    ctx.restore()
    q = t - 1.2                                                                                # el cofre, al moll
    if q > 0:
        k = spring(clamp(q / 0.4))
        ctx.save(); ctx.translate(280, 520); ctx.scale(k, k)
        ctx.rectangle(-150, -60, 300, 140); stroke_fill(ctx, (0.55, 0.38, 0.24), INK, 6)
        ctx.move_to(-150, -60); ctx.curve_to(-150, -150, 150, -150, 150, -60); ctx.close_path()
        stroke_fill(ctx, (0.55, 0.38, 0.24), INK, 6)
        for bx in (-100, 100):
            ctx.rectangle(bx - 12, -125, 24, 205); stroke_fill(ctx, GOLD, INK, 3, volum=False)
        ctx.rectangle(-22, -30, 44, 50); stroke_fill(ctx, GOLD, INK, 4, volum=False)
        ctx.restore()


def llotja(ctx, t, d):  # «El 1841, la Junta de Comerç de Catalunya li encarrega un dictamen…»
    lamina(ctx, "I20.jpg", CAIXA_I20, (110, 230, 1000, 690), t, zoom=0.02, d=d)
    retol(ctx, "1841", 330, 150, t - 0.4, 56, INK)
    q = ara() - temps.quan(3, "li encarrega")
    plec(ctx, 1460, 470, 400, 280, spring(clamp(q / 0.4)) if q > 0 else 0)
    targeta_biada(ctx, 1460, 800, spring(clamp((q - 0.8) / 0.4)) if q > 0.8 else 0, 42)


def pagina(ctx, x, y, w, h, k=1.0, il=0.0, linies=9):
    """Pàgina moderna (la transcripció): les ratlles es van omplint de verd."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.02); ctx.scale(k, k)
    ctx.rectangle(-w / 2, -h / 2, w, h); stroke_fill(ctx, CREAM, INK, 4)
    for i in range(linies):
        yy = -h / 2 + h * (i + 1) / (linies + 1); ll = w * (0.75 if i % 3 != 2 else 0.5)
        ctx.move_to(-w / 2 + w * 0.12, yy); ctx.line_to(-w / 2 + w * 0.12 + ll, yy)
        on = i < il
        ctx.set_source_rgb(*(VERD if on else SEPIA)); ctx.set_line_width(8 if on else 5); ctx.stroke()
    ctx.restore()


def transcripcio(ctx, t, d):  # «L'historiador Martín Rodrigo y Alharilla n'ha transcrit fragments.»
    plec(ctx, 560, 500, 520, 620, spring(clamp(t / 0.4)), obert=1.0, gir=-0.04)
    for i in range(7):                                   # manuscrit: ratlles irregulars
        yy = 300 + i * 70
        ctx.move_to(340, yy)
        for xx in range(340, 760, 20):
            ctx.line_to(xx, yy + 5 * math.sin(xx / 13 + i))
        ctx.set_source_rgba(*SEPIA, 0.9); ctx.set_line_width(5); ctx.stroke()
    fletxa(ctx, 880, 500, 1080, 500, ease((t - 0.6) / 0.6), VERD, 9)
    pagina(ctx, 1380, 500, 440, 580, spring(clamp((t - 0.9) / 0.4)), il=(t - 1.2) * 3)
    if t > 1.4:
        text(ctx, "RODRIGO, 2021", 1380, 880, 40, TINTA_PETITA)


def junta_1833(ctx, t, d):  # «Biada hi diu que el 1833 va formar part de la junta que havia d'impulsar el ferrocarril…»
    mapa_cuba(ctx)
    via_cuba(ctx, P_CUBA, ease((t - 0.3) / 1.2), ease((t - 1.5) / 1.0))
    noms_cuba(ctx, P_CUBA, 1, 1, 1)
    retol(ctx, "1833", 330, 150, t - 0.4, 56, INK)
    targeta_biada(ctx, 1480, 960, spring(clamp((t - 1.0) / 0.4)), 40)


def sis_mesos(ctx, t, d):  # «Segons ell, la majoria dels treballadors europeus i nord-americans… no van aguantar ni sis mesos.»
    mapa_cuba(ctx)
    h, b, g = via_cuba(ctx, P_CUBA, 1.0, 1.0)
    noms_cuba(ctx, P_CUBA, 1, 1, 1)
    q = ara() - temps.quan(3, "no van aguantar")
    for i in range(6):
        x = 1330 + (i % 3) * 150; y = 700 + (i // 3) * 250
        a = 1.0 if q < 0 else 1.0 - ease((q - 0.25 * i) / 0.8) * 0.85
        persona(ctx, x, y, spring(clamp((t - 0.3 - i * 0.12) / 0.35)), SEPIA, a)
    targeta_biada(ctx, 1480, 130, 1.0, 40)


def parla_biada(ctx, t, d):  # Biada: «A causa dels estralls…» (no surt escrita); narrador: «I en un altre punt…»
    targeta_biada(ctx, 960, 200, 1.0, 50)
    q = ara() - temps.quan(3, "I en un altre")
    plec(ctx, 960, 600, 560, 400, 1.0, llum=PB(ara()), obert=1.0 if q > 0.6 else 0.0)


CITA_BRACOS = ["« ser imposible pueda cultivarse el territorio", "entre los trópicos por otros brazos",
               "que los africanos o sus descendientes »"]


def bracos(ctx, t, d):  # Biada: «És impossible que el territori d'entre els tròpics…»
    targeta_biada(ctx, 960, 150, 1.0, 44)
    plec(ctx, 960, 590, 1400, 620, 1.0, llum=PB(ara()), obert=1.0, gir=-0.01)
    for i, l in enumerate(CITA_BRACOS):
        q = t - 0.3 - i * 0.5
        if q > 0:
            ctx.save(); ctx.push_group()
            text(ctx, l, 960, 470 + i * 90, 52, INK)
            ctx.pop_group_to_source(); ctx.paint_with_alpha(clamp(q / 0.4)); ctx.restore()
    if t > 1.6:
        text(ctx, "TRANSCR. RODRIGO, 2021", 700, 1000 - 160, 34, TINTA_PETITA)


def defensa(ctx, t, d):  # «Segons Rodrigo, Biada hi va defensar… l'esclavitud africana.»
    mapa_atl(ctx, P_CARIB, gruix=5)
    for poli, nom, (dx, dy) in ((CUBA, "CUBA", (-40, -110)), (PUERTO_RICO, "PUERTO RICO", (0, 80))):
        q = t - 0.4 - (0.5 if nom != "CUBA" else 0)
        if q > 0:
            poligon(ctx, P_CARIB, poli, VERD_CLAR, 5)
            pts = [P_CARIB(*p) for p in poli]
            cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
            text(ctx, nom, cx + dx, cy + dy, 40, INK, contorn=CREAM)
    plec(ctx, 1500, 330, 380, 260, spring(clamp((t - 0.8) / 0.4)))
    if t > 1.2:
        text(ctx, "RODRIGO, 2021", 1500, 530, 40, INK, contorn=CREAM)
    q = ara() - temps.quan(3, "L'Enciclopèdia")
    if q > 0:
        ctx.save(); ctx.translate(330, 800); ctx.scale(spring(clamp(q / 0.4)), spring(clamp(q / 0.4)))
        for j, col in enumerate((VERD, (0.20, 0.40, 0.38), VERD)):         # tres volums d'enciclopèdia
            ctx.rectangle(-150 + j * 100, -150, 90, 260); stroke_fill(ctx, col, INK, 5)
            ctx.rectangle(-140 + j * 100, -110, 70, 30); stroke_fill(ctx, GOLD, INK, 3, volum=False)
        ctx.restore()
        if q > 0.4:
            text(ctx, "ENCICLOPÈDIA CATALANA", 330, 1010, 40, INK, contorn=CREAM)


def argument(ctx, t, d):  # «El primer tren de Cuba hi fa d'argument.»
    P = Proj((-81.6, 22.95), 900.0)
    mapa_cuba(ctx, P)
    h, b, g = via_cuba(ctx, P, 1.0, 1.0)
    lloc(ctx, P, "Havana", 1, CREAM, dx=30, dy=-14); lloc(ctx, P, "Guines", 1, CREAM, dx=30, dy=14)
    ctx.rectangle(1180, 0, W, H); ctx.set_source_rgb(*PAPER); ctx.fill()
    ctx.move_to(1180, 0); ctx.line_to(1180, H); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    plec(ctx, 1550, 540, 520, 380, 1.0)
    targeta_biada(ctx, 1550, 880, 1.0, 40)
    fletxa(ctx, b[0] + 120, b[1], 1290, 540, ease((t - 0.5) / 1.0), BRASA, 12)


ANCORES = [("", viatge), ("És un indià", vaixell_cofre), ("El 1841", llotja), ("L'historiador", transcripcio),
           ("Biada hi diu", junta_1833), ("Segons ell", sis_mesos), ("A causa dels", parla_biada),
           ("És impossible", bracos), ("Segons Rodrigo", defensa), ("El primer tren de Cuba", argument)]

if __name__ == "__main__":
    executa(3, ANCORES, "b03")
