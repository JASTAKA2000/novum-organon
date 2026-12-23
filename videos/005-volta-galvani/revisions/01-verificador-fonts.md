# Verificació de fonts. Vídeo 005, «Volta contra Galvani» (primera revisió)

- Revisor: `verificador-fonts` (23-12-2026), branca `video/005-volta-galvani`. No he fet la recerca.
- Abast, per prioritats: (1) totes les cites de «Cites per als personatges»; (2) dates, noms i xifres clau; (3) que els
  «fets segurs» no siguin dubtosos. Unes 25 consultes web; no s'han revisat una per una F19-F29, F31-F39 ni F46.
- Mètode: lectura amb una eina automàtica que resumeix i limita les cites (fragments curts). Les pàgines són les que
  dona l'eina; en F8 l'eina avisa que poden variar en una.
- **No s'ha pogut obrir cap facsímil de la carta de Volta.** Proves fetes: PDF de Zenodo (F6, només dades binàries),
  EPUB i text OCR d'Internet Archive de la còpia Smithsonian (binari; el text pla no s'ha pogut demanar), còpia de
  SciSpace (permís no concedit), cerca a Biodiversity Heritage Library (permís no concedit), Wikisource (Figuier, pàgina
  no trobada). Del *De viribus* llatí tampoc: la Wellcome dona només la fitxa (i és l'edició de Mòdena de 1792), i la
  tesi de Bolonya cita la traducció italiana de Benassi (1937).
- Sí que s'han trobat dues fonts noves útils (proposo afegir-les a `fonts.md`):
  - **Emma Sallent Delcolombo**, «Alessandro Volta: Sobre la electricidad excitada por el simple contacto de
    substancias conductoras de distintas especies», *Llull*, 23, 2000, p. 767-783 aprox. Traducció castellana
    acadèmica completa de la carta del 20-3-1800. https://Dialnet.unirioja.es/descarga/articulo/2961105.pdf
  - **Galvani, *Abhandlung über die Kräfte der Electricität bei der Muskelbewegung***, trad. A. J. von Oettingen,
    Ostwalds Klassiker, 52, Leipzig, 1894 (domini públic; traducció alemanya completa del *De viribus*, amb la paginació
    dels *Commentarii* entre claudàtors). https://archive.org/stream/bub_gb_jh86AQAAIAAJ/bub_gb_jh86AQAAIAAJ_djvu.txt
  - Ampère-archives (CNRS), «La controverse Galvani-Volta et l'invention de la pile».
    https://ampere-archives.fr/histoire-electricite/parcours-historique/galvani-volta/controverse
  - Pierre Bianco, «Volta et la pile électrique», napoleon.org.
    https://www.napoleon.org/histoire-des-2-empires/articles/volta-et-la-pile-electrique

## Veredicte

**Cal corregir.** Cap cita francesa de Volta no queda confirmada amb la redacció exacta a l'original imprès (segueix
pendent el facsímil), però totes cinc queden **confirmades en el contingut** per una traducció acadèmica independent
(Sallent 2000). La cita de Galvani de l'«ampolla de Leiden animal» **no és de Galvani** en aquesta forma. Hi ha una
data errònia als fets segurs (jurament, 1796) i una contradicció no resolta sobre la readmissió. Les cites d'Aldini i
de Salvà es confirmen.

## Problemes (número de font, què passa, què cal canviar)

1. **F14 i «Fets segurs», el jurament: data errònia.** F14 posa el 1796 el refús de jurar fidelitat a la *República
   Cisalpina*. És un anacronisme: el 1796 és l'arribada de Bonaparte (F13 ho diu així: «dopo la discesa di Bonaparte
   nel 1796»), i la Cisalpina no existeix fins al 1797. Ampère-archives diu que el jurament s'exigeix el **1798**, i la
   Wikipedia, citant Bresadola (*Brain Research Bulletin*, 46, 1998, p. 367-380), diu **abril de 1798**. Canvi: a F14,
   marcar el 1796 com a erroni; als fets segurs, dir «el 1798» (o «la primavera de 1798», quan es llegeixi Bresadola
   1998). Res de «1796» al guió.
