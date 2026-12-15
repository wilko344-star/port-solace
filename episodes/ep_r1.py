import json, math, os, subprocess, sys
import numpy as np, cv2, cairocffi as cairo

W, H, FPS = 1080, 1920, 30
EP = "/home/claude/ep"
VO = json.load(open(f"{EP}/vo_durations.json"))
PAD = {"s01": .6, "s02": .5, "s03": .6, "s04": .6, "s05": .6, "s06": .5, "s07": .5,
       "s08": .6, "s09": .6, "s10": .5, "s11": .5, "s12": 1.6, "s13": .7, "s14": 1.8}
DUR = {k: VO[k] + PAD[k] for k in VO}

def col(c, m=1.0):
    return tuple(max(0, min(1, v / 255 * m)) for v in c)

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
           hood=True, cap=None, silhouette=False):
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
    rrect(ctx, hx, headT, hw, 0.62 * u, 0.16 * u)
    if view == "back":
        shaded(ctx, coat if hood else (cap or (60, 50, 40)), hx, hx + hw, lt)
    else:
        shaded(ctx, skin, hx, hx + hw, lt)
        fy = headT + 0.31 * u + head_down * 0.1 * u
        ex = 0.13 * u
        ctx.set_source_rgb(*col((22, 18, 18)))
        for s in (-1, 1):
            if eyes == "closed":
                ctx.set_line_width(max(1.5, 0.03 * u))
                ctx.move_to(cx + s * ex - 0.05 * u, fy + 0.01 * u); ctx.line_to(cx + s * ex + 0.05 * u, fy + 0.01 * u); ctx.stroke()
            else:
                ey = fy - (0.05 * u if eyes == "up" else 0)
                ctx.save(); ctx.translate(cx + s * ex, ey); ctx.scale(1, 1.35)
                ctx.arc(0, 0, 0.042 * u, 0, 2 * math.pi); ctx.fill(); ctx.restore()
            if eyes in ("closed", "scared", "up"):
                ctx.set_line_width(max(1.5, 0.025 * u))
                ctx.move_to(cx + s * ex - s * 0.06 * u, fy - 0.13 * u)
                ctx.line_to(cx + s * ex + s * 0.06 * u, fy - 0.09 * u); ctx.stroke()
        ctx.set_line_width(max(1.5, 0.025 * u))
        my = fy + 0.15 * u
        if eyes in ("scared", "up"):
            ctx.save(); ctx.translate(cx, my); ctx.scale(1, 1.3); ctx.arc(0, 0, 0.035 * u, 0, 2 * math.pi); ctx.fill(); ctx.restore()
        else:
            ctx.move_to(cx - 0.06 * u, my); ctx.line_to(cx + 0.06 * u, my); ctx.stroke()
    if hood and view == "front":
        # hood rim around the face
        ctx.set_source_rgb(*col(coat, 0.75 * lt)); ctx.set_line_width(0.07 * u)
        rrect(ctx, hx - 0.03 * u, headT - 0.04 * u, hw + 0.06 * u, 0.68 * u, 0.2 * u); ctx.stroke()
    if cap:
        rrect(ctx, hx - 0.04 * u, headT - 0.12 * u, hw + 0.08 * u, 0.2 * u, 0.06 * u)
        shaded(ctx, cap, hx, hx + hw, lt)
        ctx.rectangle(hx - 0.04 * u, headT + 0.04 * u, hw * 0.75, 0.06 * u); shaded(ctx, cap, hx, hx + hw, lt * .7)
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

# ---------------- scenes ----------------
MIA = dict(coat=(196, 38, 34))
BRO = dict(coat=(52, 80, 128), pants=(34, 36, 44))

