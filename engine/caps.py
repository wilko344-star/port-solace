"""Word-by-word karaoke captions timed from the narration audio."""
import re, numpy as np, soundfile as sf, cv2, cairocffi as cairo
from lib import W, H, FPS

EP = "/home/claude/ep"

def word_times(text, wav_path):
    a, sr = sf.read(wav_path)
    hop = int(sr * 0.02); n = len(a) // hop
    rms = np.array([np.sqrt(np.mean(a[i * hop:(i + 1) * hop] ** 2)) for i in range(n)])
    thr = max(0.012, np.percentile(rms, 90) * 0.12)
    quiet = rms < thr
    gaps, i = [], 0
    while i < n:
        if quiet[i]:
            j = i
            while j < n and quiet[j]: j += 1
            if i > 3 and j < n - 3 and (j - i) * 0.02 >= 0.14: gaps.append(((i) * 0.02, j * 0.02))
            i = j
        else: i += 1
    voiced = np.where(~quiet)[0]
    s0 = voiced[0] * 0.02 if len(voiced) else 0; s1 = (voiced[-1] + 1) * 0.02 if len(voiced) else len(a) / sr
    phrases = [p.strip() for p in re.split(r"(?<=[,.?!:;…])\s+|\.\.\.", text) if p.strip()]
    phrases = [p.split() for p in phrases]
    nb = len(phrases) - 1
    if nb > 0 and len(gaps) >= nb:
        sel = sorted(sorted(gaps, key=lambda g: g[1] - g[0], reverse=True)[:nb])
        segs, cur = [], s0
        for g in sel: segs.append((cur, g[0])); cur = g[1]
        segs.append((cur, s1))
    else:
        tot = sum(sum(len(w) + 2 for w in p) for p in phrases); segs, cur = [], s0
        for p in phrases:
            d = (s1 - s0) * sum(len(w) + 2 for w in p) / tot; segs.append((cur, cur + d)); cur += d
    out = []
    for (a0, a1), p in zip(segs, phrases):
        tot = sum(len(re.sub(r"\W", "", w)) + 2 for w in p); cur = a0
        for w in p:
            d = (a1 - a0) * (len(re.sub(r"\W", "", w)) + 2) / tot
            out.append([w, cur, cur + d]); cur += d
    return out

_cache = {}
def word_img(word, red):
    key = (word, red)
    if key in _cache: return _cache[key]
    size = 132
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 260); c = cairo.Context(s)
    c.select_font_face("Anton"); c.set_font_size(size)
    xb, yb, tw, th, xa, ya = c.text_extents(word)
    if tw > 980:
        size = size * 980 / tw; c.set_font_size(size); xb, yb, tw, th, xa, ya = c.text_extents(word)
    x = 540 - tw / 2 - xb; y = 170
    c.move_to(x + 6, y + 8); c.text_path(word); c.set_source_rgba(0, 0, 0, 0.55); c.fill()
    c.move_to(x, y); c.text_path(word)
    c.set_line_width(16); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(0.04, 0.04, 0.05); c.stroke_preserve()
    c.set_source_rgb(*((0.93, 0.16, 0.14) if red else (1, 1, 1))); c.fill()
    s.flush()
    arr = np.ndarray((260, 1080, 4), np.uint8, s.get_data()).copy()
    _cache[key] = arr
    return arr

def overlay(frame, word, red, y=1080, pop=1.0):
    img = word_img(word, red)
    if pop != 1.0:
        img = cv2.resize(img, None, fx=pop, fy=pop, interpolation=cv2.INTER_LINEAR)
        h_, w_ = img.shape[:2]; x0 = (W - w_) // 2
        if x0 < 0: img = img[:, -x0:-x0 + W]; x0 = 0
    else:
        h_, w_ = img.shape[:2]; x0 = 0
    y0 = y - h_ // 2; h_, w_ = img.shape[:2]
    roi = frame[y0:y0 + h_, x0:x0 + w_]
    a = img[:, :, 3:4].astype(np.uint16)
    roi[:] = ((img[:, :, :3].astype(np.uint16) * 255 + roi.astype(np.uint16) * (255 - a)) // 255).astype(np.uint8)
    return frame

def build(ep, script_file, red_words, lead=0.1):
    import json
    S = json.load(open(f"{EP}/{script_file}"))[ep]
    caps = {}
    for n, text in S:
        sid = f"{ep}_{n}"
        ws = word_times(text, f"{EP}/vo_{sid}.wav")
        caps[sid] = [(re.sub(r"[^\w'’]", "", w).upper(), t0 + lead, t1 + lead,
                      re.sub(r"[^\w]", "", w).lower() in red_words) for w, t0, t1 in ws if re.sub(r"[^\w]", "", w)]
    return caps

def wrap(fn, words, y=1330):
    def frame(t, i, T):
        f = fn(t, i, T)
        cur = None
        for k, (w, t0, t1, red) in enumerate(words):
            end = words[k + 1][1] if k + 1 < len(words) else t1 + 0.35
            if t0 <= t < end: cur = (w, red, t - t0)
        if cur:
            f = np.ascontiguousarray(f)
            pop = 1.0 + 0.12 * max(0, 1 - cur[2] / 0.08)
            f = overlay(f, cur[0], cur[1], y, pop)
        return f
    return frame
