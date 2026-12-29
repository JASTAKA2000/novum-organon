# Novum Organon

El canal de YouTube es diu **Novum Organum** (`@NovumOrganum-Education`), com el llibre de Bacon. El repositori
manté el nom «novum-organon».

Canal de divulgació d'Arnau Martín Anglada sobre història social del coneixement, filosofia natural,
filosofia experimental, ciència i tecnologia. Sempre amb enfocament educatiu.

## Línia editorial

Vegeu `linia-editorial.md` (decisió de l'Arnau, 14-12-2026): públic de joves universitaris i adults que
repassen o amplien el que estudien o han estudiat; mirada dels paradigmes de Kuhn i de la història social del
coneixement; esperit crític, res de banalitats; els personatges parlen amb cites reals. Com ens troba el públic:
`descobribilitat.md`.

## Format

- **Plataformes**: YouTube (vídeos llargs i Shorts). Clips en castellà a Instagram, TikTok i Facebook.
- **Idiomes**: des del vídeo 005, el **castellà és l'idioma principal** a YouTube (decisió de l'Arnau, 29-12-2026,
  per arribar a més públic): el vídeo es puja amb el castellà com a idioma, títol, descripció i pista d'àudio
  principals, i el català i l'anglès hi van com a pistes doblades i traduccions. El guió es continua escrivint i
  revisant en **català** i després es tradueix. El text que surt a la imatge (rètols, esquemes, pantalla final),
  sempre en anglès (vegeu `guia-visual.md`).
- **Sense presentador**: vídeos generats amb IA. Narració amb veu sintètica sobre gravats, làmines,
  manuscrits i animacions. L'Arnau no surt a càmera.
- **Durada**: vídeos llargs de **7 a 9 minuts** des del vídeo 006 (decisió de l'Arnau, 29-12-2026: el 001 es mirava de
  mitjana 3:32 de 12 minuts). Ritme i retenció: `linia-editorial.md`, punt 5. Shorts de 30 a 60 segons extrets dels llargs.
- **Ritme**: 1 vídeo llarg cada setmana (dijous a les 16:00) i 4 Shorts per vídeo, amb enllaç al vídeo complet. Dates a `calendari.md`.
- **Miniatures**: 4 per vídeo llarg, provades amb «Test & compare» (vegeu `calendari.md`).
- **Créixer**: el pla per tenir més visualitzacions sense canviar l'objectiu educatiu és a `estrategia.md`, punt 11.

## Regles del canal

