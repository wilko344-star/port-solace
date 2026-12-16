import sys, json; sys.path.insert(0, "/home/claude/ep")
from style2 import *

EPN = "s23"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = {
 "01": "Port Solace harbour. 2am.",
 "02": "A ship came in with no lights, no name, and no manifest.",
 "03": "Nova and Dex watched from the car. Third one this week.",
 "04": "Then someone tapped on the window.",
 "05": "The Harbour Master. Thirty years on the docks. And shaking.",
 "06": "He was on the payroll too. 30k a quarter, to look the other way.",
 "07": "“I want out,” he whispered. “I've seen what's in the containers.”",
 "08": "“Meet me at the old lighthouse. Tomorrow. Midnight. I'll bring the logbook.”",
 "09": "Then he walked back into the fog.",
 "10": "Dex let out a long breath. “We've got a witness.”",
 "11": "Out on the black water, a torch flashed on the ship. Three times.",
 "12": "And on the dock, the Harbour Master's lamp went out.",
}
DUR = {f"{EPN}_00": 3.4}
for k in sorted(CAPT): DUR[f"{EPN}_{k}"] = VO[f"{EPN}_{k}"] + (0.9 if k in ("04", "12") else 0.45)
DUR[f"{EPN}_99"] = 4.0

def caravan(c, x, y, s, lit=True):
    rrect(c, x - s, y - 0.8 * s, 2 * s, 0.8 * s, 0.2 * s); c.set_source_rgb(*col((16, 10, 28))); c.fill_preserve(); c.set_source_rgb(*col(TEAL)); c.set_line_width(4); c.stroke()
    for k in range(2):
        rrect(c, x - 0.7 * s + k * 0.8 * s, y - 0.62 * s, 0.45 * s, 0.25 * s, 0.05 * s); c.set_source_rgb(*col((255, 200, 110) if lit else (30, 30, 50))); c.fill()
    c.rectangle(x + 0.55 * s, y - 0.65 * s, 0.25 * s, 0.6 * s); c.set_source_rgb(*col((30, 18, 50))); c.fill_preserve(); c.set_source_rgba(*col(PINK), .8); c.set_line_width(3); c.stroke()
    for sg in (-0.5, 0.2): c.new_path(); c.arc(x + sg * s, y, 0.14 * s, 0, 2 * math.pi); c.set_source_rgb(.05, .03, .08); c.fill()

def sea_night(c):
    synth_sky(c, 1200); c.new_path(); c.arc(820, 380, 70, 0, 2 * math.pi); c.set_source_rgb(*col((250, 236, 220))); c.fill()
    neon_sea(c, 1200, 1500); vgrad(c, 1500, H, (30, 20, 30), (12, 8, 16))

def postcard(c, x, y, w, ang=0.0, side="back", text_alpha=1.0):
    h = w * 0.66
    c.save(); c.translate(x, y); c.rotate(ang)
    c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(*col((236, 226, 200))); c.fill()
    if side == "front":
        c.rectangle(-w / 2 + 20, -h / 2 + 20, w - 40, h - 40); c.set_source_rgb(*col((30, 18, 46))); c.fill()
        c.save(); c.rectangle(-w / 2 + 20, -h / 2 + 20, w - 40, h - 40); c.clip()
        vgrad(c, -h / 2, h / 2 - 60, (20, 12, 40), (60, 26, 80), -w / 2, w / 2)
        caravan(c, -w * 0.18, h * 0.22, w * 0.17)
        car_back(c, w * 0.18, h * 0.36, w * 0.34)
        c.restore()
    else:
        c.set_source_rgba(0.3, 0.25, 0.2, .4); c.set_line_width(2); c.move_to(0, -h / 2 + 30); c.line_to(0, h / 2 - 30); c.stroke()
        for k in range(4): c.move_to(30, -h * 0.1 + k * 60); c.line_to(w / 2 - 30, -h * 0.1 + k * 60); c.stroke()
        c.rectangle(w / 2 - 130, -h / 2 + 25, 100, 120); c.set_source_rgba(0.4, 0.3, 0.25, .5); c.set_line_width(3); c.stroke()
        c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(w * 0.05)
        for k, l in enumerate(["You still have", "something of mine."]):
            c.move_to(-w / 2 + 40, -h * 0.05 + k * w * 0.07); c.set_source_rgba(0.12, 0.08, 0.2, text_alpha); c.show_text(l)
    c.restore()

