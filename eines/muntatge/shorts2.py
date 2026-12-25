"""Shorts, format 2 (des del 25-12-2026): pensats per al feed, on molta gent mira sense so i decideix en un segon.

Què canvia respecte de shorts.py (format 1, imatge 16:9 petita al mig d'un fons crema):
- la imatge omple la pantalla: a darrere, la mateixa escena ampliada i difuminada; al davant, l'escena gran amb un
  desplaçament lent d'esquerra a dreta;
- el ganxo surt escrit en gran el primer segon i mig (en anglès, fidel a les fonts: regla 8);
- subtítols gravats, grossos i en trossos curts, en anglès (guia-visual.md: el text de la imatge, en anglès),
  amb els temps dels subtítols en anglès del vídeo llarg;
- les tres pistes d'àudio (ca, es, en), com abans.

Ús: python3 shorts2.py <carpeta r del muntatge> <shorts.json> [nom…]
A shorts.json, cada Short pot portar «ganxo»: ["línia 1", "línia 2"]. Si no, es fa servir «titol».
"""
import json, os, re, subprocess, sys, tempfile
import cairocffi as cairo

SW, SH, FPS = 1080, 1920, 30
INK = (0.141, 0.110, 0.082); BLUE = (0.18, 0.36, 0.82); ORANGE = (0.93, 0.42, 0.17); PAPER = (0.945, 0.914, 0.839)
FONT = "NOArxiuNegre"
GANXO_S = 1.6                       # segons que el ganxo ocupa la pantalla sencera de text
FG_W, FG_Y = 1560, 470              # escena del davant: amplada i posició vertical (alçada = FG_W·9/16 = 877)
SUB_Y = 1450                        # centre dels subtítols (per sobre de la interfície de YouTube)


def srt(p):
    out = []
    for b in open(p, encoding="utf-8").read().strip().split("\n\n"):
        l = b.split("\n")
        m = re.findall(r"(\d+):(\d+):(\d+),(\d+)", l[1])
        s = [int(h) * 3600 + int(mi) * 60 + int(se) + int(ms) / 1000 for h, mi, se, ms in m]
        out.append((s[0], s[1], " ".join(l[2:]).strip()))
    return out


def trossos(text, maxc=20):
    """Talla una frase en trossos de poques paraules (com a molt ~20 caràcters), sense partir paraules."""
    paraules, t, out = text.split(), "", []
    for p in paraules:
        if t and len(t) + 1 + len(p) > maxc:
            out.append(t); t = p
        else:
            t = (t + " " + p).strip()
    if t:
        out.append(t)
    return out


def text_contorn(ctx, s, x, y, mida, color, contorn=INK, gruix=None, centre=True):
    ctx.select_font_face(FONT); ctx.set_font_size(mida)
    xb, _, ew = ctx.text_extents(s)[:3]
    x0 = x - ew / 2 - xb if centre else x
    ctx.move_to(x0, y); ctx.text_path(s)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_source_rgb(*contorn); ctx.set_line_width(gruix or mida * .22); ctx.stroke_preserve()
    ctx.set_source_rgb(*color); ctx.fill()
    ctx.new_path()


def ajusta(ctx, linies, mida, ample):
    ctx.select_font_face(FONT); ctx.set_font_size(mida)
    w = max(ctx.text_extents(l)[4] for l in linies)
    return mida * min(1, ample / w)


def capa(png, capcalera, titol, ganxo=None, sub=None, final=False):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, SW, SH); ctx = cairo.Context(s)
    if ganxo:   # el ganxo: vel fosc i el text gros al mig
        ctx.set_source_rgba(0.06, 0.05, 0.04, 0.62); ctx.paint()
        mida = ajusta(ctx, ganxo, 112, 960)
        y0 = SH / 2 - (len(ganxo) - 1) * mida * .62
        for i, l in enumerate(ganxo):
            text_contorn(ctx, l, SW / 2, y0 + i * mida * 1.24, mida, (1, 1, 1) if i < len(ganxo) / 2 else ORANGE)
    else:
        text_contorn(ctx, capcalera, SW / 2, 150, 34, PAPER, gruix=7)
        mida = ajusta(ctx, titol, 70, 940)
        for i, l in enumerate(titol):
            text_contorn(ctx, l, SW / 2, 250 + i * mida * 1.2, mida, (BLUE, ORANGE)[i % 2], contorn=PAPER, gruix=mida * .3)
    if sub:
        mida = ajusta(ctx, [sub], 84, 960)
        text_contorn(ctx, sub, SW / 2, SUB_Y, mida, (1, 1, 1), gruix=mida * .26)
    if final:
        # per sobre dels subtítols: la franja de baix és per a la interfície de YouTube (títol, canal, vídeo relacionat)
        text_contorn(ctx, "Full video on the channel", SW / 2, SUB_Y - 150, 46, PAPER, gruix=9)
    s.write_to_png(png)


