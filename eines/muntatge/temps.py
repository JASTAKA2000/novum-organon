"""Temps dels plans a partir de la veu de l'idioma principal (video.PRINCIPAL: ca fins al 004, es des del 005) (fitxers *.alineacio.json de generar_veu.py).

Cada bloc declara els plans com [("principi de la frase on comença", funció), ...] i aquí es busca en quin segon
del bloc es diu aquella frase. Així els plans segueixen la veu exacta, sense temps escrits a mà.
"""
import json
import os
import re
import unicodedata

from video import VEU, PRINCIPAL


def _norm(s):
    s = unicodedata.normalize("NFC", s).lower()
    return re.sub(r"[^\w]", "", s)


def _carregar(fitxer_mp3):
    """Torna (text normalitzat, [temps d'inici de cada lletra normalitzada]) d'un fitxer d'àudio."""
    al = json.load(open(fitxer_mp3.replace(".mp3", ".alineacio.json"), encoding="utf-8"))
    lletres, inicis = [], []
    for ch, t in zip(al["caracters"], al["inicis"]):
        n = _norm(ch)
        if n:
            lletres.append(n); inicis.append(t)
    return "".join(lletres), inicis


def linia_temps(bloc, idioma=PRINCIPAL):
    """Text normalitzat del bloc sencer i el segon (dins del bloc) on comença cada lletra."""
    carpeta = os.path.join(VEU, idioma)
    base = sorted(f for f in os.listdir(carpeta) if f.startswith(f"{bloc:02d}-") and f.endswith(".mp3"))[0]
    mapa = os.path.join(carpeta, base.replace(".mp3", ".json"))
    text, temps = "", []
    if os.path.exists(mapa):
        for seg in json.load(open(mapa, encoding="utf-8")):
            t, ts = _carregar(os.path.join(carpeta, seg["fitxer"]))
            text += t; temps += [seg["inici"] + x for x in ts]
    else:
        text, temps = _carregar(os.path.join(carpeta, base))
    return text, temps


def durada_audio(bloc, idioma=PRINCIPAL):
    import subprocess
    carpeta = os.path.join(VEU, idioma)
    base = sorted(f for f in os.listdir(carpeta) if f.startswith(f"{bloc:02d}-") and f.endswith(".mp3"))[0]
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                        os.path.join(carpeta, base)], capture_output=True, text=True)
    return float(r.stdout)


def plans(bloc, ancores):
    """ancores: [(frase, funció)] en ordre. Torna [(segon, funció)]; la primera sempre comença a 0."""
    text, temps = linia_temps(bloc)
    sortida, pos = [], 0
    for k, (frase, f) in enumerate(ancores):
        if k == 0:
            sortida.append((0.0, f)); continue
        q = _norm(frase)
        i = text.find(q, pos)
        if i < 0:
            raise ValueError(f"Bloc {bloc}: no trobo «{frase}» a la veu")
        sortida.append((max(0.0, temps[i] - 0.12), f))
        pos = i + len(q)
    return sortida


MARGE = 1.04   # el bloc pot durar fins a un 4 % més que la veu principal; les altres dues s'acceleren si cal


def durada_bloc(bloc):
    """El bloc dura la veu principal + 4 % + 0,6 s (les altres pistes s'ajusten amb tempo())."""
    return durada_audio(bloc, PRINCIPAL) * MARGE + 0.6


def tempo(bloc, idioma):
    """Factor de velocitat (≥ 1) perquè la veu d'un idioma càpiga al bloc sense canviar el to."""
    return max(1.0, durada_audio(bloc, idioma) / (durada_bloc(bloc) - 0.6))


_env = {}


def parla(bloc, qui, idioma=PRINCIPAL):
    """Funció t → obertura de la boca (0-1) per a un personatge, només mentre diu les seves frases."""
    import subprocess
    import numpy as np
    carpeta = os.path.join(VEU, idioma)
    base = sorted(f for f in os.listdir(carpeta) if f.startswith(f"{bloc:02d}-") and f.endswith(".mp3"))[0]
    mapa = os.path.join(carpeta, base.replace(".mp3", ".json"))
    trams = []
    if os.path.exists(mapa):
        for seg in json.load(open(mapa, encoding="utf-8")):
            if seg["qui"] != qui:
                continue
            f = os.path.join(carpeta, seg["fitxer"])
            if f not in _env:
                raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "8000", "-f", "s16le", "-"],
                                     capture_output=True).stdout
                x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
                n = 8000 // 30
                r = np.sqrt(np.convolve(x * x, np.ones(n) / n, mode="same"))[::n // 2]   # 60 valors per segon
                r = r / (np.percentile(r, 95) + 1e-6)
                _env[f] = np.clip((r - 0.12) / 0.7, 0, 1)
            trams.append((seg["inici"], seg["final"], _env[f]))

    def obertura(t):
        for a, b, e in trams:
            if a <= t < b:
                i = int((t - a) * 60)
                return float(e[min(i, len(e) - 1)])
        return 0.0
    return obertura


_lt = {}


def quan(bloc, frase):
    """Segon del bloc on comença la frase (la primera vegada que surt)."""
    if bloc not in _lt:
        _lt[bloc] = linia_temps(bloc)
    text, temps_ = _lt[bloc]
    i = text.find(_norm(frase))
    if i < 0:
        raise ValueError(f"Bloc {bloc}: no trobo «{frase}»")
    return temps_[i]
