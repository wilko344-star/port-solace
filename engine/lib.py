import json, math, os, subprocess, sys
import numpy as np, cv2, cairocffi as cairo

W, H, FPS = 1080, 1920, 30
EP = "/home/claude/ep"
def col(c, m=1.0):
    return tuple(max(0, min(1, v / 255 * m)) for v in c)

def col_scale(c, m): return tuple(int(v * m) for v in c)

def ease(x):
    x = max(0, min(1, x)); return x * x * (3 - 2 * x)

# ---------------- drawing helpers (cairo) ----------------
def new_surface():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    return s, cairo.Context(s)

def surf_to_np(s):
    s.flush()
    return np.ndarray((H, W, 4), np.uint8, s.get_data()).copy()

def np_to_surf(arr, s):
    s.flush()
    np.ndarray((H, W, 4), np.uint8, s.get_data())[:] = arr
    s.mark_dirty()

def vgrad(ctx, y0, y1, c0, c1, x0=0, x1=W):
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgb(0, *col(c0)); g.add_color_stop_rgb(1, *col(c1))
    ctx.set_source(g); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.fill()

def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()

def shaded(ctx, c, x0, x1, light=1.0, edge=True):
    """fill current path with cylinder-ish horizontal shading"""
    g = cairo.LinearGradient(x0, 0, x1, 0)
    g.add_color_stop_rgb(0, *col(c, 0.85 * light))
    g.add_color_stop_rgb(0.3, *col(c, 1.18 * light))
    g.add_color_stop_rgb(1, *col(c, 0.55 * light))
    ctx.set_source(g)
    if edge:
        ctx.fill_preserve(); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.set_line_width(2); ctx.stroke()
    else:
        ctx.fill()