def fer(R, s, capcalera, inicis, subs_en, out):
    nom = s["nom"]; blocs = s.get("blocs") or [s["bloc"]]
    dur = lambda b: inicis[str(b + 1)] - inicis[str(b)]
    a = float(s.get("inici") or 0.0); D = float(s.get("final") or sum(dur(b) for b in blocs)) - a
    ini = inicis[str(blocs[0])] + a
    tmp = tempfile.mkdtemp(prefix=f"short-{nom}-", dir=out)
    # estats de la capa: ganxo, després subtítols trossejats amb el temps proporcional als caràcters
    estats = [(0.0, GANXO_S, dict(ganxo=s.get("ganxo") or s["titol"]))]
    for (c0, c1, t) in subs_en:
        if c1 <= ini or c0 >= ini + D:
            continue
        c0, c1 = max(c0, ini) - ini, min(c1, ini + D) - ini
        ts = trossos(t); tot = sum(len(x) for x in ts); u = c0
        for x in ts:
            d = (c1 - c0) * len(x) / tot
            estats.append((u, u + d, dict(sub=x))); u += d
    # línia de temps sense forats: el ganxo tapa el que hi hagi a sota els primers segons
    talls = sorted({0.0, D} | {round(e[0], 3) for e in estats} | {round(e[1], 3) for e in estats})
    talls = [t for t in talls if 0 <= t <= D]
    llista = os.path.join(tmp, "capes.txt")
    with open(llista, "w") as f:
        for k in range(len(talls) - 1):
            t0, t1 = talls[k], talls[k + 1]
            if t1 - t0 < 1 / FPS:
                continue
            m = (t0 + t1) / 2
            g = next((e[2]["ganxo"] for e in estats if "ganxo" in e[2] and e[0] <= m < e[1]), None)
            sb = next((e[2]["sub"] for e in estats if "sub" in e[2] and e[0] <= m < e[1]), None)
            png = os.path.join(tmp, f"c{k:04d}.png")
            capa(png, capcalera, s["titol"], ganxo=g, sub=None if g else sb, final=(m > D - 4))
            f.write(f"file '{png}'\nduration {t1 - t0:.4f}\n")
        f.write(f"file '{png}'\n")
    capes = os.path.join(tmp, "capes.mov")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", llista, "-r", str(FPS),
                    "-c:v", "qtrle", "-pix_fmt", "argb", capes], check=True)
    font = f"{R}/b{blocs[0]:02d}.mp4"
    if len(blocs) > 1:
        ll = os.path.join(tmp, "blocs.txt"); open(ll, "w").writelines(f"file '{R}/b{x:02d}.mp4'\n" for x in blocs)
        font = os.path.join(tmp, "blocs.mp4")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", ll, "-c", "copy", font], check=True)
    FG_H = round(FG_W * 9 / 16 / 2) * 2
    pan = FG_W - SW
    fc = (f"[0:v]trim=0:{D},setpts=PTS-STARTPTS,split[s1][s2];"
          f"[s1]scale=-2:{SH},crop={SW}:{SH},boxblur=28:2,eq=brightness=-0.22:saturation=0.8[bg];"
          f"[s2]scale={FG_W}:{FG_H}[fg];"
          f"[bg][fg]overlay=x='-{pan}*min(t/{D:.3f},1)':y={FG_Y}[b];"
          f"[b][1:v]overlay=0:0:format=auto,format=yuv420p[o]")
    args = ["ffmpeg", "-loglevel", "error", "-y", "-ss", str(a), "-i", font, "-i", capes]
    for l in ("ca", "es", "en"):
        args += ["-ss", str(ini), "-t", str(D), "-i", f"{R}/audio-{l}.wav"]
    for k in range(3):
        fc += f";[{k + 2}:a]afade=t=in:d=0.2,afade=t=out:st={D - 0.6:.2f}:d=0.6[a{k}]"
    sortida = os.path.join(out, f"Short {s['num']}-{nom} v2.mp4")
    args += ["-filter_complex", fc, "-map", "[o]"] + sum([["-map", f"[a{k}]"] for k in range(3)], [])
    args += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-r", str(FPS), "-c:a", "aac", "-b:a", "192k",
             "-metadata:s:a:0", "language=cat", "-metadata:s:a:1", "language=spa", "-metadata:s:a:2", "language=eng",
             "-t", f"{D:.3f}", sortida]
    subprocess.run(args, check=True)
    for k, l in enumerate(("ca", "es", "en")):
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", sortida, "-map", f"0:a:{k}", "-c", "copy",
                        os.path.join(out, f"Short {s['num']}-{nom} v2 audio {l}.m4a")], check=True)
    # subtítols del tram, per pujar-los al Short (YouTube no llegeix el text gravat a la imatge)
    for l in ("ca", "es", "en"):
        fs = next((f for f in os.listdir(R) if f.endswith(f"subtitols {l}.srt")), None)
        if not fs:
            continue
        hh = lambda t: f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{int(t % 60):02d},{int(round(t % 1 * 1000)) % 1000:03d}"
        cues = [(max(c0, ini) - ini, min(c1, ini + D) - ini, t) for c0, c1, t in srt(os.path.join(R, fs)) if c1 > ini and c0 < ini + D]
        with open(os.path.join(out, f"Short {s['num']}-{nom} v2 subtitols {l}.srt"), "w", encoding="utf-8") as f:
            for k, (c0, c1, t) in enumerate(cues, 1):
                f.write(f"{k}\n{hh(c0)} --> {hh(c1)}\n{t}\n\n")
    print(nom, round(D, 1), sortida)


if __name__ == "__main__":
    R, cfgp = sys.argv[1], sys.argv[2]
    cfg = json.load(open(cfgp, encoding="utf-8"))
    inicis = json.load(open(f"{R}/inicis-blocs.json"))
    inicis[str(max(map(int, inicis)) + 1)] = 10 ** 6
    srt_en = next(f for f in os.listdir(R) if f.endswith("subtitols en.srt"))
    subs = srt(os.path.join(R, srt_en))
    out = os.path.join(R, "shorts2"); os.makedirs(out, exist_ok=True)
    for s in cfg["shorts"]:
        if len(sys.argv) <= 3 or s["nom"] in sys.argv[3:]:
            s.setdefault("num", cfg.get("num", ""))
            fer(R, s, cfg["capcalera"], inicis, subs, out)
