"""Render a dialogue (list of (speaker, text)) to MP3 with Kokoro voices. Model files: /tmp/kk/kokoro-v1.0.onnx, /tmp/kk/voices-v1.0.bin
Usage: python3 tts_kokoro.py MODULE:VAR OUT.mp3 S=voice [S=voice …]   e.g. b1_2_1_scripts:SAAS out.mp3 N=af_heart R=am_michael"""
import sys, importlib, subprocess, tempfile, os
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
mod, var = sys.argv[1].split(":"); lines = getattr(importlib.import_module(mod), var); out = sys.argv[2]
vm = dict(a.split("=") for a in sys.argv[3:])
k = Kokoro("/tmp/kk/kokoro-v1.0.onnx", "/tmp/kk/voices-v1.0.bin")
chunks = []; sr = 24000
for s, t in lines:
    a, sr = k.create(t, voice=vm[s], speed=0.95, lang="en-us" if vm[s][0] == "a" else "en-gb")
    chunks += [a, np.zeros(int(sr * 0.5), dtype=a.dtype)]
w = tempfile.mktemp(suffix=".wav"); sf.write(w, np.concatenate(chunks), sr)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", w, "-af", "loudnorm", "-ac", "1", "-b:a", "64k", out], check=True)
print("ok", out, os.path.getsize(out))
