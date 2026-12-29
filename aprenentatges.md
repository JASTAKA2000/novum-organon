# Aprenentatges (bucle de millora)

Cada tasca llegeix aquí les lliçons del seu tipus abans de començar i n'afegeix una entrada en acabar (vegeu
«Bucle de millora» a `CLAUDE.md`). Quan un problema surt dues vegades, es converteix en regla i es marca «→ regla».
Si una secció passa de 15 entrades, es condensa: les lliçons que ja són regla s'esborren d'aquí.

Format: `- AAAA-MM-DD · tasca · bé: … · no perfecte: … · la propera vegada: …`

## Recerca i guió

- 2026-12-11 · títols del vídeo 002 · no perfecte: els títols afegien detalls que no eren a la font, dues vegades ·
  la propera vegada: cada detall del títol, tal qual a la font → regla 8 de `CLAUDE.md`.
- 2026-12-23 · recerca del vídeo 005 (`fonts.md`) · bé: 46 fonts, llegendes classificades amb els quaderns de Galvani,
  connexió catalana (Salvà) amb fonts · no perfecte: no s'han pogut obrir els facsímils (Royal Society, Internet
  Archive, Zenodo, Wellcome), i les cites de Galvani i de Volta de 1795 només són traduccions d'historiadors · la
  propera vegada: buscar primer una còpia oberta i llegible del text original de cada personatge (Gallica, BHL, Google
  Books) abans de recollir cites de segona mà.
- 2026-12-23 · tram A del vídeo 005 (verificació, guió i revisions) · bé: tram acabat en una execució, amb 3 esborranys;
  els dos revisors en paral·lel i després només els canvis pendents; cap problema repetit · no perfecte: el primer
  esborrany va sortir amb 1.843 paraules i el debat Pera / Bresadola / Kuhn no s'entenia escoltat, perquè `fonts.md` ja
  tenia un error de raonament (Kuhn) que el guionista va copiar · la propera vegada: pressupost de paraules per bloc abans
  d'escriure; presentar sempre la tesi que es discuteix abans del desacord; que el `verificador-fonts` revisi també els
  raonaments de la secció «Historiografia», no només les dades.

## Traducció i veu

- 2026-12-29 · tram B del vídeo 005 (traducció, revisió lingüística i veu) · bé: tram sencer en una execució; abans de
  traduir es van mesurar les durades reals de la veu del 004 per calibrar un comptador de síl·labes
  (`eines/veu/sillabes.py`): es ≤ 100 % del català i en ≤ 85 % del comptador; amb això, cap bloc es/en no passa d'un
  1,3 % d'acceleració i no s'ha regenerat res · no perfecte: el comptador no compta les xifres (els anys castellans són
  més llargs) i el revisor va trobar subjectes ambigus creats en escurçar (bloc 2 «Sus cuadernos», bloc 12 «tenía
  razón») i un doble sentit en anglès («a French letter») · la propera vegada: donar el pressupost de síl·labes al
  localitzador des del principi; en escurçar, no treure mai el subjecte quan la frase anterior té un altre nom
  propi.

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
