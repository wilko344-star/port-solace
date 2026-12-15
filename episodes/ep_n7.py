import sys, json; sys.path.insert(0, "/home/claude/ep")
from style2 import *

EPN = "n7"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
SCR = dict(json.load(open(f"{EP}/scripts_{EPN}.json"))[EPN])
CAPT = dict(SCR); CAPT["15"] = "It looked down at me... and whispered, “Your turn.”"
DUR = {f"{EPN}_00": 3.4}
for k in sorted(CAPT): DUR[f"{EPN}_{k}"] = VO[f"{EPN}_{k}"] + (1.2 if k in ("15", "14", "06") else 0.5)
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

def s01(c): ad_bg(c); church(c, 540, 1500, 380); c.rectangle(0, 1500, W, 420); c.set_source_rgb(*col((14, 18, 20))); c.fill()
def s02(c): belfry(c)
def s02d(c, t, T):
    sw = 0.25 * math.sin(t * 2.2)
    bell(c, 540, 760, 520, swing=sw)
    c.set_source_rgb(.55, .5, .4); c.set_line_width(10); c.move_to(540 + 300 * math.sin(sw), 1100); c.line_to(540 + 100 * math.sin(sw), 1700); c.stroke()
    text_center(c, "SUNDAY 6:00", 540, 330, 60, (120, 140, 140))
def s03(c):
    ad_bg(c); town(c, -20, W + 20, 1200, sc=0.9, dim=0.35, windows=0.2)
    sea(c, 1200, H, (24, 34, 38), (8, 12, 14), glint=0.04)
def s04(c):
    ad_bg(c, (6, 8, 10), (16, 20, 22))
    c.rectangle(560, 300, 380, 520); c.set_source_rgb(*col((18, 24, 28))); c.fill_preserve(); c.set_source_rgb(*col((40, 50, 52))); c.set_line_width(12); c.stroke()
    rrect(c, 120, 1300, 360, 160, 20); c.set_source_rgb(*col((14, 16, 18))); c.fill()
    text_center(c, "02:00", 300, 1420, 110, (200, 50, 50))
def s04d(c, t, T): rings(c, 750, 560, t, a=0.4 * min(1, t / 0.6))
def s05(c):
    ad_bg(c); church(c, 700, 900, 220)
    c.move_to(0, H); c.curve_to(300, 1500, 500, 1200, 700, 900); c.line_to(760, 900); c.curve_to(600, 1250, 500, 1600, 500, H); c.close_path(); c.set_source_rgb(*col((30, 38, 40))); c.fill()
def s05d(c, t, T):
    p = t / T; x = 260 + 160 * p; y = 1820 - 300 * p
    walker(c, x, y, 230, torch=(x + 360, y - 520, 90))
def s06(c): ad_bg(c); church(c, 540, 1500, 380); c.rectangle(0, 1500, W, 420); c.set_source_rgb(*col((14, 18, 20))); c.fill()
def s06d(c, t, T):
    rings(c, 540 + 0.65 * 380, 1500 - 1.85 * 380, t, a=0.5)
    if t > T * 0.35: rings(c, 540 + 0.65 * 380, 1500 - 1.85 * 380, t + 0.7, colr=(120, 170, 160), r0=80, speed=120, a=0.6)
def s08(c): stairs(c)
def s08d(c, t, T):
    p = t / T; walker(c, 400, 1850 - 500 * p, 260, torch=(700, 600 - 200 * p, 140))
def s09(c): belfry(c)
def s09d(c, t, T):
    bell(c, 540, 760, 520)
    c.set_source_rgb(.55, .5, .4); c.set_line_width(10); c.move_to(540, 1200); c.line_to(540, 1700); c.stroke()
    torch_beam(c, 540, H + 100, 540, 900, 380, a=0.25)
def s10d(c, t, T):
    s09d(c, t, T)
    sw = 0.05 * math.sin(t * 2.5)
    c.set_source_rgb(.35, .4, .36); c.set_line_width(9); c.move_to(860 + 400 * sw, -50); c.line_to(860, 1700); c.stroke()
def s11d(c, t, T):
    c.set_source_rgb(.35, .4, .36); c.set_line_width(9); c.move_to(860, -50); c.line_to(860, 1700); c.stroke()
    p = ease(t / T); torch_beam(c, 700, H + 100, 860, 1400 - 1200 * p, 220, a=0.35)
def s12(c): ad_bg(c, (4, 6, 8), (12, 16, 18))
def s12d(c, t, T):
    bell(c, 540, 300 + 20 * math.sin(t * 1.5), 760, colr=(26, 30, 28), barn=True)
    torch_beam(c, 540, H + 100, 540, 700, 420, a=0.3)
def s13d(c, t, T):
    bell(c, 540, -400, 1500, colr=(26, 30, 28), barn=True)
    for k in range(6):
        y = 900 + ((t * 600 + k * 170) % 900); c.new_path(); c.arc(300 + k * 90, y, 10, 0, 2 * math.pi); c.set_source_rgba(.7, .8, .8, .7); c.fill()
    torch_beam(c, 540, H + 100, 540, 500, 500, a=0.25)
