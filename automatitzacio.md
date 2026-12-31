# Automatització del canal

Decisió de l'Arnau (17-12-2026): el canal funciona sol amb el flux que es va construir amb el 001. L'Arnau mira els
vídeos ja publicats i dona opinió quan vol. Si un dia no en dona, la feina continua. L'aprovació del guió i de la
publicació (regla 7) queda delegada en aquest procés, sempre que els revisors donin el vist-i-plau.

## Calendari

- 1 vídeo llarg cada dijous a les 16:00 i 4 Shorts (dv 19:00, dg 11:00, dt 11:30, dc 19:00), com diu `calendari.md` (pull request #28).
- Els temes surten de `temes.md`: primer els que hi ha numerats i després la llista d'espera, triant el que encaixi
  millor amb `linia-editorial.md`. Cada vídeo es programa amb una setmana de marge, com a mínim.

## Qui fa què

| Tasca programada | Quan | Què fa |
| --- | --- | --- |
| **Produir el proper vídeo** | dilluns, dimecres i divendres al matí | Agafa el primer vídeo que encara no està programat a YouTube i en fa **un sol tram** (vegeu «Trams»). En acabar, escriu a `videos/NNN-nom/estat.md` on s'ha quedat. |
| **Després de publicar** | dijous a la tarda, quan el vídeo ja és públic | Posa el «Vídeo relacionat» als Shorts del vídeo, mira el resultat de la prova de miniatures de la setmana anterior, hi deixa la guanyadora i en comença la segona ronda. |

**Salut del canal (bucle setmanal).** Dins de «Després de publicar», un cop per setmana: estadístiques de YouTube
Studio de cada vídeo i Short (CTR, retenció mitjana i, sobretot, **els minuts on cau la retenció**). Les caigudes
s'apunten a `aprenentatges.md`, secció «Retenció», amb el bloc del guió on passen (per exemple: «004, minut 2:10,
bloc 3: explicació tècnica sense imatge nova»). El `guionista` les llegeix abans d'escriure. Si un vídeo d'un canal
del mateix tema té deu vegades més visualitzacions que la seva mitjana, també s'apunta: és un tema o un format que
interessa al públic.

Totes dues fan servir el navegador de l'aplicació de Claude de l'ordinador de l'Arnau per als passos que l'API de
YouTube no permet: pistes d'àudio, prova A/B de títol i miniatura i vídeo relacionat dels Shorts.

## Trams

Una execució que intenta fer el vídeo sencer es talla a mitges i perd la feina (18-12-2026). Per això cada
execució fa un sol tram, el deixa desat i para:

| Tram | Passos |
| --- | --- |
| A. Recerca i guió | 1-3 |
| B. Traducció i veu | 4-5 |
| C. Imatges i escenes | 6-7 (fins al full de contactes) |
| D. Muntatge i publicació | 7 (render) i 8 |
| E. Pujada | 9-10 |

Amb tres execucions per setmana, un vídeo surt en menys de dues setmanes i queda marge per als errors.
`estat.md` diu el tram fet, el que ve i els fitxers clau. Cada tram afegeix una entrada a `aprenentatges.md`: què
ha anat bé, què no ha estat perfecte i què es farà diferent la pròxima vegada (enginyeria de bucles).

## El flux d'un vídeo, pas a pas

Cada pas deixa el resultat a la branca `video/NNN-nom`. Així, una execució pot continuar la feina que una altra ha
deixat a mitges.

1. **Recerca**: `investigador`, després `verificador-fonts` (`fonts.md`).
2. **Guió**: `guionista`, després `editor-guio` i `revisor-historiografic`, en paral·lel. Si un revisor troba el
   mateix problema dues vegades seguides, es para i s'escriu a `feedback.md`, a «Per a l'Arnau».
3. **Aprovació delegada**: quan tots dos revisors el donen per bo, a la capçalera del guió es posa «Aprovat per
   delegació».
4. **Traducció**: `localitzador` i `revisor-linguistic`. S'apliquen els canvis obligatoris.
5. **Veu**: flux `veu.yml`, primer en català i després en castellà i anglès, per vigilar els crèdits.
6. **Imatges**: `imatges.md` i el flux d'imatges, revisats pel `revisor-visual`.
7. **Escenes i muntatge**: `videos/NNN/muntatge/` i `eines/muntatge/fer_video.sh` (vegeu
   `eines/muntatge/README.md`). Abans del render, un full de contactes de cada bloc.
8. **Publicació**: `posicionament` (`publicacio.md`), després `revisor-normes`.
9. **Pujada**: repositori privat `novum-organon-pujades`, amb `youtube.json` i el flux «Pujar a YouTube», sempre
   en privat i amb data de publicació. Després, al navegador, les pistes d'àudio que no són la principal (des del 005: ca i en; fins al 004: es i en) del vídeo i dels Shorts, i la prova
   A/B de **títol i miniatura** («Título y miniatura»): Studio en prova tres variants alhora, i cada variant porta
   un títol i una miniatura. Les quatre miniatures es proven en dues rondes (`calendari.md`). Els tres títols surten
   de `publicacio.md` (el `posicionament` en proposa tres de diferents de debò, i tots compleixen la regla 8).
10. **Pull request** de la branca del vídeo, amb el resum. L'Arnau la fusiona quan vol: la publicació no depèn
    de la fusió.

## Opinió de l'Arnau

- Va a `feedback.md`. Ho pot escriure ell, o ho pot dir en un xat i Claude ho copia.
- Cada tasca programada llegeix `feedback.md` abans de començar i aplica el que hi hagi de nou als vídeos que encara
  no s'han publicat. També ho anota a la secció «Aplicat».
- Si una opinió canvia una norma (to, durada, estil…), s'actualitza el document que toqui (`linia-editorial.md`,
  `guia-visual.md`, `CLAUDE.md`…) en una branca, amb una pull request.

## Límits que no canvien

- Cap clau ni contrasenya al xat ni als repositoris. Els secrets són a GitHub.
- La veu es paga amb els crèdits d'ElevenLabs que ja hi ha. No es compra res sense l'Arnau.
- Res es fusiona a `main` sense l'Arnau.
- Res es publica en públic directament: tot es puja en privat i amb data programada. Si una revisió no passa, el
  vídeo no es programa i s'avisa l'Arnau.
