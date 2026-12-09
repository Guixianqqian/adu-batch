#!/usr/bin/env python3
"""faster-whisper 转写：输出 out/transcript.srt 与 transcript.txt"""
import sys, os
from faster_whisper import WhisperModel

wav, outdir, model_name, lang = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4] or None
os.makedirs(outdir, exist_ok=True)
model = WhisperModel(model_name, device="cpu", compute_type="int8")
segments, info = model.transcribe(wav, language=lang, vad_filter=True)

def ts(s):
    h, m = int(s // 3600), int(s % 3600 // 60)
    return f"{h:02d}:{m:02d}:{s % 60:06.3f}".replace(".", ",")

srt, txt = [], []
for i, seg in enumerate(segments, 1):
    text = seg.text.strip()
    srt.append(f"{i}\n{ts(seg.start)} --> {ts(seg.end)}\n{text}\n")
    txt.append(text)
open(os.path.join(outdir, "transcript.srt"), "w", encoding="utf-8").write("\n".join(srt))
open(os.path.join(outdir, "transcript.txt"), "w", encoding="utf-8").write("\n".join(txt))
print(f"done: lang={info.language} segments={len(txt)}")
