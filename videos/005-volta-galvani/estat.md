# Estat del vídeo 005: Volta contra Galvani

Data: **dijous 07-01-2027, 16:00** (Shorts: dv 08-01 19:00, dg 10-01 11:00, dt 12-01 11:30, dc 13-01 19:00). Abans era el
14-01; el 30-12 es va avançar al primer dijous lliure, perquè el 003 i el 004 es van passar a privat sense data el 29-12.

| Tram | Estat |
| --- | --- |
| A. Recerca i guió | **Fet** (23-12-2026) |
| B. Traducció i veu | **Fet** (29-12-2026) |
| C. Imatges i escenes | **Fet** (30-12-2026) |
| D. Muntatge i publicació | **Fet** (30-12-2026) |
| E. Pujada | **Fet en part** (30-12-2026): pujat i programat; falten passos de Studio (vegeu a sota) |

## Dins del tram A

- [x] Recerca (`investigador` → `fonts.md`)
- [x] Verificació (`verificador-fonts`): revisions 01 i 02, «Verificat amb condicions per al guió»
- [x] Guió (`guionista` → `guio-ca.md`): esborrany 1, 14 blocs, uns 11 min
- [x] Revisió: `editor-guio` (03, 05, 07) i `revisor-historiografic` (04, 06), aptes; cap problema repetit
- [x] «Aprovat per delegació» a la capçalera del guió (esborrany 3)

## Dins del tram B

- [x] `localitzador` → `guio-es.md` i `guio-en.md` (29-12-2026), amb recompte de síl·labes per bloc: es ≤ 100 % del
  català, en ≤ 85 % (el comptador anglès infravalora; calibrat amb les durades reals de la veu del 004)
- [x] `revisor-linguistic` (`revisions/08`): aprovat amb correccions; aplicats els 11 obligatoris del castellà i els 4
  de l'anglès, i alguns opcionals que no allarguen. `pronuncia.md` fet.
- [x] Veu `ca` (flux `veu.yml`, execució 52417091245): 14 blocs, 9.577 caràcters, 10 min 38 s de narració
- [x] Veu `es,en` (execució 52417644506): 18.218 caràcters. Acceleració (durada es/en ÷ (durada ca × 1,04), com
  `eines/muntatge/temps.py`): màxim 1,013 (es, bloc 10); cap bloc s'acosta al 12 %, no s'ha regenerat res.
- Àudios a la branca `veu/005-volta-galvani`. Crèdits: el flux no pot consultar el saldo (la clau no té «User: Read»);
  aquest tram n'ha gastat uns 27.800.
- Veus dels personatges (cap és encara a `eines/veu/config.json`): Volta = home-gran; Aldini = home-mitja; Salvà =
  home-mitja (no coincideixen mai al mateix bloc). S'afegeixen a `config.json` quan l'Arnau aprovi la veu.

## Dins del tram C (30-12-2026)

- [x] `imatges.md`: 21 candidates, 17 de Commons; el flux n'ha baixat 17 (totes «acceptada»). No trobades: I3, I9, I14, I18
  (es fan amb plans de codi).
- [x] `revisor-visual` (`revisions/09`): apte amb correccions. Aplicades: I16 i I10 retallats (text francès fora, còpies a
  `~/treball/005-volta-galvani/arxiu25/`, no a `arxiu/`), I6 no és la portada (portada en pla de codi), rètols d'I8, I11,
  I16 i Piccolino corregits, recreació de la barana de 1786 amb «RECONSTRUCTION», pla «1856», zoom més baix a les imatges
  petites. Pendents: identificar l'origen d'I11; crèdits Wellcome i BHL a la descripció (tram D).
- [x] Motor 2,5D: `eines/3d/v25/escenes.py` (gravats dins l'escena: full sobre la taula i quadre a la paret; objectes
  nous: ampolla de Leiden, olla, tub amb aigua, pila amb el torpede) i `eines/muntatge/v25.py` (plans amb càmera, pols,
  llum i resplendor sobre les imatges fixes). Blocs: `muntatge/b01.py`-`b14.py` amb `ANCORES` del guió castellà.
- [x] 53 imatges fixes renderitzades (29 escenes a 2240 px i 24 de la medalla), full de contactes revisat.
- [x] `fer_video.sh`: vídeo de 11:48 a 1440p amb la pista castellana, pistes ca i en (.m4a), subtítols ca/es/en, 4 Shorts i
  4 miniatures. La intro i el final són els de sempre (dibuix pla): si l'Arnau els vol en 3D, és una feina a part.

## Dins del tram D (30-12-2026)

- [x] `posicionament` → `publicacio.md` (títol: «Volta contra Galvani: la misma rana, dos teorías»).
- [x] `revisor-normes` (`revisions/10`): apte amb correccions; aplicades. Confirmació: apte per pujar en privat (S4 corregit).

## Dins del tram E (30-12-2026)

