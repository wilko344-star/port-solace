"""Looks for the crime serial (synthwave noir) and After Dark (dark teal horror), matching Josh's existing videos."""
import math, numpy as np, cv2, cairocffi as cairo
from kit import *

# ---------- boxed captions (one or two lines per scene, not word-by-word) ----------
def wrap(c, text, size, maxw):
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if c.text_extents(t)[2] > maxw and cur: lines.append(cur); cur = w
        else: cur = t
    if cur: lines.append(cur)
    return lines

def caption_box(c, text, y, bar=(236, 72, 153), alpha=1.0, size=50):
    if not text: return
    lines = wrap(c, text, size, 860)
    lh = size * 1.28
    widths = [c.text_extents(l)[2] for l in lines]
    bw = max(widths) + 80; bh = lh * len(lines) + 44
    x0 = 540 - bw / 2; y0 = y - bh / 2
    rrect(c, x0, y0, bw, bh, 18); c.set_source_rgba(0.07, 0.05, 0.13, 0.88 * alpha); c.fill()
    c.rectangle(x0, y0 + 10, 9, bh - 20); c.set_source_rgba(*col(bar), alpha); c.fill()
    for k, l in enumerate(lines):
        xb, yb, tw, th, xa, ya = c.text_extents(l)
        c.move_to(540 - tw / 2 - xb + 6, y0 + 22 + lh * (k + 0.78)); c.set_source_rgba(1, 1, 1, alpha); c.show_text(l)

# ---------- synthwave ----------
PINK = (236, 72, 153); TEAL = (45, 226, 214); PURP = (44, 20, 78); NAVY = (14, 10, 34); SUN1 = (255, 170, 60); SUN2 = (240, 60, 130)

def synth_sky(c, y1=1100):
    vgrad(c, 0, y1, (12, 8, 32), (88, 30, 110))
    rng = np.random.default_rng(3)
    for k in range(90):
        c.new_path(); c.arc(rng.uniform(0, W), rng.uniform(0, y1 * 0.7), rng.uniform(1, 2.6), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, rng.uniform(.2, .7)); c.fill()

def skyline(c, base, h=200, dim=1.0, seed=2, lit=True):
    rng = np.random.default_rng(seed); x = -20
    while x < W + 20:
        w = rng.uniform(50, 120); hh = rng.uniform(0.3, 1.0) * h
        c.rectangle(x, base - hh, w, hh); c.set_source_rgb(*col((26, 12, 46), dim)); c.fill()
        if lit:
            for k in range(int(hh / 30)):
                if rng.random() < 0.25:
                    c.rectangle(x + rng.uniform(6, w - 14), base - hh + 12 + k * 30, 8, 10); c.set_source_rgb(*col((255, 210, 110), dim)); c.fill()
        x += w + rng.uniform(2, 14)

def neon_sea(c, y0, y1):
    vgrad(c, y0, y1, (36, 14, 60), (10, 6, 24))
    for k in range(14):
        y = y0 + (y1 - y0) * (k / 14) ** 1.7
        c.set_source_rgba(*col(TEAL), 0.35 - k * 0.02); c.set_line_width(2 + k * 0.3)
        c.move_to(0, y); c.line_to(W, y); c.stroke()

def sun(c, cx, cy, r):
    g = cairo.LinearGradient(0, cy - r, 0, cy + r); g.add_color_stop_rgb(0, *col(SUN1)); g.add_color_stop_rgb(1, *col(SUN2))
    c.new_path(); c.arc(cx, cy, r, math.pi, 2 * math.pi); c.close_path(); c.set_source(g); c.fill()
    for k in range(5):
        c.rectangle(cx - r, cy - r * 0.08 - k * r * 0.15, 2 * r, r * 0.03 + k * 0.006 * r); c.set_source_rgb(*col((70, 24, 90))); c.fill()

