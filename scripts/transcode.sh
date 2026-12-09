#!/bin/sh
# transcode.sh input.mp4 outdir preset
set -eu
IN="$1"; OUT="$2"; PRESET="$3"
mkdir -p "$OUT"
case "$PRESET" in
  1080p) ffmpeg -y -v error -i "$IN" -vf "scale=-2:1080" -c:v libx264 -crf 20 -preset medium -c:a aac -b:a 128k "$OUT/output-1080p.mp4" ;;
  720p)  ffmpeg -y -v error -i "$IN" -vf "scale=-2:720"  -c:v libx264 -crf 21 -preset medium -c:a aac -b:a 128k "$OUT/output-720p.mp4" ;;
  compress) ffmpeg -y -v error -i "$IN" -c:v libx264 -crf 26 -preset slow -c:a aac -b:a 96k "$OUT/output-compressed.mp4" ;;
  frames) ffmpeg -y -v error -i "$IN" -vf "fps=1" "$OUT/frame-%04d.jpg" ;;
  *) echo "unknown preset: $PRESET" >&2; exit 1 ;;
esac
ls -lh "$OUT"
