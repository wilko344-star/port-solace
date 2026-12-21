"""After Dark - The Longest Night. On the longest night of the year, the weather app keeps moving sunrise later. Then it stops giving one."""
import sys, json; sys.path.insert(0, "/home/claude/ep")
import ep_n9, ep_n10, ep_n11
from ep_n11 import *

EPN = "n14"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = dict(json.load(open(f"{EP}/scripts_{EPN}.json"))[EPN])
CAPT["02"] = "Before I started, I checked the weather app. Sunrise... 8:14."
CAPT["03"] = "At two o'clock, I checked again. Sunrise... 8:40."
CAPT["04"] = "At three, it said 9:30. I told myself it was a glitch."
CAPT["06"] = "At the door, he looked back at me. “You'll want one too.”"
CAPT["07"] = "At six, the app just said... sunrise unknown."
CAPT["08"] = "At eight, the radio said, “Good morning, Port Solace.” Outside, it was still black."
ep_n9.CAPT.clear(); ep_n9.CAPT.update(CAPT)          # mk() reads its captions from ep_n9
PAD = {"02": .5, "04": .6, "05": .5, "06": .9, "07": .9, "08": .5, "10": .7, "11": .8, "12": .9, "13": 1.1, "14": .7, "15": .8, "16": 2.6}
DUR = {"n14_00": 2.8}
for k in sorted(CAPT): DUR[f"n14_{k}"] = VO[f"n14_{k}"] + PAD.get(k, .35)
DUR["n14_99"] = 3.6
LAMPC = (255, 236, 190); SKYC = ((4, 7, 9), (16, 24, 28)); RED2 = (230, 50, 56)

# ---------- the garage ----------
CAN = [(250, 1), (450, 1), (630, 1), (830, 1)]          # lamp x under the canopy
def canopy_lamps(c, on):
    for (x, _), o in zip(CAN, on):
        rrect(c, x - 60, 742, 120, 20, 6); c.set_source_rgb(*col(LAMPC if o > .3 else (40, 46, 48))); c.fill()
        if o > 0: glow(c, x, 760, 260, .55 * o, LAMPC); poly(c, [(x - 60, 762), (x + 60, 762), (x + 200, 1260), (x - 200, 1260)], LAMPC, .06 * o)

def pump(c, x, base, s, L=1.0, lit=1.0):
    c.rectangle(x - .5 * s, base - 1.9 * s, s, 1.9 * s); shaded(c, (60 + 60 * lit, 70 + 60 * lit, 72 + 50 * lit), x - .5 * s, x + .5 * s, L)
    c.rectangle(x - .35 * s, base - 1.6 * s, .7 * s, .4 * s); c.set_source_rgb(*col((14, 30, 30))); c.fill()
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(.22 * s)
    c.set_source_rgba(*col((120, 230, 200)), .4 + .5 * lit); c.move_to(x - .28 * s, base - 1.3 * s); c.show_text("0.00")
    c.rectangle(x - .5 * s, base - 2.0 * s, s, .14 * s); c.set_source_rgb(*col((150, 40, 44), L * (.5 + .5 * lit))); c.fill()
    c.set_source_rgb(*col((20, 22, 24))); c.set_line_width(.08 * s); c.move_to(x + .5 * s, base - 1.0 * s); c.curve_to(x + .8 * s, base - .9 * s, x + .8 * s, base - .4 * s, x + .62 * s, base - .3 * s); c.stroke()
    c.rectangle(x - .6 * s, base - .08 * s, 1.2 * s, .08 * s); c.set_source_rgb(*col((70, 74, 72))); c.fill()

