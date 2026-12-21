# Aprenentatges (bucle de millora)

Cada tasca llegeix aquí les lliçons del seu tipus abans de començar i n'afegeix una entrada en acabar (vegeu
«Bucle de millora» a `CLAUDE.md`). Quan un problema surt dues vegades, es converteix en regla i es marca «→ regla».
Si una secció passa de 15 entrades, es condensa: les lliçons que ja són regla s'esborren d'aquí.

Format: `- AAAA-MM-DD · tasca · bé: … · no perfecte: … · la propera vegada: …`

## Recerca i guió

- 2026-12-11 · títols del vídeo 002 · no perfecte: els títols afegien detalls que no eren a la font, dues vegades ·
  la propera vegada: cada detall del títol, tal qual a la font → regla 8 de `CLAUDE.md`.

## Traducció i veu

- 2026-12-21 · veu del 004 · bé: cap bloc es/en no passa del 108 % del català (el localitzador va comptar síl·labes per
  bloc i el revisor lingüístic va escurçar el castellà) · la propera vegada: demanar al localitzador el recompte de
  síl·labes per bloc des del principi; estalvia regenerar blocs.

## Imatges i muntatge

- 2026-12-21 · escenes del 004 · bé: tres agents en paral·lel (4 blocs cada un) amb un encàrrec comú, i render de 12
  blocs en 25 minuts · no perfecte: cada agent va definir els seus colors i la seva locomotora (verds i taronges
  lleugerament diferents) · la propera vegada: posar les peces comunes (colors, locomotora, mapes) en un fitxer
  `muntatge/comu_NNN.py` abans de repartir els blocs.
- 2026-12-21 · miniatures del 004 · no perfecte: el revisor de normes va rebutjar una miniatura amb una imatge
  «només de referència» i una foto de la rèplica sense dir-ho · la propera vegada: abans de fer les miniatures, llegir
  la revisió visual i posar l'any a qualsevol rèplica o recreació.

## Pujada i YouTube Studio (navegador)

- 2026-12-21 · pistes d'àudio a Studio (8 Shorts del 002-003 i 5 vídeos del 004) · bé: guardar els .m4a a IndexedDB
  i posar-los a `#audio-file-loader` funciona; la prova A/B de miniatures es pot crear en un vídeo programat
  («Experimentos A/B» → «Solo miniatura», tres `input[type=file]` dins el diàleg) i comença sola quan és públic ·
  no perfecte: els clics massa ràpids després d'obrir el diàleg de l'idioma no l'obren, i el botó «Publicar» triga
  uns segons a activar-se (més amb el vídeo llarg) · la propera vegada: esperar 4 s després d'obrir l'idioma, fer una
  captura abans de «Publicar» i esperar «Actualizar» amb JavaScript.
- 2026-12-17 · vídeo relacionat dels Shorts del 001 · bé: els 4 Shorts enllaçats i comprovats recarregant la pàgina ·
  no perfecte: tres desades no van quedar guardades a la primera (el botó «Guardar» quedava fora de la pantalla
  estreta del panell, i un clic massa ràpid després de triar el vídeo no el va desar) · la propera vegada: prémer
  «Guardar» amb `document.querySelector('ytcp-button#save').click()`, esperar que el botó quedi desactivat
  (`aria-disabled="true"`) i comprovar-ho recarregant.
- 2026-12-17 · captures de pantalla de Studio · no perfecte: algunes captures van sortir en blanc · la propera
  vegada: llegir l'estat amb `get_page_text` o JavaScript abans que amb captures.
- 2026-12-17 · prova A/B de miniatures del 001 · bé: en marxa des de la publicació · nota: Studio no deixa fer la
  prova en vídeos privats, així que el resultat de 7 dies arriba una setmana després de publicar (`analitica.md`).

## Publicació i comentaris

(encara cap)