2. **F13, F33 i «Afirmacions dubtoses», la readmissió.** La decisió de «seguir F13» («non fece in tempo a essere
   riammesso») no és segura: la Wikipedia, citant Bresadola 1998, diu que la restitució es va anunciar poc abans de
   morir; F33 diu que li van tornar la càtedra; F14 diu que el van fer emèrit «only after his death». Són quatre
   versions. Canvi: no dir res de la readmissió al guió fins a llegir Bresadola 1998 (pendent 4). Si cal una frase:
   «va perdre els càrrecs i va morir pocs mesos després, el desembre de 1798».
3. **F13, la dona de Galvani.** L'eina ha llegit a la pàgina de la Universitat de Bolonya que la dona va morir el
   **1780** (i que després Galvani va entrar al Terç Orde franciscà). La data habitual és el **1790** (Wikipedia, sense
   nota). Si fos el 1780, la «meva dona» dels protocols del 26-1-1781 [F7] seria impossible. Canvi: comprovar l'any a la
   pàgina de F13 i a Bresadola 1998 abans de fer servir la dona al ganxo. Afegir-ho a F13 i al pendent 4.
4. **Cita «Galvani (1791), la imatge» (F7): no és de Galvani.** «a minute animal Leyden jar» és **entre cometes de
   Piccolino** i a la p. **P.2** de la prova (no P.1 i P.12); Piccolino no en dona l'original llatí. La traducció
   alemanya de 1894 diu que Galvani proposa, **com a hipòtesi**, que «die Muskelfaser sei gewissermaassen eine kleine
   Leydener Flasche» (la fibra muscular seria una mena de petita ampolla de Leiden) i que el múscul sencer és «gleichsam
   mit einer Batterie Leydener Flaschen zu vergleichen» (p. 46 de l'edició; p. [396] dels *Commentarii*). La paraula
   «animal» no hi és. Canvi: a la taula, posar com a font la traducció d'Oettingen (1894), p. 46 / [396], amb la idea
   «la fibra muscular és com una petita ampolla de Leiden» i l'avís que és hipòtesi; l'original llatí, encara pendent.
   A «Fets segurs» (electricitat animal) i a l'enfocament 1, no dir «ampolla de Leiden animal» com a paraules de
   Galvani.
5. **F2, F3 i F10, el nom de l'aparell: hi ha dues frases, no una.** La transcripció (F2) i Sallent («querría llamarle
   órgano eléctrico artificial») coincideixen en «je voudrois l'appeller Organe électrique artificiel». La traducció de
   1800 (F3) diu «which I have named the *artificial electric organ*», i Bibnum (F10, p. 4) «cet appareil, que j'ai
   nommé "organe électrique artificiel"»: és molt probablement **una segona frase de Volta**, més avall a la carta, no
   una frase dels autors de Bibnum. Canvi: a F10, treure «no està clar si és de Volta» i posar «probablement de Volta
   (coincideix amb F3); confirmar al facsímil». Al guió, triar una de les dues i no barrejar-les.
6. **F3 no és una font independent per a les cites.** La pàgina de ChemTeam està refeta a partir de cites d'un llibre
   (no diu quin), la frase de la «inexhaustible charge» hi és entre claudàtors i amb una errada («electric *field*» en
   lloc de *fluid*), i no hi surt Galvani. Canvi: a la taula de cites, F3 només com a confirmació de «artificial
   electric organ» i del torpede; per a la resta, Sallent.