def figure(ctx, cx, foot, h, coat, pants=(40, 44, 55), skin=(214, 172, 132), light=1.0,
           view="front", armL=8, armR=8, head_down=0.0, eyes="open", step=0.0,
           hood=True, cap=None, silhouette=False, hair=None, bun=False, glasses=False, hat=None, mouth=None, brows=None):
    """Blocky toy figure. armL/armR degrees from hanging down (positive = outward/up)."""
    u = h / 2.85
    if silhouette:
        coat = pants = skin = (18, 20, 26); cap = cap and (18, 20, 26)
    lt = light
    legTop = foot - 1.0 * u
    hipTop = legTop - 0.16 * u
    torTop = hipTop - 1.0 * u
    headB = torTop - 0.07 * u
    headT = headB - 0.62 * u
    hw = 0.62 * u
    # legs
    for i, sgn in enumerate((-1, 1)):
        off = step * 0.08 * u * (1 if i == 0 else -1)
        x = cx + (0.03 * u if sgn > 0 else -0.48 * u)
        ctx.rectangle(x, legTop, 0.45 * u, 1.0 * u - abs(off) + off)
        shaded(ctx, pants, x, x + 0.45 * u, lt)
        # boots
        ctx.rectangle(x, foot - 0.18 * u + off, 0.45 * u, 0.18 * u)
        shaded(ctx, (25, 25, 28), x, x + 0.45 * u, lt)
    ctx.rectangle(cx - 0.5 * u, hipTop, 1.0 * u, 0.18 * u)
    shaded(ctx, pants, cx - 0.5 * u, cx + 0.5 * u, lt)
    # hood back
    if hood:
        rrect(ctx, cx - 0.46 * u, headT - 0.1 * u, 0.92 * u, 0.8 * u, 0.3 * u)
        shaded(ctx, coat, cx - 0.46 * u, cx + 0.46 * u, lt * 0.8)
    # torso trapezoid (coat runs a little below hips)
    ctx.move_to(cx - 0.4 * u, torTop); ctx.line_to(cx + 0.4 * u, torTop)
    ctx.line_to(cx + 0.52 * u, hipTop + 0.22 * u); ctx.line_to(cx - 0.52 * u, hipTop + 0.22 * u)
    ctx.close_path(); shaded(ctx, coat, cx - 0.52 * u, cx + 0.52 * u, lt)
    if view == "front":
        # zip line and toggles
        ctx.set_source_rgba(0, 0, 0, 0.35); ctx.set_line_width(max(1, 0.025 * u))
        ctx.move_to(cx, torTop + 0.05 * u); ctx.line_to(cx, hipTop + 0.2 * u); ctx.stroke()
    # arms
    def arm2(sgn, ang):
        sx = cx + sgn * 0.42 * u; sy = torTop + 0.12 * u
        ctx.save(); ctx.translate(sx, sy)
        ctx.rotate(-sgn * math.radians(ang))  # positive ang swings the hand outward
        rrect(ctx, -0.14 * u, -0.08 * u, 0.28 * u, 0.9 * u, 0.12 * u)
        shaded(ctx, coat, -0.14 * u, 0.14 * u, lt)
        ctx.arc(0, 0.92 * u, 0.13 * u, 0, 2 * math.pi)
        shaded(ctx, skin, -0.13 * u, 0.13 * u, lt)
        ctx.restore()
    arm2(-1, armL); arm2(1, armR)
    # neck + head
    ctx.rectangle(cx - 0.15 * u, headB - 0.02 * u, 0.3 * u, 0.12 * u); shaded(ctx, skin, cx - .15 * u, cx + .15 * u, lt * .8)
    hx = cx - hw / 2
    if bun and hair:
        ctx.arc(cx, headT - 0.06 * u, 0.2 * u, 0, 2 * math.pi); shaded(ctx, hair, cx - .2 * u, cx + .2 * u, lt)
    rrect(ctx, hx, headT, hw, 0.62 * u, 0.16 * u)
    if view == "back":
        shaded(ctx, coat if hood else (hair or cap or (60, 50, 40)), hx, hx + hw, lt)
    else:
        shaded(ctx, skin, hx, hx + hw, lt)
        fy = headT + 0.31 * u + head_down * 0.1 * u
        ex = 0.13 * u
        lw = max(1.5, 0.03 * u)
        dark = col((22, 18, 18))
        ctx.set_source_rgb(*dark)
        for sg in (-1, 1):
            ecx = cx + sg * ex
            if eyes == "closed":
                ctx.set_line_width(lw); ctx.move_to(ecx - 0.05 * u, fy + 0.01 * u); ctx.line_to(ecx + 0.05 * u, fy + 0.01 * u); ctx.stroke()
            elif eyes == "happy":
                ctx.set_line_width(lw * 1.2); ctx.arc(ecx, fy + 0.03 * u, 0.045 * u, math.pi * 1.1, math.pi * 1.9); ctx.stroke()
            elif eyes == "narrow":
                ctx.set_line_width(0.05 * u); ctx.move_to(ecx - 0.055 * u, fy); ctx.line_to(ecx + 0.055 * u, fy); ctx.stroke()
            else:
                r = 0.058 * u if eyes == "wide" else 0.042 * u
                ey = fy - (0.05 * u if eyes == "up" else 0)
                ctx.save(); ctx.translate(ecx, ey); ctx.scale(1, 1.35); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.fill(); ctx.restore()
                if eyes == "wide":
                    ctx.set_source_rgb(1, 1, 1); ctx.arc(ecx + 0.015 * u, ey - 0.02 * u, 0.014 * u, 0, 2 * math.pi); ctx.fill(); ctx.set_source_rgb(*dark)
        br = brows if brows is not None else {"closed": "worried", "scared": "worried", "up": "worried"}.get(eyes)
        if br:
            ctx.set_line_width(max(1.5, 0.028 * u))
            yi, yo = {"worried": (-.13, -.09), "angry": (-.075, -.13), "raised": (-.16, -.15)}[br]
            for sg in (-1, 1):
                ecx = cx + sg * ex
                ctx.move_to(ecx - sg * 0.06 * u, fy + yi * u); ctx.line_to(ecx + sg * 0.06 * u, fy + yo * u); ctx.stroke()
        m = mouth or ("o" if eyes in ("scared", "up", "wide") else "line")
        my = fy + 0.15 * u
        ctx.set_line_width(max(1.5, 0.026 * u))
        if m == "line":
            ctx.move_to(cx - 0.06 * u, my); ctx.line_to(cx + 0.06 * u, my); ctx.stroke()
        elif m == "o":
            ctx.save(); ctx.translate(cx, my); ctx.scale(1, 1.3); ctx.arc(0, 0, 0.035 * u, 0, 2 * math.pi); ctx.fill(); ctx.restore()
        elif m == "shout":
            ctx.save(); ctx.translate(cx, my + 0.02 * u); ctx.scale(1, 1.25); ctx.arc(0, 0, 0.065 * u, 0, 2 * math.pi); ctx.fill(); ctx.restore()
        elif m == "smile":
            ctx.arc(cx, my - 0.05 * u, 0.08 * u, 0.2 * math.pi, 0.8 * math.pi); ctx.stroke()
        elif m == "grin":
            ctx.arc(cx, my - 0.03 * u, 0.09 * u, 0, math.pi); ctx.close_path(); ctx.fill()
        elif m == "frown":
            ctx.arc(cx, my + 0.06 * u, 0.07 * u, 1.2 * math.pi, 1.8 * math.pi); ctx.stroke()
        elif m == "tight":
            ctx.set_line_width(0.04 * u); ctx.move_to(cx - 0.04 * u, my); ctx.line_to(cx + 0.04 * u, my); ctx.stroke()
        if glasses:
            ctx.set_line_width(max(1.5, 0.022 * u))
            for sg in (-1, 1):
                ctx.arc(cx + sg * ex, fy, 0.08 * u, 0, 2 * math.pi); ctx.stroke()
            ctx.move_to(cx - ex + 0.08 * u, fy); ctx.line_to(cx + ex - 0.08 * u, fy); ctx.stroke()
    if hair and not hood and view == "front":
        rrect(ctx, hx - 0.03 * u, headT - 0.05 * u, hw + 0.06 * u, 0.17 * u, 0.08 * u); shaded(ctx, hair, hx, hx + hw, lt)
        for sg in (-1, 1):
            xx_ = hx - 0.03 * u if sg < 0 else hx + hw - 0.04 * u
            ctx.rectangle(xx_, headT, 0.07 * u, 0.28 * u); shaded(ctx, hair, xx_, xx_ + 0.07 * u, lt)
    if hood and view == "front":
        ctx.set_source_rgb(*col(coat, 0.75 * lt)); ctx.set_line_width(0.07 * u)
        rrect(ctx, hx - 0.03 * u, headT - 0.04 * u, hw + 0.06 * u, 0.68 * u, 0.2 * u); ctx.stroke()
    if cap:
        rrect(ctx, hx - 0.04 * u, headT - 0.12 * u, hw + 0.08 * u, 0.2 * u, 0.06 * u)
        shaded(ctx, cap, hx, hx + hw, lt)
        ctx.rectangle(hx - 0.04 * u, headT + 0.04 * u, hw * 0.75, 0.06 * u); shaded(ctx, cap, hx, hx + hw, lt * .7)
    if hat:
        kind, hc = hat
        if kind == "bucket":
            rrect(ctx, hx + 0.03 * u, headT - 0.2 * u, hw - 0.06 * u, 0.28 * u, 0.09 * u); shaded(ctx, hc, hx, hx + hw, lt)
            rrect(ctx, hx - 0.13 * u, headT + 0.03 * u, hw + 0.26 * u, 0.08 * u, 0.04 * u); shaded(ctx, hc, hx - .13 * u, hx + hw + .13 * u, lt * .85)
        else:
            top = (236, 236, 230) if kind == "captain" else hc
            rrect(ctx, hx - 0.07 * u, headT - 0.2 * u, hw + 0.14 * u, 0.2 * u, 0.08 * u); shaded(ctx, top, hx, hx + hw, lt)
            ctx.rectangle(hx - 0.01 * u, headT - 0.03 * u, hw + 0.02 * u, 0.09 * u); shaded(ctx, (20, 24, 40) if kind == "captain" else col_scale(hc, .6), hx, hx + hw, lt)
            if kind == "captain":
                ctx.arc(cx, headT - 0.02 * u, 0.045 * u, 0, 2 * math.pi); ctx.set_source_rgb(*col((220, 180, 60), lt)); ctx.fill()
            if view == "front":
                ctx.move_to(hx + 0.04 * u, headT + 0.06 * u); ctx.line_to(hx + hw - 0.04 * u, headT + 0.06 * u)
                ctx.line_to(hx + hw + 0.03 * u, headT + 0.13 * u); ctx.line_to(hx - 0.03 * u, headT + 0.13 * u); ctx.close_path()
                ctx.set_source_rgb(*col((14, 14, 16))); ctx.fill()
    return {"head": (cx, headT + 0.3 * u), "u": u}

