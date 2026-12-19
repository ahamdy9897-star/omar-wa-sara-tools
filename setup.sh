#!/usr/bin/env bash
# تثبيت الأدوات المحلية المجانية لمشروع «عمر وسارة»
set -e
cd "$(dirname "$0")"
command -v ffmpeg >/dev/null || { echo "ثبّت ffmpeg الأول"; exit 1; }
python3 -m venv .venv
.venv/bin/pip install -U pip
.venv/bin/pip install -r requirements.txt
mkdir -p voices
.venv/bin/python -m piper.download_voices ar_JO-kareem-medium --download-dir voices
echo "تمام ✅ جرّب: scripts/piper_say.sh 'يا ماما، ده فطار ولا فرح؟' test.wav"
