# Guió 005: Volta contra Galvani. La mateixa granota, dues teories

Versió: esborrany 1 (23-12-2026).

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

Durada estimada: 10 min 59 s de veu catalana a 150 paraules per minut (1.648 paraules de narració, cites incloses:
1.570 del narrador i 78 dels personatges; recompte automàtic del text de la veu sense marques de font, amb
`extreure_blocs` d'`eines/veu/generar_veu.py`), més la intro (6 s), el final del canal (18 s) i la pausa de dos
segons del bloc 14: uns 11 min 25 s en total. Els temps d'inici de cada bloc són a 150 paraules per minut i
s'han de refer amb la veu.

Pregunta del vídeo: si una mateixa granota va servir per «demostrar» dues teories contràries, què va decidir qui
tenia raó? [F8, F18]

Veus dels personatges: Alessandro Volta = home-gran; Giovanni Aldini = home-mitja; Francesc Salvà = home-mitja

Per què aquests tipus: cap dels tres no és encara a `eines/veu/config.json` → `personatges`. Volta (nascut el 1745
[F12]) té 54 anys quan escriu la carta de 1800: és al límit entre `home-mitja` i `home-gran`; se li dona `home-gran`
perquè és el personatge de més edat i autoritat del vídeo i perquè així no comparteix veu amb Aldini al bloc 10, on
parlen tots dos. Aldini (1762-1834 [F15]) té uns 40 anys el 1803: `home-mitja`. Salvà (nascut el 1751 [F44, F45]) té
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
- **Línia editorial.** Vocabulari explicat la primera vegada: electricitat animal i fluid nerviós (bloc 3), ampolla de
  Leiden (bloc 3), detector (bloc 4), corrent continu i fluid elèctric (bloc 8), galvanisme (bloc 10), telègraf (bloc
  11), empíricament equivalents (bloc 12), *tertium datur* (bloc 12), paradigma i incommensurabilitat metodològica
  (bloc 13). Cap «s'equivocava», «guanya», «pare de» ni «precursor». La lògica de cada lectura s'explica abans de dir
  per què es va preferir l'altra (blocs 3 i 4, i després 12). Kuhn és **lectura nostra**, i el narrador ho diu: cap de
  les fonts llegides no parla de paradigmes per a aquest cas [F8, F18]. El debat Pera / Bresadola, i les crítiques a
  Kuhn, com a debat obert [F8, F18, F21].
- **Fonts llegides críticament.** La llegenda del brou, com a llegenda que ja circulava el 1856 [F35]. El relat
  «net» del *De viribus* davant dels protocols [F7]. Les medalles com a decisions d'institucions, no com a
  experiments (blocs 6 i 9). El relat de la rehabilitació de Galvani, com a relat contrari al de la victòria de Volta
  [F8, F9]. La prioritat de Salvà, com a reivindicació amb història [F40, F41, F43, F46].
- **Fets d'una sola font, atribuïts a la narració:** el repte de 1795 i el compromís retirat (Bresadola, F8); la frase
  de Banks (Bresadola, F8); Nicholson i les columnes del torpede (F24, i la influència, F8); Napoleó com a clau (Pancaldi, F22); la guàrdia de Volta
  a la Legione Pavese (Bianco, F50); Salvà sense un sistema complet (Pérez Yuste, F41).
- **No es diu:** que la granota «va inventar» res; que Galvani va descobrir l'electricitat animal per casualitat o
  durant una tempesta; el 1771 de F39; qui va inventar la paraula «galvanisme» (F8 i F31 no hi coincideixen); la
  membrana ni els canals iònics (no surten a la fitxa de F8); el dia de l'execució de Forster (17 o 18 de gener; es diu
  «el gener de 1803») ni la seva edat; que la carta de Volta «va acabar la controvèrsia».
- **Per al `localitzador`:** els noms dels personatges no es tradueixen a les línies `> **...:**`. Les cites de Volta
  a `guio-es.md` poden partir de Sallent [F47], dient-ho; a `guio-en.md`, traducció pròpia des del francès de F2 (no
  la de 1800 de F3, que no és independent). Les d'Aldini, a `guio-en.md`, en l'anglès de 1803 tal qual [F16]. Les de
  Salvà, a `guio-es.md`, en el castellà de F42 tal qual. *De viribus electricitatis in motu musculari* es queda en
  llatí. «Anguila tremoladora» no es fa servir: «anguila elèctrica», com Sallent [F47].
