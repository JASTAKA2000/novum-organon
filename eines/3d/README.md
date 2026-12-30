# Escenes 3D amb codi (prova del 29-12-2026)

Proposta de l'Arnau: incorporar escenes 3D (geometria procedural, materials PBR, dispersió atmosfèrica, onades,
núvols i fum volumètrics, partícules, resplendor, desenfocament de moviment, traçat de raigs i mapeig tonal).

`prova_columnes.py` és la primera prova: les columnes de la intro del canal sobre el mar, al capvespre. Fa servir
Blender com a mòdul de Python (`pip install bpy`, paquet oficial de la Blender Foundation, en un entorn virtual) i el
motor Cycles a la CPU.

```
python3 -m venv ~/blender-venv && ~/blender-venv/bin/pip install bpy
~/blender-venv/bin/python eines/3d/prova_columnes.py /tmp/clip 1 36 512   # fotogrames 1-36, 512 px d'amplada
```

Temps mesurat en aquest entorn (2 nuclis): uns 55 s per fotograma a 512 px i uns 2 min a 640 px. Un vídeo sencer
fet així no és viable aquí; sí que ho són escenes curtes (ganxo, intro, miniatures).

## Mostra 2,5D (29-12-2026)

`mostra-25d/`: 1 minut del vídeo 005 (veu castellana: ganxo, intro i bloc 9). `escenes.py` renderitza 7 escenes 3D fixes
(1600 px, 16-24 mostres, uns 1,5 min cadascuna aquí) i el gir de la medalla; `compon.py` les anima en 2,5D (càmera,
capes, pols, reflexos a l'aigua, resplendor, llums de color) a 1280×720 en uns 4,5 min. La mateixa `escenes.py orbita`
fa 10 s de gir de càmera en 3D real al voltant de la pila (960 px, 10 mostres, uns 13 s per fotograma).
Les rutes són de la carpeta de treball de la sessió: cal adaptar-les per fer-ho servir al motor.