7. **«Prétendue électricité animale de Galvani».** Confirmada en contingut per Sallent («la pretendida electricidad
   animal de GALVANI»), que ho tradueix de l'original. Que F2 i Sallent coincideixin és bona senyal, però **la grafia de
   1800 no s'ha vist**. Canvi: marcar «confirmada en traducció acadèmica (Sallent 2000); grafia pendent de facsímil».
   No posar-la en pantalla en francès fins a veure el facsímil.
8. **F16 (Aldini 1803): és una traducció de l'època.** El prefaci de l'editor diu que el gruix del llibre és la
   traducció d'un manuscrit **en francès** d'Aldini i de dues dissertacions llatines. Les cites són exactes (Prop. XVII,
   p. 47-48; «the left eye actually opened», p. 193), i també Forster, 26 anys, 17-1-1803 (p. 191), i els «three troughs
   combined together, each of which contained forty plates of zinc, and as many of copper» (p. 193). Canvi: a la taula,
   «anglès de 1803, traducció publicada en vida d'Aldini d'un manuscrit seu en francès». Per a la veu, traducció pròpia
   des de l'anglès, indicant-ho.
9. **F42, Salvà: cites confirmades i data de 1804.** Les dues cites són literals al PDF (p. 29, de l'*Adición* del
   14-5-1800; p. 31, de la *Memoria segunda* de 1804), presentades com a text de Salvà. La data «2 de febrer de 1804» no
   és un error de l'eina: F42 la dona a la p. 30, i a la p. 8 diu que la demostració a l'Acadèmia va ser el **22**. F41
   diu 22 (p. 8 i 10). Canvi: a F42, treure «l'eina ha llegit»; posar «2-2-1804 per a la memòria (p. 30), 22-2 per a la
   demostració (p. 8)». Mantenir «el febrer de 1804» al guió.
10. **F45 i F42, Salvà «eclèctic».** F45 sí que diu «eclèctic, enmig dels dos adversaris». Però F42 (p. 29) diu que la
    *Disertación* volia «refutar tanto las teorías de Galvani como las de Volta». No es contradiuen del tot, però el
    matís és diferent: no «entremig» sinó «contra tots dos». Canvi: afegir-ho a F42 i, al guió, dir «ni amb l'un ni amb
    l'altre» atribuint-ho a les dues fonts. A més, F42 inclou Humboldt: Salvà diu que subscriu «el dictamen de este
    sabio».
11. **F15 i «Fets amb una sola font», el jurament de Volta.** Ampère-archives diu que Volta «prête serment» i
    Galvani no. És una segona font, independent de Parent. napoleon.org no parla de jurament, però diu que Volta era
    ciutadà de la Cisalpina i que el maig de 1798 va ser cridat a la guàrdia de la Legione Pavese. Canvi: afegir
    Ampère-archives a la fila; el jurament de **Volta** ja es pot dir (atribuït). El d'**Aldini** continua amb una sola
    font (F15).
12. **F12, F25, F26, Napoleó i Volta: data exacta.** napoleon.org (Pierre Bianco) dona la sessió de l'Institut del
    **7 de novembre de 1801**, amb Bonaparte present, i la medalla d'or de l'Institut proposada per Bonaparte, sobre un
    informe de Biot del 2-12-1801 i notificada per Haüy el 12-12-1801. Ampère-archives parla de tres sessions a finals
    de 1801. Honors: Legió d'Honor 1805, Corona de Ferro 1806, senador 1809, comte 1810 (coincideix amb F12). Canvi:
    afegir la font i les dates; resol el pendent 7 (medalla de l'Institut).
13. **F8, pàgines.** Segons l'eina: el repte de Volta (1795) i la frase de Galvani (1797) són a la **p. 11**; Humboldt
    a la **p. 41**; el rebuig de Pera a la **p. 14** (fonts.md: 11-12, 12, 42 i 15). L'eina avisa d'un possible error
    d'una pàgina: revisar-les a mà. Afegir la referència completa de l'article (*J. Hist. Neurosci.*, 17 (1), 2008, p.
    8-32, segons la meva informació; comprovar-ho). La frase de Banks és «To Professor Volta was reserved the merit of
    bringing his countryman's experiment to this test» (p. 39): és més fina que «atribueix el descobriment a Galvani».
    Citar-la tal qual si es fa servir.
14. **Cita de Humboldt (F8).** Bresadola la treu de l'edició **francesa** de 1799 (*Expériences sur le galvanisme*,
    París, Didot Jeune), p. v i x, que és traducció (de J. F. N. Jadelot) del *Versuche* alemany. Les pàgines romanes
    poden ser del **prefaci del traductor**, no de Humboldt. Canvi: no fer parlar Humboldt amb aquesta frase fins a veure
    qui signa aquelles pàgines.
