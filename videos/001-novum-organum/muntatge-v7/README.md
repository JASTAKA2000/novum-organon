# Muntatge del vídeo 001, esborrany 7 (15-12-2026)

Codi que genera el vídeo nou (13 blocs). Els plans es col·loquen sols a partir de la veu catalana: cada bloc declara
`ANCORES = [("frase on comença", funció), ...]` i `temps.py` en busca el segon als `*.alineacio.json` d'ElevenLabs.
Els personatges que parlen (Aristòtil, Bacon, Cowley) obren la mandíbula de paper seguint el volum de la seva veu.

- `escenes.py`: peces comunes (retalls que parlen, regles, diana, targetes, piles de fulls).
- `b01.py` … `b13.py`: un fitxer per bloc. `python3 bNN.py fotos 3 10` fa fotogrames de prova; `plans` mostra els temps.
- `render.sh` / `renderA.sh` i `renderB.sh`: render a 2560×1440 (no més de dos alhora: memòria).
- `mescla.py`: les tres pistes (ca, es, en). Cada bloc dura la veu catalana + 4 % + 0,6 s; el castellà i l'anglès
  s'acceleren com a molt un 11 % (atempo) perquè hi càpiguen.
- `munta.sh`: vídeo final amb l'àudio català i pistes es/en a part. `shorts.py`: 4 Shorts. `miniatures.py`: A, B i C.
- Els subtítols són a `../subtitols/` (fets amb `eines/subtitols/fer_subtitols.py --tempos`).
