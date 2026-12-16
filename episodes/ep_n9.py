"""After Dark - The Low Tide Walk. Forty-one walk out to the drowned village. Forty-two come back."""
import sys, json; sys.path.insert(0, "/home/claude/ep")
from style2 import *

EPN = "n9"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
SCR = dict(json.load(open(f"{EP}/scripts_{EPN}.json"))[EPN])
CAPT = dict(SCR)
CAPT["02"] = "The sea took it in 1902. The church. The houses. Everybody in them."
CAPT["14"] = "“You're not on here,” he said."
CAPT["15"] = "I looked down. There was seawater, pouring out of my sleeves."
PAD = {"10": 0.15, "11": 1.3, "14": 0.9, "15": 0.8, "16": 1.9, "07": 0.6}
DUR = {f"{EPN}_00": 2.8}
for k in sorted(CAPT): DUR[f"{EPN}_{k}"] = VO[f"{EPN}_{k}"] + PAD.get(k, 0.35)
DUR[f"{EPN}_99"] = 3.6
RED = (205, 30, 46); WARM = (255, 196, 104); MOON = (205, 226, 222)
SIL = (7, 11, 13)

# ---------- helpers ----------
def cl(x, a=0.0, b=1.0): return max(a, min(b, x))
def glow(c, x, y, r, a, colr=WARM):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    for p, m in ((0, 1), (.25, .45), (.6, .12), (1, 0)): g.add_color_stop_rgba(p, *col(colr), a * m)
    c.save(); c.set_operator(cairo.OPERATOR_ADD); c.set_source(g); c.rectangle(x - r, y - r, 2 * r, 2 * r); c.fill(); c.restore()
def dot(c, x, y, r, colr, a=1.0):
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*col(colr), a); c.fill()
def oval(c, x, y, rx, ry, colr, a=1.0, rot=0.0, stroke=0):
    c.save(); c.new_path(); c.translate(x, y); c.rotate(rot); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*col(colr), a)
    if stroke: c.set_line_width(stroke); c.stroke()
    else: c.fill()
def poly(c, pts, colr, a=1.0):
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.close_path(); c.set_source_rgba(*col(colr), a); c.fill()

def lantern(c, x, y, s, t=0.0, g=1.0):
    fl = 0.9 + 0.1 * math.sin(t * 9 + x) * math.sin(t * 5.3)
    c.set_source_rgb(*col((60, 52, 40))); c.set_line_width(max(1.5, s * .07))
    c.new_path(); c.arc(x, y - s * .55, s * .3, math.pi, 2 * math.pi); c.stroke()
    rrect(c, x - s * .32, y - s * .5, s * .64, s, s * .1); c.set_source_rgb(*col((255, 222, 150), fl)); c.fill()
    c.set_source_rgb(*col((40, 34, 28)))
    c.rectangle(x - s * .4, y - s * .58, s * .8, s * .16); c.fill(); c.rectangle(x - s * .4, y + s * .42, s * .8, s * .16); c.fill()
    if s > 22: c.rectangle(x - s * .03, y - s * .45, s * .06, s * .9); c.fill()
    glow(c, x, y, s * 6, .75 * g * fl)

def walker(c, x, y, h, ph=0.0, lan=0, t=0.0, colr=SIL, kind=0, run=0.0, rim=.28):
    """Coat-and-boots silhouette. y = feet, h = height, ph = walk phase, lan = -1/1 lantern side."""
    u = h; b = abs(math.sin(ph)) * .02 * u * (1 + run)
    y0 = y - b; sw = .085 * u * (1 + 1.2 * run)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sg in (-1, 1):
        fx = x + sg * .07 * u + math.sin(ph) * sg * sw * .5; fy = y - max(0, math.sin(ph) * sg) * .08 * u * (1 + run)
        c.set_source_rgb(*col(colr)); c.set_line_width(.095 * u); c.move_to(x + sg * .06 * u, y0 - .38 * u); c.line_to(fx, fy - .04 * u); c.stroke()
        c.set_line_width(.075 * u); c.move_to(fx - .02 * u, fy - .03 * u); c.line_to(fx + .03 * u, fy - .03 * u); c.stroke()
    def body():
        c.new_path(); c.move_to(x - .10 * u, y0 - .82 * u)
        c.curve_to(x - .2 * u, y0 - .8 * u, x - .2 * u, y0 - .5 * u, x - .19 * u, y0 - .27 * u); c.line_to(x + .19 * u, y0 - .27 * u)
        c.curve_to(x + .2 * u, y0 - .5 * u, x + .2 * u, y0 - .8 * u, x + .10 * u, y0 - .82 * u); c.close_path()
    body(); c.set_source_rgb(*col(colr)); c.fill_preserve(); c.set_source_rgba(*col(MOON), rim); c.set_line_width(max(1, .008 * u)); c.stroke()
    for sg in (-1, 1):
        hx, hy = x + sg * .22 * u, y0 - .42 * u
        if lan == sg: hx, hy = x + sg * .29 * u, y0 - .56 * u
        c.set_source_rgb(*col(colr)); c.set_line_width(.075 * u); c.move_to(x + sg * .13 * u, y0 - .74 * u); c.line_to(hx, hy); c.stroke()
        if lan == sg: lantern(c, hx, hy + .1 * u, .085 * u, t, .8)
    oval(c, x, y0 - .9 * u, .082 * u, .095 * u, colr)
    if kind == 0: rrect(c, x - .095 * u, y0 - 1.0 * u, .19 * u, .09 * u, .04 * u); c.set_source_rgb(*col(colr)); c.fill(); dot(c, x, y0 - 1.01 * u, .025 * u, colr)
    elif kind == 1: oval(c, x, y0 - .87 * u, .115 * u, .13 * u, colr)
    elif kind == 2: oval(c, x, y0 - .955 * u, .13 * u, .03 * u, colr); rrect(c, x - .08 * u, y0 - 1.02 * u, .16 * u, .08 * u, .03 * u); c.fill()
    c.set_line_cap(cairo.LINE_CAP_BUTT)

def moon(c, x, y, r):
    glow(c, x, y, r * 6, .35, MOON); dot(c, x, y, r, (214, 226, 214))
    for dx, dy, q in ((-.3, -.2, .22), (.25, .3, .28), (.3, -.35, .13)): dot(c, x + dx * r, y + dy * r, q * r, (180, 196, 188), .6)

def stars(c, y1, n=90):
    rng = np.random.default_rng(8)
    for k in range(n): dot(c, rng.uniform(0, W), rng.uniform(0, y1), rng.uniform(1, 2.6), MOON, rng.uniform(.15, .6))

