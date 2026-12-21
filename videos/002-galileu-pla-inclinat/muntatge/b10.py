"""Bloc 10. Sense buscar la causa."""
from escenes import *

PV = temps.parla(10, "salviati")


def causes(ctx, t, d):  # «Per a la tradició aristotèlica, saber vol dir conèixer per les causes…» + Salviati
    cadira(ctx, 1460, 900, 380, 1.0, (0.70, 0.52, 0.34), "PHILOSOPHER")
    q = ara() - temps.quan(10, "No em sembla")
    k = clamp(q / 1.2) if q > 0 else 0
    diana(ctx, 1460 + 200 * k, 420 + 120 * k, 90, ease(t / 0.5), "llum")
    retol(ctx, "CAUSE", 1460 + 200 * k, 280 + 120 * k, t - 0.5, 44, INK)
    figura(ctx, "salviati", 520, 560, 820, t, obre=PV(ara()))
    retol(ctx, "SALVIATI", 520, 1010, t - 0.3, 44, INK)


def uniforme(ctx, t, d):  # «Es limita a demostrar com és aquest moviment…»
    s = clamp(t / 4.0)
    caiguda(ctx, 440, 160, 900, s, 30)
    passos = int(s * 8)
    for i in range(passos + 1):
        ctx.rectangle(760 + i * 110, 900 - (i + 1) * 80, 90, (i + 1) * 80); stroke_fill(ctx, BLUE, INK, 4, volum=False)
    retol(ctx, "UNIFORMLY ACCELERATED", 1200, 160, t - 0.6, 50, BLUE)
    q = ara() - temps.quan(10, "Dins d'aquesta")
    if q > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp(q / 0.4)); ctx.fill()
        lamina(ctx, "I48.jpg", (0.05, 0.05, 0.95, 0.95), (620, 100, 680, 860), q, d=6)
        retol(ctx, "1551", 1500, 200, q - 0.5, 64, ORANGE)


def teorema(ctx, t, d):  # «Als Discorsi, primer ve un teorema…»
    lamina(ctx, "I2.jpg", (0.05, 0.03, 0.95, 0.97), (1300, 160, 480, 760), t, d=d)
    ratlla(ctx, 200, 860, 360, 860, ease(t / 0.5), BLUE)
    quadrats(ctx, 200, 840, 1, 160, ease((t - 0.6) / 0.5))
    ratlla(ctx, 520, 860, 840, 860, ease((t - 1.2) / 0.5), BLUE)
    quadrats(ctx, 520, 840, 2, 160, ease((t - 1.8) / 1.0))
    q = ara() - temps.quan(10, "Després, una conseqüència")
    if q > 0:
        ctx.rectangle(150, 100, 1100, 900); ctx.set_source_rgb(*PAPER); ctx.fill()
        y = 200
        for i, n in enumerate((1, 3, 5, 7)):
            p = ease((q - i * 0.6) / 0.5)
            ctx.rectangle(240, y, 60 * n * p, 60); stroke_fill(ctx, (BLUE, ORANGE)[i % 2], INK, 4, volum=False)
            text(ctx, str(n), 200, y + 46, 48, INK)
            y += 90
        for i, n in enumerate((1, 2, 3, 4)):
            quadrats(ctx, 260 + i * 230, 960, n, 50, ease((q - 2.6 - i * 0.4) / 0.6))
            text(ctx, str(n * n), 300 + i * 230 + n * 10, 760 - n * 50, 44, INK)
    q2 = ara() - temps.quan(10, "El pla inclinat arriba")
    if q2 > 0:
        pla_inclinat(ctx, 1700, 1000, 520, 160, clamp(q2 / 0.8), bola_s=0.6)
        if q2 > 1:
            ok(ctx, 1660, 800, 90)


ANCORES = [("", causes), ("Es limita", uniforme), ("Als Discorsi, primer", teorema)]

if __name__ == "__main__":
    executa(10, ANCORES, "b10")