- **Per al `revisor-visual`:** marques d'imatge: **Gravat** (arxiu de domini públic animat), **IA** (dibuix animat de
  l'estil del canal; les recreacions es presenten com a tals) i **Codi** (mapa, esquema o línia de temps). Rètols sense
  paraules quan es pugui; si cal text, en anglès. Colors vius del vídeo: **verd granota** (la lectura de Galvani, la
  granota, l'electricitat animal) i **blau elèctric** (la lectura de Volta, els metalls, la pila). Objectes que tornen,
  sempre del mateix color: la granota (verd granota), l'arc de metall (sèpia amb les puntes blau elèctric), l'ampolla
  de Leiden (vidre crema amb el tap verd granota), la pila (discs crema i sèpia alternats, amb un fil blau elèctric),
  el torpede (sèpia amb columnes crema), la medalla (coure, com és). Galvani té retrat de domini públic però **no
  parla**: sempre amb la boca tancada. Volta i Aldini parlen amb retrat d'època (mandíbula de paper, `guia-visual.md`,
  5b). Si Salvà no té retrat lliure, parla **sense boca**, amb una targeta amb el seu nom, com Biada al 004.
  **Imatges a buscar per a `imatges.md`** (l'`investigador`): làmines del *De viribus* de 1791 [F30]; retrats de
  Galvani, Volta, Aldini i Salvà de domini públic; la làmina de l'aparell i la portada en anglès de l'article de 1800 a
  les *Philosophical Transactions* [F5, F6]; la pàgina de *Household Words* de 1856 [F35]; un gravat del segle XVIII
  d'un torpede; la portada del llibre d'Aldini de 1803 i, si n'hi ha, les seves làmines [F16]; gravats de l'Institut
  de Ciències de Bolonya, de la Universitat de Pavia, de l'Institut de França i de la seu de la Reial Acadèmia de
  Ciències i Arts de Barcelona (segle XIX). Cap imatge de cossos al bloc 10.
- **Etiqueta de YouTube («Contingut alterat o sintètic»):** no cal si els retrats s'animen amb la mandíbula de paper
  i no de manera realista. Les recreacions (la cuina de la llegenda, la sessió de París, el telègraf de Salvà) són en
  estil dibuix i porten el rètol «RECONSTRUCTION».

| Bloc | Inici | Tema | Fonts principals |
| --- | --- | --- | --- |
| 1 | 0:00 | Ganxo: una granota, dues lectures | F7, F8, F11, F14 |
| 2 | 0:34 | La llegenda i els quaderns | F7, F11, F13, F35, F36 |
| 3 | 1:26 | Una petita ampolla de Leiden | F8, F9, F11, F13, F36, F48 |
| 4 | 2:14 | La granota com a detector | F7, F8, F12, F14, F25, F26 |
| 5 | 2:56 | Experiments que no decideixen | F7, F8 |
| 6 | 3:37 | Londres fa d'àrbitre | F8, F12 |
| 7 | 4:02 | Jurar o no jurar | F13, F15, F49, F50, F51 |
| 8 | 4:36 | L'òrgan elèctric artificial | F1, F2, F4, F5, F8, F10, F22, F24, F47 |
| 9 | 5:46 | París, 1801 | F12, F13, F22, F49, F50 |
| 10 | 6:19 | La pila a favor de Galvani | F2, F15, F16, F47 |
| 11 | 7:20 | De la granota a les bombolles | F40, F41, F42, F43, F44, F45, F46 |
| 12 | 8:40 | Qui tenia raó? | F8, F9, F11, F17, F18, F20, F27, F28, F38 |
| 13 | 9:52 | Una lectura amb Kuhn | F8, F18, F21 |
| 14 | 10:37 | Tancament | F8, F16, F42 |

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

Durant anys, cada un fa experiments per demostrar que té raó. I cada experiment, l'altre el llegeix a la seva manera
[F8].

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

## 2. La llegenda i els quaderns (0:34)

**Narració**

El primer home és Luigi Galvani, metge i anatomista de Bolonya [F11, F13]. Fa carrera a l'Institut de Ciències de la
ciutat, amb l'ajut del sogre [F13].

Una llegenda diu que tot va començar amb un brou de granota per a la seva dona, malalta. El 1856, una revista de
Charles Dickens ja l'explica com una cosa sabuda [F35].

Els quaderns de Galvani expliquen una altra història. Comencen el 1780 i continuen anys: l'electricitat de les
màquines, la de l'atmosfera i, des del setembre de 1786, la dels metalls [F7].

Aquell setembre, unes potes penjades amb ganxos de llautó en una barana de ferro es contrauen quan el ganxo toca el
ferro [F7, F36]. Els protocols hi anomenen un nebot, Camillo, no pas Galvani [F7].

Segons l'historiador Marco Piccolino, algunes observacions van ser per atzar. El programa de recerca, no [F7].

**Imatge**

- **Gravat**: retrat de Galvani de domini públic, amb la boca tancada. Rètol: «LUIGI GALVANI, BOLOGNA».
- **Gravat**: l'Institut de Ciències de Bolonya (a buscar). Rètols: «1765», «ACCADEMIA».
- **IA**: recreació en estil dibuix d'una cuina del segle XVIII amb un bol fumejant; la imatge té la vora esquinçada,
  com un paper vell, i el rètol «LEGEND». Sense cara per a la dona.
- **Gravat**: la pàgina de *Household Words* de 1856 [F35], la càmera hi passa per sobre. Rètol: «1856».
- **Codi**: un quadern dibuixat que s'obre i passa fulls; a cada full, una icona: una màquina electrostàtica, un núvol
  amb un llamp, un arc de metall. Rètols: «1780», «SEPT. 1786».
- **Gravat**: la làmina del *De viribus* amb les potes penjades a la barana (F30, a buscar). Les potes, acolorides de
  verd granota, es mouen un instant. El cel, sense llamps.
- **IA**: al marge del quadern, un nom escrit a mà que s'il·lumina, amb el rètol «CAMILLO».
- **Codi**: el quadern i, al costat, un dau que cau i s'atura; el dau es fa petit i el quadern creix.

**Fonts**

[F11, F13] (metge i anatomista de Bolonya, 1737-1798); [F13] (Istituto delle Scienze, Accademia el 1765, el sogre
Domenico Gusmano Galeazzi li obre la carrera); [F35] (*Household Words*, 1856: la dona malalta, el brou de granota,
explicat com a cosa coneguda; prova que la llegenda circulava, no que sigui certa); [F7] (els quaderns de Piccolino no
parlen de brou: `fonts.md`, «Afirmacions dubtoses»); [F7] (6-11-1780; electricitat artificial; atmosfèrica des de
l'abril de 1786, sense el mes a la narració; metalls des del setembre de 1786; la barana del balcó i el nebot Camillo als protocols, P.7-8; Piccolino
accepta l'atzar d'algunes observacions i nega l'atzar del programa, revisions/01, punt 15); [F36] (ganxos de llautó i
barana de ferro). No es diu «durant una tempesta» ni «la meva dona o un altre» (revisions/02, condició 7).

## 3. Una petita ampolla de Leiden (1:26)

**Narració**

Per entendre Galvani, cal entendre la fisiologia del seu temps. Per explicar com un nervi fa moure un múscul, els
metges parlaven d'un fluid nerviós o d'esperits animals [F9].

Galvani proposa una altra cosa: el teixit animal té una electricitat pròpia, l'electricitat animal [F7, F11].

Té un model: l'ampolla de Leiden, un pot de vidre que acumula càrrega elèctrica i la descarrega de cop.
Proposa, com a hipòtesi, que la fibra muscular sigui una mena de petita ampolla de Leiden, i el múscul sencer, una
bateria d'ampolles [F48]. Ho llegim en una traducció alemanya de 1894 [F48].

Galvani ho publica en un llibre en llatí, el *De viribus electricitatis in motu musculari*. El volum porta la data de 1791,
però surt a començaments de 1792 [F8, F13].

**Imatge**

- **IA**: un cos humà esquemàtic, en estil dibuix, amb nervis com a tubs sèpia; una boira crema hi circula. Rètol:
  «ANIMAL SPIRITS».
- **IA**: la boira es converteix en petites espurnes verd granota que corren pel nervi fins a la pota de la granota.
  Rètol: «ANIMAL ELECTRICITY».
- **Gravat**: una ampolla de Leiden d'un gravat del segle XVIII (a buscar). Després, **IA**: la mateixa ampolla en
  dibuix, vidre crema amb el tap verd granota, que s'omple i fa una espurna.
- **Codi**: una fibra muscular dibuixada es converteix en una ampolla petita; moltes fibres, en una fila d'ampolles.
  Rètols: «HYPOTHESIS», «GERMAN TRANSLATION, 1894».
- **Gravat**: portada del *De viribus* (1791) [F30], amb el títol llatí a la vista. Rètols: «1791», «1792», que
  apareixen un darrere l'altre.

**Fonts**

[F9] (fisiologia del segle XVIII: «esperits animals»; «fluid nerviós», `fonts.md`, «Historiografia», punt 6); [F7, F11] (electricitat animal, pròpia dels teixits); [F48] (hipòtesi de la fibra
muscular com a «petita ampolla de Leiden» i del múscul com una «bateria» d'ampolles, p. 46 / [396]; traducció de 1894;
el llatí no s'ha vist); [F8, F13] (volum de 1791, sortida a començaments de 1792; la presentació a l'Acadèmia del 1789, F13, s'ha tret per
durada). La descripció de
l'ampolla de Leiden és de vocabulari. Enlloc «ampolla de Leiden animal» (revisions/02,
condició 3).