15. **F7, «no és un descobridor per casualitat».** El resum de Piccolino diu que Galvani «by chance incurred some
    surprising experimental observations», i que la imatge del metge que va a la deriva («meandered aimlessly») és la
    llegenda que vol desmuntar. És a dir: Piccolino accepta l'atzar de l'observació i nega l'atzar del programa. Canvi:
    matisar F7 en aquest sentit. Les altres dades de F7 es confirmen: 6-11-1780 i 26-1-1781 (P.5), «my wife or other»
    (P.5, només en anglès); abril de 1786 (P.7), setembre de 1786, barana de ferro del balcó i el nebot Camillo (P.8);
    1794 sense metall i 1797 (P.14); Volta i la granota com a detector el 1792 (P.14).
16. **F18, any.** La pàgina de Princeton diu 1991 («Originally published in 1991») i no esmenta el pròleg de Cohen.
    Bresadola el cita com a 1992. Canvi: dir «1991» i treure el pròleg de Cohen si no surt en una altra fitxa (Project
    MUSE no s'ha revisat).
17. **Cites de Volta 1795, Galvani 1797 i Galvani «Egli vuole...» (F26).** Continuen sense original. Bresadola cita
    Volta 1795 a partir de Volta 1918, p. 395 (carta inèdita de desembre de 1795, sense destinatari), i Galvani 1797 a
    les *Memorie sulla elettricità animale*, Bolonya, Sassi, p. 17. La frase de F26 no s'ha trobat enlloc més. El
    «duel» de l'enfocament 1 continua depenent de traduccions d'historiador: no és a punt per a la veu.

## Cites per als personatges

| Qui parla | Cita (fonts.md) | Estat | Comprovat a |
| --- | --- | --- | --- |
| Volta 1800, obertura | «Apres un long silence, dont je ne chercherai pas à m'excuser…» | **Només traducció secundària** (contingut confirmat; grafia, no) | F2; Sallent: «Después de un largo silencio, por el que no intentaré excusarme» |
| Volta 1800, nom | «je voudrois l'appeller Organe électrique artificiel» | **Només traducció secundària** | F2; Sallent: «querría llamarle órgano eléctrico artificial». Hi ha una segona frase, «que j'ai nommé…» (F3, F10): problema 5 |
| Volta 1800, torpede | «à l'organe électrique naturel de la torpille, de l'anguille tremblante» | **Només traducció secundària** | F2; Sallent: «la anguila eléctrica [anguille tremblante]», amb el francès entre claudàtors |
| Volta 1800, Galvani | «la prétendue électricité animale de Galvani» | **Només traducció secundària** | F2; Sallent: «la pretendida electricidad animal de GALVANI». No és a F3 |
| Volta 1800, càrrega | «d'une charge indéfectible, d'une action… ou impulsion, perpétuelle» | **Només traducció secundària** | F2; Sallent: «de una carga indefectible, de una acción, o impulso perpetuo»; F3 entre claudàtors |
| Galvani, sobre Volta | «Egli vuole questa elettricità la stessa…» | **No trobada** (només F26, sense obra) | — |
| Galvani 1797 | «which heterogeneity can be summoned…» | **Només traducció secundària** (Bresadola) | F8, p. 11; original: *Memorie*, 1797, p. 17 (no vist). Ampère-archives en dona una altra frase en francès |
| Galvani 1791, imatge | «a minute animal Leyden jar» | **No és de Galvani**: és Piccolino (P.2) | Galvani en trad. alemanya de 1894: «kleine Leydener Flasche», p. 46 / [396]; llatí no vist |
| Volta 1795, repte | «my adversaries should show me the contractions…» | **Només traducció secundària** (Bresadola) | F8, p. 11; original: Volta 1918, p. 395 (no vist) |
| Humboldt 1799 | «galvanism, which does not refer in any way to the cause…» | **Només traducció secundària**, i autoria dubtosa (problema 14) | F8, p. 41 |
| Aldini 1803, la pila | «instead of destroying the principle of Galvanism, tends rather in a powerful manner to support it» | **Confirmada a l'original** (edició de 1803, traducció d'època) | F16, Prop. XVII, p. 47-48 |
| Aldini 1803, Newgate | «the left eye actually opened» | **Confirmada a l'original** | F16, p. 193 |
| Salvà 1800 | «Las ranas son animales de poco precio…» | **Només transcripció secundària** (literal a F42; *Memorias* impreses no vistes) | F42, p. 29 |
| Salvà 1804 | «La que viene del zinc se cubre de ampollitas de gas hidrógeno» | **Només transcripció secundària** | F42, p. 31 |
| Salvà, sense data | «Es preciso que la electricidad hable» | **No trobada** (no fer-la servir, com ja diu fonts.md) | — |