def house(c, x, base, w, h, colr, door=True, win=True, seed=1, lit=0.0):
    c.rectangle(x - w / 2, base - h, w, h); shaded(c, colr, x - w / 2, x + w / 2, edge=False)
    poly(c, [(x - w * .56, base - h), (x - w * .05, base - h - w * .5), (x + w * .56, base - h)], col_scale(colr, .7))
    if door: c.rectangle(x - w * .12, base - h * .5, w * .24, h * .5); c.set_source_rgb(*col((4, 6, 7))); c.fill()
    if win:
        for sg in (-1, 1):
            c.rectangle(x + sg * w * .32 - w * .09, base - h * .8, w * .18, h * .22); c.set_source_rgb(*col((4, 6, 7))); c.fill()

def spire(c, x, base, s, colr):
    c.rectangle(x - .25 * s, base - 1.5 * s, .5 * s, 1.5 * s); c.set_source_rgb(*col(colr)); c.fill()
    poly(c, [(x - .32 * s, base - 1.5 * s), (x, base - 2.7 * s), (x + .32 * s, base - 1.5 * s)], colr)
    c.rectangle(x - .012 * s, base - 2.95 * s, .03 * s, .3 * s); c.fill(); c.rectangle(x - .07 * s, base - 2.87 * s, .14 * s, .03 * s); c.fill()
    c.rectangle(x - .08 * s, base - 1.25 * s, .16 * s, .32 * s); c.set_source_rgb(*col((6, 9, 10))); c.fill()

def far_village(c, cx, base, s, colr=(26, 40, 42)):
    for dx, w, h in ((-2.6, .8, .5), (-1.7, .9, .7), (-.75, .8, .55), (1.0, .95, .65), (1.95, .8, .5), (2.75, .7, .42)):
        house(c, cx + dx * s, base, w * s, h * s, colr, win=False)
    spire(c, cx + .12 * s, base, .62 * s, colr)

def seabed(c, y0, y1=H, seed=4):
    vgrad(c, y0, y1, (58, 74, 72), (16, 22, 23))
    rng = np.random.default_rng(seed)
    for k in range(150):
        p = rng.random() ** 1.7; y = y0 + (y1 - y0) * p; w = 30 + 260 * p * rng.uniform(.4, 1); x = rng.uniform(-100, W)
        c.set_source_rgba(*col((150, 180, 176)), .05 + .12 * rng.random()); c.set_line_width(1 + 5 * p)
        c.move_to(x, y); c.curve_to(x + w * .3, y - 6 * p, x + w * .7, y + 6 * p, x + w, y); c.stroke()

def causeway(c, y0, x0=540, w0=16, w1=560, x1=540):
    poly(c, [(x0 - w0, y0), (x0 + w0, y0), (x1 + w1, H), (x1 - w1, H)], (84, 92, 84), .85)
    rng = np.random.default_rng(9)
    for k in range(26):
        p = (k / 26) ** 2; y = y0 + (H - y0) * p; w = w0 + (w1 - w0) * p; xc = x0 + (x1 - x0) * p
        c.set_source_rgba(*col((20, 26, 26)), .55); c.set_line_width(1 + 6 * p); c.move_to(xc - w, y); c.line_to(xc + w, y + rng.uniform(-3, 3)); c.stroke()
        for j in range(3):
            xx_ = xc - w + 2 * w * ((j + .5 * (k % 2) + .25) / 3.2); p2 = ((k + 1) / 26) ** 2; y2 = y0 + (H - y0) * p2
            c.move_to(xx_, y); c.line_to(xx_ + (xx_ - xc) * .06, y2); c.stroke()

def posts(c, y0, x0=540, w0=24, w1=640):
    for k in range(1, 9):
        p = (k / 9) ** 2; y = y0 + (H - y0) * p; h = 14 + 260 * p
        for sg in (-1, 1):
            x = x0 + sg * (w0 + (w1 - w0) * p); c.rectangle(x - 1 - 9 * p, y - h, 3 + 18 * p, h); c.set_source_rgb(*col((14, 18, 18))); c.fill()

def weed(c, x, y, L, t=0.0, colr=(34, 66, 50), w=8, n=1, up=False, sway=1.0):
    d = -1 if up else 1
    for k in range(n):
        a = math.sin(t * 1.1 + k * 1.7 + x * .01) * 16 * sway; xx_ = x + k * w * 1.9; l = L * (.7 + .3 * math.sin(k * 2.3 + x))
        c.move_to(xx_, y); c.curve_to(xx_ + a, y + d * l * .35, xx_ - a, y + d * l * .7, xx_ + a * .8, y + d * l)
        c.set_source_rgb(*col(colr, .8 + .25 * (k % 2))); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)

def eyes(c, x, y, s, a=1.0, colr=(214, 255, 236)):
    for sg in (-1, 1):
        oval(c, x + sg * s, y, s * .34, s * .24, colr, a); glow(c, x + sg * s, y, s * 2.2, .7 * a, (120, 230, 200))

