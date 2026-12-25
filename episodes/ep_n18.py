"""After Dark - The Light-Up Man. The neighbours are away for Christmas, but on Christmas night a light-up reindeer appears on their lawn. Then a light-up man, facing my window. Neither is plugged in. Every hour he is closer."""
import sys, json; sys.path.insert(0, "/home/claude/ep")
import ep_n9, ep_n10, ep_n11, ep_n13
from ep_n11 import *

EPN = "n18"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = dict(json.load(open(f"{EP}/scripts_{EPN}.json"))[EPN])
CAPT["07"] = "I texted Mrs Wren. “Did you put lights out?” She replied straight away."
CAPT["08"] = "“We don't own any lights, love.”"
ep_n9.CAPT.clear(); ep_n9.CAPT.update(CAPT)          # mk() reads its captions from ep_n9
PAD = {"01": .5, "02": .6, "03": .8, "04": .9, "05": .6, "06": .9, "07": .5, "08": 1.0, "09": .8, "10": 1.1, "11": .7, "12": .9, "13": 1.1, "14": .9, "15": 2.8}
DUR = {"n18_00": 2.8}
for k in sorted(CAPT): DUR[f"n18_{k}"] = VO[f"n18_{k}"] + PAD.get(k, .35)
DUR["n18_99"] = 3.6

WIRE = (226, 238, 236); BULB = (255, 246, 214); PALE = (214, 255, 236)
hall_door = ep_n13.hall_door; clock = ep_n13.clock

