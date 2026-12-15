import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro("/home/claude/models/kokoro-v1.0.onnx", "/home/claude/models/voices-v1.0.bin")
S = json.load(open("scripts2.json")); out = {}
for ep, lines in S.items():
    for n, text in lines:
        sid = f"{ep}_{n}"
        smp, sr = k.create(text, voice="bm_lewis", speed=0.82, lang="en-gb")
        a = np.abs(smp); idx = np.where(a > 0.01)[0]
        smp = smp[max(idx[0] - 800, 0): idx[-1] + 2400]
        sf.write(f"vo_{sid}.wav", smp, sr); out[sid] = len(smp) / sr
    print(ep, round(sum(v for kk, v in out.items() if kk.startswith(ep)), 1), flush=True)
json.dump(out, open("vo2_durations.json", "w"), indent=1)