def palm(c, x, y, h, flip=1):
    c.set_source_rgb(*col((10, 6, 20))); c.set_line_width(h * 0.05)
    c.move_to(x, y); c.curve_to(x + flip * h * 0.05, y - h * 0.5, x + flip * h * 0.15, y - h * 0.8, x + flip * h * 0.1, y - h); c.stroke()
    tx, ty = x + flip * h * 0.1, y - h
    for a in (-2.6, -2.1, -1.6, -1.1, -0.6, -0.2, -2.95):
        c.move_to(tx, ty); c.curve_to(tx + math.cos(a) * h * 0.25, ty + math.sin(a) * h * 0.25 - h * 0.05, tx + math.cos(a) * h * 0.4, ty + math.sin(a) * h * 0.2,
                                     tx + math.cos(a) * h * 0.5, ty + math.sin(a) * h * 0.1 + h * 0.12)
        c.set_line_width(h * 0.035); c.stroke()

def title_card(c, top, mid, title, mid_col=TEAL, top_col=(255, 214, 232), title_col=(255, 255, 255), red=False):
    synth_sky(c, 1100); sun(c, 540, 1100, 300)
    skyline(c, 1100, 160, lit=True)
    palm(c, 60, 1180, 520, 1); palm(c, 1010, 1180, 480, -1); palm(c, 150, 1190, 330, 1)
    neon_sea(c, 1100, H)
    c.select_font_face("Anton");
    text_center(c, top, 540, 520 if not red else 470, 150 if not red else 56, top_col)
    text_center(c, mid, 540, 600 if not red else 600, 46 if not red else 150, mid_col)
    text_center(c, title, 540, 720, 110, title_col)

