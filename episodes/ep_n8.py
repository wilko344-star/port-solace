import sys, json; sys.path.insert(0, "/home/claude/ep")
from style2 import *

EPN = "n8"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
SCR = dict(json.load(open(f"{EP}/scripts_{EPN}.json"))[EPN])
CAPT = dict(SCR); CAPT["05"] = "On my first night, the owner told me: “If there's ever a key on hook nine, don't touch it.”"; CAPT["07"] = "Then, one stormy night, at 3:10am, the bell on the desk rang."
DUR = {f"{EPN}_00": 3.4}
for k in sorted(CAPT): DUR[f"{EPN}_{k}"] = VO[f"{EPN}_{k}"] + (1.2 if k in ("13", "10", "07") else 0.5)
DUR[f"{EPN}_99"] = 3.8
RED = (205, 30, 46)
G1, G2, G3 = (22, 32, 34), (40, 56, 58), (70, 96, 96)

def ad_bg(c, top=(10, 14, 16), bot=(26, 36, 38)): vgrad(c, 0, H, top, bot)

def church(c, x, base, s, glow=0.0):
    c.rectangle(x - 0.9 * s, base - 1.0 * s, 1.5 * s, 1.0 * s); c.set_source_rgb(*col(G1)); c.fill()
    c.move_to(x - 1.0 * s, base - 1.0 * s); c.line_to(x - 0.15 * s, base - 1.5 * s); c.line_to(x + 0.7 * s, base - 1.0 * s); c.close_path(); c.fill()
    c.rectangle(x + 0.4 * s, base - 2.2 * s, 0.5 * s, 2.2 * s); c.fill()
    c.move_to(x + 0.35 * s, base - 2.2 * s); c.line_to(x + 0.65 * s, base - 2.9 * s); c.line_to(x + 0.95 * s, base - 2.2 * s); c.close_path(); c.fill()
    c.rectangle(x + 0.52 * s, base - 2.0 * s, 0.26 * s, 0.3 * s); c.set_source_rgba(0.8, 0.85, 0.7, 0.15 + glow); c.fill()
    for k in range(3):
        c.new_path(); c.arc(x - 0.6 * s + k * 0.4 * s, base - 0.6 * s, 0.1 * s, math.pi, 2 * math.pi); c.line_to(x - 0.5 * s + k * 0.4 * s, base - 0.3 * s); c.line_to(x - 0.7 * s + k * 0.4 * s, base - 0.3 * s); c.close_path()
        c.set_source_rgba(0.9, 0.8, 0.5, 0.12); c.fill()

def bell(c, x, y, s, colr=(92, 88, 70), barn=False, swing=0.0):
    c.save(); c.translate(x, y); c.rotate(swing)
    c.move_to(-0.3 * s, 0); c.curve_to(-0.32 * s, 0.4 * s, -0.4 * s, 0.7 * s, -0.55 * s, 0.85 * s); c.line_to(0.55 * s, 0.85 * s)
    c.curve_to(0.4 * s, 0.7 * s, 0.32 * s, 0.4 * s, 0.3 * s, 0); c.close_path(); shaded(c, colr, -0.55 * s, 0.55 * s, edge=False)
    c.rectangle(-0.6 * s, 0.82 * s, 1.2 * s, 0.08 * s); shaded(c, colr, -.6 * s, .6 * s, .8, edge=False)
    c.rectangle(-0.06 * s, -0.15 * s, 0.12 * s, 0.15 * s); c.set_source_rgb(*col(colr, .6)); c.fill()
    if barn:
        rng = np.random.default_rng(5)
        for k in range(40):
            bx, by = rng.uniform(-0.45, 0.45) * s, rng.uniform(0.15, 0.85) * s
            if abs(bx) > 0.3 * s + (by / s) * 0.25 * s: continue
            c.new_path(); c.arc(bx, by, rng.uniform(0.015, 0.035) * s, 0, 2 * math.pi); c.set_source_rgba(0.85, 0.9, 0.85, .7); c.fill()
        c.set_source_rgba(0.2, 0.35, 0.25, .8); c.set_line_width(0.02 * s)
        for k in range(7):
            bx = -0.5 * s + k * 0.16 * s; c.move_to(bx, 0.88 * s); c.curve_to(bx + 0.03 * s, 1.0 * s, bx - 0.03 * s, 1.1 * s, bx, 1.2 * s + (k % 3) * 0.05 * s); c.stroke()
    c.restore()