## 4. La granota com a detector (2:14)

**Narració**

El segon home és Alessandro Volta, catedràtic de física experimental a Pavia des del 1778 [F12, F25].

Volta llegeix el llibre de Galvani el març de 1792 i en repeteix els experiments [F8, F26]. El maig, en una primera
memòria, l'elogia. En poques setmanes, canvia d'idea [F8].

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

## 5. Experiments que no decideixen (2:56)

**Narració**

Galvani respon amb experiments sense metall. L'abril de 1794 publica un opuscle sense signar. Hi obté contraccions
només fent tocar el múscul i el nervi [F7, F8].

El desembre de 1795, segons l'historiador Marco Bresadola, Volta repta els seus adversaris: que facin contraure una
granota amb conductors tots del mateix tipus [F8].

El 1797, en unes memòries adreçades al científic Spallanzani, Galvani connecta el nervi d'una granota amb el nervi
d'una altra. I hi ha contracció [F7, F8]. També estudia el torpede, un peix que fa descàrregues
elèctriques [F8, F24].

Volta no veu cap motiu per canviar d'interpretació [F8]. Tots dos arriben a proposar un compromís, i tots dos el
retiren [F8].

**Imatge**

- **IA**: la granota verd granota sense cap arc de metall: el nervi es corba i toca el múscul; la pota es mou. Rètols:
  «APRIL 1794», «NO METAL».
- **Gravat**: portada de l'opuscle anònim de 1794 (a buscar). Si no se'n troba, **Codi**: un full dibuixat amb el
  lloc de l'autor en blanc. Rètol: «ANONYMOUS».
- **Codi**: un guant de repte dibuixat cau sobre la taula; al costat, dos conductors iguals, del mateix color. Rètol:
  «DEC. 1795».
