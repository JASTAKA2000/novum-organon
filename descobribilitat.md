# Com ens troba el públic

Pla del 14-12-2026, fet a partir de la documentació de YouTube i d'estudis de posicionament de vídeo. L'aplica
l'agent `posicionament` a cada vídeo (`publicacio.md`) i el revisa el `revisor-normes`. Públic: el de
`linia-editorial.md` (universitaris i adults que repassen o amplien el que estudien o han estudiat).

## 1. Què fa servir YouTube per decidir qui veu un vídeo

- **A la cerca**, YouTube ordena els resultats per la rellevància, la implicació i la qualitat. La rellevància
  vol dir com encaixen el títol, la descripció i el contingut del vídeo amb el que s'ha buscat
  ([Com funciona la cerca de YouTube](https://support.google.com/youtube/answer/16090438),
  [Per què un vídeo no surt a la cerca](https://support.google.com/youtube/answer/58097)).
- **A les recomanacions** compten sobretot el temps de visualització, el percentatge del vídeo que es mira i si
  agrada ([Preguntes freqüents de rendiment](https://support.google.com/youtube/answer/141805)).
- Als resultats de la cerca, a més de vídeos, també hi surten **llistes de reproducció i canals**.
- Els **subtítols i títols traduïts** fan que el vídeo es trobi també en altres idiomes
  ([Traduir títols i descripcions](https://support.google.com/youtube/answer/6289575),
  [Subtítols](https://support.google.com/youtube/answer/2734796)).
- **Els subtítols automàtics de YouTube no inclouen el català** a la llista d'idiomes publicada
  ([Subtítols automàtics](https://support.google.com/youtube/answer/6373554)). Sense subtítols propis, YouTube no
  té el text del que diu el vídeo en català.

**Actualització del 29-12-2026:** les dades del 001 (76 % del trànsit de les pàgines d'inici, 2,2 % de clics) diuen
que YouTube ja recomana els vídeos, però els títols i les miniatures conviden poc a clicar. Des del 005, el castellà
és l'idioma principal, i els títols segueixen `estrategia.md`, punt 11.

Conclusió (14-12-2026): com que el canal és nou, la cerca pesa més que les recomanacions. Ens han de trobar els que busquen
un autor, una obra o un concepte del temari, i això depèn de les paraules que fem servir i del text que donem a
YouTube.

## 2. El que fem a cada vídeo

| Què | Com | Qui |
| --- | --- | --- |
| **Paraules clau** | Les que escriu un estudiant: autor, obra, concepte i matèria («Bacon Novum Organum», «ídols de Bacon», «inducció», «Kuhn paradigmes», «història de la filosofia moderna»). L'`investigador` les anota a `fonts.md` | `investigador` |
| **Títol** | En castellà com a principal (des del 005). Comença pel tema que es busca (autor i obra o invent) i després una contradicció o pregunta concreta. Màxim 60 caràcters perquè no es talli al mòbil, i sense vocabulari tècnic. Fidel a la font (regla 8). Sense majúscules seguides ni exclamacions | `posicionament` |
| **Descripció** | Les dues primeres línies (les que es veuen sense «Mostra'n més») diuen de què tracta el vídeo amb les paraules clau, en frases normals. Després: per a què serveix (repàs o ampliació, i de quina matèria), capítols, fonts, crèdits i enllaç a la llista | `posicionament` |
| **Capítols** | Un per bloc del guió, amb el nom del concepte, no amb frases enginyoses («Els quatre ídols», «La inducció per eliminació») | `posicionament` |
| **Subtítols propis en català, castellà i anglès** | Fitxers .srt fets amb `eines/subtitols/fer_subtitols.py` a partir del guió i dels temps de la veu. Text exacte, sense errors | eina |
| **Títol i descripció traduïts** | Castellà i anglès, adaptats a com es busca en cada idioma (no traduïts paraula per paraula) | `posicionament` |
| **Etiquetes i hashtags** | Poques i concretes: autor, obra, concepte, matèria. Tres hashtags com a màxim | `posicionament` |
| **Llista de reproducció** | Cada vídeo, a una o dues llistes de matèria (vegeu el punt 3) | l'Arnau, a YouTube Studio |
| **Pantalla final i targetes** | Cap al vídeo següent de la mateixa llista | muntatge |
| **Miniatures** | Quatre per vídeo, amb raons diferents per clicar; el tema clar a primer cop d'ull (autor, obra o concepte) i fidel al contingut. Es proven com diu `calendari.md` | muntatge |

## 3. Llistes per matèria

Les llistes ordenen el canal com un temari i també surten a la cerca. Proposta inicial (noms en català; el títol
traduït es posa a cada llista):

| Llista | Per a qui | Vídeos |
| --- | --- | --- |
| Història de la filosofia moderna | Batxillerat i grau de Filosofia | 001 Bacon |
| Història de la ciència: la Revolució Científica, revisada | Grau d'Història, Filosofia, Ciències | 001 Bacon, 002 Galileu |
| Filosofia de la ciència: paradigmes, mètode i prova | Grau de Filosofia i de Ciències | 001 Bacon |
| Ciència i tècnica a Catalunya | Tots | 003 El metre des de Montjuïc, 004 Tren Barcelona–Mataró |

## 4. La pàgina del canal

- **Descripció del canal:** qui som i per a qui, amb les matèries que cobrim (vegeu `canal.md`).
- **Seccions de la pàgina d'inici:** les llistes del punt 3.
- **Paraules clau del canal** (a la configuració): les matèries i els conceptes principals.

## 5. Fora de YouTube (fase 2, quan l'Arnau ho decideixi)

- **Una pàgina per vídeo a la web**, amb la transcripció, les fonts i el vídeo. Google llegeix millor un text
  que un vídeo, i els estudiants busquen a Google. Depèn de la web i del domini (projecte `web-personal`).
- **Docents:** que el material es pugui recomanar a classe. Res de correus no demanats.

## 6. Com sabrem si funciona

Cada dues setmanes, a YouTube Analytics: les cerques amb què ens troben (Font del trànsit → Cerca de YouTube),
el percentatge de vídeo vist i quines llistes porten visualitzacions. Ho anotem a `analitica.md` i ajustem títols
i descripcions dels vídeos que no es troben.