def torch_beam(c, x0, y0, x1, y1, w, a=0.35):
    ang = math.atan2(y1 - y0, x1 - x0); px, py = -math.sin(ang) * w, math.cos(ang) * w
    c.move_to(x0, y0); c.line_to(x1 + px, y1 + py); c.line_to(x1 - px, y1 - py); c.close_path()
    g = cairo.LinearGradient(x0, y0, x1, y1); g.add_color_stop_rgba(0, 0.85, 0.95, 0.8, a); g.add_color_stop_rgba(1, 0.85, 0.95, 0.8, 0.02); c.set_source(g); c.fill()

def walker(c, x, y, s, torch=None):
    c.new_path(); c.arc(x, y - 1.7 * s, 0.16 * s, 0, 2 * math.pi); c.set_source_rgb(.03, .04, .05); c.fill()
    c.move_to(x - 0.25 * s, y - 1.5 * s); c.line_to(x + 0.25 * s, y - 1.5 * s); c.line_to(x + 0.35 * s, y); c.line_to(x - 0.35 * s, y); c.close_path(); c.fill()
    if torch: torch_beam(c, x + 0.25 * s, y - 1.1 * s, torch[0], torch[1], torch[2])

def rings(c, x, y, t, colr=(200, 220, 210), r0=40, speed=200, n=3, a=0.5):
    for k in range(n):
        r = r0 + ((t * speed + k * 140) % 420)
        c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*col(colr), a * (1 - r / 460)); c.set_line_width(4); c.stroke()

def stairs(c):
    ad_bg(c, (8, 10, 12), (18, 24, 26))
    for k in range(14):
        y = 1800 - k * 120; w = 900 - k * 30
        c.rectangle(540 - w / 2 + (k % 2) * 40, y, w, 50); c.set_source_rgb(*col((30 + k, 42 + k, 44 + k))); c.fill()

def belfry(c):
    ad_bg(c, (6, 8, 10), (20, 26, 28))
    c.set_source_rgb(*col((40, 34, 28))); c.rectangle(0, 700, W, 40); c.fill()
    for x in (60, 1000): c.rectangle(x, 0, 40, H); c.fill()
    c.rectangle(0, 1700, W, 220); c.set_source_rgb(*col((24, 22, 20))); c.fill()

def mk(bg, dyn=None, z=(1.0, 1.06, 540, 960), fog=0.6, key=None, rain=0.0, flick=False):
    s, c = new_surface(); bg(c); base = surf_to_np(s)
    def frame(t, i, T):
        if dyn:
            np_to_surf(base, s); dyn(c, t, T); f = surf_to_np(s)[:, :, :3]
        else: f = base[:, :, :3].copy()
        f = zoom(f, z[0] + (z[1] - z[0]) * ease(t / T), z[2], z[3])
        f = add_fog(f, t, fog, 8)
        if rain: f = add_rain(f, t, rain)
        if key:
            np_to_surf(np.dstack([f, np.zeros(f.shape[:2], np.uint8)]), s)
            caption_box(c, CAPT[key], 1620, bar=RED, alpha=min(1, t / 0.3), size=48)
            f = surf_to_np(s)[:, :, :3]
        b = 1.0
        if flick and int(t * 12) % 7 == 0: b = 0.7
        f = finish(f, i, b); f = finish(f, i + 1)
        return f
    return frame

BRASS = (190, 150, 70)
def hotel(c, x, base, s, lit=0.2):
    c.rectangle(x - s, base - 1.4 * s, 2 * s, 1.4 * s); c.set_source_rgb(*col(G1)); c.fill()
    c.move_to(x - 1.1 * s, base - 1.4 * s); c.line_to(x, base - 1.8 * s); c.line_to(x + 1.1 * s, base - 1.4 * s); c.close_path(); c.fill()
    for r in range(3):
        for k in range(3):
            if r == 0 and k == 1: continue
            c.rectangle(x - 0.75 * s + k * 0.55 * s, base - 1.25 * s + r * 0.42 * s, 0.3 * s, 0.25 * s)
            c.set_source_rgba(0.9, 0.8, 0.5, lit if (r + k) % 3 else 0.04); c.fill()
    c.rectangle(x - 0.15 * s, base - 0.45 * s, 0.3 * s, 0.45 * s); c.set_source_rgba(0.9, 0.8, 0.5, 0.25); c.fill()
    c.rectangle(x - 0.6 * s, base - 1.55 * s, 1.2 * s, 0.12 * s); c.set_source_rgb(*col((14, 18, 20))); c.fill()
    text_center(c, "HARBOUR HOTEL", x, base - 1.46 * s, 0.09 * s, (170, 150, 110))