def garage(c, on=(1, 1, 1, 1), sea=True):
    vgrad(c, 0, 960, *SKYC); stars(c, 600, 50)
    if sea: vgrad(c, 900, 960, (12, 20, 24), (20, 30, 34))
    vgrad(c, 960, H, (20, 26, 26), (8, 11, 12))
    # coast road in front
    c.rectangle(0, 1330, W, 170); c.set_source_rgb(*col((16, 19, 20))); c.fill()
    for k in range(6): c.rectangle(k * 220 - 40, 1410, 120, 10); c.set_source_rgba(*col((150, 150, 130)), .35); c.fill()
    # kiosk at the back
    c.rectangle(300, 880, 480, 380); shaded(c, (56, 62, 62), 300, 780, .8)
    c.rectangle(330, 950, 300, 240); c.set_source_rgba(*col(LAMPC), .7); c.fill(); glow(c, 480, 1070, 300, .25, LAMPC)
    for k in range(3): c.rectangle(340, 1020 + k * 50, 280, 8); c.set_source_rgba(0, 0, 0, .3); c.fill()     # shelves
    c.rectangle(660, 980, 90, 280); c.set_source_rgba(*col(LAMPC), .5); c.fill(); c.rectangle(700, 980, 6, 280); c.set_source_rgb(*col((30, 34, 34))); c.fill()
    rrect(c, 380, 896, 320, 40, 8); c.set_source_rgb(*col((12, 16, 18))); c.fill()
    itext(c, "OPEN 24 HOURS", 540, 928, 30, (240, 90, 80), 1, True, True); glow(c, 540, 916, 160, .2, (240, 90, 80))
    # canopy and pillars
    for x in (180, 900): c.rectangle(x - 18, 760, 36, 500); shaded(c, (70, 76, 76), x - 18, x + 18, .8)
    c.rectangle(100, 640, 880, 110); shaded(c, (80, 88, 88), 100, 980, .85, edge=False)
    c.rectangle(100, 690, 880, 22); c.set_source_rgb(*col((150, 40, 44))); c.fill()
    itext(c, "SOLACE FUEL", 540, 672, 34, (214, 220, 216), 1, True, True)
    rrect(c, 90, 742, 900, 20, 4); c.set_source_rgb(*col((30, 34, 34))); c.fill()
    pump(c, 400, 1250, 120, .9, max(on[0], on[1])); pump(c, 680, 1250, 120, .9, max(on[2], on[3]))
    c.rectangle(260, 1250, 560, 22); c.set_source_rgb(*col((64, 70, 68))); c.fill()      # island
    canopy_lamps(c, on)
    # tall sign by the road
    c.rectangle(985, 520, 20, 820); c.set_source_rgb(*col((24, 28, 28))); c.fill()
    rrect(c, 930, 420, 130, 140, 10); shaded(c, (70, 76, 76), 930, 1060, .7)
    for k, p in enumerate(("1.42", "1.51")): itext(c, p, 995, 480 + k * 54, 36, (240, 220, 150), 1, True, True)
    # light pool on the ground
    n = sum(on);
    if n: glow(c, 540, 1280, 330 + 110 * n, .2 + .05 * n, LAMPC)

# ---------- inside the kiosk ----------
def kiosk_in(c, window=True, outside=None, t=0.0):
    vgrad(c, 0, H, (40, 42, 40), (24, 26, 26))
    if window:
        c.rectangle(70, 240, 940, 930); c.set_source_rgb(*col((60, 64, 62))); c.fill()
        c.save(); c.rectangle(90, 260, 900, 890); c.clip()
        c.rectangle(90, 260, 900, 890); c.set_source_rgb(*col((3, 5, 6))); c.fill()
        if outside: outside(c, t)
        c.rectangle(90, 260, 900, 890); c.set_source_rgba(.6, .7, .7, .035); c.fill()
        poly(c, [(140, 260), (260, 260), (110, 900), (90, 900)], (200, 220, 220), .04)       # reflection streak
        c.restore()
        c.rectangle(530, 240, 20, 930); c.set_source_rgb(*col((60, 64, 62))); c.fill()
    # shelves at the side
    for k in range(4): c.rectangle(0, 300 + k * 220, 60, 14); c.set_source_rgb(*col((70, 70, 64))); c.fill()
    # counter
    c.rectangle(0, 1250, W, 670); shaded(c, (70, 60, 50), 0, W, .75, edge=False)
    c.rectangle(0, 1230, W, 40); c.set_source_rgb(*col((110, 100, 86))); c.fill()

