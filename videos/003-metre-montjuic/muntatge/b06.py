"""Bloc 6. Montjuïc, la primera latitud."""
from escenes import *

P = Proj((2.0, 41.55), 900)
CIMS = ("Barcelona", "Montserrat", "Matagalls")


def arribada(ctx, t, d):  # «El 10 de juliol de 1792…»
    ple(ctx, "I28.jpg", (0.13, 0.15, 0.87, 0.85), t, d=d)
    retol(ctx, "10-7-1792", 1660, 130, t - 0.4, 52, NIGHT)
    q = ara() - temps.quan(6, "Comença per Montjuïc")
    if q > 0:
        lamina(ctx, "I30.jpg", (0.05, 0.20, 0.70, 0.85), (140, 300, 760, 560), q, d=d)
        lamina(ctx, "I9.jpg", (0.02, 0.02, 0.98, 0.98), (1020, 300, 760, 560), q, d=d) if q > 1.5 else None
        text(ctx, "PHOTO: FACEMEPLS (CC BY 2.0)", 1400, 900, 26, SEPIA) if q > 1.5 else None


def xarxa(ctx, t, d):  # «Des d'allà, la cadena…»
    mapa_fr(ctx, P, t, llocs=("Barcelona", "Montserrat", "Matagalls", "Montgat"), noms=True)
    pts = [P(*CIUTATS[c]) for c in ("Barcelona", "Montserrat", "Matagalls", "Montgat")]
    pts.insert(1, P(2.10, 41.43))  # Can Pasqual (Vallvidrera), aproximat
    x, y = pts[1]
    if t > 0.6:
        ctx.arc(x, y, 12, 0, 6.3); stroke_fill(ctx, CREAM, INK, 4)
        text(ctx, "VALLVIDRERA", x - 150, y - 24, 34, INK, contorn=CREAM)
    tri = [(0, 1, 2), (1, 2, 3), (0, 1, 4), (1, 3, 4)]
    for i, (a, b, c) in enumerate(tri):
        q = ease((t - 1.0 - i * 0.6) / 0.6)
        if q <= 0:
            continue
        ctx.move_to(*pts[a]); ctx.line_to(*pts[b]); ctx.line_to(*pts[c]); ctx.close_path()
        ctx.set_source_rgba(*NIGHT, 0.12 * q); ctx.fill_preserve(); ctx.set_source_rgba(*NIGHT, q); ctx.set_line_width(5); ctx.stroke()
    x, y = pts[0]
    ctx.arc(x, y, 22, 0, 6.3); stroke_fill(ctx, RED, INK, 5)
    lamina(ctx, "I34.jpg", (0.05, 0.05, 0.95, 0.95), (1320, 640, 480, 330), t, d=d) if t > 3.5 else None


def ajudants(ctx, t, d):  # «L'ajuden col·laboradors…»
    ctx.rectangle(0, 760, W, 320); ctx.set_source_rgb(*LAND); ctx.fill()
    for i, x in enumerate((560, 860, 1160)):
        q = t - i * 0.3
        if q > 0:
            observador(ctx, x, 800, 1.6 * spring(clamp(q / 0.4)), BLUE, inst=(i == 1))
    retol(ctx, "SPANISH COLLABORATORS", 760, 160, t - 0.8, 50, INK)
    retol(ctx, "NAVY OFFICERS", 1400, 260, t - 1.3, 50, INK)


def fossat(ctx, t, d):  # «Aquell hivern, Méchain passa uns tres mesos…»
    cel(ctx, t, 1.0)
    ctx.move_to(0, 760); ctx.line_to(500, 700); ctx.line_to(520, 640); ctx.line_to(1400, 640); ctx.line_to(1420, 700); ctx.line_to(W, 760)
    ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); ctx.set_source_rgb(*INK); ctx.fill()
    observador(ctx, 900, 760, 1.3, BLUE)
    for i in range(3):
        retol(ctx, ("MONTH 1", "MONTH 2", "MONTH 3")[i], 1300 + i * 0, 200 + i * 110, t - 0.8 - i * 0.6, 40, NIGHT)
    q = ara() - temps.quan(6, "Així obté")
    if q > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp(q / 0.4)); ctx.fill()
        if q > 0.4:
            ple(ctx, "I28.jpg", (0.13, 0.15, 0.87, 0.85), 0)
            x, y = punt_arxiu("I28.jpg", (0.13, 0.15, 0.87, 0.85), None, 0.20, 0.65)
            ctx.arc(x, y, 26 * spring(clamp((q - 0.6) / 0.3)), 0, 6.3); stroke_fill(ctx, RED, INK, 5)
            retol(ctx, "LATITUDE 1", x + 60, y - 150, q - 1.0, 48, RED)


ANCORES = [("", arribada), ("Des d'allà", xarxa), ("L'ajuden", ajudants), ("Aquell hivern", fossat)]

if __name__ == "__main__":
    executa(6, ANCORES, "b06")
