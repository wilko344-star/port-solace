import sys, json; sys.path.insert(0, "/home/claude/ep")
from style2 import *

EPN = "s22"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = {
 "01": "Port Solace Crown Court. 9am. The whole city was watching.",
 "02": "Mayor Holloway. Forty counts. Bribery. Fraud. The payroll. Everything Nova and Dex gave the Herald.",
 "03": "The judge was Okafor.",
 "04": "Nova knew that name. It was on the page in her pocket.",
 "05": "9:04. Count one. NOT GUILTY.",
 "06": "9:11. Counts two to twenty. NOT GUILTY.",
 "07": "By half past nine, the evidence had simply… gone missing.",
 "08": "Every count. NOT GUILTY.",
 "09": "Holloway walked out into the rain, smiling, shaking hands like it was election day.",
 "10": "Then he stopped on the steps.",
 "11": "He turned, and looked straight at them, across the whole crowd.",
 "12": "He mouthed two words.",
 "13": "“Welcome home.”",
}
DUR = {f"{EPN}_00": 3.4}
for k in sorted(CAPT): DUR[f"{EPN}_{k}"] = VO[f"{EPN}_{k}"] + (0.9 if k in ("08", "13") else 0.45)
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

DUR["s22_13"] += 0.8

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

def s01(c): synth_sky(c, 1350); skyline(c, 1350, 160, dim=.6); courthouse(c)
def s01d(c, t, T): crowd(c, 1920, 12, dim=.8)
def s02(c):
    bench(c); c.rectangle(0, 1450, W, 470); c.set_source_rgb(*col((50, 26, 20))); c.fill()
def s02d(c, t, T):
    holloway(c, 540, 1500, 420, smile=0.0)
    c.rectangle(80, 1450, 920, 30); c.set_source_rgb(*col((200, 160, 80))); c.fill()
def s03(c): bench(c)
def s03d(c, t, T):
    judge(c, 540, 1300, 400); bench_front(c)
    c.rectangle(380, 1290, 320, 60); c.set_source_rgb(*col((30, 20, 16))); c.fill()
    text_center(c, "HHJ OKAFOR", 540, 1330, 36, (220, 190, 120))
def s04(c): vgrad(c, 0, H, (20, 10, 34), (6, 4, 12))
def s04d(c, t, T):
    silhouette(c, 540, H + 80, 480, "nova")
    payroll(c, 540, 880, 560, circle=ease((t - 1.0) / 0.9))
def court_bang(c, t, T, txt, two=False):
    judge(c, 540, 1300, 400); bench_front(c)
    hit = [0.9] + ([1.9] if two else [])
    ang = -0.9
    for h in hit:
        if h - 0.35 < t < h: ang = -0.9 + 1.0 * ease((t - (h - 0.35)) / 0.35)
        elif h <= t < h + 0.3: ang = 0.1 - 1.0 * ease((t - h) / 0.3)
    gavel(c, 790, 1260, 260, ang)
    stamp(c, txt, 540, 560, 110, (t - hit[-1]) / 0.2)
def s05d(c, t, T): court_bang(c, t, T, "NOT GUILTY")
def s06d(c, t, T): court_bang(c, t, T, "NOT GUILTY ×19", two=True)
def s07(c):
    vgrad(c, 0, H, (30, 22, 30), (10, 8, 12))
    for k in range(6): c.rectangle(80 + k * 160, 300, 120, 900); c.set_source_rgba(1, 1, 1, .04); c.fill()
    c.rectangle(0, 1300, W, 620); c.set_source_rgb(*col((40, 30, 26))); c.fill()
def s07d(c, t, T):
    evidence_box(c, 540, 1500, 360, 0.15 + 1.2 * ease(t / 1.2))
    a = ease((t - 1.2) / 0.8)
    text_center(c, "EMPTY", 540, 1250, 90, (255, 255, 255)) if a > 0.5 else None
def s08(c): bench(c)
def s08d(c, t, T):
    bench_front(c, 1450)
    for k in range(6):
        stamp(c, "NOT GUILTY", 300 + (k % 2) * 480, 300 + k * 190, 60, (t - 0.15 * k) / 0.15, rot=-0.2 + 0.08 * k)
def s09(c): synth_sky(c, 1350); skyline(c, 1350, 160, dim=.5); courthouse(c, base=1250, s=0.9)
def s09d(c, t, T):
    holloway(c, 540 + 60 * math.sin(t * 0.8), 1720, 300, smile=1.0)
    crowd(c, 1940, 10, seed=7, dim=.9)
    for k in range(5):
        ph = (t * 1.7 + k * 0.37) % 1
        if ph < 0.08:
            x, y = 150 + k * 190, 1500 + (k % 2) * 120
            c.new_path(); c.arc(x, y, 60, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .8); c.fill()
