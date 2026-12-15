#!/bin/bash
cd /home/claude/v002/muntatge; export NO_ESCALA=1.3333333
for b in 01 02 03 04 05 06 07; do [ -f ../r/b$b.mp4 ] || { echo "A $b $(date +%T)"; python3 b$b.py video ../r/b$b.mp4 || echo "ERROR $b"; }; done
echo "A FET $(date +%T)"