# ---------- the light-up figures ----------
def wire(c, paths, a=1.0, w=1.0, bulbs=True, colr=WIRE):
    """Glowing white wire. paths: lists of points (polylines) or ('circle', x, y, r)."""
    if a <= 0: return
    def trace(p):
        c.new_path()
        if p[0] == "circle": c.arc(p[1], p[2], p[3], 0, 2 * math.pi)
        else:
            c.move_to(*p[0])
            for q in p[1:]: c.line_to(*q)
    c.save(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_operator(cairo.OPERATOR_ADD)
    for lw, al in ((34 * w, .05), (16 * w, .12), (7 * w, .3)):
        for p in paths: trace(p); c.set_source_rgba(*col(colr), al * a); c.set_line_width(lw); c.stroke()
    c.set_operator(cairo.OPERATOR_OVER)
    for p in paths: trace(p); c.set_source_rgba(*col(colr), .95 * a); c.set_line_width(max(1.5, 3 * w)); c.stroke()
    if bulbs:     # little bulbs along the wire
        for p in paths:
            pts = [(p[1] + p[3] * math.cos(k * math.pi / 6), p[2] + p[3] * math.sin(k * math.pi / 6)) for k in range(12)] if p[0] == "circle" else p
            for j, (x, y) in enumerate(pts): dot(c, x, y, 4.5 * w, BULB, .9 * a)
    c.restore(); c.new_path()

def man_paths(x, base, h):
    u = h
    P = lambda dx, dy: (x + dx * u, base + dy * u)
    body = [P(-.03, -.83), P(-.13, -.79), P(-.16, -.5), P(-.13, -.47), P(-.105, -.7), P(-.1, -.44), P(-.09, 0), P(-.025, 0), P(0, -.4),
            P(.025, 0), P(.09, 0), P(.1, -.44), P(.105, -.7), P(.13, -.47), P(.16, -.5), P(.13, -.79), P(.03, -.83), P(-.03, -.83)]
    return [body, ("circle", x, base - .9 * u, .07 * u)]

def man(c, x, base, h, a=1.0, eye=1.0, back=False):
    """The light-up man. Tall, thin, standing very straight. Two little bulbs for eyes."""
    wire(c, man_paths(x, base, h), a, w=max(.35, h / 700))
    glow(c, x, base - .5 * h, h * .7, .12 * a, WIRE)
    if eye and not back: eyes(c, x, base - .905 * h, .028 * h, eye * a, PALE)

def reindeer(c, x, base, h, a=1.0):
    u = h; P = lambda dx, dy: (x + dx * u, base + dy * u)
    body = [P(-.32, -.55), P(-.28, -.68), P(.18, -.7), P(.3, -.62), P(.28, -.45), P(-.28, -.43), P(-.32, -.55)]
    legs = [[P(-.24, -.44), P(-.26, 0)], [P(-.14, -.44), P(-.13, 0)], [P(.14, -.45), P(.13, 0)], [P(.24, -.46), P(.26, 0)]]
    neck = [P(.22, -.66), P(.33, -.9), P(.44, -.88), P(.36, -.82), P(.3, -.62)]
    ant = [[P(.33, -.92), P(.27, -1.08), P(.2, -1.15)], [P(.29, -1.03), P(.36, -1.12)], [P(.36, -.92), P(.4, -1.07), P(.48, -1.13)], [P(.4, -1.03), P(.33, -1.12)]]
    tail = [P(-.32, -.6), P(-.38, -.66)]
    wire(c, [body, neck, tail] + legs + ant, a, w=max(.35, h / 700))
    glow(c, x, base - .55 * h, h * .7, .1 * a, WIRE)

def rain_lines(c, t, n=80, a=.22, seed=3, x0=0, x1=W):
    rng = np.random.default_rng(seed); c.set_line_width(2)
    for k in range(n):
        x = x0 + rng.uniform(0, x1 - x0 + 200); y = (rng.uniform(0, H) + t * 1400) % H; L = rng.uniform(30, 60)
        c.set_source_rgba(.7, .8, .82, a * rng.uniform(.4, 1)); c.move_to(x, y); c.line_to(x - .25 * L, y + L); c.stroke()

# ---------- places ----------
def two_houses(c, lamp_on=1.0):
    night(c, 1300); ground(c, 1290, snow=False)
    housef(c, 30, 1300, 500, 5, snow=False)                       # the Wrens', dark
    housef(c, 550, 1300, 500, 7, snow=False, lit=(0, 0, .8))      # mine
    for x0 in (40, 560): c.rectangle(x0, 1300, 480, 230); c.set_source_rgb(*col((18, 26, 24))); c.fill()     # front lawns
    gwall(c, 1560, 70, gate=(380, 470), snow=False)
    lamp(c, 1000, 1560, 560, lamp_on)

def street_view(c, lamp_on=1.0, lawn_glow=0.0):
    """From my front window: the Wrens' house across the side, their lawn, the pavement, my gate."""
    night(c, 900); stars(c, 400, 40)
    housef(c, 250, 900, 520, 5, snow=False)
    vgrad(c, 900, 1170, (16, 24, 22), (22, 32, 30))                # their lawn
    if lawn_glow: glow(c, 520, 1060, 520, .18 * lawn_glow, WIRE)
    gwall(c, 1190, 60, gate=(560, 640), snow=False)
    c.rectangle(0, 1190, W, 110); c.set_source_rgb(*col((40, 46, 46))); c.fill()             # pavement
    for k in range(8): c.rectangle(k * 150, 1190, 4, 110); c.set_source_rgba(0, 0, 0, .3); c.fill()
    c.rectangle(0, 1300, W, 140); c.set_source_rgb(*col((20, 24, 26))); c.fill()             # road
    lamp(c, 940, 1300, 640, lamp_on)
    vgrad(c, 1440, H, (16, 22, 20), (10, 14, 13))                   # my front garden
    gwall(c, 1520, 100, gate=(440, 700), snow=False)

def my_window(c, t, rain=True):
    """The frame of my front window, rain running down the glass."""
    if rain:
        rng = np.random.default_rng(11)
        for k in range(26):
            x = rng.uniform(60, W - 60); y = (rng.uniform(0, H) + t * rng.uniform(40, 160)) % H; r = rng.uniform(4, 9)
            oval(c, x, y, r * .8, r, (200, 220, 220), .25); c.set_source_rgba(.8, .9, .9, .1); c.set_line_width(2); c.move_to(x, y - r); c.line_to(x, y - 6 * r); c.stroke()
    c.set_source_rgb(*col((22, 22, 21))); c.rectangle(0, 0, W, 40); c.fill(); c.rectangle(0, 0, 40, H); c.fill(); c.rectangle(W - 40, 0, 40, H); c.fill()
    c.set_source_rgba(1, 1, 1, .05); poly(c, [(80, 60), (240, 60), (80, 520)], (255, 255, 255), .05)

def phone_msgs(sent_at=0.0, typing=None, reply_at=None):
    def scr(c, w, h, t):
        vgrad(c, 0, h, (16, 20, 22), (10, 12, 14))
        c.rectangle(0, 0, w, 210); c.set_source_rgb(*col((26, 32, 34))); c.fill()
        itext(c, "‹", 30, 140, 60, (200, 210, 210)); dot(c, w / 2, 92, 40, (70, 90, 92))
        itext(c, "W", w / 2, 106, 40, (230, 236, 236), 1, True, True)
        itext(c, "Mrs Wren (No. 5)", w / 2, 182, 30, (236, 242, 240), 1, True, True)
        itext(c, "Christmas Day 09:12", w / 2, 280, 24, (140, 150, 150), 1, False, True)
        rrect(c, 30, 320, 470, 80, 30); c.set_source_rgb(*col((52, 60, 62))); c.fill()
        itext(c, "Merry Christmas love! x", 60, 372, 30, (230, 236, 236), 1, False)
        itext(c, "Today 02:41", w / 2, 480, 24, (140, 150, 150), 1, False, True)
        p = ease(cl((t - sent_at) / .3))
        if p:
            rrect(c, w - 30 - 440, 520 + 30 * (1 - p), 440, 80, 30); c.set_source_rgba(*col((40, 120, 110)), p); c.fill()
            itext(c, "Did you put lights out?", w - 445, 572 + 30 * (1 - p), 30, (240, 246, 244), p, False)
        if typing is not None and t > typing and (reply_at is None or t < reply_at):
            rrect(c, 30, 640, 130, 70, 30); c.set_source_rgb(*col((52, 60, 62))); c.fill()
            for k in range(3): dot(c, 68 + k * 28, 675, 9, (200, 210, 210), .4 + .6 * (int(t * 3 - k) % 3 == 0))
        if reply_at is not None:
            q = ease(cl((t - reply_at) / .3))
            if q:
                rrect(c, 30, 640 + 30 * (1 - q), 470, 130, 30); c.set_source_rgba(*col((52, 60, 62)), q); c.fill()
                itext(c, "We don't own any", 60, 692 + 30 * (1 - q), 32, (236, 242, 240), q, False)
                itext(c, "lights, love.", 60, 742 + 30 * (1 - q), 32, (236, 242, 240), q, False)
    return scr

def bedroom(c, L=1.0):
    vgrad(c, 0, H, (14, 17, 19), (8, 10, 11))
    c.rectangle(0, 0, W, H); c.set_source_rgba(*col((20, 24, 27)), L); c.fill()
    for k in range(9): c.rectangle(k * 130 + 40, 0, 3, 1400); c.set_source_rgba(0, 0, 0, .2); c.fill()
    c.rectangle(0, 1400, W, 520); c.set_source_rgb(*col((22, 18, 16))); c.fill()
    # curtains closed over the window, left
    c.rectangle(40, 180, 300, 620); c.set_source_rgb(*col((6, 8, 9))); c.fill()
    for k in range(6): c.rectangle(40 + k * 50, 180, 46, 640); c.set_source_rgb(*col((40 - 4 * (k % 2), 34, 44), L)); c.fill()
    c.rectangle(20, 160, 340, 24); c.set_source_rgb(*col((60, 54, 48))); c.fill()
    # headboard and bed
    rrect(c, 230, 900, 620, 420, 30); shaded(c, (52, 40, 32), 230, 850, .8 * L)
    rrect(c, 120, 1240, 840, 360, 30); shaded(c, (38, 44, 58), 120, 960, .85 * L)
    rrect(c, 300, 1180, 480, 110, 40); c.set_source_rgb(*col((70, 76, 86), .8 * L)); c.fill()
    # bedside clock
    c.rectangle(780, 1180, 200, 220); c.set_source_rgb(*col((30, 24, 20))); c.fill()

def me_in_bed(c, wide=0.0):
    k = (6, 7, 8)
    oval(c, 540, 1180, 190, 200, k)                       # shoulders hunched, duvet pulled up
    oval(c, 540, 930, 100, 115, k)                        # head
    rrect(c, 300, 1150, 480, 200, 60); c.set_source_rgb(*col((46, 52, 66))); c.fill()     # the duvet up to my chin
    for sg in (-1, 1): oval(c, 540 + sg * 34, 925, 13, 9 + 6 * wide, (230, 236, 232), .9)
    for sg in (-1, 1): dot(c, 540 + sg * 34, 926, 5, (10, 10, 10))

# ---------- scenes ----------
def title(c): ad_title(c, "THE LIGHT-UP MAN")

def s01(c): two_houses(c)
def s01d(c, t, T): rain_lines(c, t, 70, .16)

def s02(c): dark_bg(c)
def dark_bg(c): vgrad(c, 0, H, (6, 8, 10), (12, 15, 17))
def s02d(c, t, T):
    a = ease(cl((t - 1.8) / 1.2))
    street_view(c, 1.0, a); reindeer(c, 380, 1110, 230, a); rain_lines(c, t, 50, .12); my_window(c, t)
    clock(c, 120, 150, "01:00", .85)

def s03(c):
    vgrad(c, 0, H, (8, 12, 13), (16, 22, 20)); c.rectangle(0, 1450, W, 470); c.set_source_rgb(*col((14, 20, 18))); c.fill()
    for k in range(240):
        rng = np.random.default_rng(k); x = rng.uniform(0, W); y = 1450 + rng.uniform(0, 470)
        c.set_source_rgba(*col((40, 60, 50)), .6); c.set_line_width(3); c.move_to(x, y); c.line_to(x + rng.uniform(-6, 6), y - rng.uniform(10, 30)); c.stroke()
def s03d(c, t, T):
    reindeer(c, 430, 1460, 880, .9 + .1 * math.sin(t * 2)); rain_lines(c, t, 110, .22)
    glow(c, 480, 1450, 500, .08, WIRE)

def s04d(c, t, T):
    street_view(c, 1.0, 1.0); reindeer(c, 330, 1110, 230)
    a = ease(cl((t - 1.4) / 1.0))
    man(c, 690, 1120, 330, a, eye=cl((t - 4.5) / .6))
    rain_lines(c, t, 50, .12); my_window(c, t); clock(c, 120, 150, "02:00", .85)

def s05(c): s03(c)
def s05d(c, t, T):
    man(c, 560, 1480, 1000, .85, eye=0.0)
    f = .95 + .05 * math.sin(t * 7); sx = 360 + 160 * ease(cl((t - .4) / 2.2))
    poly(c, [(80, 1920), (200, 1920), (sx + 220, 1500), (sx - 140, 1420)], (255, 236, 180), .14 * f)
    glow(c, sx + 40, 1460, 280, .35 * f, (255, 226, 160))
    rain_lines(c, t, 90, .2)

def s06(c): vgrad(c, 0, H, (6, 9, 10), (12, 16, 16))
def s06d(c, t, T):
    hx, hy, r = 540, 760, 300
    wire(c, [("circle", hx, hy, r), [(hx - 60, hy + r), (hx - 60, hy + r + 120), (hx - 380, hy + r + 200), (hx - 420, hy + 900)],
             [(hx + 60, hy + r), (hx + 60, hy + r + 120), (hx + 380, hy + r + 200), (hx + 420, hy + 900)]], .9, w=1.6)
    rng = np.random.default_rng(5)
    for k in range(9):      # raindrops creeping down the wire
        ang = rng.uniform(0, 2 * math.pi) + t * .15 * rng.uniform(.5, 1.5)
        oval(c, hx + r * math.cos(ang), hy + r * math.sin(ang) + 10, 7, 10, (200, 230, 230), .7)
    e = ease(cl((t - 2.2) / .8))
    eyes(c, hx, hy - 20, 95 * (.6 + .4 * e), .25 + .75 * e, PALE)

def s07(c): dark_bg(c)
def s07d(c, t, T): phone(c, phone_msgs(sent_at=.6, typing=3.8), 540, 830, -.03, t=t, s=1.12)
def s08d(c, t, T): phone(c, phone_msgs(sent_at=-1, typing=-1, reply_at=.05), 540, 830, -.03, t=t, buzz=cl(.4 - t), s=1.12)

def s09d(c, t, T):
    street_view(c, 1.0, .5)
    man(c, 600, 1290, 440, 1.0, eye=1.0)
    rain_lines(c, t, 50, .12); my_window(c, t); clock(c, 120, 150, "03:00", .85)

def s10d(c, t, T):
    street_view(c, 1.0, .3)
    man(c, 570, 1540, 860, 1.0, eye=1.0)
    rain_lines(c, t, 50, .12); my_window(c, t); clock(c, 120, 150, "03:30", .85)

def s11(c): dark_bg(c)
def s11d(c, t, T):
    night(c, 1300); ground(c, 1290, snow=False)
    offs = [cl((t - .8) / .2), cl((t - 2.0) / .2), cl((t - 3.1) / .2)]
    housef(c, 200, 1300, 680, 7, snow=False, lit=(1 - offs[1], 1 - offs[2], 1 - offs[0]))
    c.rectangle(0, 1300, W, 300); c.set_source_rgb(*col((16, 22, 20))); c.fill()
    man(c, 330, 1600, 640, 1.0, back=True)
    gwall(c, 1560, 100, gate=(200, 460), snow=False)
    rain_lines(c, t, 60, .14)

def s12d(c, t, T):
    off = cl((t - .7) / .15)
    street_view(c, 1 - off, .2)
    c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .55 * off); c.fill()
    man(c, 570, 1540, 860, 1.0, eye=1.0)
    rain_lines(c, t, 50, .1 * (1 - .5 * off)); my_window(c, t)

