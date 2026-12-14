#!/bin/bash
# Uneix intro + 13 blocs + final i hi posa l'àudio català; pistes es/en a part (per pujar-les a YouTube Studio).
set -e
cd /home/claude/v002/r
for f in intro b01 b02 b03 b04 b05 b06 b07 b08 b09 b10 b11 b12 b13 final; do echo "file '$PWD/$f.mp4'"; done > llista-video.txt
ffmpeg -v error -y -f concat -safe 0 -i llista-video.txt -c copy imatge.mp4
ffmpeg -v error -y -i imatge.mp4 -i audio-ca.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart "Novum Organum 001 (ca, 1440p).mp4"
for l in es en; do ffmpeg -v error -y -i audio-$l.wav -c:a aac -b:a 192k "Novum Organum 001 audio $l.m4a"; done
ffmpeg -v error -y -i imatge.mp4 -i audio-ca.wav -map 0:v -map 1:a -vf scale=1280:720 -c:v libx264 -preset veryfast -crf 26 -c:a aac -b:a 160k -shortest -movflags +faststart "Video 001 nou (720p, per revisar).mp4"
ffprobe -v error -show_entries format=duration -of csv=p=0 "Novum Organum 001 (ca, 1440p).mp4"
