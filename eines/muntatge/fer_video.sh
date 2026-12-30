#!/bin/bash
# Munta un vídeo sencer a partir de les escenes (videos/<vídeo>/muntatge/bNN.py) i de la veu.
# Ús: eines/muntatge/fer_video.sh <vídeo> [pas ...]
#   passos: capcalera blocs mescla munta subtitols shorts miniatures  (per defecte, tots en aquest ordre)
# Rutes: vegeu video.py (NO_VEU, NO_TREBALL). Per provar ràpid: NO_ESCALA=0.5.
set -euo pipefail
shopt -s nullglob
[ $# -ge 1 ] || { echo "Ús: $0 <vídeo> [pas ...]"; exit 1; }
[[ "$1" =~ ^[0-9]{3}-[a-z0-9-]+$ ]] || { echo "Nom de vídeo no vàlid: $1"; exit 1; }
MOTOR="$(cd "$(dirname "$0")" && pwd)"
ARREL="${NO_ARREL:-$(cd "$MOTOR/../.." && pwd)}"; export NO_ARREL="$ARREL"
export NO_VIDEO="$1"; shift
export NO_ESCALA="${NO_ESCALA:-1.3333333}"
export PYTHONPATH="$MOTOR:$ARREL/videos/$NO_VIDEO/muntatge"
R="${NO_TREBALL:-$HOME/treball/$NO_VIDEO}"; mkdir -p "$R"
VEU="${NO_VEU:-$HOME/veu/$NO_VIDEO}"
NUM="${NO_VIDEO%%-*}"
PASSOS="${*:-capcalera blocs mescla munta subtitols shorts miniatures}"
mkdir -p "$HOME/.fonts"; cp -n "$MOTOR"/fonts/*.ttf "$HOME/.fonts/" 2>/dev/null || true
cd "$MOTOR"

for pas in $PASSOS; do
  echo "== $pas $(date +%T)"
  case $pas in
    capcalera)
      [ -f "$R/intro.mp4" ] || python3 capcalera.py intro video "$R/intro.mp4"
      [ -f "$R/final.mp4" ] || python3 capcalera.py final video "$R/final.mp4"
      [ -f "$R/intro.wav" ] || { python3 musica.py intro "$R/intro.tmp.wav" && mv "$R/intro.tmp.wav" "$R/intro.wav"; }
      [ -f "$R/final.wav" ] || { python3 musica.py final "$R/final.tmp.wav" && mv "$R/final.tmp.wav" "$R/final.wav"; } ;;
    blocs)
      for f in "$ARREL/videos/$NO_VIDEO/muntatge"/b[0-9][0-9].py; do
        b=$(basename "$f" .py)
        if [ ! -f "$R/$b.mp4" ]; then
          echo "   $b $(date +%T)"
          python3 "$f" video "$R/$b.mp4"   # render() escriu en un .tmp.mp4 i el reanomena només si ffmpeg acaba bé
        fi
      done ;;
    mescla) python3 mescla.py ;;
    munta)
      # Ordre: blocs d'obertura (el ganxo), intro, resta de blocs, final. L'àudio del fitxer és el de l'idioma principal.
      PRINCIPAL=$(python3 -c "import video; print(video.PRINCIPAL)")
      python3 - "$R" "$ARREL/videos/$NO_VIDEO/muntatge" > "$R/llista-video.txt" <<'PY'
import sys, glob, os, video
R, carpeta = sys.argv[1], sys.argv[2]
blocs = [os.path.basename(f)[:-3] for f in sorted(glob.glob(f"{carpeta}/b[0-9][0-9].py"))]
ordre = blocs[:video.OBERTURA] + ["intro"] + blocs[video.OBERTURA:] + ["final"]
print("".join(f"file '{R}/{x}.mp4'\n" for x in ordre), end="")
PY
      ffmpeg -v error -y -f concat -safe 0 -i "$R/llista-video.txt" -c copy "$R/imatge.mp4"
      ffmpeg -v error -y -i "$R/imatge.mp4" -i "$R/audio-$PRINCIPAL.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k \
        -shortest -movflags +faststart "$R/Novum Organum $NUM ($PRINCIPAL).mp4"
      for l in ca es en; do
        [ "$l" = "$PRINCIPAL" ] || ffmpeg -v error -y -i "$R/audio-$l.wav" -c:a aac -b:a 192k "$R/Novum Organum $NUM audio $l.m4a"
      done
      ffprobe -v error -show_entries format=duration -of csv=p=0 "$R/Novum Organum $NUM ($PRINCIPAL).mp4" ;;
    subtitols)
      for l in ca es en; do
        IDIOMA="$l" SORTIDA="$R/tempos-$l.json" python3 -c "import json, os, temps, video; json.dump({b: temps.tempo(b, os.environ['IDIOMA']) for b in video.blocs()}, open(os.environ['SORTIDA'], 'w'))"
        python3 "$ARREL/eines/subtitols/fer_subtitols.py" --guio "$ARREL/videos/$NO_VIDEO/guio-$l.md" --audio "$VEU/$l" \
          --inicis "$R/inicis-blocs.json" --tempos "$R/tempos-$l.json" --sortida "$R/Novum Organum $NUM subtitols $l.srt"
      done ;;
    shorts) if [ -f "$ARREL/videos/$NO_VIDEO/muntatge/shorts.json" ]; then python3 shorts.py; else echo "   (sense shorts.json)"; fi ;;
    miniatures)
      if [ -f "$ARREL/videos/$NO_VIDEO/muntatge/miniatures.py" ]; then python3 "$ARREL/videos/$NO_VIDEO/muntatge/miniatures.py"; fi ;;
    *) echo "Pas desconegut: $pas"; exit 1 ;;
  esac
done
echo "FET $(date +%T) → $R"
