"""Shared props, scene engine, render + audio for Port Solace episodes."""
import json, math, os, subprocess
import numpy as np, cv2, cairocffi as cairo, soundfile as sf
from scipy.signal import lfilter, butter, sosfilt
from lib import *

EP = "/home/claude/ep"

# ---------------- props ----------------
def gull(c, x, y, sc, facing=1, hat=True, foot_up=0.0, eye="angry", flap=0.0, apron=False, chip=False, light=1.0, head_tilt=0.0):
    c.save(); c.translate(x, y); c.scale(facing * sc, sc)
    def fill(col_, x0, x1, edge=True):
        g = cairo.LinearGradient(x0, 0, x1, 0)
        g.add_color_stop_rgb(0, *col(col_, 0.9 * light)); g.add_color_stop_rgb(0.35, *col(col_, 1.08 * light)); g.add_color_stop_rgb(1, *col(col_, 0.68 * light))
        c.set_source(g)
        if edge:
            c.fill_preserve(); c.set_source_rgba(0, 0, 0, 0.35); c.set_line_width(1.6 / sc); c.stroke()
        else: c.fill()
    # legs
    for lx, up in ((-10, 0.0), (10, foot_up)):
        c.save(); c.translate(lx, -30); c.rotate(-up * 1.4)
        c.rectangle(-3, 0, 6, 28); fill((236, 150, 60), -3, 3, False)
        c.move_to(-8, 28); c.line_to(12, 28); c.line_to(2, 22); c.close_path(); fill((236, 150, 60), -8, 12, False)
        c.restore()
    # tail
    c.move_to(-50, -58); c.line_to(-82, -66); c.line_to(-78, -50); c.line_to(-50, -44); c.close_path(); fill((50, 52, 58), -82, -50)
    # body
    rrect(c, -56, -80, 100, 52, 24); fill((242, 242, 238), -56, 44)
    if apron:
        rrect(c, -10, -74, 46, 44, 8); fill((70, 110, 170), -10, 36)
        c.set_source_rgba(1, 1, 1, .8); c.set_line_width(2.5)
        for k in range(3): c.move_to(-10, -64 + k * 12); c.line_to(36, -64 + k * 12); c.stroke()
    # wing
    c.save(); c.translate(12, -72); c.rotate(-flap)
    rrect(c, -64, -4, 76, 30, 13); fill((150, 158, 168), -64, 12)
    c.move_to(-64, 4); c.line_to(-80, 10); c.line_to(-62, 22); c.close_path(); fill((36, 36, 40), -80, -62)
    c.restore()
    # head
    c.save(); c.translate(34, -96); c.rotate(head_tilt)
    rrect(c, -22, -24, 46, 46, 17); fill((246, 246, 242), -22, 24)
    c.move_to(20, -4); c.line_to(50, 2); c.line_to(20, 9); c.close_path(); fill((240, 192, 40), 20, 50)
    c.arc(40, 4, 3, 0, 2 * math.pi); c.set_source_rgb(*col((200, 40, 30))); c.fill()
    if chip:
        c.save(); c.translate(44, 4); c.rotate(0.35); c.rectangle(0, -4, 34, 8); fill((236, 196, 96), 0, 34); c.restore()
    c.set_source_rgb(.06, .06, .07)
    if eye == "narrow":
        c.set_line_width(4.5); c.move_to(4, -4); c.line_to(16, -4); c.stroke()
    else:
        c.arc(10, -4, 4.2, 0, 2 * math.pi); c.fill()
        c.set_source_rgb(1, 1, 1); c.arc(11.5, -5.5, 1.3, 0, 2 * math.pi); c.fill(); c.set_source_rgb(.06, .06, .07)
    if eye in ("angry", "narrow"):
        c.set_line_width(4); c.move_to(1, -15); c.line_to(18, -10); c.stroke()
    if hat:
        rrect(c, -22, -40, 50, 17, 7); fill((238, 238, 232), -22, 28)
        c.rectangle(-18, -27, 42, 7); fill((22, 26, 44), -18, 24, False)
        c.arc(3, -24, 3.2, 0, 2 * math.pi); c.set_source_rgb(*col((222, 182, 60))); c.fill()
        c.move_to(14, -20); c.line_to(32, -18); c.line_to(14, -15); c.close_path(); c.set_source_rgb(.06, .06, .07); c.fill()
    c.restore(); c.restore()

