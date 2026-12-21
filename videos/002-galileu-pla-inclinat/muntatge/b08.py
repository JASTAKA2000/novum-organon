"""Bloc 8. Un tauló, una canal i una bola."""
from escenes import *


def padua(ctx, t, d):  # «No li renoven el contracte de Pisa…»
    mapa(ctx, 1.0, ["Pisa", "Florence", "Padua", "Venice"], ruta=["Pisa", "Padua"], pr=clamp((t - 0.5) / 1.5), coords=ITALIA)
    retol(ctx, "1592", 1460, 300, t - 1.0, 64, BLUE)


def descriu(ctx, t, d):  # «Als Discorsi, Salviati descriu un pla inclinat…»
    figura(ctx, "salviati", 380, 560, 820, t)
    lamina(ctx, "I39.png", (0.0, 0.0, 1.0, 1.0), (820, 160, 900, 560), t, d=d)
    q = ara() - temps.quan(8, "Un tauló de fusta")
    if q > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp(q / 0.4)); ctx.fill()
        pla_inclinat(ctx, 1640, 820, 1300, 260, clamp(q / 1.2), bola_s=0.0 if ara() < temps.quan(8, "Hi rodola") else clamp((ara() - temps.quan(8, "Hi rodola")) / 2.5) ** 2)
        retol(ctx, "12", 990, 940, q - 1.0, 54, INK)
        q2 = ara() - temps.quan(8, "Un extrem")
        retol(ctx, "1-2", 240, 640, q2, 54, INK)
        regle(ctx, 1100, 1000, 110, 22, CREAM, ease(q - 1.2))


def mesura(ctx, t, d):  # «Però com es mesura el temps?»
    lamina(ctx, "I56.jpg", (0.0, 0.0, 1.0, 1.0), (300, 100, 1320, 880), t, d=d)
    pregunta(ctx, 1500, 300, 300, t - 0.4)


ANCORES = [("", padua), ("Als Discorsi", descriu), ("Però com es mesura", mesura)]

if __name__ == "__main__":
    executa(8, ANCORES, "b08")
