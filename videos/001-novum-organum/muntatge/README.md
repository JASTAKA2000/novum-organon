# Muntatge del vídeo 001

Escenes fetes amb codi (cairo + ffmpeg), 1920×1080 a 30 fps, segons `guia-visual.md`.

- `comu.py`: paper, gravats d'arxiu animats, rètols (en anglès) i el muntatge d'un bloc.
- `dibuix.py`: vaixell, columnes, mapa de l'estret, llibres, màscares.
- `titella.py`: Bacon de paper (cap del gravat de Bannerman, Wellcome Collection, CC BY 4.0).
- `blocN.py`: un fitxer per bloc del guió. Els plans comencen a les pauses de la veu catalana.
  `python3 blocN.py fotos 3 7` (fotogrames de prova) o `python3 blocN.py video sortida.mp4`.

Cada bloc dura el màxim de les tres veus (ca, es, en) més mig segon, perquè les tres pistes d'àudio hi càpiguen.
Les imatges d'arxiu són a `../arxiu/` (les baixa el flux d'imatges); el camí és a `ARXIU` de `comu.py`.
