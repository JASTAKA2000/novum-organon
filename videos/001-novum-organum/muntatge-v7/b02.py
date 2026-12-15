"""Bloc 2. Una clau de lectura: el paradigma (Kuhn, amb llibertat)."""
from escenes import *


def kuhn(ctx, t, d):  # «Per entendre-ho, farem servir el vocabulari de Thomas Kuhn…»
    targeta(ctx, W / 2, 520, 900, 380, [("Thomas Kuhn", INK), ("1922–1996", GREY), ("philosopher and historian", BLUE), ("of science", BLUE)],
            spring(t / 0.5), mida=56)


def regla(ctx, t, d):  # «Kuhn proposava una regla de lectura: davant d'un absurd aparent…»
    arxiu(ctx, "I22.jpg", 0, (0.0, 0.0, 1.0, 1.0), (0.0, 0.0, 1.0, 1.0), marc=(200, 120, 560, 840))
    targeta(ctx, 1260, 420, 820, 300, ["“An apparent absurdity…”"], spring((t - 0.6) / 0.5), mida=50)
    ratlla(ctx, 900, 420, 1620, 420, (t - 2.4) / 0.6)
    if t > 4.0:
        targeta(ctx, 1260, 760, 820, 260, [("How could a sensible", BLUE), ("person write this?", BLUE)], spring((t - 4.0) / 0.5), mida=46)


def lent(ctx, t, d):  # «Des del 1962, Kuhn parla de paradigmes…»
    arxiu(ctx, I1, 0, (0.0, 0.0, 1.0, 1.0), (0.0, 0.0, 1.0, 1.0), marc=(660, 100, 600, 880))
    r = 300; x = 760 + 400 * ease(t / 2.0)
    ctx.arc(x, 520, r, 0, 2 * math.pi); ctx.set_source_rgba(*BLUE, 0.28); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke()
    retol(ctx, "1962", 300, 200, t - 0.3, 60, ORANGE)
    retol(ctx, "Paradigm", 300, 360, t - 1.0, 60)


def tres(ctx, t, d):  # «Quan canvia el paradigma, canvien les preguntes, el que compta com a prova…»
    noms = ("Questions", "Evidence", "Explanation")
    for i, n in enumerate(noms):
        k = spring((t - 0.3 - 1.0 * i) / 0.45)
        x = 400 + 560 * i
        if k <= 0.01:
            continue
        if i == 0:
            ctx.save(); ctx.translate(x, 470); ctx.scale(k, k); text(ctx, "?", 0, 110, 320, BLUE, contorn=CREAM); ctx.restore()
        elif i == 1:
            dibuixa(ctx, "justicia", x, 470, 420 * k, t)
        else:
            diana(ctx, x, 470, 150, k)
        retol(ctx, n, x, 820, k * 2 - 1, 50)


def incommensurable(ctx, t, d):  # «Kuhn en diu incommensurabilitat: no hi ha una mesura comuna…»
    regles(ctx, W / 2, 520, t, t / 0.8)
    retol(ctx, "Incommensurable", W / 2, 250, t - 1.0, 60)
    retol(ctx, "No common measure", W / 2, 820, t - 2.6, 48, ORANGE)


def discutida(ctx, t, d):  # «La idea és discutida: per a molts filòsofs, les paraules canvien de sentit…»
    dibuixa(ctx, "lluna", W / 2, 620, 380, t)
    retol(ctx, "Disputed", W / 2, 160, t - 0.2, 56, ORANGE)
    for i, (n, x) in enumerate((("Word, old sense", 420), ("Word, new sense", 1500))):
        k = spring((t - 1.2 - 0.6 * i) / 0.4)
        targeta(ctx, x, 380, 520, 140, [n], k, mida=42)
        fletxa(ctx, x + (160 if i == 0 else -160), 460, W / 2 + (-170 if i == 0 else 170), 580, (t - 1.6 - 0.6 * i) / 0.5)


def ribes(ctx, t, d):  # «Aquí llegirem el pas d'Aristòtil a la filosofia experimental com un canvi de paradigma…»
    p = ease((t - 6.0) / 2.0)
    s = 1 - 0.35 * p
    ctx.save(); ctx.translate(W / 2, 540); ctx.scale(s, s); ctx.translate(-W / 2, -540)
    parells(ctx, t, h=600, y=520)
    ctx.rectangle(860, 300, 200, 560); ctx.set_source_rgba(*SEA, 0.6); ctx.fill()
    ctx.restore()
    if p > 0:
        for i in range(6):
            k = spring((t - 6.3 - 0.15 * i) / 0.4)
            x = 140 + 330 * i
            targeta(ctx, x, 940, 240, 90, ["?"], k, mida=40, gir=0.05 * math.sin(i))
        retol(ctx, "17th century", W / 2, 110, t - 7.0, 56)
    retol(ctx, "Paradigm change", W / 2, 960 if p <= 0 else 1040, t - 1.0, 50, ORANGE)


def pre(ctx, t, d):  # «Kuhn mateix tractava la dinàmica d'Aristòtil com un paradigma; en canvi…»
    aristotil(ctx, 560, 520, 600, t)
    retol(ctx, "Paradigm (Kuhn)", 560, 900, t - 0.6, 46, ORANGE)
    bacon(ctx, 1360, 470, 520, t)
    pila(ctx, 1360, 880, 9, t, spring((t - 3.0) / 0.5), desordre=0.6)
    retol(ctx, "Pre-paradigm (Kuhn)", 1360, 1010, t - 3.6, 42, BLUE)


ANCORES = [("", kuhn), ("Kuhn proposava", regla), ("Des del 1962", lent), ("Quan canvia el paradigma", tres),
           ("Kuhn en diu", incommensurable), ("La idea és discutida", discutida), ("Aquí llegirem", ribes),
           ("Kuhn mateix tractava", pre)]

if __name__ == "__main__":
    executa(2, ANCORES, "b02")
