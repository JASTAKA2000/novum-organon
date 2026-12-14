# Muntatge del vídeo 001

Escenes fetes amb codi (cairo + ffmpeg), 1920×1080 a 30 fps, segons `guia-visual.md`.

- `comu.py`: paper, gravats d'arxiu animats, rètols (en anglès) i el muntatge d'un bloc.
- `dibuix.py`: vaixell, columnes, mapa de l'estret, llibres, màscares.
- `titella.py`: Bacon de paper (cap del gravat de Bannerman, Wellcome Collection, CC BY 4.0).
- `blocN.py`: un fitxer per bloc del guió. Els plans comencen a les pauses de la veu catalana.
  `python3 blocN.py fotos 3 7` (fotogrames de prova) o `python3 blocN.py video sortida.mp4`.

Cada bloc dura el màxim de les tres veus (ca, es, en) més mig segon, perquè les tres pistes d'àudio hi càpiguen.
Les imatges d'arxiu són a `../arxiu/` (les baixa el flux d'imatges); el camí és a `ARXIU` de `comu.py`.

## Muntatge sencer

Durades dels blocs (s): 42.2, 50.2, 73.1, 60.2, 89.2, 54.3, 66.6, 61.4, 40.2 (total 8:57). Cada pista de veu
(ca, es, en) s'allarga amb silenci fins a la durada del bloc i s'uneixen; les tres pistes fan exactament el mateix
que la imatge, com demana YouTube per a l'àudio en diversos idiomes. Esborrany 1 del 12-12-2026: encara sense música
ni efectes de so.

## Esborrany 3 (14-12-2026): imatges d'arxiu retallades

Decisió de l'Arnau: res de dibuixos fets amb formes geomètriques. Personatges i objectes surten d'imatges d'arxiu
(domini públic, CC0 o CC BY, a `../arxiu/` i `../imatges.md`), retallades com a paper amb `retalls.py`
(`fer_retall_tinta` per a gravats sobre paper blanc, amb un polígon quan la figura és dins d'una escena; `fer_retall`
amb rembg per a fotos d'objectes). Els retalls són a `retalls/`. Només els esquemes (mapes, fletxes, taules, línies de
temps) continuen dibuixats. Exportació a 2560×1440 (`NO_ESCALA=1.3333333`).