def lighthouse(ctx, x, base, h, dim=1.0, door_open=False):
    bw, tw = 0.24 * h, 0.15 * h
    top = base - 0.78 * h
    # tower
    ctx.move_to(x - bw / 2, base); ctx.line_to(x - tw / 2, top); ctx.line_to(x + tw / 2, top); ctx.line_to(x + bw / 2, base); ctx.close_path()
    shaded(ctx, (175, 172, 165), x - bw / 2, x + bw / 2, dim)
    # stripes
    for i in range(3):
        y0 = base - (0.14 + i * 0.22) * h; y1 = y0 - 0.1 * h
        def wa(y): f = (base - y) / (base - top); return bw / 2 + (tw / 2 - bw / 2) * f
        ctx.move_to(x - wa(y0), y0); ctx.line_to(x - wa(y1), y1); ctx.line_to(x + wa(y1), y1); ctx.line_to(x + wa(y0), y0); ctx.close_path()
        shaded(ctx, (128, 38, 36), x - bw / 2, x + bw / 2, dim, edge=False)
    # door
    dw, dh = 0.06 * h, 0.1 * h
    ctx.rectangle(x - dw / 2, base - dh, dw, dh)
    ctx.set_source_rgb(*col((10, 10, 12) if door_open else (60, 42, 32), dim)); ctx.fill()
    if door_open:
        ctx.move_to(x - dw / 2, base); ctx.line_to(x - dw / 2, base - dh); ctx.line_to(x - dw * 0.95, base - dh * 1.04); ctx.line_to(x - dw * 0.95, base + dh * 0.04); ctx.close_path()
        shaded(ctx, (70, 50, 38), x - dw, x - dw / 2, dim)
    # gallery
    gy = top
    ctx.rectangle(x - tw * 0.8, gy - 0.02 * h, tw * 1.6, 0.025 * h); shaded(ctx, (40, 42, 46), x - tw, x + tw, dim)
    ctx.set_source_rgb(*col((40, 42, 46), dim)); ctx.set_line_width(max(1, 0.004 * h))
    ctx.move_to(x - tw * 0.8, gy - 0.07 * h); ctx.line_to(x + tw * 0.8, gy - 0.07 * h); ctx.stroke()
    for i in range(9):
        xx = x - tw * 0.8 + i * tw * 1.6 / 8; ctx.move_to(xx, gy - 0.02 * h); ctx.line_to(xx, gy - 0.07 * h); ctx.stroke()
    # lamp room
    lw = tw * 0.7; lt_ = gy - 0.02 * h - 0.1 * h
    ctx.rectangle(x - lw / 2, lt_, lw, 0.1 * h); ctx.set_source_rgb(*col((24, 28, 34), dim)); ctx.fill()
    # roof
    ctx.move_to(x - lw * 0.65, lt_); ctx.line_to(x, lt_ - 0.07 * h); ctx.line_to(x + lw * 0.65, lt_); ctx.close_path()
    shaded(ctx, (36, 38, 42), x - lw, x + lw, dim)
    return {"lamp": (x, lt_ + 0.05 * h), "lamp_rect": (x - lw / 2 + 0.01 * h, lt_ + 0.008 * h, lw - 0.02 * h, 0.084 * h), "gallery": (x, gy - 0.02 * h), "tw": tw}

