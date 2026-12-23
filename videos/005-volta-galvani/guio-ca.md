# Guió 005: Volta contra Galvani. La mateixa granota, dues teories

Versió: esborrany 3 (23-12-2026). **Aprovat per delegació de l'Arnau** (23-12-2026): `editor-guio` (revisió 07) i
`revisor-historiografic` (revisió 06) el donen per apte. Canvis de l'esborrany 3: bloc 3 amb la frase que proposa `revisions/05-editor-guio.md` (l'arc «només la
condueix», dit com a deducció) i, al bloc 11, «és ara la pila» (opcional de `revisions/06-revisor-historiografic.md`).
L'esborrany 2 aplica els 11 canvis obligatoris de `revisions/03-editor-guio.md` i els 11 de
`revisions/04-revisor-historiografic.md`, amb els opcionals que no allarguen el vídeo, i retalla per quedar per sota
d'11 minuts de narració. Quan els dos informes es contradiuen, s'ha triat la versió més prudent (vegeu «Canvis
respecte de l'esborrany 1», al final). L'esborrany 1 és del mateix dia.

Títol proposat: «Volta contra Galvani: la mateixa granota, dues teories» [F8, F18].
Alternatives: «La granota ambigua: Galvani, Volta i qui decideix qui té raó» [F17, F18, F8]; «L'òrgan elèctric
artificial: de la granota de Galvani a la pila de Volta» [F2, F47, F10, F12].
Regla 8: «La granota que va inventar la pila» (títol de treball de `temes.md` i de `fonts.md`) **no es fa servir**: és
una metàfora, i cap font no diu que la granota «inventi» res. El que diuen les fonts és que l'anàlisi dels
experiments de Galvani va dur Volta a la pila [F10, F12]. «La granota ambigua» és el títol del llibre de Pera (1986)
[F17]; «dues teories» segueix Pera, que les tracta com a empíricament equivalents [F18]; «òrgan elèctric artificial»
és el nom que Volta vol donar a l'aparell [F2, F47]. Cap títol no diu «guanya», «s'equivoca» ni «tenia raó».

Enfocament: «La granota ambigua». La mateixa pota de granota es llegeix de dues maneres: com una petita ampolla de
Leiden que té electricitat pròpia (Galvani) o com un detector de l'electricitat dels metalls (Volta). Els experiments
no ho decideixen. El vídeo segueix què ho va decidir (la Royal Society, Napoleó, el jurament de 1798), com la pila
neix com la imitació d'un peix, com Aldini la fa servir a favor de Galvani i com Salvà, a Barcelona, passa de la
granota a les bombolles. Al final, el debat dels historiadors (Pera i Bresadola) i una lectura nostra amb Kuhn.

Durada estimada: 10 min 58 s de veu catalana a 150 paraules per minut (1.645 paraules de narració, cites incloses:
1.573 del narrador i 72 dels personatges; recompte automàtic del text de la veu sense marques de font, amb
`extreure_blocs` d'`eines/veu/generar_veu.py`), més la intro (6 s), el final del canal (18 s) i la pausa de dos
segons del bloc 14: uns 11 min 24 s en total. Els temps d'inici de cada bloc són a 150 paraules per minut i
s'han de refer amb la veu.

Pregunta del vídeo: si una mateixa granota va servir per «demostrar» dues teories contràries, què va decidir qui
tenia raó? [F8, F18]

Veus dels personatges: Alessandro Volta = home-gran; Giovanni Aldini = home-mitja; Francesc Salvà = home-mitja

Per què aquests tipus: cap dels tres no és encara a `eines/veu/config.json` → `personatges`. Volta (nascut el 1745
[F12]) té 54 anys quan escriu la carta de 1800: és al límit entre `home-mitja` i `home-gran`; se li dona `home-gran`
perquè és el personatge de més edat i autoritat del vídeo i perquè així no comparteix veu amb Aldini al bloc 10, on
parlen tots dos (Aldini hi té una sola cita). Aldini (1762-1834 [F15]) té uns 40 anys el 1803: `home-mitja`. Salvà (nascut el 1751 [F44, F45]) té
de 48 a 52 anys entre el 1800 i el 1804: `home-mitja`. Aldini i Salvà comparteixen tipus però no coincideixen mai al
mateix bloc; si l'Arnau els vol distingir, cal donar a un dels dos una «veu» concreta a `config.json`. Tot és una tria
de càsting que l'Arnau pot canviar.

Notes per a l'Arnau i els revisors:

- **Condicions de `revisions/02-verificador-fonts.md`, una per una.**
  1. Cap text en francès a la pantalla, ni en rètols ni en subtítols. De la carta de 1800 només es veu el títol, que
     és en anglès [F6, F10], i la làmina de l'aparell.
  2. Nom de l'aparell: només «el voldria anomenar òrgan elèctric artificial» [F2, F47]. Enlloc «que he anomenat».
  3. **Galvani no parla.** No té cap cita apta. La fibra muscular com a «petita ampolla de Leiden» la diu el
     narrador, com a hipòtesi de Galvani i dient que llegim una traducció alemanya de 1894 [F48]. Enlloc «ampolla de
     Leiden animal».
  4. Ni Volta 1795, ni Galvani 1797, ni Humboldt, ni «Egli vuole…», ni «Es preciso que la electricidad hable». El repte
     de Volta de 1795 el resumeix el narrador, atribuït a Bresadola [F8]. Banks no parla: la seva frase la diu el
     narrador, atribuïda a Bresadola [F8].
  5. Jurament: «el 1798» [F49]. El de Volta, «segons els historiadors» [F15, F49]. El d'Aldini no es diu. Enlloc surt
     el 1796.
  6. Res de readmissió, de pobresa, de misèria ni del lloc exacte on mor. Frase: «perd els càrrecs. Mor pocs mesos
     després, el 4 de desembre de 1798, a Bolonya» [F13, F49, F51].
  7. La dona de Galvani surt només dins de la **llegenda** del brou de granota, presentada com a llegenda [F35].
     Enlloc no surt l'any de la seva mort ni la «meva dona o un altre» dels protocols de 1781.
  8. Salvà: «el febrer de 1804», sense dia; «ni amb l'un ni amb l'altre», atribuït a les dues fonts [F42, F45]. Res de
     «precursor»: la reivindicació s'explica com a construcció posterior (1838, 1876, 2018) [F40, F43, F46], amb el
     matís de Pérez Yuste [F41].
  9. Res del pròleg de Cohen ni de les pàgines 8-32 de Bresadola.
- **Traduccions de les cites.** Volta: traducció pròpia al català des del francès de la transcripció de F2,
  contrastada amb la traducció castellana de Sallent [F47]; el narrador ho diu al bloc 8. Aldini: traducció pròpia des
  de l'edició anglesa de 1803, que ja és traducció d'època d'un manuscrit seu en francès [F16]; el narrador ho diu al
  bloc 10. Salvà: traducció pròpia des del castellà de la transcripció de Jesús Sánchez Miñana [F42]; el narrador ho
  diu al bloc 11. Banks (narrador): traducció pròpia de la cita anglesa de Bresadola [F8].
- **Línia editorial.** Vocabulari explicat la primera vegada: fluid nerviós i electricitat animal (bloc 3), ampolla de
  Leiden (bloc 3), conductor (bloc 3), detector (bloc 4), corrent continu i fluid elèctric (bloc 8), galvanisme (bloc
  10), empíricament equivalents i disputa dialèctica (bloc 12), paradigma i incommensurabilitat, també la metodològica
  (bloc 13). «Esperits animals» i «telègraf» no s'expliquen: el primer, perquè `fonts.md` no en dona cap descripció; el
  segon, perquè és una paraula corrent. Cap «s'equivocava», «guanya», «pare de» ni «precursor». La lògica de cada
  lectura té la seva frase («La lògica de Galvani és aquesta», bloc 3; «La lògica de Volta és aquesta», bloc 4), i
  Galvani s'explica dins de la tradició del fluid nerviós, no com una ruptura. El 1797 es presenta com la resposta al
  repte de 1795 (bloc 5). Kuhn és **lectura nostra**, i el narrador ho diu: cap de les fonts llegides no parla de
  paradigmes per a aquest cas [F8, F18]. El debat Pera / Bresadola, i les crítiques a Kuhn, com a debat obert [F8,
  F18, F21]. La tercera resposta de Bresadola es presenta com «la que avui acceptem», no com un fet intemporal.
- **Fonts llegides críticament.** La llegenda del brou, com a llegenda que ja circulava el 1856 [F35] (bloc 2). El
  relat més net del *De viribus*, que subratlla l'atzar, davant dels quaderns [F7] (bloc 2). Les medalles com a
  decisions d'institucions, que donen autoritat, no com a experiments (blocs 6 i 9). El relat de la rehabilitació de
  Galvani, escrit per a un bicentenari, com a relat contrari al de la victòria de Volta i també de guanyadors [F9]
  (bloc 12). La prioritat de Salvà, com a reivindicació de prioritat amb autors i dates [F40, F41, F43, F46] (bloc 11).
- **Fets d'una sola font, atribuïts a la narració:** el repte de 1795 i la resposta de 1797 (Bresadola, F8); la frase
  de Banks (Bresadola, F8); Nicholson i les columnes del torpede (F24, i la influència, F8); el torpede de Galvani
  (F24); el nom d'òrgan com a arma en la disputa (Pancaldi, F22); el relat de Piccolino escrit per al bicentenari (F9);
  Salvà sense un sistema complet (Pérez Yuste, F41).
- **Paràfrasis noves de l'esborrany 2, totes amb aquell contingut a `fonts.md`:** la força nerviosa de 1782 [F7]; el
  fluid nerviós fet elèctric (`fonts.md`, «Historiografia», punt 6); el metall com a conductor (títol de l'opuscle de
  1794 [F8]; «només la condueix» és una deducció del model, dita com a tal, amb la frase que proposa `revisions/05-editor-guio.md`);
  l'experiment «crucial» de 1797 [F49]; el torpede de Galvani [F24]; el relat «més net» i l'atzar subratllat al *De
  viribus* [F7]; «com altres professors» [F13]; Galvani com a òrgans vius i Volta com a aparell físic, i la preferència
  inicial [F18]; el bicentenari [F9]; Janer, Suárez Saavedra i la fita de 2018 [F40, F43, F46]. **No s'han afegit**,
  perquè `fonts.md` no ho diu: què eren els esperits animals («una matèria molt subtil»), que cada científic pondera els
  criteris diferent (Kuhn), que Banks parlés en el discurs de la medalla, la capa humida entre els discs de la pila, la
  tercera resposta concreta de Bresadola, que Banks presidís la Royal Society, i la raó del canvi d'instrument de Salvà
  (F43 parla de l'ampolla de Leiden, no de la granota).
- **No es diu:** que la granota «va inventar» res; que Galvani va descobrir l'electricitat animal per casualitat o
  durant una tempesta; el 1771 de F39; qui va inventar la paraula «galvanisme» (F8 i F31 no hi coincideixen); la
  membrana ni els canals iònics (no surten a la fitxa de F8); Forster ni l'experiment de Newgate (tret per durada);
  que la carta de Volta «va acabar la controvèrsia»; que la medalla de 1801 decidís res.
- **Per al `localitzador`:** els noms dels personatges no es tradueixen a les línies `> **...:**`. Les cites de Volta
  a `guio-es.md` poden partir de Sallent [F47], dient-ho; a `guio-en.md`, traducció pròpia des del francès de F2 (no
  la de 1800 de F3, que no és independent). La d'Aldini, a `guio-en.md`, en l'anglès de 1803 tal qual [F16]. Les de
  Salvà, a `guio-es.md`, en el castellà de F42 tal qual. *De viribus electricitatis in motu musculari* es queda en
  llatí. «Anguila tremoladora» no es fa servir: «anguila elèctrica», com Sallent [F47].
- **Per al `revisor-visual`:** marques d'imatge: **Gravat** (arxiu de domini públic animat), **IA** (dibuix animat de
  l'estil del canal; les recreacions es presenten com a tals) i **Codi** (mapa, esquema o línia de temps). Rètols sense
  paraules quan es pugui; si cal text, en anglès. Colors vius del vídeo: **verd granota** (la lectura de Galvani, la
  granota, l'electricitat animal) i **blau elèctric** (la lectura de Volta, els metalls, la pila). Objectes que tornen,
  sempre del mateix color: la granota (verd granota), l'arc de metall (sèpia amb les puntes blau elèctric), l'ampolla
  de Leiden (vidre crema amb el tap verd granota), la pila (discs crema i sèpia alternats, amb un fil blau elèctric),
  el torpede (sèpia amb columnes crema), la medalla Copley (crema i sèpia: `fonts.md` no en diu el metall) i la
  medalla d'or de 1801 (or). Galvani té retrat de domini públic però **no
  parla**: sempre amb la boca tancada. Volta i Aldini parlen amb retrat d'època (mandíbula de paper, `guia-visual.md`,
  5b). Si Salvà no té retrat lliure, parla **sense boca**, amb una targeta amb el seu nom, com Biada al 004.
  **Imatges a buscar per a `imatges.md`** (l'`investigador`): làmines del *De viribus* de 1791 [F30]; retrats de
  Galvani, Volta, Aldini i Salvà de domini públic; la làmina de l'aparell i la portada en anglès de l'article de 1800 a
  les *Philosophical Transactions* [F5, F6]; la pàgina de *Household Words* de 1856 [F35]; un gravat del segle XVIII
  d'un torpede; la portada del llibre d'Aldini de 1803 i, si n'hi ha, les seves làmines [F16]; gravats de l'Institut
  de Ciències de Bolonya, de la Universitat de Pavia, de l'Institut de França i de la seu de la Reial Acadèmia de
  Ciències i Arts de Barcelona (segle XIX). Cap imatge de cossos al bloc 10.
- **Etiqueta de YouTube («Contingut alterat o sintètic»):** no cal si els retrats s'animen amb la mandíbula de paper
  i no de manera realista. Les recreacions (la cuina de la llegenda, el jurament de 1798, la sessió de París, el telègraf de Salvà) són en
  estil dibuix i porten el rètol «RECONSTRUCTION».

| Bloc | Inici | Tema | Fonts principals |
| --- | --- | --- | --- |
| 1 | 0:00 | Ganxo: una granota, dues lectures | F7, F8, F11, F14 |
| 2 | 0:30 | La llegenda i els quaderns | F7, F11, F13, F35, F36 |
| 3 | 1:29 | Una petita ampolla de Leiden | F7, F8, F9, F11, F13, F36, F48 |
| 4 | 2:28 | La granota com a detector | F7, F8, F12, F14, F25, F26 |
| 5 | 3:06 | Experiments que no decideixen | F7, F8, F24, F49 |
| 6 | 3:54 | Londres fa d'àrbitre | F8, F12 |
| 7 | 4:18 | Jurar o no jurar | F13, F15, F49, F51 |
| 8 | 4:44 | L'òrgan elèctric artificial | F1, F2, F4, F5, F8, F10, F22, F24, F25, F42, F47 |
| 9 | 5:52 | París, 1801 | F12, F13, F49, F50 |
| 10 | 6:18 | La pila a favor de Galvani | F2, F15, F16, F47 |
| 11 | 7:00 | Salvà, a Barcelona | F40, F41, F42, F43, F44, F45, F46 |
| 12 | 8:21 | Qui tenia raó? | F8, F9, F11, F17, F18, F20, F38 |
| 13 | 9:43 | Una lectura amb Kuhn | F8, F18, F21 |
| 14 | 10:34 | Tancament | F8, F16, F42 |

Indicacions visuals generals (vegeu `guia-visual.md`): cada escena indica si es fa amb **Codi** (escenaris, mapes,
esquemes), amb **IA** (personatges i recreacions, sempre presentades com a tals) o amb un **Gravat** de domini públic
de `imatges.md`. Text a la pantalla sense paraules sempre que es pugui: el vídeo té tres pistes d'àudio.

---

<!--
  Format obligatori: el llegeix eines/veu/generar_veu.py.
  - Cada bloc comença amb «## N. Títol (m:ss)», amb un sol temps.
  - Dins de cada bloc, **Narració** (el que diu la veu), després **Imatge** i **Fonts**.
  - Les marques de font [F4] o [F1, F3] es treuen soles abans de generar la veu.
  - Una línia «> **Alessandro Volta:** «...»» la diu la veu del personatge, segons «Veus dels personatges».
  - Regla 8: cap títol ni frase afegeix detalls que no siguin a la font.
-->

## 1. Una granota, dues lectures (0:00)

**Narració**

Una pota de granota, sobre una taula. Un arc de metall toca el nervi i el múscul. La pota es contrau [F7, F11].

Dos homes miren aquest moviment. El primer hi veu una electricitat que ve de l'animal [F11]. El segon hi veu una
electricitat que ve dels metalls. Per a ell, la granota només fa de detector [F8, F14].

Durant anys, cada experiment de l'un, l'altre el llegeix a la seva manera [F8].

Si els fets no decideixen, què ho decideix?

**Imatge**

- (0-5 s) **IA**: una pota de granota dibuixada, verd granota, sobre una taula de fusta; un arc de metall, sèpia amb
  les puntes blau elèctric, baixa i la toca. La pota s'estira i s'arronsa amb un moviment elàstic.
- **IA**: dues siluetes dibuixades, una a cada costat de la taula, miren la mateixa pota. Sobre la de l'esquerra
  s'encén un fil verd que surt de la granota; sobre la de la dreta, un fil blau que surt de l'arc.
- **Codi**: la pota es converteix en una agulla d'instrument que es mou sobre una escala, al costat de la silueta de
  la dreta. Sense rètol.
- **Codi**: una línia de temps sense paraules, de «1791» a «1800», amb fletxes verdes i blaves que van i tornen.
- **Codi**: la pregunta s'entén per la imatge: una balança dibuixada amb la granota a cada plat, que no es mou. Un
  signe d'interrogació.

**Fonts**

[F7, F11] (contraccions de les potes amb arcs de metall); [F11] (electricitat animal, pròpia dels éssers vius);
[F8, F14] (per a Volta, la causa és el contacte entre metalls diferents i la granota és «només un detector»); [F8]
(cada experiment presentat com a decisiu, l'altre el llegeix a la seva manera: enfocament 1 de `fonts.md`, sobre F8).
La pregunta és el fil del vídeo, no un fet. Els noms es diuen al bloc 2 i al 4.

## 2. La llegenda i els quaderns (0:30)

**Narració**

El primer home és Luigi Galvani, metge i anatomista de Bolonya [F11, F13]. Fa carrera a l'Institut de Ciències de la
ciutat, amb l'ajut del sogre [F13].

Una llegenda diu que tot va començar amb un brou de granota per a la seva dona, malalta. El 1856, una revista de
Charles Dickens ja l'explica com una cosa sabuda [F35].

Els quaderns de Galvani expliquen una altra història: des del 1780, anys d'experiments amb l'electricitat de les
màquines, de l'atmosfera i dels metalls [F7].

El setembre de 1786, unes potes penjades amb ganxos de llautó en una barana de ferro es contrauen quan el ganxo toca el
ferro [F7, F36]. Els quaderns hi anomenen un nebot, Camillo, i no Galvani. El llibre que publicarà després ho
explica de manera més neta, i hi subratlla l'atzar [F7].

Segons Marco Piccolino, que ha estudiat aquests quaderns, algunes observacions van ser per atzar. El programa de
recerca, no [F7].

**Imatge**

- **Gravat**: retrat de Galvani de domini públic, amb la boca tancada. Rètol: «LUIGI GALVANI, BOLOGNA».
- **Gravat**: l'Institut de Ciències de Bolonya (a buscar). Rètol: «1765».
- **IA**: recreació en estil dibuix d'una cuina del segle XVIII amb un bol fumejant; la imatge té la vora esquinçada,
  com un paper vell, i el rètol «LEGEND». Sense cara per a la dona.
- **Gravat**: la pàgina de *Household Words* de 1856 [F35], la càmera hi passa per sobre. Rètol: «1856».
- **Codi**: un quadern dibuixat que s'obre i passa fulls; a cada full, una icona: una màquina electrostàtica, un núvol
  amb un llamp, un arc de metall. Rètols: «1780», «SEPT. 1786».
- **Gravat**: la làmina del *De viribus* amb les potes penjades a la barana (F30, a buscar). Les potes, acolorides de
  verd granota, es mouen un instant. El cel, sense llamps.
- **IA**: al marge del quadern, un nom escrit a mà que s'il·lumina, amb el rètol «CAMILLO».
- **Codi**: el quadern, ple de ratllades i notes, al costat del llibre imprès, net i ordenat. Sobre el llibre, un dau
  dibuixat. Rètols: «NOTEBOOK», «BOOK».
- **Codi**: el dau es fa petit i el quadern creix.

**Fonts**

[F11, F13] (metge i anatomista de Bolonya, 1737-1798); [F13] (Istituto delle Scienze, Accademia el 1765, el sogre
Domenico Gusmano Galeazzi li obre la carrera); [F35] (*Household Words*, 1856: la dona malalta, el brou de granota,
explicat com a cosa coneguda; prova que la llegenda circulava, no que sigui certa); [F7] (6-11-1780; electricitat
artificial; atmosfèrica des de l'abril de 1786, sense el mes a la narració; metalls des del setembre de 1786; la barana
del balcó i el nebot Camillo als protocols, P.7-8; el relat del *De viribus* és més «net» que els protocols, P.7-8;
Galvani mateix subratlla la casualitat al *De viribus*, `fonts.md`, «Afirmacions dubtoses», amb [F7]; Piccolino accepta
l'atzar d'algunes observacions i nega l'atzar del programa, revisions/01, punt 15); [F36] (ganxos de llautó i barana
de ferro). «Que ha estudiat aquests quaderns»: Piccolino reconstrueix la cronologia a partir dels quaderns [F7]; no se
li diu «historiador» (revisions/04, canvi 7). No es diu «durant una tempesta» ni «la meva dona o un altre»
(revisions/02, condició 7).

## 3. Una petita ampolla de Leiden (1:29)

**Narració**

Per explicar com un nervi fa moure un múscul, els metges del segle divuit parlaven d'un fluid nerviós o d'esperits animals [F9].

Galvani treballa dins d'aquesta tradició: el 1782 ja escriu sobre la força nerviosa [F7]. La seva proposta és que aquest
fluid és elèctric. El teixit animal té una electricitat pròpia: l'electricitat animal [F7, F9, F11].

El seu model és l'ampolla de Leiden, un pot de vidre que acumula càrrega elèctrica i la descarrega de cop. Proposa, com
a hipòtesi, que la fibra muscular sigui una mena de petita ampolla de Leiden, i el múscul sencer, una bateria
d'ampolles [F48]. Ho llegim en una traducció alemanya de 1894 [F48].

Del seu model se'n dedueix una lògica. Si el múscul és com una ampolla carregada, l'arc de metall no fa
l'electricitat: només la condueix. Galvani mateix en diu «arc conductor» [F8, F36, F48].

Galvani ho publica en llatí el 1792, al *De viribus electricitatis in motu musculari* [F8, F13].

**Imatge**

- **IA**: un cos humà esquemàtic, en estil dibuix, amb nervis com a tubs sèpia; una boira crema hi circula. Rètol:
  «ANIMAL SPIRITS».
- **Codi**: el quadern del bloc 2 s'obre en una pàgina amb el rètol «1782»; la boira crema del nervi hi entra.
- **IA**: la boira es converteix en petites espurnes verd granota que corren pel nervi fins a la pota de la granota.
  Rètol: «ANIMAL ELECTRICITY».
- **Gravat**: una ampolla de Leiden d'un gravat del segle XVIII (a buscar). Després, **IA**: la mateixa ampolla en
  dibuix, vidre crema amb el tap verd granota, que s'omple i fa una espurna.
- **Codi**: una fibra muscular dibuixada es converteix en una ampolla petita; moltes fibres, en una fila d'ampolles.
  Rètols: «HYPOTHESIS», «GERMAN TRANSLATION, 1894».
- **IA**: l'arc de metall del bloc 1 toca la fila d'ampolles; les espurnes verdes surten del múscul i passen per l'arc,
  com per un fil. Rètol: «CONDUCTOR».
- **Gravat**: portada del *De viribus* [F30], amb el títol llatí a la vista. Rètol: «1792».

**Fonts**

[F9] (fisiologia del segle XVIII: «esperits animals»; «fluid nerviós», `fonts.md`, «Historiografia», punt 6); [F7]
(memòria de 1782 sobre la «força nerviosa»); [F7, F9, F11] (electricitat animal, pròpia dels teixits; que és el fluid
nerviós fet elèctric és la lectura de `fonts.md`, «Historiografia», punt 6, i no la de «treure» els esperits animals
de F9: revisions/03, canvi 8, i revisions/04, canvi 4); [F48] (hipòtesi de la fibra muscular com a «petita ampolla de
Leiden» i del múscul com una «bateria» d'ampolles, p. 46 / [396]; traducció de 1894; el llatí no s'ha vist); [F8,
F36, F48] (la lògica: l'ampolla de Leiden és l'instrument amb què Galvani explica la granota, F36, F48; el metall com a
conductor ve del títol del seu opuscle de 1794, *Dell'uso e dell'attività dell'arco conduttore*, F8; que l'arc
«només la condueix» és una deducció del model i es diu com a tal (revisions/05-editor-guio.md, canvi 1; revisions/04, canvi
4); [F8, F13] (el volum porta la data de 1791 i surt a començaments de 1792, F8; F13 diu que el publica el 1791: la
narració dona l'any en què surt, segons F8). «Del segle divuit» situa la fisiologia de F9 («fisiologia del segle
XVIII», `fonts.md`, «Historiografia», punt 6). La descripció de l'ampolla de Leiden és de vocabulari. No s'explica què eren els esperits animals: `fonts.md` no
ho diu (la proposta «una matèria molt subtil» de revisions/04 no s'ha aplicat). Enlloc «ampolla de Leiden animal»
(revisions/02, condició 3).

## 4. La granota com a detector (2:28)

**Narració**

El segon home és Alessandro Volta, catedràtic de física experimental a Pavia des del 1778 [F12, F25].

El març de 1792, Volta repeteix els experiments de Galvani [F8, F26]. Primer l'elogia en una memòria. En poques
setmanes, canvia d'idea [F8].

El novembre en escriu una altra, adreçada a Giovanni Aldini, el nebot de Galvani [F8]. Hi diu que els
metalls diferents són els motors de l'electricitat, i que els òrgans de l'animal hi són passius [F8].

La lògica de Volta és aquesta. Si l'electricitat neix del contacte entre dos metalls diferents, la granota no la
produeix: només la deixa veure. És un detector [F7, F8, F14].

**Imatge**

- **Gravat**: retrat de Volta de domini públic, amb la boca tancada mentre parla el narrador. Rètol: «ALESSANDRO VOLTA,
  PAVIA».
- **Gravat**: la Universitat de Pavia (a buscar). Rètol: «1778».
- **Codi**: un calendari de 1792 que passa fulls. Al maig, una icona de mans que aplaudeixen; unes setmanes després,
  la icona gira. Rètols: «MARCH 1792», «MAY 1792».
- **Codi**: un sobre dibuixat surt de Pavia cap a Bolonya en un mapa del nord d'Itàlia. Rètols: «24-11-1792»,
  «ALDINI».
- **IA**: l'arc de metall del bloc 1 es parteix en dos metalls diferents; on es toquen, surt un fil blau elèctric que
  passa per la granota. La granota no fa res: només es mou quan el fil hi passa. Rètol: «DETECTOR».

**Fonts**

[F12, F25] (càtedra de física experimental a Pavia el 1778); [F8, F26] (llegeix el *Commentarius* el març de 1792);
[F8] (repeteix els experiments el març; *Memoria prima* del 5-5-1792, que elogia la descoberta; canvi d'idea en poques
setmanes; *Memoria terza* del 24-11-1792 adreçada a Aldini, nebot de Galvani: els metalls diferents són «motors» i els
òrgans animals hi són passius); [F8, F14] (la granota, «només un detector»; `fonts.md`, «Fets segurs», també F42);
[F7] (el 1792 Volta fa servir la granota per detectar l'«electricitat metàl·lica», P.14).

## 5. Experiments que no decideixen (3:06)

**Narració**

Galvani respon amb experiments sense metall. El 1794, en un opuscle sense signar, obté contraccions només fent tocar
el múscul i el nervi [F7, F8].

El desembre de 1795, segons l'historiador Marco Bresadola, Volta repta els seus adversaris: que facin contraure una
granota amb conductors tots del mateix tipus. És a dir, sense cap diferència entre les coses que es toquen [F8].

Segons Bresadola, Galvani hi respon el 1797, en unes memòries a Spallanzani, amb un experiment que vol decisiu [F8,
F49]. Connecta el nervi d'una granota amb el nervi d'una altra. Nervi amb nervi. I hi ha contracció
[F7, F8].

També estudia el torpede, un peix que fa descàrregues elèctriques, i el fa servir per defensar la seva tesi [F8, F24].

Volta no veu cap motiu per canviar d'interpretació [F8].

**Imatge**

- **IA**: la granota verd granota sense cap arc de metall: el nervi es corba i toca el múscul; la pota es mou. Rètols:
  «APRIL 1794», «NO METAL».
- **Gravat**: portada de l'opuscle anònim de 1794 (a buscar). Si no se'n troba, **Codi**: un full dibuixat amb el
  lloc de l'autor en blanc. Rètol: «ANONYMOUS».
- **Codi**: un guant de repte dibuixat cau sobre la taula; al costat, dos conductors iguals, del mateix color. Rètol:
  «DEC. 1795».
- **IA**: dues granotes, una al costat de l'altra; el nervi de la primera toca el nervi de la segona, verd amb verd, i
  les dues potes es mouen. El guant de repte, a terra. Rètol: «1797».
- **Gravat**: un torpede d'un gravat del segle XVIII (a buscar), sèpia amb columnes crema; una espurna verd granota
  en surt cap a la granota. Rètol: «TORPEDO».
- **Codi**: la balança del bloc 1 torna: cada experiment cau a un plat i la balança no es mou.

**Fonts**

[F7, F8] (abril de 1794, *Dell'uso e dell'attività dell'arco conduttore*, anònim; contracció per contacte múscul-nervi
sense metall); [F8] (repte de Volta del desembre de 1795, en paràfrasi atribuïda a Bresadola; «És a dir…» explica
«conductors tots del mateix tipus»; la cita no és apta per a la veu, revisions/02, condició 4); [F8] (el repte de 1795
i la resposta de Galvani de 1797 a la mateixa pàgina, p. 11, i `fonts.md`, «Dues veus que es contraposen»: el guió no
en parafraseja la frase de Galvani, que no és apta); [F49] (el 1797 Galvani escriu a Spallanzani per proposar un
experiment «crucial»); [F7, F8] (contacte entre el nervi d'una granota i el d'una altra; F8 en dona el mes, setembre);
[F8, F24] (el torpede el 1797; F24: Galvani el fa servir per defensar les seves tesis); [F8] (Volta no canvia
d'interpretació, p. 14). El compromís proposat i retirat per tots dos [F8, p. 23-24] s'ha tret per durada. Spallanzani, sense «científic» (revisions/04,
canvi 11). No es diu per què l'opuscle és anònim ni com el va explicar Volta: `fonts.md` no ho diu.

## 6. Londres fa d'àrbitre (3:54)

**Narració**

Abans, el 1794, la Royal Society de Londres havia donat a Volta la medalla Copley [F8, F12].

Joseph Banks ho justifica amb una frase que cita Bresadola: al professor Volta li va correspondre el mèrit de sotmetre
a aquesta prova l'experiment del seu compatriota [F8].

La frase no diu qui té raó. Diu qui ha posat a prova l'experiment de l'altre.

**Imatge**

- **Gravat**: la seu de la Royal Society o un gravat de les seves sessions del segle XVIII (a buscar). Rètol:
  «ROYAL SOCIETY, LONDON».
- **Codi**: una medalla dibuixada, en crema i sèpia (`fonts.md` no en diu el metall), que gira i cau sobre un mapa
  d'Europa, damunt de Pavia. Rètol: «COPLEY MEDAL, 1794».
- **Gravat**: retrat de Joseph Banks de domini públic, amb la boca tancada (no parla: la frase la diu el narrador).
  Rètol: «JOSEPH BANKS».
- **Codi**: dues fletxes: una surt de Bolonya amb una granota verda («EXPERIMENT»), l'altra surt de Pavia amb una lupa
  blava («TEST»). Cap de les dues no arriba a una corona.

**Fonts**

[F8, F12] (medalla Copley a Volta, 1794); [F8] (frase de Banks, p. 39: «To Professor Volta was reserved the merit of
bringing his countryman's experiment to this test»; traducció pròpia; la diu el narrador, atribuïda a Bresadola,
revisions/02, condició 4). No es diu que la frase sigui del discurs de la medalla ni se'n dona la data: `fonts.md` no
ho diu (revisions/03, canvi 24). La darrera frase és lectura del guió sobre la cita, com demana `fonts.md` («citar-la
tal qual»).

## 7. Jurar o no jurar (4:18)

**Narració**

Després de la invasió napoleònica, Bolonya passa a una república nova, la Cisalpina [F13, F51].

El 1798 s'exigeix als funcionaris un jurament de fidelitat a la república [F49]. Galvani s'hi nega, com altres
professors. Segons la Universitat de Bolonya, perquè considera que la constitució és irreligiosa [F13]. Perd els
càrrecs [F13, F49].

Segons els historiadors, Volta sí que jura [F15, F49].

Galvani mor pocs mesos després, el 4 de desembre de 1798, a Bolonya [F51].

**Imatge**

- **Codi**: mapa del nord d'Itàlia: una taca nova s'estén sobre Bolonya, Milà i Pavia. Rètol: «CISALPINE REPUBLIC».
- **IA**: una taula amb un llibre obert i una mà alçada; davant de la taula, una filera de siluetes de professors.
  Algunes, i Galvani entre elles, no alcen la mà. Rètols: «1798», i petit, «RECONSTRUCTION».
- **IA**: el llibre obert de la constitució i, al costat, una creu petita; entre tots dos, una línia que es trenca.
  Sense rètol.
- **Gravat**: el retrat de Galvani del bloc 2, amb la boca tancada; al costat, una clau i una toga que s'esvaeixen.
- **Codi**: el retrat de Volta del bloc 4 amb una mà alçada. Rètol: «OATH». Sense data: les fonts no diuen el dia.
- **Codi**: el retrat de Galvani es queda sol, en sèpia. Rètol: «4-12-1798».

**Fonts**

[F13] (invasió napoleònica; Galvani es nega a jurar la constitució de la República Cisalpina «juntament amb altres
professors», perquè la considera irreligiosa; apartat dels càrrecs); [F51] (mort el 4-12-1798 a Bolonya, «République
cisalpine»); [F49] (el 1798 Bonaparte exigeix el jurament als funcionaris; Galvani s'hi nega «à la différence de
Volta» i perd la plaça); [F15, F49] (el jurament de Volta, atribuït, revisions/02, condició 5). La guàrdia de Volta a la Legione Pavese
[F50] s'ha tret per durada. Res de 1796, ni de la readmissió, ni de pobresa, ni del
jurament d'Aldini, ni de la casa on mor (revisions/02, condicions 5 i 6).

## 8. L'òrgan elèctric artificial (4:44)

**Narració**

Cap al 1797, Volta llegeix un article de William Nicholson sobre l'òrgan del torpede. Està fet de centenars de
columnes primes, i Nicholson s'imagina una màquina que l'imiti [F24]. Segons Bresadola, l'article influeix en Volta
[F8].

A finals de 1799, Volta construeix un aparell nou, el que avui en diem la pila [F10, F25]. És una columna de discs de
plata i de zinc, alternats i humits, que dona un corrent continu: un corrent que no s'atura [F4, F5].

El 20 de març de 1800 ho explica a Joseph Banks en una carta en francès, que es llegeix a la Royal Society [F1, F10,
F47]. Hi diu, en traducció nostra [F2, F47]:

> **Alessandro Volta:** «El voldria anomenar òrgan elèctric artificial.» [F2, F47]

El compara amb l'òrgan elèctric natural del torpede i de l'anguila elèctrica [F2, F47]. I diu de l'aparell [F2, F47]:

> **Alessandro Volta:** «Gaudiria d'una càrrega que no s'esgota, d'una acció o impuls perpetu sobre el fluid elèctric.» [F2, F47]

«Fluid elèctric» és una expressió de l'època [F2].

L'aparell de l'home que negava l'electricitat animal es
presenta com la imitació d'un animal [F2, F8, F42]. Segons l'historiador Giuliano Pancaldi, el nom d'òrgan li serveix en
la disputa [F22].

**Imatge**

- **Gravat**: el torpede del bloc 5; la càmera hi entra i l'òrgan es descompon en columnes crema. Rètol:
  «NICHOLSON, 1797».
- **IA**: les columnes del peix es converteixen en una columna de discs crema i sèpia alternats, amb un fil blau
  elèctric. Rètols: «1799», «PILE».
- **Codi**: comparació: a l'esquerra, l'ampolla de Leiden fa una sola espurna i es buida; a la dreta, la pila fa córrer
  el fil blau sense parar. Rètols: «DISCHARGE», «CONTINUOUS CURRENT».
- **Gravat**: la portada de l'article a les *Philosophical Transactions* de 1800, amb el títol en anglès («On the
  Electricity excited by the mere Contact of conducting Substances of different Kinds») [F6]. **Cap línia del text
  francès en pantalla** (revisions/02, condició 1). Rètol: «20-3-1800».
- **Gravat**: el retrat de Volta del bloc 4, que parla (mandíbula de paper). Al costat, la làmina de l'aparell de
  l'article de 1800 (a buscar), sense cap text.
- **IA**: el torpede i la pila, l'un al costat de l'altre, amb el mateix ritme de pulsació. Sense rètol.
- **Codi**: un tub dibuixat ple d'un líquid blau que flueix d'un disc a l'altre. Rètol: «ELECTRIC FLUID».
- **IA**: una granota verda i, al costat, la pila blava amb forma de peix. El retrat de Volta mira la pila.

**Fonts**

[F24] (Nicholson, cap al 1797: l'òrgan del torpede fet de centenars de columnes primes; «especula» amb una màquina que
l'imiti: «s'imagina», revisions/03, opcional 17); [F8] (l'article de Nicholson influeix en el gir de Volta cap a la
pila a finals de 1799, p. 14); [F10, F25] (finals de 1799; F25: «pila di colonna»; «avui en diem la pila» no diu qui va
posar el nom, que F26 atribueix als francesos); [F5] (plaques de plata i zinc, humides, que donen un corrent continu;
la capa humida entre parell i parell no és a `fonts.md`: revisions/03, opcional 16, pendent de l'`investigador`); [F4]
(corrent continu; no es diu «primera» a la narració; «un corrent que no s'atura» és de vocabulari); [F1, F10, F47] (carta
del 20-3-1800 en francès a Banks, llegida a la Royal Society el 26-6-1800; la data de lectura no es diu, per durada); [F2, F47] (les dues cites de Volta, traducció pròpia des del
francès de F2 contrastada amb Sallent: «querría llamarle órgano eléctrico artificial»; «gozaría, por tanto, de una
carga indefectible, de una acción, o impulso perpetuo»; el condicional «gaudiria» és de Sallent, revisions/03, canvi
5; la comparació amb el torpede i l'anguila elèctrica, «anguille tremblante», en paràfrasi del narrador); [F2] (el
«fluide électrique» com a expressió de l'època: `fonts.md`, «Historiografia», punt 6); [F2, F8, F42] (Volta rebutja l'electricitat animal: «prétendue», F2; els
òrgans animals, passius, F8; «després rebutja l'electricitat animal», F42; «l'home que negava» no dona cap propòsit a
la pila, revisions/03, canvi 6, i revisions/04, canvi 10); [F22] (Pancaldi: el nom li serveix en la disputa). La frase
«Galvani havia fet servir el torpede a favor seu» (revisions/03, opcional 15) no s'ha posat per durada: el bloc 5 ja
ho diu [F24]. No s'ha fet servir la frase d'obertura ni «que j'ai nommé» (revisions/02, condició 2).

## 9. París, 1801 (5:52)

**Narració**

El 7 de novembre de 1801, Volta presenta la pila a l'Institut de França, a París. Bonaparte hi és present [F50].
Després, Bonaparte proposa de donar-li una medalla d'or de l'Institut [F49, F50].

Vindran més honors: el 1809 el fan senador i el 1810, comte [F12, F50].

El mateix poder napoleònic que aparta Galvani premia Volta [F13, F49, F50]. Una medalla no és un experiment. Però dona
autoritat a qui la rep.

**Imatge**

- **Gravat**: l'Institut de França, a París (gravat de principis del segle XIX, a buscar). Rètol: «7-11-1801».
- **IA**: recreació en estil dibuix d'una sala amb bancs; al centre, la pila blava; en una cadira, una silueta amb el
  barret de dos becs, sense cara. Rètol petit: «RECONSTRUCTION».
- **Codi**: una medalla d'or dibuixada cau sobre el retrat de Volta. Rètol: «GOLD MEDAL».
- **Codi**: línia de temps amb dues icones: una toga de senador i una corona de comte. Rètols: «1809», «1810».
- **Codi**: mapa del bloc 7: una fletxa d'or va de París a Pavia; Bolonya queda en sèpia, amb el retrat de Galvani.
- **Codi**: la balança del bloc 1 torna; la medalla s'atura damunt del fiel i la balança tremola, però **no
  s'inclina**. Sense rètol.

**Fonts**

[F50] (sessió de l'Institut del 7-11-1801 amb Bonaparte present; Bonaparte proposa una medalla d'or de l'Institut;
senador 1809, comte 1810); [F49] (medalla d'or a proposta de Bonaparte); [F12] (honors posteriors; mateixa institució
que F11). La Legió d'Honor (1805) i la frase de Pancaldi sobre Napoleó [F22] s'han tret per durada; [F13, F49, F50] (el mateix poder: `fonts.md`, «Història
social»; «poder napoleònic» en lloc de «règim», perquè el 1798 és la Cisalpina i el 1801 el Consolat, revisions/04,
opcional 3). El nom «pila» posat pels francesos [F26] s'ha tret per durada. Les dues darreres frases són lectura del
guió, no fets; la balança no s'inclina perquè cap font no diu que la medalla decidís la controvèrsia (revisions/03,
opcional 18).

## 10. La pila a favor de Galvani (6:18)

**Narració**

A la mateixa carta de 1800, Volta esmenta [F2, F47]:

> **Alessandro Volta:** «La pretesa electricitat animal de Galvani.» [F2, F47]

Però el principal defensor de Galvani, el seu nebot Giovanni Aldini, no ho accepta [F15]. Defensa el galvanisme, el nom
que es dona a aquests fenòmens [F15, F16].

El 1803 publica a Londres un llibre en anglès, traduït d'un manuscrit seu en francès. En traduïm el que diu de la pila
de Volta [F16]:

> **Giovanni Aldini:** «En lloc de destruir el principi del galvanisme, tendeix més aviat a sostenir-lo amb força.» [F16]

Per a Volta, la pila demostra que l'electricitat ve dels metalls. Per a Aldini, la mateixa pila sosté el galvanisme
[F2, F16]. Passa el mateix que amb la granota.

**Imatge**

- **Gravat**: el retrat de Volta, que parla (mandíbula de paper). Al costat, la granota verd granota amb un signe
  d'interrogació. Cap text francès.
- **Gravat**: retrat d'Aldini de domini públic (a buscar). Mentre parla el narrador, boca tancada. Rètol: «GIOVANNI
  ALDINI».
- **Codi**: un arbre de família dibuixat: Galvani i, a sota, Aldini, amb una línia verd granota. Rètol: «NEPHEW».
- **Gravat**: portada del llibre d'Aldini de 1803 [F16], en anglès. Rètol: «LONDON, 1803».
- **Gravat**: el retrat d'Aldini, que parla. Al costat, la pila blava amb un fil verd que en surt: els dos colors del
  vídeo junts per primera vegada.
- **Codi**: la pila al centre de la balança del bloc 1: un fil blau cap al plat de Volta, un fil verd cap al d'Aldini.

**Fonts**

[F2, F47] (la cita de Volta, «la prétendue électricité animale de Galvani», traducció pròpia; Sallent: «la pretendida
electricidad animal de GALVANI»; «pretesa» per «prétendue», com proposa `fonts.md`); [F15] (Aldini, 1762-1834, nebot
de Galvani, principal defensor del galvanisme; demostracions amb cossos d'ajusticiats a Bolonya i a Londres); [F16]
(*An Account of the Late Improvements in Galvanism*, Londres, 1803; traducció d'època d'un manuscrit en francès; Prop.
XVII, p. 47-48; traducció pròpia). **Els experiments sobre el cos de Forster i la cita «the left eye actually opened» [F16, p.
191-193] s'han tret per durada**: el bloc ja mostra la pila a favor de Galvani amb la cita de la Prop. XVII. La definició de galvanisme és de
vocabulari; no es diu qui va inventar la paraula. La darrera frase és lectura del guió.

## 11. Salvà, a Barcelona (7:00)

**Narració**

A Barcelona, el metge Francesc Salvà i Campillo dirigeix la secció d'electricitat de la Reial Acadèmia de Ciències i
Arts [F44, F45].

El 1800 presenta a l'Acadèmia una memòria sobre el galvanisme [F41, F42, F45]. Segons l'Enciclopèdia Catalana i
l'estudiós Jesús Sánchez Miñana, no està ni amb l'un ni amb l'altre: ni amb Galvani ni amb Volta [F42, F45].

El 14 de maig hi afegeix una proposta: un telègraf galvànic, amb potes de granota com a receptor [F42, F44]. Segons
la transcripció de Sánchez Miñana, i en traducció nostra, en dona la raó [F42]:

> **Francesc Salvà:** «Les granotes són animals de poc preu, que es mantenen vives en una olla més de dos mesos.» [F42]

El febrer de 1804, en una altra memòria, la font d'electricitat és ara la pila de Volta. I el receptor és aigua dins
d'un tub de vidre, on el corrent fa bombolles [F40, F41, F42]. Salvà en descriu una de les puntes [F42]:

> **Francesc Salvà:** «La que ve del zinc es cobreix de bombolletes de gas hidrogen.» [F42]

Més tard, se'l reivindica com un dels primers a pensar un telègraf elèctric: Joaquín Janer el 1838, Antonino Suárez
Saavedra el 1876 i una associació d'enginyers el 2018 [F40, F43, F46]. Són reivindicacions de prioritat
[F40, F46]. Segons Antonio Pérez Yuste, però, no hi ha proves clares que mostrés mai un sistema complet
[F41].

**Imatge**

- **Gravat**: la seu de la Reial Acadèmia de Ciències i Arts de Barcelona (gravat del segle XIX, a buscar). Rètol:
  «BARCELONA».
- **Gravat**: retrat de Salvà, si n'hi ha de domini públic (a buscar). Si no, **IA**: una targeta de paper d'època
  amb el nom «FRANCESC SALVÀ I CAMPILLO»; parla sense boca.
- **Codi**: la balança del bloc 1 amb Salvà al mig, i els retrats de Galvani i Volta als dos plats: no s'inclina cap a
  cap plat. Rètol: «1800».
- **IA**: recreació en estil dibuix: dos fils llargs que surten d'una taula i arriben a una pota de granota verd
  granota, que es mou. Rètols: «14-5-1800», «RECONSTRUCTION».
- **IA**: una olla de fang amb granotes dibuixades que hi treuen el cap, mentre parla Salvà.
- **Codi**: la pila blava del bloc 8 connectada a un tub de vidre amb aigua; a la punta que ve del zinc pugen
  bombolletes. Rètols: «FEB. 1804», «H₂».
- **Codi**: la pota de granota i el tub, l'un al costat de l'altre, com dos instruments sobre la mateixa taula; la mà
  dibuixada de Salvà canvia l'un per l'altre. Cap dels dos no desapareix.
- **Codi**: línia de temps amb tres punts i els noms: «JANER, 1838», «SUÁREZ SAAVEDRA, 1876», «IEEE MILESTONE, 2018».
  Al final, un signe d'interrogació sobre un telègraf dibuixat a mitges.

**Fonts**

[F44, F45] (Salvà, metge; membre de l'Acadèmia de Ciències i Arts el 1786; dirigeix la secció d'electricitat, F45);
[F41, F42, F45] (memòria de 1800: F45 diu que la llegeix; F42, p. 9, que una memòria signada el 19-2-1800 no la va poder
llegir per malaltia; F41 la data el 19-2-1800: per això «presenta», revisions/03, canvi 4); [F42, F45] («eclèctic,
enmig dels dos adversaris», F45; «refutar tanto las teorías de Galvani como las de Volta», F42, p. 29; «no està ni amb
l'un ni amb l'altre», atribuït a les dues fonts, revisions/02, condició 8, i revisions/03, canvi 3); [F42, F44]
(*Adición* del 14-5-1800: telègraf galvànic amb potes de granota com a receptor); [F42] (cita de 1800, p. 29, traducció
pròpia des de la transcripció de Sánchez Miñana); [F40, F41, F42] (febrer de 1804: la pila de Volta i l'electròlisi de
l'aigua en un tub de vidre; sense dia); [F42] (cita de 1804, p. 31, traducció pròpia); [F46] (Janer, 1838, atribueix a
Salvà la idea d'aplicar el galvanisme a la telegrafia; Suárez Saavedra, 1876, primer divulgador internacional;
historiografia de la «prioritat»); [F40, F43] (fita de l'IEEE, novembre de 2018; F40 és el text de nominació, «per
defensar una prioritat»); [F41] (cap prova clara d'un sistema complet, p. 9). Res de «precursor» (línia editorial).
S'ha tret «De la granota de Galvani a les bombolles de la pila de Volta»: feia de Barcelona un veredicte a favor de
Volta (revisions/04, opcional 1). La raó del canvi que proposa aquell opcional no s'ha fet servir: F43 diu que Salvà
canvia l'**ampolla de Leiden** per la pila, no la granota. «H₂» és una fórmula, no una paraula.

## 12. Qui tenia raó? (8:21)

**Narració**

Qui tenia raó? El relat més habitual diu que les teories de Volta es van imposar [F11, F38]. Historiadors i
filòsofs en discuteixen.

Marcello Pera, que l'estudia des de la filosofia de la ciència, li va dedicar *La granota ambigua* el 1986 [F17,
F20]. Per a Pera, Galvani hi veia l'obra d'òrgans vius, i Volta, la d'un aparell físic. Però
les dues teories eren empíricament equivalents: explicaven igual de bé els fets coneguts. La primera preferència per
Volta no la van decidir regles de mètode clares, sinó una disputa dialèctica: una lluita d'arguments, en què guanya
qui convenç. Volta hi estava més ben armat, en part perquè compartia les idees metafísiques dominants [F18].

Bresadola no hi està d'acord. Per a ell, Galvani i Volta no vivien en dos mons irreconciliables, un de biològic i
un de físic. Compartien un mètode experimental i una visió de la natura [F8]. El dilema no es podia resoldre amb el saber
del segle divuit. La resposta que avui acceptem no és la de cap dels dos: és una tercera [F8].

En un article per al bicentenari de la mort de Galvani, Piccolino veu en la fisiologia posterior la prova que Galvani
tenia raó [F9]. És el relat contrari, i també pot ser un relat de guanyadors, a l'inrevés.

**Imatge**

- **Codi**: una corona dibuixada que cau sobre el retrat de Volta. Rètol: «THE USUAL STORY».
- **Codi**: la coberta d'un llibre dibuixada, sense reproduir l'original, amb la granota verd granota i un reflex
  blau. Rètols: «PERA», «1986».
- **Codi**: a l'esquerra, un òrgan viu verd; a la dreta, un aparell blau. Rètols: «LIVING ORGANS», «PHYSICAL
  APPARATUS».
- **Codi**: dues columnes de fets iguals, una verda i una blava, de la mateixa alçada. Rètol: «EQUIVALENT».
- **IA**: Volta i Galvani dibuixats, cara a cara, amb bafarades buides que s'empenyen; a Volta li creix una armadura de
  paper. Rètol: «DIALECTIC».
- **Codi**: els dos mons de l'esquerra i la dreta s'acosten fins a tocar-se: un mateix terra sota tots dos. Rètol:
  «BRESADOLA, 2008».
- **Codi**: un camí que es parteix en tres: verd, blau i un tercer en crema, que s'il·lumina al final d'una línia de
  temps que arriba fins avui. Rètol: «TODAY».
- **Codi**: una agulla d'instrument es mou sobre una fibra muscular dibuixada, al llarg d'una línia de temps.
  Sense noms.
- **Codi**: una revista dibuixada amb un pastís de dos-cents anys a la coberta. Rètol: «1998». La corona salta del
  retrat de Volta al de Galvani, i després queda suspesa entre tots dos.

**Fonts**

[F11, F38] (el relat habitual: «les teories de Volta es van imposar», F11; la pila «va donar la victòria», F38, que no
es fa servir com a font de fets); «historiadors i filòsofs»: Pera tracta el cas com a problema de filosofia de la
ciència [F20] (revisions/04, canvi 2); [F17] (Pera, *La rana ambigua*, Einaudi, 1986); [F18] (Galvani hi veia l'obra
d'òrgans biològics, i Volta, la d'un aparell físic; teories empíricament equivalents; la preferència **inicial** per
Volta no la van decidir regles metodològiques clares sinó una disputa dialèctica; Volta més ben armat, en part perquè
compartia les idees metafísiques dominants). La glossa de «dialèctica» és de vocabulari (revisions/03, canvi 9); [F8]
(Bresadola rebutja la lectura de Pera d'un xoc irreconciliable entre una mirada «electrobiològica» i una
«electrofísica»; mètode i visió de la natura compartits; el dilema no es podia resoldre amb el saber del segle XVIII;
«tertium datur», p. 24-25, 34; «la que avui acceptem» diu que és un judici des d'avui, revisions/04, canvi 3); [F9] (Piccolino,
article per al bicentenari de la mort de Galvani, *Brain Research Bulletin*, 1998: dos segles de recerca, de Matteucci
i Du Bois-Reymond a Hodgkin i Huxley, mostren que la idea de Galvani era encertada; «la fisiologia posterior» en
resumeix aquesta llista; mateix autor que F7). Matteucci i Du Bois-Reymond [F27, F28] i el llatí *tertium datur* [F8]
s'han tret de la narració per durada. «També pot ser un relat de guanyadors, a l'inrevés»
és lectura de `fonts.md` («Historiografia», punt 2), no d'una font. No es diu quina és la tercera resposta: la fitxa
de F8 no l'especifica (revisions/03, opcional 14, pendent de l'`investigador`).

## 13. Una lectura amb Kuhn (9:43)

**Narració**

Una lectura nostra: cap de les fonts que hem llegit no parla de paradigmes per a aquest cas [F8, F18].

Per a Thomas Kuhn, la ciència treballa dins de paradigmes: maneres de fer preguntes i de decidir què compta com a
prova. Dos paradigmes poden ser incommensurables: no es poden mesurar amb el mateix regle. Una de les formes és
metodològica: els criteris que tothom comparteix, com la precisió, la coherència o la simplicitat, no
basten per decidir entre dues teories [F21].

La tesi de Pera s'hi assembla: les regles de mètode no van decidir; va decidir la discussió [F18]. Bresadola rebutja
una altra idea, la més forta: que siguin dos mons irreconciliables [F8]. I alguns crítics de Kuhn sostenen que les
teories sí que es poden comparar [F21]. És un debat obert.

**Imatge**

- **Codi**: un rètol que apareix i es queda: «OUR READING».
- **Codi** (sense retrat de Kuhn, que té drets): dues ulleres dibuixades, una de lents verdes i una de lents blaves,
  que miren la mateixa granota. Rètol: «KUHN, 1962».
- **Codi**: dos regles de mesurar de colors diferents, verd i blau, amb divisions que no coincideixen. Rètol:
  «INCOMMENSURABLE».
- **Codi**: tres regles crema amb els rètols «ACCURACY», «CONSISTENCY», «SIMPLICITY», que les dues siluetes comparteixen;
  cap de les tres no arriba a decidir la balança.
- **Codi**: el nom «PERA» al costat de les tres regles; el nom «BRESADOLA» al costat dels dos mons del bloc 12, que es
  toquen. Una fletxa d'anada i tornada entre tots dos.
- **Codi**: un signe d'interrogació obert. Rètol: «OPEN DEBATE».

**Fonts**

[F8, F18] (cap de les dues fonts no fa servir «paradigma» per a aquest cas; la presentació de Pera no esmenta Kuhn:
`fonts.md`, «Historiografia», punt 5); [F21] (secció 4: tres menes d'incommensurabilitat; secció 4.1, metodològica: els
criteris compartits, precisió, coherència, abast, simplicitat i fecunditat, són massa imprecisos per decidir entre
teories; «no basten per decidir» diu el mateix sense el joc de paraules de «precisió… imprecisos», revisions/03,
opcional 20; secció 7, crítiques: la referència es pot mantenir i les teories es poden comparar: «alguns», no
«molts»). La definició de paradigma i d'incommensurabilitat («no es poden mesurar amb el mateix regle») és la de
`linia-editorial.md`. [F18] (Pera: no van decidir regles metodològiques clares, sinó la disputa); [F8] (Bresadola
rebutja l'oposició irreconciliable). Que Pera s'assembli a la incommensurabilitat metodològica i que Bresadola s'oposi
a la lectura forta dels «dos mons», i no a la metodològica, és lectura nostra (revisions/03, canvi 2, i revisions/04,
canvi 1); `fonts.md` («Historiografia», punt 5) encara diu que Bresadola s'hi oposa perquè compartien criteris, i
l'`investigador` ho hauria de corregir. No s'ha afegit que cada científic pot ponderar els criteris diferent
(revisions/04, canvi 1): `fonts.md` no ho diu. Tampoc la incommensurabilitat observacional (opcional de revisions/04):
per durada.

## 14. Tancament (10:34)

**Narració**

Una granota a Bolonya, una pila a Pavia, un llibre a Londres i un tub d'aigua a Barcelona. Quatre llocs, i la mateixa
pregunta: d'on ve aquesta electricitat? [F8, F16, F42]

Si la resposta que avui acceptem no era la de cap dels dos, què volia dir, cap al 1800, tenir raó? I qui ho decidia:
els experiments, les acadèmies o els governs?

**Imatge**

- **Codi**: quatre objectes a la mateixa alçada: la granota (verd granota), la pila (blava), la portada del llibre
  d'Aldini de 1803 i el tub amb bombolles. Cada un s'il·lumina quan la veu l'anomena. Rètols: «BOLOGNA», «PAVIA», «LONDON»,
  «BARCELONA».
- **Codi**: tres icones al voltant de la balança del bloc 1: una granota, una medalla, una mà alçada (el jurament). Un
  signe d'interrogació al fiel. Pausa de dos segons.
- Final del canal (18 s).

**Fonts**

[F8] (la granota llegida de dues maneres; la resposta d'avui és una tercera); [F16] (el llibre d'Aldini de 1803, a Londres: la pila a
favor del galvanisme); [F42] (Salvà, la granota i el tub). La pregunta final és el fil del vídeo, no un fet; «la resposta que
avui acceptem» segueix revisions/04, canvi 3. No s'anuncia el vídeo següent: `temes.md` encara no en té cap de triat.

---

## Canvis respecte de l'esborrany 1

**`revisions/03-editor-guio.md` (obligatoris):**

1. Bloc 12: «Per a Pera, Galvani hi veia l'obra d'òrgans vius, i Volta, la d'un aparell físic» [F18], i «Per a ell,
   Galvani i Volta no vivien en dos mons irreconciliables, un de biològic i un de físic» [F8]. Fusionat amb l'informe
   04, canvi 2.
2. Bloc 13: Bresadola ja no s'oposa a la incommensurabilitat metodològica, sinó a la idea més forta, «que siguin dos
   mons irreconciliables» [F8]. S'ha fet servir la formulació de l'informe 04, canvi 1, que és la més prudent; la frase
   «El que faltava era la resposta» no s'hi ha posat perquè ja la diu el bloc 12.
3. Bloc 11: «no està ni amb l'un ni amb l'altre: ni amb Galvani ni amb Volta» [F42, F45].
4. Bloc 11: «El 1800 presenta a l'Acadèmia una memòria» [F41, F42, F45].
5. Bloc 8: «I diu de l'aparell:» i Volta diu la frase sencera, amb el condicional: «Gaudiria d'una càrrega…» [F2, F47].
6. Bloc 8: «L'aparell de l'home que negava l'electricitat animal es presenta com la imitació d'un animal» [F2, F8, F42].
   **Contradicció amb l'informe 04, canvi 10** (que proposa «L'aparell amb què Volta defensa que l'electricitat ve dels
   metalls»): totes dues treuen el propòsit de la pila; s'ha triat la de l'editor perquè no diu per a què va servir
   l'aparell i les tres fonts diuen tal qual que Volta rebutja l'electricitat animal.
7. Bloc 5: «És a dir, sense cap diferència entre les coses que es toquen» i «Nervi amb nervi». La resposta de 1797
   s'atribueix a Bresadola («Segons Bresadola, Galvani hi respon el 1797») [F8], amb l'experiment que Galvani vol
   «crucial» [F49]. Sense «científic» (vegeu l'informe 04, canvi 11).
8. Bloc 3: Galvani dins de la tradició del fluid nerviós; «La seva proposta és que aquest fluid és elèctric» [F7, F9,
   F11]. Fusionat amb l'informe 04, canvi 4.
9. Bloc 12: «una disputa dialèctica: una lluita d'arguments, en què guanya qui convenç» [F18; glossa de vocabulari].
10. Bloc 11: la reivindicació té subjecte i noms: «Joaquín Janer el 1838, Antonino Suárez Saavedra el 1876 i una
    associació d'enginyers el 2018. Són reivindicacions de prioritat» [F40, F43, F46]. Fusionat amb l'informe 04,
    canvi 9, en versió curta per durada (fora «ho difon fora del país» i «fita commemorativa»; la fita és a la imatge).
11. Bloc 9: «Després, Bonaparte proposa de donar-li una medalla d'or de l'Institut» [F49, F50].

**`revisions/04-revisor-historiografic.md` (obligatoris):**

1. Bloc 13: «Dos paradigmes poden ser incommensurables: no es poden mesurar amb el mateix regle» (`linia-editorial.md`);
   «Una de les formes és metodològica»; els criteris compartits «no basten per decidir entre dues teories» [F21]; «La
   tesi de Pera s'hi assembla: les regles de mètode no van decidir; va decidir la discussió» [F18]; Bresadola rebutja
   la idea més forta [F8]; «alguns crítics». **No s'ha posat** «per si sols» ni que cada científic pondera els criteris
   diferent: `fonts.md` només diu que són «massa imprecisos per decidir» (F21, 4.1). La incommensurabilitat
   observacional (opcional) no hi és, per durada. Cal que l'`investigador` corregeixi `fonts.md`, «Historiografia»,
   punt 5, que encara diu que Bresadola s'oposa a Kuhn perquè compartien criteris.
2. Bloc 12: «Historiadors i filòsofs en discuteixen»; òrgans vius i aparell físic; «La primera preferència per Volta»;
   «un de biològic i un de físic» [F8, F18, F20].
3. Blocs 12 i 14: «La resposta que avui acceptem no és la de cap dels dos: és una tercera» [F8], i «Si la resposta que
   avui acceptem no era la de cap dels dos…». La frase final del bloc 12 («Per a Bresadola, la resposta no la tenia cap
   dels dos») s'ha tret: ara repetia l'anterior.
4. Bloc 3: «Galvani treballa dins d'aquesta tradició: el 1782 ja escriu sobre la força nerviosa» [F7] i «La lògica de
   Galvani és aquesta. Si el múscul és com una ampolla carregada, l'arc de metall no fa l'electricitat: la descarrega.
   Per a ell, el metall és un conductor» [F8, F36, F48]. **No s'ha posat** «una matèria molt subtil que corria pels
   nervis» ni la comparació amb el fil que buida l'ampolla: `fonts.md` no ho diu. Que l'arc «descarrega» l'ampolla és
   deducció del model: l'ha de confirmar el `verificador-fonts`, com demana l'informe. **Esborrany 3:** la frase s'ha
   substituït per la proposta de `revisions/05-editor-guio.md` («Del seu model se'n dedueix una altra lògica… només la
   condueix. Galvani mateix en diu «arc conductor»»), que no necessita cap font nova.
5. Bloc 5: el 1797 com a resposta al repte, atribuït a Bresadola [F8], i el torpede per defensar la seva tesi [F8, F24].
   **Contradicció parcial amb l'informe 03, canvi 7, i amb la condició 4 de revisions/02**: la proposta de l'informe 04
   parafraseja la pregunta de Galvani de 1797 («quina diferència entre conductors pot explicar, ara, la contracció?»),
   que és la cita no apta. S'ha triat la versió més prudent: no se'n parafraseja el contingut, només es diu que hi
   respon, amb un experiment que vol decisiu [F49]. «És el mateix teixit a les dues bandes» no s'ha posat; «Nervi amb
   nervi» (informe 03) diu el mateix.
6. Bloc 2: «El llibre que publicarà després ho explica de manera més neta, i hi subratlla l'atzar» [F7], i Piccolino
   «que ha estudiat aquests quaderns».
7. Blocs 2 i 12: Piccolino ja no és «l'historiador»; «En un article per al bicentenari de la mort de Galvani» [F9]; «i
   també pot ser un relat de guanyadors, a l'inrevés» (`fonts.md`, «Historiografia», punt 2).
8. Bloc 7: «Galvani s'hi nega, com altres professors» [F13].
9. Bloc 11: qui reivindica la prioritat i per què (canvi 10 de l'informe 03, a dalt).
10. Bloc 8: vegeu l'informe 03, canvi 6.
11. Bloc 5: «en unes memòries a Spallanzani», sense «científic».

**Opcionals aplicats:** informe 03: 12 («Abans, el 1794»); 13 (la frase de Banks partida, sense «discurs de la
medalla», que no és a `fonts.md`); 17 («s'imagina», «expressió»); 18 («Però dona autoritat a qui la rep»; la balança
tremola i no s'inclina); 19 (honors en paral·lel; «el que avui en diem la pila» al bloc 8); 20 («alguns crítics»; el joc
«precisió… imprecisos» desapareix amb el canvi 1 de l'informe 04); 21 (bloc 14: «Quatre llocs, i la mateixa pregunta:
d'on ve aquesta electricitat?»; **contradicció amb l'opcional 8 de l'informe 04**: s'ha triat la de l'editor, perquè
els quatre objectes no són «els mateixos fenòmens»); 22 (tots: «duren», «quaderns», «la font d'electricitat», «una de
les puntes», «l'estudia»); 23 («OATH» sense data; «ACCADEMIA» fora; la medalla Copley sense color de metall; una
imatge per a la constitució irreligiosa i per als altres professors); 24 (notes corregides). Informe 04: 1 (bloc 11:
fora «De la granota de Galvani a les bombolles…»; la imatge mostra un canvi d'instrument, no una granota que
desapareix; la raó de F43 no s'ha fet servir, perquè parla de l'ampolla de Leiden, no de la granota); 3 («El mateix
poder napoleònic»); 7 («un corrent que no s'atura»).

**Opcionals no aplicats:** informe 03: 14 i informe 04: 4 (la tercera resposta i la introducció de Pera: pendents de
l'`investigador`); 15 (el torpede de Galvani al bloc 8: per durada, i ja és al bloc 5); 16 (la capa humida: no és a
`fonts.md`). Informe 04: 2 (Volta F. R. S.: durada; que Banks presidís la Royal Society no té font); 3, segona part
(Àustria torna a donar un càrrec a Volta: durada); 5 (filosofia natural: durada); 6 (Humboldt: durada); 7, segona part
(definir el telègraf: és una paraula corrent).

**Retallat per durada** (els canvis obligatoris hi afegien unes 190 paraules): «Per entendre Galvani, cal entendre la
fisiologia del seu temps» i les dates 1789-1791 (bloc 3); «Durant anys, cada un fa experiments per demostrar que té
raó» (bloc 1); les dates d'abril de 1786 i de maig de 1792 (blocs 2 i 4); el compromís proposat i retirat (bloc 5); la
guàrdia de Volta a la Legione Pavese [F50] (bloc 7); la data de lectura de la carta (26-6-1800) (bloc 8); la Legió
d'Honor i la frase de Pancaldi sobre Napoleó [F22] (bloc 9); **l'experiment sobre el cos de Forster i la cita «L'ull
esquerre es va obrir de debò» [F16]** (bloc 10: Aldini queda amb una sola cita; la pila a favor de Galvani ja la diu
la primera); «De la granota de Galvani a les bombolles…» (bloc 11); Matteucci i Du Bois-Reymond [F27, F28] i
*tertium datur* (bloc 12; el rètol es queda a la imatge). Resultat: 1.645 paraules, per sota d'11 minuts de narració.
