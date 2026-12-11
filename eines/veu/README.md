# Generar la veu

La narració es genera amb ElevenLabs (model `eleven_v4`, que suporta català, castellà i anglès).

## Configuració (una sola vegada)

1. **Clau de l'API**: es desa com a secret del repositori amb el nom `ELEVENLABS_API_KEY`
   (Settings → Secrets and variables → Actions). Mai s'escriu en cap fitxer ni al xat.
2. **Veus**: a `config.json`, el `voice_id` de la veu triada per a cada idioma. Pot ser la mateixa veu
   per als tres. El `voice_id` no és secret.

## Ús

A GitHub, pestanya **Actions** → **Generar la veu d'un vídeo** → **Run workflow**. Indica la carpeta del
vídeo i la branca del guió aprovat. En acabar, els àudios es descarreguen des de l'execució (apartat
*Artifacts*): un fitxer per bloc i un de complet per idioma.

Per regenerar només alguns blocs (per exemple, si una paraula sona malament), posa'ls al camp *blocs*.

## Seguretat i cost

- El flux només s'executa quan tu el llances.
- Abans de generar res, compta els caràcters; si una execució passa de 40.000 (límit a `config.json`),
  s'atura sense gastar crèdits.
- 1 caràcter equival aproximadament a 1 crèdit. Un vídeo de 9 minuts en tres idiomes són uns 25.000 caràcters.

## Prova local (sense gastar crèdits)

```
python3 eines/veu/generar_veu.py 001-novum-organum --prova
```
