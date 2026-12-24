"""After Dark - The Snow Globe. On Christmas Eve a snow globe of Port Solace turns up on the doorstep, with our house inside and my window lit. Shake it and it snows here. Then something shakes us."""
import sys, json; sys.path.insert(0, "/home/claude/ep")
import ep_n9, ep_n10, ep_n11, ep_n13
from ep_n11 import *

EPN = "n17"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = dict(json.load(open(f"{EP}/scripts_{EPN}.json"))[EPN])
ep_n9.CAPT.clear(); ep_n9.CAPT.update(CAPT)          # mk() reads its captions from ep_n9
PAD = {"01": .5, "02": .7, "03": .9, "04": .9, "05": .6, "06": .6, "07": .9, "08": .5, "09": .9, "10": 1.0, "11": .8, "12": .6, "13": .9, "14": .7, "15": 1.2, "16": 2.8}
DUR = {"n17_00": 2.8}
for k in sorted(CAPT): DUR[f"n17_{k}"] = VO[f"n17_{k}"] + PAD.get(k, .35)
DUR["n17_99"] = 3.6

GLASS = (150, 190, 200); BRASS = (150, 120, 60); BASEW = (70, 46, 30); LIT = (240, 196, 112); SNOW = (226, 232, 232)
PALE = (214, 255, 236)

# ---------- snow ----------
def snowfall(c, t, x0, y0, x1, y1, n=120, speed=120, seed=1, a=.85, up=0.0, swirl=0.0, cx=None, cy=None, size=(2, 6)):
    """Flakes falling in a box. up > 0 sends them upwards; swirl spins them round (cx, cy)."""
    rng = np.random.default_rng(seed); w = x1 - x0; h = y1 - y0
    for k in range(n):
        bx = rng.uniform(0, w); by = rng.uniform(0, h); sp = rng.uniform(.6, 1.4); r = rng.uniform(*size); ph = rng.uniform(0, 6.3)
        v = speed * sp * (1 - 2 * up)
        y = (by + t * v) % h; x = (bx + 18 * math.sin(t * 1.3 + ph)) % w
        if swirl and cx is not None:
            dx = x0 + x - cx; dy = y0 + y - cy; ang = swirl * t * (1.5 + sp) / (1 + .004 * math.hypot(dx, dy))
            ca, sa = math.cos(ang), math.sin(ang); px = cx + dx * ca - dy * sa; py = cy + dx * sa + dy * ca
        else: px = x0 + x; py = y0 + y
        dot(c, px, py, r, SNOW, a * rng.uniform(.5, 1))

# ---------- the little town inside the globe ----------
def mini_lighthouse(c, x, base, h):
    poly(c, [(x - .12 * h, base), (x - .07 * h, base - h), (x + .07 * h, base - h), (x + .12 * h, base)], (200, 200, 196))
    for k in range(3): poly(c, [(x - .115 * h + k * .016 * h, base - (.15 + .3 * k) * h), (x - .1 * h + k * .016 * h, base - (.27 + .3 * k) * h),
                                (x + .1 * h - k * .016 * h, base - (.27 + .3 * k) * h), (x + .115 * h - k * .016 * h, base - (.15 + .3 * k) * h)], (170, 40, 46))
    c.rectangle(x - .08 * h, base - 1.16 * h, .16 * h, .16 * h); c.set_source_rgb(*col((236, 214, 150))); c.fill()
    poly(c, [(x - .11 * h, base - 1.16 * h), (x, base - 1.3 * h), (x + .11 * h, base - 1.16 * h)], (40, 44, 44))

