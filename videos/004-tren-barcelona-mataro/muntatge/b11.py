"""Bloc 11. Com es fa un creador.

Codi: línia de temps, medalles redibuixades (1848; la de 1910 és una recreació), plana de diari de 1948 sense
capçalera real (I28 té drets), pedestal a contrallum sense l'escultura (I29), placa de carrer, fila de siluetes i
silueta d'indià. Arxiu: la rèplica de 1948 (I5), retallada a la locomotora, sense la tripulació ni la dona del fons.
"""
from b09 import *

BRONZE_ = (0.66, 0.52, 0.30)
ANYS = {"1848": 300, "1910": 740, "1948": 1180, "2021": 1620}
CAIXA_I5 = (0.43, 0.24, 0.94, 0.80)   # de la caldera al davant: fora la cabina (tripulació) i la dona de la dreta


def linia_temps(ctx, actius, y=150):
    ctx.move_to(160, y); ctx.line_to(1760, y); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    for a, x in ANYS.items():
        on = a in actius
        ctx.arc(x, y, 18 if on else 11, 0, 2 * math.pi); stroke_fill(ctx, VERD if on else CREAM, INK, 4, volum=False)
        if on:
            text(ctx, a, x, y - 36, 44, INK, contorn=CREAM)


def medalla_1910(ctx, x, y, r, cara="anvers", k=1.0):
    """Recreació (no se n'ha trobat cap reproducció lliure): el text que dona F46."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ctx.arc(10, 14, r, 0, 2 * math.pi); ctx.set_source_rgba(*INK, 0.25); ctx.fill()
    ctx.arc(0, 0, r, 0, 2 * math.pi); stroke_fill(ctx, BRONZE_, INK, 6)
    ctx.arc(0, 0, r * 0.9, 0, 2 * math.pi); ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(3); ctx.stroke()
    linies = (["MATARÓ", "A SU PRECLARO", "HIJO", "MIGUEL", "BIADA", "1910"] if cara == "anvers"
              else ["TRIBUTO AL PRIMER", "FERRO CARRIL", "EN ESPAÑA", "1848"])
    n = len(linies); m = r * 0.13
    for i, l in enumerate(linies):
        text(ctx, l, 0, (i - (n - 1) / 2) * m * 1.35 + m * 0.35, m, INK)
    ctx.restore()


def gira(ctx, x, y, f, dibuix):
    """Dibuixa una moneda que gira (f 0-1); dibuix(cara) a mitja volta canvia de cara."""
    ctx.save(); ctx.translate(x, y); ctx.scale(max(0.02, abs(1 - 2 * f)) if f < 1 else 1, 1); ctx.translate(-x, -y)
    dibuix("anvers" if f < 0.5 else "revers")
    ctx.restore()


def medalles(ctx, t, d):  # «El 1848, la medalla honora la societat, i el diari, els fundadors. El 1910…»
    q10 = ara() - temps.quan(11, "El 1910")
    linia_temps(ctx, ["1848"] + (["1910"] if q10 > 0 else []))
    medalla_1848(ctx, 300, 560, 200, "revers", spring(clamp(t / 0.4)), il=1.0)
    qd = ara() - temps.quan(11, "i el diari")
    gaceta(ctx, 300, 900, 200, 260, spring(clamp(qd / 0.4)) if qd > 0 else 0, il=12, gir=0.05)
    if q10 > 0:
        qr = ara() - temps.quan(11, "Al revers")
        f = clamp(qr / 0.5) if qr > 0 else 0.0
        gira(ctx, 900, 580, f, lambda c: medalla_1910(ctx, 900, 580, 300, c, spring(clamp(q10 / 0.4))))
        text(ctx, "RECONSTRUCTION", 900, 950, 30, INK)
        text(ctx, "MATARÓ, 1910", 900, 1000, 30, INK)
        # el nom ja hi és el 1910: subratllat taronja
        if f == 0 and q10 > 2.0:
            ctx.move_to(840, 688); ctx.line_to(840 + 120 * ease((q10 - 2.0) / 0.5), 688)
            ctx.set_source_rgb(*ORANGE); ctx.set_line_width(8); ctx.stroke()
        if f >= 1 and qr > 1.0:
            ratlla(ctx, 790, 636, 1010, 636, (qr - 1.0) / 0.6, ORANGE)


def pedestal(ctx, x, y, h, k=1.0, figura=True):
    """Pedestal a contrallum. figura: una forma genèrica fosca (no reprodueix l'escultura de 1948)."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    ctx.rectangle(-160, -60, 320, 60); ctx.rectangle(-120, -h, 240, h - 60); ctx.rectangle(-145, -h - 30, 290, 30)
    ctx.set_source_rgb(*INK); ctx.fill()
    if figura:
        ctx.arc(0, -h - 230, 34, 0, 2 * math.pi); ctx.fill()
        ctx.move_to(-60, -h - 190); ctx.line_to(60, -h - 190); ctx.line_to(80, -h - 30); ctx.line_to(-80, -h - 30)
        ctx.close_path(); ctx.fill()
    ctx.restore()


def plana(ctx, x, y, w, h, k=1.0, gir=0.02, color=CREAM, titol=None):
    """Plana de diari dibuixada, sense capçalera real."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.rotate(gir); ctx.scale(k, k)
    ctx.rectangle(-w / 2 + 12, -h / 2 + 14, w, h); ctx.set_source_rgba(*INK, 0.22); ctx.fill()
    ctx.rectangle(-w / 2, -h / 2, w, h); stroke_fill(ctx, color, INK, 4, volum=False)
    ctx.rectangle(-w * 0.42, -h * 0.44, w * 0.84, h * 0.07); ctx.set_source_rgba(*INK, 0.85); ctx.fill()
    if titol:
        text(ctx, titol, 0, -h * 0.24, w * 0.1, INK)
    for c in range(2):
        for i in range(12):
            yy = -h * 0.14 + i * h * 0.05
            x0 = -w * 0.42 + c * w * 0.44
            ctx.move_to(x0, yy); ctx.line_to(x0 + w * 0.38 * (0.6 if i % 5 == 4 else 1), yy)
    ctx.set_source_rgb(*SEPIA); ctx.set_line_width(h * 0.012); ctx.stroke()
    ctx.restore()


def centenari(ctx, t, d):  # «El 1948, en plena dictadura franquista, el relat local es fa oficial…»
    linia_temps(ctx, ["1848", "1910", "1948"])
    q_alma = ara() - temps.quan(11, "Un article del 2021")
    q_rep = ara() - temps.quan(11, "Hi ha rèplica")
    q_min = ara() - temps.quan(11, "El centenari té")
    if q_rep <= 0:
        plana(ctx, 760, 600, 640, 760, spring(clamp(t / 0.4)))
        retol(ctx, "CENTENARY, 1948", 1460, 330, t - 0.6, 50, INK)
        if q_min <= 0:
            text(ctx, "FRANCO DICTATORSHIP, 1939–1975", 1460, 900, 34, INK)
        else:
            segell(ctx, 760, 640, "APPROVED", q_min, 70, ORANGE)
            text(ctx, "MINISTRY OF PUBLIC WORKS", 1460, 860, 34, INK)
            text(ctx, "RENFE", 1460, 910, 34, INK)
    elif q_alma <= 0:
        k = spring(clamp(q_rep / 0.4))
        lamina(ctx, "I5.jpg", CAIXA_I5, (180, 330, 960 * k, 560 * k), q_rep, zoom=0.03, d=6)
        text(ctx, "REPLICA, 1948", 660, 950, 34, INK)
        text(ctx, "PHOTO: BONAVENTURA LERIS, CC BY 2.0 (CROPPED)", 660, 1000, 22, INK)
        qm = ara() - temps.quan(11, "el monument a Biada")
        pedestal(ctx, 1500, 960, 300, spring(clamp(qm / 0.4)) if qm > 0 else 0)
        if qm > 0.6:
            text(ctx, "MONUMENT, 1948", 1500, 1040, 30, INK)
    else:
        linia_temps(ctx, ["1848", "1910", "1948", "2021"])
        plana(ctx, 760, 600, 640, 760, spring(clamp(q_alma / 0.4)), gir=-0.015, color=(0.99, 0.99, 0.97),
              titol="« alma mater »")
        retol(ctx, "ARTICLE, 2021", 1380, 330, q_alma - 0.4, 54, INK)
        qe = ara() - temps.quan(11, "i no esmenta")
        if qe > 0:
            caixa_buida(ctx, 1380, 640, 380, 220, spring(clamp(qe / 0.4)))
            text(ctx, "SLAVERY?", 1380, 655, 40, SEPIA)
        # placa de carrer amb el nom
        k = spring(clamp((q_alma - 1.0) / 0.4))
        if k > 0.01 and qe <= 0:
            ctx.save(); ctx.translate(1380, 660); ctx.scale(k, k)
            ctx.rectangle(-230, -60, 460, 120); stroke_fill(ctx, (0.20, 0.32, 0.55), INK, 6, volum=False)
            ctx.rectangle(-214, -44, 428, 88); ctx.set_source_rgb(*CREAM); ctx.set_line_width(3); ctx.stroke()
            text(ctx, "MIQUEL BIADA", 0, 14, 44, CREAM)
            ctx.restore()


def vaixell_buit(ctx, x, y, s, k=1.0):
    """Silueta de bergantí, només el contorn (sense persones ni càrrega)."""
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s * k, s * k)
    ctx.move_to(-200, 0); ctx.line_to(200, 0); ctx.line_to(150, 70); ctx.line_to(-170, 70); ctx.close_path()
    stroke_fill(ctx, SEPIA, INK, 5, volum=False)
    for xx, hh in ((-60, 300), (80, 340)):
        ctx.move_to(xx, 0); ctx.line_to(xx, -hh); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        for j in range(3):
            ctx.rectangle(xx - 70 + j * 8, -hh + 30 + j * 90, 140 - j * 16, 70); stroke_fill(ctx, CREAM, INK, 4, volum=False)
    ctx.restore()


def plec(ctx, x, y, k=1.0, gir=-0.04):
    """El plec del dictamen de 1841: crema amb segell sèpia (color fix del vídeo)."""
    full(ctx, x, y, 320, 420, 9, k, gir)
    if k > 0.5:
        ctx.arc(x + 90, y + 150, 36 * k, 0, 2 * math.pi); stroke_fill(ctx, SEPIA, INK, 4, volum=False)


def rodrigo(ctx, t, d):  # «El 2021, Rodrigo publica el seu estudi sobre el dictamen de 1841 i sobre els vaixells…»
    for i in range(3):
        full(ctx, 520 + i * 26, 560 - i * 18, 440, 600, 12, spring(clamp((t - i * 0.12) / 0.4)), 0.03 * (i - 1))
    retol(ctx, "RODRIGO, 2021", 560, 150, t - 0.4, 52, INK)
    qd = ara() - temps.quan(11, "sobre el dictamen")
    if qd > 0:
        plec(ctx, 1160, 470, spring(clamp(qd / 0.4)))
        text(ctx, "1841", 1160, 760, 40, INK)
    qv = ara() - temps.quan(11, "sobre els vaixells")
    if qv > 0:
        vaixell_buit(ctx, 1560, 640, 0.8, spring(clamp(qv / 0.4)))
        text(ctx, "SHIPS OF BIADA'S HOUSE", 1560, 780, 30, INK)


def pares(ctx, t, d):  # «Segons una ressenya, un llibre del 2026… «no va tenir pare, sinó pares»…»
    q_col = ara() - temps.quan(11, "com una obra col·lectiva")
    q_par = ara() - temps.quan(11, "no va tenir pare")
    q_cri = ara() - temps.quan(11, "La mateixa ressenya")
    if q_cri <= 0:
        g = ease(t / 1.6) * (1 - ease(q_col / 1.2) if q_col > 0 else 1)
        fila(ctx, 960, 900, 9, 200, 1.0, sep=170, color=INK, gran=4, g=g, resta=1 - 0.85 * g)
        if q_par > 0:
            retol(ctx, "“NOT A FATHER, BUT FATHERS”", 960, 160, q_par, 50, VERD)
        else:
            text(ctx, "BOOK BY F. ARMENGOL, 2026 (REVIEW)", 960, 140, 32, INK)
    else:
        full(ctx, 640, 540, 520, 700, 12, spring(clamp(q_cri / 0.4)), -0.02, il=None)
        for i, yy in enumerate((430, 650)):   # les dues crítiques del ressenyador
            if q_cri - 0.8 - i * 2.5 > 0:
                ctx.rectangle(430, yy - 18, 420 * ease((q_cri - 0.8 - i * 2.5) / 0.6), 36)
                ctx.set_source_rgba(*ORANGE, 0.55); ctx.fill()
        fila(ctx, 1400, 760, 5, 160, 1.0, sep=110, color=INK, gran=2, g=0.35)
        retol(ctx, "CRITICISM", 1400, 300, q_cri - 0.4, 52, ORANGE)


def indiano(ctx, x, y, h, alpha):
    """Silueta genèrica d'indià (barret de copa), sense trets: alpha 1 → plena, 0 → només el contorn."""
    s = h / 180.0
    silueta(ctx, x, y, h, INK, alpha)
    silueta(ctx, x, y, h, INK, 1.0, contorn=True)
    for fill_ in (True, False):
        ctx.rectangle(x - 26 * s, y - 214 * s, 52 * s, 40 * s); ctx.rectangle(x - 40 * s, y - 178 * s, 80 * s, 8 * s)
        if fill_:
            ctx.set_source_rgba(*INK, alpha); ctx.fill()
        else:
            ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()


def lectura(ctx, t, d):  # «En una entrevista, Rodrigo explica… No hi parla de Biada. Aplicar-ho aquí és lectura nostra.»
    q_no = ara() - temps.quan(11, "i no la relació")
    a = 1.0 - (ease(q_no / 2.5) if q_no > 0 else 0)
    indiano(ctx, 960, 900, 560, a)
    targeta(ctx, 400, 300, 560, 220, [("M. RODRIGO", INK), ("INTERVIEW, 2025", SEPIA)], spring(clamp(t / 0.4)), mida=44)
    q = ara() - temps.quan(11, "Aplicar-ho aquí")
    qb = ara() - temps.quan(11, "No hi parla de Biada")
    if qb > 0 and q <= 0:
        text(ctx, "NOT ABOUT BIADA", 1460, 320, 44, INK)
    if q > 0:
        retol(ctx, "OUR READING", 1460, 320, q, 58, VERD)


ANCORES = [("", medalles), ("El 1948", centenari), ("El 2021, Rodrigo", rodrigo), ("Segons una ressenya", pares),
           ("En una entrevista", lectura)]

if __name__ == "__main__":
    executa(11, ANCORES, "b11")