def s10(c): synth_sky(c, 1500); courthouse(c, base=1300, s=1.1)
def s10d(c, t, T): holloway(c, 540, 1780, 380, smile=0.6)
def s11(c): vgrad(c, 0, H, (36, 10, 40), (8, 4, 14))
def s11d(c, t, T):
    p = ease(t / 1.6)
    holloway(c, 540, 1900, 700, rim=PINK, smile=0.0, look=-1 + p, eyes=p)
def s12(c): vgrad(c, 0, H, (36, 10, 40), (8, 4, 14))
def s12d(c, t, T): holloway(c, 540, 2300, 1000, smile=1.0, eyes=1.0)
def s13d(c, t, T):
    holloway(c, 540, 2300, 1000, smile=1.0, eyes=1.0)
    c.new_path(); c.save(); c.translate(540, 2300 - 1.18 * 1000); c.scale(1, 0.5 + 0.5 * abs(math.sin(t * 6)) * (t < 1.3)); c.arc(0, 0, 70, 0, 2 * math.pi); c.restore(); c.set_source_rgb(.02, .0, .04); c.fill()

S = {
 "s22_00": lambda: mk(lambda c: title_card(c, "PORT SOLACE", "SEASON 2 · EPISODE 2", "ACQUITTED"), None, z=(1.0, 1.03, 540, 700), rain=0.3),
 "s22_01": lambda: mk(s01, s01d, key="01", z=(1.0, 1.05, 540, 900), rain=0.5),
 "s22_02": lambda: mk(s02, s02d, key="02", cy=420, z=(1.0, 1.06, 540, 1100), rain=0),
 "s22_03": lambda: mk(s03, s03d, key="03", cy=1700, z=(1.0, 1.1, 540, 900), rain=0),
 "s22_04": lambda: mk(s04, s04d, key="04", cy=1620, z=(1.0, 1.08, 540, 880), rain=0),
 "s22_05": lambda: mk(s03, s05d, key="05", cy=1700, z=(1.0, 1.03, 540, 900), rain=0),
 "s22_06": lambda: mk(s03, s06d, key="06", cy=1700, z=(1.03, 1.06, 540, 900), rain=0),
 "s22_07": lambda: mk(s07, s07d, key="07", cy=420, z=(1.0, 1.06, 540, 1400), rain=0),
 "s22_08": lambda: mk(s08, s08d, key="08", cy=1700, z=(1.0, 1.04, 540, 900), rain=0),
 "s22_09": lambda: mk(s09, s09d, key="09", cy=420, z=(1.0, 1.05, 540, 1500), rain=0.7),
 "s22_10": lambda: mk(s10, s10d, key="10", cy=420, z=(1.0, 1.1, 540, 1400), rain=0.7),
 "s22_11": lambda: mk(s11, s11d, key="11", cy=1720, z=(1.0, 1.08, 540, 1100), rain=0.4),
 "s22_12": lambda: mk(s12, s12d, key="12", cy=1720, z=(1.0, 1.06, 540, 1150), rain=0.3),
 "s22_13": lambda: mk(s12, s13d, key="13", cy=1720, z=(1.06, 1.12, 540, 1150), rain=0.3),
 "s22_99": lambda: mk(lambda c: end_card_synth(c, 3, "THE HARBOUR MASTER"), None, z=(1.0, 1.02, 540, 960), rain=0.3),
}
SOUND = {"rain_default": 0.4, "waves_default": 0.0, "drone": 0.7,
         "rain": {k: 0 for k in ["s22_02", "s22_03", "s22_04", "s22_05", "s22_06", "s22_07", "s22_08"]} | {"s22_09": 0.8, "s22_10": 0.8},
         "waves": {}, "hits": [("s22_00", 0.2, 40, 0.5, 2, "thud"), ("s22_04", 1.0, 880, 0.12, 4, "bell"),
                  ("s22_05", 0.9, 60, 0.8, 1.5, "thud"), ("s22_06", 0.9, 60, 0.7, 1.5, "thud"), ("s22_06", 1.9, 60, 0.8, 1.5, "thud"),
                  ("s22_08", 0.1, 50, 0.6, 2, "thud"), ("s22_11", 0.2, 0, 0.3, 0, "whoosh"), ("s22_13", 0.1, 40, 0.7, 2.5, "thud"), ("s22_99", 0.1, 40, 0.5, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, name=f"sheet_{EPN}", at=(0.4, 0.95))
    else: render_episode(EPN, S, DUR, "Port Solace S2 Ep2 - Acquitted.mp4", SOUND)