def silhouette(c, x, y, s, kind="nova", rim=TEAL, fill=(12, 8, 26)):
    """Head-and-shoulders silhouette with a neon rim. y = bottom of shoulders."""
    c.new_path()
    c.move_to(x - 0.95 * s, y); c.curve_to(x - 0.9 * s, y - 0.55 * s, x - 0.55 * s, y - 0.7 * s, x - 0.25 * s, y - 0.75 * s)
    c.line_to(x - 0.22 * s, y - 0.95 * s); c.line_to(x + 0.22 * s, y - 0.95 * s); c.line_to(x + 0.25 * s, y - 0.75 * s)
    c.curve_to(x + 0.55 * s, y - 0.7 * s, x + 0.9 * s, y - 0.55 * s, x + 0.95 * s, y); c.close_path()
    c.set_source_rgb(*col(fill)); c.fill_preserve(); c.set_source_rgb(*col(rim)); c.set_line_width(max(2, s * 0.02)); c.stroke()
    c.new_path(); c.save(); c.translate(x, y - 1.3 * s); c.scale(0.85, 1); c.arc(0, 0, 0.42 * s, 0, 2 * math.pi); c.restore()
    c.set_source_rgb(*col(fill)); c.fill_preserve(); c.set_source_rgb(*col(rim)); c.stroke()
    if kind == "nova":
        c.new_path(); c.save(); c.translate(x + 0.32 * s, y - 1.25 * s); c.rotate(0.5); c.scale(0.4, 1); c.arc(0, 0, 0.35 * s, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(*col(fill)); c.fill_preserve(); c.set_source_rgb(*col(rim)); c.stroke()
    elif kind == "dex":
        c.move_to(x - 0.08 * s, y - 0.75 * s); c.line_to(x, y - 0.2 * s); c.line_to(x + 0.08 * s, y - 0.75 * s); c.close_path(); c.set_source_rgb(*col(PINK)); c.fill()
        c.move_to(x - 0.25 * s, y - 0.75 * s); c.line_to(x, y - 0.45 * s); c.line_to(x + 0.25 * s, y - 0.75 * s); c.set_source_rgb(1, 1, 1); c.set_line_width(s * 0.03); c.stroke()

def car_back(c, x, y, s, plate="NR 0214", glow=1.0):
    c.move_to(x - 0.6 * s, y); c.line_to(x - 0.55 * s, y - 0.32 * s); c.line_to(x - 0.35 * s, y - 0.55 * s); c.line_to(x + 0.35 * s, y - 0.55 * s); c.line_to(x + 0.55 * s, y - 0.32 * s); c.line_to(x + 0.6 * s, y); c.close_path()
    c.set_source_rgb(*col((14, 8, 24))); c.fill_preserve(); c.set_source_rgba(*col(PINK), 0.6); c.set_line_width(3); c.stroke()
    for sg in (-1, 1):
        rrect(c, x + sg * 0.42 * s - 0.1 * s, y - 0.26 * s, 0.2 * s, 0.06 * s, 0.03 * s); c.set_source_rgba(1, 0.2, 0.3, glow); c.fill()
    c.rectangle(x - 0.11 * s, y - 0.18 * s, 0.22 * s, 0.07 * s); c.set_source_rgb(*col((40, 30, 50))); c.fill()
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(0.045 * s)
    xb, yb, tw, th, xa, ya = c.text_extents(plate); c.move_to(x - tw / 2 - xb, y - 0.125 * s); c.set_source_rgb(.85, .85, .9); c.show_text(plate)

def road(c, horizon=1050):
    synth_sky(c, horizon); skyline(c, horizon, 140)
    vgrad(c, horizon, H, (24, 10, 40), (8, 4, 16))
    vx = 540
    c.set_source_rgba(*col(TEAL), 0.8); c.set_line_width(4)
    for sg in (-1, 1): c.move_to(vx + sg * 20, horizon); c.line_to(vx + sg * 900, H); c.stroke()
    for k in range(10):
        f = (k / 10) ** 2; y = horizon + (H - horizon) * f
        c.rectangle(vx - 4 - 6 * f, y, 8 + 12 * f, 20 + 60 * f); c.set_source_rgba(1, 1, 1, 0.8); c.fill()
    for k in range(6):
        f = (k / 6) ** 1.8; y = horizon + (H - horizon) * f
        for sg in (-1, 1):
            c.new_path(); c.arc(vx + sg * (60 + 820 * f), y - 40 - 200 * f, 4 + 6 * f, 0, 2 * math.pi); c.set_source_rgb(*col((255, 220, 140))); c.fill()

def phone(c, x, y, s, time_, day, notes_, rot=-0.08, glow=TEAL):
    c.save(); c.translate(x, y); c.rotate(rot)
    rrect(c, -0.5 * s, -1.0 * s, s, 2.0 * s, 0.12 * s); c.set_source_rgb(*col((12, 30, 36))); c.fill_preserve(); c.set_source_rgba(*col(glow), 0.9); c.set_line_width(6); c.stroke()
    text_center(c, time_, 0, -0.62 * s, 0.26 * s, (220, 240, 240))
    c.select_font_face("Inter"); c.set_font_size(0.05 * s); xb, yb, tw, th, xa, ya = c.text_extents(day); c.move_to(-tw / 2, -0.52 * s); c.set_source_rgb(.7, .8, .8); c.show_text(day)
    yy_ = -0.4 * s
    for head, body in notes_:
        lines = body.split("\n"); hh = 0.07 * s + 0.06 * s * len(lines) + 0.04 * s
        rrect(c, -0.42 * s, yy_, 0.84 * s, hh, 0.04 * s); c.set_source_rgba(1, 1, 1, 0.1); c.fill()
        c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(0.04 * s); c.move_to(-0.38 * s, yy_ + 0.06 * s); c.set_source_rgb(*col(glow)); c.show_text(head)
        c.select_font_face("Inter"); c.set_font_size(0.048 * s)
        for k, l in enumerate(lines): c.move_to(-0.38 * s, yy_ + 0.12 * s + k * 0.06 * s); c.set_source_rgb(.92, .95, .95); c.show_text(l)
        yy_ += hh + 0.03 * s
    c.restore()

def lamp_room(c, lamp_x=540):
    vgrad(c, 0, H, (20, 12, 36), (8, 4, 16))
    c.move_to(lamp_x - 40, 260); c.line_to(lamp_x + 40, 260); c.line_to(lamp_x + 420, 1500); c.line_to(lamp_x - 420, 1500); c.close_path()
    g = cairo.LinearGradient(0, 260, 0, 1500); g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.35); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0.03); c.set_source(g); c.fill()
    c.set_source_rgb(.08, .06, .1); c.set_line_width(4); c.move_to(lamp_x, 0); c.line_to(lamp_x, 200); c.stroke()
    c.new_path(); c.arc(lamp_x, 260, 80, math.pi, 2 * math.pi); c.close_path(); c.set_source_rgb(*col((30, 24, 40))); c.fill()
    c.new_path(); c.arc(lamp_x, 262, 30, 0, math.pi); c.set_source_rgb(1, .9, .6); c.fill()

