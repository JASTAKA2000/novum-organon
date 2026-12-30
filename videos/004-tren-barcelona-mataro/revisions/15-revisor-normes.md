# Revisió de normes, vídeo 004 (21-12-2026)

- Revisor: `revisor-normes`, en una sessió separada del `posicionament`. Només lectura.
- Material revisat: `publicacio.md` (esborrany del 21-12-2026), `fitxa.md` (amb els canvis sense commit), `guio-ca.md`
  (esborrany 6), `guio-es.md` (cites), `fonts.md`, `imatges.md`, `arxiu/llicencies.md`, `revisions/14-revisor-visual.md`,
  `muntatge/shorts.json`, `muntatge/miniatures.py`, `muntatge/b01.py` a `b12.py` (quines imatges d'arxiu surten a cada
  bloc), les quatre miniatures renderitzades (`/root/treball/004-tren-barcelona-mataro/Miniatura A-D.jpg`, mirades
  una per una) i les durades dels blocs ja renderitzats (`intro`, `b01`-`b03`, `final`). `CLAUDE.md` (regles 3, 5 i 8),
  `linia-editorial.md`, `descobribilitat.md` i `estrategia.md` (punts 7 i 8, clips en castellà).
- Llargades comprovades amb un script: descripcions ca 3.983, es 3.958, en 3.878 bytes (< 5.000), sense `<` ni `>`;
  títol més llarg, T1 en, 70 caràcters.

## Veredicte

**No llest per publicar: 6 canvis obligatoris.** Els títols T1-T3, els títols i les descripcions dels quatre Shorts i
la descripció llarga compleixen la regla 8 i no són clickbait; el contingut sintètic està marcat; el tema de
l'esclavitud té context educatiu clar. Els problemes són d'imatges a les miniatures C i D, d'un rètol en pantalla
(S3), d'un crèdit CC BY d'un Short, dels clips en castellà i dels temps dels capítols.

## Canvis obligatoris

1. **Miniatura C fa servir una imatge no aprovada per a la pantalla.** `muntatge/miniatures.py`, miniatura C:
   `lamina(ctx, "I23.png", ...)`. La revisió 14 diu d'I23: «Origen poc documentat (un blog): no en pantalla» i
   «Les imatges només de referència (I22, I23, I24, I26) no surten al vídeo». A més, el monument de 1877 no surt al
   guió ni a la descripció, i la història de la locomotora al pedestal de 1877 és a les dubtoses de `fonts.md`.
   → **Treure la miniatura C de la prova** (deixar A, B i D), o refer-la amb una imatge aprovada (per exemple I20,
   la Llotja, o un dibuix del canal) i mantenir el text «MONEY, / STATE / & MEMORY». Corregir també la docstring
   («Només imatges aprovades a revisions/14-revisor-visual.md»), que ara no és certa, i el comentari «# C: el monument
   de 1877 a la locomotora».

2. **Miniatura D presenta la rèplica de 1948 al costat de «FIRST IN SPAIN?» sense dir que és una rèplica.**
   La revisió 14 (I5) posa la condició: «Només com a imatge de la rèplica, mai de la locomotora de 1848». Amb el text
   de la miniatura, la foto es llegeix com el tren de 1848. → `miniatures.py`, miniatura D: afegir un rètol petit
   sobre la foto o al peu, `"1948 REPLICA"` [F5, F6, F8: encarregada el 1947 i estrenada el 1948], o no fer servir
   la miniatura D. (El retall `(0.43, 0.24, 0.90, 0.80)` sí que deixa fora la tripulació i la dona: correcte.)

3. **Rètol en pantalla del Short 3: «1.44 m» sense «about».** `muntatge/shorts.json`, `3-ample`:
   `["Mataró, 1848: laid at 1.44 m,", "then relaid wider"]` →
   `["Mataró railway: laid at about", "1.44 m, then relaid wider"]`.
   `fonts.md` diu «d'uns 1,44 m» [F3, F18, F21] i el guió, el títol i la descripció del S3 hi posen «uns»; el rètol és
   l'únic lloc on la xifra surt com a exacta (mateix cas que el «about 0.2 mm» del Short 4 del 003). A més, amb
   «Mataró, 1848:» davant, el rètol diu que la via d'1,44 es va posar el 1848, i el guió la data el 1847 (rètol «1847»
   del bloc 8); per això es treu l'any. A `publicacio.md`, taula dels Shorts, columna «Títol en pantalla» del S3:
   `Mataró, 1848: laid at 1.44 m, then relaid wider` → `Mataró railway: laid at about 1.44 m, then relaid wider`.

