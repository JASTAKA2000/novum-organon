# Aprenentatges (bucle de millora)

Cada tasca llegeix aquí les lliçons del seu tipus abans de començar i n'afegeix una entrada en acabar (vegeu
«Bucle de millora» a `CLAUDE.md`). Quan un problema surt dues vegades, es converteix en regla i es marca «→ regla».
Si una secció passa de 15 entrades, es condensa: les lliçons que ja són regla s'esborren d'aquí.

Format: `- AAAA-MM-DD · tasca · bé: … · no perfecte: … · la propera vegada: …`

## Estratègia del canal

- 2026-12-29 · pla per tenir més visualitzacions (encàrrec de l'Arnau) · bé: s'ha partit de l'única dada que hi ha
  (001: 2,2 % de clics i 29 % de retenció) i les dues decisions grosses (idioma i durada) les ha triat l'Arnau abans de
  canviar res; el motor de muntatge s'ha provat amb la veu real del 005 · no perfecte: només hi ha estadístiques d'un
  vídeo, i la guia visual ja deia «res de logotip als primers 5 segons» mentre el motor posava la intro al principi ·
  la propera vegada: quan s'escrigui una norma, comprovar que el motor la compleix; mirar les dades del 002-004 abans
  de tocar més palanques.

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

- 2026-12-30 · tram A del vídeo 006 (tema, recerca, verificació, guió i revisions) · bé: tram sencer en una sessió; 35
  fonts; les cites es van buscar primer a l'original (*Traité* i Priestley, a Gutenberg), com demanava la lliçó del 005, i
  cap ha caigut; pressupost de paraules per bloc abans d'escriure (1.267 a la primera, 1.332 al final); el verificador va
  revisar els raonaments i hi va trobar una tesi mal explicada (Kusch) abans d'arribar al guió · no perfecte: el primer
  esborrany no contestava la pregunta del títol, i les referències ambigües escoltades («ell», «en», «la mateixa frase») van
  sortir a les dues revisions · la propera vegada: el guionista comprova que el tancament respongui el ganxo i, després de
  cada retall, que cada pronom tingui el referent a la frase anterior. Si torna a sortir al 007 → regla a `guionista.md`.

## Traducció i veu

- 2026-12-29 · tram B del vídeo 005 (traducció, revisió lingüística i veu) · bé: tram sencer en una execució; abans de
  traduir es van mesurar les durades reals de la veu del 004 per calibrar un comptador de síl·labes
  (`eines/veu/sillabes.py`): es ≤ 100 % del català i en ≤ 85 % del comptador; amb això, cap bloc es/en no passa d'un
  1,3 % d'acceleració i no s'ha regenerat res · no perfecte: el comptador no compta les xifres (els anys castellans són
  més llargs) i el revisor va trobar subjectes ambigus creats en escurçar (bloc 2 «Sus cuadernos», bloc 12 «tenía
  razón») i un doble sentit en anglès («a French letter») · la propera vegada: donar el pressupost de síl·labes al
  localitzador des del principi; en escurçar, no treure mai el subjecte quan la frase anterior té un altre nom
  propi.
- 2026-12-21 · veu del 004 · bé: cap bloc es/en no passa del 108 % del català (el localitzador va comptar síl·labes per
  bloc i el revisor lingüístic va escurçar el castellà) · la propera vegada: demanar al localitzador el recompte de
  síl·labes per bloc des del principi; estalvia regenerar blocs.

## Imatges i muntatge

- 2026-12-30 · trams C i D del 005 en 2,5D en una sola nit · bé: motor nou (escenes 3D fixes + plans amb càmera, pols i
  llum) i els revisors visual i de normes en paral·lel amb el render; els gravats dins l'escena (full o quadre) eviten la
  pantalla plena · no perfecte: el full sencer mostra el peu de les làmines (dos textos francesos), dues imatges no eren
  el que deia la fila, la medalla transparent sortia negra, i les línies de temps es trepitjaven al format vertical ·
  la propera vegada: retallar peus i cartel·les abans de posar un gravat a l'escena, mirar a ull cada imatge baixada
  abans d'escriure els blocs, i provar cada pla també en vertical (Shorts).

- 2026-12-21 · escenes del 004 · bé: tres agents en paral·lel (4 blocs cada un) amb un encàrrec comú, i render de 12
  blocs en 25 minuts · no perfecte: cada agent va definir els seus colors i la seva locomotora (verds i taronges
  lleugerament diferents) · la propera vegada: posar les peces comunes (colors, locomotora, mapes) en un fitxer
  `muntatge/comu_NNN.py` abans de repartir els blocs.
- 2026-12-21 · miniatures del 004 · no perfecte: el revisor de normes va rebutjar una miniatura amb una imatge
  «només de referència» i una foto de la rèplica sense dir-ho · la propera vegada: abans de fer les miniatures, llegir
  la revisió visual i posar l'any a qualsevol rèplica o recreació.

## Pujada i YouTube Studio (navegador)

- 2026-12-30 · tram E del 005 (pujada) · bé: els fitxers del tram D eren a les branques `fitxers/` del repositori
  privat i la nova execució els va poder reprendre; vídeo i 4 Shorts pujats i programats en 20 minuts; les pistes es
  poden posar amb JavaScript fins i tot amb el panell amagat, si es mira `dialog.opened` (no `offsetParent` ni
  `display`, que donen «amagat») · no perfecte: «Actualizar» semblava funcionar però no desava res, i no sortia cap
  avís: YouTube demanava tornar a verificar el compte (`CHALLENGE_PROMPT_TYPE_AUTHENTICATE` a la resposta
  d'`add_audio_track`); el flux esborra `fitxers/<vídeo>`, i les pistes ca/en es perdrien si no es desen abans ·
  la propera vegada: desar sempre les pistes i les miniatures a `fitxers/navegador-NNN` abans de pujar; després de
  cada pista, recarregar i comprovar «Procesando…»; si no hi és, mirar la resposta d'`add_audio_track` amb
  `read_network_requests` abans de tornar-ho a provar.
- 2026-12-24 · després de publicar el 002 · bé: el «Vídeo relacionat» dels 4 Shorts es va desar a la primera amb
  `ytcp-button#save` i l'espera de `aria-disabled`, i el vídeo nou surt el primer al selector; l'informe de la prova
  A/B s'obre amb el menú ⋮ que apareix sobre la miniatura → «Ver informe de experimento» · no perfecte: la prova del
  001 no tenia cap dada al dia 7 (YouTube l'allarga fins a 14 dies amb poques visites) · la propera vegada: comptar
  que, mentre el canal sigui petit, la primera ronda dura 2 setmanes, i mirar-la el dijous del dia 14.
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

## Organització de les tasques programades

- 2026-12-21 · produir el proper vídeo · bé: 001 publicat, 002 i 003 programats sense intervenció · no perfecte:
  l'execució del 18-12 va intentar fer tot el 004 d'una tirada i es va tallar a mitges · la propera vegada: un sol
  tram per execució (dl, dc, dv) i `estat.md` a cada vídeo → regla a `automatitzacio.md`.

## Publicació i comentaris

(encara cap)

## Retenció

On ha caigut l'audiència en vídeos publicats, amb el bloc del guió. L'omple la tasca «Després de publicar».