def cloud(c, x, y, s, face=None, base=(108, 114, 124), light=1.0):
    blobs = [(-0.55, 0.05, 0.32), (-0.2, -0.2, 0.42), (0.22, -0.12, 0.4), (0.55, 0.06, 0.3), (0.0, 0.1, 0.4)]
    g = cairo.LinearGradient(0, y - s * 0.6, 0, y + s * 0.4)
    g.add_color_stop_rgb(0, *col(base, 1.25 * light)); g.add_color_stop_rgb(1, *col(base, 0.7 * light))
    for bx, by, br in blobs:
        c.arc(x + bx * s, y + by * s, br * s, 0, 2 * math.pi); c.new_sub_path()
    c.rectangle(x - 0.6 * s, y, 1.2 * s, 0.3 * s)
    c.set_source(g); c.fill()
    if face:
        c.set_source_rgb(.1, .1, .12)
        for sg in (-1, 1):
            ex = x + sg * 0.16 * s; ey = y - 0.02 * s
            c.set_line_width(0.05 * s)
            if face == "angry":
                c.move_to(ex - 0.06 * s, ey); c.line_to(ex + 0.06 * s, ey); c.stroke()
                c.set_line_width(0.035 * s); c.move_to(ex - sg * 0.08 * s, ey - 0.05 * s); c.line_to(ex + sg * 0.07 * s, ey - 0.11 * s); c.stroke()
            else:
                c.arc(ex, ey, 0.035 * s, 0, 2 * math.pi); c.fill()
        c.set_line_width(0.03 * s); c.arc(x, y + 0.2 * s, 0.07 * s, 1.2 * math.pi, 1.8 * math.pi); c.stroke()

def bubble(c, x, y, text, size=70, tail=(-1, 1), w_pad=40):
    c.select_font_face("Anton"); c.set_font_size(size)
    xb, yb, tw, th, xa, ya = c.text_extents(text)
    bw, bh = tw + w_pad * 2, size * 1.6
    c.move_to(x + tail[0] * 30, y + bh / 2 - 4); c.line_to(x + tail[0] * 110, y + bh / 2 + 90 * tail[1]); c.line_to(x + tail[0] * 90, y + bh / 2 - 4); c.close_path()
    c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(0, 0, 0); c.set_line_width(5); c.stroke()
    rrect(c, x - bw / 2, y - bh / 2, bw, bh, 34); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(0, 0, 0); c.set_line_width(6); c.stroke()
    c.move_to(x - tw / 2 - xb, y + size * 0.36); c.set_source_rgb(.05, .05, .06); c.show_text(text)

def board(c, x, y, w, h, lines, post=True, base=(200, 196, 182), light=0.8, seed=9):
    if post:
        c.rectangle(x + w / 2 - 22, y, 44, 1400); shaded(c, (70, 52, 38), x + w / 2 - 22, x + w / 2 + 22)
    c.rectangle(x, y, w, h); shaded(c, base, x, x + w, light)
    c.set_source_rgba(0, 0, 0, .5); c.set_line_width(6); c.rectangle(x, y, w, h); c.stroke()
    r = np.random.default_rng(seed)
    for i in range(24):
        xx_ = r.uniform(x + 10, x + w - 10); c.set_source_rgba(0.2, 0.18, 0.15, r.uniform(.04, .12)); c.set_line_width(r.uniform(2, 7))
        c.move_to(xx_, y + 5); c.line_to(xx_ + r.uniform(-6, 6), y + r.uniform(40, h)); c.stroke()
    for (t, yy_, sz, rgb) in lines:
        text_center(c, t, x + w / 2, y + yy_, sz, rgb)