- **IA**: dues granotes, una al costat de l'altra; el nervi de la primera toca el nervi de la segona i les dues potes
  es mouen. Rètol: «1797».
- **Gravat**: un torpede d'un gravat del segle XVIII (a buscar), sèpia amb columnes crema. Rètol: «TORPEDO».
- **Codi**: la balança del bloc 1 torna: cada experiment cau a un plat i la balança no es mou. Dues mans s'acosten i es
  retiren.

**Fonts**

[F7, F8] (abril de 1794, *Dell'uso e dell'attività dell'arco conduttore*, anònim; contracció per contacte múscul-nervi
sense metall); [F8] (repte de Volta del desembre de 1795, en paràfrasi atribuïda a Bresadola: la cita no és apta per a
la veu, revisions/02, condició 4); [F7, F8] (1797: *Memorie* adreçades a Spallanzani; contacte entre el nervi d'una
granota i el d'una altra; F8 en dona el mes, setembre); [F8] (experiments amb el torpede el 1797; Volta no canvia
d'interpretació, p. 14; tots dos proposen i retiren un compromís, p. 23-24); [F24] (el torpede, peix elèctric). No es
diu per què l'opuscle és anònim ni com el va explicar Volta: `fonts.md` no ho diu.

## 6. Londres fa d'àrbitre (3:37)

**Narració**

Mentrestant, el 1794, la Royal Society de Londres dona a Volta la medalla Copley [F8, F12].

Joseph Banks, en el discurs de la medalla, ho justifica així, segons la cita de Bresadola: al professor Volta li va
correspondre el mèrit de sotmetre a aquesta prova l'experiment del seu compatriota [F8].

La frase no diu qui té raó. Diu qui ha posat a prova l'experiment de l'altre.

**Imatge**

- **Gravat**: la seu de la Royal Society o un gravat de les seves sessions del segle XVIII (a buscar). Rètol:
  «ROYAL SOCIETY, LONDON».
- **Codi**: una medalla de coure dibuixada que gira i cau, sobre un mapa d'Europa, damunt de Pavia. Rètol:
  «COPLEY MEDAL, 1794».
- **Gravat**: retrat de Joseph Banks de domini públic, amb la boca tancada (no parla: la frase la diu el narrador).
  Rètol: «JOSEPH BANKS».
- **Codi**: dues fletxes: una surt de Bolonya amb una granota verda («EXPERIMENT»), l'altra surt de Pavia amb una lupa
  blava («TEST»). Cap de les dues no arriba a una corona.

**Fonts**

[F8, F12] (medalla Copley a Volta, 1794; discurs de Banks de l'1-12-1794); [F8] (frase de Banks, p. 39: «To Professor
Volta was reserved the merit of bringing his countryman's experiment to this test»; traducció pròpia; la diu el
narrador, atribuïda a Bresadola, revisions/02, condició 4). La darrera frase és lectura del guió sobre la cita, com
demana `fonts.md` («citar-la tal qual, no resumir-ho com "el descobriment a Galvani"»).

## 7. Jurar o no jurar (4:02)

**Narració**

Després de la invasió napoleònica, Bolonya passa a una república nova, la Cisalpina [F13, F51].

El 1798 s'exigeix als funcionaris un jurament de fidelitat a la república [F49]. Galvani s'hi nega. Segons la
Universitat de Bolonya, perquè considera que la constitució és irreligiosa [F13]. Perd els càrrecs [F13, F49].

Segons els historiadors, Volta sí que jura [F15, F49]. És ciutadà de la mateixa república, i el maig de 1798 el criden
a fer guàrdia amb la Legió de Pavia [F50].

Galvani mor pocs mesos després, el 4 de desembre de 1798, a Bolonya [F51].

**Imatge**

- **Codi**: mapa del nord d'Itàlia: una taca nova s'estén sobre Bolonya, Milà i Pavia. Rètol: «CISALPINE REPUBLIC».
- **IA**: una taula amb un llibre obert i una mà alçada; dues siluetes de professors davant de la taula. Rètol:
  «1798». Recreació: rètol petit «RECONSTRUCTION».
- **Gravat**: el retrat de Galvani del bloc 2, amb la boca tancada; al costat, una clau i una toga que s'esvaeixen.
- **Codi**: el retrat de Volta del bloc 4; al costat, una mà alçada i un fusell dibuixat. Rètols: «OATH», «MAY 1798».
- **Codi**: el retrat de Galvani es queda sol, en sèpia. Rètol: «4-12-1798».

**Fonts**

[F13] (invasió napoleònica; jurament a la constitució de la República Cisalpina, que considera irreligiosa; apartat
dels càrrecs); [F51] (mort el 4-12-1798 a Bolonya, «République cisalpine»); [F49] (el 1798 Bonaparte exigeix el
jurament als funcionaris; Galvani s'hi nega «à la différence de Volta» i perd la plaça); [F15, F49] (el jurament de
Volta, atribuït, revisions/02, condició 5); [F50] (Volta, ciutadà de la Cisalpina; guàrdia amb la Legione Pavese el maig
de 1798). Res de 1796, ni de la readmissió, ni de pobresa, ni del jurament d'Aldini, ni de la casa on mor
(revisions/02, condicions 5 i 6). «Legió de Pavia» tradueix «Legione Pavese».

## 8. L'òrgan elèctric artificial (4:36)

**Narració**

Cap al 1797, Volta llegeix un article de William Nicholson sobre l'òrgan del torpede. Està fet de centenars de
columnes primes, i Nicholson somia una màquina que l'imiti [F24]. Segons Bresadola, l'article influeix en Volta [F8].

A finals de 1799, Volta construeix un aparell nou [F10]. Una columna de discs de plata i de zinc, alternats i humits,
que dona un corrent elèctric continu [F4, F5].

El 20 de març de 1800 ho explica en una carta en francès a Joseph Banks. Es llegeix a la Royal Society el 26 de juny
[F1, F10, F47]. A la carta hi diu, en traducció nostra del francès [F2, F47]:

> **Alessandro Volta:** «El voldria anomenar òrgan elèctric artificial.» [F2, F47]

El compara amb l'òrgan elèctric natural del torpede i de l'anguila elèctrica [F2, F47]. I diu que l'aparell gaudeix
[F2, F47]:

> **Alessandro Volta:** «D'una càrrega que no s'esgota, d'una acció o impuls perpetu sobre el fluid elèctric.» [F2, F47]

El fluid elèctric és una paraula de l'època: l'electricitat es pensava com un fluid [F2].

L'aparell que havia de negar l'electricitat animal es presenta com la imitació d'un animal [F2, F22]. Segons
l'historiador Giuliano Pancaldi, el nom d'òrgan serveix a Volta en la disputa [F22].

**Imatge**

- **Gravat**: el torpede del bloc 5; la càmera hi entra i l'òrgan es descompon en columnes crema. Rètol:
  «NICHOLSON, 1797».
- **IA**: les columnes del peix es converteixen en una columna de discs crema i sèpia alternats, amb un fil blau
  elèctric. Rètol: «1799».
- **Codi**: comparació: a l'esquerra, l'ampolla de Leiden fa una sola espurna i es buida; a la dreta, la pila fa córrer
  el fil blau sense parar. Rètols: «DISCHARGE», «CONTINUOUS CURRENT».
- **Gravat**: la portada de l'article a les *Philosophical Transactions* de 1800, amb el títol en anglès («On the
  Electricity excited by the mere Contact of conducting Substances of different Kinds») [F6]. **Cap línia del text
  francès en pantalla** (revisions/02, condició 1). Rètols: «20-3-1800», «26-6-1800».