def s13(c): hall_door(c)
def s13d(c, t, T):
    a = .5 + .5 * ease(cl((t - 1.0) / 1.5))
    c.rectangle(340, 270, 400, 200); c.set_source_rgba(*col(WIRE), .35 * a); c.fill()         # white glow through the frosted glass
    glow(c, 540, 370, 380, .4 * a, WIRE)
    rrect(c, 436, 852, 208, 26, 4); c.set_source_rgba(*col(WIRE), .8 * a); c.fill(); glow(c, 540, 865, 260, .35 * a, WIRE)   # and the letterbox
    poly(c, [(250, 1540), (830, 1540), (1000, 1920), (80, 1920)], WIRE, .06 * a)
    clock(c, 120, 150, "04:00", .85)

def s14(c): bedroom(c, .8)
def s14d(c, t, T):
    me_in_bed(c, .3); clock(c, 790, 1190, "04:40", .8)

def s15(c): bedroom(c, .8)
def s15d(c, t, T):
    a = ease(cl((t - .3) / 3.0))
    glow(c, 540, 700, 1100, .3 * a, WIRE)
    man(c, 540, 1460, 1150, a, eye=cl((t - 4.6) / .5))
    me_in_bed(c, .2 + .8 * cl((t - 2) / 2)); clock(c, 790, 1190, "04:44", .8)