def forecourt_view(c, t, pool=1.0, eyes_n=0, near=0.0, eye_a=1.0, blink=True):
    """Seen through the kiosk window: the lit forecourt, the dark all round it, and eyes at the edge of the light."""
    cx, cy = 540, 900; rx, ry = 560 * pool, 200 * pool
    g = cairo.RadialGradient(cx, cy, 0, cx, cy, rx); g.add_color_stop_rgba(0, *col((120, 116, 100)), .95); g.add_color_stop_rgba(.75, *col((70, 70, 62)), .7); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.save(); c.translate(cx, cy); c.scale(1, ry / rx); c.translate(-cx, -cy); c.set_source(g); c.arc(cx, cy, rx, 0, 2 * math.pi); c.fill(); c.restore()
    for x in (360, 720): pump(c, x, 960, 90, .85 * pool + .15, pool)
    c.rectangle(250, 960, 580, 14); c.set_source_rgb(*col((64, 70, 68), pool)); c.fill()
    c.rectangle(90, 260, 900, 90); c.set_source_rgb(*col((60, 66, 66), .7 + .3 * pool)); c.fill()        # canopy edge above
    rng = np.random.default_rng(14)
    for k in range(eyes_n):
        a = rng.uniform(math.pi * 1.02, math.pi * 1.98) if k % 3 else rng.uniform(-.25, .25) + (0 if k % 2 else math.pi)
        r = 1.06 + rng.uniform(0, .25) - .1 * near
        x = cx + math.cos(a) * rx * r; y = cy + math.sin(a) * ry * r * 1.25 - 20
        s = (8 + 14 * (y - 600) / 400) * (1 + .5 * near) * rng.uniform(.8, 1.2)
        if y < 380 or s < 3: continue
        a0 = cl((t - .3 - k * .08) / .3) * eye_a
        if blink and (t * 1.3 + k * .37) % 4 < .1: a0 = 0
        if a0: eyes(c, x, y, s, a0)

def radio(c, x, y, s, clk, t=0.0, on=1.0):
    rrect(c, x - s, y - .55 * s, 2 * s, 1.1 * s, .12 * s); shaded(c, (70, 74, 70), x - s, x + s, .9)
    for k in range(9):
        for j in range(5): dot(c, x - .8 * s + k * .1 * s, y - .25 * s + j * .12 * s, .025 * s, (24, 26, 26))
    rrect(c, x + .05 * s, y - .35 * s, .8 * s, .32 * s, .05 * s); c.set_source_rgb(*col((20, 50, 44))); c.fill()
    itext(c, clk, x + .45 * s, y - .09 * s, .22 * s, (120, 240, 200), on, True, True); glow(c, x + .45 * s, y - .2 * s, .8 * s, .2 * on, (120, 240, 200))
    c.set_source_rgb(*col((90, 96, 92))); c.set_line_width(.04 * s); c.move_to(x + .7 * s, y - .55 * s); c.line_to(x + 1.2 * s, y - 1.6 * s); c.stroke()
    if on: hum(c, x - .4 * s, y - .1 * s, t, .7, .6 * s, .9, (200, 220, 210))

def hum(c, x, y, t, a=1.0, r0=40, sp=1.0, colr=(150, 220, 205)):
    for k in range(3):
        r = ((t * .55 * sp + k / 3) % 1)
        c.new_path(); c.arc(x, y, r0 + 160 * r, math.pi - .7, math.pi + .7); c.set_source_rgba(*col(colr), .35 * a * (1 - r)); c.set_line_width(5); c.stroke()