def mini_house(c, x, base, w, h, colr, lit=0.0, roofc=(46, 50, 52), attic=True):
    c.rectangle(x - w / 2, base - h, w, h); shaded(c, colr, x - w / 2, x + w / 2, .9, edge=False)
    poly(c, [(x - w * .58, base - h), (x, base - h - .5 * w), (x + w * .58, base - h)], roofc)
    for r in range(2):
        for k in range(2):
            c.rectangle(x - w * .32 + k * w * .4, base - h + h * (.16 + .42 * r), w * .24, h * .24); c.set_source_rgb(*col((24, 28, 30))); c.fill()
    if attic:
        wx, wy, ww = x - w * .12, base - h - .3 * w, w * .24
        c.rectangle(wx, wy, ww, ww * .9); c.set_source_rgb(*col(LIT if lit else (24, 28, 30))); c.fill()
        if lit: glow(c, x, wy + ww * .45, w * .9, .45 * lit, LIT)

def mini_town(c, cx, cy, r, lit=1.0):
    """The scene inside the dome, centred on (cx, cy), radius r. Our house in the middle."""
    base = cy + .45 * r
    vgrad(c, cy - r, cy + r, (20, 34, 40), (40, 58, 62))
    for k in range(20): dot(c, cx + (k * 37 % 160 - 80) / 80 * r * .8, cy - r * (.3 + .5 * ((k * 53) % 10) / 10), 1.5, (200, 220, 220), .5)
    c.rectangle(cx - r, base + .08 * r, 2 * r, .6 * r); c.set_source_rgb(*col((18, 30, 38))); c.fill()                    # harbour water
    for k in range(5): c.rectangle(cx - r + k * .4 * r, base + .14 * r + k % 2 * .06 * r, .2 * r, 3); c.set_source_rgba(*col(GLASS), .4); c.fill()
    mini_lighthouse(c, cx - .62 * r, base + .08 * r, .5 * r)
    poly(c, [(cx - r, base + .1 * r), (cx - .5 * r, base + .02 * r), (cx - .4 * r, base + .1 * r)], (40, 44, 46))          # rocks
    houses = [(-.32, .2, .34, (96, 110, 120)), (-.1, .22, .44, (120, 100, 92)), (.13, .22, .38, (90, 112, 104)), (.35, .2, .3, (110, 104, 120))]
    for k, (dx, w, h, cc) in enumerate(houses):
        mini_house(c, cx + dx * r, base, w * r, h * r, cc, lit=lit if k == 1 else 0.0)
    c.rectangle(cx - r, base, 2 * r, .1 * r); c.set_source_rgb(*col(SNOW, .8)); c.fill()                                 # snowy ground
    for dx in (-.21, .03, .25): oval(c, cx + dx * r, base - .005 * r, .1 * r, .02 * r, SNOW, .9)

def globe(c, cx, cy, r, t, lit=1.0, snow=0.0, swirl=0.0, jig=0.0, label=True):
    """A snow globe. (cx, cy) is the centre of the glass ball."""
    jx = jig * 10 * math.sin(t * 31); jy = jig * 6 * math.sin(t * 27 + 1)
    cx += jx; cy += jy
    # the base
    bt = cy + .78 * r
    poly(c, [(cx - .72 * r, bt), (cx + .72 * r, bt), (cx + .9 * r, bt + .55 * r), (cx - .9 * r, bt + .55 * r)], BASEW)
    c.save(); poly(c, [(cx - .72 * r, bt), (cx + .72 * r, bt), (cx + .9 * r, bt + .55 * r), (cx - .9 * r, bt + .55 * r)], BASEW, 0)
    c.restore()
    rrect(c, cx - .95 * r, bt + .5 * r, 1.9 * r, .14 * r, .04 * r); shaded(c, (54, 36, 24), cx - .95 * r, cx + .95 * r, .9, edge=False)
    if label:
        rrect(c, cx - .42 * r, bt + .17 * r, .84 * r, .22 * r, .03 * r); shaded(c, BRASS, cx - .42 * r, cx + .42 * r, .9, edge=False)
        itext(c, "PORT SOLACE", cx, bt + .32 * r, .1 * r, (40, 30, 14), 1, True, True)
    # the ball
    c.save(); c.new_path(); c.arc(cx, cy, r, 0, 2 * math.pi); c.clip()
    mini_town(c, cx, cy, r, lit)
    if snow: snowfall(c, t, cx - r, cy - r, cx + r, cy + r, int(90 * snow), 50, 7, .9, swirl=swirl, cx=cx, cy=cy, size=(.008 * r, .02 * r))
    else:
        rng = np.random.default_rng(4)
        for k in range(40): oval(c, cx + rng.uniform(-.8, .8) * r, cy + .5 * r + rng.uniform(-.02, .03) * r, .02 * r, .008 * r, SNOW, .8)   # settled snow
    c.restore()
    c.new_path(); c.arc(cx, cy, r, 0, 2 * math.pi); c.set_source_rgba(*col(GLASS), .5); c.set_line_width(max(2, .015 * r)); c.stroke()
    c.new_path(); c.arc(cx, cy, r * .86, math.pi * 1.08, math.pi * 1.42); c.set_source_rgba(1, 1, 1, .35); c.set_line_width(.05 * r); c.stroke()
    c.new_path(); c.arc(cx, cy, r * .9, math.pi * .1, math.pi * .22); c.set_source_rgba(1, 1, 1, .2); c.set_line_width(.025 * r); c.stroke()
    c.new_path()

