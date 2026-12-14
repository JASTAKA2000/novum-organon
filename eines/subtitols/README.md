# Subtítols

`fer_subtitols.py` fa un fitxer .srt per idioma amb el text exacte del guió i els temps de la veu.

- Els temps surten dels `*.alineacio.json` que desa `eines/veu/generar_veu.py` (temps de cada caràcter que dona
  ElevenLabs). Per a veus antigues sense aquests fitxers, aproxima els temps amb els silencis de la veu.
- `--inicis` és un JSON amb el segon del vídeo on comença cada bloc; el desa el muntatge.
- Els .srt es pugen a YouTube Studio → Subtítols (un per idioma). Vegeu `descobribilitat.md`.

Exemple:

    python3 eines/subtitols/fer_subtitols.py --guio videos/001-novum-organum/guio-ca.md \
        --audio veu/001-novum-organum/ca --inicis inicis.json --sortida 001-ca.srt