def mk(bg, dyn=None, z=(1.0, 1.06, 540, 960), fog=0.4, key=None, bright=1.12, flick=False, shake=0, dark=None, fin=0.0):
    s, c = new_surface(); bg(c); base = surf_to_np(s)
    def frame(t, i, T):
        if dyn: np_to_surf(base, s); dyn(c, t, T); f = surf_to_np(s)[:, :, :3]
        else: f = base[:, :, :3].copy()
        f = zoom(f, z[0] + (z[1] - z[0]) * ease(t / T), z[2], z[3])
        if shake: f = cv2.warpAffine(f, np.float32([[1, 0, shake * .6 * math.sin(t * 17 + 1)], [0, 1, shake * math.sin(t * 21)]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
        f = add_fog(np.ascontiguousarray(f), t, fog, 6)
        b = bright * (dark(t, T) if dark else 1.0)
        if flick and int(t * 12) % 9 == 0: b *= .78
        f = finish(f, i, b)
        f = cv2.add(f, GRAIN[(i + 1) % 4]); f = cv2.subtract(f, GRAIN[(i + 3) % 4])
        if key:
            np_to_surf(np.dstack([f, np.zeros(f.shape[:2], np.uint8)]), s)
            caption_box(c, CAPT[key], 1620, bar=RED, alpha=min(1, t / .2), size=50)
            f = surf_to_np(s)[:, :, :3]
        if fin: f = cv2.convertScaleAbs(f, alpha=cl((T - t) / fin))
        return f
    return frame

# ---------- scenes ----------
HZ = 800
def title(c):
    ad_title(c, "THE LOW TIDE WALK")

def s01(c):
    vgrad(c, 0, HZ, (8, 14, 18), (38, 56, 58)); stars(c, 520); moon(c, 800, 330, 74)
    far_village(c, 540, HZ + 6, 92); seabed(c, HZ); causeway(c, HZ); posts(c, HZ)
    for k in range(16): c.set_source_rgba(*col(MOON), .16 - k * .009); c.set_line_width(3 + k * .5); c.move_to(800 - 50 - k * 9, HZ + 8 + k * 26); c.line_to(800 + 50 + (k * 37) % 60, HZ + 8 + k * 26); c.stroke()
def s01d(c, t, T):
    # the sea drains off toward the sides of the frame, uncovering the road
    p = ease(t / (T * .72)); 
    for sg in (-1, 1):
        x_far = 540 + sg * (0 + 470 * p); x_near = 540 + sg * (0 + 1500 * p)
        c.new_path(); c.move_to(x_far, HZ)
        n = 22
        for k in range(1, n + 1):
            q = k / n; y = HZ + (H - HZ) * q; x = x_far + (x_near - x_far) * q ** 1.3 + math.sin(q * 14 + t * 1.6 + sg) * 26 * q
            c.line_to(x, y)
        edge = c.copy_path()
        c.line_to(540 + sg * 2200, H); c.line_to(540 + sg * 2200, HZ); c.close_path()
        g = cairo.LinearGradient(0, HZ, 0, H); g.add_color_stop_rgb(0, *col((36, 58, 62))); g.add_color_stop_rgb(1, *col((8, 16, 20))); c.set_source(g); c.fill()
        c.new_path(); c.append_path(edge); c.set_source_rgba(*col((206, 228, 224)), .65); c.set_line_width(7); c.stroke()
    rng = np.random.default_rng(2)
    for k in range(60):
        q = rng.random() ** 1.5; y = HZ + 8 + (H - HZ) * q; x = rng.uniform(0, W); half = (470 + 1030 * q ** 1.3) * p + 40
        if abs(x - 540) < half: continue
        w = 20 + 130 * q; x += math.sin(t + k) * 12
        c.set_source_rgba(*col(MOON), .12 + .12 * math.sin(t * 2 + k)); c.set_line_width(1 + 4 * q); c.move_to(x, y); c.line_to(x + w, y); c.stroke()

def s02(c):
    vgrad(c, 0, H, (30, 78, 80), (5, 14, 18))
    for k, (x, w) in enumerate(((180, 60), (420, 110), (700, 80), (930, 50))):
        poly(c, [(x - w * .4, 0), (x + w * .6, 0), (x + w * 2.2 - 160, 1500), (x - w * 1.6 - 160, 1500)], (150, 220, 210), .055)
    far = (16, 44, 48); near = (10, 30, 34)
    for x, w, h in ((90, 220, 190), (990, 230, 210)): house(c, x, 1150, w, h, far)
    spire(c, 540, 1290, 270, near)
    house(c, 250, 1330, 300, 290, near); house(c, 840, 1340, 310, 270, near)
    c.new_path(); c.move_to(0, 1290); c.curve_to(300, 1250, 700, 1340, W, 1280); c.line_to(W, H); c.line_to(0, H); c.close_path(); c.set_source_rgb(*col((6, 18, 21))); c.fill()
def s02d(c, t, T):
    for k in range(13): weed(c, 20 + k * 88, 1400 + (k * 37) % 60, 150 + (k * 53) % 120, t, (12, 46, 40), 12, 2, up=True, sway=2)
    rng = np.random.default_rng(4)
    for k in range(34):
        x = rng.uniform(0, W); y = (rng.uniform(0, 1500) - t * rng.uniform(40, 120)) % 1500; dot(c, x + 8 * math.sin(t * 2 + k), y, rng.uniform(2, 7), (170, 230, 224), .3)
    for k in range(7):
        x = (k * 170 + t * 46) % (W + 200) - 100; y = 560 + 50 * math.sin(k * 2 + t * .6) + (k % 3) * 60
        oval(c, x, y, 26, 9, (8, 26, 30)); poly(c, [(x - 22, y), (x - 44, y - 11), (x - 44, y + 11)], (8, 26, 30))
    a = cl((t - .5) / .6); text_center(c, "1902", 540, 400, 210, (206, 232, 226), alpha=.85 * a)
    if t > 4.3:
        b = cl((t - 4.3) / .5) * (0 if int(t * 10) % 13 == 0 else 1)
        for x, y in ((250, 1262), (840, 1274)): eyes(c, x, y, 11, .8 * b)

def gate_bg(c):
    vgrad(c, 0, 900, (8, 14, 18), (34, 50, 52)); stars(c, 500); moon(c, 220, 300, 56)
    far_village(c, 540, 905, 46); seabed(c, 900); causeway(c, 900, w0=14, w1=430)
def gate_fg(c, opened=1.0):
    for x in (150, 930):
        c.rectangle(x - 42, 640, 84, 900); shaded(c, (46, 54, 54), x - 42, x + 42, .9)
        poly(c, [(x - 56, 640), (x, 580), (x + 56, 640)], (30, 36, 36))
    for sg, hx in ((1, 192), (-1, 888)):
        for k in range(5):
            x = hx + sg * k * 17; c.rectangle(x - 4, 800, 8, 640); c.set_source_rgb(*col((14, 18, 18))); c.fill()
        for y in (850, 1380): c.rectangle(min(hx, hx + sg * 74), y, 74, 12); c.fill()
    board(c, 300, 610, 480, 130, [("OLD ROAD GATE", 88, 62, (30, 34, 34))], post=False, base=(150, 160, 150), light=.75)
    c.set_source_rgb(*col((14, 18, 18))); c.rectangle(192, 560, 696, 22); c.fill(); c.rectangle(340, 575, 8, 40); c.fill(); c.rectangle(732, 575, 8, 40); c.fill()
def counter(c, x, y, s, val, hot=False, lab=None):
    """Hand tally counter: val may be fractional, the last digit rolls."""
    rrect(c, x - s, y - .62 * s, 2 * s, 1.24 * s, .3 * s); shaded(c, (120, 132, 130), x - s, x + s, .9)
    rrect(c, x - .84 * s, y - .4 * s, 1.68 * s, .8 * s, .08 * s); c.set_source_rgb(*col((10, 12, 12))); c.fill()
    whole = int(math.floor(val)); fr = ease((val - whole)) ; a, b = f"{whole:04d}", f"{whole + 1:04d}"
    for k in range(4):
        cx = x - .63 * s + k * .42 * s
        c.save(); c.rectangle(cx - .18 * s, y - .33 * s, .36 * s, .66 * s); c.clip()
        vgrad(c, y - .33 * s, y + .33 * s, (196, 200, 188), (150, 154, 144), cx - .18 * s, cx + .18 * s)
        colr = (190, 20, 34) if hot else (16, 20, 20)
        if a[k] == b[k] or fr == 0: text_center(c, a[k], cx, y + .22 * s, .52 * s, colr)
        else:
            text_center(c, a[k], cx, y + .22 * s - fr * .66 * s, .52 * s, colr); text_center(c, b[k], cx, y + .88 * s - fr * .66 * s, .52 * s, colr)
        c.restore()
    if lab: text_center(c, lab, x, y - .74 * s, .26 * s, (206, 222, 216))

def walter(c, x, y, h, t, lift=0.0):
    walker(c, x, y, h, 0, 0, t, colr=(20, 26, 28), kind=2, rim=.5)
    lantern(c, x - .3 * h, y - .5 * h, .12 * h, t)
def s03(c): gate_bg(c); gate_fg(c)
def s03d(c, t, T):
    n = 9
    for k in range(n):                       # line of walkers going away through the gate
        p = (k + (t * .55) % 1) / n; q = (1 - p) ** 2; y = 930 + 620 * q; h = 46 + 400 * q; x = 540 + math.sin(k * 2.4) * 50 * q
        if p > .04: walker(c, x, y, h, t * 5 + k * 1.3, 1 if k % 2 else -1, t, kind=k % 3)
    walter(c, 835, 1500, 520, t)
    counter(c, 540, 330, 190, 12 + 29 * ease(cl((t - .2) / 4.3)) if t < 4.5 else 41, lab="WALKERS OUT")

def siren_bg(c):
    vgrad(c, 0, H, (10, 16, 20), (36, 50, 52)); stars(c, 700)
    c.rectangle(516, 560, 48, 1400); shaded(c, (50, 58, 58), 516, 564)
def horn(c, x, y, s, hot=0.0):
    for sg in (-1, 1):
        poly(c, [(x + sg * .2 * s, y - .16 * s), (x + sg * 1.15 * s, y - .55 * s), (x + sg * 1.15 * s, y + .55 * s), (x + sg * .2 * s, y + .16 * s)], (104, 116, 112))
        oval(c, x + sg * 1.15 * s, y, .13 * s, .55 * s, (14, 18, 18)); oval(c, x + sg * 1.15 * s, y, .13 * s, .55 * s, (150, 164, 158), 1, 0, 5)
    rrect(c, x - .28 * s, y - .34 * s, .56 * s, .68 * s, .08 * s); shaded(c, (80, 92, 90), x - .28 * s, x + .28 * s)
    dot(c, x, y - .46 * s, .13 * s, (90, 20, 24)); 
    if hot: dot(c, x, y - .46 * s, .13 * s, (255, 60, 60), hot); glow(c, x, y - .46 * s, 3.2 * s, .9 * hot, (255, 50, 50))
def s04d(c, t, T):
    horn(c, 540, 470, 220)
    board(c, 150, 830, 780, 470, [("BE BACK", 150, 120, (24, 28, 28)), ("BEFORE THE", 270, 90, (24, 28, 28)), ("SIREN", 420, 140, (160, 24, 34))], post=False, base=(176, 184, 172), light=.85)
    x = 540 + 340 * math.sin(t * .9 - .8); glow(c, x, 1060, 620, .28)

def s05(c):
    vgrad(c, 0, 760, (8, 14, 18), (36, 54, 56)); stars(c, 450); moon(c, 820, 270, 60)
    far_village(c, 540, 768, 130, (20, 32, 34)); seabed(c, 760); causeway(c, 760, w0=40, w1=520); posts(c, 760, w0=56, w1=620)
def s05d(c, t, T):
    for k in (8, 7, 6, 5, 4, 3):
        p = k / 9; q = (1 - p) ** 1.5; y = 800 + 820 * q - t * 10 * q; h = 70 + 480 * q; x = 540 + (90 if k % 2 else -90) * (q + .15)
        walker(c, x, y, h, t * 5 + k * 1.7, 1 if k % 2 else -1, t, kind=k % 3)

def s06(c):
    vgrad(c, 0, H, (8, 14, 18), (30, 44, 44)); stars(c, 420); moon(c, 540, 260, 52)
    spire(c, 540, 1010, 150, (22, 34, 36))
    for x, b, w, h, k in ((400, 1060, 130, 130, (30, 44, 44)), (680, 1060, 130, 140, (30, 44, 44)), (250, 1180, 240, 270, (38, 54, 52)), (830, 1180, 240, 290, (38, 54, 52))): house(c, x, b, w, h, k)
    seabed(c, 1060); poly(c, [(500, 1060), (580, 1060), (860, H), (220, H)], (74, 84, 78), .8)
    for x, sg in ((20, 1), (1060, -1)):
        house(c, x, 1480, 520, 620, (48, 66, 62), win=False, door=False)
        dx = x + sg * 130; c.rectangle(dx - 75, 1030, 150, 450); c.set_source_rgb(*col((3, 5, 6))); c.fill()
        c.set_source_rgb(*col((86, 78, 62))); c.set_line_width(12); c.rectangle(dx - 75, 1030, 150, 460); c.stroke()
        poly(c, [(dx + sg * 75, 1030), (dx + sg * 150, 1070), (dx + sg * 150, 1520), (dx + sg * 75, 1480)], (70, 58, 44))
def s06d(c, t, T):
    for x, y, L in ((60, 860, 180), (180, 880, 230), (250, 866, 120), (830, 870, 210), (930, 860, 150), (1010, 880, 250), (200, 925, 90), (770, 905, 110)): weed(c, x, y, L, t, (40, 84, 60), 11, 3, sway=.4)
    for k in range(6): weed(c, (395, 700, 470, 640, 350, 745)[k], (1290, 1250, 1400, 1440, 1480, 1500)[k], 60, t, (36, 74, 54), 10, 2, up=True, sway=.3)
    x = 150 + 780 * ease(t / T); glow(c, x, 1180, 520, .5); glow(c, x, 1180, 900, .15)
    if t > T * .62:                             # someone is standing in the left doorway once the light has gone past
        a = cl((t - T * .62) / .5) * (0 if int(t * 11) % 14 == 0 else 1); eyes(c, 150, 1190, 17, a)

def s07(c):
    vgrad(c, 0, 1200, (24, 32, 30), (52, 58, 50)); vgrad(c, 1200, H, (34, 34, 28), (12, 14, 12))
    rng = np.random.default_rng(6)
    for k in range(40):
        x, y = rng.uniform(0, W), rng.uniform(0, 1150); oval(c, x, y, rng.uniform(20, 120), rng.uniform(10, 60), (20, 40, 34), .2)
    c.rectangle(380, 300, 320, 330); c.set_source_rgb(*col((8, 14, 16))); c.fill(); c.set_source_rgb(*col((84, 74, 56))); c.set_line_width(18); c.rectangle(380, 300, 320, 330); c.stroke()
    c.set_line_width(9); c.move_to(540, 300); c.line_to(540, 630); c.move_to(380, 465); c.line_to(700, 465); c.stroke()
def chair(c, x, y, s, colr=(92, 66, 42), back=True):
    c.set_source_rgb(*col(colr))
    for sg in (-1, 1): c.rectangle(x + sg * .4 * s - .06 * s, y - 1.5 * s, .12 * s, 1.5 * s + .9 * s); c.fill()
    for k in range(3): c.rectangle(x - .4 * s, y - (1.4 - k * .4) * s, .8 * s, .16 * s); c.fill()
    c.rectangle(x - .5 * s, y, 1.0 * s, .16 * s); c.fill()
def plate(c, x, y, s):
    oval(c, x, y, s, .38 * s, (212, 214, 198)); oval(c, x, y, .68 * s, .25 * s, (176, 182, 168))
    c.set_source_rgb(*col((170, 176, 170))); c.set_line_width(5)
    for sg in (-1, 1): c.move_to(x + sg * 1.25 * s, y - .25 * s); c.line_to(x + sg * 1.35 * s, y + .35 * s); c.stroke()
def s07d(c, t, T):
    for x in (90, 260, 800, 960): weed(c, x, 0, 260 + (x * 7) % 140, t, (36, 74, 54), 13, 3, sway=.4)
    pull = ease(cl((t - 4.2) / 1.7))
    chair(c, 330, 1010, 150, (70, 54, 38)); chair(c, 750, 1010, 150, (70, 54, 38))
    poly(c, [(190, 1010), (890, 1010), (1010, 1260), (70, 1260)], (118, 88, 56)); c.rectangle(70, 1260, 940, 46); c.set_source_rgb(*col((74, 54, 34))); c.fill()
    for x in (110, 930): c.rectangle(x, 1300, 44, 400); c.set_source_rgb(*col((56, 42, 28))); c.fill()
    plate(c, 360, 1062, 74); plate(c, 720, 1062, 74); plate(c, 280, 1190, 92); plate(c, 800, 1190, 92)
    lantern(c, 540, 1070, 92, t, 1.1)
    # my chair slides itself out
    cx, cy = 800 - 60 * pull, 1330 + 70 * pull
    chair(c, 280, 1330, 190, (80, 60, 42)); chair(c, cx, cy, 190 + 14 * pull, (150, 108, 66))
    if pull > 0: glow(c, cx, cy - 120, 380, .35 * pull)

def s08(c): siren_bg(c)
def s08d(c, t, T):
    on = t > .55; pu = .5 + .5 * math.sin((t - .55) * 9) if on else 0
    # the sea: a wall of white along the horizon, growing
    p = ease(cl((t - 1.5) / 2.0)); y = 1240 - 130 * p
    c.rectangle(0, 1240, W, H); vgrad(c, 1240, H, (50, 64, 62), (14, 20, 20))
    c.new_path(); c.move_to(0, H)
    for k in range(28): x = k * 41; c.line_to(x, y + 22 * math.sin(k * .9 + t * 5) + 12 * math.sin(k * 2.1 - t * 7))
    c.line_to(W, H); c.close_path(); wp = c.copy_path(); c.save(); c.clip(); vgrad(c, y - 30, H, (46, 84, 86), (6, 14, 18)); c.restore(); c.new_path(); c.append_path(wp)
    c.set_source_rgba(*col((226, 240, 236)), .9 * p + .1); c.set_line_width(8 + 18 * p); c.stroke()
    horn(c, 540, 640, 260, hot=pu)
    if on:
        for k in range(4):
            r = 180 + ((t - .55) * 420 + k * 190) % 760
            for a0 in (-.5, math.pi - .5):
                c.new_path(); c.arc(540, 640, r + 140, a0, a0 + 1.0); c.set_source_rgba(1, .45, .42, .55 * (1 - r / 960)); c.set_line_width(9); c.stroke()
        glow(c, 540, 520, 1100, .18 * pu, (255, 40, 40))

def s09(c):
    vgrad(c, 0, 900, (8, 14, 18), (34, 48, 50)); seabed(c, 900); causeway(c, 900, w0=200, w1=640)
def s09d(c, t, T):
    p = t / T; y = 640 - 150 * p                       # wave behind them
    c.new_path(); c.move_to(-20, 1000)
    for k in range(30): x = -20 + k * 40; c.line_to(x, y + 34 * math.sin(k * .8 + t * 4) + 16 * math.sin(k * 1.9 - t * 6))
    c.line_to(W + 20, 1000); c.close_path(); wp = c.copy_path(); c.save(); c.clip(); vgrad(c, y - 40, 1000, (70, 116, 116), (14, 30, 34)); c.restore(); c.new_path(); c.append_path(wp)
    c.set_source_rgba(*col((230, 242, 238)), .9); c.set_line_width(24); c.stroke()
    rng = np.random.default_rng(3)
    for k in range(70): dot(c, rng.uniform(0, W) + 20 * math.sin(t * 3 + k), y - 20 + rng.uniform(-60, 30) + 12 * math.sin(t * 7 + k), rng.uniform(3, 12), (226, 240, 236), .5)
    for k in range(70): oval(c, (k * 61 + t * 40) % (W + 80) - 40, 1000 + 16 * math.sin(k * 2.3 + t * 5), 46 + 22 * math.sin(k * 3), 13 + 8 * math.sin(k * 1.7 + t * 6), (214, 232, 228), .4)
    for k, (x, b, h) in enumerate(((330, 1090, 250), (760, 1100, 260), (545, 1130, 290), (200, 1260, 400), (890, 1280, 410), (400, 1400, 520), (700, 1440, 560))):
        gr = 1 + .16 * p; walker(c, 540 + (x - 540) * gr, b + 70 * p * (h / 400), h * gr, t * 12 + k * 1.9, 1 if k % 2 else -1, t, kind=k % 3, run=1)

def s10(c):
    vgrad(c, 0, H, (14, 20, 22), (34, 44, 44))
    for k in range(6): c.rectangle(k * 200 - 10, 0, 22, H); c.set_source_rgb(*col((10, 14, 15))); c.fill()
def thumb(c, press):
    # hand holding the counter
    for k in range(4): rrect(c, 800 - k * 8, 850 + k * 118, 250, 104, 50); shaded(c, (150, 124, 100), 780, 1050, .7)
    c.save(); c.translate(300, 640 + press * 26); c.rotate(.35); rrect(c, -90, -60, 320, 124, 60); shaded(c, (166, 138, 112), -90, 230, .8); c.restore()
    poly(c, [(0, 760), (190, 640), (260, 760), (200, 1400), (0, 1450)], (112, 92, 76))
def cnt(c, t, vals, hot=False):
    v = vals[0][1]; press = 0
    for t0, n in vals[1:]:
        if t >= t0: v = n - 1 + cl((t - t0) / .16); press = max(0, 1 - abs(t - t0 - .08) / .12)
    c.rectangle(480, 560 + press * 26, 120, 120); shaded(c, (170, 180, 176), 480, 600); 
    counter(c, 540, 930, 400, v if v % 1 > .001 and v % 1 < .999 else round(v), hot)
    c.save(); c.translate(400, 560 + press * 26); c.rotate(.12); rrect(c, -330, -62, 480, 124, 62); shaded(c, (170, 140, 112), -330, 150, .8)
    rrect(c, 80, -44, 60, 70, 24); c.set_source_rgba(*col((222, 196, 170)), .6); c.fill(); c.restore()
    rrect(c, -80, 480, 260, 170, 40); shaded(c, (40, 48, 50), -80, 180)
def s10d(c, t, T):
    for k in range(4):                       # walkers passing behind the counter
        x = ((t * 420 + k * 420) % 1700) - 300; walker(c, x, 1420, 760, t * 8 + k, -1 if k % 2 else 0, t, colr=(10, 14, 16), kind=k % 3)
    cnt(c, t, [(0, 38), (.16, 39), (1.44, 40), (2.32, 41)])
def s11d(c, t, T):
    cnt(c, t, [(0, 41), (.3, 42)], hot=t > .38)
    if t > .38: glow(c, 540, 930, 900, .35 * max(.35, 1 - (t - .38)), (255, 40, 50))

NAMES = ["A. Barrow", "T. Finch", "M. Holt", "J. Pryce", "E. Marsh", "R. Cole", "S. Wren", "B. Tully", "H. Dunn", "P. Ashe", "L. Croft", "G. Moss",
         "N. Reed", "C. Lamb", "I. Stone", "W. Hale", "F. Brook", "D. Swift", "K. Lowe", "O. Penn"]
def clip_bg(c): s10(c)
def clipboard(c, rows, ticks, y0=330, sz=58, gap=96):
    rrect(c, 110, 230, 860, 1230, 26); shaded(c, (96, 68, 44), 110, 970); c.rectangle(160, 290, 760, 1130); shaded(c, (206, 206, 188), 160, 920, .92, edge=False)
    rrect(c, 400, 190, 280, 90, 20); shaded(c, (130, 140, 138), 400, 680)
    c.save(); c.rectangle(160, 300, 760, 1110); c.clip()
    for k, (n, nm) in enumerate(rows):
        y = y0 + 90 + k * gap; c.set_source_rgba(*col((60, 90, 100)), .4); c.set_line_width(2); c.move_to(180, y + 18); c.line_to(900, y + 18); c.stroke()
        c.select_font_face("Inter", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); c.set_font_size(sz)
        c.set_source_rgb(*col((36, 42, 48))); c.move_to(200, y); c.show_text(str(n)); c.move_to(330, y); c.show_text(nm)
        if n in ticks:
            c.set_source_rgb(*col((30, 110, 70))); c.set_line_width(11); c.move_to(800, y - 22); c.line_to(822, y); c.line_to(866, y - 52); c.stroke()
    c.restore()
def s12d(c, t, T):
    cur = 22 + 19 * cl((t - .3) / 4.2) ** 1.1; top = min(int(cur) - 5, 32) if cur < 41 else 32
    top = max(22, int(min(cur - 6, 31))); f = max(0, min(cur - 6, 31)) ; fr = 0
    rows = [(n, NAMES[(n * 7) % 20]) for n in range(top, min(42, top + 11))]
    clipboard(c, rows, set(range(0, int(cur) + 1))); glow(c, 200, 1300, 900, .22 * (.9 + .1 * math.sin(t * 8)))
def face(c, x, y, s, lift, t, wide=0.0):
    """Walter, close up: flat cap, beard, lit by the lantern he raises."""
    L = .3 + .42 * lift
    poly(c, [(x - 1.5 * s, y + 2.6 * s), (x - 1.15 * s, y + 1.15 * s), (x - .4 * s, y + .85 * s), (x + .4 * s, y + .85 * s), (x + 1.15 * s, y + 1.15 * s), (x + 1.5 * s, y + 2.6 * s)], col_scale((44, 56, 58), L))
    c.save(); c.translate(x, y); c.scale(.72, .95); c.new_path(); c.arc(0, 0, s, 0, 2 * math.pi); c.restore(); shaded(c, (196, 158, 128), x - .72 * s, x + .9 * s, L, edge=False)
    for sg in (-1, 1): oval(c, x + sg * .73 * s, y + .05 * s, .12 * s, .2 * s, col_scale((180, 140, 112), L))
    c.new_path(); c.move_to(x - .71 * s, y + .1 * s); c.curve_to(x - .75 * s, y + 1.35 * s, x + .75 * s, y + 1.35 * s, x + .71 * s, y + .1 * s); c.curve_to(x + .45 * s, y + .4 * s, x - .45 * s, y + .4 * s, x - .71 * s, y + .1 * s)
    c.close_path(); shaded(c, (176, 180, 172), x - .75 * s, x + .9 * s, L, edge=False)
    oval(c, x, y + .62 * s, (.14 + .05 * wide) * s, (.035 + .08 * wide) * s, (30, 18, 18))
    oval(c, x, y + .16 * s, .13 * s, .2 * s, col_scale((206, 160, 130), L))
    for sg in (-1, 1):
        ex, ey = x + sg * .28 * s, y - .12 * s
        oval(c, ex, ey, .14 * s, (.085 + .05 * wide) * s, col_scale((236, 236, 224), L)); dot(c, ex, ey, (.06 - .015 * wide) * s, (24, 34, 36)); dot(c, ex - .02 * s, ey - .02 * s, .016 * s, (255, 240, 200), L)
        c.set_source_rgb(*col((150, 152, 146), L)); c.set_line_width(.07 * s); c.move_to(ex - .17 * s, ey - (.2 + .07 * wide - sg * .03) * s); c.line_to(ex + .17 * s, ey - (.2 + .07 * wide + sg * .03) * s); c.stroke()
    c.new_path(); c.move_to(x - .82 * s, y - .42 * s); c.curve_to(x - .85 * s, y - 1.2 * s, x + .85 * s, y - 1.2 * s, x + .82 * s, y - .42 * s); c.close_path(); shaded(c, (70, 78, 72), x - .8 * s, x + .9 * s, L, edge=False)
    c.new_path(); c.move_to(x - .9 * s, y - .42 * s); c.curve_to(x - .5 * s, y - .62 * s, x + .5 * s, y - .62 * s, x + .9 * s, y - .42 * s); c.curve_to(x + .5 * s, y - .34 * s, x - .5 * s, y - .34 * s, x - .9 * s, y - .42 * s); c.close_path(); shaded(c, (48, 54, 50), x - .9 * s, x + .9 * s, L, edge=False)
def dark_gate(c):
    vgrad(c, 0, H, (8, 13, 16), (26, 36, 37)); stars(c, 500)
    for x in (70, 1010): c.rectangle(x - 60, 0, 120, H); shaded(c, (34, 42, 42), x - 60, x + 60, .8)
def s13d(c, t, T):
    p = ease(cl((t - 2.5) / 1.4)); face(c, 560, 760, 330, p, t, wide=.0 + .35 * cl((t - 3.9) / .3))
    lx, ly = 220, 1500 - 480 * p
    c.set_source_rgb(*col((40, 50, 52), .5 + .6 * p)); c.set_line_width(120); c.move_to(150, 1900); c.line_to(lx - 10, ly - 70); c.stroke(); 
    rrect(c, lx - 70, ly - 175, 140, 90, 40); shaded(c, (190, 152, 124), lx - 70, lx + 70, .4 + .25 * p)
    lantern(c, lx, ly + 20, 170, t, .4 + .12 * p)
def s14d(c, t, T):
    rows = [(n, NAMES[(n * 7) % 20]) for n in range(36, 42)] + [(42, "")]
    clipboard(c, rows, set(range(0, 42)), y0=300, sz=70, gap=150)
    a = .5 + .5 * math.sin(t * 5); y = 300 + 90 + 6 * 150
    rrect(c, 180, y - 84, 720, 112, 14); c.set_source_rgba(*col((190, 20, 34)), .55 + .35 * a); c.set_line_width(9); c.stroke()
    glow(c, 240, 1250, 900, .25)

def s15(c):
    vgrad(c, 0, H, (30, 38, 37), (12, 17, 18)); rng = np.random.default_rng(12)
    for k in range(60):
        x, y = rng.uniform(-60, W), rng.uniform(0, H); rrect(c, x, y, rng.uniform(90, 210), rng.uniform(60, 110), 26); c.set_source_rgba(*col((70, 82, 78)), rng.uniform(.08, .25)); c.fill()
    oval(c, 540, 1230, 520, 330, (14, 34, 38), .95); oval(c, 540, 1230, 520, 330, (150, 190, 184), .35, 0, 5)
def s15d(c, t, T):
    for k in range(4):
        r = ((t * .55 + k / 4) % 1)
        for x in (290, 790): oval(c, x, 1190, 40 + 230 * r, 24 + 130 * r, (190, 224, 218), .5 * (1 - r), 0, 5)
    for sg in (-1, 1): # boots, dark and old
        x = 540 + sg * 95; rrect(c, x - 62, 1250, 124, 250, 60); shaded(c, (92, 80, 70), x - 62, x + 62); c.set_source_rgb(*col((40, 34, 30))); c.set_line_width(8); [(c.move_to(x - 30, 1350 + j * 34), c.line_to(x + 30, 1362 + j * 34), c.stroke()) for j in range(4)]
    flow = cl((t - 1.1) / .8)
    for sg in (-1, 1):
        hx = 540 + sg * 250; a = sg * .12
        c.save(); c.translate(hx, 640); c.rotate(-a)
        if flow > 0:                                  # water out of the cuff, round the hand, to the ground
            for j in range(9):
                xo = -100 + j * 25; ln = 590 * flow
                c.set_source_rgba(*col((150, 206, 204)), .5 + .25 * math.sin(t * 17 + j * 2)); c.set_line_width(12 + 7 * math.sin(j * 1.7 + t * 11))
                c.move_to(xo, 0); c.curve_to(xo + 8 * math.sin(t * 9 + j), ln * .35, xo * .7, ln * .7, xo * .55 + 10 * math.sin(t * 13 + j), ln); c.stroke()
        rrect(c, -62, -20, 124, 170, 48); shaded(c, (142, 170, 164), -62, 62, .95)               # pale, drowned hands
        for k in range(4): rrect(c, -60 + k * 31, 110, 28, 120 - abs(k - 1.4) * 14, 13); shaded(c, (142, 170, 164), -60 + k * 31, -32 + k * 31, .95)
        rrect(c, -sg * 72 - 17, 20, 34, 110, 16); shaded(c, (142, 170, 164), -sg * 72 - 17, -sg * 72 + 17, .95)
        for k in range(4): oval(c, -46 + k * 31, 212 - abs(k - 1.4) * 14, 8, 11, (84, 110, 112))
        c.new_path(); c.move_to(-125, -700); c.line_to(125, -700); c.line_to(112, 10); c.line_to(-112, 10); c.close_path(); shaded(c, (48, 60, 62), -125, 125, 1.0)
        c.rectangle(-116, -42, 232, 54); shaded(c, (36, 46, 48), -116, 116)
        for k in range(3): dot(c, -sg * 80, -90 - k * 60, 11, (120, 108, 70))
        weed(c, -60 + 40 * sg, 0, 130, t, (40, 84, 60), 10, 2, sway=.5); c.restore()
    for k in range(26):
        for x in (290, 790):
            q = (t * 2.2 + k / 26 * 3) % 1
            if flow >= 1: dot(c, x + (k - 13) * 13 * q, 1190 - 90 * math.sin(q * math.pi) * (.5 + (k % 5) / 6), 5, (200, 230, 226), .7 * (1 - q))

def s16(c):
    vgrad(c, 0, H, (6, 12, 14), (10, 20, 22))
    oval(c, 540, 800, 640, 800, (22, 52, 56)); moon(c, 830, 330, 50)
    # the village, upside-down world behind me, every window lit
    for x, b, w, h in ((120, 1010, 210, 220), (330, 960, 170, 170), (760, 960, 180, 180), (970, 1010, 220, 230)):
        house(c, x, b, w, h, (14, 32, 35), door=False)
        for sg in (-1, 1): c.rectangle(x + sg * w * .32 - w * .09, b - h * .8, w * .18, h * .22); c.set_source_rgb(*col(WARM, .85)); c.fill(); glow(c, x + sg * w * .32, b - h * .7, 90, .5)
    spire(c, 540, 820, 190, (14, 32, 35))
def s16d(c, t, T):
    for k, x in enumerate((90, 235, 385, 700, 850, 1000)):     # the neighbours
        walker(c, x, 1130 + (k % 2) * 24, 300, 0, 0, t, colr=(6, 14, 16), kind=(k + 1) % 3, rim=.15)
        a = cl((t - 2.9) / .25); 
        if a: eyes(c, x, 1130 + (k % 2) * 24 - .9 * 300, 10, a)
    x, y, s = 540, 1330, 400
    c.new_path(); c.move_to(x - 1.1 * s, H + 60); c.curve_to(x - .95 * s, y - .25 * s, x - .5 * s, y - .35 * s, x - .22 * s, y - .42 * s); c.line_to(x + .22 * s, y - .42 * s); c.curve_to(x + .5 * s, y - .35 * s, x + .95 * s, y - .25 * s, x + 1.1 * s, H + 60); c.close_path(); c.set_source_rgb(*col((5, 11, 13))); c.fill_preserve(); c.set_source_rgba(*col((140, 200, 194)), .5); c.set_line_width(4); c.stroke()
    oval(c, x, y - .85 * s, .37 * s, .5 * s, (5, 11, 13)); oval(c, x, y - .85 * s, .37 * s, .5 * s, (140, 200, 194), .5, 0, 4)
    for k in range(9): weed(c, x - .36 * s + k * .085 * s, y - 1.22 * s + abs(k - 4) * 13, 210 + (k * 47) % 110 if k in (0, 1, 7, 8) else 90, t, (16, 40, 36), 15, 1, sway=.5)
    a = cl((t - 1.75) / .12)
    if a and not (2.35 < t < 2.43): eyes(c, x, y - .84 * s, 62, a)
    for k in range(5):
        r = ((t * .3 + k / 5) % 1); oval(c, 540, 900, 80 + 760 * r, 60 + 640 * r, (170, 214, 208), .22 * (1 - r), 0, 4)
S = {
 "n9_00": lambda: mk(title, None, z=(1.0, 1.04, 540, 800), fog=.15, bright=1.1),
 "n9_01": lambda: mk(s01, s01d, z=(1.0, 1.10, 540, 800), key="01", fog=.35),
 "n9_02": lambda: mk(s02, s02d, z=(1.0, 1.07, 540, 1000), key="02", fog=.15),
 "n9_03": lambda: mk(s03, s03d, z=(1.0, 1.04, 540, 900), key="03", fog=.3),
 "n9_04": lambda: mk(siren_bg, s04d, z=(1.0, 1.05, 540, 800), key="04", fog=.3),
 "n9_05": lambda: mk(s05, s05d, z=(1.0, 1.12, 540, 780), key="05", fog=.45),
 "n9_06": lambda: mk(s06, s06d, z=(1.0, 1.09, 400, 1100), key="06", fog=.35),
 "n9_07": lambda: mk(s07, s07d, z=(1.0, 1.10, 700, 1150), key="07", fog=.15),
 "n9_08": lambda: mk(s08, s08d, z=(1.0, 1.06, 540, 700), key="08", fog=.2, shake=5),
 "n9_09": lambda: mk(s09, s09d, z=(1.0, 1.05, 540, 1000), key="09", fog=.2, shake=9),
 "n9_10": lambda: mk(s10, s10d, z=(1.0, 1.03, 540, 930), key="10", fog=.15),
 "n9_11": lambda: mk(s10, s11d, z=(1.03, 1.16, 540, 930), key="11", fog=.15),
 "n9_12": lambda: mk(clip_bg, s12d, z=(1.0, 1.03, 540, 900), key="12", fog=.1),
 "n9_13": lambda: mk(dark_gate, s13d, z=(1.0, 1.07, 560, 760), key="13", fog=.25),
 "n9_14": lambda: mk(clip_bg, s14d, z=(1.0, 1.08, 540, 1290), key="14", fog=.1),
 "n9_15": lambda: mk(s15, s15d, z=(1.0, 1.06, 540, 900), key="15", fog=.15),
 "n9_16": lambda: mk(s16, s16d, z=(1.0, 1.16, 540, 990), key="16", fog=.2, fin=.35),
 "n9_99": lambda: mk(ad_end, None, z=(1.0, 1.02, 540, 960), fog=.15),
}
B = "n9_"
SOUND = {"rain_default": 0.0, "waves_default": 0.55, "drone": 0.9,
         "rain": {B + "15": .5},
         "waves": {B + "01": 1.0, B + "02": .25, B + "06": .25, B + "07": .12, B + "08": 1.2, B + "09": 1.5, B + "10": .8, B + "11": .15, B + "12": .3, B + "14": .1, B + "16": .5},
         "hits": [(B + "00", .2, 40, .5, 2, "thud"), (B + "02", 4.3, 33, .35, 1.4, "thud"), (B + "06", DUR[B + "06"] * .62, 35, .5, 1.5, "thud"), (B + "07", 4.3, 48, .4, 2.5, "thud"),
                  (B + "10", .2, 1900, .16, 22, "bell"), (B + "10", 1.48, 1900, .16, 22, "bell"), (B + "10", 2.36, 1900, .16, 22, "bell"),
                  (B + "11", .34, 1500, .1, 18, "bell"), (B + "11", .4, 32, .4, 1.4, "thud"), (B + "14", .1, 36, .5, 1.5, "thud"),
                  (B + "16", 1.62, 32, .4, 1.6, "thud"), (B + "16", 2.95, 34, .7, 1.2, "thud"), (B + "99", .1, 40, .4, 2.5, "thud")]
                 + [(B + "08", .55 + k * .5, 392 + 10 * (k % 2), .022, 1.1, "boing") for k in range(6)] + [(B + "09", k * .6, 392, .015, 1.1, "boing") for k in range(5)]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=[f"n9_{a}" for a in sys.argv[2:]] or None, name=f"sheet_{EPN}", at=(0.35, 0.93))
    else: render_episode(EPN, S, DUR, "After Dark - The Low Tide Walk.mp4", SOUND)