def scene_s01():
    s, c = new_surface()
    sky(c, 1150); sea(c, 1150, 1500)
    town(c, -20, 420, 1150, sc=0.55, dim=0.8, windows=0.3)
    rocks(c, 640, 1150, 380, 70, seed=2)
    lh = lighthouse(c, 840, 1140, 430, dim=0.55)
    lamp_window(c, lh, False)
    wall(c, 1500, H, c=(62, 62, 64))
    # sign post
    c.rectangle(500, 560, 44, 1000); shaded(c, (70, 52, 38), 500, 544)
    c.rectangle(200, 560, 680, 520); shaded(c, (200, 196, 182), 200, 880, 0.75)
    c.set_source_rgba(0, 0, 0, .5); c.set_line_width(6); c.rectangle(200, 560, 680, 520); c.stroke()
    for (bx, by) in ((222, 582), (858, 582), (222, 1058), (858, 1058)):
        c.arc(bx, by, 7, 0, 2 * math.pi); c.set_source_rgb(.25, .25, .25); c.fill()
    text_center(c, "PORT SOLACE", 540, 650, 52, (90, 30, 28))
    text_center(c, "RULE #1", 540, 770, 110, (25, 25, 28))
    text_center(c, "NEVER WAVE BACK", 540, 900, 92, (25, 25, 28))
    text_center(c, "AT THE LIGHTHOUSE", 540, 1010, 76, (25, 25, 28))
    # grime streaks on sign
    r = np.random.default_rng(9)
    for i in range(30):
        x = r.uniform(210, 870); c.set_source_rgba(0.2, 0.18, 0.15, r.uniform(.05, .15)); c.set_line_width(r.uniform(2, 8))
        c.move_to(x, 565); c.line_to(x + r.uniform(-6, 6), 565 + r.uniform(60, 500)); c.stroke()
    bg = surf_to_np(s)
    def frame(t, i, T):
        f = zoom(bg[:, :, :3].copy(), 1.0 + 0.07 * ease(t / T), 540, 820)
        f = add_fog(f, t, 0.5); f = add_rain(f, t, 1.0)
        return finish(f, i)
    return frame

def scene_s02():
    s, c = new_surface()
    sky(c, 1350, (8, 11, 17), (30, 37, 48)); sea(c, 1350, H)
    rocks(c, 150, 1360, 800, 160, seed=4)
    lh = lighthouse(c, 560, 1380, 1150, dim=0.5); lamp_window(c, lh, False)
    # sign silhouette foreground left
    c.rectangle(40, 1250, 30, 700); c.set_source_rgb(.03, .03, .04); c.fill()
    c.rectangle(-60, 1250, 260, 200); c.fill()
    bg = surf_to_np(s)
    def frame(t, i, T):
        f = zoom(bg[:, :, :3].copy(), 1.0 + 0.1 * ease(t / T), 560, 600)
        f = add_fog(f, t, 0.8); f = add_rain(f, t, 0.9)
        return finish(f, i)
    return frame

def scene_s03():
    s, c = new_surface()
    sky(c, 1100, (12, 15, 22), (40, 46, 56))
    sea(c, 1100, H, (26, 34, 44), (6, 9, 14), glint=0.08)
    lh = lighthouse(c, 230, 1110, 640, dim=0.5); lamp_window(c, lh, False)
    rocks(c, 0, 1110, 460, 90, seed=6)
    bg = surf_to_np(s)
    def frame(t, i, T):
        np_to_surf(bg, s)
        sink = ease((t / T - 0.35) / 0.65)
        foot = 1560 + sink * 520
        c.save(); c.rectangle(0, 0, W, 1560); c.clip()
        figure(c, 640, foot, 560, coat=(44, 50, 62), pants=(30, 32, 38), view="back", hood=False, cap=(28, 30, 40), light=0.75)
        c.restore()
        # ripples at waterline
        c.set_source_rgba(0.7, 0.78, 0.85, 0.25 * (0.4 + 0.6 * sink)); c.set_line_width(3)
        for k in range(3):
            rr = 120 + k * 70 + (t * 40) % 70
            c.save(); c.translate(640, 1560); c.scale(1, 0.18); c.arc(0, 0, rr, 0, 2 * math.pi); c.restore(); c.stroke()
        f = surf_to_np(s)[:, :, :3]
        f = zoom(f, 1.0 + 0.06 * ease(t / T), 640, 1200)
        f = add_fog(f, t, 0.6); f = add_rain(f, t, 0.7)
        return finish(f, i)
    return frame