def lamp_window(ctx, info, on, a=1.0):
    x, y, w, h = info["lamp_rect"]
    ctx.rectangle(x, y, w, h)
    if on: ctx.set_source_rgba(1, 0.9, 0.62, a)
    else: ctx.set_source_rgba(0.12, 0.14, 0.17, 1)
    ctx.fill()

def rocks(ctx, x, y, w, h, c=(30, 33, 38), seed=1):
    rng = np.random.default_rng(seed)
    for i in range(int(w / (h * 0.5)) + 3):
        bx = x + rng.uniform(0, w); bw_ = rng.uniform(.4, .9) * h; bh = rng.uniform(.4, 1.0) * h
        ctx.move_to(bx - bw_ / 2, y + h * 0.3); ctx.line_to(bx - bw_ * .4, y + h * .3 - bh); ctx.line_to(bx + bw_ * .3, y + h * .3 - bh * 1.05); ctx.line_to(bx + bw_ / 2, y + h * .3); ctx.close_path()
        shaded(ctx, c, bx - bw_ / 2, bx + bw_ / 2, 1.0, edge=False)

def sea(ctx, y0, y1, c0=(22, 32, 44), c1=(8, 12, 18), seed=3, glint=0.06):
    vgrad(ctx, y0, y1, c0, c1)
    rng = np.random.default_rng(seed)
    for i in range(160):
        yy = y0 + (y1 - y0) * rng.random() ** 1.6
        ww = rng.uniform(20, 140) * (1 + (yy - y0) / (y1 - y0 + 1) * 2)
        xx = rng.uniform(-50, W)
        ctx.set_source_rgba(0.6, 0.7, 0.8, glint * rng.uniform(.3, 1)); ctx.set_line_width(rng.uniform(1, 3))
        ctx.move_to(xx, yy); ctx.line_to(xx + ww, yy); ctx.stroke()

