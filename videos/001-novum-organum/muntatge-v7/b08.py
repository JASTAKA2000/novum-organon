"""Bloc 8. La calor, i tres animals."""
from escenes import *

PB = temps.parla(8, "francis-bacon")


def enumeracio(ctx, t, d):  # «Bacon desconfia de la inducció per simple enumeració…»
    for i in range(9):
        k = spring((t - 0.15 * i) / 0.3)
        tremola = 8 * math.sin(t * 20) * ease((t - 4.5) / 0.4) if i < 8 else 0
        c = ORANGE if i == 8 else CREAM
        if i == 8 and t < 4.2:
            continue
        targeta(ctx, 260 + 175 * i + tremola, 520, 150, 220, ["yes" if i < 8 else "no"], k, color=INK, mida=44, fons_=c, gir=0.03 * math.sin(i))
    retol(ctx, "Simple enumeration", W / 2, 180, t - 0.5, 52)
    retol(ctx, "Elimination", W / 2, 880, t - 7.0, 52, BLUE)


def taules(ctx, t, d):  # «L'exemple és la calor. Una taula de presència…»
    t0 = ara() - t
    noms = (("Presence", "I43.jpg", (0.25, 0.10, 0.75, 0.45), temps.quan(8, "Una taula de presència") - t0),
            ("Absence", "I41.jpg", (0.08, 0.08, 0.92, 0.92), temps.quan(8, "Una d'absència") - t0),
            ("Degrees", "I44.jpg", (0.18, 0.40, 0.55, 0.62), temps.quan(8, "I una de graus") - t0))
    td = temps.quan(8, "Després es descarten") - t0
    retol(ctx, "Heat", W / 2, 110, t - 0.2, 56, ORANGE)
    for i, (n, f, c, a) in enumerate(noms):
        x = 380 + 580 * i
        k = fosa_in(t, a, 0.5)
        ctx.rectangle(x - 250, 230, 500, 640); stroke_fill(ctx, CREAM, INK, 5, volum=False)
        text(ctx, n, x, 300, 46, INK)
        if k > 0.01:
            s = 1.0 + (0.15 * math.sin(t * 3) if i == 2 else 0)
            arxiu(ctx, f, 0, c, c, marc=(x - 190 * k * s, 360, 380 * k * s, 380 * k * s))
    if t > td:
        for i, q in enumerate(("light", "colour", "weight", "motion")):
            y = 930 + 0 * i
            x = 330 + 420 * i
            text(ctx, q, x, y, 44, INK)
            if i != 3:
                ratlla(ctx, x - 90, y - 14, x + 90, y - 14, (t - td - 1.0 - 0.7 * i) / 0.4)


def formiga(ctx, t, d):  # «Bacon ho resumeix amb tres animals:» + Bacon (formiga i aranya)
    bacon(ctx, 1560, 520, 620, t, PB(ara()))
    pila(ctx, 520, 760, 9, t, spring((t - 1.0) / 0.4), desordre=0.7)
    retol(ctx, "The ant", 520, 950, t - 1.6, 46)
    ta = temps.quan(8, "Els que raonen") - (ara() - t)
    if t > ta:
        arxiu(ctx, "I69.jpg", 0, (0.05, 0.05, 0.95, 0.95), (0.05, 0.05, 0.95, 0.95),
              marc=(820, 180, 520 * fosa_in(t, ta), 660 * fosa_in(t, ta)))
        retol(ctx, "The spider", 1080, 950, t - ta - 0.4, 46)
        retol(ctx, "Hortus sanitatis, 1547", 1080, 1030, t - ta - 0.4, 30, SEPIA)


def abella(ctx, t, d):  # «Els homes d'experiment, aquí, només acumulen. I el model de Bacon:» + abella
    arxiu(ctx, "I27.jpg", 0, (0.05, 0.05, 0.95, 0.95), (0.05, 0.05, 0.95, 0.95), marc=(140, 160, 480, 720))
    arxiu(ctx, "I70.jpg", 0, (0.05, 0.05, 0.95, 0.95), (0.05, 0.05, 0.95, 0.95), marc=(700, 260, 420, 540))
    bacon(ctx, 1560, 520, 620, t, PB(ara()))
    t0 = ara() - t
    retol(ctx, "The bee", 910, 900, t - (temps.quan(8, "L'abella pren") - t0), 46, ORANGE)
    retol(ctx, "Collects and transforms", 910, 1010, t - (temps.quan(8, "però el transforma") - t0), 40, BLUE)


ANCORES = [("", enumeracio), ("L'exemple és la calor", taules), ("Bacon ho resumeix", formiga),
           ("Els homes d'experiment, aquí", abella)]

if __name__ == "__main__":
    executa(8, ANCORES, "b08")