B = "n18_"
S = {
 B + "00": lambda: mk(title, None, z=(1.0, 1.04, 540, 800), fog=.15, bright=1.1),
 B + "01": lambda: mk(s01, s01d, z=(1.0, 1.06, 540, 1000), key="01", fog=.25),
 B + "02": lambda: mk(s02, s02d, z=(1.0, 1.08, 450, 1000), key="02", fog=.15),
 B + "03": lambda: mk(s03, s03d, z=(1.0, 1.06, 540, 950), key="03", fog=.15),
 B + "04": lambda: mk(s02, s04d, z=(1.0, 1.12, 600, 1000), key="04", fog=.15),
 B + "05": lambda: mk(s05, s05d, z=(1.0, 1.05, 540, 1100), key="05", fog=.15),
 B + "06": lambda: mk(s06, s06d, z=(1.0, 1.12, 540, 760), key="06", fog=.1),
 B + "07": lambda: mk(s07, s07d, z=(1.0, 1.04, 540, 760), key="07", fog=.05),
 B + "08": lambda: mk(s07, s08d, z=(1.04, 1.1, 540, 700), key="08", fog=.05),
 B + "09": lambda: mk(s02, s09d, z=(1.0, 1.06, 600, 1100), key="09", fog=.15),
 B + "10": lambda: mk(s02, s10d, z=(1.0, 1.08, 570, 900), key="10", fog=.15),
 B + "11": lambda: mk(s11, s11d, z=(1.0, 1.04, 540, 1000), key="11", fog=.2),
 B + "12": lambda: mk(s02, s12d, z=(1.0, 1.06, 570, 900), key="12", fog=.15),
 B + "13": lambda: mk(s13, s13d, z=(1.0, 1.08, 540, 700), key="13", fog=.15),
 B + "14": lambda: mk(s14, s14d, z=(1.0, 1.05, 540, 1000), key="14", fog=.15),
 B + "15": lambda: mk(s15, s15d, z=(1.0, 1.1, 540, 900), key="15", fog=.1, fin=.3),
 B + "99": lambda: mk(ad_end, None, z=(1.0, 1.02, 540, 960), fog=.15),
}
SOUND = {"rain_default": 0.12, "waves_default": .05, "drone": 0.95,
         "rain": {B + "01": .6, B + "03": .7, B + "05": .7, B + "11": .5}, "waves": {},
         "hits": [(B + "00", .2, 40, .5, 2, "thud"), (B + "02", 1.8, 1400, .03, 10, "bell"), (B + "04", 1.4, 1250, .04, 10, "bell"),
                  (B + "06", 2.2, 30, .6, 1.5, "thud"), (B + "07", .6, 1800, .03, 14, "bell"), (B + "08", .05, 1600, .04, 12, "bell"),
                  (B + "08", .3, 34, .6, 1.5, "thud"), (B + "10", .2, 30, .7, 1.4, "thud"), (B + "11", .8, 200, .1, 30, "thud"),
                  (B + "11", 2.0, 200, .1, 30, "thud"), (B + "11", 3.1, 200, .1, 30, "thud"), (B + "12", .7, 26, .8, 1.5, "thud"),
                  (B + "13", 1.0, 70, .5, 3, "thud"), (B + "15", 4.6, 26, .9, 1.4, "thud"), (B + "99", .1, 40, .4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=[f"n18_{a}" for a in sys.argv[2:]] or None, name="sheet_n18", at=(0.35, 0.93))
    else: render_episode(EPN, S, DUR, "After Dark - The Light-Up Man.mp4", SOUND)