def sky(ctx, y1, c0=(10, 13, 20), c1=(34, 42, 54)):
    vgrad(ctx, 0, y1, c0, c1)

def town(ctx, x0, x1, base, sc=1.0, dim=1.0, seed=5, windows=0.35):
    rng = np.random.default_rng(seed); x = x0
    while x < x1:
        w = rng.uniform(70, 130) * sc; h = rng.uniform(90, 170) * sc
        c = [(42, 46, 56), (52, 46, 44), (38, 48, 52), (56, 54, 50)][rng.integers(4)]
        ctx.rectangle(x, base - h, w, h); shaded(ctx, c, x, x + w, dim, edge=False)
        ctx.move_to(x - 6 * sc, base - h); ctx.line_to(x + w / 2, base - h - w * 0.45); ctx.line_to(x + w + 6 * sc, base - h); ctx.close_path()
        shaded(ctx, (26, 26, 30), x, x + w, dim, edge=False)
        for r in range(int(h / (40 * sc))):
            for cI in range(int(w / (34 * sc))):
                wx = x + 12 * sc + cI * 34 * sc; wy = base - h + 18 * sc + r * 40 * sc
                if wy + 18 * sc > base - 8: continue
                lit = rng.random() < windows
                ctx.rectangle(wx, wy, 14 * sc, 18 * sc)
                ctx.set_source_rgb(*(col((240, 190, 110), dim) if lit else col((18, 20, 24))))
                ctx.fill()
        x += w + rng.uniform(4, 16) * sc

def wall(ctx, y0, y1, c=(58, 58, 60), x0=0, x1=W, rows=4, seed=7):
    vgrad(ctx, y0, y1, tuple(v * 1.1 for v in c), tuple(v * 0.55 for v in c), x0, x1)
    rng = np.random.default_rng(seed)
    ctx.set_source_rgba(0, 0, 0, 0.45); ctx.set_line_width(3)
    rh = (y1 - y0) / rows
    for r in range(rows + 1):
        yy = y0 + r * rh; ctx.move_to(x0, yy); ctx.line_to(x1, yy); ctx.stroke()
        off = rng.uniform(0, 120)
        for xx in np.arange(x0 - off, x1, 170):
            ctx.move_to(xx, yy); ctx.line_to(xx, yy + rh); ctx.stroke()
    # wet sheen on top edge
    ctx.set_source_rgba(0.7, 0.75, 0.85, 0.18); ctx.set_line_width(4); ctx.move_to(x0, y0 + 2); ctx.line_to(x1, y0 + 2); ctx.stroke()

def railing(ctx, y, x0=0, x1=W, h=120, c=(30, 32, 36)):
    ctx.set_source_rgb(*col(c)); ctx.set_line_width(9)
    ctx.move_to(x0, y - h); ctx.line_to(x1, y - h); ctx.stroke()
    ctx.set_line_width(5); ctx.move_to(x0, y - h * .5); ctx.line_to(x1, y - h * .5); ctx.stroke()
    for xx in np.arange(x0 + 20, x1, 150):
        ctx.rectangle(xx, y - h - 6, 14, h + 6); ctx.fill()

def text_center(ctx, s, x, y, size, rgb, font="Anton", alpha=1.0):
    ctx.select_font_face(font); ctx.set_font_size(size)
    xb, yb, tw, th, xa, ya = ctx.text_extents(s)
    ctx.move_to(x - tw / 2 - xb, y); ctx.set_source_rgba(*col(rgb), alpha); ctx.show_text(s)

# ---------------- per-frame effects (OpenCV, uint8) ----------------
rng0 = np.random.default_rng(11)
NR = 420
RAIN = {"x": rng0.uniform(-200, W + 200, NR), "y": rng0.uniform(0, H, NR),
        "sp": rng0.uniform(55, 95, NR), "len": rng0.uniform(35, 90, NR), "b": rng0.uniform(70, 190, NR)}

