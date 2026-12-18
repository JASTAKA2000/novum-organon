"""Bloc 3. Per què convencia Aristòtil."""
from escenes import *

PA = temps.parla(3, "aristotil")


def aula(ctx, t, d):  # «A començaments del segle XVII, Aristòtil era el punt de referència…»
    arxiu(ctx, "I24.jpg", t / d, (0.0, 0.0, 1.0, 1.0), (0.15, 0.10, 0.85, 0.80))
    retol(ctx, "Early 1600s", W / 2, 960, t - 0.6, 52, ORANGE)


def escoles(ctx, t, d):  # «De París a Salamanca, i als col·legis jesuïtes…»
    arxiu(ctx, "I17.jpg", t / d, (0.0, 0.05, 1.0, 1.0), (0.20, 0.25, 0.80, 0.85))
    for i, n in enumerate(("Paris", "Salamanca", "Jesuit colleges")):
        retol(ctx, n, 420 + 540 * i, 180, t - 0.5 - 1.2 * i, 48)
    retol(ctx, "Leiden library, 1610", 1600, 1000, t - 0.3, 32, SEPIA)


def plural(ctx, t, d):  # «Però no era un bloc immòbil: els historiadors parlen d'aristotelismes, en plural.»
    for i in range(4):
        k = spring((t - 0.3 * i) / 0.45)
        aristotil(ctx, 360 + 400 * i, 520, 520, t, entrada=k)
        if k > 0.5:
            ctx.rectangle(360 + 400 * i - 170, 250, 340, 560); ctx.set_source_rgba(*((ORANGE, BLUE, GREEN, SEPIA)[i]), 0.18)
            ctx.fill()
    retol(ctx, "Aristotelianisms", W / 2, 940, t - 1.2, 58)


def tremolen(ctx, t, d):  # «Les columnes no eren tan fixes com volia la portada.»
    sx = 10 * math.sin(t * 23) * ease(t / 0.6)
    ctx.save(); ctx.translate(sx, 0)
    arxiu(ctx, I1, 0, (0.0, 0.0, 1.0, 1.0), (0.0, 0.0, 1.0, 1.0), marc=(660, 80, 600, 900))
    ctx.restore()


def coherent(ctx, t, d):  # «Per què convencia? Tenia bons arguments: era un sistema coherent…»
    peces(ctx, 640, 520, 0.0, t, spring((t - 1.2) / 0.5))
    retol(ctx, "A coherent system", 640, 900, t - 2.0, 50, ORANGE)
    if t > 4.2:
        arxiu(ctx, "I45.jpg", 0, (0.08, 0.08, 0.92, 0.92), (0.08, 0.08, 0.92, 0.92),
              marc=(1180, 240, 560 * fosa_in(t, 4.2), 560 * fosa_in(t, 4.2)))
        retol(ctx, "Everyday experience", 1460, 900, t - 4.8, 46)


def parla1(ctx, t, d):  # Aristòtil: «De la memòria de la mateixa cosa…»
    aristotil(ctx, 600, 540, 820, t, PA(ara()))
    for i, n in enumerate(("Sense", "Memory", "Experience")):
        retol(ctx, n, 1400, 300 + 220 * i, t - 0.5 - 1.0 * i, 52, ORANGE)
        if i:
            fletxa(ctx, 1400, 300 + 220 * i - 150, 1400, 300 + 220 * i - 70, (t - 0.3 - 1.0 * i) / 0.3, GREY, 6)


def parla2(ctx, t, d):  # Aristòtil: «És evident que els principis els hem de conèixer per inducció.»
    aristotil(ctx, 600, 540, 820, t, PA(ara()))
    for i, n in enumerate(("Sense", "Memory", "Experience", "Principles")):
        retol(ctx, n, 1400, 220 + 190 * i, 1, 48, ORANGE)
        if i:
            fletxa(ctx, 1400, 220 + 190 * i - 130, 1400, 220 + 190 * i - 60, 1, GREY, 6)
    retol(ctx, "Induction", 1700, 600, t - 1.0, 44, BLUE)


def sillogisme(ctx, t, d):  # «La inducció va dels casos a l'universal. I dels principis, el sil·logisme…»
    pila(ctx, 420, 640, 7, t, spring(t / 0.4))
    retol(ctx, "Cases", 420, 880, t - 0.3, 46)
    fletxa(ctx, 600, 560, 820, 460, (t - 0.8) / 0.5, GREY)
    retol(ctx, "Universal", 980, 420, t - 1.2, 46, ORANGE)
    k = t - 3.0
    for i, (n, c) in enumerate((("Principle", ORANGE), ("Principle", ORANGE), ("Conclusion", BLUE))):
        y = 360 + 170 * i - (0 if i < 2 else 120 * (1 - ease((k - 1.0) / 0.6)))
        targeta(ctx, 1480, y, 560, 120, [(n, c)], spring((k - 0.4 * i) / 0.4), mida=44, gir=0)
    retol(ctx, "Syllogism", 1480, 900, k - 1.6, 50)


ANCORES = [("", aula), ("De París", escoles), ("Però no era", plural), ("Les columnes no eren", tremolen),
           ("Per què convencia", coherent), ("De la memòria", parla1), ("És evident", parla2), ("La inducció va", sillogisme)]

if __name__ == "__main__":
    executa(3, ANCORES, "b03")