def end_card_synth(c, next_n, next_title):
    vgrad(c, 0, H, (12, 8, 30), (30, 10, 50))
    sun(c, 540, 1150, 260); skyline(c, 1150, 120, dim=0.6); neon_sea(c, 1150, H)
    c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, 0.45); c.fill()
    text_center(c, "TO BE CONTINUED", 540, 880, 120, (255, 214, 232))
    text_center(c, f"NEXT: EPISODE {next_n}", 540, 980, 44, TEAL)
    text_center(c, next_title, 540, 1090, 110, (255, 255, 255))
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(34)
    t = "Subscribe so you don't miss it"; xb, yb, tw, th, xa, ya = c.text_extents(t); c.move_to(540 - tw / 2, 1160); c.set_source_rgb(.85, .85, .9); c.show_text(t)

def synth_finish(f, t, i, rain=0.5):
    f = add_rain(f, t, rain, slant=0.12)
    return f

# ---------- After Dark ----------
def ad_title(c, title):
    vgrad(c, 0, H, (10, 8, 18), (24, 18, 38))
    c.new_path(); c.arc(540, 1150, 260, math.pi, 2 * math.pi); c.close_path()
    g = cairo.LinearGradient(0, 890, 0, 1150); g.add_color_stop_rgb(0, *col((210, 190, 120))); g.add_color_stop_rgb(1, *col((140, 80, 60))); c.set_source(g); c.fill()
    skyline(c, 1150, 110, dim=0.5, lit=True)
    palm(c, 40, 1200, 460, 1); palm(c, 1040, 1200, 420, -1)
    vgrad(c, 1150, H, (18, 14, 26), (6, 6, 10))
    for k in range(6): c.set_source_rgba(0.2, 0.9, 0.8, 0.25 - k * 0.03); c.set_line_width(3); c.move_to(100 + k * 30, 1180 + k * 40); c.line_to(980 - k * 30, 1180 + k * 40); c.stroke()
    text_center(c, "PORT SOLACE", 540, 560, 44, (230, 230, 230))
    text_center(c, "AFTER DARK", 540, 720, 170, (205, 30, 46))
    text_center(c, title, 540, 860, 96, (240, 240, 240))

def ad_end(c):
    vgrad(c, 0, H, (8, 6, 14), (18, 14, 26))
    c.new_path(); c.arc(540, 1150, 220, math.pi, 2 * math.pi); c.close_path(); c.set_source_rgba(0.5, 0.35, 0.3, 0.6); c.fill()
    skyline(c, 1150, 100, dim=0.4)
    text_center(c, "SLEEP WELL,", 540, 860, 120, (240, 240, 240))
    text_center(c, "PORT SOLACE", 540, 990, 130, (205, 30, 46))
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(36)
    for k, t in enumerate(["Another story next week", "Subscribe if you dare"]):
        xb, yb, tw, th, xa, ya = c.text_extents(t); c.move_to(540 - tw / 2, 1080 + k * 50); c.set_source_rgb(.8, .8, .8); c.show_text(t)

AD_FOG = None
def ad_grade(f, t, i, fog=0.6):
    """Dark teal grade + fog + heavy grain."""
    f = cv2.addWeighted(f, 1.0, FOG[:, (int(t * 8 * FPS / 3) % W):(int(t * 8 * FPS / 3) % W) + W], 0.22 * fog, 0)
    return f
