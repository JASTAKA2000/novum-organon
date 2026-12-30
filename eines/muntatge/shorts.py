"""Els Shorts d'un vídeo (1080×1920), fets a partir dels blocs renderitzats.

La llista és a videos/<vídeo>/muntatge/shorts.json:
  {"capcalera": "NOVUM ORGANUM · GALILEO, 1638",
   "shorts": [{"nom": "1-torre", "bloc": 2, "titol": ["One narrator.", "He wasn't there."]},
              {"nom": "3-rellotge", "blocs": [8, 9], "titol": [...], "inici": 0, "final": null, "encaix": "retall"}]}
«inici» i «final» (segons dins del bloc) són opcionals; «encaix»: «retall» (talla els costats) o «sencer».

La imatge 16:9 va al mig; a dalt, el títol curt en anglès (fidel a les fonts, regla 8); a baix, espai lliure per a la
interfície de YouTube. Tres pistes d'àudio (primer la de l'idioma principal, video.IDIOMES), tallades als mateixos segons: cada bloc té la mateixa durada en els tres idiomes,
perquè la veu es/en s'encaixa al bloc. Si «inici» cau a mitja frase, les pistes es/en poden començar a mitja frase.
"""
import subprocess, sys, os
import cairocffi as cairo
import numpy as np
from comu import INK, PAPER, BLUE, ORANGE, CREAM, text, retol

SW, SH = 1080, 1920
from video import R, NUM, IDIOMES
ISO = {"ca": "cat", "es": "spa", "en": "eng"}
R = str(R)
OUT = f"{R}/shorts"

def capa(titol, nom, capcalera):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, SW, SH); ctx = cairo.Context(s)
    rng = np.random.default_rng(3)
    ctx.set_source_rgb(*PAPER); ctx.paint()
    ctx.rectangle(0, 520, SW, 729); ctx.set_operator(cairo.OPERATOR_CLEAR); ctx.fill(); ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.rectangle(0, 520, SW, 729); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    text(ctx, capcalera, SW / 2, 140, 40, INK)
    mida = 84
    ctx.select_font_face("NOArxiuNegre"); ctx.set_font_size(mida)
    ample = max(ctx.text_extents(l)[4] for l in titol)
    if ample > 960:
        mida = mida * 960 / ample
    for i, l in enumerate(titol):
        text(ctx, l, SW / 2, 270 + i * 110, mida, (BLUE, ORANGE)[i % 2], contorn=INK)
    retol(ctx, "Full video: tap the link below", SW / 2, 1360, 1, 44, BLUE)
    s.write_to_png(nom)




def fer(s, capcalera):
    import json, temps
    nom, titol = s["nom"], s["titol"]
    blocs = s.get("blocs") or [s["bloc"]]  # diversos blocs seguits: el Short va de l'inici del primer al final de l'últim
    os.makedirs(OUT, exist_ok=True)
    png = f"{OUT}/capa-{nom}.png"; capa(titol, png, capcalera)
    D0 = sum(temps.durada_bloc(b) for b in blocs)
    a = float(s.get("inici") or 0.0); b = float(s.get("final") or D0)
    D = b - a
    if D < 5:
        raise SystemExit(f"Short {nom}: el tram ({a}-{b} s) és massa curt")
    if not 30 <= D <= 60:
        print(f"Avís: el Short {nom} fa {D:.1f} s (millor entre 30 i 60)")
    import video
    if video.OBERTURA and blocs[0] <= video.OBERTURA < blocs[-1]:
        raise SystemExit(f"El Short {nom} creua la intro del canal (va entre el bloc {video.OBERTURA} i el "
                         f"{video.OBERTURA + 1}): fes-lo amb blocs d'un sol costat")
    ini = json.load(open(f"{R}/inicis-blocs.json"))[str(blocs[0])] + a
    font = f"{R}/b{blocs[0]:02d}.mp4"
    if len(blocs) > 1:
        llista = f"{OUT}/llista-{nom}.txt"
        open(llista, "w").writelines(f"file '{R}/b{x:02d}.mp4'\n" for x in blocs)
        font = f"{OUT}/blocs-{nom}.mp4"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", llista, "-c", "copy", font], check=True)
    args = ["ffmpeg", "-loglevel", "error", "-y", "-ss", str(a), "-i", font, "-i", png]
    for l in IDIOMES:
        args += ["-ss", str(ini), "-t", str(D), "-i", f"{R}/audio-{l}.wav"]
    zoom = "scale=1080:608,pad=1080:729:0:60:color=0xF1E9D6" if s.get("encaix") == "sencer" else "scale=1296:729,crop=1080:729"
    fc = (f"[0:v]{zoom},trim=0:{D},setpts=PTS-STARTPTS[v];"
          f"color=c=0xF1E9D6:s=1080x1920:d={D}[bg];[bg][v]overlay=0:520[b];[b][1:v]overlay=0:0,format=yuv420p[o]")
    for k in range(3):
        fc += f";[{k + 2}:a]afade=t=in:d=0.3,afade=t=out:st={D - 0.6:.2f}:d=0.6[a{k}]"
    args += ["-filter_complex", fc, "-map", "[o]"] + sum([["-map", f"[a{k}]"] for k in range(3)], [])
    sortida = f"{OUT}/Short {NUM}-{nom}.mp4"
    args += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-r", "30", "-c:a", "aac", "-b:a", "192k",
             *sum([[f"-metadata:s:a:{k}", f"language={ISO[l]}"] for k, l in enumerate(IDIOMES)], []),
             "-t", str(D), sortida]
    subprocess.run(args, check=True)
    for k, l in enumerate(IDIOMES):
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", sortida, "-map", f"0:a:{k}",
                        "-c", "copy", f"{OUT}/Short {NUM}-{nom} audio {l}.m4a"], check=True)
    print(nom, round(D, 1))


if __name__ == "__main__":
    import json
    from video import ESCENES
    cfg = json.load(open(ESCENES / "shorts.json", encoding="utf-8"))
    for s in cfg["shorts"]:
        if len(sys.argv) == 1 or s["nom"] in sys.argv[1:]:
            fer(s, cfg["capcalera"])