# ---------- places ----------
def dark_bg(c): vgrad(c, 0, H, (6, 8, 10), (12, 15, 17))

def doorstep(c):
    vgrad(c, 0, H, (14, 18, 20), (24, 30, 32))
    c.rectangle(0, 0, W, 1380); c.set_source_rgb(*col((30, 36, 37))); c.fill()
    rng = np.random.default_rng(2)
    for r in range(32):
        for k in range(8): c.rectangle(k * 150 - 70 * (r % 2), r * 43, 142, 36); c.set_source_rgba(*col((44, 50, 48)), rng.uniform(.2, .5)); c.fill()
    c.rectangle(300, 260, 480, 1120); c.set_source_rgb(*col((16, 22, 24))); c.fill()                   # door frame
    rrect(c, 330, 290, 420, 1090, 8); shaded(c, (30, 52, 54), 330, 750, .8)                             # door
    for k in range(2):
        for j in range(2): rrect(c, 370 + k * 190, 340 + j * 520, 150, 440, 6); c.set_source_rgba(0, 0, 0, .25); c.fill()
    dot(c, 700, 840, 14, BRASS); rrect(c, 470, 760, 140, 36, 6); c.set_source_rgb(*col(BRASS, .8)); c.fill()   # knob, letterbox
    c.rectangle(240, 1380, 600, 80); c.set_source_rgb(*col((60, 62, 60))); c.fill()                     # step
    c.rectangle(0, 1460, W, 460); c.set_source_rgb(*col((18, 20, 20))); c.fill()
    glow(c, 540, 220, 500, .35, LIT); rrect(c, 500, 150, 80, 100, 14); c.set_source_rgb(*col((250, 220, 150))); c.fill()   # porch light

def parcel(c, x, y, s, open_=0.0):
    rrect(c, x - s / 2, y - .7 * s, s, .7 * s, 6); shaded(c, (150, 116, 74), x - s / 2, x + s / 2, .9)
    c.set_source_rgb(*col((210, 200, 170))); c.set_line_width(5)
    c.move_to(x, y - .7 * s); c.line_to(x, y); c.stroke(); c.move_to(x - s / 2, y - .38 * s); c.line_to(x + s / 2, y - .38 * s); c.stroke()
    oval(c, x - 18, y - .72 * s, 22, 12, (210, 200, 170), 1, .5, 5); oval(c, x + 18, y - .72 * s, 22, 12, (210, 200, 170), 1, -.5, 5)

