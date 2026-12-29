"""Barreja de l'àudio d'un vídeo: una pista completa per idioma (ca, es, en).

Cada pista: cos (veu de cada bloc, encaixada a la durada del bloc) amb la intro (6 s) intercalada després dels primers
video.OBERTURA blocs (0 = intro al principi, com fins al 004; 1 = el ganxo primer, des del 005), i el final (18 s).
La durada dels blocs la marca la veu de l'idioma principal (video.PRINCIPAL). Sota la veu, el tema
musical del canal amb «ducking» i un frec de paper a cada canvi de pla. Volum final: -14 LUFS (YouTube).
Ús: NO_VIDEO=<vídeo> python3 mescla.py → audio-ca.wav, audio-es.wav, audio-en.wav i inicis-blocs.json (per als subtítols)
a la carpeta de treball (video.R: NO_TREBALL, per defecte ~/treball/<vídeo>).
"""
import importlib
import json
import os
import subprocess
import temps

from video import R, blocs, NUM, MOTOR, OBERTURA, comprova_obertura
R = str(R)
INTRO = 6.0
BLOCS = blocs()
comprova_obertura(BLOCS)


def run(*a):
    subprocess.run(a, check=True)


def main():
    durs = {b: temps.durada_bloc(b) for b in BLOCS}
    obertura = BLOCS[:OBERTURA]
    inicis, talls, c = {}, [], 0.0          # c: temps dins del cos (sense la intro)
    for b in BLOCS:
        desplaca = 0.0 if b in obertura else INTRO
        inicis[b] = round(c + desplaca, 3)  # segon del vídeo sencer on comença el bloc
        mod = importlib.import_module(f"b{b:02d}")
        talls += [c + t0 for t0, _ in temps.plans(b, mod.ANCORES)[1:]]
        if not (OBERTURA and b == BLOCS[OBERTURA]):   # a l'entrada de la intro no hi va frec: la intro ja porta el seu so
            talls.append(c)
        c += durs[b]
    cos = c
    abans = sum(durs[b] for b in obertura)  # durada dels blocs que van abans de la intro
    json.dump(inicis, open(f"{R}/inicis-blocs.json", "w"), indent=1)
    # tema musical i frecs, relatius al cos
    run("python3", str(MOTOR / "musica.py"), "tema", f"{R}/tema.wav", f"{cos:.3f}", ",".join(f"{x:.3f}" for x in talls if x > 0))
    for idioma in ("ca", "es", "en"):
        llista = []
        for b in BLOCS:
            carpeta = os.path.join(temps.VEU, idioma)
            base = sorted(f for f in os.listdir(carpeta) if f.startswith(f"{b:02d}-") and f.endswith(".mp3"))[0]
            sortida = f"{R}/v-{idioma}-{b:02d}.wav"
            k = temps.tempo(b, idioma)
            filtre = (f"atempo={k:.4f}," if k > 1.0005 else "") + f"apad,atrim=0:{durs[b]:.3f}"
            run("ffmpeg", "-v", "error", "-y", "-i", os.path.join(carpeta, base), "-af", filtre,
                "-ar", "48000", "-ac", "2", sortida)
            llista.append(sortida)
        with open(f"{R}/llista-{idioma}.txt", "w") as f:
            f.writelines(f"file '{x}'\n" for x in llista)
        run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{R}/llista-{idioma}.txt",
            "-c", "pcm_s16le", f"{R}/cos-{idioma}.wav")
        # veu + tema amb ducking; després (obertura) + intro + resta del cos + final, i volum de YouTube
        base = ("[0:a]asplit=2[v][sc];[1:a]volume=0.32[m];[m][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[md];"
                "[v][md]amix=inputs=2:duration=first:normalize=0[cos];")
        if abans > 0:
            muntatge = (f"[cos]asplit=2[c1][c2];[c1]atrim=0:{abans:.3f},asetpts=PTS-STARTPTS,"
                        f"afade=t=out:st={max(0.0, abans - 0.4):.3f}:d=0.4[ca];"
                        f"[c2]atrim={abans:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.8[cb];"
                        "[ca][2:a][cb][3:a]concat=n=4:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=11[o]")
        else:
            muntatge = "[2:a][cos][3:a]concat=n=3:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=11[o]"
        run("ffmpeg", "-v", "error", "-y", "-i", f"{R}/cos-{idioma}.wav", "-i", f"{R}/tema.wav",
            "-i", f"{R}/intro.wav", "-i", f"{R}/final.wav", "-filter_complex", base + muntatge,
            "-map", "[o]", "-ar", "48000", "-ac", "2", f"{R}/audio-{idioma}.wav")
        print(idioma, "fet")
    print("durada total", round(cos + INTRO + 18, 2))


if __name__ == "__main__":
    main()
