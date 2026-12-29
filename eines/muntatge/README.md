# Motor de muntatge

Fa el vídeo llarg, els Shorts i les miniatures a partir de les escenes de cada vídeo i de la veu. El fan servir els
vídeos 002 i següents. El 001 es va fer amb una còpia anterior d'aquest mateix codi.

## Què hi ha

| Fitxer | Què fa |
| --- | --- |
| `video.py` | Rutes del vídeo (variables `NO_VIDEO`, `NO_ARREL`, `NO_VEU`, `NO_TREBALL`) |
| `comu.py` | Paper, colors, text, gravats d'arxiu (`arxiu`, `punt_arxiu`), rètols, plans i render (`Bloc`) |
| `temps.py` | Temps de cada frase a partir de l'alineació de la veu; durada de cada bloc; boques (`parla`) |
| `retalls.py` | Retalls de personatges (`fer_retall`, `dibuixa`) i les seves boques (`BOQUES`) |
| `retall_manual.py` | Retall amb una màscara feta a mà, quan `rembg` falla |
| `escenes.py` | Peces de dibuix comunes: figures, mapes (`mapa`, `mapa_fr`, `Proj`), globus, pèndol, cel, rellotges, dianes, fulls, capses, regles… |
| `dibuix.py` | Mar, vaixell i columnes (intro i final) |
| `capcalera.py`, `musica.py` | Intro (6 s) i final (18 s) del canal, i la música |
| `mescla.py` | Àudio ca/es/en: veu encaixada a cada bloc, música amb *ducking*, −14 LUFS |
| `shorts.py` | Shorts 1080×1920 amb les tres pistes d'àudio (llista a `videos/<vídeo>/muntatge/shorts.json`) |
| `fer_video.sh` | Fa-ho tot: capçalera, blocs, mescla, muntatge, subtítols, Shorts i miniatures |
| `retalls/` | Retalls ja fets (PNG), de gravats de domini públic dels vídeos |
| `fonts/` | Archivo Black i Archivo Wide (llicència OFL), amb el nom intern `NOArxiu…` |

## Com es fa un vídeo

1. La veu: flux «Generar la veu d'un vídeo» (`veu.yml`), que la desa a la branca `veu/<vídeo>`. Copia-la a
   `~/veu/<vídeo>/{ca,es,en}`.
2. Les imatges: flux «Baixar les imatges d'un vídeo», que les desa a `videos/<vídeo>/arxiu/`.
3. Les escenes: un fitxer `videos/<vídeo>/muntatge/bNN.py` per bloc del guió. Cada fitxer:
   - defineix funcions de pla `f(ctx, t, d)` (t: segons dins el pla; `ara()`: segons dins el bloc);
   - declara `ANCORES = [("", pla1), ("principi de frase", pla2), ...]`: cada pla comença quan la veu diu la frase;
   - acaba amb `executa(N, ANCORES, "bNN")`.
   Mireu com a model els blocs del 002 i del 003 (`videos/002-galileu-pla-inclinat/muntatge/` i
   `videos/003-metre-montjuic/muntatge/`, a les branques dels vídeos fins que es fusionin). El text en pantalla, sempre en anglès i sense dades que no surtin
   a les fonts. Si la tipografia no té un signe (✓, ≈, ″), dibuixeu-lo o escriviu-lo amb lletres.
4. Proveu-les amb la veu (o amb una veu falsa) i un full de contactes abans de renderitzar. Des de l'arrel:
   `export NO_VIDEO=<vídeo> PYTHONPATH=eines/muntatge:videos/<vídeo>/muntatge` i després
   `python3 videos/<vídeo>/muntatge/bNN.py plans` (llista de plans) o `... bNN.py fotos 3.0 12.5` (fotogrames a /tmp).
5. `eines/muntatge/fer_video.sh <vídeo>`: deixa a `~/treball/<vídeo>/` el vídeo a 1440p amb la pista de l'idioma principal, les altres dues pistes
   (`audio <idioma>.m4a`), els subtítols, els Shorts i les miniatures. Un vídeo de 10 minuts triga uns 45 minuts amb 2 nuclis.

**Idioma principal i obertura (des del 005, decisió de l'Arnau del 29-12-2026).** `video.PRINCIPAL` és «es» des del
005 («ca» fins al 004; es pot forçar amb `NO_PRINCIPAL`): la veu castellana marca la durada dels blocs, els temps dels
plans (`ANCORES` amb frases del **guió castellà**) i les boques, i és la pista del fitxer `(es).mp4`; el català i l'anglès
surten com a `.m4a` per afegir a Studio. `video.OBERTURA` (1 des del 005, `NO_OBERTURA`) posa el primer bloc (el ganxo)
abans de la intro de 6 s. Les boques i els temps d'un bloc, sempre amb `temps.PRINCIPAL` (no `"ca"` fix, com
al `b09.py` del 004). Un Short no pot creuar la intro (el bloc d'obertura i el següent): `shorts.py` s'atura.

`NO_ESCALA=0.5` fa una prova ràpida a 960×540. `fer_video.sh` copia les fonts a `~/.fonts` i no torna a fer els
blocs que ja tenen `bNN.mp4`: si canvieu una escena o la veu, esborreu-ne el fitxer. `shorts.json` és opcional.