def bedroom(c, L=1.0, sill_globe=False, t=0.0, tilt=0.0, slide=0.0, out_snow=.6, up=0.0, nosky=0.0):
    """My bedroom at night, window on the right. Drawn every frame (it tips over)."""
    c.save(); c.translate(540, 900); c.rotate(tilt); c.translate(-540, -900)
    c.rectangle(-400, -400, W + 800, H + 800); c.set_source_rgb(*col((24, 30, 34), L)); c.fill()
    for k in range(14): c.rectangle(-400 + k * 140, -400, 4, H + 800); c.set_source_rgba(0, 0, 0, .15); c.fill()    # wallpaper stripes
    c.rectangle(-400, 1420, W + 800, 900); c.set_source_rgb(*col((30, 24, 22), L)); c.fill()                         # floor
    # the window
    wx, wy, ww, wh = 520, 300, 460, 640
    c.rectangle(wx, wy, ww, wh)
    if nosky:
        c.set_source_rgb(*col((4, 6, 8))); c.fill()
    else:
        vgrad(c, wy, wy + wh, (40, 52, 58), (60, 72, 76), wx, wx + ww)
        c.save(); c.rectangle(wx, wy, ww, wh); c.clip()
        for k in range(4): c.rectangle(wx + k * 120 - 20, wy + 430 - 40 * (k % 2), 100, 260); c.set_source_rgb(*col((30, 38, 42))); c.fill()   # houses opposite
        glow(c, wx + 300, wy + 420, 200, .25, LIT)                                                                     # street lamp
        if out_snow: snowfall(c, t, wx, wy, wx + ww, wy + wh, int(160 * out_snow), 140, 3, .9, up=up)
        c.restore()
    c.save(); c.rectangle(wx, wy, ww, wh); c.clip()
    if nosky:   # the curved glass of the dome: faint bent highlights
        for k in range(3):
            c.new_path(); c.arc(wx + ww * 1.6, wy + wh * .5, 700 + k * 90, math.pi * .78, math.pi * 1.22)
            c.set_source_rgba(*col(GLASS), .25 * nosky / (k + 1)); c.set_line_width(14 - 3 * k); c.stroke()
    c.restore()
    c.set_source_rgb(*col((70, 70, 66), L)); c.set_line_width(22); c.rectangle(wx, wy, ww, wh); c.stroke()
    c.set_line_width(12); c.move_to(wx + ww / 2, wy); c.line_to(wx + ww / 2, wy + wh); c.stroke(); c.move_to(wx, wy + wh / 2); c.line_to(wx + ww, wy + wh / 2); c.stroke()
    rrect(c, wx - 40, wy + wh, ww + 80, 40, 6); shaded(c, (90, 86, 78), wx - 40, wx + ww + 40, L)                    # sill
    # pictures on the wall (slide down when the house tips)
    for k, (px, py) in enumerate([(110, 380), (300, 520)]):
        dy = slide * (900 - k * 120) * (1 + .3 * k)
        c.save(); c.translate(px + 60, py + 70 + dy); c.rotate(slide * (.6 - k)); c.translate(-px - 60, -py - 70 - dy)
        rrect(c, px, py + dy, 120, 140, 4); shaded(c, (80, 62, 44), px, px + 120, L)
        c.rectangle(px + 14, py + dy + 14, 92, 112); c.set_source_rgb(*col((50, 60, 62), L)); c.fill()
        c.restore()
    # bed
    rrect(c, -40, 1180, 500, 300, 20); shaded(c, (40, 46, 60), -40, 460, L)
    rrect(c, -40, 1110, 200, 110, 30); c.set_source_rgb(*col((70, 76, 86), L)); c.fill()
    rrect(c, 440, 1080, 40, 420, 8); c.set_source_rgb(*col((50, 38, 30), L)); c.fill()
    c.restore()

def moon_beam(c): poly(c, [(520, 300), (980, 300), (900, 1700), (100, 1700)], (150, 190, 200), .05)

def clock(c, txt, x=220, y=1000):
    rrect(c, x - 80, y - 44, 160, 88, 10); c.set_source_rgb(*col((6, 8, 8))); c.fill()
    itext(c, txt, x, y + 20, 50, (220, 60, 60), 1, True, True)

