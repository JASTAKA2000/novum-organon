# Estat del vídeo 006: Lavoisier i la fi del flogist

Data prevista: **dijous 14-01-2027, 16:00** (primer dijous lliure després del 005; Shorts: dv 15-01 19:00, dg 17-01 11:00, dt
19-01 11:30, dc 20-01 19:00). Provisional: es confirma al tram E.

| Tram | Estat |
| --- | --- |
| A. Recerca i guió | **Fet** (30-12-2026) |
| B. Traducció i veu | **El següent** |
| C. Imatges i escenes | Pendent |
| D. Muntatge i publicació | Pendent |
| E. Pujada | Pendent |

La branca surt de `video/005-volta-galvani` (i, per tant, de `estrategia/mes-visualitzacions`): fusionar abans aquelles dues.

## Fet al tram A

- `fonts.md` (F1-F35), verificat en dues passades (`revisions/01` i `04`).
- `guio-ca.md`, esborrany 3, aprovat per delegació: 9 blocs, 1.332 paraules, uns 8 min 53 s de veu (`revisions/02`-`04`).
  `generar_veu.py --prova` el llegeix bé: 9 blocs, uns 7.500 caràcters en català.

## Per al tram B

- Donar al `localitzador` el pressupost de síl·labes per bloc des del principi (`eines/veu/sillabes.py`).
- El castellà és la versió principal. En anglès, *smelting*, no *melting* (bloc 2).
- Tres veus noves: Priestley (home-gran), Lavoisier (home-mitja) i Marie-Anne Paulze-Lavoisier (dona-mitjana).
- El límit és just: cap traducció pot allargar els blocs 4 i 8.

## Per al tram C

- Cap text francès de les «Réflexions» ni del prefaci de 1788 en pantalla: no se n'ha vist l'original.
- Buscar: gravat de Proteu, retrat de Stahl, retrat de Priestley. Ja localitzats: les 13 làmines del *Traité* (Science
  History Institute) i el doble retrat de David (The Met), de domini públic.
- Bloc 3: l'experiment de Guyton amb ploms i un suro dins l'aigua (F35) és una bona escena 3D.
- **Torre de render** (`novum-organon-render`): provada el 30-12. 1280×720, 15,6 s per fotograma. Serveix per als dos girs
  en 3D real (balança, bloc 5; diccionari, bloc 7) i per a les escenes fixes; no per a tot el vídeo en 3D.
