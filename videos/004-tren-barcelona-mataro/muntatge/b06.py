"""Bloc 6. Qui sap fer-ho. (Peces comunes: b05.py.)"""
from b05 import *

Q6 = lambda f: temps.quan(6, f)


def locke(ctx, t, d):  # «L'enginyer anglès Joseph Locke dirigeix el projecte»
    # I21 és una fotografia: només moviment de càmera, sense animar-la (revisió 14)
    lamina(ctx, "I21.jpg", (0.10, 0.04, 0.92, 0.80), (300, 110, 640, 820), t, zoom=0.05, d=d)
    targeta(ctx, 1340, 420, 640, 150, [("JOSEPH LOCKE", INK)], spring(clamp((t - 0.4) / 0.4)), mida=56)
    q = t - 1.0
    if q > 0:   # el projecte: un plànol de via que es dibuixa
        full(ctx, 1340, 720, 520, 300, 0, spring(clamp(q / 0.4)), 0.02)
        via_planta(ctx, 1120, 1560, 720, 70, ease((q - 0.3) / 1.2))


def quatre(ctx, t, d):  # «Les quatre locomotores es fan a la casa Jones i Potts»
    for i in range(4):
        q = t - 0.2 - i * 0.25
        if q <= 0:
            continue
        x, y = 470 + (i % 2) * 980, 520 + (i // 2) * 380
        k = spring(clamp(q / 0.35))
        ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
        loco(ctx, 0, 0, 0.92, BRASA if i == 0 else CREAM, t + i, fum=False)
        ctx.restore()
    retol(ctx, "JONES & POTTS", 960, 120, t - 1.2, 56, INK)


def propietaris(ctx, t, d):  # «I com que els constructors cobren en accions…»
    via_lateral(ctx, 160, 1760, 760, ease(t / 2.4))
    for i in range(6):   # constructors (pic i pala) al llarg de la via
        q = t - 0.3 - i * 0.2
        if q > 0:
            pic_pala(ctx, 300 + i * 260, 880, 0.9 * spring(clamp(q / 0.3)), INK)
    q2 = ara() - Q6("qui construeix el tren")
    for i in range(6):   # les accions verdes del bloc 5 hi cauen al damunt
        qq = q2 - i * 0.15
        if qq > 0:
            y = -60 + (680 - -60) * ease(qq / 0.6)
            quadret(ctx, 300 + i * 260, y, 70)
    retol(ctx, "SHARES", 960, 170, q2 - 0.3, 56, VERD)
    q3 = ara() - Q6("propietari")
    if q3 > 0:
        for i in range(6):
            ok(ctx, 300 + i * 260 + 70, 600, 50 * spring(clamp((q3 - i * 0.05) / 0.3)), VERD)


ANCORES = [("", locke), ("Les quatre locomotores", quatre), ("I com que els constructors", propietaris)]

if __name__ == "__main__":
    executa(6, ANCORES, "b06")