def radio(c, x, y, s):
    rrect(c, x - s, y - 0.6 * s, 2 * s, 0.6 * s, 0.06 * s); c.set_source_rgb(*col((60, 36, 30))); c.fill()
    c.rectangle(x - 0.85 * s, y - 0.5 * s, 1.0 * s, 0.4 * s); c.set_source_rgb(*col((30, 20, 20))); c.fill()
    for k in range(2): c.new_path(); c.arc(x + 0.4 * s + k * 0.35 * s, y - 0.3 * s, 0.12 * s, 0, 2 * math.pi); c.set_source_rgb(*col((200, 170, 120))); c.fill()

def page(c, x, y, w, circle=0.0):
    h = w * 1.25
    c.save(); c.translate(x, y); c.rotate(-0.05)
    c.move_to(-w / 2, -h / 2); c.line_to(w / 2, -h / 2)
    for k in range(12): c.line_to(w / 2 - (k % 2) * 20, -h / 2 + (k + 1) * h / 12)
    c.line_to(-w / 2, h / 2); c.close_path(); c.set_source_rgb(*col((232, 214, 170))); c.fill()
    c.set_source_rgba(0.5, 0.6, 0.8, .4); c.set_line_width(2)
    for k in range(1, 9): c.move_to(-w / 2 + 20, -h / 2 + 90 + k * 70); c.line_to(w / 2 - 30, -h / 2 + 90 + k * 70); c.stroke()
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(w * 0.075)
    c.move_to(-w * 0.32, -h / 2 + 80); c.set_source_rgb(.2, .16, .14); c.show_text("PAYROLL — Q4")
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(w * 0.06)
    for k, (n, v) in enumerate([("??????", "50k"), ("??????", "30k"), ("??????", "12k")]):
        c.move_to(-w / 2 + 40, -h / 2 + 210 + k * 140); c.set_source_rgba(.2, .16, .14, .25); c.show_text(n)
        c.move_to(w / 2 - 140, -h / 2 + 210 + k * 140); c.show_text(v)
    if circle > 0:
        c.new_path(); c.save(); c.translate(w * 0.15, -h / 2 + 62); c.scale(1.9, 0.7); c.arc(0, 0, 70, 0, 2 * math.pi * circle); c.restore()
        c.set_source_rgb(*col(PINK)); c.set_line_width(6); c.stroke()
    c.restore()

def mk(bg, dyn=None, z=(1.0, 1.06, 540, 960), rain=0.5, key=None, cy=1160):
    s, c = new_surface(); bg(c); base = surf_to_np(s)
    def frame(t, i, T):
        if dyn:
            np_to_surf(base, s); dyn(c, t, T); f = surf_to_np(s)[:, :, :3]
        else: f = base[:, :, :3].copy()
        f = zoom(f, z[0] + (z[1] - z[0]) * ease(t / T), z[2], z[3])
        f = add_rain(f, t, rain, slant=0.12)
        if key:
            np_to_surf(np.dstack([f, np.zeros(f.shape[:2], np.uint8)]), s)
            caption_box(c, CAPT[key], cy, alpha=min(1, t / 0.25))
            f = surf_to_np(s)[:, :, :3]
        return finish(f, i, min(1, t / 0.2) if key is None else 1.0)
    return frame

DUR["s23_12"] += 1.0


