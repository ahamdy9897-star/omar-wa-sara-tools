#!/usr/bin/env python3
"""كابشن عربي بتوقيت الكلمات من أي فيديو/صوت — faster-whisper على CPU.

الاستخدام:
    .venv/bin/python scripts/captions.py video.mp4 [--model small] [--script script.txt]

بيطلع ملفين جنب الفيديو: .srt و .ass (كلمة كلمة للريلز).
لو اديته --script فيه نص الحوار الأصلي، بيستخدمه بدل تفريغ Whisper
(أدق للعامية) مع الاحتفاظ بتوقيت الكلمات.
"""
import argparse
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np
from faster_whisper import WhisperModel


def load_audio_16k(path: str) -> np.ndarray:
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
        wav_path = tmp.name
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", path, "-ar", "16000", "-ac", "1", wav_path],
        check=True,
    )
    with wave.open(wav_path) as w:
        frames = w.readframes(w.getnframes())
    return np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32768.0


def ts(seconds: float, ass: bool = False) -> str:
    h, rem = divmod(seconds, 3600)
    m, s = divmod(rem, 60)
    if ass:
        return f"{int(h)}:{int(m):02d}:{s:05.2f}"
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}".replace(".", ",")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("media")
    ap.add_argument("--model", default="small")
    ap.add_argument("--script", help="ملف نص الحوار الأصلي (اختياري)")
    args = ap.parse_args()

    audio = load_audio_16k(args.media)
    model = WhisperModel(args.model, device="cpu", compute_type="int8")
    segments, _ = model.transcribe(audio, language="ar", word_timestamps=True)

    words = []  # (start, end, word)
    lines = []  # (start, end, text)
    for seg in segments:
        lines.append((seg.start, seg.end, seg.text.strip()))
        for w in seg.words or []:
            words.append((w.start, w.end, w.word.strip()))

    if args.script:
        script_words = Path(args.script).read_text(encoding="utf-8").split()
        if len(script_words) == len(words):
            words = [(s, e, t) for (s, e, _), t in zip(words, script_words)]
        else:
            print(
                f"تحذير: كلمات السكريبت ({len(script_words)}) != كلمات التفريغ ({len(words)})، "
                "هستخدم التفريغ كما هو",
                file=sys.stderr,
            )

    stem = Path(args.media).with_suffix("")
    srt = "\n\n".join(
        f"{i}\n{ts(s)} --> {ts(e)}\n{text}" for i, (s, e, text) in enumerate(lines, 1)
    )
    Path(f"{stem}.srt").write_text(srt + "\n", encoding="utf-8")

    ass_header = (
        "[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\n\n"
        "[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, Bold, "
        "Outline, Shadow, Alignment, MarginV\n"
        "Style: Default,Arial,64,&H00FFFFFF,&H80000000,-1,3,0,2,120\n\n"
        "[Events]\nFormat: Layer, Start, End, Style, Text\n"
    )
    # تجميع الكلمات في مجموعات قصيرة (4 كلمات) لعرض الريلز
    events = []
    for i in range(0, len(words), 4):
        chunk = words[i : i + 4]
        text = " ".join(w for _, _, w in chunk)
        events.append(
            f"Dialogue: 0,{ts(chunk[0][0], ass=True)},{ts(chunk[-1][1], ass=True)},Default,{text}"
        )
    Path(f"{stem}.ass").write_text(ass_header + "\n".join(events) + "\n", encoding="utf-8")
    print(f"تمام ✅ {stem}.srt + {stem}.ass ({len(words)} كلمة)")


if __name__ == "__main__":
    main()