def my_hand(c, x, y, s, up=0.0, colr=(8, 10, 11)):
    """A silhouette of my hand, palm out, coming up from the bottom."""
    c.save(); c.translate(x, y - up * s * .8)
    c.set_source_rgb(*col(colr)); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_width(.62 * s); c.move_to(0, 2 * s); c.line_to(0, .3 * s); c.stroke()                 # arm and palm
    for k, (dx, L) in enumerate([(-.28, .9), (-.09, 1.1), (.1, 1.05), (.27, .85)]):
        c.set_line_width(.16 * s); c.move_to(dx * s, .1 * s); c.line_to(dx * s * 1.15, -L * s * .75); c.stroke()
    c.set_line_width(.17 * s); c.move_to(-.3 * s, .45 * s); c.line_to(-.6 * s, .05 * s); c.stroke()     # thumb
    c.set_line_cap(cairo.LINE_CAP_BUTT); c.restore()

def tiny_window(c, t, hand=0.0):
    """Very close on the little lit attic window: a tiny figure holding a tiny globe."""
    vgrad(c, 0, H, (50, 48, 52), (70, 70, 74))
    c.rectangle(0, 0, W, H); c.set_source_rgb(*col((96, 104, 112))); c.fill()                          # painted wall of the toy house
    for k in range(30): c.rectangle(0, k * 64, W, 4); c.set_source_rgba(0, 0, 0, .12); c.fill()
    wx, wy, ww, wh = 210, 260, 660, 900
    c.rectangle(wx, wy, ww, wh); c.set_source_rgb(*col(LIT)); c.fill(); glow(c, 540, 700, 700, .4, LIT)
    # the tiny figure, from behind the glass: it's me, a silhouette
    fx, fy = 540, 1160
    oval(c, fx, fy - 250, 170, 300, (14, 14, 16)); oval(c, fx, fy - 600, 105, 125, (14, 14, 16))
    c.set_source_rgb(*col((14, 14, 16))); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(62)
    c.move_to(fx - 130, fy - 420); c.line_to(fx - 60, fy - 300); c.stroke(); c.move_to(fx + 130, fy - 420); c.line_to(fx + 60, fy - 300); c.stroke()
    if hand:     # its hand lifts to the glass
        c.move_to(fx + 140, fy - 430); c.line_to(fx + 260, fy - 430 - 300 * hand); c.stroke()
        dot(c, fx + 262, fy - 440 - 300 * hand, 46, (14, 14, 16))
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    globe(c, fx - 10, fy - 330, 64, t, 1.0, label=False)                                              # the tiny globe it holds
    # frame and glare
    c.set_source_rgb(*col((60, 50, 44))); c.set_line_width(34); c.rectangle(wx, wy, ww, wh); c.stroke()
    poly(c, [(wx + 40, wy + 30), (wx + 200, wy + 30), (wx + 60, wy + 400)], (255, 255, 255), .1)

def big_eye(c, x, y, s, a=1.0, look=0.0, blink=1.0):
    """One enormous pale eye, pressed against the glass."""
    if a <= 0: return
    glow(c, x, y, s * 1.4, .25 * a, PALE)
    h = .55 * s * blink
    c.save(); c.new_path(); c.move_to(x - s, y); c.curve_to(x - .5 * s, y - h, x + .5 * s, y - h, x + s, y)
    c.curve_to(x + .5 * s, y + h, x - .5 * s, y + h, x - s, y); c.close_path(); c.clip()
    c.rectangle(x - s, y - s, 2 * s, 2 * s); c.set_source_rgba(*col((150, 170, 166)), .85 * a); c.fill()
    ix = x + look * .2 * s
    dot(c, ix, y, .42 * s, (110, 200, 180), a); glow(c, ix, y, .5 * s, .4 * a, PALE)
    for k in range(24):
        ang = k * math.pi / 12; c.move_to(ix + .14 * s * math.cos(ang), y + .14 * s * math.sin(ang)); c.line_to(ix + .4 * s * math.cos(ang), y + .4 * s * math.sin(ang))
    c.set_source_rgba(*col((60, 130, 120)), .5 * a); c.set_line_width(3); c.stroke()
    dot(c, ix, y, .17 * s, (4, 6, 6), a); dot(c, ix - .12 * s, y - .12 * s, .05 * s, (255, 255, 255), .8 * a)
    c.restore()
    c.new_path(); c.move_to(x - s, y); c.curve_to(x - .5 * s, y - h, x + .5 * s, y - h, x + s, y)
    c.set_source_rgba(*col((20, 24, 24)), a); c.set_line_width(.05 * s); c.stroke(); c.new_path()

