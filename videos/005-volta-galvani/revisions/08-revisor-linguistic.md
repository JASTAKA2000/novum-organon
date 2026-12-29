# Revisió lingüística. Vídeo 005 (guio-es.md i guio-en.md, traducció de l'esborrany 3)

- Revisor: `revisor-linguistic` (29-12-2026). Comparat amb `guio-ca.md` (esborrany 3, aprovat per delegació) i amb la
  taula «Cites per als personatges» de `fonts.md` (Volta F2 / F47, Aldini F16, Salvà F42, Banks F8).
- **Castellà: aprovat amb correccions** (11 canvis obligatoris): dues ambigüitats de subjecte que canvien qui fa què
  (blocs 2, 8 i 12), un matís protegit perdut («la que avui acceptem», bloc 14) i «cap al 1800», un «una mena de» perdut
  a la hipòtesi de Galvani (bloc 3), un canvi de sentit al bloc 5 («tocar» per «fer tocar»), una concordança trencada
  davant d'una cita de Salvà (bloc 11), dues frases poc naturals (blocs 10 i 13) i la durada dels blocs 7 i 9.
- **Anglès: aprovat amb correccions** (4 canvis obligatoris): la cita d'Aldini sense subjecte, «French letter» (doble
  sentit), «were chance» i «a magazine of Charles Dickens». Durada correcta a tots els blocs.