- **Gravat**: el retrat de Volta del bloc 4, que parla (mandíbula de paper). Al costat, la làmina de l'aparell de
  l'article de 1800 (a buscar), sense cap text.
- **IA**: el torpede i la pila, l'un al costat de l'altre, amb el mateix ritme de pulsació. Sense rètol.
- **Codi**: un tub dibuixat ple d'un líquid blau que flueix d'un disc a l'altre. Rètol: «ELECTRIC FLUID».

**Fonts**

[F24] (Nicholson, cap al 1797: l'òrgan del torpede fet de centenars de columnes primes; especula amb una màquina que
l'imiti); [F8] (l'article de Nicholson influeix en el gir de Volta cap a la pila a finals de 1799, p. 14); [F10] (finals
de 1799); [F5] (plaques de plata i zinc, humides, que donen un corrent continu); [F4] (primera font fiable de corrent
continu; no es diu «primera» a la narració); [F1, F10, F47] (carta del 20-3-1800 en francès a Banks, llegida el
26-6-1800); [F2, F47] (les dues cites de Volta, traducció pròpia des del francès de F2 contrastada amb Sallent:
«querría llamarle órgano eléctrico artificial»; «gozaría, por tanto, de una carga indefectible, de una acción, o impulso
perpetuo»; la comparació amb el torpede i l'anguila elèctrica, «anguille tremblante», en paràfrasi del narrador);
[F2] (el «fluide électrique» com a paraula de l'època: `fonts.md`, «Historiografia», punt 6); [F2, F22] (la pila com a
imitació d'un animal, `fonts.md`, «Què aportem»); [F22] (Pancaldi: el nom li serveix en la disputa). Mertens (vestir la pila d'anguila) [F24]
s'ha tret per durada. «Somia» tradueix «especula amb». No s'ha fet servir la frase d'obertura ni
«que j'ai nommé» (revisions/02, condició 2).

## 9. París, 1801 (5:46)

**Narració**

El 7 de novembre de 1801, Volta presenta la pila a l'Institut de França, a París. Bonaparte hi és present [F50].
Després, proposa de donar-li una medalla d'or de l'Institut [F49, F50].

Vindran més honors del règim: la Legió d'Honor el 1805, senador el 1809 i comte el 1810 [F12, F50].

Segons Pancaldi, la relació amb els poderosos, sobretot amb Napoleó, és clau per entendre la ciència de Volta
[F22].

El mateix règim que aparta Galvani premia Volta [F13, F49, F50]. Una medalla no és un experiment, però diu qui té
l'autoritat.

**Imatge**

- **Gravat**: l'Institut de França, a París (gravat de principis del segle XIX, a buscar). Rètol: «7-11-1801».
- **IA**: recreació en estil dibuix d'una sala amb bancs; al centre, la pila blava; en una cadira, una silueta amb el
  barret de dos becs, sense cara. Rètol petit: «RECONSTRUCTION».
- **Codi**: una medalla d'or dibuixada cau sobre el retrat de Volta. Rètol: «GOLD MEDAL».
- **Codi**: línia de temps amb tres icones: una creu, una toga de senador, una corona de comte. Rètols: «1805»,
  «1809», «1810».
- **Codi**: mapa del bloc 7: una fletxa d'or va de París a Pavia; Bolonya queda en sèpia, amb el retrat de Galvani.
- **Codi**: la balança del bloc 1 torna; una medalla cau en un plat i la balança s'inclina. Sense rètol.

**Fonts**

[F50] (sessió de l'Institut del 7-11-1801 amb Bonaparte present; Bonaparte proposa una medalla d'or de l'Institut;
Legió d'Honor 1805, senador 1809, comte 1810); [F49] (medalla d'or a proposta de Bonaparte); [F12] (honors
posteriors; mateixa institució que F11); el nom «pila» posat pels francesos [F26] s'ha tret per durada. [F22] (Pancaldi, segons la ressenya del seu llibre: relacions
amb els patrons, sobretot Napoleó, centrals per entendre experiments i controvèrsies); [F13, F49, F50] (el mateix règim:
`fonts.md`, «Història social»). Les dues darreres frases són lectura del guió, no fets.