def giant_hands(c, cx, cy, r, a=1.0):
    """Two huge grey hands cupping the globe from either side, rim-lit by the glass."""
    HC = (30, 34, 36)
    for sg in (-1, 1):
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_source_rgba(*col(HC), a); c.set_line_width(.8 * r)
        c.move_to(cx + sg * 2.0 * r, cy + 1.9 * r); c.line_to(cx + sg * 1.3 * r, cy + .6 * r); c.stroke()      # wrist
        c.new_path(); c.arc(cx + sg * 1.18 * r, cy + .45 * r, .42 * r, 0, 2 * math.pi); c.fill()                  # palm
        for k in range(4):                                                                                      # fingers curling over the glass
            y0 = cy + (.3 - .22 * k) * r; x0 = cx + sg * 1.25 * r
            x1 = cx + sg * (.78 + .04 * k) * r; y1 = cy + (-.05 - .26 * k) * r
            c.set_source_rgba(*col(HC), a); c.set_line_width(.15 * r); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
            c.set_source_rgba(*col(GLASS), .35 * a); c.set_line_width(3); c.move_to(x0, y0 - .07 * r); c.line_to(x1, y1 - .07 * r); c.stroke()
        c.set_line_width(.16 * r); c.set_source_rgba(*col(HC), a)                                               # thumb
        c.move_to(cx + sg * 1.2 * r, cy + .7 * r); c.line_to(cx + sg * .85 * r, cy + .78 * r); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_BUTT); c.new_path()

# ---------- scenes ----------
def title(c): ad_title(c, "THE SNOW GLOBE")

def s01(c): doorstep(c)
def s01d(c, t, T): parcel(c, 540, 1400, 300); rain_lines(c, t, 60, .18)

def rain_lines(c, t, n=80, a=.22, seed=3):
    rng = np.random.default_rng(seed); c.set_line_width(2)
    for k in range(n):
        x = rng.uniform(0, W + 200); y = (rng.uniform(0, H) + t * 1400) % H; L = rng.uniform(30, 60)
        c.set_source_rgba(.7, .8, .82, a * rng.uniform(.4, 1)); c.move_to(x, y); c.line_to(x - .25 * L, y + L); c.stroke()

def table_bg(c):
    vgrad(c, 0, H, (10, 12, 13), (18, 20, 20))
    c.rectangle(0, 1240, W, 680); c.set_source_rgb(*col((34, 26, 20))); c.fill()
    for k in range(6): c.rectangle(0, 1260 + k * 60, W, 3); c.set_source_rgba(0, 0, 0, .25); c.fill()
    glow(c, 540, 700, 700, .12, GLASS)

def s02(c): table_bg(c); parcel(c, 840, 1420, 260)
def s02d(c, t, T): globe(c, 540, 700, 360, t, lit=0.0, label=True)

def s03(c): table_bg(c)
def s03d(c, t, T): globe(c, 540, 700, 360, t, lit=ease(cl((t - 2.6) / .4)))