def scene_s04():
    s, c = new_surface()
    sky(c, 1300, (12, 14, 20), (44, 48, 56)); sea(c, 1300, H)
    rocks(c, 200, 1320, 700, 130, seed=8)
    lh = lighthouse(c, 540, 1330, 1000, dim=0.48)
    bg = surf_to_np(s)
    T_ON = VO["s04"] * 0.62
    def frame(t, i, T):
        np_to_surf(bg, s)
        on = t > T_ON
        fl = 1.0
        if on and t - T_ON < 0.5: fl = [0, 1, 0.2, 1, 0.5, 1, 1, 1][int((t - T_ON) * 16) % 8]
        lamp_window(c, lh, on and fl > 0.3)
        f = surf_to_np(s)[:, :, :3]
        if on:
            ang = 180 + 70 * math.sin((t - T_ON) * 1.4)
            f = cv2.add(f, beam_layer(lh["lamp"], ang, inten=fl, glow=fl, spread=7))
            f = cv2.add(f, glow_layer(lh["lamp"], 260, 0.5 * fl))
        f = zoom(f, 1.0 + 0.05 * ease(t / T), 540, 700)
        f = add_fog(f, t, 1.3, speed=18); f = add_rain(f, t, 0.6)
        return finish(f, i)
    return frame

def scene_s05():
    s, c = new_surface()
    sky(c, H, (8, 10, 16), (34, 38, 46))
    lh = lighthouse(c, 540, 4300, 4200, dim=0.45)  # huge: only the top is in frame
    bg = surf_to_np(s)
    gx, gy = lh["gallery"]
    def frame(t, i, T):
        np_to_surf(bg, s)
        lamp_window(c, lh, True)
        wave = 150 + 22 * math.sin(t * 5.0) if t > 0.5 else 10 + 140 * ease(t / 0.5)
        figure(c, gx - 30, gy + 60, 560, coat=(0, 0, 0), view="front", armR=wave, armL=6, hood=False, silhouette=True)
        # railing in front of the figure
        c.set_source_rgb(.07, .08, .1); c.set_line_width(10)
        c.move_to(gx - 400, gy - 180); c.line_to(gx + 400, gy - 180); c.stroke()
        f = surf_to_np(s)[:, :, :3]
        f = cv2.add(f, glow_layer(lh["lamp"], 520, 0.75))
        f = zoom(f, 1.0 + 0.08 * ease(t / T), gx, gy - 250)
        f = add_fog(f, t, 0.9); f = add_rain(f, t, 0.8)
        return finish(f, i)
    return frame

def harbour_path(c, lh_x=250, dim=1.0):
    sky(c, 1000, (10, 13, 20), (36, 42, 52)); sea(c, 1000, H, (20, 28, 38), (6, 9, 14))
    lh = lighthouse(c, lh_x, 1010, 330, dim=0.5)
    rocks(c, lh_x - 160, 1010, 320, 40, seed=12)
    town(c, 760, 1100, 1000, sc=0.4, dim=0.75, windows=0.4)
    # harbour wall receding towards a vanishing point
    vx, vy = 640, 1000
    c.move_to(vx - 30, vy); c.line_to(vx + 40, vy); c.line_to(1400, H); c.line_to(-80, H); c.close_path()
    g = cairo.LinearGradient(0, vy, 0, H); g.add_color_stop_rgb(0, *col((40, 40, 44))); g.add_color_stop_rgb(1, *col((72, 72, 74)))
    c.set_source(g); c.fill()
    c.set_source_rgba(0, 0, 0, 0.4); c.set_line_width(2)
    for k in range(1, 14):
        f = (k / 14) ** 2.2; y = vy + (H - vy) * f
        xl = vx - 30 + (-80 - (vx - 30)) * f; xr = vx + 40 + (1400 - (vx + 40)) * f
        c.move_to(xl, y); c.line_to(xr, y); c.stroke()
    # wet sheen streak
    c.move_to(vx, vy); c.line_to(vx + 10, vy); c.line_to(800, H); c.line_to(600, H); c.close_path()
    c.set_source_rgba(0.6, 0.65, 0.75, 0.07); c.fill()
    # bollards
    for f in (0.25, 0.55):
        y = vy + (H - vy) * f; x = vx - 30 + (-80 - (vx - 30)) * f + 40 + 60 * f
        bw_ = 30 + 90 * f
        rrect(c, x, y - bw_ * 1.2, bw_, bw_ * 1.2, bw_ * .3); shaded(c, (30, 32, 36), x, x + bw_)
    return lh