## 10. La pila a favor de Galvani (6:19)

**Narració**

A la mateixa carta de 1800, Volta esmenta [F2, F47]:

> **Alessandro Volta:** «La pretesa electricitat animal de Galvani.» [F2, F47]

Però el principal defensor de Galvani, el seu nebot Giovanni Aldini, no ho accepta [F15]. Defensa el galvanisme, el nom
que es dona a aquests fenòmens [F15, F16].

El 1803 publica a Londres un llibre en anglès, traduït d'un manuscrit seu en francès. En traduïm el que diu de la pila
de Volta [F16]:

> **Giovanni Aldini:** «En lloc de destruir el principi del galvanisme, tendeix més aviat a sostenir-lo amb força.» [F16]

El gener de 1803, a Londres, Aldini aplica piles al cos de Forster, un home executat a la presó de Newgate. Fa servir
tres caixes amb quaranta plaques de zinc i quaranta de coure cadascuna [F16]. En descriu un moment [F16]:

> **Giovanni Aldini:** «L'ull esquerre es va obrir de debò.» [F16]

Per a Volta, la pila demostra que l'electricitat ve dels metalls. Per a Aldini, la mateixa pila sosté el galvanisme
[F2, F16]. Torna a passar el mateix que amb la granota.

**Imatge**

- **Gravat**: el retrat de Volta, que parla (mandíbula de paper). Al costat, la granota verd granota amb un signe
  d'interrogació. Cap text francès.
- **Gravat**: retrat d'Aldini de domini públic (a buscar). Mentre parla el narrador, boca tancada. Rètol: «GIOVANNI
  ALDINI».
- **Codi**: un arbre de família dibuixat: Galvani i, a sota, Aldini, amb una línia verd granota. Rètol: «NEPHEW».
- **Gravat**: portada del llibre d'Aldini de 1803 [F16], en anglès. Rètol: «LONDON, 1803».
- **Gravat**: el retrat d'Aldini, que parla. Al costat, la pila blava amb un fil verd que en surt: els dos colors del
  vídeo junts per primera vegada.
- **Codi**: esquema de tres caixes iguals, cada una amb una filera de plaques blaves i sèpia. Rètols: «3 × 40».
  **Cap cos, cap cara, cap escena de la sala.** Mentre parla Aldini de l'ull, la pantalla queda en l'esquema; la
  càmera s'atura sobre les caixes.
- **Codi**: la pila al centre de la balança del bloc 1: un fil blau cap al plat de Volta, un fil verd cap al d'Aldini.

**Fonts**

[F2, F47] (la cita de Volta, «la prétendue électricité animale de Galvani», traducció pròpia; Sallent: «la pretendida
electricidad animal de GALVANI»; «pretesa» per «prétendue», com proposa `fonts.md`); [F15] (Aldini, 1762-1834, nebot de Galvani, principal defensor del galvanisme;
demostracions amb cossos d'ajusticiats a Bolonya i a Londres); [F16] (*An Account of the Late Improvements in
Galvanism*, Londres, 1803; traducció d'època d'un manuscrit en francès; Prop. XVII, p. 47-48; Forster, executat a
Newgate el gener de 1803, p. 191; «three troughs combined together, each of which contained forty plates of zinc, and as
many of copper», p. 193; «the left eye actually opened», p. 193; traduccions pròpies). Es diu «el gener de 1803» i no
el dia (17 o 18, `fonts.md`, «Afirmacions dubtoses»), ni l'edat de Forster. To sobri, sense detalls del cos (regla 5;
`fonts.md`, cita de Newgate). La definició de galvanisme és de vocabulari; no es diu qui va inventar la paraula. La
darrera frase és lectura del guió.

## 11. De la granota a les bombolles (7:20)

**Narració**

La discussió arriba a Barcelona. Francesc Salvà i Campillo, metge, dirigeix la secció d'electricitat de la Reial
Acadèmia de Ciències i Arts de Barcelona [F44, F45].

El 1800 hi llegeix una memòria sobre el galvanisme. Segons l'Enciclopèdia Catalana i l'estudiós Jesús Sánchez Miñana,
no s'hi posa ni amb l'un ni amb l'altre [F42, F45].

