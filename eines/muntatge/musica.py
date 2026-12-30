"""Música i efectes de so del canal, fets amb codi (sense drets de tercers).

- tema(durada): fons tranquil i curiós (pizzicato + coixí + marimba), en re major, 96 bpm, per sota de la veu.
- intro(): 6 s, arpegi que puja i acord final (igual a tots els vídeos).
- final(): 18 s, cadència que resol (igual a tots els vídeos).
- frec(): so de paper per als canvis de pla.
Ús: python3 musica.py <sortida.wav> <segons> [talls separats per comes]
"""
import sys
import numpy as np
from scipy.signal import fftconvolve

SR = 48000
rng = np.random.default_rng(5)


def hz(nota):  # 69 = la4
    return 440.0 * 2 ** ((nota - 69) / 12)


def env(n, a=0.01, r=0.3):
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(r, 1e-4))
    return e


_cache = {}


def pluck(f, dur, bright=0.5):
    """Corda pinçada (Karplus-Strong). Es desa a la memòria: les notes es repeteixen molt."""
    clau = (round(f, 2), round(dur, 3), bright)
    if clau not in _cache:
        _cache[clau] = _pluck(f, dur, bright)
    return _cache[clau]


def _pluck(f, dur, bright=0.5):
    n = int(dur * SR); p = max(2, int(SR / f))
    buf = rng.uniform(-1, 1, p) * bright + rng.uniform(-1, 1, p) * (1 - bright) * 0.3
    k = max(1, int(6 * (1 - bright)) + 2)                     # so més rodó: menys aguts a l'atac
    buf = np.convolve(np.concatenate([buf, buf[:k]]), np.ones(k) / k, mode="valid")[:p]
    out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = 0.996 * 0.5 * (buf[i % p] + buf[(i + 1) % p])
    return out * env(n, 0.002, dur * 0.6)


def marimba(f, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 18)
    return s * env(n, 0.003, 0.35)


def coixi(fs, dur):
    """Coixí suau: sinus una mica desafinats, amb atac i caiguda lents."""
    n = int(dur * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * (1 + d) * t) for f in fs for d in (-0.003, 0.003)) / (2 * len(fs))
    a = np.minimum(1, t / 0.8) * np.minimum(1, (dur - t) / 0.8)
    return s * np.clip(a, 0, 1)


def reverb(x, segons=1.6, mescla=0.25):
    n = int(segons * SR)
    ir = rng.normal(0, 1, n) * np.exp(-np.arange(n) / SR * 4.0)
    w = fftconvolve(x, ir)[: len(x)]
    w /= np.max(np.abs(w)) + 1e-9
    return (1 - mescla) * x + mescla * w * np.max(np.abs(x))


def posa(pista, so, t):
    i = int(t * SR)
    if i >= len(pista):
        return
    m = min(len(so), len(pista) - i)
    pista[i:i + m] += so[:m]


# re major: I (re) - vi (si m) - IV (sol) - V (la)
ACORDS = [[50, 57, 62, 66], [47, 54, 59, 62], [43, 50, 55, 59], [45, 52, 57, 61]]


def tema(dur, bpm=96):
    pista = np.zeros(int(dur * SR) + SR)
    beat = 60 / bpm
    compas = 4 * beat
    t, k = 0.0, 0
    while t < dur:
        acord = ACORDS[k % 4]
        posa(pista, 0.18 * coixi([hz(n) for n in acord[1:]], compas + 0.4), t)
        posa(pista, 0.30 * pluck(hz(acord[0] - 12 + 12), beat * 2, 0.4), t)              # baix
        for b in range(8):  # pizzicato en corxeres, amb silencis
            if (b + k) % 3 == 2:
                continue
            nota = acord[[1, 2, 3, 2][b % 4]] + 12
            posa(pista, 0.16 * pluck(hz(nota), beat, 0.7), t + b * beat / 2)
        if k % 2 == 1:  # marimba ocasional
            posa(pista, 0.10 * marimba(hz(acord[3] + 24), 0.6), t + 3 * beat)
        t += compas; k += 1
    pista = reverb(pista[: int(dur * SR)], 1.4, 0.22)
    f = np.minimum(1, np.arange(len(pista)) / SR / 2) * np.minimum(1, (dur - np.arange(len(pista)) / SR) / 3)
    return pista * np.clip(f, 0, 1)


