# Guia visual del canal

Com es veuen els vídeos de Novum Organon. Parteix del que ha demanat l'Arnau (11-12-2026): dibuixos
animats, no hiperrealisme, combinats amb imatges d'arxiu, ritme ràpid, subtítols amb la paraula subratllada,
cap text superposat a un altre, i bona qualitat a YouTube.

## 0. Estil 3D (decisió de l'Arnau, 29-12-2026): mana sobre els punts 1 i 2

Des del vídeo 005, totes les animacions del canal es fan com a les mostres del 29-12-2026 (`eines/3d/`): **escenes 3D
fetes amb codi** (Blender i Cycles: geometria procedural, superfícies de revolució, materials PBR amb mapa de relleu i
desgast procedural, dispersió i perspectiva atmosfèriques, boira, núvols i fum volumètrics, onades, il·luminació
d'entorn i mapeig tonal), animades en **2,5D**: cada escena es renderitza en imatges fixes per capes i el moviment
(càmera, paral·laxi, partícules, resplendor, llums, reflexos) es fa al muntatge. A cada vídeo, **un o dos plans de gir
de càmera en 3D real** (uns 10 s), als moments que més ho demanen. Els gravats d'arxiu continuen: es posen dins de
l'escena (un quadre a la paret, un full sobre la taula), no a pantalla sencera.

- **Textures:** cap superfície llisa i neta. Fusta, pedra, pell, paper i metall porten variació de color, relleu i
  desgast (més fosc als racons, més gastat on es toca). Prou mostres perquè no surtin taques ni mosaic del
  reductor de soroll: 24 com a mínim als primers plans d'objectes orgànics.
- **Desenfocament de moviment: només per mostrar velocitat** (una cosa que cau, un cop, una guspira, un moviment ràpid
  de càmera). Als moviments lents de càmera i als objectes quiets, cap: la imatge ha de ser nítida.
- **Sempre hi ha moviment a la pantalla** (decisió de l'Arnau, 29-12-2026): cap pla és una imatge quieta. Com a mínim,
  la càmera es mou (paral·laxi entre capes) i hi ha pols, llum o aigua que es mouen; els objectes que la veu anomena
  fan alguna cosa (s'il·luminen, giren, cauen, es contrauen).
- **Desenfocament de profunditat (DOF):** per guiar la mirada cap a l'objecte del qual parla la veu.
- Els objectes continuen tenint sempre el mateix color (granota verda, pila amb discs plata i zinc), i el que es diu es
  veu.
- Cap persona realista generada: els personatges surten amb el seu retrat d'època o amb una silueta.



**Dibuix animat pla sobre paper d'època:** personatges i objectes dibuixats amb traç gruixut i colors plans,
que es mouen damunt de gravats i manuscrits reals, també animats.

Dues capes que sempre conviuen:

| Capa | Què és | Exemple al vídeo 001 |
| --- | --- | --- |
| **Arxiu** | Gravats, portades i manuscrits de domini públic, animats amb profunditat (càmera que hi entra, plans que es separen, tinta que es dibuixa) | El vaixell del frontispici de 1620 que avança entre les columnes |
| **Dibuix** | Personatges i objectes de l'estil del canal, dibuixats per explicar idees | Bacon caricaturitzat que obre una caixa amb els quatre ídols |

Els esquemes i els mapes (fletxes, dates, línies de temps) es dibuixen en l'estil de la capa de dibuix.

**Cada objecte, sempre del mateix color** (decisió de l'Arnau, 14-12-2026). Un objecte que torna a sortir manté els
seus colors en tot el vídeo i entre vídeos, tret que la història demani que canviï: el vaixell del canal (buc taronja,
veles crema, bandera blava), les columnes (crema), el Novum Organum (blau), els quatre ídols (tribu blau, cova taronja,
mercat crema, teatre sèpia). Un objecte diferent però semblant porta un altre color (les naus de Colom, buc marró).

**Intro i final iguals a tots els vídeos** (decisió de l'Arnau, 14-12-2026): la intro de 6 s (les columnes s'alcen,
el vaixell les travessa, el nom del canal) i el final de 18 s (el vaixell s'allunya cap a la posta; la meitat dreta
neta per als elements de la pantalla final de YouTube). Música i efectes, fets amb codi (`musica.py`), sense drets
de tercers. **Des del 005, la intro va després del ganxo** (bloc 1), no al principi: el motor ho fa sol
(`NO_OBERTURA`, `eines/muntatge/video.py`). Així es compleix el punt 3: res de logotip als primers segons.

**Tot el que es diu es veu** (decisió de l'Arnau, 12-12-2026). Tot el que explica la veu té una representació
visual en aquell moment. El color de fons no canvia si no canvia el lloc o la idea.

## 2. Bíblia d'estil (per a totes les eines)

Això es copia a cada indicació (*prompt*) perquè tots els vídeos semblin del mateix canal.

- **Traç:** línia de tinta negra gruixuda i una mica irregular, com feta a mà. Sense degradats ni textures 3D.
- **Color:** fons de paper vell (crema clar), tinta sèpia per a les ombres, i **dos colors vius per vídeo**
  triats segons el tema (per exemple, blau i taronja al 001). Mai més de quatre colors en un mateix pla.
- **Personatges:** caricatura amable, cap gran i cos petit, basada en retrats d'època de domini públic. Cada
  personatge té una *fitxa de referència* (de cara, de perfil, tres expressions) que s'usa a totes les escenes.
- **Moviment:** exagerat i elàstic (estirar i arronsar), sense moviments de càmera que marregin.
- **Originalitat:** no imitem l'estil recognoscible de cap canal ni cap estudi conegut. Les indicacions
  mai diuen «a l'estil de…» cap marca, artista viu ni sèrie.

## 3. Ritme

- **Primers 5 segons:** una imatge en moviment i la pregunta del vídeo. Res de logotip ni d'introducció.
- **Canvi de pla cada 2–4 segons** de mitjana. Cada frase del guió té, com a mínim, una imatge pròpia.
- **Un canvi gran cada 20–30 segons:** canvi de capa (d'arxiu a dibuix), un mapa o un esquema que es construeix.
- **Música i efectes de so** suaus, sempre per sota de la veu.
- **Seguretat:** cap llampec ni parpelleig de més de tres canvis forts de llum per segon.

## 4. Text a la pantalla: cap superposició

Regla general: **en cada moment, una sola capa de text visible.**

| Text | On va | Quan |
| --- | --- | --- |
| Rètols (noms, dates, llocs) | Terç superior, a l'esquerra | Mai al mateix temps que un altre rètol |
| Subtítols animats (només clips de TikTok, Instagram i Facebook) | Entre el 60 % i el 75 % de l'alçada, centrats; lliure el 20 % inferior i el 15 % de la dreta, que tapen el títol i els botons | Sempre que hi ha veu |
| Text que forma part d'un gravat | Es deixa veure, però si coincideix amb la franja dels subtítols, s'emmarca o es mou la càmera | — |

- Els rètols del vídeo llarg es fan **sense paraules quan es pugui** (dates, xifres, noms propis), perquè el
  vídeo té tres pistes d'àudio.
- **Si cal text, sempre en anglès** (decisió de l'Arnau, 11-12-2026): rètols, etiquetes d'esquemes i mapes,
  pantalla final, logotip i qualsevol text genèric de la imatge, tant al vídeo llarg com als Shorts. Ni en català
  ni en castellà, perquè la imatge és la mateixa per a les tres pistes. Les cites d'època es mostren en la llengua
  original (llatí, italià, francès…).
- Excepció: els clips de TikTok, Instagram i Facebook porten els subtítols gravats en castellà.
- Els subtítols no tapen mai cap rètol: si coincideixen, el rètol s'avança o es retarda.

## 5. Subtítols amb la paraula subratllada

Clips de TikTok, Instagram i Facebook: en castellà. Shorts de YouTube: des del 25-12-2026 (sí de l'Arnau al pla
d'audiència) porten subtítols gravats en anglès, com tot el text de la imatge, amb el format 2 de
`eines/muntatge/shorts2.py` (ganxo gran els 3 primers segons, fons difuminat, subtítols a l'alçada 1450 de 1920,
res a la franja de baix). També porten els CC en tres idiomes, perquè YouTube no llegeix el text gravat.
Els vídeos llargs no porten subtítols gravats, només els CC en tres idiomes (decisió de l'Arnau, 11-12-2026).

- Dues línies com a màxim, 32 caràcters per línia com a màxim.
- La paraula que es diu en aquell moment queda **subratllada amb el color viu del vídeo**. La resta, en blanc
  amb contorn fosc.
- **Com es faran:** ElevenLabs pot tornar l'àudio amb el temps de cada caràcter. Ampliarem `eines/veu/`
  perquè, a més de l'MP3, generi un fitxer de subtítols animats (`.ass`) per idioma, que després es crema al
  clip. No té cap cost afegit. *Cal comprovar el format exacte de l'API abans de programar-ho.*
- Al vídeo llarg: subtítols tancats (CC) en català, castellà i anglès, que surten del mateix flux.

## 5b. Personatges que parlen

Decisions de l'Arnau (12-12-2026):

- **El personatge parla en primera persona** i només diu les seves cites (línies `> **Nom:**` del guió, amb la
  seva veu). Mai explica la seva vida en tercera persona: això ho fa el narrador.
- **La boca només es mou quan parla el personatge**, segons el `.json` de temps que genera l'eina de la veu.
  Mentre parla el narrador, el personatge escolta o fa el que la veu explica, amb la boca tancada.
- **Mandíbula de paper tallada en diagonal:** el cap retallat del gravat es parteix per la boca, amb un tall que
  va de la comissura de darrere cap a on mira la cara. La mandíbula gira des de darrere i s'obre per davant,
  sincronitzada amb la veu amb Rhubarb Lip Sync. La silueta segueix el perfil de la cara a l'altura de la boca.
  Interior fosc i llengua als sons oberts; sense dents. A cada personatge cal marcar els dos punts de la boca i
  cap a on mira.

## 6. Arxiu animat: normes

- Només obres de domini públic o amb llicència compatible, anotades a `imatges.md`.
- L'animació **no canvia el contingut històric** de la imatge: no hi afegeix persones, objectes ni text.
  Si una escena és una recreació, es diu (rètol o veu).
- **Etiqueta de YouTube:** els dibuixos animats no la necessiten. Cal marcar «Contingut alterat o sintètic: Sí»
  si animem un retrat de manera realista (que sembli una persona real movent-se) o si generem una escena
  d'aspecte fotogràfic que no va passar. Es decideix a cada vídeo i s'anota a `fitxa.md`.
- Les escenes recreades (com la gallina a la neu del vídeo 001) es fan sempre en estil dibuix i es presenten
  com a recreació.

## 7. Eines: opcions per triar (decisió de l'Arnau, és una despesa)

Preus consultats per Fliki el 27-11-2026. Cal confirmar-los a la web de cada eina abans de pagar.

| Eina | Per a què ens serviria | Preu de partida | Notes |
| --- | --- | --- | --- |
| **Google Flow** (models Veo) | Primeres proves; animar gravats sense canviar-los | Gratis amb 50 crèdits al dia; Google AI Plus 4,99 $/mes | Les condicions d'ús comercial del pla gratuït no estan clares: les proves, sí; el vídeo publicat, amb pla de pagament. Comprovar si deixa marca d'aigua visible |
| **Kling** | Personatges de dibuix amb molt de moviment | 10 $/mes (6,99 $ el primer mes) | El pla bàsic gratuït no permet ús comercial. Animació molt viva, però de vegades cal repetir la presa |
| **Runway** | Personatges coherents entre escenes i edició | 15 $/mes (12 $ en pagament anual) | Uns 52 segons de vídeo al mes amb el pla bàsic: només unes quantes escenes d'un vídeo de 8–12 minuts |
| **DaVinci Resolve** (ja previst) | Muntatge, profunditat 2.5D dels gravats, so, exportació | Versió gratuïta | Ja és al flux (pas 6b) |

**Proposta:** una prova pilot amb tres escenes del vídeo 001 (el vaixell del frontispici, els quatre ídols i
la gallina a la neu) feta amb els crèdits gratuïts de Flow. Si l'estil convenç, triar **un sol** pla de pagament
(Kling o Runway) per al primer mes i mesurar quants segons útils dona.

## 8. Qualitat d'exportació

- **Vídeo llarg:** 3840×2160 (4K) si es pot; les eines d'IA no arriben a 4K, així que caldria ampliar les
  imatges. Si no, 1920×1080. La freqüència d'imatges és la de la font (24 fps si tot surt de les eines d'IA),
  sense barrejar-ne de diferents.
- **So:** −14 LUFS integrats i pic real per sota de −1 dBTP. És una referència de la indústria, no una norma
  publicada per les plataformes.
- **Shorts i clips:** 1080×1920 vertical, amb les zones lliures de l'apartat 4.
- **Miniatura del vídeo llarg:** 1280×720 (16:9), JPG o PNG, menys de 2 MB; un sol element gran; pot portar text
  curt en anglès (decisió de l'Arnau, 17-12-2026). Quatre per vídeo (vegeu `calendari.md`). Cal tenir el canal verificat per pujar-ne. Als Shorts es tria un fotograma.

*El `revisor-normes` no ha pogut obrir les pàgines oficials de YouTube, TikTok i Meta: aquestes xifres s'han
de tornar a contrastar abans de la primera publicació.*