El 14 de maig hi afegeix una proposta: un telègraf galvànic, amb potes de granota com a
receptor [F42, F44]. En traduïm la raó pràctica, segons la transcripció de Sánchez Miñana [F42]:

> **Francesc Salvà:** «Les granotes són animals de poc preu, que es mantenen vives en una olla més de dos mesos.» [F42]

El febrer de 1804, en una altra memòria, la font ja és la pila de Volta. I el receptor és aigua dins d'un tub de
vidre, on el corrent fa bombolles [F40, F41, F42]. Salvà descriu les dues puntes que hi
arriben [F42]:

> **Francesc Salvà:** «La que ve del zinc es cobreix de bombolletes de gas hidrogen.» [F42]

De la granota de Galvani a les bombolles de la pila de Volta.

La idea que Salvà va ser dels primers del telègraf elèctric es reivindica més tard: el 1838, el 1876 i el 2018 [F40,
F43, F46]. Segons Antonio Pérez Yuste, però, no hi ha proves clares que
mostrés mai un sistema complet [F41].

**Imatge**

- **Gravat**: la seu de la Reial Acadèmia de Ciències i Arts de Barcelona (gravat del segle XIX, a buscar). Rètol:
  «BARCELONA».
- **Gravat**: retrat de Salvà, si n'hi ha de domini públic (a buscar). Si no, **IA**: una targeta de paper d'època
  amb el nom «FRANCESC SALVÀ I CAMPILLO»; parla sense boca.
- **Codi**: la balança del bloc 1 amb Salvà al mig: no s'inclina cap a cap plat. Rètol: «1800».
- **IA**: recreació en estil dibuix: dos fils llargs que surten d'una taula i arriben a una pota de granota verd
  granota, que es mou. Rètols: «14-5-1800», «RECONSTRUCTION».
- **IA**: una olla de fang amb granotes dibuixades que hi treuen el cap, mentre parla Salvà.
- **Codi**: la pila blava del bloc 8 connectada a un tub de vidre amb aigua; a la punta que ve del zinc pugen
  bombolletes. Rètols: «FEB. 1804», «H₂».
- **Codi**: la granota verda es fon en les bombolles blaves.
- **Codi**: línia de temps amb tres punts: «1838», «1876», «2018». Al final, un signe d'interrogació sobre un
  telègraf dibuixat a mitges.

**Fonts**

[F44, F45] (Salvà, metge; membre de l'Acadèmia de Ciències i Arts el 1786; dirigeix la secció d'electricitat, F45);
[F42, F45] (memòria de 1800: «eclèctic, enmig dels dos adversaris», F45; «refutar tanto las teorías de Galvani como las
de Volta», F42, p. 29; «ni amb l'un ni amb l'altre», atribuït a les dues fonts, revisions/02, condició 8); [F42, F44] (*Adición* del 14-5-1800:
telègraf galvànic amb potes de granota com a receptor); [F42] (cita de 1800, p. 29, traducció pròpia des de la
transcripció de Sánchez Miñana); [F40, F41, F42] (febrer de 1804: la pila de Volta i l'electròlisi de l'aigua en un tub
de vidre; sense dia); [F42] (cita de 1804, p. 31, traducció pròpia); [F46] (Janer, 1838; Suárez Saavedra, 1876; els noms no es diuen per
durada); [F40, F43] (fita de l'IEEE, 2018: «una associació d'enginyers», sense la sigla); [F41] (cap prova clara d'un sistema complet, p. 9). Res de «precursor» (línia
editorial). La definició de telègraf és de vocabulari. «H₂» és una fórmula,
no una paraula.

## 12. Qui tenia raó? (8:40)

**Narració**

Qui tenia raó, doncs? El relat més habitual diu que les teories de Volta es van imposar [F11, F38]. Els historiadors
en discuteixen.

Marcello Pera, que ho estudia com un problema de filosofia de la ciència, va dedicar a la controvèrsia el llibre *La granota
ambigua*, el 1986 [F17, F20]. Per a Pera, les dues teories eren empíricament equivalents: explicaven igual de bé els fets coneguts. La preferència per Volta no la van decidir regles de mètode clares, sinó una disputa dialèctica. Volta
hi estava més ben armat, en part perquè compartia les idees metafísiques dominants [F18].

Bresadola no hi està d'acord. Galvani i Volta no vivien en mons irreconciliables: compartien un mètode experimental i
una visió de la natura. El dilema no es podia resoldre amb el saber del segle divuit. La resposta bona era una tercera.
*Tertium datur*: hi ha una tercera possibilitat [F8].

Al segle dinou, altres investigadors tornen a estudiar els corrents elèctrics del múscul i del nervi [F27, F28].
Piccolino hi veu la prova que Galvani tenia raó [F9]. És el relat contrari. Per a Bresadola, la resposta no
la tenia cap dels dos [F8].

**Imatge**

- **Codi**: una corona dibuixada que cau sobre
  el retrat de Volta. Rètol: «THE USUAL STORY».
- **Codi**: la coberta d'un llibre dibuixada, sense reproduir l'original, amb la granota verd granota i un reflex
  blau. Rètols: «PERA», «1986».
