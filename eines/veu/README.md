# Generar la veu

La narració es genera amb ElevenLabs (model `eleven_v4`, que suporta català, castellà i anglès).

## Configuració (una sola vegada)

1. **Clau de l'API**: es desa com a secret del repositori amb el nom `ELEVENLABS_API_KEY`
   (Settings → Secrets and variables → Actions). Mai s'escriu en cap fitxer ni al xat.
2. **Veus**: a `config.json`, el `voice_id` de la veu triada per a cada idioma. Pot ser la mateixa veu
   per als tres. El `voice_id` no és secret.

## Personatges

Quan un personatge parla, el guió ho marca amb una línia pròpia dins de **Narració**:

```
> **Francis Bacon:** «El saber humà i el poder humà coincideixen» [F3].
```

La cita pot continuar a les línies següents que comencin per `>`, i s'acaba a la primera línia en blanc o sense
`>`: deixa sempre una línia en blanc després de la cita. També s'accepta `> **Francis Bacon**: «...»`. Si una línia
comença per `> **` i no té aquest format, el programa s'atura (també a la prova) perquè no la digui la veu equivocada.

Aquesta línia la diu la veu del personatge, la mateixa en català, castellà i anglès. No cal triar veus a cada
vídeo: l'Arnau va triar cinc tipus de veu (`config.json`, `arquetips`): `home-gran`, `home-mitja`, `home-jove`,
`dona-mitjana` i `dona-gran`. La capçalera del guió català diu quin tipus té cada personatge:

```
Veus dels personatges: Francis Bacon = home-gran; Galileu = home-mitja
```

Quan l'Arnau aprova la veu d'un vídeo, els seus personatges s'afegeixen a `config.json` → `personatges` amb el tipus
que se'ls va donar, i a partir d'aleshores sonen igual a tots els vídeos (aquesta entrada mana sobre la del guió).
Si un personatge no té tipus, la prova s'atura abans de gastar res. Per a cada bloc amb personatges es desa un `.json` amb
l'inici i el final de cada fragment, per al muntatge i per sincronitzar les boques. Els temps són relatius a l'inici del bloc.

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

## Temps de cada caràcter (per als subtítols)

Des del 14-12-2026 la veu es demana al punt d'accés `with-timestamps` d'ElevenLabs, que torna el mateix àudio i,
a més, quan comença i acaba cada caràcter. Es desa al costat de cada àudio com a `*.alineacio.json` i el fa servir
`eines/subtitols/fer_subtitols.py` per fer subtítols exactes.