def s04(c): dark_bg(c)
def s04d(c, t, T):
    # top half: the globe being shaken; bottom half: the real window, snowing
    sh = cl(t / .3) * cl((2.4 - t) / .3)
    globe(c, 540, 560, 300, t, 1.0, snow=1.0, swirl=1.5 * (1 - cl((t - 2.4) / 2)), jig=sh * 3)
    a = cl((t - 2.9) / .5)
    if a:
        c.rectangle(140, 1080, 800, 430); c.set_source_rgba(*col((40, 52, 58)), a); c.fill()
        c.save(); c.rectangle(140, 1080, 800, 430); c.clip()
        for k in range(6): c.rectangle(140 + k * 140, 1290 - 30 * (k % 2), 120, 240); c.set_source_rgba(*col((26, 32, 36)), a); c.fill()
        glow(c, 700, 1300, 200, .25 * a, LIT)
        snowfall(c, t, 140, 1080, 940, 1510, int(120 * a), 110, 9, .9 * a)
        c.restore()
        c.set_source_rgba(*col((70, 70, 66)), a); c.set_line_width(16); c.rectangle(140, 1080, 800, 430); c.stroke()

def s05d(c, t, T):
    bedroom(c, 1.0, t=t, out_snow=.6); moon_beam(c)
    globe(c, 750, 860, 80, t, 1.0, label=False)

def s06d(c, t, T):
    bedroom(c, .9, t=t, out_snow=2.2); clock(c, "03:00")
    globe(c, 750, 860, 80, t, 1.0, label=False)
    c.rectangle(520, 300, 460, 640); c.set_source_rgba(*col(SNOW), .25); c.fill()        # white-out

def s07(c): dark_bg(c); glow(c, 540, 760, 700, .15, GLASS)
def s07d(c, t, T):
    c.rectangle(0, 1140, W, 90); c.set_source_rgb(*col((90, 86, 78), .8)); c.fill()      # the sill, close up
    globe(c, 540, 640, 330, t, 1.0, snow=1.0, swirl=1.2, jig=cl((t - .6) / .3) * (.6 + .4 * math.sin(t * 3)))

def s08(c): dark_bg(c); glow(c, 540, 760, 700, .15, GLASS)
def s08d(c, t, T):
    globe(c, 540, 700, 380, t, 1.0, snow=.4)
    for sg in (-1, 1):       # my hands holding it
        c.set_source_rgb(*col((8, 10, 11))); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(220)
        c.move_to(540 + sg * 760, 1700); c.line_to(540 + sg * 400, 1060); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)

def s09d(c, t, T): tiny_window(c, t)
def s10d(c, t, T):
    up = ease(cl((t - 1.6) / 2.2))
    tiny_window(c, t, hand=up)
    my_hand(c, 860, 1500, 260, up)

def s11d(c, t, T):
    tl = .26 * ease(cl((t - .6) / 3.5))
    bedroom(c, .9, t=t, tilt=tl, out_snow=1.0)

def s12d(c, t, T):
    bedroom(c, .85, t=t, tilt=.26 + .03 * math.sin(t), slide=ease(cl((t - .2) / 1.4)), out_snow=1.2, up=.9)

def s13d(c, t, T):
    bedroom(c, .8, t=t, nosky=ease(cl((t - 2.4) / 1.2)), slide=1.0)

def s14(c): dark_bg(c)
def s14d(c, t, T):
    for k in range(4):
        c.new_path(); c.arc(1700, 960, 1300 + k * 120, math.pi * .8, math.pi * 1.2)
        c.set_source_rgba(*col(GLASS), .22 / (k + 1)); c.set_line_width(18 - 3 * k); c.stroke()
    snowfall(c, t, 0, 0, W, H, 60, 40, 5, .5, up=.8)
    big_eye(c, 540, 820, 520, .55 * ease(cl((t - 2.6) / 1.5)))

def s15(c): dark_bg(c)
def s15d(c, t, T):
    a = ease(cl(t / .8))
    big_eye(c, 540, 820, 560, a, look=-.4 + .4 * cl((t - 1.5) / .6), blink=1 - .9 * max(0, math.sin(cl((t - 3.0) / .3) * math.pi)))
    for k in range(3):
        c.new_path(); c.arc(1700, 960, 1300 + k * 120, math.pi * .8, math.pi * 1.2)
        c.set_source_rgba(*col(GLASS), .25 / (k + 1)); c.set_line_width(16 - 3 * k); c.stroke()