def courthouse(c, cx=540, base=1350, s=1.0, lit=True):
    w = 820 * s
    c.move_to(cx - w / 2 - 30, base - 640 * s); c.line_to(cx, base - 860 * s); c.line_to(cx + w / 2 + 30, base - 640 * s); c.close_path()
    c.set_source_rgb(*col((22, 14, 40))); c.fill_preserve(); c.set_source_rgb(*col(TEAL)); c.set_line_width(4); c.stroke()
    c.rectangle(cx - w / 2, base - 640 * s, w, 640 * s); c.set_source_rgb(*col((18, 10, 32))); c.fill()
    for k in range(6):
        x = cx - w / 2 + 50 * s + k * (w - 100 * s) / 5
        c.rectangle(x - 26 * s, base - 600 * s, 52 * s, 560 * s); c.set_source_rgb(*col((40, 28, 66))); c.fill_preserve(); c.set_source_rgba(*col(TEAL), .6); c.set_line_width(2); c.stroke()
    text_center(c, "CROWN COURT", cx, base - 690 * s, 44 * s, (255, 214, 232))
    for k in range(5):
        c.rectangle(cx - w / 2 - 40 - k * 30, base + k * 34, w + 80 + k * 60, 34); c.set_source_rgb(*col((30 + k * 4, 20, 44))); c.fill()

def crowd(c, y, n=14, seed=3, dim=1.0):
    r = np.random.RandomState(seed)
    for k in range(n):
        x = 40 + k * (1000 / (n - 1)) + r.uniform(-20, 20); s = r.uniform(110, 150)
        silhouette(c, x, y + r.uniform(0, 40), s, "x", rim=tuple(int(v * dim) for v in (90, 60, 140)), fill=(8, 6, 16))

def holloway(c, x, y, s, rim=PINK, smile=0.0, look=0.0, eyes=0.0):
    silhouette(c, x, y, s, "x", rim=rim)
    # red tie + lapels
    c.move_to(x - 0.07 * s, y - 0.75 * s); c.line_to(x, y - 0.15 * s); c.line_to(x + 0.07 * s, y - 0.75 * s); c.close_path(); c.set_source_rgb(*col((220, 30, 50))); c.fill()
    c.move_to(x - 0.3 * s, y - 0.74 * s); c.line_to(x - 0.05 * s, y - 0.35 * s); c.move_to(x + 0.3 * s, y - 0.74 * s); c.line_to(x + 0.05 * s, y - 0.35 * s); c.set_source_rgb(1, 1, 1); c.set_line_width(s * .025); c.stroke()
    # slicked hair
    c.new_path(); c.save(); c.translate(x, y - 1.55 * s); c.scale(0.85, 0.45); c.arc(0, 0, 0.42 * s, math.pi, 2 * math.pi); c.restore(); c.set_source_rgb(*col((60, 60, 70))); c.fill()
    if eyes > 0:
        for sg in (-1, 1):
            c.new_path(); c.arc(x + sg * 0.14 * s + look * 0.05 * s, y - 1.35 * s, 0.035 * s, 0, 2 * math.pi); c.set_source_rgba(1, .9, .95, eyes); c.fill()
    if smile > 0:
        c.new_path(); c.arc(x + look * 0.04 * s, y - 1.18 * s, 0.13 * s, 0.25 * math.pi, 0.75 * math.pi); c.set_source_rgba(1, 1, 1, smile); c.set_line_width(s * 0.02); c.stroke()

def judge(c, x, y, s):
    # wig curls
    for k in range(7):
        a = math.pi * (0.9 + k * 0.2 / 1.2 * 1.2) ; 
    for sg in (-1, 1):
        for k in range(4):
            c.new_path(); c.arc(x + sg * 0.42 * s, y - 1.45 * s + k * 0.17 * s, 0.1 * s, 0, 2 * math.pi); c.set_source_rgb(*col((225, 220, 210))); c.fill()
    silhouette(c, x, y, s, "x", rim=(225, 220, 210), fill=(20, 10, 14))
    c.new_path(); c.save(); c.translate(x, y - 1.55 * s); c.scale(1, 0.5); c.arc(0, 0, 0.42 * s, math.pi, 2 * math.pi); c.restore(); c.set_source_rgb(*col((225, 220, 210))); c.fill()
    c.move_to(x - 0.12 * s, y - 0.75 * s); c.line_to(x + 0.12 * s, y - 0.75 * s); c.line_to(x + 0.06 * s, y - 0.55 * s); c.line_to(x - 0.06 * s, y - 0.55 * s); c.close_path(); c.set_source_rgb(1, 1, 1); c.fill()