4. **Crèdit CC BY 4.0 que falta al Short 3.** El S3 és el bloc 8, i el mapa del bloc 8 és l'«esquema a partir de
   Coello, 1862, I27» (`b08.py`, línia 6). `publicacio.md` ja diu que el crèdit d'I27 és obligatori «encara que només
   sigui la base». → `publicacio.md`, S3, afegir una fila «Crèdits» (o afegir-ho al final de la descripció) en els tres
   idiomes:
   - ca: `Mapa a partir de Francisco Coello, Atlas de España y sus posesiones de Ultramar: Barcelona (1862), Instituto Geográfico Nacional (IGN), via Wikimedia Commons. CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).`
   - es: `Mapa a partir de Francisco Coello, Atlas de España y sus posesiones de Ultramar: Barcelona (1862), Instituto Geográfico Nacional (IGN), vía Wikimedia Commons. CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).`
   - en: `Map based on Francisco Coello, Atlas de España y sus posesiones de Ultramar: Barcelona (1862), Instituto Geográfico Nacional (IGN), via Wikimedia Commons. CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).`

   El mateix crèdit ha d'anar al text del clip en castellà del S3 (vegeu el punt 5).

5. **Falten les dades dels clips en castellà per a Instagram, TikTok i Facebook.** `CLAUDE.md` (Format) i
   `estrategia.md` (punts 7 i 8: tres clips per vídeo llarg, exportats nets, i «s'activa sempre l'etiqueta de
   contingut generat amb IA») ho demanen, i `publicacio.md` no en diu res. → Afegir a `publicacio.md` una secció
   «Clips en castellà (Instagram, TikTok, Facebook)» amb:
   - quins clips es pugen (proposta: S2, S3 i S4 amb la pista castellana; el S1 també es pot fer) i les dates;
   - el text de cada clip, en castellà: el de la descripció es del Short corresponent, més
     `Narración con voz sintética (IA).` (o «Narración y voces de los personajes...» al S4) i `Vídeo completo en
     YouTube: @NovumOrganum-Education` (a Instagram i TikTok els enllaços del text no funcionen);
   - el crèdit CC BY 4.0 de Coello al clip del S3 (obligatori 4);
   - **etiqueta d'IA activada**: TikTok, «Contingut generat per IA» a la configuració de la publicació; Instagram i
     Facebook, «Etiqueta d'IA» («AI info»). La veu sintètica és realista i les veus dels personatges diuen frases de
     persones reals: totes dues plataformes demanen marcar-ho;
   - els rètols en pantalla en anglès (`guia-visual.md`) i els subtítols animats en castellà gravats a la imatge;
   - res de música de les biblioteques de les aplicacions ni de marques d'aigua.

6. **Capítols: els temps no coincideixen amb el muntatge.** Els blocs renderitzats duren més que la veu: `b01.mp4`
   50,6 s (veu 48,1), `b02.mp4` 36,6 s (34,6), `b03.mp4` 76,8 s (73,3). Ja al capítol 2 hi ha 2,5 s de diferència
   i al 3, 4,5 s; si cada bloc té la mateixa cua, al bloc 12 serà de més de 25 s, i la durada total, d'unes 11:20
   en lloc de 10:54. → Abans de pujar el vídeo, **recalcular els 12 temps** de `publicacio.md` («Capítols» i les
   tres descripcions) amb les durades reals dels `bNN.mp4` (o de `final` muntat), i corregir la «Durada calculada»
   de `publicacio.md` i `fitxa.md`. Comprovar que el bloc 6 continua fent 10 s o més. (Era el pendent 2 de `publicacio.md`; amb els fitxers renderitzats ja se sap que cal fer-ho.)

## Canvis opcionals