def torch_prop(c, x, y, s, rot=0.0, on=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    rrect(c, -s, -.18 * s, 1.5 * s, .36 * s, .1 * s); shaded(c, (40, 44, 48), -s, .5 * s, .9)
    poly(c, [(.5 * s, -.18 * s), (.5 * s, .18 * s), (s, .3 * s), (s, -.3 * s)], (60, 64, 68))
    c.rectangle(.98 * s, -.3 * s, .06 * s, .6 * s); c.set_source_rgb(*col(LAMPC if on else (120, 130, 130))); c.fill()
    c.restore()

def coins(c, x, y, t):
    for k, (dx, dy) in enumerate(((0, 0), (46, 10), (90, -4), (24, -22))):
        oval(c, x + dx, y + dy, 26, 11, (180, 150, 80)); oval(c, x + dx, y + dy - 3, 22, 8, (214, 184, 110))
    for k in range(5):           # water running off them
        q = ((t * .5 + k * .23) % 1)
        oval(c, x - 20 + k * 30, y + 26 + q * 6, 10 + 8 * q, 4, (120, 150, 160), .5)
    c.new_path(); c.move_to(x - 40, y + 30); c.curve_to(x, y + 40, x + 100, y + 36, x + 150, y + 26); c.set_source_rgba(*col((110, 140, 150)), .35); c.set_line_width(10); c.stroke()

def wetman(c, x, y, h, t, L=1.0, ey=0.0, colr=(6, 9, 11), rim=.2):
    walker(c, x, y, h, 0, 0, t, colr=colr, kind=0, rim=rim * L)
    for k in range(7):        # drips off his coat
        q = ((t * .9 + k * .31) % 1); dx = (-.17 + .055 * k) * h
        dot(c, x + dx, y - .3 * h + q * .2 * h, .006 * h, (130, 160, 170), .6 * (1 - q))
    if ey: eyes(c, x, y - .9 * h, .03 * h, ey)

# ---------- the phone ----------
def weather(clock, rise, sub="Clear · 3°", glitch=0.0, red=False, tmid=None, rise2=None, shadow=0.0):
    def scr(c, w, h, t):
        vgrad(c, 0, h, (14, 26, 40), (6, 10, 16))
        itext(c, clock, 50, 66, 30, (230, 236, 240)); itext(c, "▮▮▮", w - 120, 66, 22, (230, 236, 240))
        itext(c, "Port Solace", w / 2, 180, 48, (236, 242, 244), 1, True, True)
        itext(c, "Monday 21 December", w / 2, 228, 28, (160, 176, 186), 1, False, True)
        dot(c, w / 2, 360, 70, (200, 210, 214)); dot(c, w / 2 + 30, 340, 64, (14, 22, 34))                 # a crescent moon
        itext(c, sub, w / 2, 500, 34, (200, 212, 220), 1, False, True)
        rrect(c, 34, 560, w - 68, 360, 34); c.set_source_rgba(1, 1, 1, .08); c.fill()
        itext(c, "SUNRISE", w / 2, 640, 32, (170, 186, 196), 1, True, True)
        r = rise
        if tmid is not None and rise2 is not None and t > tmid: r = rise2
        jit = glitch and (tmid is not None and abs(t - tmid) < .45)
        colr = RED2 if (red and r == rise2) or (red and rise2 is None) else (250, 214, 130)
        if jit:
            for k in range(5):
                c.save(); c.rectangle(0, 670 + k * 34, w, 34); c.clip(); itext(c, rise if k % 2 else rise2, w / 2 + 40 * math.sin(t * 60 + k), 800, 140, colr, .8, True, True); c.restore()
        else: itext(c, r, w / 2, 800, 140 if len(r) < 6 else 110, colr, 1, True, True)
        if colr == RED2: glow(c, w / 2, 760, 300, .25, RED2)
        itext(c, "Sunset 15:52", w / 2, 880, 28, (150, 166, 176), 1, False, True)
        rrect(c, 34, 950, w - 68, 150, 30); c.set_source_rgba(1, 1, 1, .05); c.fill()
        itext(c, "Longest night of the year", w / 2, 1040, 28, (150, 166, 176), 1, False, True)
        if shadow:                    # what the glass reflects behind me
            c.rectangle(0, 0, w, h); c.set_source_rgba(0, 0, 0, .45 * shadow); c.fill()
            for k, (ex, ey_, s) in enumerate(((.3, .22, 14), (.66, .2, 12), (.5, .1, 9), (.82, .34, 10), (.15, .4, 9))):
                eyes(c, w * ex, h * ey_, s, shadow * cl((t - 1.6 - .15 * k) / .3) if t > 1.6 else 0)
    return scr

def dark_bg(c): vgrad(c, 0, H, (6, 8, 10), (12, 15, 17))

# ---------- scenes ----------
def title(c): ad_title(c, "THE LONGEST NIGHT")

def s01(c): garage(c)
def s01d(c, t, T): pass

def s02(c): dark_bg(c)
def s02d(c, t, T): phone(c, weather("22:00", "8:14"), 540, 820, -.03, 0, t, 1.0)
def s03(c): dark_bg(c)
def s03d(c, t, T): phone(c, weather("02:00", "8:14", tmid=.9, rise2="8:40", glitch=1), 540, 820, .02, 0, t, 1.0)
def s04(c): dark_bg(c)
def s04d(c, t, T): phone(c, weather("03:00", "8:40", tmid=.9, rise2="9:30", glitch=1), 540, 820, -.02, cl((1.4 - abs(t - 1.2)) / 1.4) * .4, t, 1.0)

def s05(c): kiosk_in(c, outside=lambda q, t: forecourt_view(q, t))
def s05d(c, t, T):
    glow(c, 560, 560, 420, .18, (150, 170, 170))
    wetman(c, 560, 1700, 1150, t, colr=(26, 32, 36), rim=.7)
    c.rectangle(0, 1250, W, 670); shaded(c, (70, 60, 50), 0, W, .75, edge=False)
    c.rectangle(0, 1230, W, 40); c.set_source_rgb(*col((110, 100, 86))); c.fill()
    torch_prop(c, 300, 1200, 120, -.1)
    a = cl((t - 3.4) / .3)
    if a: coins(c, 640, 1206, t)

def door_view(c, t):
    c.rectangle(90, 260, 900, 890); c.set_source_rgb(*col((2, 3, 4))); c.fill()
def s06(c):
    vgrad(c, 0, H, (40, 42, 40), (24, 26, 26))
    c.rectangle(250, 200, 580, 1400); c.set_source_rgb(*col((70, 76, 74))); c.fill()
    c.rectangle(280, 230, 520, 1370); c.set_source_rgb(*col((2, 3, 4))); c.fill()
    rrect(c, 300, 880, 40, 200, 10); c.set_source_rgb(*col((150, 156, 150))); c.fill()
    c.rectangle(0, 1600, W, 320); c.set_source_rgb(*col((30, 30, 28))); c.fill()
    itext(c, "PUSH", 540, 840, 40, (180, 186, 180), .6, True, True)
def s06d(c, t, T):
    c.save(); c.rectangle(280, 230, 520, 1370); c.clip()
    wetman(c, 560, 1640, 1300, t, .7, ey=cl((t - 2.2) / .4) * .8)
    c.restore()

def s07(c): dark_bg(c)
def s07d(c, t, T): phone(c, weather("06:00", "9:30", "Clear · 1°", tmid=.9, rise2="Unknown", glitch=1, red=True), 540, 820, .03, 0, t, 1.0)

def s08(c): kiosk_in(c, outside=None)
def s08d(c, t, T):
    radio(c, 640, 1150, 220, "08:00", t)

def s09(c): garage(c, sea=False)
def s09d(c, t, T):
    glow(c, 540, 1400, 600, .08, (90, 110, 120))

def s10(c): kiosk_in(c, outside=None)
def s10d(c, t, T):
    c.save(); c.rectangle(90, 260, 900, 890); c.clip(); forecourt_view(c, t * .6, 1.0, 14 if t > 2.4 else 0, eye_a=cl((t - 2.4) / .5) if t > 2.4 else 0); c.restore()
    c.rectangle(530, 240, 20, 930); c.set_source_rgb(*col((60, 64, 62))); c.fill()

def s11(c): kiosk_in(c, outside=None)
def s11d(c, t, T):
    c.save(); c.rectangle(90, 260, 900, 890); c.clip(); forecourt_view(c, t + 2, 1.0, 34); c.restore()
    c.rectangle(530, 240, 20, 930); c.set_source_rgb(*col((60, 64, 62))); c.fill()

def s12(c): vgrad(c, 0, H, (6, 8, 9), (10, 12, 13))
def s12d(c, t, T):
    f = 1.0
    if t > .8: f = (0 if int(t * 14) % 3 == 0 else 1) if t < 2.4 else 0
    garage(c, on=(f, 1, 1, 1))

def s13(c): kiosk_in(c, outside=None)
def s13d(c, t, T):
    p = 1 - .22 * ease(cl((t - .4) / .6))
    c.save(); c.rectangle(90, 260, 900, 890); c.clip(); forecourt_view(c, t + 2, p, 34, near=ease(cl((t - .4) / .6)), blink=False); c.restore()
    c.rectangle(530, 240, 20, 930); c.set_source_rgb(*col((60, 64, 62))); c.fill()

def s14(c):
    vgrad(c, 0, H, (4, 5, 6), (8, 9, 10))
    c.rectangle(0, 1250, W, 670); c.set_source_rgb(*col((20, 18, 16))); c.fill()
def s14d(c, t, T):
    f = .2 if (int(t * 10) % 7 == 0 or 3.0 < t < 3.25) else 1.0
    k = (24, 27, 30)
    oval(c, 400, 1180, 150, 190, k); oval(c, 400, 900, 90, 104, k)
    c.set_source_rgb(*col(k)); c.set_line_width(50); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(470, 1080); c.line_to(600, 1050); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    torch_prop(c, 610, 1050, 70, -.15, f)
    poly(c, [(680, 1020), (680, 1060), (1080, 1200), (1080, 760)], LAMPC, .14 * f); glow(c, 690, 1040, 120, .5 * f, LAMPC)
    # the tally on the wall, lit by the beam
    for d in range(3):
        for j in range(4): c.rectangle(820 + d * 70 + j * 12, 900, 6, 90); c.set_source_rgba(*col((200, 200, 190)), .5 * f); c.fill()
    itext(c, "DAY 3", 900, 1060, 40, (200, 200, 190), .55 * f, True, True)

def s15(c): dark_bg(c)
def s15d(c, t, T): phone(c, weather("08:00", "Unknown", "Clear · 0°", red=True), 540, 820, -.02, 0, t, 1.0)

def s16(c): dark_bg(c)
def s16d(c, t, T): phone(c, weather("08:00", "Unknown", "Clear · 0°", tmid=1.2, rise2="NEVER", glitch=1, red=True, shadow=cl((t - 1.6) / .5)), 540, 820, .02, 0, t, 1.0)

B = "n14_"
S = {
 B + "00": lambda: mk(title, None, z=(1.0, 1.04, 540, 800), fog=.15, bright=1.1),
 B + "01": lambda: mk(s01, s01d, z=(1.0, 1.08, 540, 1000), key="01", fog=.3),
 B + "02": lambda: mk(s02, s02d, z=(1.0, 1.05, 540, 800), key="02", fog=.1),
 B + "03": lambda: mk(s03, s03d, z=(1.0, 1.05, 540, 800), key="03", fog=.1),
 B + "04": lambda: mk(s04, s04d, z=(1.0, 1.06, 540, 800), key="04", fog=.1),
 B + "05": lambda: mk(s05, s05d, z=(1.0, 1.06, 560, 1000), key="05", fog=.15),
 B + "06": lambda: mk(s06, s06d, z=(1.0, 1.08, 540, 700), key="06", fog=.15),
 B + "07": lambda: mk(s07, s07d, z=(1.0, 1.06, 540, 800), key="07", fog=.1),
 B + "08": lambda: mk(s08, s08d, z=(1.0, 1.06, 600, 900), key="08", fog=.15),
 B + "09": lambda: mk(s09, s09d, z=(1.08, 1.0, 540, 1000), key="09", fog=.35),
 B + "10": lambda: mk(s10, s10d, z=(1.0, 1.08, 540, 750), key="10", fog=.15),
 B + "11": lambda: mk(s11, s11d, z=(1.06, 1.16, 540, 750), key="11", fog=.15),
 B + "12": lambda: mk(s12, s12d, z=(1.0, 1.06, 540, 900), key="12", fog=.3),
 B + "13": lambda: mk(s13, s13d, z=(1.1, 1.2, 540, 750), key="13", fog=.15),
 B + "14": lambda: mk(s14, s14d, z=(1.0, 1.06, 600, 1000), key="14", fog=.15),
 B + "15": lambda: mk(s15, s15d, z=(1.0, 1.06, 540, 800), key="15", fog=.1),
 B + "16": lambda: mk(s16, s16d, z=(1.0, 1.10, 540, 760), key="16", fog=.1, fin=.3),
 B + "99": lambda: mk(ad_end, None, z=(1.0, 1.02, 540, 960), fog=.15),
}
SOUND = {"rain_default": 0.0, "waves_default": .15, "drone": 0.95,
         "rain": {}, "waves": {},
         "hits": [(B + "00", .2, 40, .5, 2, "thud")]
                 + [(B + "03", .9, 880, .04, 4, "bell"), (B + "04", .9, 880, .04, 4, "bell"), (B + "07", .9, 660, .05, 3, "bell")]
                 + [(B + "05", .2, 520, .05, 3, "bell"), (B + "05", 3.4, 1200, .03, 5, "bell")]                # shop door bell, coins
                 + [(B + "06", 2.2, 34, .5, 1.4, "thud"), (B + "10", 2.4, 32, .6, 1.2, "thud"),
                    (B + "12", 2.4, 30, .7, 1.2, "thud"), (B + "13", .4, 34, .8, 1.2, "thud"),
                    (B + "16", 1.2, 30, .9, 1.1, "thud"), (B + "16", 1.7, 28, .9, 1.1, "thud"), (B + "99", .1, 40, .4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=[f"n14_{a}" for a in sys.argv[2:]] or None, name="sheet_n14", at=(0.35, 0.93))
    else: render_episode(EPN, S, DUR, "After Dark - The Longest Night.mp4", SOUND)
