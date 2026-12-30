# Revisió visual. Vídeo 005 (imatges.md del 30-12-2026, imatges baixades a arxiu/ i muntatge b01-b14)

- Revisor: `revisor-visual` (30-12-2026), en una sessió separada de l'`investigador` i de qui ha fet el muntatge. Només lectura.
- Material revisat: `imatges.md`, `arxiu/llicencies.md`, `arxiu/fonts.json`, `guio-ca.md`, `guia-visual.md` (apartats 0, 4, 5b, 6 i 8), `CLAUDE.md` (regles 3 i 8), `muntatge/comuns005.py` i `b01.py`-`b14.py`, `eines/muntatge/v25.py` i `eines/3d/v25/escenes.py`.
- He mirat una per una les 17 imatges baixades (I1, I2, I4-I8, I10-I13, I15-I17, I19-I21), i ampliacions d'I8, I15 i I19.
- Llicències: totes «acceptada» al flux, sense restriccions; cap discrepància amb `imatges.md`, excepte el crèdit d'I10.
- `escenes.py` posa el full sencer sobre la taula (`full:`) o dins d'un marc (`quadre:`): qualsevol text imprès al full es veu.

## Veredicte

**Apte amb correccions.** Llicències correctes; cap cos humà al bloc 10. Però hi ha text en francès a la pantalla (I16 i I10), dues imatges que no mostren el que diu la veu (I4 i I6) i quatre rètols que diuen més del que diu la imatge (I8 «1778», I11 «NICHOLSON, 1797», I16 «7-11-1801», I1 «PICCOLINO»).

## Imatge per imatge (resum)

| # | Què es veu | Resultat |
| --- | --- | --- |
| I1 | Galvani, litografia, boca tancada (CC BY, Wellcome) | Correcta; treure «PICCOLINO» a b12 |
| I2 | Institut de Ciències de Bolonya, s. XVIII | Correcta; resolució baixa |
| I4 | Tav. 3: potes sobre taules amb arcs; cap barana | No mostra la barana de 1786 |
| I5 | Ampolla de Leiden (Winkler, 1746) | Correcta; resolució ínfima |
| I6 | Tab. II del *De viribus*, no la portada (CC BY) | No serveix com a portada |
| I7 | Volta, litografia de Fontani (CC BY) | Correcta |
| I8 | Pati de Pavia, xilografia de 1888 | El rètol «1778» la fa passar per d'època |
| I10 | Torpede de Bloch; peu amb «La Torpille» | Text francès: retallar |
| I11 | Òrgan elèctric del torpede (CC BY) | No és de Nicholson |
| I12 | Somerset House, 1817 | Correcta |
| I13 | Banks, gravat | Correcta |
| I15 | Phil. Trans. 1800, Plate XVII | Correcta, sense francès llegible |
| I16 | Primera sessió de l'Institut (1796), peu francès gran | Text francès i data equivocada |
| I17 | Aldini, gravat de 1803 (CC BY) | Correcta |
| I19 | Aldini 1804, campanes de vidre; cap cos humà | No es fa servir |
| I20 | Rellotge astronòmic de 1877 (text en castellà) | Substitut feble |
| I21 | Salvà, retrat pòstum de 1900 | Correcta, sense data |

## Cal corregir

1. I16: retallar el peu francès i el segell (10 % inferior) i tornar a renderitzar `full_I16`.
2. I10: retallar el bloc dels noms (on surt «La Torpille») a b05 i a l'escena `pila_peix` de b08.
3. I6 no és la portada: a b03 «Lo publica en latín» cal la portada amb el títol llatí (o un pla de codi); I6 es pot fer servir en un altre lloc sense rètol de data. A `imatges.md`, descriure I6 com a «Tab. II».
4. I8: rètol «UNIVERSITY OF PAVIA» (o «PAVIA, 1888 VIEW»), no «1778».
5. I16: rètol sense data («NATIONAL INSTITUTE, PARIS»); «7-11-1801» al pla següent.
6. I11: sense rètol de persona; «NICHOLSON, 1797» sobre el torpede (I10 retallat) o en un pla de codi. L'`investigador` ha d'identificar l'origen d'I11.
7. b12: treure «PICCOLINO» del retrat de Galvani; posar «PICCOLINO, 1998» en un pla de codi.
8. I4 i la barana de 1786: recreació en estil dibuix amb el rètol «RECONSTRUCTION» (o la làmina de la barana, si n'hi ha); I4 per a una altra frase.
9. Crèdits obligatoris a la descripció: Wellcome Collection, CC BY 4.0, per a I1 (V0002155), I6 (L0029687), I7 (V0006104), I11 (L0006121EB) i I17 (V0000098); M. E. Bloch, *Ichthyologie*, làmina 122, Biodiversity Heritage Library (I10).

## Opcional

1. Zoom final més baix (cap a 1,15) per a les imatges de poca resolució: I5, I21, I2, I12, I13, I20.
2. I21: rètol petit «PORTRAIT, 1900» si algun dia parla.
3. I20: millor un pla de codi «BARCELONA», o retallar el rellotge.
4. I15: es pot posar al costat del retrat de Volta que parla (b08). Anotar-ho a `imatges.md`.
5. Un pla de codi amb «1856» per a *Household Words* (bloc 2).
6. I17: posar el rètol quan la càmera ja ha deixat fora el peu.
7. I12: crèdit de cortesia «Somerset House, 1817», sense autor.
8. I19: corregir la descripció o treure-la de la taula.

## Crèdits de cortesia recomanats

I2 University of Bologna Library; I4 Tav. 3, J. Zambelli; I5 J. H. Winkler (1746); I8 *Le cento città d'Italia* (1888); I12 Somerset House, 1817; I13 N. Schiavonetti a partir de T. Phillips (1812); I15 Basire, Phil. Trans. 1800, Library of Congress; I16 P.-G. Berthault, Paris Musées, CC0; I20 *La Ilustración Española y Americana* (1877); I21 J. M. Marquès (1900), Reial Acadèmia de Medicina de Catalunya.

## Nota

Condicions del guió comprovades: Galvani i Banks no parlen; Volta i Aldini parlen amb retrat d'època; Salvà parla sense boca; bloc 10 sense cossos. Cap retrat s'anima de manera realista: no cal l'etiqueta de contingut sintètic.
