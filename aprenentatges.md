# Aprenentatges (bucle de millora)

Cada tasca llegeix aquí les lliçons del seu tipus abans de començar i n'afegeix una entrada en acabar (vegeu
«Bucle de millora» a `CLAUDE.md`). Quan un problema surt dues vegades, es converteix en regla i es marca «→ regla».
Si una secció passa de 15 entrades, es condensa: les lliçons que ja són regla s'esborren d'aquí.

Format: `- AAAA-MM-DD · tasca · bé: … · no perfecte: … · la propera vegada: …`

## 21-12-2026 · sistema

- Bé: 001 publicat, 002 i 003 programats amb pistes es/en i prova A/B configurada.
- No perfecte: l'execució del 18-12 va intentar fer tot el 004 d'una tirada i es va tallar a mitges.
- Diferent: un sol tram per execució, tres execucions per setmana (dl, dc, dv) i `estat.md` a cada vídeo.
  Les proves A/B passen a provar títol i miniatura alhora.

## Recerca i guió

- 2026-12-11 · títols del vídeo 002 · no perfecte: els títols afegien detalls que no eren a la font, dues vegades ·
  la propera vegada: cada detall del títol, tal qual a la font → regla 8 de `CLAUDE.md`.

## Traducció i veu

(encara cap)

## Imatges i muntatge

(encara cap)

## Pujada i YouTube Studio (navegador)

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