## Dates i fets clau comprovats

| Fet | Estat |
| --- | --- |
| 1780-1781 (primeres notes, espurna), 1786 (abril i setembre) | Confirmat a F7 |
| *De viribus*: presentat el 1789, volum de 1791, surt el 1792 | Confirmat (F13, F8) |
| 1792: *Memoria prima* (5-5) i *terza* (24-11, a Aldini) | Confirmat a F8 |
| 1794: *Dell'uso e dell'attività dell'arco conduttore*, anònim, abril | Confirmat (F8); Ampère-archives diu que hi va haver dos opuscles anònims el 1794, un de Galvani i un d'Aldini |
| 1794: Copley a Volta (discurs de Banks, 1-12-1794) | Confirmat (F8, F12) |
| 1797: *Memorie* a Spallanzani, setembre | Confirmat (F8, Ampère-archives) |
| 1798: jurament | **1798, no 1796** (problema 1) |
| Mort de Galvani: 4-12-1798, Bolonya | Confirmat (F32, Universalis, Wikipedia/Bresadola 1998); a casa del germà (F15, Wikipedia) o a la casa natal (F13): **dues versions**, no dir-ho |
| 20-3-1800 i 26-6-1800; *Phil. Trans.* 90, p. 403-431 | Confirmat (F1, F10, Sallent) |
| 1801: Napoleó i Volta a l'Institut, medalla d'or | Confirmat; sessió del 7-11-1801 (problema 12) |
| Pera: *La rana ambigua* 1986; *The Ambiguous Frog* 1991 | Confirmat (problema 16) |
| Salvà: 19-2-1800, 14-5-1800, febrer de 1804 | Confirmat (F41, F42); dia de 1804, problema 9 |

## Recomanació per a la propera passada

Demanar a l'Arnau que obri ell, des del navegador, el PDF de la Royal Society (DOI 10.1098/rstl.1800.0018) o la còpia
d'Internet Archive `onelectricitye9021800volt`, i que hi busqui les cinc frases franceses: amb això les cites de Volta
passen a «confirmades a l'original». El mateix per al *De viribus* (Internet Archive, còpia Smithsonian de F30) per a
la frase llatina de la fibra muscular i l'ampolla de Leiden.