def umbrella(c, x, y, r, colr):
    c.set_source_rgb(*col((30, 30, 32))); c.set_line_width(max(2, r * 0.05)); c.move_to(x, y); c.line_to(x, y + r * 1.2); c.stroke()
    c.arc(x, y, r, math.pi, 2 * math.pi); c.close_path(); shaded(c, colr, x - r, x + r)

def endcard(rule, sub):
    s, c = new_surface()
    vgrad(c, 0, H, (8, 10, 14), (2, 3, 5))
    text_center(c, "PORT SOLACE", 540, 880, 170, (226, 226, 222))
    text_center(c, rule, 540, 1040, 90, (196, 38, 34))
    yy_ = 1130
    for ln in sub:
        text_center(c, ln, 540, yy_, 46, (170, 170, 170)); yy_ += 62
    bg = surf_to_np(s)
    def frame(t, i, T):
        f = add_rain(bg[:, :, :3].copy(), t, 0.6)
        return finish(f, i, max(0, min(1, t / 0.35) * min(1, (T - t) / 0.9)))
    return frame

# ---------------- generic scene ----------------
def scene(bg_draw, dyn=None, z=(1.0, 1.06, W / 2, H / 2), rain=0.8, fog=0.4, post=None, bright=None, fog_speed=12, rain_fn=None):
    s, c = new_surface(); st = bg_draw(c) or {}; bg = surf_to_np(s)
    def frame(t, i, T):
        if dyn:
            np_to_surf(bg, s); dyn(c, t, T, st); f = surf_to_np(s)[:, :, :3]
        else:
            f = bg[:, :, :3].copy()
        if post: f = post(f, t, T, st)
        zz = z(t, T) if callable(z) else z
        f = zoom(f, zz[0] + (zz[1] - zz[0]) * ease(t / T), zz[2], zz[3])
        fa = fog(t, T) if callable(fog) else fog
        f = add_fog(f, t, fa, fog_speed)
        ra = rain(t, T) if callable(rain) else rain
        f = add_rain(f, t, ra)
        if rain_fn: f = rain_fn(f, t, T, st)
        b = bright(t, T) if bright else 1.0
        return finish(f, i, b)
    return frame

def add_rain_region(frame, t, x0, x1, y0, y1, amt=1.0):
    layer = np.zeros((H, W, 3), np.uint8)
    wdt, hgt = max(1, x1 - x0), max(1, y1 - y0)
    n = int(140 * amt)
    for i in range(n):
        y = y0 + (RAIN["y"][i] + t * FPS * RAIN["sp"][i] * 0.8) % hgt
        x = x0 + (RAIN["x"][i] * 7.3) % wdt
        L = RAIN["len"][i] * 0.7; b = int(RAIN["b"][i])
        cv2.line(layer, (int(x), int(y)), (int(x + L * 0.08), int(min(y + L, y1))), (b + 40, b + 40, b + 30), 2, cv2.LINE_AA)
    return cv2.addWeighted(frame, 1.0, layer, 0.6, 0)

# ---------------- render + audio ----------------
def render_episode(ep, scenes, dur, out_name, sound, caps=None):
    ids = list(scenes)
    for sid in ids:
        fn = scenes[sid](); T = dur[sid]
        if caps and sid in caps:
            from caps import wrap; fn = wrap(fn, caps[sid])
        n = int(round(T * FPS)); tmp = f"{EP}/clip_{sid}.tmp.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "24", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
        for i in range(n): p.stdin.write(np.ascontiguousarray(fn(i / FPS, i, T)).tobytes())
        p.stdin.close()
        if p.wait() == 0: os.rename(tmp, f"{EP}/clip_{sid}.mp4")
        print(sid, n, flush=True)
    with open(f"{EP}/list_{ep}.txt", "w") as fh:
        for sid in ids: fh.write(f"file 'clip_{sid}.mp4'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{EP}/list_{ep}.txt", "-c", "copy", f"{EP}/video_{ep}.mp4"], check=True)
    mix_audio(ep, ids, dur, sound)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{EP}/video_{ep}.mp4", "-i", f"{EP}/mix_{ep}.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", f"{EP}/{out_name}"], check=True)
    print("done", out_name, flush=True)

