"""Bloc 6. Experiencia y experimento."""
from comuns001 import *

PB = temps.parla(6, "francis-bacon")


def experiencia(ctx, t, d):
    titol(ctx, "EXPERIENCE", W * 0.5, H * 0.3, t, 64, CREMA)
    titol(ctx, "ALWAYS OR ALMOST ALWAYS", W * 0.5, H * 0.48, t - 0.6, 46, ARIST)
    titol(ctx, "FROM BOOKS", W * 0.5, H * 0.6, t - 1.4, 40, SEPIA)


def finalitat(ctx, t, d):
    for i in range(2):
        x = W * (0.32 + 0.36 * i)
        for r in (150, 100, 50):
            ctx.arc(x, H * 0.5, r, 0, 6.3); ctx.set_source_rgba(*CREMA, 0.8); ctx.set_line_width(5); ctx.stroke()
        llum(ctx, x, H * 0.5, 120, ARIST if i == 0 else SEPIA, 0.8 if i == 0 else 0.2)
        if i == 1 and t > 1.2:
            q = clamp((t - 1.2) / 0.5); ctx.move_to(x - 170, H * 0.5 + 170); ctx.line_to(x - 170 + 340 * q, H * 0.5 + 170 - 340 * q)
            ctx.set_source_rgb(*BACON); ctx.set_line_width(10); ctx.stroke()
    titol(ctx, "PURPOSE", W * 0.5, H * 0.18, t, 60, CREMA)


def veritat(ctx, t, d):
    titol(ctx, "TRUTH, DAUGHTER OF TIME", W * 0.5, H * 0.12, t - 0.5, 50, CREMA)


def boyle(ctx, t, d):
    titol(ctx, "ROBERT BOYLE", W * 0.5, H * 0.4, t, 70, CREMA)
    titol(ctx, "PLACE · DATE · WITNESSES", W * 0.5, H * 0.56, t - 0.6, 44, SEPIA)


ANCORES = [
    ("", diagrama(experiencia)),
    ("Los secretos de la naturaleza", quadre("I2", "FRANCIS BACON", parla=PB)),
    ("El arte, aquí", full("I15", None)),
    ("Unas décadas después", diagrama(boyle)),
    ("Tampoco coinciden", diagrama(finalitat)),
    ("Con razón se llama", quadre("I2", "FRANCIS BACON", parla=PB, extra=veritat)),
]
if __name__ == "__main__":
    executa(6, ANCORES, "b06")