def add_rain(frame, t, amt=1.0, slant=0.18):
    if amt <= 0: return frame
    layer = np.zeros((H, W, 3), np.uint8)
    n = int(NR * min(amt, 1))
    for i in range(n):
        y = (RAIN["y"][i] + t * FPS * RAIN["sp"][i]) % (H + 200) - 100
        x = RAIN["x"][i] + y * slant
        L = RAIN["len"][i]; b = int(RAIN["b"][i])
        cv2.line(layer, (int(x), int(y)), (int(x + L * slant), int(y + L)), (b, b, int(b * 0.95)), 2, cv2.LINE_AA)
    return cv2.addWeighted(frame, 1.0, layer, 0.42 * min(amt, 1.3), 0)

def make_fog(seed=4):
    r = np.random.default_rng(seed)
    small = (r.random((60, 70)) * 255).astype(np.uint8)
    big = cv2.resize(small, (W * 2, H), interpolation=cv2.INTER_CUBIC)
    big = cv2.GaussianBlur(big, (0, 0), 60)
    big = cv2.normalize(big, None, 0, 255, cv2.NORM_MINMAX)
    # stronger toward lower-middle of frame
    ramp = np.clip(np.linspace(0.25, 1.0, H) ** 0.8, 0, 1)[:, None]
    big = (big * ramp).astype(np.uint8)
    return cv2.cvtColor(big, cv2.COLOR_GRAY2BGR)
FOG = make_fog()
FOG_TINT = np.array([1.0, 0.95, 0.88])

def add_fog(frame, t, amt, speed=12):
    if amt <= 0: return frame
    off = int(t * speed * FPS / 3) % W
    crop = FOG[:, off:off + W]
    return cv2.addWeighted(frame, 1.0, crop, 0.28 * amt, 0)

def beam_layer(origin, ang_deg, length=2600, spread=6.0, inten=1.0, glow=1.0, tint=(170, 225, 255)):
    q = 4; layer = np.zeros((H // q, W // q, 3), np.uint8)
    ox, oy = origin[0] / q, origin[1] / q
    a0, a1 = math.radians(ang_deg - spread), math.radians(ang_deg + spread)
    pts = np.array([[ox, oy], [ox + math.cos(a0) * length / q, oy + math.sin(a0) * length / q],
                    [ox + math.cos(a1) * length / q, oy + math.sin(a1) * length / q]], np.int32)
    c = tuple(int(v * 0.55 * inten) for v in tint)
    if inten > 0: cv2.fillConvexPoly(layer, pts, c, cv2.LINE_AA)
    if glow > 0: cv2.circle(layer, (int(ox), int(oy)), 14, tuple(int(v * glow) for v in tint), -1, cv2.LINE_AA)
    layer = cv2.GaussianBlur(layer, (0, 0), 7)
    if glow > 0: cv2.circle(layer, (int(ox), int(oy)), 3, (230, 245, 255), -1, cv2.LINE_AA)
    return cv2.resize(layer, (W, H), interpolation=cv2.INTER_LINEAR)

def glow_layer(origin, radius, inten, tint=(170, 225, 255)):
    q = 4; layer = np.zeros((H // q, W // q, 3), np.uint8)
    cv2.circle(layer, (int(origin[0] / q), int(origin[1] / q)), int(radius / q), tuple(int(v * inten) for v in tint), -1)
    layer = cv2.GaussianBlur(layer, (0, 0), radius / q / 2 + 1)
    return cv2.resize(layer, (W, H), interpolation=cv2.INTER_LINEAR)

yy, xx = np.mgrid[0:H, 0:W]
d = np.sqrt(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H / 2) / (H * 0.7)) ** 2)
VIG = cv2.cvtColor(np.clip(255 * (1 - 0.55 * d ** 2.2), 60, 255).astype(np.uint8), cv2.COLOR_GRAY2BGR)
del yy, xx, d
GRAIN = [(np.random.default_rng(i).integers(0, 9, (H, W, 1), dtype=np.uint8).repeat(3, 2)) for i in range(4)]

def zoom(frame, z, cx=W / 2, cy=H / 2):
    if abs(z - 1) < 1e-4: return frame
    M = np.float32([[z, 0, cx - z * cx], [0, z, cy - z * cy]])
    return cv2.warpAffine(frame, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

def finish(frame, i, bright=1.0):
    frame = cv2.multiply(frame, VIG, scale=1 / 255)
    g = GRAIN[i % 4]; frame = cv2.add(frame, g); frame = cv2.subtract(frame, GRAIN[(i + 2) % 4])
    if bright != 1.0: frame = cv2.convertScaleAbs(frame, alpha=bright)
    return frame

