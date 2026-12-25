#!/usr/bin/env python3
"""Place sound effects on a timeline into one mono WAV.
Usage: sfx_place.py <cues.json> <assets_dir> <duration_s> <out.wav>
cues.json: {"whoosh": [[time, gain_db], ...], "pop": [...], "tick": [...], ...}
  each name maps to <assets_dir>/<name>.mp3 (or .wav). Tip: put whooshes at cut_time - 0.72 s.
Typical gains under the voice: whoosh -21, pop -23 (UI) / -26 (messages), tick -20..-26, ping -23, error -24, boom -15."""
import json, os, subprocess, sys, wave
import numpy as np

SR = 48000
cues, assets, dur, out_path = json.load(open(sys.argv[1])), sys.argv[2], float(sys.argv[3]), sys.argv[4]
out = np.zeros(int(SR * (dur + 4)))

def load(name):
    src = next(p for p in (os.path.join(assets, name + e) for e in (".mp3", ".wav")) if os.path.exists(p))
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    y = np.frombuffer(raw, np.int16).astype(float) / 32768
    k = min(2400, len(y) // 4)
    y[-k:] *= np.linspace(1, 0, k)
    return y / max(np.abs(y).max(), 1e-9)

for name, items in cues.items():
    y0 = load(name)
    for t, g in items:
        i = int(t * SR)
        y = y0 * 10 ** (g / 20)
        out[i:i + len(y)] += y[:len(out) - i]
out = np.clip(out[:int(SR * dur)], -1, 1)
w = wave.open(out_path, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close()
print("ok", out_path)
