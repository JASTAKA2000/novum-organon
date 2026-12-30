"""Compositor 2,5D de la mostra d'1 minut: imatges 3D fixes + moviment de càmera, capes, partícules, llum i resplendor.
Escriu els fotogrames a ffmpeg (stdin). Ús: python3 compon.py <sortida_sense_audio.mp4> [segon_inici segon_final]
"""
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

D = "/tmp/claude-0/-home-claude/a4d01194-f936-5ac8-add2-da077ed95429/scratchpad/m25/"
FONT = "/home/claude/novum-organon/eines/muntatge/fonts/ArchivoBlack.ttf"
W, H, FPS = 1280, 720, 24
rng = np.random.default_rng(3)

# ---------------------------------------------------------------- temps (veu castellana del 005)
B1 = 26.7 * 1.04 + 0.6        # bloc 1
INTRO = 6.0
B9 = 25.8 * 1.04 + 0.6        # bloc 9
T_INTRO = B1
T_B9 = B1 + INTRO
TOTAL = T_B9 + B9 + 0.6


def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def lerp(a, b, x):
    return a + (b - a) * x


# ---------------------------------------------------------------- imatges
_cache = {}


def img(nom):
    if nom not in _cache:
        _cache[nom] = Image.open(D + nom).convert("RGBA")
    return _cache[nom]


def camera(im, cx, cy, zoom, rot=0.0):
    """Talla un pla de W×H de la imatge, centrat a (cx, cy) en fraccions, amb zoom (1 = l'amplada sencera)."""
    iw, ih = im.size
    escala = (iw / zoom) / W          # píxels de la imatge per píxel de sortida
    c, s = np.cos(rot), np.sin(rot)
    x0, y0 = cx * iw, cy * ih
    a, b = escala * c, -escala * s
    d, e = escala * s, escala * c
    cpx = x0 - (a * W / 2 + b * H / 2)
    cpy = y0 - (d * W / 2 + e * H / 2)
    return im.transform((W, H), Image.AFFINE, (a, b, cpx, d, e, cpy), resample=Image.BICUBIC)


def arr(im):
    return np.asarray(im, dtype=np.float32) / 255.0


def sobre(fons, capa):
    a = capa[..., 3:4]
    return fons * (1 - a) + capa[..., :3] * a