1. **Enllaç a la imatge en els crèdits CC BY.** CC BY 4.0 demana un enllaç al material «quan sigui raonablement
   possible», i en una descripció de YouTube ho és. Al 003 es va acceptar sense, i hi ha marge de bytes (uns 1.000).
   Proposta, als tres idiomes, darrere de cada crèdit CC BY:
   `https://commons.wikimedia.org/wiki/File:CHBcn-Mataró_built_Jones&Potts-1848_Replica_MTM-1948.jpg` (I5) i
   `https://commons.wikimedia.org/wiki/File:Atlas_de_España_y_sus_posesiones_de_Ultramar._Barcelona.jpg` (I27).
2. **I5 també es vira de color.** A la miniatura D (i probablement al bloc 11) la foto surt en to sèpia. Crèdit:
   «..., retallada» → «..., retallada i virada a sèpia» (es: «recortada y virada a sepia»; en: «cropped and
   sepia-toned»). CC BY 2.0 no ho exigeix, però és més exacte.
3. **Cita literal al títol del S4 en castellà.** «Por primera vez en España» va entre cometes però l'original és
   «por primera vez se han verificado en España» [F39], i la descripció es diu «Las citas de época, en su original
   castellano». Proposta per al títol es: `«Por primera vez [...] en España»: El Fomento y el tren de Mataró (1848)`,
   o treure les cometes. (El títol del bloc 9 del guió es té el mateix; no és obligatori perquè no afegeix cap
   detall, regla 8.)
4. **Short 2 i I10.** Quan es renderitzin els Shorts verticals, comprovar que el retall vertical del bloc 2 no amplia
   les figures petites d'I10 ni les dels carros d'I10d (condicions de la revisió 14). Ara a `/root/treball/` no hi ha
   cap Short renderitzat, tot i que `publicacio.md` diu «Els quatre ja muntats»: canviar-ho per «definits a
   `muntatge/shorts.json`».
5. **Crèdits de cortesia al S2**: «Imatges: F. Mialhe (1839, Library of Congress) i E. Laplante (1857, CC0), via
   Wikimedia Commons.» No és obligatori (domini públic i CC0).
6. **`fitxa.md`, Estat**: diu que les traduccions són «pendents del `revisor-linguistic`», però ja hi ha la
   revisió 13. Actualitzar-ho.
7. **Música**: el pendent 5 («confirmar original del canal») s'ha de tancar abans de publicar; si no és pròpia, cal
   el crèdit o la llicència a la descripció.

## Comprovat i correcte

- **Regla 8, títols del vídeo.** T1 (títol del guió, [F11, F12, F36, F45, F46]), T2 (pregunta oberta, [F2, F25,
  F39]) i T3 («creador» entre cometes, paraula d'Arrillaga [F45]): cap no diu «pare», «creador» ni «primer d'Espanya»
  com a fet. Les versions es i en diuen el mateix. Cap majúscula seguida ni exclamació.
- **Regla 8, Shorts.** S1: frase d'Arrillaga, en pregunta i entre cometes [F45]; monument davant l'estació [F46];
  «gairebé onze anys» [F2]. S2: primer tram, 19-11-1837 [F2, F30, F31], llista de treballadors tal com F2, atribuïda a
  Moyano. S3 (títol i descripció): «uns 1,44 m», «uns 1,67 m», excepció de 1847 atribuïda a Moreno amb «que no en dona
  la font» [F38]. S4: cita d'*El Fomento* [F39], «centenars» (no la xifra), mort de Biada el 2-4 [F9, F10, F21].
  Rètols en pantalla S1, S2 i S4: correctes.
- **Miniatures A i B.** A: la pregunta del títol, sobre l'estació de 1849 (I25, domini públic; el crèdit hi és,
  condicionat a fer servir la A). B: «HAVANA 1837 / BARCELONA 1848» [F2, F3, F25] sobre I10; el text no toca les
  figures. Totes dues honestes i coherents amb el vídeo.
- **Clickbait**: cap. Res de «secret», «oblidat», «la veritat sobre», ni cap paraula sobre Biada i l'esclavitud als
  títols o a les miniatures.
