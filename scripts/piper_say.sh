#!/usr/bin/env bash
# صوت عربي محلي مجاني بلا حدود (Piper / Kareem)
# الاستخدام: piper_say.sh "النص" output.wav
set -e
cd "$(dirname "$0")/.."
echo "$1" | .venv/bin/piper -m voices/ar_JO-kareem-medium.onnx -f "${2:-out.wav}"
echo "اتحفظ: ${2:-out.wav}"