1. **Rigor**: cada dada, data i cita ha de tenir una font a `fonts.md`. Preferim fonts acadèmiques
   (Stanford Encyclopedia of Philosophy, Britannica, articles i llibres d'història de la ciència) i
   fonts primàries. Les anècdotes dubtoses es diuen com a dubtoses o no es diuen.
2. **Originalitat**: cada vídeo ha d'aportar una mirada pròpia. Res de plantilles repetides ni de
   resums d'altres vídeos. YouTube no monetitza contingut fet en sèrie.
3. **Drets d'imatge**: només imatges de domini públic o amb llicència que ho permeti, i cada una anotada
   a `imatges.md` amb la font i la llicència. Res d'imatges de pel·lícules, sèries, marques ni
   il·lustracions modernes amb drets.
4. **Cites**: les citacions de textos antics (anteriors a 1929) es poden fer servir, amb la traducció
   indicada. Si la traducció és moderna i té drets, citem fragments molt curts o en fem una pròpia.
5. **To**: proper, clar i amb curiositat. Frases curtes, pensades per ser escoltades. Res d'exageracions
   ni de "el secret que no et volen explicar".
6. **Mirada catalana**: quan hi hagi una connexió amb Catalunya o la Corona d'Aragó, es fa visible.
7. **L'Arnau aprova, o delega**: des del 17-12-2026 l'Arnau delega l'aprovació del guió i de la publicació en el procés
   d'`automatitzacio.md`: amb el vist-i-plau dels revisors, el vídeo es puja en privat i es programa. Cap agent publica
   res en públic directament, i res es fusiona a `main` sense l'Arnau. La seva opinió va a `feedback.md`.
8. **Títols fidels**: els títols de vídeos i Shorts no poden afegir cap detall que no surti tal qual a la font
   (aprovada per l'Arnau l'11-12-2026, després d'un error repetit al vídeo 002).

## Estructura del repositori

```
temes.md                     Temes triats i llista d'espera
plantilles/                  Plantilles de guió, fonts, imatges i fitxa
videos/NNN-nom/
  fitxa.md                   Títol, descripció, estat, durada, enllaços
  fonts.md                   Totes les fonts, amb el que diu cada una
  guio-ca.md                 Guió original en català
  guio-es.md, guio-en.md     Traduccions per al doblatge
  imatges.md                 Imatges previstes, amb font i llicència
  arxiu/                     Imatges baixades pel flux, amb fonts.json i llicencies.md (no s'editen a mà)
  revisions/                 Informes dels revisors
```

## Skills del canal

- `content-strategy` (Corey Haines, marketingskills, llicència MIT): planificació de temes, calendari i
  distribució. Està pensada per a blogs d'empresa: aquí s'aplica a un canal de YouTube educatiu en català,
  i les regles del canal (rigor, originalitat, cap exageració) tenen prioritat sobre els consells de la skill.
- Les skills de tercers no s'actualitzen ni se n'afegeixen de noves sense l'aprovació de l'Arnau, i sempre
  després de revisar-ne el contingut.

## Equip d'agents i flux de cada vídeo

Cada feina la fa un agent i la revisa un altre de diferent, en una sessió separada. Els revisors només
llegeixen; el seu informe es desa a `revisions/` del vídeo.

| Pas | Fa | Revisa |
| --- | --- | --- |
| 1. Recerca | `investigador` → `fonts.md` | `verificador-fonts` |
| 2. Guió | `guionista` → `guio-ca.md` | `editor-guio` i `revisor-historiografic` |
| 3. Aprovació del guió | **l'Arnau** o, per delegació, el vist-i-plau dels revisors (`automatitzacio.md`) | |
| 4. Traducció | `localitzador` → `guio-es.md` (la versió principal a YouTube), `guio-en.md` | `revisor-linguistic` |
| 5. Imatges | `investigador` o il·lustrador → `imatges.md`; el flux de GitHub `Baixar les imatges d'un vídeo` (`eines/imatges/`) baixa les de Commons i en comprova la llicència, sol | `revisor-visual` |
| 6. Veu | flux de GitHub `Generar la veu d'un vídeo` (ElevenLabs, `eines/veu/`), llançat per l'Arnau | l'Arnau escolta i marca els blocs a regenerar; quan l'aprova, els personatges nous s'afegeixen a `eines/veu/config.json` |
| 6b. Muntatge | pendent d'eines (DaVinci Resolve) | control de qualitat |
| 7. Publicació | `posicionament` → `publicacio.md` (títols, descripcions, capítols, etiquetes, llistes, subtítols) | `revisor-normes` |
| 8. Aprovació de la publicació | **l'Arnau** o, per delegació, el vist-i-plau del `revisor-normes` | |

Cada vídeo es treballa en una branca pròpia (`video/NNN-nom`) i s'obre una pull request perquè l'Arnau
ho revisi. Mai es fusiona a `main` sense la seva aprovació.

El flux d'imatges fa commits a la branca del vídeo: després de pujar canvis a `imatges.md`, fes `git pull` abans de
continuar treballant-hi. Les branques de vídeo creades abans que el flux arribés a `main` l'han d'incorporar
(`git merge main`) perquè s'hi activi.

Si un revisor troba el mateix problema dues vegades seguides, l'agent s'atura i ho explica a l'Arnau.

## Bucle de millora

Decisió de l'Arnau (18-12-2026): totes les tasques aprenen de les anteriors. Les lliçons són a `aprenentatges.md`.

1. **Abans**: llegir a `aprenentatges.md` les lliçons del tipus de tasca i mirar com es va fer l'última vegada
   (l'últim informe de `revisions/`, la darrera pull request o el `git log` dels fitxers que es tocaran).
2. **Durant**: aplicar les lliçons. Si una no encaixa, dir-ho.
3. **Després**: afegir una entrada curta a `aprenentatges.md`: què ha sortit bé, què no ha estat perfecte i què es
   farà diferent. Va a la mateixa branca i pull request que la feina.
4. **Pujar de nivell**: si el mateix problema surt dues vegades, es converteix en una regla (aquest fitxer, una guia o
   una plantilla) en una pull request, i es diu a l'Arnau.
