"""Bloc 1. Ganxo: un vaixell i dues columnes (la portada com a propaganda de Bacon)."""
from escenes import *


def portada(ctx, t, d):  # «Un vaixell passa entre dues columnes. És la portada d'un llibre imprès a Londres el 1620…»
    arxiu(ctx, I1, t / d, (0.0, 0.30, 1.0, 0.85), (0.15, 0.10, 0.85, 0.75))
    retol(ctx, "1620", 1640, 180, t - 2.2, 60, ORANGE)
    retol(ctx, "Instauratio magna", W / 2, 960, t - 4.0, 50)


def columnes(ctx, t, d):  # «Són les columnes d'Hèrcules, a l'estret de Gibraltar…»
    arxiu(ctx, "I11.jpg", t / d, (0.0, 0.0, 1.0, 1.0), (0.10, 0.15, 0.90, 0.85))
    retol(ctx, "Gibraltar", W / 2, 150, t - 1.0, 54)
    retol(ctx, "The end of the known world", W / 2, 960, t - 2.8, 46, ORANGE)


def sis_parts(ctx, t, d):  # «Dins hi ha el Novum Organum, una part d'un pla de sis que no es va completar mai.»
    for i in range(6):
        k = spring((t - 0.2 - 0.15 * i) / 0.4)
        x = 360 + 240 * i
        c = BLUE if i == 1 and t > 1.6 else CREAM
        if k > 0.01:
            ctx.save(); ctx.translate(x, 520); ctx.scale(k, k)
            ctx.rectangle(-95, -150, 190, 300); stroke_fill(ctx, c, INK, 5, volum=False)
            text(ctx, str(i + 1), 0, 30, 70, INK if c == CREAM else CREAM)
            ctx.restore()
    retol(ctx, "Novum Organum", 600, 800, t - 1.8, 50)
    retol(ctx, "Never completed", 1300, 860, t - 3.4, 44, ORANGE)


def autor(ctx, t, d):  # «L'autor, Francis Bacon, és el canceller del regne.»
    bacon(ctx, 760, 540, 820, t, entrada=t / 0.5)
    retol(ctx, "Francis Bacon", 1380, 420, t - 0.6, 60)
    retol(ctx, "Lord Chancellor", 1380, 580, t - 1.8, 50, ORANGE)


def dedica(ctx, t, d):  # «Dedica l'obra al rei Jaume I d'Anglaterra, i li demana que faci recollir una història natural…»
    bacon(ctx, 520, 560, 700, t)
    targeta(ctx, 1300, 520, 760, 460, ["To King James I", "", ("“a natural and", BLUE), ("experimental history”", BLUE)],
            spring((t - 0.4) / 0.5), mida=50)


def colom(ctx, t, d):  # «La imatge del vaixell és de Bacon, que es comparava amb Colom.»
    arxiu(ctx, "I48.png", t / d, (0.0, 0.0, 1.0, 0.90), (0.05, 0.05, 0.60, 0.60), marc=(900, 120, 900, 760))
    bacon(ctx, 470, 560, 640, t)
    retol(ctx, "Columbus", 1350, 960, t - 0.8, 50)


def limit(ctx, t, d):  # «Per a ell, el saber antic era un límit, i ell el travessava.»
    arxiu(ctx, I1, t / d, (0.20, 0.45, 0.80, 0.80), (0.25, 0.50, 0.75, 0.78))
    retol(ctx, "Bacon's story", W / 2, 150, t - 0.6, 54, BLUE)


def propaganda(ctx, t, d):  # «És propaganda.»
    for i in range(7):
        k = spring((t - 0.08 * i) / 0.4)
        if k <= 0.01:
            continue
        x, y = 260 + 240 * i, 300 + 180 * math.sin(i * 1.9) + 150 * (i % 2)
        h = 420
        arxiu(ctx, I1, 0, (0, 0, 1, 1), (0, 0, 1, 1), marc=(x - h * 0.33 * k, y - h / 2 * k + 150, h * 0.66 * k, h * k))
    retol(ctx, "Propaganda", W / 2, 960, t - 0.5, 60, ORANGE)


def pregunta(ctx, t, d):  # «Però de debò el saber tenia columnes? I si n'hi havia, per què havien convençut tant de temps?»
    arxiu(ctx, I1, t / d, (0.0, 0.0, 1.0, 1.0), (0.0, 0.05, 1.0, 0.70))
    k = spring((t - 0.5) / 0.5)
    if k > 0.01:
        ctx.save(); ctx.translate(W / 2, 480); ctx.scale(k, k)
        text(ctx, "?", 0, 120, 360, ORANGE, contorn=CREAM)
        ctx.restore()


ANCORES = [("", portada), ("Són les columnes", columnes), ("Dins hi ha", sis_parts), ("L'autor", autor),
           ("Dedica l'obra", dedica), ("La imatge del vaixell", colom), ("Per a ell", limit),
           ("És propaganda", propaganda), ("Però de debò", pregunta)]

if __name__ == "__main__":
    executa(1, ANCORES, "b01")