- Fets, dates, xifres i atribucions coincideixen en els tres idiomes. Es mantenen «segons Bresadola» (blocs 5, 6 i 8),
  «segons la Universitat de Bolonya» i «segons els historiadors» (bloc 7), «com a hipòtesi» i la traducció alemanya de
  1894 (bloc 3), «llegenda» (bloc 2), «traducció nostra» (blocs 8 i 11; a l'anglès, no a Aldini ni a Banks, i al
  castellà, no a Salvà: correcte), «lectura nostra» (bloc 13), «debat obert» i «la que avui acceptem» (bloc 12; al
  bloc 14 del castellà s'ha perdut: obligatori es-11). Cap «precursor/forerunner», «padre/father», «se
  equivocaba/was wrong» ni «ganó/won». «Gana quien convence / whoever convinces prevails» (bloc 12) és la glossa de
  «disputa dialèctica», igual que el català. «Galvani tenía razón / was right» (bloc 12) és l'opinió atribuïda a
  Piccolino, igual que el català.

## Cites dels personatges

| Cita | es | en |
| --- | --- | --- |
| Volta, «òrgan elèctric artificial» | «Querría llamarle órgano eléctrico artificial», Sallent tal qual [F47]. Correcta. | «I would like to call it the artificial electric organ»: fidel al francès de F2. |
| Volta, càrrega perpètua | Sallent sense «por tanto» (el català també ho treu) i «sobre el fluido eléctrico» afegit des del francès, com diu la capçalera. Correcta. | «an unfailing charge, a perpetual action or impulse on the electric fluid»: fidel. |
| Volta, «pretesa electricitat animal» | «La pretendida electricidad animal de Galvani», Sallent. Correcta. | «The alleged animal electricity of Galvani»: fidel. |
| Aldini (1803) | Traducció pròpia fidel; el subjecte implícit (la pila) funciona en castellà. | Anglès de 1803 **tal qual**, correcte; però la cita comença sense subjecte i la frase del narrador no l'hi dona (obligatori en-1). |
| Salvà (1800) | Castellà de F42 **tal qual**. Correcte. | «Frogs are cheap animals…»: fidel. «Cheap» és natural i també d'època; «inexpensive» no hi afegeix res i és més llarg: es queda «cheap». |
| Salvà (1804) | Castellà de F42 **tal qual** («ampollitas»: és l'original i no es toca; just abans el narrador ja diu «burbujas», i s'entén). Però la frase del narrador d'abans no hi concorda (obligatori es-8). | Fidel. |
| Banks (narrador) | Traducció correcta («le cupo el mérito»). | Anglès original citat per Bresadola, tal qual. |

## Durada per bloc

Mesurat amb `sil.py` (síl·labes aproximades) i `sil2.py` (castellà amb les xifres dites en lletres).

| Bloc | es (sil.py) | en (sil.py) | es amb xifres (sil2) | es amb xifres, amb els canvis obligatoris |
| --- | --- | --- | --- | --- |
| 1 | 98 % | 72 % | 98 % | 98 % |
| 2 | 98 % | 77 % | 101 % | 102 % |
| 3 | 98 % | 84 % | 101 % | 102 % |
| 4 | 100 % | 84 % | **104 %** | 104 % (al límit; vegeu més avall) |
| 5 | 99 % | 83 % | **104 %** | 104 % (103 % amb l'opcional es-4) |
| 6 | 96 % | 83 % | 99 % | 99 % |
| 7 | 99 % | 82 % | **105 %** | 100 % |
| 8 | 100 % | 84 % | 103 % | 103 % |
| 9 | 100 % | 84 % | **107 %** | 106 % |
| 10 | 100 % | 83 % | 102 % | 103 % |
| 11 | 100 % | 85 % | 103 % | 103 % |
| 12 | 99 % | 84 % | 100 % | 101 % |
| 13 | 100 % | 81 % | 100 % | 100 % |
| 14 | 98 % | 82 % | 100 % | 102 % |

- **Anglès:** tots els blocs ≤ 85 %, també amb els canvis obligatoris (el bloc 8 queda al 85 %).
- **Castellà:** tots els blocs ≤ 100 % amb `sil.py`, també amb els canvis. Amb les xifres en lletres, els anys
  castellans («mil setecientos noventa y ocho») allarguen els blocs amb moltes dates. El 7 (105 %) i el 9 (107 %)
  passen clarament del 103 %: retalls a es-4 i es-6, sense perdre cap fet. El 9 encara queda al 106 % (tres anys en
  cinc frases); si amb la veu es nota, vegeu l'opcional es-8. El 4 i el 5 (104 %) es comproven amb la veu; el 5 té un
  retall opcional (es-4). Cap canvi obligatori deixa un bloc més llarg sense compensar-lo al mateix bloc.

## Canvis obligatoris

### Castellà

1. **Bloc 2.** «Sus» pot referir-se a Dickens, que és l'última persona anomenada. El català diu «Els quaderns de
   Galvani». (+3 síl·labes; el bloc queda al 102 %.)
   - «Sus cuadernos cuentan otra historia» → «Los cuadernos de Galvani cuentan otra historia»
2. **Bloc 3.** S'ha perdut «una mena de» (el català: «sigui una mena de petita ampolla de Leiden»): la hipòtesi és
   una analogia, no una identitat. «Como» ho diu amb dues síl·labes.
   - «que la fibra muscular sea una pequeña botella de Leiden» → «que la fibra muscular sea como una pequeña botella de
     Leiden»
3. **Bloc 5.** «Solo con tocar músculo y nervio» vol dir tocar-los (amb alguna cosa); el català diu «fent tocar el
   múscul i el nervi», és a dir, posar-los en contacte l'un amb l'altre, que és l'experiment sense metall. Mateixa
   llargada.
   - «obtiene contracciones solo con tocar músculo y nervio» → «obtiene contracciones solo juntando músculo y nervio»
4. **Bloc 7 (durada, 105 % → 100 %).** Sense perdre cap fet:
   - «Bolonia pasa a una república nueva, la Cisalpina» → «Bolonia pasa a la nueva República Cisalpina»
   - «En 1798 se exige a los funcionarios jurar fidelidad a la república» → «En 1798 se exige a los funcionarios jurarle
     fidelidad» («le» és la república de la frase anterior)
5. **Bloc 8.** «Y él imagina» pot ser Volta, que és el subjecte de la frase anterior; el català diu «i Nicholson
   s'imagina». Per compensar-ho, la segona frase sense verb, com a l'anglès.
   - «finas, y él imagina una máquina que lo imite» → «finas, y Nicholson imagina una máquina que lo imite»
   - «Es una columna de discos de plata y cinc» → «Una columna de discos de plata y cinc»
6. **Bloc 9 (durada, 107 % → 106 %).** Sense perdre cap fet; «será» conserva el futur de «vindran».
   - «Bonaparte asiste, y después propone darle» → «Bonaparte asiste, y luego propone darle»
   - «Más honores: senador en 1809 y conde en 1810.» → «Será senador en 1809 y conde en 1810.»
7. **Bloc 10.** «Traducimos qué dice» no és natural en castellà.
   - «Traducimos qué dice de la pila» → «Traducimos lo que dice de la pila»
8. **Bloc 11.** «Un extremo» és masculí i la cita de Salvà comença «La que viene del zinc» (es refereix a la punta).
   El català diu «una de les puntes». Mateixa llargada.
   - «Salvà describe un extremo» → «Salvà describe una punta»
9. **Bloc 12.** Amb «tenía razón» sense subjecte, qui escolta entén que és Piccolino qui tenia raó. El català diu «que
   Galvani tenia raó» (localitzador, punt assenyalat). (+3; el bloc queda al 101 %.)
   - «ve en la fisiología posterior la prueba de que tenía razón» → «ve en la fisiología posterior la prueba de que
     Galvani tenía razón»
10. **Bloc 13.** Amb antecedent negatiu, el castellà demana subjuntiu: «ninguna fuente que hemos leído» sona de no
    nadiu. (+1)
    - «ninguna fuente que hemos leído habla de paradigmas» → «ninguna fuente que hayamos leído habla de paradigmas»
11. **Bloc 14.** «La respuesta de hoy» perd el matís protegit «la que avui acceptem» (judici des d'avui, `revisions/04`,
    canvi 3); i «en 1800» perd l'aproximació de «cap al 1800». Es compensa al mateix bloc (queda al 100 % amb `sil.py` i
    al 102 % amb xifres).
    - «Si la respuesta de hoy no era la de ninguno, ¿qué era, en 1800, tener razón?» → «Si la respuesta que hoy
      aceptamos no era de ninguno, ¿qué era, hacia 1800, tener razón?»
    - «¿Y quién decidía» → «¿Quién decidía»
    - «¿de dónde viene esta electricidad?» → «¿de dónde viene la electricidad?»
    - (Fora de la narració, a «Fuentes» del bloc 14: «la respuesta de hoy es una tercera» → «la respuesta que hoy
      aceptamos es una tercera».)

### Anglès

1. **Bloc 10, cita d'Aldini.** La cita de 1803 (tal qual, no es toca) comença «Instead of destroying…, tends rather…»
   sense subjecte; amb «Of Volta's pile, it says:» davant, la veu del personatge diu una frase agramatical. Si el
   narrador acaba amb el subjecte, la frase sencera s'entén: «It says that Volta's pile — instead of destroying the
   principle of Galvanism, tends rather in a powerful manner to support it». Més curt que l'actual. Indicar a la veu
   una entrada sense pausa llarga després del narrador.
   - «Of Volta's pile, it says» → «It says that Volta's pile»
2. **Bloc 8.** «A French letter» és, en anglès col·loquial, un preservatiu.
   - «he describes it in a French letter to Joseph Banks» → «he describes it in a letter in French to Joseph Banks»
3. **Bloc 2.** «Some observations were chance. The research programme was not» no és natural.
   - «some observations were chance. The research programme was not» → «some observations came by chance. The research
     programme did not»
4. **Bloc 2.** «A magazine of Charles Dickens» no és anglès natural. El 1856 Dickens només en tenia una, *Household
   Words* [F35], i per tant el genitiu és exacte.
   - «a magazine of Charles Dickens already tells it» → «Charles Dickens's magazine already tells it»

## Canvis opcionals

### Castellà

1. Bloc 2: «lo cuenta más limpio» → «lo cuenta de forma más limpia» (com el català «de manera més neta»; +3, el bloc
   quedaria al 103 %).
2. Bloc 2: «gracias al suegro» → «gracias a su suegro».
3. Bloc 3 (punt assenyalat): «un frasco que guarda carga eléctrica y la suelta de golpe» → «un frasco que acumula
   carga eléctrica y la descarga de golpe» (els verbs habituals en física, com el català «acumula… la descarrega»; +2,
   comprovar amb la veu). I «Él mismo lo llama «arco conductor»» → «Galvani lo llama «arco conductor»» (just abans hi
   ha «el arco», masculí, i «él» s'hi pot confondre; mateixa llargada).
4. Bloc 5 (durada, 104 % → 103 %): «Une el nervio de una rana con el nervio de otra.» → «Une el nervio de una rana con
   el de otra.» («Nervio con nervio» ho repeteix just després.)
5. Bloc 6: «Dice quién puso a prueba el del otro.» → «Dice quién puso a prueba el experimento del otro.» (més clar
   d'oïda; el bloc és al 96-99 %).
6. Bloc 8: «Lo compara con el órgano natural del torpedo» → «Lo compara con el órgano eléctrico natural del torpedo»
   (el contrast «artificial / natural» és el del català; +3: fer-lo només si el bloc té marge amb la veu).
7. Bloc 9: «a quien la lleva» → «a quien la recibe» (el català diu «a qui la rep»; «llevar» és portar-la posada; +1).
8. Bloc 9, si amb la veu encara és llarg: «Una medalla no es un experimento. Pero da autoridad a quien la lleva.» →
   «Una medalla no es un experimento, pero da autoridad.» (no hi ha cap fet; només treu una precisió obvia).
9. Bloc 10: «El principal defensor de Galvani» → «Pero el principal defensor de Galvani» (el català comença amb «Però»;
   +1).
10. Bloc 12: «en un artículo del bicentenario» → «en un artículo para el bicentenario» (com el català «per al»).
11. Bloc 11: el català diu «l'estudiós Jesús Sánchez Miñana»; el castellà no diu qui és. Afegir «el estudioso» (+4)
    només si el bloc té marge amb la veu (ara és al 103 %).

### Anglès

1. Bloc 4 (punt assenyalat): «the movers of electricity» → «the motors of electricity» («motors» és el mot de Volta i
   el que fa servir `fonts.md`; «movers» fa pensar en una empresa de mudances).
2. Bloc 5: «in memoirs to Spallanzani» → «in papers addressed to Spallanzani» (en anglès corrent, «memoirs» sona a
   autobiografia; +2, el bloc queda al 84 %).
3. Bloc 7: «Bologna passes to a new republic, the Cisalpine» → «Bologna passes to the new Cisalpine Republic» («the
   Cisalpine» sol no és natural).
4. Bloc 10: «It is the same as with the frog.» → «It is the same story as with the frog.»
5. Bloc 11: «Salvà describes one of the tips» → «Salvà describes one of the wire ends» (més clar d'oïda).
6. Bloc 13: «argue that theories can be compared» → «argue that theories can, in fact, be compared» (el català: «sí
   que es poden comparar»).
7. Dates: si la veu llegeix «4 December 1798» com «four December», escriure «the 4th of December, 1798» (igual per al
   20 de març de 1800, el 7 de novembre de 1801 i el 14 de maig).

## Pronúncia (per a `pronuncia.md`)

Noms que surten a la narració o a les cites, en algun dels tres idiomes.

| Nom | Risc ca | Risc es | Risc en | Pronúncia esperada |
| --- | --- | --- | --- | --- |
| Luigi Galvani | baix | baix | mitjà («LOO-ee-gee») | lu-I-dji gal-VA-ni |
| Bolonya / Bolonia / Bologna | baix | baix | baix | en anglès, bo-LO-nya |
| Camillo | **alt** (ll catalana, «ca-MI-llo») | **alt** («ca-MI-yo») | baix | ca-MIL-lo, a la italiana, amb ela doble |
| Marco Piccolino | baix | baix | baix | pic-co-LI-no |
| Charles Dickens | mitjà | mitjà («Char-les») | baix | com en anglès, «txarlz DI-kenz» |
| Alessandro Volta | baix | baix | baix | a-les-SAN-dro VOL-ta |
| Pavia / Pavía | baix | baix | mitjà («PAY-vee-a») | pa-VI-a |
| Giovanni Aldini | **mitjà** (gi catalana) | **mitjà** («Yio-», «Hio-») | baix | djo-VAN-ni al-DI-ni |
| Marco Bresadola | mitjà | mitjà | mitjà | bre-SÀ-do-la (accent a la segona; la veu sol dir bre-sa-DO-la) |
| Spallanzani | baix | baix | mitjà | spal-lan-TSA-ni |
| Royal Society | **alt** (lletrejat o a la catalana) | mitjà | baix | com en anglès, «ROI-al so-SAI-e-ti» |
| Joseph Banks | mitjà («Jo-sep») | mitjà («Yó-sef») | baix | com en anglès, «DJOU-zef BANKS» |
| Copley | mitjà («co-PLEI») | mitjà | baix | KOP-li |
| Cisalpina / Cisalpine | baix | baix | baix | — |
| William Nicholson | mitjà | **alt** («Ni-txol-son») | baix | com en anglès, NI-kol-son |
| Leiden / Leyden | baix | baix | baix | ca/es LEI-den; en LAI-den |
| *De viribus electricitatis in motu musculari* | mitjà | mitjà | **alt** | llatí: de VI-ri-bus e-lec-tri-ci-TA-tis in MO-tu mus-cu-LA-ri |
| Bonaparte | baix | baix | baix | — |
| Francesc Salvà i Campillo | baix | **alt** («Fran-THESK», «Sal-va» pla) | **alt** («i» com la lletra) | fran-SESK sal-VÀ i cam-PI-llo (accent a la darrera de Salvà; la «i» és la conjunció catalana) |
| Reial Acadèmia de Ciències i Arts | baix | — (traduït) | — (traduït) | — |
| Enciclopèdia Catalana | baix | mitjà | **alt** | en català, en-ci-clo-PÈ-di-a ca-ta-LA-na |
| Jesús Sánchez Miñana | baix | baix | **alt** («Jesus» anglès, ñ) | he-SÚS SÁN-txez mi-NYA-na |
| Joaquín Janer | mitjà | baix | **alt** (j anglesa) | jo-a-QUÍN ja-NER, amb jota castellana (a la versió catalana, la veu també pot dir-lo a la castellana: el text el dona en castellà) |
| Antonino Suárez Saavedra | baix | baix | **alt** | an-to-NI-no SUA-reth sa-a-VE-dra |
| Antonio Pérez Yuste | baix | baix | **alt** («YOOST») | PÉ-reth IUS-te |
| Marcello Pera | **alt** (ll catalana) | **alt** («Mar-ce-yo») | baix | mar-TXEL-lo PE-ra |
| Thomas Kuhn | baix | baix | baix | «kun» |
| Giuliano Pancaldi | mitjà | mitjà | baix | dju-LIA-no pan-CAL-di |
| Galvanisme / galvanismo / Galvanism | baix | baix | baix | — |
| zinc / cinc | baix | baix | baix | ca «zinc»; es «zinc» / «cinc», igual |
| «ampollitas» (cita de Salvà, es) | — | baix | — | am-po-YI-tas; no es toca |

Si un nom surt malament i el generador ho permet, fer servir una grafia d'ajuda només a la línia de la veu, no al
guió (com al 004).

## Resum per al localitzador

Obligatoris: castellà 1-11 (cap toca una cita; el 8 és de la frase del narrador d'abans de la cita de Salvà; el 4 i el
6 són retalls de durada sense pèrdua de fets); anglès 1-4 (l'1 toca la frase del narrador, no la cita d'Aldini de 1803).
Tots els canvis obligatoris s'han provat en una còpia: cap bloc castellà passa del 100 % amb `sil.py` i cap bloc anglès
del 85 %.
