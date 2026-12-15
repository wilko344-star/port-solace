"""Narrate one episode: python3 tts_ep.py scripts_r11.json r11  -> vo_r11_NN.wav + vo_r11_durations.json"""
import json, sys, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro("/home/claude/models/kokoro-v1.0.onnx", "/home/claude/models/voices-v1.0.bin")
script, ep = sys.argv[1], sys.argv[2]
lines = json.load(open(script))[ep]; out = {}
for n, text in lines:
    sid = f"{ep}_{n}"
    smp, sr = k.create(text, voice="bm_lewis", speed=0.82, lang="en-gb")
    a = np.abs(smp); idx = np.where(a > 0.01)[0]
    smp = smp[max(idx[0] - 800, 0): idx[-1] + 2400]
    sf.write(f"vo_{sid}.wav", smp, sr); out[sid] = len(smp) / sr
json.dump(out, open(f"vo_{ep}_durations.json", "w"), indent=1)
print(ep, round(sum(out.values()), 1), "s")