- **Esclavitud (normes de YouTube sobre contingut sensible i violent).** El tema es tracta amb context educatiu
  explícit (descripció: «Per a qui: repàs i ampliació...», fonts acadèmiques), sense imatges de violència ni
  primers plans de persones esclavitzades, i amb la formulació atribuïda de `fonts.md` [F1, F34]. La descripció no
  diu «negrer» ni que el tren es pagués amb diners de la trata. Compleix les normes de comunitat; si el canal es
  monetitza, pot tenir anuncis limitats, cosa que no afecta la publicació.
- **Contingut sintètic**: casella «Sí» al vídeo i als quatre Shorts, i línia de veu sintètica a totes les
  descripcions (la del S4, amb els personatges).
- **Crèdits CC BY a la descripció llarga**: I5 (Bonaventura Leris, CC BY 2.0, retallada) i I27 (Coello, IGN,
  CC BY 4.0, base dels mapes), amb el text de la llicència enllaçat, en els tres idiomes; coincideixen amb els
  blocs (`b11.py`, `b08.py`) i amb la revisió 14. Els de cortesia, complets. I6 i les imatges de referència no hi són.
- **Descripcions**: < 5.000 bytes; les dues primeres línies diuen el tema amb les paraules clau; capítols en format
  correcte (0:00, 12 capítols, cap de menys de 10 s amb els temps actuals); tres hashtags; traduccions pròpies
  indicades.
- **Etiquetes**: 411 caràcters (< 500), concretes, sense noms d'altres canals ni paraules enganyoses.
- **Contingut repetitiu**: estructura, títols i miniatures diferents del 001-003 i guió amb mirada pròpia
  (historiografia del «creador»). No sembla contingut en sèrie.

## Confirmació (21-12-2026)

Comprovats els sis obligatoris sobre `muntatge/miniatures.py`, `muntatge/shorts.json`, `publicacio.md`, `fitxa.md`,
les miniatures renderitzades (C i D mirades de nou) i els fitxers de `/root/treball/004-tren-barcelona-mataro/`.

1. **Miniatura C**: ara fa servir I20 (la Llotja, Roca Sallent, domini públic, aprovada a la revisió 14 i ja
   creditada a la descripció); text «MONEY, / STATE / & MEMORY» sense canvis. Comentari del codi corregit. **Fet.**
2. **Miniatura D**: rètol «1948 REPLICA» sota la foto, llegible; el retall continua deixant fora les persones. **Fet.**
3. **Rètol del S3**: `["Mataró railway: laid at about", "1.44 m, then relaid wider"]` a `shorts.json` i a la taula
   de `publicacio.md`. **Fet.**
4. **Crèdit CC BY 4.0 de Coello al S3**: fila «Crèdits» en ca, es i en, i al text del clip C2. **Fet.**
5. **Clips en castellà**: secció nova amb els clips, les dates, el text en castellà de cada un, la línia de veu
   sintètica, l'etiqueta d'IA activada a TikTok, Instagram i Facebook, el crèdit de Coello al C2 i el nom del canal en
   lloc de l'enllaç. **Fet.**
6. **Capítols**: els 12 inicis coincideixen amb la suma de les durades reals de `b01.mp4` a `b12.mp4` (intro de 6 s);
   el vídeo final, `Novum Organum 004 (ca).mp4`, fa 687,1 s (11:27), com diuen `publicacio.md` i `fitxa.md`. Els
   capítols són iguals a les tres descripcions i el més curt (bloc 6) fa 14 s. **Fet.**

Descripcions, tornades a comptar: ca 4.200, es 4.174 i en 4.093 bytes (< 5.000), sense `<` ni `>`. Ara porten
també els enllaços de Commons dels crèdits CC BY (opcional 1).

**Veredicte: apte.** No queda cap obligatori pendent. Pendents de l'Arnau que no són d'aquesta revisió: el títol final
i les miniatures que es proven, el crèdit d'I25 només si es fa servir la miniatura A, la confirmació de la música i les
fonts pendents abans de publicar que llista `publicacio.md`. Detall menor (opcional): les durades dels Shorts a la
taula (48, 35, 49 i 49 s) es poden posar al dia amb els blocs reals (50,6; 36,6; 51,8 i 51,2 s).