def s14d(c, t, T):
    c.rectangle(0, 500, W, 50); c.set_source_rgb(*col((20, 18, 16))); c.fill()
    c.set_source_rgb(.35, .4, .36); c.set_line_width(9); c.move_to(700, 560); c.line_to(700, H); c.stroke()
    c.new_path(); c.arc(700, 340, 70, 0, 2 * math.pi); c.set_source_rgb(.02, .02, .03); c.fill()
    c.move_to(620, 400); c.line_to(780, 400); c.line_to(820, 520); c.line_to(580, 520); c.close_path(); c.fill()
    c.set_line_width(26); c.move_to(760, 430); c.line_to(700, 560); c.stroke()
    e = min(1, max(0, (t - T * 0.5) / 0.4))
    for sg in (-1, 1): c.new_path(); c.save(); c.translate(700 + sg * 26, 335); c.scale(1.6, 0.8); c.arc(0, 0, 10, 0, 2 * math.pi); c.restore(); c.set_source_rgba(.95, .98, .9, e); c.fill()
    torch_beam(c, 540, H + 100, 700, 600, 260, a=0.2)
def s15d(c, t, T):
    c.new_path(); c.arc(540, 900, 700, 0, 2 * math.pi); c.set_source_rgb(.02, .02, .03); c.fill()
    for sg in (-1, 1): c.new_path(); c.save(); c.translate(540 + sg * 180, 860); c.scale(2.2, 0.7); c.arc(0, 0, 60, 0, 2 * math.pi); c.restore(); c.set_source_rgb(.95, .98, .9); c.fill()
    for sg in (-1, 1): c.new_path(); c.arc(540 + sg * 180, 860, 34, 0, 2 * math.pi); c.set_source_rgb(.02, .02, .03); c.fill()

S = {
 "n7_00": lambda: mk(lambda c: ad_title(c, "THE SECOND BELL"), None, z=(1.0, 1.03, 540, 800), fog=0.2),
 "n7_01": lambda: mk(s01, None, z=(1.0, 1.08, 640, 900), key="01"),
 "n7_02": lambda: mk(s02, s02d, z=(1.0, 1.05, 540, 900), key="02", fog=0.2),
 "n7_03": lambda: mk(s03, None, z=(1.0, 1.04, 540, 1100), key="03", fog=1.6),
 "n7_04": lambda: mk(s04, s04d, z=(1.0, 1.06, 540, 900), key="04", fog=0.3),
 "n7_05": lambda: mk(s05, s05d, z=(1.0, 1.03, 540, 1200), key="05", fog=0.9),
 "n7_06": lambda: mk(s06, s06d, z=(1.0, 1.06, 790, 800), key="06", fog=0.9),
 "n7_07": lambda: mk(s06, s06d, z=(1.15, 1.25, 790, 800), key="07", fog=0.9),
 "n7_08": lambda: mk(s08, s08d, z=(1.0, 1.06, 540, 1100), key="08", fog=0.3),
 "n7_09": lambda: mk(s09, s09d, z=(1.0, 1.05, 540, 1000), key="09", fog=0.3),
 "n7_10": lambda: mk(s09, s10d, z=(1.0, 1.08, 760, 1000), key="10", fog=0.3),
 "n7_11": lambda: mk(s09, s11d, z=(1.0, 1.06, 760, 800), key="11", fog=0.3),
 "n7_12": lambda: mk(s12, s12d, z=(1.0, 1.06, 540, 700), key="12", fog=0.3),
 "n7_13": lambda: mk(s12, s13d, z=(1.0, 1.05, 540, 700), key="13", fog=0.3),
 "n7_14": lambda: mk(s12, s14d, z=(1.0, 1.1, 700, 400), key="14", fog=0.3, flick=True),
 "n7_15": lambda: mk(s12, s15d, z=(1.0, 1.15, 540, 860), key="15", fog=0.2),
 "n7_99": lambda: mk(ad_end, None, z=(1.0, 1.02, 540, 960), fog=0.2),
}
SOUND = {"rain_default": 0.0, "waves_default": 0.2, "drone": 0.9, "rain": {}, "waves": {"n7_03": 0.8, "n7_01": 0.5},
         "hits": [("n7_00", 0.2, 40, 0.5, 2, "thud"), ("n7_02", 0.4, 392, 0.3, 0.8, "bell"), ("n7_04", 0.3, 392, 0.35, 0.6, "bell"),
                  ("n7_06", 0.3, 392, 0.35, 0.6, "bell"), ("n7_06", DUR["n7_06"] * 0.35, 196, 0.45, 0.4, "bell"),
                  ("n7_07", 0.3, 392, 0.3, 0.6, "bell"), ("n7_07", 1.2, 196, 0.45, 0.4, "bell"), ("n7_12", 0.2, 35, 0.6, 1.2, "thud"),
                  ("n7_14", DUR["n7_14"] * 0.5, 30, 0.8, 1.2, "thud"), ("n7_15", 0.1, 196, 0.5, 0.3, "bell"), ("n7_99", 0.1, 40, 0.4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, name=f"sheet_{EPN}", at=(0.7,))
    else: render_episode(EPN, S, DUR, "After Dark - The Second Bell.mp4", SOUND)
