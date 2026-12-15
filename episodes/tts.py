import json, sys, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

k = Kokoro("/home/claude/models/kokoro-v1.0.onnx", "/home/claude/models/voices-v1.0.bin")
lines = json.load(open("/home/claude/ep/script.json"))
out = {}
for ln in lines:
    samples, sr = k.create(ln["text"], voice="bm_lewis", speed=0.82, lang="en-gb")
    # trim edge silence
    a = np.abs(samples); idx = np.where(a > 0.01)[0]
    samples = samples[max(idx[0]-800, 0): idx[-1]+2400]
    sf.write(f"/home/claude/ep/vo_{ln['id']}.wav", samples, sr)
    out[ln["id"]] = len(samples) / sr
    print(ln["id"], round(out[ln["id"]], 2), flush=True)
json.dump(out, open("/home/claude/ep/vo_durations.json", "w"), indent=1)
print("total", round(sum(out.values()), 1))
