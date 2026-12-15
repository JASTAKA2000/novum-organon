#!/bin/bash
cd /home/claude/v002/muntatge; export NO_ESCALA=1.3333333
for b in 13 12 11 10 09 08; do [ -f ../r/b$b.mp4 ] || { echo "B $b $(date +%T)"; python3 b$b.py video ../r/b$b.mp4 || echo "ERROR $b"; }; done
echo "B FET $(date +%T)"