def mix_audio(ep, ids, dur, sound):
    SR = 24000
    d = {k: round(dur[k] * FPS) / FPS for k in ids}
    start, t = {}, 0.0
    for k in ids: start[k] = t; t += d[k]
    N = int(t * SR) + SR; tt = np.arange(N) / SR; rng = np.random.default_rng(2)
    rain = sosfilt(butter(2, [400, 7000], "bandpass", fs=SR, output="sos"), rng.standard_normal(N)) * 0.06
    waves = sosfilt(butter(2, 300, "lowpass", fs=SR, output="sos"), rng.standard_normal(N)) * 0.1 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.09 * tt) ** 2)
    drone = (0.03 * np.sin(2 * np.pi * 55 * tt) + 0.02 * np.sin(2 * np.pi * 82.4 * tt + 1)) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.2 * tt))
    ra = np.zeros(N); wa = np.zeros(N)
    for k in ids:
        i0, i1 = int(start[k] * SR), int((start[k] + d[k]) * SR)
        r_, w_ = sound["rain"].get(k, sound.get("rain_default", 0.8)), sound["waves"].get(k, sound.get("waves_default", 0.6))
        ra[i0:i1] = r_; wa[i0:i1] = w_
    k_ = np.ones(int(0.25 * SR)) / int(0.25 * SR)
    ra = np.convolve(ra, k_, "same"); wa = np.convolve(wa, k_, "same")
    mix = rain * ra + waves * wa + drone * sound.get("drone", 0.6)
    def tone(at, f, amp, decay, kind="bell"):
        i = int(at * SR); n = int(SR * 2.0); x = np.arange(n) / SR; e = np.exp(-x * decay)
        if kind == "bell": seg = amp * e * (np.sin(2 * np.pi * f * x) + 0.4 * np.sin(2 * np.pi * f * 2.76 * x) * e ** 2)
        elif kind == "thud": seg = amp * e * np.sin(2 * np.pi * f * x) + amp * 0.3 * e ** 4 * rng.standard_normal(n)
        elif kind == "boing": seg = amp * e * np.sin(2 * np.pi * (f * x + 60 * np.sin(2 * np.pi * 6 * x) / (2 * np.pi * 6)))
        elif kind == "gull": seg = amp * np.exp(-x * 4) * np.sin(2 * np.pi * (f + 400 * np.sin(2 * np.pi * 9 * x)) * x) * (x < 0.6)
        elif kind == "whoosh":
            seg = amp * sosfilt(butter(2, [300, 2500], "bandpass", fs=SR, output="sos"), rng.standard_normal(n)) * np.sin(np.pi * np.clip(x / 0.7, 0, 1))
        mix[i:i + n] += seg[: len(mix) - i]
    for sid, off, f, amp, dec, kind in sound.get("hits", []):
        tone(start[sid] + off, f, amp, dec, kind)
    for k in ids:
        if not os.path.exists(f"{EP}/vo_{k}.wav"): continue
        v, sr = sf.read(f"{EP}/vo_{k}.wav"); i = int((start[k] + 0.1) * SR); mix[i:i + len(v)] += v
    mix = mix[: int(t * SR)]; mix /= np.abs(mix).max() / 0.92
    sf.write(f"{EP}/mix_{ep}.wav", mix.astype(np.float32), SR)

def preview(scenes, dur, ids=None, at=(0.25, 0.9), name="sheet", caps=None):
    tiles = []
    for sid in (ids or list(scenes)):
        fn = scenes[sid](); T = dur[sid]
        if caps and sid in caps:
            from caps import wrap; fn = wrap(fn, caps[sid])
        for p in at:
            im = cv2.resize(fn(T * p, 0, T), (270, 480)); cv2.putText(im, f"{sid} {int(p*100)}", (6, 22), 0, 0.6, (0, 255, 255), 2); tiles.append(im)
    while len(tiles) % 8: tiles.append(np.zeros_like(tiles[0]))
    rows = [np.hstack(tiles[i:i + 8]) for i in range(0, len(tiles), 8)]
    cv2.imwrite(f"{EP}/{name}.jpg", np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 85])