- **Codi**: dues columnes de fets iguals, una verda i una blava, de la mateixa alçada. Rètol: «EQUIVALENT».
- **IA**: Volta i Galvani dibuixats, cara a cara; a Volta li creix una armadura de paper. Rètol: «DIALECTIC».
- **Codi**: la balança del bloc 1 desapareix; al seu lloc, un camí que es parteix en tres: verd, blau i un tercer en
  crema que ningú no recorre. Rètols: «BRESADOLA, 2008», «TERTIUM DATUR».
- **Codi**: línia de temps que avança fins a «1848»; una agulla d'instrument es mou sobre una fibra muscular dibuixada.
  Sense noms.
- **Codi**: la corona salta del retrat de Volta al de Galvani, i després queda suspesa entre tots dos.

**Fonts**

[F11, F38] (el relat habitual: «les teories de Volta es van imposar», F11; la pila «va donar la victòria», F38, que no
es fa servir com a font de fets); [F17] (Pera, *La rana ambigua*, Einaudi, 1986); [F20] (Pera tracta el cas com a
problema de filosofia de la ciència); [F18] (teories empíricament equivalents; preferència no decidida per regles
metodològiques clares sinó per una disputa dialèctica; Volta més ben armat, en part perquè compartia les idees
metafísiques dominants); [F8] (Bresadola rebutja la lectura de Pera d'un xoc irreconciliable; mètode i visió de la
natura compartits; el dilema no es podia resoldre amb el saber del segle XVIII; «tertium datur», p. 24-25, 34); [F27,
F28] (Matteucci i Du Bois-Reymond, *Untersuchungen*, 1848: a la narració, «altres investigadors», per durada); [F9] (Piccolino: la recerca posterior mostra que la idea de
Galvani era encertada; mateix autor que F7); [F8] (cap dels dos tenia la resposta, `fonts.md`, «Afirmacions
dubtoses»). No es diu què és la tercera resposta: la fitxa de F8 no l'especifica.

## 13. Una lectura amb Kuhn (9:52)

**Narració**

Hi afegim una lectura nostra. Cap de les fonts que hem llegit no parla de paradigmes per a aquest cas [F8, F18].

Per a Thomas Kuhn, la ciència treballa dins de paradigmes: maneres de fer preguntes i de decidir què compta com a
prova. Una de les seves idees és la incommensurabilitat metodològica. Els criteris que tothom comparteix, com la
precisió, la coherència o la simplicitat, són massa imprecisos per triar entre dues teories [F21].

La tesi de Pera s'hi assembla. La de Bresadola hi va en contra: si compartien criteris, la disputa no era entre dos
mons. I molts crítics de Kuhn sostenen que les teories sí que es poden comparar [F21]. És un debat obert.

**Imatge**

- **Codi**: un rètol que apareix i es queda: «OUR READING».
- **Codi** (sense retrat de Kuhn, que té drets): dues ulleres dibuixades, una de lents verdes i una
  de lents blaves, que miren la mateixa granota. Rètol: «KUHN, 1962».
- **Codi**: tres regles de mesurar dibuixades amb els rètols «ACCURACY», «CONSISTENCY», «SIMPLICITY»; es dobleguen i no
  arriben a cap dels dos plats.
- **Codi**: el nom «PERA» s'acosta a les regles doblegades; el nom «BRESADOLA» les redreça. Una fletxa d'anada i
  tornada entre tots dos.
- **Codi**: un signe d'interrogació obert. Rètol: «OPEN DEBATE».

**Fonts**

[F8, F18] (cap de les dues fonts no fa servir «paradigma» per a aquest cas; la presentació de Pera no esmenta Kuhn:
`fonts.md`, «Historiografia», punt 5); [F21] (secció 4.1, incommensurabilitat metodològica: els criteris compartits,
precisió, coherència, abast, simplicitat i fecunditat, són massa imprecisos per decidir; secció 7, crítiques: la
referència es pot mantenir i les teories es poden comparar). La definició de paradigma és la de `linia-editorial.md`
(Kuhn, 1962). La relació de Pera i de Bresadola amb Kuhn és lectura nostra, com diu `fonts.md`, i la narració ho diu.

## 14. Tancament (10:37)

**Narració**

Una granota a Bolonya, una pila a Pavia, un cos a Londres i un tub d'aigua a Barcelona. Els mateixos fenòmens, i
maneres diferents de llegir-los [F8, F16, F42].

Si la resposta bona no la tenia cap dels dos, què volia dir, cap al 1800, tenir raó? I qui ho decidia: els
experiments, les acadèmies o els governs?

**Imatge**

- **Codi**: quatre objectes a la mateixa alçada: la granota (verd granota), la pila (blava), l'esquema de les tres
  caixes i el tub amb bombolles. Cada un s'il·lumina quan la veu l'anomena. Rètols: «BOLOGNA», «PAVIA», «LONDON»,
  «BARCELONA».
- **Codi**: tres icones al voltant de la balança del bloc 1: una granota, una medalla, una mà alçada (el jurament). Un
  signe d'interrogació al fiel. Pausa de dos segons.
- Final del canal (18 s).

**Fonts**

[F8] (la granota llegida de dues maneres; cap dels dos tenia la resposta); [F16] (la pila a Londres a favor del
galvanisme); [F42] (Salvà, la granota i les bombolles). La pregunta final és el fil del vídeo, no un fet. No s'anuncia
el vídeo següent: `temes.md` encara no en té cap de triat.
