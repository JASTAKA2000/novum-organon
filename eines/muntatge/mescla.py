"""Barreja de l'àudio d'un vídeo: una pista completa per idioma (ca, es, en).

Cada pista: intro (6 s) + cos (veu de cada bloc, encaixada a la durada del bloc) + final (18 s). Sota la veu, el tema
musical del canal amb «ducking» i un frec de paper a cada canvi de pla. Volum final: -14 LUFS (YouTube).
Ús: NO_VIDEO=<vídeo> python3 mescla.py → audio-ca.wav, audio-es.wav, audio-en.wav i inicis-blocs.json (per als subtítols)
a la carpeta de treball (video.R: NO_TREBALL, per defecte ~/treball/<vídeo>).
"""
import importlib
import json
import os
import subprocess
import temps

from video import R, blocs, NUM, MOTOR
R = str(R)
INTRO = 6.0
BLOCS = blocs()


def run(*a):
    subprocess.run(a, check=True)


def main():
    durs = {b: temps.durada_bloc(b) for b in BLOCS}
    inicis, t = {}, INTRO
    talls = []
    for b in BLOCS:
        inicis[b] = round(t, 3)
        mod = importlib.import_module(f"b{b:02d}")
        talls += [t + t0 for t0, _ in temps.plans(b, mod.ANCORES)[1:]]
        talls.append(t)
        t += durs[b]
    cos = t - INTRO
    json.dump(inicis, open(f"{R}/inicis-blocs.json", "w"), indent=1)
    # tema musical i frecs, relatius al cos
    run("python3", str(MOTOR / "musica.py"), "tema", f"{R}/tema.wav", f"{cos:.3f}", ",".join(f"{x - INTRO:.3f}" for x in talls if x > INTRO))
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
        # veu + tema amb ducking; després intro + cos + final i volum de YouTube
        run("ffmpeg", "-v", "error", "-y", "-i", f"{R}/cos-{idioma}.wav", "-i", f"{R}/tema.wav",
            "-i", f"{R}/intro.wav", "-i", f"{R}/final.wav", "-filter_complex",
            "[0:a]asplit=2[v][sc];[1:a]volume=0.32[m];[m][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[md];"
            "[v][md]amix=inputs=2:duration=first:normalize=0[cos];"
            "[2:a][cos][3:a]concat=n=3:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=11[o]",
            "-map", "[o]", "-ar", "48000", "-ac", "2", f"{R}/audio-{idioma}.wav")
        print(idioma, "fet")
    print("durada total", round(t + 18, 2))


if __name__ == "__main__":
    main()
