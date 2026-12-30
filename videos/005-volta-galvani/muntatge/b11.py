"""Bloc 11. Salvà, en Barcelona."""
from comuns005 import *

PS = temps.parla(11, "francesc-salva")


def cap(ctx, t, d):
    titol(ctx, "1800", W * 0.5, H * 0.2, t, 60, CREMA)
    titol(ctx, "GALVANI", W * 0.28, H * 0.5, t - 0.4, 54, VERD)
    titol(ctx, "SALVÀ", W * 0.5, H * 0.5, t - 0.8, 54, CREMA)
    titol(ctx, "VOLTA", W * 0.72, H * 0.5, t - 1.2, 54, BLAU)


def telegraf(ctx, t, d):
    titol(ctx, "14-5-1800", W * 0.5, H * 0.2, t, 56, CREMA)
    fil(ctx, [(W * 0.12, H * 0.5), (W * 0.88, H * 0.5)], (t - 0.3) / 1.5, VERD, 6)
    fil(ctx, [(W * 0.12, H * 0.58), (W * 0.88, H * 0.58)], (t - 0.5) / 1.5, VERD, 6)
    titol(ctx, "RECONSTRUCTION", W * 0.5, H * 0.88, t - 1.0, 32, SEPIA)


def hidrogen(ctx, t, d):
    import random
    rnd = random.Random(3)
    for i in range(40):
        x = W * 0.62 + rnd.uniform(-20, 20); y = H * 0.75 - ((t * 120 + i * 31) % (H * 0.5))
        llum(ctx, x, y, 14, (0.85, 0.92, 1.0), 0.7)


def prioritat(ctx, t, d):
    linia_temps(ctx, t, [("JANER, 1838", 0.0, None), ("SUÁREZ SAAVEDRA, 1876", 0.5, None), ("IEEE MILESTONE, 2018", 1.0, None)])
    pregunta(ctx, W * 0.5, H * 0.82, t - 3.0, 110)


ANCORES = [
    ("", full("I20", "BARCELONA", a=(0.55, 0.5, 1.15))),
    ("En 1800 presenta", quadre("I21", "FRANCESC SALVÀ I CAMPILLO", a=(0.5, 0.45, 1.15))),
    ("no está con ninguno", diagrama(cap, fons="balanca")),
    ("El 14 de mayo", diagrama(telegraf)),
    ("Las ranas son animales", objecte("olla", "FRANCESC SALVÀ", fx=espurna(W * 0.5, H * 0.4, VERD, 2.0))),
    ("En febrero de 1804", objecte("pila_tub", "FEB. 1804", fx=dos(continu(W * 0.4, H * 0.45), hidrogen))),
    ("La que viene del zinc", objecte("pila_tub", "H2", fx=hidrogen, de=(0.6, 0.55, 1.3), a=(0.62, 0.5, 1.5))),
    ("Luego se le reivindica", diagrama(prioritat)),
]
if __name__ == "__main__":
    executa(11, ANCORES, "b11")