def scene_s06():
    s, c = new_surface()
    lh = harbour_path(c)
    lamp_window(c, lh, False)
    bg = surf_to_np(s)
    def frame(t, i, T):
        np_to_surf(bg, s)
        p = t / T
        sc = 1.0 + 0.22 * p
        stp = math.sin(t * 7.0)
        bob = abs(math.sin(t * 7.0)) * 6
        foot = 1620 + 140 * p - bob
        figure(c, 470 - 20 * p, foot, 610 * sc, **MIA, eyes="closed", head_down=1.0, step=stp, armR=14, armL=4)
        figure(c, 770 - 10 * p, foot + 20, 400 * sc, **BRO, eyes="open", head_down=0.3, step=-stp, armL=22, armR=6)
        f = surf_to_np(s)[:, :, :3]
        f = add_fog(f, t, 0.6); f = add_rain(f, t, 1.0)
        return finish(f, i)
    return frame

def scene_s07():
    s, c = new_surface()
    sky(c, 1200, (12, 15, 22), (42, 48, 58)); sea(c, 1200, 1560)
    lh = lighthouse(c, 210, 1205, 420, dim=0.5); lamp_window(c, lh, False)
    rocks(c, 40, 1205, 360, 60, seed=3)
    town(c, 420, 1120, 1200, sc=0.75, dim=0.9, windows=0.5)
    wall(c, 1560, H)
    bg = surf_to_np(s)
    def frame(t, i, T):
        f = bg[:, :, :3].copy()
        f = zoom(f, 1.0 + 0.04 * ease(t / T))
        p = ease(t / T)
        f = add_fog(f, t, 0.4 + 1.6 * p, speed=-40)
        f = add_rain(f, t, 0.8)
        return finish(f, i)
    return frame

def scene_s08():
    s, c = new_surface()
    sky(c, 1150, (9, 12, 18), (34, 40, 50)); sea(c, 1150, H)
    lh = lighthouse(c, 240, 1160, 700, dim=0.45)
    rocks(c, 0, 1160, 500, 90, seed=14)
    wall(c, 1480, H, x0=560, x1=W, rows=3)
    bg = surf_to_np(s)
    target = (820, 1400)
    tang = math.degrees(math.atan2(target[1] - lh["lamp"][1], target[0] - lh["lamp"][0]))
    def frame(t, i, T):
        np_to_surf(bg, s)
        lamp_window(c, lh, True)
        stop = VO["s08"] * 0.7
        lit = 0.0
        if t < stop:
            ph = (t / stop) * 2.0  # two sweeps
            ang = tang - 55 + 110 * (0.5 - 0.5 * math.cos(ph * 2 * math.pi)) * 0.5 + (ph % 1) * 0
            ang = tang - 60 + 120 * ((ph % 1))
        else:
            ang = tang; lit = min(1, (t - stop) / 0.15)
        light = 0.55 + 0.9 * lit
        figure(c, 780, 1490, 150, **MIA, eyes="closed", head_down=1, light=light)
        figure(c, 870, 1495, 100, **BRO, light=light)
        f = surf_to_np(s)[:, :, :3]
        f = cv2.add(f, beam_layer(lh["lamp"], ang, spread=5, inten=1.0))
        if lit: f = cv2.add(f, glow_layer(target, 220, 0.5 * lit))
        f = cv2.add(f, glow_layer(lh["lamp"], 200, 0.5))
        f = add_fog(f, t, 1.1); f = add_rain(f, t, 0.8)
        return finish(f, i)
    return frame