def bench(c, y=1250):
    vgrad(c, 0, H, (34, 16, 24), (12, 6, 10))
    for k in range(9): c.rectangle(k * 130, 0, 8, y); c.set_source_rgba(1, .8, .6, .05); c.fill()
    c.new_path(); c.arc(540, 330, 120, 0, 2 * math.pi); c.set_source_rgba(*col((200, 160, 80)), .5); c.set_line_width(8); c.stroke()
    c.new_path(); c.arc(540, 330, 70, 0, 2 * math.pi); c.set_source_rgba(*col((200, 160, 80)), .25); c.fill()

def bench_front(c, y=1250):
    c.rectangle(60, y, 960, H - y); c.set_source_rgb(*col((60, 30, 22))); c.fill_preserve(); c.set_source_rgb(*col((200, 160, 80))); c.set_line_width(5); c.stroke()
    for k in range(3): c.rectangle(110 + k * 310, y + 60, 240, 400); c.set_source_rgba(0, 0, 0, .25); c.fill()

def gavel(c, x, y, s, ang):
    c.save(); c.translate(x, y); c.rotate(ang)
    c.rectangle(-0.04 * s, -0.9 * s, 0.08 * s, 0.9 * s); c.set_source_rgb(*col((120, 70, 40))); c.fill()
    rrect(c, -0.3 * s, -1.05 * s, 0.6 * s, 0.24 * s, 0.05 * s); c.set_source_rgb(*col((150, 90, 50))); c.fill_preserve(); c.set_source_rgb(*col((60, 30, 20))); c.set_line_width(4); c.stroke()
    c.restore()

