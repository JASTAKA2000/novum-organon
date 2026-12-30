# Revisió de normes, vídeo 005 (30-12-2026)

- Revisor: `revisor-normes`, en una sessió separada del `posicionament`. Només lectura.
- Material: `publicacio.md` (esborrany del 30-12-2026), guions, `fonts.md`, `imatges.md`, `arxiu/llicencies.md`, `arxiu/fonts.json`,
  `revisions/09`, `estat.md`, `muntatge/b01.py`-`b14.py`, `eines/3d/v25/escenes.py`, `CLAUDE.md`, `estrategia.md`, `descobribilitat.md`,
  `guia-visual.md` i, com a model, la revisió 15 del 004.
- Llargades: descripcions es 4.332, ca 4.280 i en 4.178 bytes. Títols es: T1 48, T2 55, T3 49 caràcters. Shorts: de 32 a 43 caràcters.
  Etiquetes: 19, amb 400 caràcters. Capítols: quadren amb les durades donades (total 708,0 s); el més curt fa 23,9 s.

## Veredicte

**Apte amb correccions** (3 obligatoris i 1 condició abans de pujar). Els títols i els Shorts compleixen la regla 8. El contingut
sintètic està declarat. Hi ha tots els crèdits obligatoris de la revisió 09.

## Cal corregir

1. **Crèdit d'I16** (Short S4, clip C3 i descripcions llargues): el gravat de Berthault mostra la primera sessió, de 1796. Cal dir
   «Primera sesión del Instituto Nacional (1796), grabado de P.-G. Berthault, Paris Musées, CC0» (i el mateix en ca i en).
   **Aplicat** el 30-12-2026.
2. **Format dels Shorts:** «subtítols gravats en anglès (format 2, `shorts2.py`)» contradiu `estrategia.md` (punt 7) i
   `guia-visual.md` (punt 5) d'aquesta branca, i `shorts2.py` no hi és. Opció (b): «sense subtítols gravats; només els CC en tres
   idiomes». **Aplicat** l'opció (b).
3. **Capítols i durada** calculats amb durades provisionals. Cal recalcular-los amb els `bNN.mp4` renderitzats (o el vídeo final),
   corregir la durada (11:48) i les durades dels Shorts, i comprovar que cap capítol fa menys de 10 s. Fins llavors no es puja. **Aplicat** el 30-12-2026 amb `inicis-blocs.json` del muntatge (5: 3:21, 7: 4:38, 9: 6:20; total 707,9 s).

**Condició abans de pujar:** quan hi hagi miniatures i Shorts renderitzats, cal passar-los pel `revisor-normes`, un per un (que el
text no tapi la boca tancada de Galvani; que la C no presenti la pila com una còpia d'un peix sense l'interrogant).

## Opcional

1. I10: afegir la llicència de l'escaneig de BHL (CC BY 2.0) i l'enllaç.
2. Capítol 3: «Electricidad animal: la fibra como botella de Leiden».
3. *De viribus*: «1791, publicado en 1792».
4. I1 i I7: CC BY 4.0 de Wellcome és correcte.
5. El pendent d'imatges fetes amb IA es pot tancar: tot és d'arxiu o fet amb codi i Blender.
6. T3 és correcte.
7. `fitxa.md`: crear-ne una de curta o apuntar que `estat.md` i `publicacio.md` la substitueixen des del 005.
8. Música feta amb codi: confirmar-ho si no ho està.

## Comprovat i correcte

Regla 8 als títols (T1, T2, T3) i als Shorts; descripcions i capítols fidels al guió i a `fonts.md`; crèdits CC BY complets i
coincidents amb els blocs; etiqueta de contingut sintètic correcta (veu sintètica de persones reals); cap indici de contingut
repetitiu; metadades sense termes enganyosos; comentari fixat; clips en castellà amb l'etiqueta d'IA. Durada per sobre de 7-9 min,
però la regla val des del 006.

## Confirmació (30-12-2026)

**Confirmat: apte per pujar en privat** el vídeo principal, les quatre miniatures i els Shorts S1, S2 i S3. Obligatoris 1 i 2
aplicats; capítols iguals a `inicis-blocs.json` (707,93 s, cap capítol de menys de 10 s). Miniatures: textos fidels, de tres
paraules com a màxim, la C amb interrogant, la D sense tapar la boca de Galvani, cap cos humà. Shorts sense subtítols gravats;
rètols en anglès i fidels. Vídeo principal sense text francès.

Calia corregir el S4: en vertical, el rètol «COUNT, 1810» quedava tallat. **Corregit** el mateix dia (línia de temps més
estreta i rètols alterns a dalt i a baix) i comprovat al fotograma del segon 14.