def keyboard(c, x, y, w, key9=0.0, drip_t=None):
    h = w * 1.0
    c.rectangle(x - w / 2, y - h / 2, w, h); shaded(c, (70, 44, 30), x - w / 2, x + w / 2, edge=False)
    c.rectangle(x - w / 2, y - h / 2, w, h); c.set_source_rgb(*col((40, 26, 18))); c.set_line_width(14); c.stroke()
    for k in range(9):
        cx = x - w / 2 + w * (0.12 + (k % 3) * 0.38); cy = y - h / 2 + h * (0.12 + (k // 3) * 0.31)
        c.new_path(); c.arc(cx, cy, w * 0.012, 0, 2 * math.pi); c.set_source_rgb(*col(BRASS)); c.fill()
        if k < 8:
            text_center(c, str(k + 1), cx, cy - w * 0.025, w * 0.065, (220, 200, 150))
            if k not in (6,):  # keys hanging, room 7 out
                kk(c, cx, cy, w * 0.11)
        else:
            if key9 > 0:
                c.save(); c.translate(cx, cy); kk(c, 0, 0, w * 0.11, colr=(215, 175, 85), a=key9); c.restore()
                if drip_t is not None:
                    for d in range(3):
                        ph = (drip_t * 1.2 + d / 3) % 1
                        c.new_path(); c.arc(cx + w * 0.01, cy + w * 0.17 + ph * w * 0.2, w * 0.008, 0, 2 * math.pi); c.set_source_rgba(.7, .85, .9, (1 - ph) * key9); c.fill()

def kk(c, x, y, s, colr=BRASS, a=1.0):
    c.set_source_rgba(*col(colr), a); c.set_line_width(s * 0.08)
    c.move_to(x, y); c.line_to(x, y + 0.4 * s); c.stroke()
    c.new_path(); c.arc(x, y + 0.55 * s, 0.17 * s, 0, 2 * math.pi); c.stroke()
    c.move_to(x, y + 0.72 * s); c.line_to(x, y + 1.4 * s); c.stroke()
    c.move_to(x, y + 1.25 * s); c.line_to(x + 0.18 * s, y + 1.25 * s); c.move_to(x, y + 1.38 * s); c.line_to(x + 0.13 * s, y + 1.38 * s); c.stroke()

def lobby(c):
    ad_bg(c, (12, 10, 10), (26, 20, 18))
    c.rectangle(0, 1250, W, 670); shaded(c, (40, 30, 26), 0, W, .7, edge=False)
    c.rectangle(80, 1100, 920, 200); shaded(c, (60, 40, 28), 80, 1000, .9)
    c.new_path(); c.arc(240, 1050, 60, math.pi, 2 * math.pi); c.close_path(); c.set_source_rgb(*col((40, 70, 50))); c.fill()
    c.rectangle(232, 1050, 16, 50); c.set_source_rgb(*col(BRASS)); c.fill()
    c.new_path(); c.arc(240, 1020, 160, 0, 2 * math.pi); c.set_source_rgba(1, .85, .5, .08); c.fill()

def deskbell(c, x, y, s, ding=0.0):
    c.rectangle(x - 0.6 * s, y, 1.2 * s, 0.15 * s); c.set_source_rgb(*col((30, 24, 20))); c.fill()
    c.new_path(); c.arc(x, y, 0.5 * s, math.pi, 2 * math.pi); c.close_path(); shaded(c, (200, 170, 90), x - .5 * s, x + .5 * s)
    c.rectangle(x - 0.05 * s, y - 0.65 * s, 0.1 * s, 0.15 * s); c.set_source_rgb(*col((200, 170, 90))); c.fill()
    if ding > 0:
        for k in range(3): c.new_path(); c.arc(x, y - 0.3 * s, (0.8 + k * 0.4) * s * (1 + ding), math.pi * 1.1, math.pi * 1.9); c.set_source_rgba(.9, .9, .8, .5 * (1 - ding)); c.set_line_width(4); c.stroke()

def footprints(c, n, x0, y0, x1, y1, a=0.6):
    for k in range(n):
        p = k / max(1, n - 1); x = x0 + (x1 - x0) * p + (25 if k % 2 else -25); y = y0 + (y1 - y0) * p
        sc = 1 - 0.6 * p
        c.new_path(); c.save(); c.translate(x, y); c.scale(sc * 0.7, sc * 0.45); c.arc(0, 0, 70, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(.55, .75, .85, a * (0.6 + 0.4 * sc)); c.fill()

def corridor(c, door9=0.0):
    ad_bg(c, (6, 6, 8), (16, 14, 14))
    vx, vy = 540, 800
    c.move_to(0, 0); c.line_to(vx - 120, vy - 200); c.line_to(vx - 120, vy + 200); c.line_to(0, H); c.close_path(); c.set_source_rgb(*col((34, 26, 24))); c.fill()
    c.move_to(W, 0); c.line_to(vx + 120, vy - 200); c.line_to(vx + 120, vy + 200); c.line_to(W, H); c.close_path(); c.set_source_rgb(*col((30, 22, 20))); c.fill()
    c.move_to(0, H); c.line_to(vx - 120, vy + 200); c.line_to(vx + 120, vy + 200); c.line_to(W, H); c.close_path(); c.set_source_rgb(*col((50, 16, 20))); c.fill()
    c.rectangle(vx - 120, vy - 200, 240, 400); c.set_source_rgb(*col((8, 8, 10))); c.fill()
    for k, (side, d, num) in enumerate([(-1, 0.25, "7"), (1, 0.45, "8")]):
        x = vx + side * (120 + (540 - 120) * (1 - d)) ; h = 200 + 900 * (1 - d) ; w = 120 * (1 - d) + 30
        c.rectangle(x - w / 2, vy + 200 + (H - vy - 200) * (1 - d) * 0.6 - h, w, h); c.set_source_rgb(*col((60, 40, 28))); c.fill()
    if door9 > 0:
        c.rectangle(vx - 70, vy - 150, 140, 350); c.set_source_rgba(*col((70, 46, 30)), door9); c.fill()
        c.rectangle(vx - 70, vy + 192, 140, 8); c.set_source_rgba(1, .85, .5, door9); c.fill()

def door(c, light=1.0, shadow=0.0):
    ad_bg(c, (6, 6, 8), (14, 12, 12))
    c.rectangle(240, 200, 600, 1500); shaded(c, (70, 46, 30), 240, 840, .9)
    for r in range(2):
        for k in range(2): c.rectangle(300 + k * 270, 300 + r * 650, 210, 560); c.set_source_rgba(0, 0, 0, .25); c.fill()
    text_center(c, "9", 540, 650, 220, BRASS)
    c.new_path(); c.arc(780, 1000, 22, 0, 2 * math.pi); c.set_source_rgb(*col(BRASS)); c.fill()
    c.rectangle(0, 1700, W, 220); c.set_source_rgb(*col((50, 16, 20))); c.fill()

def s01(c):
    ad_bg(c, (6, 8, 12), (18, 22, 26)); hotel(c, 540, 1500, 380)
    c.rectangle(0, 1500, W, 420); c.set_source_rgb(*col((14, 18, 20))); c.fill()
def s02(c): lobby(c)
def s02d(c, t, T): walker(c, 620, 1200, 260); text_center(c, "NIGHT DESK", 540, 400, 70, (170, 150, 110))
def s03(c): ad_bg(c, (12, 10, 10), (26, 20, 18))
def s03d(c, t, T): keyboard(c, 540, 860, 820)
def s05(c): lobby(c)
def s05d(c, t, T):
    walker(c, 780, 1200, 300)
    c.new_path(); c.arc(780, 690, 120, 0, 2 * math.pi); c.set_source_rgba(.6, .05, .1, .15); c.fill()
def s06(c):
    ad_bg(c, (12, 10, 10), (26, 20, 18))
def s06d(c, t, T):
    keyboard(c, 540, 700, 640)
    m = ["OCTOBER", "NOVEMBER", "DECEMBER"][min(2, int(t / T * 3))]
    text_center(c, m, 540, 1300, 110, (170, 150, 110))
def s07(c): lobby(c)
def s07d(c, t, T):
    rrect(c, 700, 860, 260, 120, 16); c.set_source_rgb(*col((10, 12, 14))); c.fill()
    text_center(c, "03:10", 830, 950, 80, (200, 50, 50))
    deskbell(c, 480, 1100, 160, ding=((t - T * 0.6) * 1.2) % 1 if t > T * 0.6 else 0)
    if int(t * 7) % 11 == 0:
        c.rectangle(0, 0, W, H); c.set_source_rgba(.8, .85, 1, .15); c.fill()
def s08(c): lobby(c)
def s08d(c, t, T):
    footprints(c, int(min(1, t / (T * 0.8)) * 10) + 1, 160, 1880, 900, 1330, a=0.8)
def s09(c): ad_bg(c, (12, 10, 10), (26, 20, 18))
def s09d(c, t, T): keyboard(c, 540, 860, 820)
def s10d(c, t, T): keyboard(c, 540, 860, 820, key9=min(1, t / 0.4), drip_t=t)
def s11(c): corridor(c)
def s11d(c, t, T):
    a = max(0, min(1, (t - T * 0.6) / 0.6)); corridor(c, door9=a)
def s12(c): door(c)
def s12d(c, t, T):
    c.rectangle(240, 1680, 600, 20); c.set_source_rgba(1, .85, .5, .9); c.fill()
    for k in range(3): c.rectangle(240, 1700 + k * 30, 600, 30); c.set_source_rgba(1, .85, .5, .25 - k * .08); c.fill()
def s13d(c, t, T):
    s12d(c, t, T)
    if t > T * 0.5:
        x = 400 + 120 * math.sin(t * 0.8)
        c.rectangle(x, 1680, 90, 20); c.set_source_rgb(.02, .02, .02); c.fill(); c.rectangle(x + 150, 1680, 90, 20); c.fill()

S = {
 "n8_00": lambda: mk(lambda c: ad_title(c, "ROOM 9"), None, z=(1.0, 1.03, 540, 800), fog=0.2),
 "n8_01": lambda: mk(s01, None, z=(1.0, 1.08, 540, 1000), key="01", rain=0.8),
 "n8_02": lambda: mk(s02, s02d, z=(1.0, 1.05, 540, 1000), key="02", fog=0.2),
 "n8_03": lambda: mk(s03, s03d, z=(1.0, 1.05, 540, 820), key="03", fog=0.2),
 "n8_04": lambda: mk(s03, s03d, z=(1.6, 1.9, 852, 1100), key="04", fog=0.2),
 "n8_05": lambda: mk(s05, s05d, z=(1.0, 1.06, 700, 900), key="05", fog=0.2),
 "n8_06": lambda: mk(s06, s06d, z=(1.0, 1.03, 540, 900), key="06", fog=0.2),
 "n8_07": lambda: mk(s07, s07d, z=(1.0, 1.06, 600, 1000), key="07", fog=0.2, rain=0.4),
 "n8_08": lambda: mk(s08, s08d, z=(1.0, 1.04, 540, 1400), key="08", fog=0.3),
 "n8_09": lambda: mk(s09, s09d, z=(1.0, 1.05, 540, 820), key="09", fog=0.2),
 "n8_10": lambda: mk(s09, s10d, z=(1.6, 1.9, 852, 1100), key="10", fog=0.2, flick=True),
 "n8_11": lambda: mk(s11, s11d, z=(1.0, 1.12, 540, 800), key="11", fog=0.4),
 "n8_12": lambda: mk(s12, s12d, z=(1.0, 1.06, 540, 1000), key="12", fog=0.3),
 "n8_13": lambda: mk(s12, s13d, z=(1.06, 1.15, 540, 1300), key="13", fog=0.3, flick=True),
 "n8_99": lambda: mk(ad_end, None, z=(1.0, 1.02, 540, 960), fog=0.2),
}
SOUND = {"rain_default": 0.3, "waves_default": 0.2, "drone": 0.9, "rain": {"n8_01": 0.9, "n8_07": 0.7}, "waves": {"n8_01": 0.6},
         "hits": [("n8_00", 0.2, 40, 0.5, 2, "thud"), ("n8_07", DUR["n8_07"] * 0.6, 1320, 0.35, 1.5, "bell"), ("n8_10", 0.1, 35, 0.6, 1.2, "thud"),
                  ("n8_11", DUR["n8_11"] * 0.6, 30, 0.6, 1.5, "thud"), ("n8_13", DUR["n8_13"] * 0.5, 30, 0.8, 1.2, "thud"), ("n8_99", 0.1, 40, 0.4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, name=f"sheet_{EPN}", at=(0.4, 0.95))
    else: render_episode(EPN, S, DUR, "After Dark - Room 9.mp4", SOUND)