def stamp(c, text, cx, cy, size, a, rot=-0.12, color=(230, 40, 60)):
    if a <= 0: return
    c.save(); c.translate(cx, cy); c.rotate(rot); sc = 1 + 1.5 * (1 - min(1, a)); c.scale(sc, sc)
    c.select_font_face("Anton", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    xb, yb, tw, th, xa, ya = c.text_extents(text)
    rrect(c, -tw / 2 - 30, -th / 2 - 30, tw + 60, th + 60, 14); c.set_source_rgba(*col(color), min(1, a)); c.set_line_width(10); c.stroke()
    c.move_to(-tw / 2 - xb, th / 2 - (th + yb)); c.set_source_rgba(*col(color), min(1, a)); c.show_text(text)
    c.restore()

def payroll(c, x, y, w, circle=0.0):
    h = w * 1.25
    c.save(); c.translate(x, y); c.rotate(-0.05)
    c.move_to(-w / 2, -h / 2); c.line_to(w / 2, -h / 2)
    for k in range(12): c.line_to(w / 2 - (k % 2) * 20, -h / 2 + (k + 1) * h / 12)
    c.line_to(-w / 2, h / 2); c.close_path(); c.set_source_rgb(*col((232, 214, 170))); c.fill()
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(w * 0.075)
    c.move_to(-w * 0.32, -h / 2 + 80); c.set_source_rgb(.2, .16, .14); c.show_text("PAYROLL — Q4")
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(w * 0.065)
    rows = [("J. Okafor", "50k", .95), ("??????", "30k", .25), ("??????", "12k", .25)]
    for k, (n, v, al) in enumerate(rows):
        c.move_to(-w / 2 + 40, -h / 2 + 220 + k * 140); c.set_source_rgba(.2, .16, .14, al); c.show_text(n)
        c.move_to(w / 2 - 140, -h / 2 + 220 + k * 140); c.show_text(v)
    if circle > 0:
        c.new_path(); c.save(); c.translate(-w / 2 + 40 + w * 0.2, -h / 2 + 200); c.scale(2.2, 0.7); c.arc(0, 0, 70, 0, 2 * math.pi * min(1, circle)); c.restore()
        c.set_source_rgb(*col(PINK)); c.set_line_width(6); c.stroke()
    c.restore()

def evidence_box(c, x, y, s, lid):
    c.rectangle(x - s, y - 0.8 * s, 2 * s, 0.8 * s); c.set_source_rgb(*col((150, 120, 80))); c.fill_preserve(); c.set_source_rgb(*col((70, 50, 30))); c.set_line_width(5); c.stroke()
    text_center(c, "EVIDENCE · R v HOLLOWAY", x, y - 0.35 * s, 0.11 * s, (60, 30, 20))
    c.save(); c.translate(x - s, y - 0.8 * s); c.rotate(-lid)
    c.rectangle(0, -0.12 * s, 2.05 * s, 0.12 * s); c.set_source_rgb(*col((170, 140, 95))); c.fill(); c.restore()

def harbour_bg(c, fogy=1100):
    vgrad(c, 0, fogy, (10, 8, 26), (34, 20, 54))
    c.new_path(); c.arc(860, 300, 60, 0, 2 * math.pi); c.set_source_rgba(1, .95, .9, .8); c.fill()
    neon_sea(c, fogy, H)

def ship(c, x, y, s, lit=False, flash=0.0):
    c.move_to(x - s, y - 0.25 * s); c.line_to(x + 1.1 * s, y - 0.25 * s); c.line_to(x + 0.9 * s, y + 0.1 * s); c.line_to(x - 0.85 * s, y + 0.1 * s); c.close_path()
    c.set_source_rgb(*col((6, 4, 12))); c.fill_preserve(); c.set_source_rgba(*col(TEAL), .5); c.set_line_width(3); c.stroke()
    cols = [(180, 60, 50), (40, 90, 140), (60, 120, 70), (150, 110, 40)]
    for k in range(8):
        c.rectangle(x - 0.75 * s + (k % 4) * 0.32 * s, y - 0.45 * s - (k // 4) * 0.17 * s, 0.3 * s, 0.16 * s); c.set_source_rgb(*col(tuple(int(v * .35) for v in cols[k % 4]))); c.fill()
    c.rectangle(x + 0.6 * s, y - 0.85 * s, 0.3 * s, 0.6 * s); c.set_source_rgb(*col((8, 6, 14))); c.fill()
    if flash > 0:
        c.new_path(); c.arc(x + 0.75 * s, y - 0.9 * s, 0.06 * s, 0, 2 * math.pi); c.set_source_rgba(1, 1, .85, flash); c.fill()
        c.new_path(); c.arc(x + 0.75 * s, y - 0.9 * s, 0.25 * s, 0, 2 * math.pi); c.set_source_rgba(1, 1, .7, .25 * flash); c.fill()

def dock(c, y=1350):
    c.rectangle(0, y, W, H - y); c.set_source_rgb(*col((22, 16, 24))); c.fill()
    for k in range(6): c.rectangle(k * 200 + 20, y, 30, H - y); c.set_source_rgba(0, 0, 0, .3); c.fill()
    for k in range(3):
        x = 120 + k * 340
        c.rectangle(x, y - 40, 40, 40); c.set_source_rgb(*col((50, 40, 40))); c.fill()

def harbour_master(c, x, y, s, rim=(120, 200, 255), lamp=1.0, shake=0.0):
    x += shake * math.sin(time_hack[0] * 60) * 4
    silhouette(c, x, y, s, "x", rim=rim)
    # peaked cap
    c.new_path(); c.save(); c.translate(x, y - 1.6 * s); c.scale(1, 0.45); c.arc(0, 0, 0.4 * s, math.pi, 2 * math.pi); c.restore(); c.set_source_rgb(*col((20, 24, 50))); c.fill_preserve(); c.set_source_rgb(*col(rim)); c.set_line_width(3); c.stroke()
    c.rectangle(x - 0.45 * s, y - 1.62 * s, 0.9 * s, 0.07 * s); c.set_source_rgb(*col((200, 170, 80))); c.fill()
    # beard
    c.new_path(); c.arc(x, y - 1.15 * s, 0.27 * s, 0.1 * math.pi, 0.9 * math.pi); c.close_path(); c.set_source_rgb(*col((200, 200, 210))); c.fill()
    c.new_path()
    for sg in (-1, 1): c.arc(x + sg * 0.13 * s, y - 1.38 * s, 0.03 * s, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
    if lamp > 0:
        lx, ly = x + 0.85 * s, y - 0.45 * s
        c.move_to(lx, ly - 0.25 * s); c.line_to(lx, ly - 0.1 * s); c.set_source_rgb(.6, .6, .6); c.set_line_width(4); c.stroke()
        rrect(c, lx - 0.1 * s, ly - 0.1 * s, 0.2 * s, 0.25 * s, 0.03 * s); c.set_source_rgba(1, .8, .4, lamp); c.fill()
        c.new_path(); c.arc(lx, ly + 0.02 * s, 0.4 * s, 0, 2 * math.pi); c.set_source_rgba(1, .7, .3, .18 * lamp); c.fill()
time_hack = [0.0]

def car_window(c):
    vgrad(c, 0, H, (8, 6, 16), (4, 2, 8))
    rrect(c, 120, 300, 840, 1100, 60); c.set_source_rgb(*col((24, 18, 44))); c.fill()
    c.save(); rrect(c, 120, 300, 840, 1100, 60); c.clip(); harbour_bg(c, 1000); c.restore()
    c.set_source_rgb(*col((8, 6, 16))); c.set_line_width(40); rrect(c, 120, 300, 840, 1100, 60); c.stroke()

def fog_band(c, t, y, a=0.35):
    for k in range(5):
        xo = (t * 40 + k * 260) % 1400 - 300
        c.new_path(); c.save(); c.translate(xo, y + k * 40); c.scale(3, 1); c.arc(0, 0, 80, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(.75, .72, .85, a * 0.4); c.fill()

def lighthouse_far(c, x, y, s):
    c.move_to(x - 0.12 * s, y); c.line_to(x - 0.07 * s, y - s); c.line_to(x + 0.07 * s, y - s); c.line_to(x + 0.12 * s, y); c.close_path(); c.set_source_rgb(*col((14, 10, 24))); c.fill_preserve(); c.set_source_rgba(*col(TEAL), .5); c.set_line_width(2); c.stroke()

def s01(c): harbour_bg(c); dock(c, 1500); lighthouse_far(c, 160, 1100, 360)
def s01d(c, t, T): fog_band(c, t, 1250)
def s02(c): harbour_bg(c)
def s02d(c, t, T): ship(c, 1400 - 900 * ease(t / T), 1250, 420); fog_band(c, t, 1300)
def s03(c): car_window(c)
def s03d(c, t, T):
    c.save(); rrect(c, 120, 300, 840, 1100, 60); c.clip(); ship(c, 560, 1050, 300); c.restore()
    silhouette(c, 300, H + 40, 380, "nova"); silhouette(c, 800, H + 40, 400, "dex")
def s04(c): car_window(c)
def s04d(c, t, T):
    c.save(); rrect(c, 120, 300, 840, 1100, 60); c.clip(); ship(c, 560, 1050, 300)
    a = ease((t - 0.3) / 0.6); time_hack[0] = t
    c.save(); c.translate(0, 300 * (1 - a)); harbour_master(c, 700, 1500, 380, lamp=1.0); c.restore(); c.restore()
    if 0.9 < t < 1.6:
        for k in range(3):
            c.new_path(); c.arc(860, 800, 40 + k * 30 + 60 * ((t * 4) % 1), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .3); c.set_line_width(3); c.stroke()
def s05(c): harbour_bg(c, 1200); dock(c, 1650)
def s05d(c, t, T): time_hack[0] = t; harbour_master(c, 540, 1800, 520, shake=1.0); fog_band(c, t, 1400, .25)
def s06(c): vgrad(c, 0, H, (20, 10, 34), (6, 4, 12))
def s06d(c, t, T):
    h = 560 * 1.25
    c.save(); c.translate(540, 900); c.rotate(-0.05)
    c.move_to(-280, -h / 2); c.line_to(280, -h / 2)
    for k in range(12): c.line_to(280 - (k % 2) * 20, -h / 2 + (k + 1) * h / 12)
    c.line_to(-280, h / 2); c.close_path(); c.set_source_rgb(*col((232, 214, 170))); c.fill()
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(42)
    c.move_to(-180, -h / 2 + 80); c.set_source_rgb(.2, .16, .14); c.show_text("PAYROLL — Q4")
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(36)
    rows = [("J. Okafor", "50k", .35), ("Harbour Mstr", "30k", .95), ("??????", "12k", .25)]
    for k, (n, v, al) in enumerate(rows):
        c.move_to(-240, -h / 2 + 220 + k * 140); c.set_source_rgba(.2, .16, .14, al); c.show_text(n); c.move_to(140, -h / 2 + 220 + k * 140); c.show_text(v)
    c.move_to(-250, -h / 2 + 208); c.line_to(-250 + 400 * min(1, t / 0.4), -h / 2 + 208); c.set_source_rgba(.2, .16, .14, .6); c.set_line_width(4); c.stroke()
    p = ease((t - 1.0) / 0.9)
    if p > 0:
        c.new_path(); c.save(); c.translate(-90, -h / 2 + 350); c.scale(2.4, 0.7); c.arc(0, 0, 70, 0, 2 * math.pi * p); c.restore(); c.set_source_rgb(*col(PINK)); c.set_line_width(6); c.stroke()
    c.restore()
def s07(c):
    harbour_bg(c, 1000)
    cols = [(180, 60, 50), (40, 90, 140), (60, 120, 70), (150, 110, 40)]
    for k in range(6):
        x = 60 + (k % 3) * 330; y = 1100 + (k // 3) * 260
        c.rectangle(x, y, 300, 240); c.set_source_rgb(*col(tuple(int(v * .5) for v in cols[k % 4]))); c.fill()
        for j in range(8): c.rectangle(x + 20 + j * 35, y + 15, 10, 210); c.set_source_rgba(0, 0, 0, .25); c.fill()
def s07d(c, t, T):
    # one container door ajar with a glow
    a = ease((t - 0.5) / 1.5)
    c.rectangle(390, 1360, 300 * a * 0.3, 240); c.set_source_rgba(.4, 1, .7, .6 * a); c.fill()
    time_hack[0] = t; harbour_master(c, 860, 1920, 300, shake=0.6)
def s08(c):
    vgrad(c, 0, H, (10, 8, 26), (30, 18, 50)); neon_sea(c, 1300, H)
    c.new_path(); c.arc(540, 500, 60, 0, 2 * math.pi); c.set_source_rgba(1, .95, .9, .7); c.fill()
def s08d(c, t, T):
    lighthouse_far(c, 540, 1350, 900)
    text_center(c, "MIDNIGHT", 540, 300, 90, (255, 214, 232))
    fog_band(c, t, 1200, .3)
def s09(c): harbour_bg(c, 1200); dock(c, 1650)
def s09d(c, t, T):
    time_hack[0] = t; p = ease(t / T)
    c.save(); c.translate(540, 1800); c.scale(1 - 0.5 * p, 1 - 0.5 * p); c.translate(-540, -1800 - 300 * p)
    harbour_master(c, 540, 1800, 460, lamp=1.0); c.restore()
    fog_band(c, t, 1350, 0.3 + 0.5 * p); fog_band(c, t * 1.3, 1500, 0.2 + 0.5 * p)
def s10(c): car_window(c)
def s10d(c, t, T):
    c.save(); rrect(c, 120, 300, 840, 1100, 60); c.clip(); ship(c, 560, 1050, 300); fog_band(c, t, 1100, .4); c.restore()
    silhouette(c, 300, H + 40, 380, "nova"); silhouette(c, 800, H + 40, 400, "dex")
def s11(c): harbour_bg(c, 1200)
def s11d(c, t, T):
    fl = 0.0
    for k in range(3):
        st = 0.9 + k * 0.7
        if st < t < st + 0.3: fl = 1.0
    ship(c, 540, 1350, 520, flash=fl)
def s12(c): harbour_bg(c, 1200); dock(c, 1650)
def s12d(c, t, T):
    time_hack[0] = t
    lamp = 1.0 if t < 2.6 else 0.0
    c.save(); c.translate(540, 1800); c.scale(0.45, 0.45); c.translate(-540, -2400)
    harbour_master(c, 540, 1800, 460, lamp=lamp); c.restore()
    fog_band(c, t, 1400, .35)
    if lamp == 0:
        c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, min(.5, (t - 2.6) * 0.6)); c.fill()

S = {
 "s23_00": lambda: mk(lambda c: title_card(c, "PORT SOLACE", "SEASON 2 · EPISODE 3", "THE HARBOUR MASTER"), None, z=(1.0, 1.03, 540, 700), rain=0.3),
 "s23_01": lambda: mk(s01, s01d, key="01", cy=420, z=(1.0, 1.05, 540, 1200), rain=0.3),
 "s23_02": lambda: mk(s02, s02d, key="02", cy=420, z=(1.0, 1.04, 540, 1200), rain=0.2),
 "s23_03": lambda: mk(s03, s03d, key="03", cy=200, z=(1.0, 1.04, 540, 900), rain=0.4),
 "s23_04": lambda: mk(s04, s04d, key="04", cy=200, z=(1.0, 1.06, 700, 900), rain=0.4),
 "s23_05": lambda: mk(s05, s05d, key="05", cy=420, z=(1.0, 1.08, 540, 1200), rain=0.3),
 "s23_06": lambda: mk(s06, s06d, key="06", cy=1620, z=(1.0, 1.06, 540, 900), rain=0),
 "s23_07": lambda: mk(s07, s07d, key="07", cy=420, z=(1.0, 1.05, 540, 1400), rain=0.3),
 "s23_08": lambda: mk(s08, s08d, key="08", cy=1560, z=(1.0, 1.05, 540, 900), rain=0.2),
 "s23_09": lambda: mk(s09, s09d, key="09", cy=420, z=(1.0, 1.03, 540, 1200), rain=0.3),
 "s23_10": lambda: mk(s10, s10d, key="10", cy=200, z=(1.0, 1.05, 540, 900), rain=0.4),
 "s23_11": lambda: mk(s11, s11d, key="11", cy=420, z=(1.0, 1.08, 600, 1300), rain=0.2),
 "s23_12": lambda: mk(s12, s12d, key="12", cy=420, z=(1.0, 1.06, 540, 1500), rain=0.3),
 "s23_99": lambda: mk(lambda c: end_card_synth(c, 4, "OWNER OF THE BAG"), None, z=(1.0, 1.02, 540, 960), rain=0.3),
}
SOUND = {"rain_default": 0.3, "waves_default": 0.6, "drone": 0.75, "rain": {"s23_06": 0}, "waves": {"s23_06": 0.1, "s23_08": 0.3},
         "hits": [("s23_00", 0.2, 40, 0.5, 2, "thud"), ("s23_04", 0.95, 300, 0.3, 6, "thud"), ("s23_04", 1.2, 300, 0.3, 6, "thud"),
                  ("s23_06", 1.0, 880, 0.12, 4, "bell"), ("s23_11", 0.9, 0, 0.2, 0, "whoosh"), ("s23_12", 2.6, 40, 0.8, 3, "thud"), ("s23_99", 0.1, 40, 0.5, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, name=f"sheet_{EPN}", at=(0.4, 0.95))
    else: render_episode(EPN, S, DUR, "Port Solace S2 Ep3 - The Harbour Master.mp4", SOUND)