# ---------------------------------------------------------------- efectes
def resplendor(rgb, llindar=0.8, forca=0.4, radi=18):
    lum = rgb.max(axis=2, keepdims=True)
    brill = np.clip((lum - llindar) / (1 - llindar), 0, 1) * rgb
    p = Image.fromarray((brill * 255).astype(np.uint8)).resize((W // 4, H // 4), Image.BILINEAR)
    p = p.filter(ImageFilter.GaussianBlur(radi / 4)).resize((W, H), Image.BILINEAR)
    return rgb + arr(p)[..., :3] * forca


def llum_color(rgb, color, cx, cy, radi, forca):
    """Llum de color (pantalla) des d'un punt: la lectura de Galvani (verd) o la de Volta (blau)."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dd = np.sqrt(((xx / W - cx) * W / H) ** 2 + (yy / H - cy) ** 2)
    m = np.exp(-(dd / radi) ** 2)[..., None] * forca
    col = np.array(color, np.float32)
    return 1 - (1 - rgb) * (1 - m * col)


def vinyeta(rgb, forca=0.35):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    return rgb * (1 - forca * np.clip(d - 0.35, 0, 1) ** 1.5)[..., None]


_gra = [rng.normal(0, 1, (H, W, 1)).astype(np.float32) for _ in range(6)]


def gra(rgb, f, forca=0.018):
    return rgb + _gra[f % 6] * forca


class Pols:
    """Partícules de pols dins la llum: cada una té profunditat (mida, brillantor i desenfocament)."""

    def __init__(self, n, zona=(0, 0, 1, 1), color=(1.0, 0.85, 0.6), seed=1):
        r = np.random.default_rng(seed)
        self.p = r.random((n, 2)) * [zona[2] - zona[0], zona[3] - zona[1]] + [zona[0], zona[1]]
        self.z = r.random(n)
        self.v = (r.random((n, 2)) - 0.5) * 0.01
        self.fase = r.random(n) * 6.28
        self.color = np.array(color, np.float32)

    def dibuixa(self, rgb, t, desplac=(0, 0), forca=1.0):
        capa = np.zeros((H, W), np.float32)
        pos = self.p + self.v * t + np.array(desplac) * (0.3 + self.z[:, None])
        pos[:, 1] += 0.004 * np.sin(t * 0.7 + self.fase)
        pos %= 1.0
        for (x, y), z, fa in zip(pos, self.z, self.fase):
            rr = 1.0 + 5.0 * z ** 2
            bri = (0.25 + 0.75 * (0.5 + 0.5 * np.sin(t * 1.3 + fa))) * (0.6 if z > 0.8 else 1.0)
            px, py = int(x * W), int(y * H)
            k = int(rr * 2) + 1
            x0, x1, y0, y1 = max(px - k, 0), min(px + k + 1, W), max(py - k, 0), min(py + k + 1, H)
            if x0 >= x1 or y0 >= y1:
                continue
            yy, xx = np.mgrid[y0:y1, x0:x1]
            capa[y0:y1, x0:x1] += np.exp(-((xx - px) ** 2 + (yy - py) ** 2) / (rr ** 2)) * bri
        return rgb + capa[..., None] * self.color * 0.55 * forca


def text(rgb, s, x, y, mida, alfa, color=(242, 233, 214), espai=6):
    if alfa <= 0:
        return rgb
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(capa)
    f = ImageFont.truetype(FONT, mida)
    amples = [dr.textlength(ch, font=f) for ch in s]
    total = sum(amples) + espai * (len(s) - 1)
    cx = x * W - total / 2
    for ch, a in zip(s, amples):
        dr.text((cx + 2, y * H + 2), ch, font=f, fill=(0, 0, 0, int(140 * alfa)))
        dr.text((cx, y * H), ch, font=f, fill=(*color, int(255 * alfa)))
        cx += a + espai
    return sobre(rgb, arr(capa))


def ones(rgb, t, des_y=0.55, forca=3.0):
    """Ondulació de l'aigua: cada fila de la meitat de baix es desplaça una mica (més a prop, més)."""
    sortida = rgb.copy()
    y0 = int(des_y * H)
    files = np.arange(y0, H)
    prof = (files - y0) / (H - y0)
    desp = (np.sin(files * 0.21 + t * 2.3) + 0.6 * np.sin(files * 0.057 - t * 1.4)) * forca * (0.3 + prof * 1.7)
    xs = (np.arange(W)[None, :] + desp[:, None]).astype(np.int32).clip(0, W - 1)
    sortida[y0:] = np.take_along_axis(rgb[y0:], xs[..., None].repeat(3, 2), axis=1)
    return sortida


# ---------------------------------------------------------------- plans
pols_taula = Pols(70, (0.0, 0.0, 0.7, 1.0), seed=2)
pols_bal = Pols(55, seed=4)
pols_mar = Pols(40, (0, 0.35, 1, 0.75), (1.0, 0.8, 0.55), seed=6)
pols_pila = Pols(45, seed=8, color=(0.7, 0.85, 1.0))
CONF = {}  # punts de la imatge (fraccions) per a llums i espurnes: s'omplen a configura()


def pla_taula(t):
    """Bloc 1, 0-19,4 s: la pota sobre la taula."""
    if t < 7.52:   # primer pla que s'acosta; la pota es contrau a 5,76 s
        x = ease(t / 7.52)
        zoom, cx, cy = lerp(1.25, 1.6, x), lerp(0.42, 0.40, x), lerp(0.52, 0.53, x)
        nom = "r_taula_b.png" if t >= 5.76 else "r_taula_a.png"
        sac = 0.006 * np.exp(-(t - 5.76) * 6) * np.sin((t - 5.76) * 70) if t >= 5.76 else 0.0
        rgb = arr(camera(img(nom), cx + sac, cy, zoom))[..., :3]
        if t >= 2.88:   # l'arc toca: guspira blava a les dues puntes
            k = np.exp(-(t - 2.95) * 2.5) * 0.9 + 0.15 * (0.5 + 0.5 * np.sin(t * 31))
            for px, py in CONF["puntes"]:
                sx = (px - cx) * zoom + 0.5
                sy = (py - cy) * zoom * (W / H) / (W / H) + 0.5
                rgb = llum_color(rgb, (0.35, 0.6, 1.0), sx, sy, 0.035 * zoom, k)
        if t >= 5.76:
            rgb = llum_color(rgb, (0.5, 1.0, 0.35), 0.45, 0.6, 0.25, 0.35 * np.exp(-(t - 5.76) * 1.5))
        rgb = pols_taula.dibuixa(rgb, t, (x * 0.05, 0), 0.8)
    else:          # pla més obert: dues lectures, verd a l'esquerra i blau a la dreta
        u = t - 7.52
        x = ease(u / 11.84)
        zoom, cx, cy = lerp(1.0, 1.12, x), lerp(0.5, 0.53, x), 0.5
        rgb = arr(camera(img("r_taula_b.png"), cx, cy, zoom))[..., :3]
        verd = ease((t - 9.12) / 1.2) * (1 - 0.6 * ease((t - 12.4) / 1.5))
        blau = ease((t - 12.4) / 1.2)
        rgb = llum_color(rgb, (0.45, 1.0, 0.3), 0.18, 0.55, 0.45, 0.45 * verd)
        rgb = llum_color(rgb, (0.3, 0.55, 1.0), 0.85, 0.5, 0.45, 0.5 * blau)
        if t >= 16.08:  # «solo hace de detector»: polsos blaus a l'arc
            k = 0.5 + 0.5 * np.sin((t - 16.08) * 9)
            for px, py in CONF["puntes"]:
                rgb = llum_color(rgb, (0.35, 0.6, 1.0), (px - cx) * zoom + 0.5, (py - cy) * zoom + 0.5, 0.03, 0.8 * k)
        rgb = pols_taula.dibuixa(rgb, t, (-x * 0.04, 0), 1.0)
    return rgb


def pla_balanca(t, t0, medalla=None, tremolor=0.0):
    u = t - t0
    x = ease(u / 9.0)
    zoom, cx, cy = lerp(1.0, 1.18, x), 0.5, lerp(0.47, 0.43, x)
    fons = arr(camera(img("r_balanca_fons.png"), cx, cy, zoom))[..., :3]
    rot = tremolor
    brac = arr(camera(img("r_balanca_brac.png"), cx, cy, zoom, rot=rot))
    rgb = sobre(fons, brac)
    if medalla is not None:
        rgb = sobre(rgb, medalla)
    return pols_bal.dibuixa(rgb, u, (x * 0.03, 0), 0.7)


def pla_mar(t):
    u = t - T_INTRO
    x = ease(u / INTRO)
    fons = arr(camera(img("r_mar_fons.png"), 0.5, 0.5, lerp(1.0, 1.06, x)))[..., :3]
    col_im = camera(img("r_mar_columnes.png"), 0.5, lerp(0.52, 0.51, x), lerp(1.0, 1.09, x))
    col = arr(col_im)
    # reflex de les columnes a l'aigua (capa girada, enfosquida i ondulada)
    horitzo = CONF["horitzo"]
    refl = np.zeros_like(col)
    yh = int(horitzo * H)
    alt = H - yh
    if alt > 0:
        src = col[max(0, 2 * yh - H):yh][::-1]
        refl[yh:yh + src.shape[0]] = src
    refl[..., 3] *= 0.45
    refl[..., :3] *= 0.35
    rgb = sobre(fons, refl)
    rgb = ones(rgb, u, horitzo, 3.0)
    rgb = sobre(rgb, col)
    rgb = pols_mar.dibuixa(rgb, u, (x * 0.06, 0), 0.9)
    a = ease((u - 3.4) / 0.8) * (1 - ease((u - 5.4) / 0.5))
    rgb = text(rgb, "NOVUM ORGANUM", 0.5, 0.78, 44, a, espai=10)
    return rgb


def medalla_capa(f, cx, cy, mida, alfa=1.0):
    im = img(f"r_med_{f % 24:02d}.png")
    m = im.resize((int(mida * W), int(mida * W)), Image.LANCZOS)
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    capa.paste(m, (int(cx * W - m.width / 2), int(cy * H - m.height / 2)), m)
    a = arr(capa)
    a[..., 3] *= alfa
    return a


def pla_pila(t):
    u = t - T_B9
    x = ease(u / 6.8)
    rgb = arr(camera(img("r_pila.png"), lerp(0.5, 0.51, x), lerp(0.5, 0.47, x), lerp(1.05, 1.3, x)))[..., :3]
    k = 0.55 + 0.45 * np.sin(u * 7) * np.sin(u * 2.3)
    px, py = CONF["espurna"]
    zoom = lerp(1.05, 1.3, x)
    sx, sy = (px - lerp(0.5, 0.51, x)) * zoom + 0.5, (py - lerp(0.5, 0.47, x)) * zoom + 0.5
    rgb = llum_color(rgb, (0.3, 0.55, 1.0), sx, sy, 0.06, 0.9 * k)
    rgb = pols_pila.dibuixa(rgb, u, (x * 0.04, 0), 0.8)
    a = ease((u - 0.6) / 0.6) * (1 - ease((u - 5.9) / 0.5))
    rgb = text(rgb, "PARIS · 7-11-1801", 0.5, 0.86, 30, a)
    return rgb


def pla_medalla(t, f):
    u = t - (T_B9 + 6.8)
    fons = arr(camera(img("r_pila.png"), 0.5, 0.5, 1.6).filter(ImageFilter.GaussianBlur(14)))[..., :3] * 0.45
    caiguda = ease(u / 1.4)
    cy = lerp(-0.2, 0.47, caiguda) + 0.012 * np.sin(u * 3)
    rgb = sobre(fons, medalla_capa(f, 0.5, cy, 0.42))
    rgb = llum_color(rgb, (1.0, 0.8, 0.4), 0.5, cy, 0.3, 0.18)
    a = ease((u - 1.6) / 0.6) * (1 - ease((u - 4.6) / 0.4))
    rgb = text(rgb, "GOLD MEDAL", 0.5, 0.86, 30, a)
    a1 = ease((u - 5.1) / 0.4)
    a2 = ease((u - 7.5) / 0.4)
    rgb = text(rgb, "1809", 0.3, 0.86, 40, a1 * (1 - ease((u - 9.6) / 0.4)))
    rgb = text(rgb, "1810", 0.7, 0.86, 40, a2 * (1 - ease((u - 9.6) / 0.4)))
    return rgb


def fotograma(f):
    t = f / FPS
    if t < 19.36:
        rgb = pla_taula(t)
    elif t < T_INTRO:
        u = t - 19.36
        trem = 0.0
        if t >= 24.0:
            trem = 0.004 * np.exp(-(t - 24.0) * 1.2) * np.sin((t - 24.0) * 9)
        rgb = pla_balanca(t, 19.36, tremolor=trem)
    elif t < T_B9:
        rgb = pla_mar(t)
    elif t < T_B9 + 6.8:
        rgb = pla_pila(t)
    elif t < T_B9 + 16.8:
        rgb = pla_medalla(t, f)
    else:
        u = t - (T_B9 + 16.8)
        trem = 0.0035 * np.exp(-max(0, u - 4.56) * 1.0) * np.sin(u * 8) if u >= 4.56 else 0.0
        med = medalla_capa(f, 0.5, 0.215, 0.1)
        rgb = pla_balanca(t, T_B9 + 16.8, medalla=med, tremolor=trem)
    # transicions: fos breu entre plans
    for tc in (7.52, 19.36, T_INTRO, T_B9, T_B9 + 6.8, T_B9 + 16.8):
        d = abs(t - tc)
        if d < 0.25:
            rgb = rgb * (0.55 + 0.45 * d / 0.25)
    rgb = resplendor(rgb)
    rgb = vinyeta(rgb)
    rgb = gra(rgb, f)
    if t > TOTAL - 1.2:
        rgb = rgb * max(0.0, (TOTAL - t) / 1.2)
    if t < 0.5:
        rgb = rgb * (t / 0.5)
    return (np.clip(rgb, 0, 1) * 255).astype(np.uint8)


def configura():
    CONF["puntes"] = [(0.244, 0.507), (0.556, 0.556)]
    CONF["horitzo"] = 0.47
    CONF["espurna"] = (0.479, 0.196)


if __name__ == "__main__":
    configura()
    sortida = sys.argv[1]
    a = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
    b = float(sys.argv[3]) if len(sys.argv) > 3 else TOTAL
    if sortida.endswith(".png"):
        Image.fromarray(fotograma(int(a * FPS))).save(sortida)
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", sortida],
                         stdin=subprocess.PIPE)
    for f in range(int(a * FPS), int(b * FPS)):
        p.stdin.write(fotograma(f).tobytes())
        if f % 120 == 0:
            print("fotograma", f, flush=True)
    p.stdin.close(); p.wait()
    print("durada", TOTAL)
