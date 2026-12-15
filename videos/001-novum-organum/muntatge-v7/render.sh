#!/bin/bash
# Renderitza els 13 blocs a 2560×1440, un darrere l'altre (amb memòria per a un sol bloc alhora).
cd /home/claude/v002/muntatge
export NO_ESCALA=1.3333333
for b in 01 02 03 04 05 06 07 08 09 10 11 12 13; do
  if [ ! -f ../r/b$b.mp4 ]; then
    echo "bloc $b $(date +%T)"
    python3 b$b.py video ../r/b$b.mp4 || echo "ERROR bloc $b"
  fi
done
echo "FET $(date +%T)"