def scene_s09():
    s, c = new_surface()
    vgrad(c, 0, H, (16, 20, 28), (8, 10, 14))
    bg = surf_to_np(s)
    def frame(t, i, T):
        np_to_surf(bg, s)
        jx = math.sin(t * 31) * 2.5
        figure(c, 540 + jx, 3550, 3100, **MIA, eyes="closed", head_down=0.6, light=1.15)
        f = surf_to_np(s)[:, :, :3]
        f = cv2.add(f, glow_layer((-80, 300), 900, 0.55))
        f = zoom(f, 1.0 + 0.08 * ease(t / T), 540, 760)
        f = add_rain(f, t, 1.0)
        return finish(f, i)
    return frame

def scene_s10():
    s, c = new_surface()
    sky(c, 1300, (12, 15, 22), (40, 46, 56)); sea(c, 1300, H)
    railing(c, 1600)
    wall(c, 1600, H, rows=2)
    bg = surf_to_np(s)
    def frame(t, i, T):
        np_to_surf(bg, s)
        tug = 30 + 10 * math.sin(t * 9) if t > VO["s10"] * 0.15 else 10
        figure(c, 360, 2050, 1350, **MIA, eyes="closed", head_down=1.0, light=1.1, armR=8)
        figure(c, 790, 2000, 900, **BRO, eyes="up", light=1.1, armL=tug, armR=6)
        f = surf_to_np(s)[:, :, :3]
        f = cv2.add(f, glow_layer((-100, 150), 800, 0.5))
        f = zoom(f, 1.0 + 0.05 * ease(t / T), 700, 1000)
        f = add_fog(f, t, 0.5); f = add_rain(f, t, 1.0)
        return finish(f, i)
    return frame

def s11_base():
    s, c = new_surface()
    sky(c, 1250, (10, 12, 18), (40, 44, 52)); sea(c, 1250, H)
    lh = lighthouse(c, 575, 1255, 760, dim=0.45)
    rocks(c, 300, 1255, 560, 80, seed=21)
    wall(c, 1700, H, rows=2)
    return s, c, lh

def scene_s11():
    s, c, lh = s11_base(); bg = surf_to_np(s)
    gx, gy = lh["gallery"]
    def frame(t, i, T):
        np_to_surf(bg, s)
        lamp_window(c, lh, True)
        figure(c, gx + 40, gy, 60, coat=(0, 0, 0), armR=150 + 20 * math.sin(t * 5), silhouette=True, hood=False)
        raise_ = ease((t - 0.6) / 0.6)
        wave = 10 + 140 * raise_ + (20 * math.sin(t * 6) if raise_ >= 1 else 0)
        figure(c, 270, 2080, 1250, **MIA, view="back", light=0.9)
        figure(c, 850, 2050, 860, **BRO, view="back", armR=wave, light=0.9)
        f = surf_to_np(s)[:, :, :3]
        f = cv2.add(f, glow_layer(lh["lamp"], 420, 0.7))
        f = add_fog(f, t, 0.8); f = add_rain(f, t, 1.0)
        return finish(f, i)
    return frame

def scene_s12():
    s, c, lh = s11_base(); bg = surf_to_np(s)
    def frame(t, i, T):
        np_to_surf(bg, s)
        off = t > 0.45
        lamp_window(c, lh, not off)
        figure(c, 270, 2080, 1250, **MIA, view="back", light=0.9)
        figure(c, 850, 2050, 860, **BRO, view="back", armR=150, light=0.9)
        f = surf_to_np(s)[:, :, :3]
        if not off: f = cv2.add(f, glow_layer(lh["lamp"], 420, 0.7))
        f = add_fog(f, t, 0.8); f = add_rain(f, t, 1.0)
        b = 1.0 if not off else max(0.06, 0.3 - (t - 0.45) * 0.2)
        return finish(f, i, b)
    return frame