def intro():
    dur = 6.0
    pista = np.zeros(int(dur * SR))
    for i, n in enumerate((62, 66, 69, 74, 78, 81)):  # arpegi que puja mentre s'alcen les columnes i passa el vaixell
        posa(pista, 0.22 * pluck(hz(n), 1.2, 0.8), 0.15 + 0.42 * i)
    posa(pista, 0.20 * coixi([hz(n) for n in (62, 66, 69, 74)], 2.8), 3.2)           # acord quan surt el nom
    posa(pista, 0.18 * marimba(hz(86), 1.2), 3.2)
    soroll = rng.normal(0, 1, int(1.0 * SR)) * np.linspace(0, 1, int(1.0 * SR)) ** 2 * 0.05
    posa(pista, soroll, 2.2)                                                          # onada que puja
    timbal = np.sin(2 * np.pi * 70 * np.arange(int(0.8 * SR)) / SR) * env(int(0.8 * SR), 0.002, 0.25) * 0.5
    posa(pista, timbal, 3.2)
    return reverb(pista, 1.8, 0.3)


def final():
    dur = 18.0
    pista = np.zeros(int(dur * SR))
    for i, (acord, d) in enumerate(((ACORDS[2], 4), (ACORDS[3], 4), (ACORDS[1], 4), (ACORDS[0], 6))):
        t0 = 4 * i
        posa(pista, 0.20 * coixi([hz(n) for n in acord[1:]], d + 0.6), t0)
        posa(pista, 0.30 * pluck(hz(acord[0]), 3.0, 0.4), t0)
        for j, n in enumerate(acord[1:] + [acord[1] + 12]):
            posa(pista, 0.14 * pluck(hz(n + 12), 1.5, 0.6), t0 + 0.5 + j * 0.6)
    posa(pista, 0.15 * marimba(hz(86), 2.0), 12.2)
    p = reverb(pista, 2.2, 0.35)
    t = np.arange(len(p)) / SR
    return p * np.clip((dur - t) / 3, 0, 1)


def frec(dur=0.28):
    """Frec de paper: soroll filtrat amb una envolupant ràpida."""
    n = int(dur * SR)
    s = rng.normal(0, 1, n)
    s = np.convolve(s, np.ones(6) / 6, mode="same") - np.convolve(s, np.ones(60) / 60, mode="same")
    e = np.sin(np.pi * np.arange(n) / n) ** 2
    return s * e * 0.25


def suau(x, fc=6500):
    """Filtre passabaixos d'un pol, endavant i enrere (sense desfasament)."""
    a = np.exp(-2 * np.pi * fc / SR)
    from scipy.signal import filtfilt
    return filtfilt([1 - a], [1, -a], x)


def desa(nom, x):
    import wave
    x = suau(x)
    x = np.clip(x / max(1.0, np.max(np.abs(x)) * 1.05), -1, 1)
    st = np.repeat((x * 32767).astype(np.int16)[:, None], 2, axis=1)
    with wave.open(nom, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())


if __name__ == "__main__":
    qui = sys.argv[1]
    if qui == "intro":
        desa(sys.argv[2], intro())
    elif qui == "final":
        desa(sys.argv[2], final())
    else:  # tema + frecs als talls
        dur = float(sys.argv[3])
        m = tema(dur) * 0.9
        for t in (float(x) for x in sys.argv[4].split(",") if x.strip()) if len(sys.argv) > 4 else []:
            posa(m, frec(), max(0, t - 0.12))
        desa(sys.argv[2], m)
