# Revisió del guió. Vídeo 005 (esborrany 2)

- Revisor: `editor-guio` (23-12-2026). No he escrit el guió. He llegit l'esborrany 2 de `guio-ca.md` (commit 72e7dd0)
  contra `fonts.md`, les condicions de `revisions/02-verificador-fonts.md` i els informes 03 i 04.
- **Veredicte: Cal canviar.** Només queda **un** canvi obligatori: la frase sobre l'arc que «descarrega» l'ampolla
  (bloc 3). Els 11 canvis obligatoris de la revisió 03 estan resolts, i cap no es repeteix.

## Canvi obligatori que queda

1. **Obligatori.** Bloc 3: «La lògica de Galvani és aquesta. Si el múscul és com una ampolla carregada, l'arc de metall
   no fa l'electricitat: la descarrega. Per a ell, el metall és un conductor [F8, F36, F48].»
   **`fonts.md` no diu que l'arc «descarregui» l'ampolla.** Les fonts només diuen tres coses:
   - F48: la fibra és com una petita ampolla de Leiden, i el múscul, com una bateria d'ampolles (hipòtesi).
   - F36: l'ampolla de Leiden és l'instrument amb què Galvani explica la granota.
   - F8: el títol de l'opuscle de 1794 és *Dell'uso e dell'attività dell'arco conduttore*. D'aquí surt el «conductor».

   Que l'arc «descarrega» l'ampolla és una deducció del model, i la narració la presenta com el raonament de Galvani.
   El mateix guió ho reconeix a les seves fonts: «a confirmar pel `verificador-fonts`». Fins que el verificador la
   confirmi en una font, cal reformular-la com a deducció i quedar-se amb el que sí que hi és («conductor»).
   Proposta: «Del seu model se'n dedueix una altra lògica. Si el múscul és com una ampolla carregada, l'arc de metall
   no fa l'electricitat: només la condueix. Galvani mateix en diu «arc conductor» [F8, F36, F48].»
   Si el verificador troba la descàrrega a una font, es pot tornar a la frase de l'esborrany 2, amb la font nova.

## Comprovació dels 11 canvis obligatoris de la revisió 03

| Canvi de la 03 | Estat |
| --- | --- |
| 1. Bloc 12, Pera i els «mons irreconciliables» | Resolt: «Galvani hi veia l'obra d'òrgans vius, i Volta, la d'un aparell físic» [F18]; Bresadola: «un de biològic i un de físic» [F8] |
| 2. Bloc 13, Bresadola i la incommensurabilitat metodològica | Resolt: «Bresadola rebutja una altra idea, la més forta» [F8]. També s'ha corregit `fonts.md` («Historiografia», punt 5) |
| 3. Bloc 11, «posar-se amb» | Resolt: «no està ni amb l'un ni amb l'altre: ni amb Galvani ni amb Volta» |
| 4. Bloc 11, «hi llegeix» | Resolt: «presenta a l'Acadèmia» [F41, F42, F45] |
| 5. Bloc 8, condicional i frase partida | Resolt: «I diu de l'aparell:» i Volta diu «Gaudiria d'una càrrega…» [F2, F47] |
| 6. Bloc 8, «havia de negar» | Resolt: «L'aparell de l'home que negava…» [F2, F8, F42] (F42, p. 29: Volta rebutja l'electricitat animal) |
| 7. Bloc 5, repte de 1795 i resposta de 1797 | Resolt: «És a dir, sense cap diferència…», «Segons Bresadola, Galvani hi respon…», «Nervi amb nervi» [F8, F49]. No parafraseja la cita no apta de 1797 (condició 4) |
| 8. Bloc 3, Galvani dins de la tradició del fluid nerviós | Resolt: «La seva proposta és que aquest fluid és elèctric» [F7, F9, F11] |
| 9. Bloc 12, «dialèctica» | Resolt: «una lluita d'arguments, en què guanya qui convenç» |
| 10. Bloc 11, la reivindicació de Salvà | Resolt: Janer 1838, Suárez Saavedra 1876, una associació d'enginyers 2018 [F40, F43, F46] |
| 11. Bloc 9, el subjecte de «proposa» | Resolt: «Després, Bonaparte proposa…» [F49, F50] |

## Paràfrasis noves comprovades amb `fonts.md`

Totes tenen base a `fonts.md`, menys la del canvi 1:
- Bloc 2: el llibre és més «net» i subratlla l'atzar [F7].
- Bloc 3: Galvani escriu sobre la força nerviosa el 1782 [F7]. L'any 1792 ve de F8, i la nota del guió explica per què
  F13 diu 1791.
- Bloc 5: l'experiment que Galvani vol «crucial» [F49]; el torpede per defensar la seva tesi [F24].
- Bloc 7: Galvani no jura, «com altres professors» [F13].
- Bloc 8: «el que avui en diem la pila» [F10, F25].
- Bloc 12: «la resposta que avui acceptem […] és una tercera» [F8, «tertium datur»]; el «relat de guanyadors, a
  l'inrevés» (`fonts.md`, «Historiografia», punt 2).
- Bloc 13: els criteris compartits «no basten per decidir» [F21, 4.1].

Condicions de la revisió 02: continuen complertes. Treure Forster i la Legió de Pavia no trenca res, i el bloc 14 ara
diu «un llibre a Londres», que és coherent amb aquest canvi.

Problemes nous: cap d'obligatori. Un opcional al bloc 13: a «que siguin dos mons irreconciliables» no queda clar el
subjecte. Es pot dir «que Galvani i Volta visquessin en dos mons irreconciliables».

## Durada

Recompte automàtic amb `extreure_blocs` d'`eines/veu/generar_veu.py`:

- Paraules: **1.645** (1.573 del narrador i 72 dels personatges).
- Veu: **10 min 58 s** a 150 paraules per minut.
- Total: uns **11 min 24 s**, amb la intro, el final del canal i la pausa del bloc 14.

Coincideix amb la capçalera del guió, i és dins del marge de 8 a 12 minuts. La frase més llarga és al bloc 11, amb 28
paraules.
