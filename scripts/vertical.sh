#!/usr/bin/env bash
# تحويل فيديو أفقي لريل عمودي 9:16 بخلفية مموهة
# الاستخدام: vertical.sh input.mp4 output.mp4
set -e
ffmpeg -y -i "$1" -filter_complex \
"[0:v]split=2[bg][fg];[bg]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:5[b];[fg]scale=1080:-2[f];[b][f]overlay=(W-w)/2:(H-h)/2" \
-c:a copy "$2"
echo "اتحفظ: $2"
