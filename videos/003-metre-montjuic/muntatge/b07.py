"""Bloc 7. Llums a Montjuïc."""
from escenes import *

PM = temps.parla(7, "baro-de-malda")
P = Proj((2.25, 41.58), 1100)


def targeta_malda(ctx, x, y, k, obre):
    targeta(ctx, x, y, 520, 300, [("BARÓ DE MALDÀ", INK), ("", INK), ("CALAIX DE SASTRE", SEPIA)], k, mida=42)
    if k > 0.9 and obre > 0.05:  # la ploma escriu mentre parla
        ctx.move_to(x + 200, y - 60); ctx.line_to(x + 260 + 10 * obre, y - 200 - 30 * obre)
        ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()


def dietari(ctx, t, d):  # «La ciutat també el mira a ell…»
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*NIGHT, 0.85); ctx.fill()
    fl = 1 + 0.08 * math.sin(t * 9)
    ctx.arc(1240, 520, 220 * fl, 0, 6.3); ctx.set_source_rgba(1, 0.85, 0.5, 0.25); ctx.fill()
    ctx.rectangle(1225, 520, 30, 160); stroke_fill(ctx, CREAM, INK, 3)
    ctx.move_to(1240, 520); ctx.curve_to(1220, 490, 1240, 460, 1240, 450); ctx.curve_to(1240, 460, 1260, 490, 1240, 520)
    stroke_fill(ctx, GOLD, INK, 2)
    # senyor d'esquena, en ombra
    ctx.arc(760, 520, 70, 0, 6.3); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(660, 470); ctx.line_to(760, 400); ctx.line_to(860, 470); ctx.close_path(); ctx.fill()
    ctx.move_to(640, 600); ctx.line_to(880, 600); ctx.line_to(940, 1000); ctx.line_to(580, 1000); ctx.close_path(); ctx.fill()
    ctx.rectangle(900, 700, 420, 40); ctx.set_source_rgb(*WOOD); ctx.fill()
    full(ctx, 1080, 680, 220, 60, 2, 1.0)
    retol(ctx, "RECONSTRUCTION", 960, 120, t - 0.4, 48, INK)
    q = ara() - temps.quan(7, "Se veyan")
    if q > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp(q / 0.3)); ctx.fill()
        targeta_malda(ctx, 600, 480, spring(clamp(q / 0.4)), PM(ara()))
        text(ctx, "« Se veyan llums dalt la muralla de Monjuich »", 1240, 840, 44, INK)
        text(ctx, "TRANSCRIPTION, 1956", 1240, 900, 30, SEPIA)
        lamina(ctx, "I26.jpg", (0.05, 0.10, 0.95, 0.90), (1000, 200, 760, 500), q, d=d)
        ctx.rectangle(1000, 200, 760, 500); ctx.set_source_rgba(*NIGHT, 0.55); ctx.fill()
        for i, (u, v) in enumerate(((0.30, 0.36), (0.36, 0.34), (0.26, 0.38))):
            if q - 1.0 - i * 0.3 > 0:
                ctx.arc(1000 + 760 * u, 200 + 500 * v, 10 + 3 * math.sin(t * 7 + i), 0, 6.3); ctx.set_source_rgb(*RED); ctx.fill()


def tres_llums(ctx, t, d):  # «I també a Montgat i al Montseny…»
    mapa_fr(ctx, P, 0)
    llocs = ("Barcelona", "Montgat", "Montseny")
    pts = [P(*CIUTATS[c]) for c in llocs]
    for i, ((x, y), c) in enumerate(zip(pts, llocs)):
        q = t - 0.3 - i * 0.4
        if q > 0:
            ctx.arc(x, y, 40 * spring(clamp(q / 0.3)), 0, 6.3); ctx.set_source_rgba(*RED, 0.25); ctx.fill()
            ctx.arc(x, y, 16, 0, 6.3); stroke_fill(ctx, RED, INK, 3)
            text(ctx, ("MONTJUÏC", "MONTGAT", "MONTSENY")[i], x + 30, y + 12, 36, INK, centre=False, contorn=CREAM)
    s = ease((t - 1.6) / 1.0)
    for (a, b) in zip(pts, pts[1:]):
        ctx.move_to(*a); ctx.line_to(a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s)
    ctx.set_source_rgb(*RED); ctx.set_line_width(5); ctx.set_dash([4, 14]); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke(); ctx.set_dash([])
    q = ara() - temps.quan(7, "Lo motiu")
    if q > 0:
        targeta_malda(ctx, 1380, 820, spring(clamp(q / 0.4)), PM(ara()))
        pregunta(ctx, 1380, 560, 200, q - 0.3, ORANGE)


def rumor(ctx, t, d):  # «Corre la veu…»
    cel(ctx, t, 1.0, 760)
    ctx.move_to(0, 900); ctx.line_to(700, 520); ctx.line_to(1300, 760); ctx.line_to(W, 640); ctx.line_to(W, H); ctx.line_to(0, H)
    ctx.close_path(); ctx.set_source_rgb(*INK); ctx.fill()
    observador(ctx, 660, 540, 1.0, BLUE); observador(ctx, 760, 560, 1.0, BLUE, inst=False)
    retol(ctx, "RUMOUR", 1400, 220, t - 0.5, 56, ORANGE)
    q = ara() - temps.quan(7, "Maldà no anomena")
    if q > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp(q / 0.3)); ctx.fill()
        if q > 0.3:
            targeta_malda(ctx, 700, 540, 1.0, 0)
            caixa_buida(ctx, 1300, 540, 300, 380, spring(clamp((q - 0.4) / 0.4)))
            text(ctx, "MÉCHAIN", 1300, 560, 40, SEPIA)
            ratlla(ctx, 1170, 560, 1430, 520, (q - 1.0) / 0.5, ORANGE)
    q2 = ara() - temps.quan(7, "Francesc Olivé")
    if q2 > 0:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(*PAPER, clamp(q2 / 0.3)); ctx.fill()
        P2 = Proj((1.5, 43.2), 260)
        mapa_fr(ctx, P2, 0)
        x, y = P2(2.0, 45.0)
        for i, c in enumerate((BLUE, CREAM, RED)):
            ctx.rectangle(x - 60 + i * 40, y - 40, 40, 80); ctx.set_source_rgba(*c, 0.55); ctx.fill()
        ctx.rectangle(x - 60, y - 40, 120, 80); ctx.set_source_rgba(*INK, 0.4); ctx.set_line_width(3); ctx.stroke()
        retol(ctx, "SUSPICION", 960, 960, q2 - 0.8, 52, INK)


def diari(ctx, t, d):  # «El Diario de Barcelona, en canvi…»
    lamina(ctx, "I24.jpg", (0.05, 0.05, 0.95, 0.60), (560, 100, 800, 760), 0)
    ctx.rectangle(560, 100, 800, 760); ctx.set_source_rgba(*PAPER, 0.35); ctx.fill()
    retol(ctx, "DIARIO DE BARCELONA", 960, 960, t - 0.4, 54, NIGHT)


ANCORES = [("", dietari), ("I també a Montgat", tres_llums), ("Corre la veu", rumor), ("El Diario de Barcelona", diari)]

if __name__ == "__main__":
    executa(7, ANCORES, "b07")