def s16(c): dark_bg(c)
def s16d(c, t, T):
    sh = cl((t - .2) / .2) * cl((2.2 - t) / .3)
    j = sh * 14
    cx = 540 + j * math.sin(t * 29); cy = 760 + j * .6 * math.sin(t * 23)
    globe(c, cx, cy, 340, t, 1.0, snow=1.0, swirl=1.6 * (1 - cl((t - 2.2) / 2)), label=True)
    giant_hands(c, cx, cy, 340, 1 - cl((t - 3.4) / .6))

B = "n17_"
S = {
 B + "00": lambda: mk(title, None, z=(1.0, 1.04, 540, 800), fog=.15, bright=1.1),
 B + "01": lambda: mk(s01, s01d, z=(1.0, 1.08, 540, 1100), key="01", fog=.2),
 B + "02": lambda: mk(s02, s02d, z=(1.0, 1.06, 540, 760), key="02", fog=.1),
 B + "03": lambda: mk(s03, s03d, z=(1.0, 1.5, 520, 760), key="03", fog=.1),
 B + "04": lambda: mk(s04, s04d, z=(1.0, 1.04, 540, 900), key="04", fog=.1),
 B + "05": lambda: mk(dark_bg, s05d, z=(1.0, 1.06, 700, 900), key="05", fog=.15),
 B + "06": lambda: mk(dark_bg, s06d, z=(1.0, 1.1, 700, 700), key="06", fog=.2),
 B + "07": lambda: mk(s07, s07d, z=(1.0, 1.06, 540, 700), key="07", fog=.1),
 B + "08": lambda: mk(s08, s08d, z=(1.0, 1.6, 545, 640), key="08", fog=.1),
 B + "09": lambda: mk(dark_bg, s09d, z=(1.0, 1.06, 540, 800), key="09", fog=.1),
 B + "10": lambda: mk(dark_bg, s10d, z=(1.0, 1.04, 540, 800), key="10", fog=.1),
 B + "11": lambda: mk(dark_bg, s11d, z=(1.0, 1.05, 540, 900), key="11", fog=.15, shake=4),
 B + "12": lambda: mk(dark_bg, s12d, z=(1.05, 1.1, 540, 900), key="12", fog=.15, shake=6),
 B + "13": lambda: mk(dark_bg, s13d, z=(1.0, 1.15, 750, 620), key="13", fog=.15),
 B + "14": lambda: mk(s14, s14d, z=(1.0, 1.06, 540, 820), key="14", fog=.2),
 B + "15": lambda: mk(s15, s15d, z=(1.0, 1.1, 540, 820), key="15", fog=.1),
 B + "16": lambda: mk(s16, s16d, z=(1.0, 1.06, 540, 800), key="16", fog=.1, fin=.3),
 B + "99": lambda: mk(ad_end, None, z=(1.0, 1.02, 540, 960), fog=.15),
}
SOUND = {"rain_default": 0.05, "waves_default": .08, "drone": 0.95,
         "rain": {B + "01": .6}, "waves": {B + "02": .2},
         "hits": [(B + "00", .2, 40, .5, 2, "thud"), (B + "03", 2.6, 1500, .04, 10, "bell"), (B + "04", .1, 60, .4, 2, "thud"),
                  (B + "07", .6, 70, .5, 3, "thud"), (B + "10", 3.4, 30, .6, 1.3, "thud"), (B + "11", .6, 36, .8, 2.5, "thud"),
                  (B + "12", .3, 60, .7, 2, "thud"), (B + "13", 2.4, 30, .6, 1.5, "thud"), (B + "14", 2.6, 28, .8, 1.5, "thud"),
                  (B + "15", .1, 26, .9, 1.4, "thud"), (B + "16", .2, 70, .8, 3, "thud"), (B + "99", .1, 40, .4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=[f"n17_{a}" for a in sys.argv[2:]] or None, name="sheet_n17", at=(0.35, 0.93))
    else: render_episode(EPN, S, DUR, "After Dark - The Snow Globe.mp4", SOUND)