def scene_s13():
    s, c = new_surface()
    sky(c, 900, (92, 104, 116), (140, 146, 150))
    sea(c, 900, 1300, (96, 108, 118), (60, 70, 80), glint=0.12)
    lh = lighthouse(c, 640, 1500, 3600, dim=1.0, door_open=True)
    # stone path to door
    vx = 640
    c.move_to(vx - 110, 1500); c.line_to(vx + 110, 1500); c.line_to(900, H); c.line_to(150, H); c.close_path()
    g = cairo.LinearGradient(0, 1500, 0, H); g.add_color_stop_rgb(0, *col((96, 96, 98))); g.add_color_stop_rgb(1, *col((70, 70, 72)))
    c.set_source(g); c.fill()
    # grass/rock either side
    c.move_to(0, 1300); c.line_to(vx - 110, 1500); c.line_to(150, H); c.line_to(0, H); c.close_path(); c.set_source_rgb(*col((52, 60, 54))); c.fill()
    c.move_to(W, 1300); c.line_to(vx + 110, 1500); c.line_to(900, H); c.line_to(W, H); c.close_path(); c.set_source_rgb(*col((48, 56, 52))); c.fill()
    # footprints: a small set and a large set leading to the door
    def prints(xc, size, phase, n=6):
        for k in range(n):
            f = (k / n) ** 1.25
            y = H - 90 - (H - 1560) * f
            sc = (1 - 0.82 * f) * size
            side = (k + phase) % 2
            x = xc + (vx - xc) * f + (side * 2 - 1) * 34 * sc
            c.save(); c.translate(x, y); c.scale(sc, sc * 0.62)
            c.set_source_rgba(0.06, 0.08, 0.1, 0.72)
            c.save(); c.translate(0, -22); c.scale(1, 3.0); c.arc(0, 0, 15, 0, 2 * math.pi); c.restore(); c.fill()  # sole
            c.save(); c.translate(1, 48); c.scale(1, 1.5); c.arc(0, 0, 12, 0, 2 * math.pi); c.restore(); c.fill()   # heel
            c.restore()
    prints(500, 1.3, 0)
    prints(760, 1.9, 1)
    bg = surf_to_np(s)
    def frame(t, i, T):
        f = zoom(bg[:, :, :3].copy(), 1.0 + 0.16 * ease(t / T), 640, 1440)
        f = add_fog(f, t, 0.9, speed=6)
        return finish(f, i)
    return frame

def scene_s14():
    s, c = new_surface()
    vgrad(c, 0, H, (8, 10, 14), (2, 3, 5))
    text_center(c, "PORT SOLACE", 540, 900, 170, (226, 226, 222))
    text_center(c, "RULE #1", 540, 1060, 90, (196, 38, 34))
    text_center(c, "NEVER WAVE BACK AT THE LIGHTHOUSE", 540, 1150, 44, (170, 170, 170))
    bg = surf_to_np(s)
    def frame(t, i, T):
        f = bg[:, :, :3].copy()
        f = add_rain(f, t, 0.7)
        b = min(1, t / 0.4) * min(1, (T - t) / 0.9)
        return finish(f, i, max(b, 0))
    return frame

SCENES = {k: globals()[f"scene_{k}"] for k in DUR}

def render(sid, preview=None):
    T = DUR[sid]; fn = SCENES[sid]()
    if preview is not None:
        for p in preview:
            cv2.imwrite(f"{EP}/prev_{sid}_{int(p*100)}.jpg", fn(T * p, 0, T), [cv2.IMWRITE_JPEG_QUALITY, 85])
        return
    n = int(round(T * FPS)); tmp = f"{EP}/clip_{sid}.tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(np.ascontiguousarray(fn(i / FPS, i, T)).tobytes())
    p.stdin.close()
    if p.wait() == 0: os.rename(tmp, f"{EP}/clip_{sid}.mp4")
    print(sid, n, "frames", flush=True)

if __name__ == "__main__":
    mode = sys.argv[1]
    ids = sys.argv[2:] or list(DUR)
    for sid in ids:
        if mode == "preview": render(sid, preview=[0.2, 0.9])
        else: render(sid)
