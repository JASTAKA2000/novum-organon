"""Escena pilot: el vaixell del frontispici de 1620 passa entre les columnes d'Hèrcules.
Format Short (1080×1920, 24 fps, 15 s). Tot dibuixat amb codi segons guia-visual.md.
Ús: python3 escena.py fotos 2 7 12   (fotogrames de prova)
    python3 escena.py video sortida.mp4
"""
import math, sys, subprocess
import numpy as np
import cairocffi as cairo

W, H, FPS, DUR = 1080, 1920, 24, 15.0
PAPER = (0.945, 0.914, 0.839)
INK = (0.141, 0.110, 0.082)
SEPIA = (0.72, 0.62, 0.48)
BLUE = (0.18, 0.36, 0.82)
SEA = (0.66, 0.75, 0.92)
ORANGE = (0.93, 0.42, 0.17)
CREAM = (0.985, 0.965, 0.92)
HORIZ = 1100

def ease(x):  # surt ràpid i frena
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3

def spring(x):  # petit rebot
    x = min(max(x, 0.0), 1.0)
    return 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2 if x < 1 else 1.0

# ---------- capa fixa: paper amb gra ----------
rng = np.random.default_rng(7)
noise = rng.normal(0, 1, (H // 4, W // 4)).astype(np.float32)
noise = np.kron(noise, np.ones((4, 4), np.float32))
base = np.zeros((H, W, 4), np.uint8)
for i, c in enumerate(reversed(PAPER)):  # BGRA
    base[..., i] = np.clip(c * 255 + noise * 4, 0, 255).astype(np.uint8)
base[..., 3] = 255
paper = cairo.ImageSurface.create_for_data(bytearray(base.tobytes()), cairo.FORMAT_ARGB32, W, H)

# ---------- subtítols ----------
TEXT = ("Londres, octubre de 1620. | Surt de la impremta / un llibre escrit en llatí. | "
        "A la portada hi ha un vaixell / amb les veles plenes. | Passa entre dues columnes / enormes i surt a mar obert.")
groups = []
for g in TEXT.split('|'):
    lines = [l.split() for l in g.strip().split('/')]
    groups.append(lines)
words = [(gi, li, wi, w) for gi, g in enumerate(groups) for li, l in enumerate(g) for wi, w in enumerate(l)]
weights = [len(w) + 3 + (6 if w[-1] in '.,' else 0) for *_, w in words]
t0, t1 = 0.6, 14.4
acc, timing = t0, []
for w in weights:
    d = (t1 - t0) * w / sum(weights)
    timing.append((acc, acc + d))
    acc += d

def stroke_fill(ctx, fill, line, width):
    ctx.set_source_rgb(*fill); ctx.fill_preserve()
    ctx.set_source_rgb(*line); ctx.set_line_width(width); ctx.stroke()

def column(ctx, x, top, bot, reveal):
    w = 150
    ctx.save()
    ctx.rectangle(0, bot - (bot - top + 80) * reveal, W, H); ctx.clip()
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    # fust
    ctx.rectangle(x - w / 2, top + 60, w, bot - top - 100)
    stroke_fill(ctx, (0.93, 0.89, 0.80), INK, 6)
    # estries i ombra de gravat
    ctx.set_line_width(3); ctx.set_source_rgb(*INK)
    for k in (-40, 0, 40):
        ctx.move_to(x + k, top + 75); ctx.line_to(x + k, bot - 55); ctx.stroke()
    ctx.set_source_rgb(*SEPIA); ctx.set_line_width(2.5)
    for yy in range(int(top + 80), int(bot - 50), 16):
        ctx.move_to(x + 48, yy); ctx.line_to(x + 72, yy - 14); ctx.stroke()
    # capitell i base
    for (yy, ww, hh) in ((top, w + 60, 40), (top + 38, w + 30, 26), (bot - 44, w + 40, 30), (bot - 16, w + 70, 30)):
        ctx.rectangle(x - ww / 2, yy, ww, hh); stroke_fill(ctx, (0.93, 0.89, 0.80), INK, 6)
    for s in (-1, 1):  # volutes
        ctx.arc(x + s * (w / 2 + 22), top + 20, 16, 0, 2 * math.pi); stroke_fill(ctx, CREAM, INK, 5)
        ctx.arc(x + s * (w / 2 + 22), top + 20, 5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()

def sail(ctx, x0, y0, x1, y1, billow):
    ctx.move_to(x0, y0)
    ctx.curve_to(x0 + 10, y0 + (y1 - y0) * 0.5, x0 + 10, y1 - 10, x0 - 4, y1)
    ctx.curve_to((x0 + x1) / 2, y1 + billow, (x0 + x1) / 2, y1 + billow, x1 + 4, y1)
    ctx.curve_to(x1 - 10, y1 - 10, x1 - 10, y0 + (y1 - y0) * 0.5, x1, y0)
    ctx.curve_to((x0 + x1) / 2, y0 + billow * 0.35, (x0 + x1) / 2, y0 + billow * 0.35, x0, y0)
    ctx.close_path()
    stroke_fill(ctx, CREAM, INK, 6)

def ship(ctx, cx, wy, s, t, tilt):
    ctx.save(); ctx.translate(cx, wy); ctx.rotate(tilt); ctx.scale(s, s)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    b = 26 + 10 * math.sin(t * 2.6)
    # pals
    for mx, top in ((0, -500), (130, -400), (-150, -340)):
        ctx.move_to(mx, -40); ctx.line_to(mx, top); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    # veles
    sail(ctx, -95, -460, 95, -320, b); sail(ctx, -110, -300, 110, -120, b * 1.2)
    sail(ctx, 60, -370, 200, -250, b * 0.8); sail(ctx, 50, -235, 215, -110, b)
    sail(ctx, -210, -310, -90, -200, b * 0.7)
    # bandera
    ph = t * 6
    ctx.move_to(0, -500)
    for i in range(9):
        ctx.line_to(i * 12, -500 + 6 * math.sin(ph + i * 0.7))
    for i in range(8, -1, -1):
        ctx.line_to(i * 12, -470 + 6 * math.sin(ph + i * 0.7))
    ctx.close_path(); stroke_fill(ctx, BLUE, INK, 4)
    # buc
    ctx.move_to(-250, -95); ctx.line_to(-170, -95); ctx.line_to(-170, -55); ctx.line_to(230, -55)
    ctx.curve_to(220, 0, 170, 40, 120, 45); ctx.line_to(-170, 45)
    ctx.curve_to(-220, 30, -250, -20, -250, -95); ctx.close_path()
    stroke_fill(ctx, ORANGE, INK, 7)
    ctx.set_source_rgb(*INK)
    for k in range(5):
        ctx.arc(-110 + k * 60, -10, 9, 0, 2 * math.pi); ctx.fill()
    ctx.move_to(-240, -20); ctx.line_to(200, -20); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

def waves(ctx, t, front):
    rows = [(1135, 6, 1.0), (1215, 9, 1.4), (1330, 13, 1.9), (1480, 18, 2.5), (1640, 24, 3.2), (1820, 30, 4.0)]
    for y, a, sp in rows:
        if (y >= 1460) != front:
            continue
        ctx.move_to(-20, y)
        for x in range(-20, W + 40, 20):
            ctx.line_to(x, y + a * math.sin(x / (60 + a * 4) + t * sp))
        ctx.set_source_rgb(*INK); ctx.set_line_width(4 + a / 6); ctx.stroke()

def gull(ctx, x, y, t, s):
    f = 18 * math.sin(t * 9) * s
    ctx.move_to(x - 30 * s, y - f); ctx.curve_to(x - 15 * s, y - 14 * s, x - 5 * s, y - 6 * s, x, y)
    ctx.curve_to(x + 5 * s, y - 6 * s, x + 15 * s, y - 14 * s, x + 30 * s, y - f)
    ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()

def subtitles(ctx, t):
    cur = next((i for i, (a, b) in enumerate(timing) if a <= t < b), None)
    if cur is None:
        if t >= timing[-1][1]: cur = len(words) - 1
        else: return
    g = words[cur][0]
    gstart = min(timing[i][0] for i, w in enumerate(words) if w[0] == g)
    pop = spring((t - gstart) / 0.18)
    ctx.select_font_face('NOArxiuNegre'); ctx.set_font_size(66)
    lh, cy = 86, 1415
    lines = groups[g]
    ctx.save(); ctx.translate(W / 2, cy); ctx.scale(pop, pop)
    for li, line in enumerate(lines):
        tw = sum(ctx.text_extents(w)[4] for w in line) + 22 * (len(line) - 1)
        y = (li - (len(lines) - 1) / 2) * lh + 22
        x = -tw / 2
        for wi, w in enumerate(line):
            idx = next(i for i, ww in enumerate(words) if ww[:3] == (g, li, wi))
            ext = ctx.text_extents(w)
            ctx.move_to(x, y); ctx.text_path(w)
            ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()
            ctx.set_source_rgb(1, 1, 1); ctx.fill()
            if idx == cur:
                p = ease((t - timing[idx][0]) / 0.12)
                ctx.rectangle(x - 2, y + 14, (ext[4] + 4) * p, 12)
                ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke_preserve()
                ctx.set_source_rgb(*ORANGE); ctx.fill()
            x += ext[4] + 22
    ctx.restore()

def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    ctx.set_source_surface(paper); ctx.paint()
    z = 1 + 0.05 * ease(t / DUR)
    ctx.save(); ctx.translate(W / 2, HORIZ); ctx.scale(z, z); ctx.translate(-W / 2, -HORIZ)
    # sol
    ctx.save(); ctx.rectangle(0, 0, W, HORIZ); ctx.clip()
    ctx.arc(W / 2, HORIZ, 150, 0, 2 * math.pi); stroke_fill(ctx, ORANGE, INK, 6)
    ctx.restore()
    for k, (x, y) in enumerate(((360, 640), (720, 580))):
        gull(ctx, x + 40 * math.sin(t * 0.5 + k), y + 10 * math.sin(t * 0.8 + k), t + k, 1.0)
    # mar
    ctx.rectangle(-60, HORIZ, W + 120, H); ctx.set_source_rgb(*SEA); ctx.fill()
    ctx.move_to(-60, HORIZ); ctx.line_to(W + 60, HORIZ); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    waves(ctx, t, False)
    # vaixell petit al fons
    ship(ctx, 330 + 6 * t, HORIZ + 16, 0.2, t + 1, 0.03 * math.sin(t * 1.7))
    # columnes
    rev = ease((t - 0.1) / 1.2)
    column(ctx, 160, 470, 1250, rev); column(ctx, 920, 470, 1250, ease((t - 0.3) / 1.2))
    # vaixell principal: s'acosta entre les columnes
    p = ease((t - 0.5) / 9.5)
    s = 0.3 + 0.7 * p
    wy = HORIZ + 28 + 122 * p
    bob = 7 * math.sin(t * 2.6)
    ship(ctx, W / 2 + 10, wy + bob, s, t, 0.045 * math.sin(t * 2.6 - 0.6))
    waves(ctx, t, True)
    ctx.restore()
    subtitles(ctx, t)
    return surf

if __name__ == '__main__':
    if sys.argv[1] == 'fotos':
        for a in sys.argv[2:]:
            frame(float(a)).write_to_png(f'foto-{a}.png')
    else:
        out = sys.argv[2]
        tmp = out.replace('.mp4', '.tmp.mp4')
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}',
                               '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
                               '-pix_fmt', 'yuv420p', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
        for i in range(int(DUR * FPS)):
            surf = frame(i / FPS); surf.flush()
            ff.stdin.write(bytes(surf.get_data()))
        ff.stdin.close()
        if ff.wait() == 0:
            import os; os.replace(tmp, out)