- [x] `youtube.json` del vídeo (`"idioma": "es"`, títol T1, descripcions es/ca/en de `publicacio.md`, 4.425 bytes la més
  llarga) i dels 4 Shorts, a `main` del repositori privat de pujades, com al 003 i al 004.
- [x] Flux «Pujar a YouTube», una pujada cada vegada, tot **en privat i programat**:
  - Vídeo **jmmplF6sFLc**, dj 07-01-2027 16:00: miniatura A, subtítols es/ca/en, títols i descripcions ca/en, llista
    «Filosofia de la ciència: paradigmes, mètode i prova».
  - Shorts: S1 **i4UaUUP-miE** (dv 08-01 19:00), S2 **xJD_oxf89KA** (dg 10-01 11:00), S3 **HPUYBE4tedI** (dt 12-01
    11:30), S4 **Ku-fo0Su4y0** (dc 13-01 19:00), amb l'enllaç al vídeo a la descripció.
- [x] Studio (navegador de l'Arnau): pistes **ca i en del vídeo** i del **S1** («Procesando…», comprovat recarregant).
- [ ] Studio: pistes ca i en del S2, el S3 i el S4. YouTube va demanar tornar a verificar el compte
  (`add_audio_track` → `CHALLENGE_PROMPT_TYPE_AUTHENTICATE`) i Claude no entra contrasenyes: ho ha de fer l'Arnau
  (`feedback.md`).
- [ ] Studio: prova A/B «Título y miniatura» amb T1+A, T2+B i T3+C (la D, a la segona ronda).
- Fitxers per al navegador: branca `fitxers/navegador-005` del repositori privat (pistes ca/en del vídeo i dels Shorts,
  miniatures A-D). Els Shorts porten la pista castellana com a principal.

## Què ve ara

- Quan l'Arnau hagi tornat a verificar el compte a Studio: els passos que falten (a dalt i a `feedback.md`).
- Quan el vídeo sigui públic (07-01): «Vídeo relacionat» als 4 Shorts (tasca «Després de publicar»).
- Després, el 006 (tram A).

## Què ve ara (tram C)

- **Estil 3D (decisió de l'Arnau, 29-12-2026, `guia-visual.md`, punt 0, a la branca `estrategia/mes-visualitzacions`):**
  les escenes del 005 es fan com a la mostra d'1 minut (`eines/3d/mostra-25d/`): escenes 3D fixes per capes animades en
  2,5D, i un o dos girs en 3D real (la pila de Volta, bloc 8). Es poden reaprofitar les escenes de la mostra (taula amb
  la pota i l'arc, balança, pila, medalla, mar amb columnes).

- **Normes noves (29-12-2026, PR «Pla per créixer», `estrategia/mes-visualitzacions`):** el 005 és el primer vídeo amb el
  **castellà com a idioma principal**. Per això, a `muntatge/bNN.py` les `ANCORES` s'escriuen amb frases de
  **`guio-es.md`**, i el ganxo (bloc 1) va abans de la intro. Fes servir el motor de la branca
  `estrategia/mes-visualitzacions` (o de `main`, si ja s'ha fusionat): `git merge` de la branca a aquesta.
  `youtube.json`, amb `"idioma": "es"`. A Studio s'hi afegeixen les pistes ca i en. La durada (10:38) es manté, perquè
  la veu ja està feta; la regla de 7-9 min val des del 006.

- L'Arnau pot escoltar la veu quan vulgui (branca `veu/005-volta-galvani`); primer, els noms de risc alt de
  `pronuncia.md` (Camillo, Marcello Pera, Salvà i Campillo, Nicholson en castellà, el títol llatí en anglès).
- `imatges.md` amb la llista d'imatges a buscar de la capçalera de `guio-ca.md` (notes per al `revisor-visual`), flux
  d'imatges, `revisor-visual`; després `muntatge/bNN.py` i full de contactes.

## Fitxers clau

- `fonts.md` (F1-F51; seccions «Cites aptes per a la veu» i «Cites no aptes encara»).
- `guio-ca.md`, esborrany 3, aprovat per delegació: 14 blocs, 1.646 paraules, uns 11 min 24 s amb la intro i el final.
- `guio-es.md`, `guio-en.md`, `pronuncia.md`.
- `revisions/01` a `08`.

## Pendents que no bloquegen

- La grafia francesa de la carta de Volta (20-3-1800) i el llatí del *De viribus* no s'han pogut veure en facsímil:
  les cites de Volta van en traducció pròpia al català (contingut confirmat per Sallent 2000, F47) i a la pantalla no
  hi surt cap text en francès. Si l'Arnau obre el PDF de la Royal Society (DOI 10.1098/rstl.1800.0018), es pot
  confirmar.
- Títol «la granota que va inventar la pila» descartat per la regla 8; proposta: «Volta contra Galvani: la mateixa
  granota, dues teories». El tria el `posicionament` al tram D.
