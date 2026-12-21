#!/usr/bin/env bash
# Assemble scene 3 from clips/s03-*.mp4 (with dialogue audio already muxed)
# + scene music low underneath. Output: ep01-scene03-print-shop.mp4 (1280x720)
set -euo pipefail
cd "$(dirname "$0")"
ls clips/s03-*.mp4 | sort | sed "s/^/file '/;s/$/'/" > concat.txt
ffmpeg -y -f concat -safe 0 -i concat.txt -i audio/music-scene3.mp3 \
  -filter_complex "[0:v]scale=1280:720:flags=lanczos,pad=1280:720:(ow-iw)/2:(oh-ih)/2,fps=24[v];[1:a]volume=0.12,aloop=loop=-1:size=2e9[m];[0:a][m]amix=inputs=2:duration=first:dropout_transition=0[a]" \
  -map "[v]" -map "[a]" -c:v libx264 -pix_fmt yuv420p -c:a aac -shortest \
  ep01-scene03-print-shop.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 ep01-scene03-print-shop.mp4
