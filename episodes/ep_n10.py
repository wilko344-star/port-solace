"""After Dark - The Snowman. He stands one house closer every winter. This year it hasn't snowed."""
import sys, json; sys.path.insert(0, "/home/claude/ep")
import ep_n9
from ep_n9 import *

EPN = "n10"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = dict(json.load(open(f"{EP}/scripts_{EPN}.json"))[EPN])
CAPT["12"] = "I locked the door, and turned up every radiator. “Let him melt,” I thought."
ep_n9.CAPT.clear(); ep_n9.CAPT.update(CAPT)          # mk() reads its captions from ep_n9
PAD = {"05": .6, "06": .9, "08": 1.0, "10": .9, "11": .9, "13": .8, "14": 1.3, "15": .5, "16": 2.6}
DUR = {"n10_00": 2.8}
for k in sorted(CAPT): DUR[f"n10_{k}"] = VO[f"n10_{k}"] + PAD.get(k, .35)
DUR["n10_99"] = 3.6
SNOW = (168, 190, 192); COAL = (12, 14, 16); SCARF = (176, 26, 40)

# ---------- props ----------
def oval(c, x, y, rx, ry, *a, **k):
    if rx > .05 and ry > .05: ep_n9.oval(c, x, y, rx, ry, *a, **k)

def coal(c, x, y, r, seed=1, rot=0.0):
    rng = np.random.default_rng(seed); n = 8
    pts = [(x + r * rng.uniform(.8, 1.12) * math.cos(rot + k * 2 * math.pi / n), y + r * rng.uniform(.75, 1.02) * math.sin(rot + k * 2 * math.pi / n)) for k in range(n)]
    poly(c, pts, COAL)
    if r > 12:
        poly(c, [pts[5], pts[6], (x + .1 * r, y - .1 * r), (x - .35 * r, y - .15 * r)], (58, 68, 72)); poly(c, [pts[6], pts[7], (x + .45 * r, y), (x + .1 * r, y - .1 * r)], (36, 44, 48))

def ball(c, x, y, r, ry=None, L=1.0):
    ry = ry or r * .92
    c.save(); c.new_path(); c.translate(x, y); c.scale(r, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    g = cairo.RadialGradient(x - .35 * r, y - .4 * ry, .1 * r, x, y, 1.15 * r)
    g.add_color_stop_rgb(0, *col((214, 230, 228), L)); g.add_color_stop_rgb(.55, *col(SNOW, .85 * L)); g.add_color_stop_rgb(1, *col((56, 80, 86), L)); c.set_source(g); c.fill()

def snowman(c, x, base, s, scarf=1.0, tilt=0.0, L=1.0, seed=0, glint=0.0, arms=1.0):
    """s = full height. tilt = head lean (radians)."""
    for a, sx, w in ((.36, 1, .02),):
        oval(c, x, base, .34 * s, .035 * s, (4, 8, 10), .5)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sg in (-1, 1):          # long twig arms that hang too low
        ax, ay = x + sg * .17 * s, base - .56 * s; ex, ey = x + sg * .37 * s, base - (.34 if sg > 0 else .4) * s
        c.set_source_rgb(*col((26, 22, 20))); c.set_line_width(.018 * s); c.move_to(ax, ay); c.curve_to(ax + sg * .12 * s, ay - .02 * s, ex - sg * .01 * s, ey - .12 * s, ex, ey); c.stroke()
        c.set_line_width(.01 * s)
        for k in (-1, 0, 1): c.move_to(ex, ey); c.line_to(ex + (sg * .015 + k * .03) * s, ey + (.085 - abs(k) * .015) * s); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    ball(c, x, base - .2 * s, .26 * s, .215 * s, L * .9); ball(c, x, base - .52 * s, .19 * s, .18 * s, L)
    for k in range(3): coal(c, x + .004 * s * k, base - (.45 + k * .075) * s, .016 * s, 3 + k)
    c.save(); c.translate(x, base - .68 * s); c.rotate(tilt); 
    ball(c, 0, -.14 * s, .15 * s, .155 * s, L * 1.04)
    for sg in (-1, 1):
        oval(c, sg * .055 * s, -.165 * s, .033 * s, .035 * s, (70, 92, 98), .55)
        coal(c, sg * .055 * s, -.165 * s, .026 * s, 5 + sg)
        if glint: oval(c, sg * .055 * s + .006 * s, -.171 * s, .007 * s, .007 * s, (220, 255, 240), glint); glow(c, sg * .055 * s, -.165 * s, .07 * s, .55 * glint, (120, 230, 200))
    for k in range(7):
        a = math.pi * (.16 + .68 * k / 6); coal(c, .085 * s * math.cos(a), -.13 * s + .085 * s * math.sin(a), .0105 * s, 9 + k)
    poly(c, [(-.018 * s, -.128 * s), (.016 * s, -.142 * s), (.1 * s, -.098 * s)], (150, 84, 44))
    c.restore()
    if scarf:
        y = base - .665 * s
        c.save(); c.rectangle(x - .2 * s, y - .1 * s, .4 * s * scarf, .6 * s); c.clip()
        rrect(c, x - .15 * s, y - .035 * s, .3 * s, .07 * s, .035 * s); shaded(c, SCARF, x - .15 * s, x + .15 * s, L * 1.05, edge=False)
        c.save(); c.translate(x + .07 * s, y + .02 * s); c.rotate(-.08); c.rectangle(-.032 * s, 0, .064 * s, .25 * s); shaded(c, SCARF, -.032 * s, .032 * s, L * .95, edge=False)
        for k in range(5): c.rectangle(-.03 * s + k * .0135 * s, .25 * s, .006 * s, .03 * s); c.set_source_rgb(*col(SCARF, .7 * L)); c.fill()
        for k in range(2): c.rectangle(-.032 * s, (.17 + k * .035) * s, .064 * s, .014 * s); c.set_source_rgb(*col((206, 196, 176), L * .8)); c.fill()
        c.restore(); c.restore()

def snowfall(c, t, n=110, a=.75, seed=6, sp=1.0, big=1.0):
    rng = np.random.default_rng(seed)
    for k in range(n):
        r = rng.uniform(1.5, 6) * big; v = (60 + r * 34) * sp; x = (rng.uniform(0, W) + 26 * math.sin(t * .9 + k)) % W; y = (rng.uniform(0, H) + t * v) % H
        dot(c, x, y, r, (206, 222, 222), a * rng.uniform(.35, 1))

def window(c, x, y, w, h, lit=0.0, snow=False, curtain=False):
    c.rectangle(x, y, w, h); c.set_source_rgb(*col((9, 15, 18))); c.fill()
    if lit:
        c.rectangle(x, y, w, h); c.set_source_rgba(*col(WARM), .85 * lit); c.fill(); glow(c, x + w / 2, y + h / 2, w * 1.5, .35 * lit)
    if curtain:
        for sg in (0, 1): c.rectangle(x + sg * w * .74, y, w * .26, h); c.set_source_rgba(*col((86, 52, 34)), .9); c.fill()
    c.set_source_rgb(*col((74, 88, 88))); c.set_line_width(9); c.rectangle(x, y, w, h); c.stroke(); c.set_line_width(5); c.move_to(x + w / 2, y); c.line_to(x + w / 2, y + h); c.move_to(x, y + h * .45); c.line_to(x + w, y + h * .45); c.stroke()
    c.rectangle(x - 12, y + h, w + 24, 14); c.set_source_rgb(*col(SNOW if snow else (70, 82, 82), .8)); c.fill()

BRICKS = [(48, 60, 62), (58, 58, 56), (44, 54, 60), (56, 62, 58)]
def housef(c, x, base, w, n, snow=True, lit=(0, 0, 0), door_open=False, L=1.0, num=True):
    """Front of one terraced house: x = left edge. Door on the right with its number, windows left and above."""
    h = w * 1.22; k = BRICKS[n % 4]
    c.rectangle(x, base - h, w, h); shaded(c, k, x, x + w, L, edge=False)
    rng = np.random.default_rng(n)
    for j in range(70):
        c.rectangle(x + rng.uniform(0, w - 40), base - h + 18 * int(rng.uniform(0, h / 18)), 38, 13); c.set_source_rgba(0, 0, 0, rng.uniform(.04, .16)); c.fill()
    poly(c, [(x - 8, base - h), (x + .12 * w, base - h - .26 * w), (x + .88 * w, base - h - .26 * w), (x + w + 8, base - h)], (26, 34, 38))
    c.rectangle(x + .72 * w, base - h - .42 * w, .13 * w, .22 * w); c.set_source_rgb(*col((34, 42, 44))); c.fill()
    if snow:
        poly(c, [(x - 10, base - h + 8), (x + .12 * w, base - h - .27 * w), (x + .88 * w, base - h - .27 * w), (x + w + 10, base - h + 8)], SNOW, .62)
        c.rectangle(x + .71 * w, base - h - .44 * w, .15 * w, .035 * w); c.set_source_rgba(*col(SNOW), .9); c.fill()
    window(c, x + .1 * w, base - .9 * h, .28 * w, .26 * h, lit[0], snow); window(c, x + .6 * w, base - .9 * h, .28 * w, .26 * h, lit[1], snow)
    window(c, x + .1 * w, base - .48 * h, .38 * w, .3 * h, lit[2], snow, curtain=bool(lit[2]))
    dx, dw, dh = x + .61 * w, .25 * w, .46 * h
    c.rectangle(dx - 10, base - dh - 10, dw + 20, dh + 10); c.set_source_rgb(*col((84, 96, 96), L)); c.fill()
    c.rectangle(dx, base - dh, dw, dh); c.set_source_rgb(*col((3, 5, 6))); c.fill()
    if door_open: poly(c, [(dx, base - dh), (dx - .12 * w, base - dh + 12), (dx - .12 * w, base + 14), (dx, base)], (40, 62, 66))
    else:
        c.rectangle(dx, base - dh, dw, dh); shaded(c, (36, 66, 70), dx, dx + dw, L, edge=False)
        if num: text_center(c, str(n), dx + dw / 2, base - dh * .58, .17 * w, (222, 196, 124))
        dot(c, dx + dw * .86, base - dh * .42, .012 * w, (222, 196, 124))
    c.rectangle(dx - 14, base - 12, dw + 28, 14); c.set_source_rgb(*col(SNOW if snow else (70, 80, 80), .8)); c.fill()

def forsale(c, x, base, s, a=0.0):
    c.rectangle(x - .03 * s, base - 1.5 * s, .06 * s, 1.5 * s); c.set_source_rgb(*col((90, 92, 86))); c.fill()
    c.save(); c.translate(x, base - 1.5 * s); c.rotate(a)
    c.rectangle(-.02 * s, 0, .98 * s, .58 * s); shaded(c, (176, 186, 178), 0, s, .95); text_center(c, "FOR SALE", .47 * s, .37 * s, .25 * s, (150, 24, 34)); c.restore()

def gwall(c, y, h, gate=(470, 690), snow=True, colr=(44, 54, 55)):
    for x0, x1 in ((-20, gate[0]), (gate[1], W + 20)):
        c.rectangle(x0, y - h, x1 - x0, h); c.set_source_rgb(*col(colr)); c.fill()
        c.set_source_rgba(0, 0, 0, .3); c.set_line_width(3)
        for r in range(1, 4): c.move_to(x0, y - h + r * h / 4); c.line_to(x1, y - h + r * h / 4); c.stroke()
        rrect(c, x0 - 8, y - h - 22, x1 - x0 + 16, 34, 14); c.set_source_rgb(*col(SNOW if snow else (76, 88, 88), .85)); c.fill()

def lamp(c, x, base, h, on=1.0):
    c.rectangle(x - h * .011, base - h, h * .022, h); c.set_source_rgb(*col((16, 22, 24))); c.fill()
    poly(c, [(x - h * .05, base - h), (x + h * .05, base - h), (x + h * .035, base - h * 1.1), (x - h * .035, base - h * 1.1)], (255, 220, 150) if on > .3 else (40, 50, 52)); poly(c, [(x - h * .06, base - h * 1.1), (x, base - h * 1.15), (x + h * .06, base - h * 1.1)], (16, 22, 24))
    if on:
        glow(c, x, base - h * 1.04, h * .9, .6 * on); poly(c, [(x - h * .04, base - h), (x + h * .04, base - h), (x + h * .42, base + h * .04), (x - h * .42, base + h * .04)], WARM, .09 * on)

def ground(c, y, snow=True):
    if snow: vgrad(c, y, H, (112, 136, 140), (30, 44, 48))
    else: vgrad(c, y, H, (36, 48, 46), (12, 18, 18))
    rng = np.random.default_rng(3)
    for k in range(60):
        p = rng.random() ** 1.5; yy_ = y + (H - y) * p; x = rng.uniform(-100, W); w = 60 + 260 * p
        c.set_source_rgba(*(col((190, 210, 210)) if snow else col((100, 120, 112))), .06 + .07 * rng.random()); c.set_line_width(2 + 8 * p); c.move_to(x, yy_); c.curve_to(x + w * .3, yy_ - 7, x + w * .7, yy_ - 7, x + w, yy_); c.stroke()

def night(c, y=1300): vgrad(c, 0, y, (8, 14, 19), (40, 58, 62))

def street(c, hz=820, vx=540, snow=True):
    """Pier Road looking down to the sea: terraces on both sides."""
    night(c, hz + 10); vgrad(c, hz - 26, hz + 14, (70, 96, 100), (44, 66, 70), vx - 90, vx + 90)
    ground(c, hz, snow); poly(c, [(vx - 26, hz), (vx + 26, hz), (vx + 420, H), (vx - 420, H)], (70, 88, 92) if snow else (24, 30, 32), .7)
    for k in range(7, 0, -1):
        for sg in (-1, 1):
            def X(q): return vx + sg * (46 + 640 * q ** 1.6)
            def S_(q): return .07 + 1.0 * q ** 1.6
            q0, q1 = (k - 1) / 7, k / 7; x0, x1, s0, s1 = X(q0), X(q1), S_(q0), S_(q1); f = lambda s: hz + 640 * (s - .07); tp = lambda s: hz - 760 * s
            poly(c, [(x0, f(s0)), (x1, f(s1)), (x1, tp(s1)), (x0, tp(s0))], col_scale(BRICKS[k % 4], .62 + .05 * (k % 2)))
            poly(c, [(x0, tp(s0)), (x1, tp(s1)), (x1 + sg * 60 * s1, tp(s1) - 190 * s1), (x0 + sg * 60 * s0, tp(s0) - 190 * s0)], SNOW if snow else (24, 32, 35), .6 if snow else 1)
            for a0, a1, v0, v1, lit in ((.18, .42, .62, .86, (k * 3 + sg) % 5 == 0), (.58, .82, .62, .86, False), (.18, .5, .2, .45, (k + sg) % 4 == 0), (.64, .84, .0, .45, None)):
                P = []
                for a, v in ((a0, v0), (a1, v0), (a1, v1), (a0, v1)):
                    x = x0 + (x1 - x0) * a; s = s0 + (s1 - s0) * a; P.append((x, f(s) + (tp(s) - f(s)) * v))
                poly(c, P, (30, 54, 58) if lit is None else WARM if lit else (9, 15, 18), .75 if lit else 1)

# ---------- scenes ----------
def title(c): ad_title(c, "THE SNOWMAN")

def s01(c):
    street(c); lamp(c, 790, 1180, 460)
    board(c, 130, 480, 560, 400, [("PORT SOLACE", 105, 66, (40, 46, 46)), ("NO", 225, 110, (160, 24, 34)), ("SNOWMEN", 350, 118, (160, 24, 34))], base=(186, 194, 184), light=.9)
    rrect(c, 112, 448, 596, 48, 24); c.set_source_rgb(*col((198, 214, 214))); c.fill()
    ball(c, 410, 1500, 190, 46, .8)
def s01d(c, t, T):
    a = cl((t - 2.6) / .8); snowman(c, 790, 1190, 250, scarf=0, L=.85, glint=.8 * a); snowfall(c, t)

def s02(c): street(c)
def s02d(c, t, T):
    on = 1.0 if t < 1.0 or t > 2.1 else (1.0 if int(t * 14) % 5 == 0 and t < 1.35 else 0.0)
    lamp(c, 700, 1250, 640, on)
    if t > 1.9: snowman(c, 560, 1330, 460, scarf=0, L=.95 * max(.35, on))
    if not on: c.rectangle(0, 0, W, H); c.set_source_rgba(0, .01, .015, .5); c.fill()
    snowfall(c, t)

def s03(c):
    night(c, 980); moon(c, 180, 330, 54); sea(c, 940, 1150, (40, 62, 68), (16, 28, 32), glint=.25)
    c.save(); lighthouse(c, 190, 960, 330, .55); c.restore()
    ground(c, 1130); housef(c, 400, 1190, 640, 1, lit=(0, .9, .9)); gwall(c, 1370, 110, gate=(560, 800))
def s03d(c, t, T):
    beam = t * .9; a = .5 + .5 * math.sin(beam * 2); glow(c, 190, 692, 260, .5 * a, (255, 240, 190))
    snowman(c, 300, 1480, 560, scarf=0); snowfall(c, t)

def s04(c): night(c, 1250)
def s04d(c, t, T):
    # the street slides past; he stays put, one gate further each time
    st = [0, 1.75, 3.3, 4.1, 4.9]; p = sum(ease(cl((t - s + .25) / .35)) for s in st[1:]); w = 900
    moon(c, 860, 250, 44); ground(c, 1230)
    for n in range(1, 9):
        x = 90 + (n - 2 - p) * w
        if -w < x < W: housef(c, x, 1260, w * .86, n, lit=(.9 if n % 2 else 0, 0, 0 if n < 2 + p - .4 else .9))
    c.save(); off = (p * w) % w
    for k in (-1, 0, 1, 2): 
        x = k * w - off; c.rectangle(x - 300, 1330, w - 330, 120); c.set_source_rgb(*col((44, 54, 55))); c.fill(); rrect(c, x - 308, 1308, w - 314, 34, 14); c.set_source_rgb(*col(SNOW, .85)); c.fill()
    c.restore()
    mv = min(1, sum(1 for s in st[1:] if abs(t - s + .08) < .2))
    snowman(c, 330, 1500, 640, scarf=0, L=.95 if not mv else .5)
    snowfall(c, t)

def s05(c):
    vgrad(c, 0, 1250, (40, 56, 60), (92, 112, 112)); ground(c, 1230, snow=False)
    housef(c, 130, 1260, 820, 3, snow=False, L=.9); gwall(c, 1450, 120, gate=(430, 700), snow=False)
    oval(c, 560, 1490, 200, 40, (130, 164, 168), .85); oval(c, 540, 1484, 120, 18, (190, 214, 214), .6)
    coal(c, 500, 1484, 24, 4); coal(c, 600, 1490, 24, 7)
def s05d(c, t, T):
    forsale(c, 170, 1330, 400, .02 * math.sin(t * 2.2))
    for k in range(3): r = (t * .4 + k / 3) % 1; oval(c, 560, 1488, 200 * r, 40 * r, (214, 234, 234), .4 * (1 - r), 0, 3)

def door9(c):
    vgrad(c, 0, H, (40, 52, 54), (18, 26, 28)); rng = np.random.default_rng(4)
    for r in range(48):
        for k in range(8):
            c.rectangle(k * 150 - 70 * (r % 2), r * 40, 142, 33); c.set_source_rgba(*col((74, 88, 88)), rng.uniform(.1, .4)); c.fill()
    c.rectangle(220, 220, 640, 1500); c.set_source_rgb(*col((92, 104, 104))); c.fill(); c.rectangle(256, 256, 568, 1500); shaded(c, (30, 66, 70), 256, 824, 1.0)
    for x in (310, 560): c.rectangle(x, 1010, 210, 480); c.set_source_rgba(0, 0, 0, .25); c.fill()
    c.rectangle(330, 320, 420, 210); c.set_source_rgba(*col(WARM), .8); c.fill(); glow(c, 540, 425, 420, .4); c.rectangle(532, 320, 16, 210); c.set_source_rgb(*col((30, 60, 64))); c.fill()
    rrect(c, 420, 930, 240, 50, 10); c.set_source_rgb(*col((180, 150, 84))); c.fill(); dot(c, 770, 1010, 26, (200, 168, 96))
def s06d(c, t, T):
    text_center(c, "9", 540, 850, 290, (236, 206, 130)); 
    a = cl((t - .9) / 1.2)            # a round shadow slides on to the door
    x = 1260 - 560 * a
    s, q = new_surface(); q.set_source_rgb(1, 1, 1); q.paint()
    for yy_, rr in ((640, 165), (940, 225), (1330, 310)): oval(q, x, yy_, rr, rr, (0, 0, 0))
    q.set_source_rgb(0, 0, 0); q.set_line_width(20); q.move_to(x - 200, 880); q.curve_to(x - 360, 860, x - 400, 1000, x - 420, 1150); q.stroke(); q.set_line_width(11)
    for k in (-1, 0, 1): q.move_to(x - 420, 1145); q.line_to(x - 425 + k * 36, 1240); q.stroke()
    m = cv2.GaussianBlur(surf_to_np(s)[:, :, 0], (0, 0), 9); lay = np.zeros((H, W, 4), np.uint8); lay[:, :, 3] = ((255 - m) * .62 * cl(a * 3)).astype(np.uint8)
    im = cairo.ImageSurface.create_for_data(bytearray(lay.tobytes()), cairo.FORMAT_ARGB32, W, H); c.set_source_surface(im, 0, 0); c.paint()

def s07(c):
    night(c, 1250); ground(c, 1230); housef(c, 230, 1250, 820, 8, lit=(0, 0, .95)); gwall(c, 1400, 110, gate=(600, 900))
def s07d(c, t, T):
    p = ease(cl((t - 3.0) / 1.5)); snowman(c, 590, 1500, 680, scarf=p, glint=.9 * cl((t - 5.3) / .3))
    x = 210; hy = 1490
    walker(c, x, hy, 580, 0, 0, t, colr=(22, 30, 33), kind=2, rim=.55)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*col((22, 30, 33))); c.set_line_width(44)
    hx2, hy2 = 350 + 110 * p, 1180 - 130 * math.sin(p * 1.6); c.move_to(x + 70, hy - 425); c.line_to(hx2, hy2); c.stroke()
    if p < 1:
        c.set_source_rgb(*col(SCARF)); c.set_line_width(40); c.move_to(hx2, hy2 - 10); c.curve_to(hx2 + 10, hy2 + 90, hx2 - 10, hy2 + 150, hx2 + 12, hy2 + 230 * (1 - p * .5)); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT); snowfall(c, t)

def s08(c):
    night(c, 1250); ground(c, 1230)
    housef(c, 230, 1250, 820, 8, door_open=True); gwall(c, 1400, 110, gate=(600, 900))
    # one wide wet drag mark from the gate to the open door
    c.new_path(); c.move_to(745, 1262); c.curve_to(730, 1330, 700, 1400, 480, 1580); c.line_to(740, 1580); c.curve_to(870, 1420, 930, 1330, 925, 1262); c.close_path(); c.set_source_rgba(*col((24, 38, 42)), .85); c.fill()
    rng = np.random.default_rng(3)
    for k in range(16): c.set_source_rgba(*col((150, 178, 180)), .25); c.set_line_width(4); x = rng.uniform(760, 860) - max(0, k - 4) * 14; c.move_to(x, 1280 + k * 15); c.line_to(x + 30, 1284 + k * 15); c.stroke()
def s08d(c, t, T):
    a = cl((t - 1.3) / .3) * (0 if 2.2 < t < 2.28 else 1)
    if a: eyes(c, 834, 960, 22, a)
    snowfall(c, t)

def s09(c):
    vgrad(c, 0, H, (16, 24, 27), (30, 40, 41))
    for k in range(9): c.set_source_rgba(0, 0, 0, .25); c.set_line_width(5); c.move_to(0, 120 + k * 230); c.line_to(W, 150 + k * 230); c.stroke()
def s09d(c, t, T):
    glow(c, 540, 850, 900, .3, (90, 190, 190)); c.save(); c.translate(540, 850); c.rotate(-.04)
    rrect(c, -320, -620, 640, 1240, 70); c.set_source_rgb(*col((8, 12, 14))); c.fill_preserve(); c.set_source_rgb(*col((90, 110, 112))); c.set_line_width(7); c.stroke()
    rrect(c, -288, -586, 576, 1172, 48); c.save(); c.clip(); vgrad(c, -586, 586, (28, 66, 74), (16, 34, 40), -300, 300); c.restore()
    text_center(c, "PORT SOLACE", 0, -470, 62, (226, 240, 238)); text_center(c, "6°", 14, -240, 220, (240, 248, 246)); text_center(c, "DRY", 0, -150, 64, (170, 206, 204))
    rrect(c, -250, -110, 500, 130, 24); c.set_source_rgba(1, 1, 1, .1); c.fill(); text_center(c, "CHANCE OF SNOW  0%", 0, -22, 56, (255, 236, 190))
    for k, d in enumerate(("MON", "TUE", "WED", "THU", "FRI")):
        y = 110 + k * 92; a = cl((t - .8 - k * .45) / .3)
        c.select_font_face("Anton"); c.set_font_size(52); c.set_source_rgba(.85, .93, .92, a); c.move_to(-240, y); c.show_text(d); c.move_to(120, y); c.show_text("0 CM")
        oval(c, -30, y - 20, 34, 17, (170, 200, 200), a); oval(c, -42, y - 32, 20, 16, (170, 200, 200), a)
    c.restore()

def outside(c, sy=0):
    """The front garden and the street seen from upstairs: no snow."""
    vgrad(c, 0, H, (10, 17, 21), (24, 34, 36)); 
    for k in range(4): housef(c, -90 + k * 310, 760, 290, 10 + k, snow=False, L=.55, num=False)
    c.rectangle(0, 770, W, 250); c.set_source_rgb(*col((26, 33, 35))); c.fill(); c.rectangle(0, 1000, W, 24); c.set_source_rgb(*col((62, 74, 74))); c.fill()
    vgrad(c, 1024, H, (34, 48, 38), (16, 24, 19)); rng = np.random.default_rng(5)
    for k in range(260): x, y = rng.uniform(0, W), rng.uniform(1120, H); c.set_source_rgba(*col((84, 108, 80)), .35); c.set_line_width(3); c.move_to(x, y); c.line_to(x + rng.uniform(-6, 6), y - 18); c.stroke()
def s10(c): outside(c)
def s10d(c, t, T):
    lamp(c, 780, 1010, 480); gwall(c, 1130, 80, gate=(440, 650), snow=False); snowman(c, 545, 1180, 330, scarf=1, L=.9)
    p = ease(cl((t - .5) / 1.3))
    for y in (640,): c.rectangle(0, y, W, 26); c.set_source_rgb(*col((62, 74, 74))); c.fill()
    for sg in (-1, 1):
        x1 = 540 + sg * 430 * p; x0 = -20 if sg < 0 else W + 20; lo, hi = min(x0, x1), max(x0, x1)
        c.rectangle(lo, 0, hi - lo, H); c.set_source_rgb(*col((40, 24, 28))); c.fill()
        for k in range(7):
            a = lo + (hi - lo) * k / 7; g = cairo.LinearGradient(a, 0, a + (hi - lo) / 7, 0); g.add_color_stop_rgba(0, 0, 0, 0, .6); g.add_color_stop_rgba(.5, .5, .3, .33, .22); g.add_color_stop_rgba(1, 0, 0, 0, .6); c.set_source(g); c.rectangle(a, 0, (hi - lo) / 7, H); c.fill()
        oval(c, x1 + sg * 20, 1080, 52, 62, (150, 122, 100)); 
        for k in range(4): oval(c, x1 - sg * 10, 1042 + k * 26, 30, 12, (168, 138, 114))

def s11(c):
    night(c, 1150); housef(c, -60, 1010, 560, 11, snow=False, L=.5, num=False); housef(c, 560, 1010, 560, 12, snow=False, L=.5, num=False)
    c.rectangle(0, 1010, W, 180); c.set_source_rgb(*col((26, 33, 35))); c.fill(); vgrad(c, 1180, H, (44, 60, 46), (16, 24, 19))
    gwall(c, 1330, 150, gate=(250, 830), snow=False); rng = np.random.default_rng(5)
    for k in range(420): x, y = rng.uniform(0, W), rng.uniform(1340, H); c.set_source_rgba(*col((104, 130, 96)), .45); c.set_line_width(4); c.move_to(x, y); c.line_to(x + rng.uniform(-10, 10), y - 30); c.stroke()
def s11d(c, t, T):
    lamp(c, 930, 1190, 820, .9 if int(t * 11) % 17 else .4); a = ease(cl((t - T + 1.9) / .7))
    snowman(c, 540, 1510, 1120, tilt=.22 * a, L=1.0, glint=a)

def s12(c):
    vgrad(c, 0, H, (44, 50, 48), (20, 24, 24))
    for k in range(12): c.rectangle(k * 100, 0, 46, 1480); c.set_source_rgba(*col((90, 104, 98)), .12); c.fill()
    c.rectangle(0, 1480, W, 440); shaded(c, (52, 42, 34), 0, W, .7, edge=False)
    c.rectangle(400, 260, 600, 1230); c.set_source_rgb(*col((84, 94, 92))); c.fill(); c.rectangle(440, 300, 520, 1190); shaded(c, (28, 56, 60), 440, 960)
    for k in range(6): rrect(c, 60 + k * 48, 1040, 42, 360, 18); shaded(c, (150, 160, 154), 60 + k * 48, 102 + k * 48, .8)
def s12d(c, t, T):
    c.rectangle(500, 370, 400, 640); c.set_source_rgb(*col((44, 74, 80))); c.fill()
    c.save(); c.rectangle(500, 370, 400, 640); c.clip(); g = ease(cl((t - .6) / 3.6)); s = 560 + 190 * g
    for dx, dy, al in ((-12, 0, .3), (12, 6, .3), (0, -8, .35), (4, 12, .3)):       # frosted glass: a smeared white shape
        for yy_, r in ((.2, .26), (.52, .19), (.82, .15)): oval(c, 700 + dx, 1080 + 90 * g - yy_ * s + dy, r * s, r * s * .95, (196, 214, 214), al)
        rrect(c, 700 + dx - .15 * s, 1080 + 90 * g - .7 * s + dy, .3 * s, .07 * s, 20); c.set_source_rgba(*col(SCARF), al + .1); c.fill()
        for sg in (-1, 1): oval(c, 700 + dx + sg * .055 * s, 1080 + 90 * g - .85 * s + dy, .03 * s, .03 * s, COAL, al + .1)
    for k in range(30): c.set_source_rgba(1, 1, 1, .05); c.set_line_width(6); c.move_to(500, 380 + k * 22); c.line_to(900, 388 + k * 22); c.stroke()
    c.restore(); c.set_source_rgb(*col((20, 42, 46))); c.set_line_width(12); c.rectangle(500, 370, 400, 640); c.stroke()
    b = cl(t / .5); c.set_source_rgb(*col((196, 170, 110))); rrect(c, 440, 1090, 150 + 10 * b, 34, 14); c.fill(); rrect(c, 985 - 20, 1076, 50, 62, 8); c.fill(); rrect(c, 960 - 60 * (1 - b) - 60, 1092, 110, 28, 10); c.fill()
    for k in range(6): glow(c, 82 + k * 48, 1220, 190, .28 * g, (255, 110, 40))
    deg = int(18 + 14 * cl((t - 1.3) / 2.2)); rrect(c, 70, 560, 260, 190, 26); shaded(c, (190, 198, 190), 70, 330, .85); rrect(c, 96, 590, 208, 130, 10); c.set_source_rgb(*col((14, 22, 22))); c.fill(); text_center(c, f"{deg}°", 204, 694, 104, (255, 120, 60)); glow(c, 200, 655, 200, .2 * g, (255, 110, 40))

def s13(c):
    vgrad(c, 0, H, (7, 12, 15), (20, 28, 30))
    for k in range(11):           # looking down the stairs from the landing
        q = k / 10; y = 620 + 900 * q ** 1.25; y1 = 620 + 900 * min(1.1, (k + 1) / 10) ** 1.25; w = 210 + 620 * q
        c.rectangle(540 - w / 2, y, w, y1 - y + 2); shaded(c, (64, 58, 50), 540 - w / 2, 540 + w / 2, .45 + .5 * q, edge=False); c.rectangle(540 - w / 2, y1 - (y1 - y) * .28, w, (y1 - y) * .28); c.set_source_rgba(0, 0, 0, .55); c.fill()
    poly(c, [(0, 0), (435, 300), (435, 620), (125, 1520), (0, H)], (26, 36, 38)); poly(c, [(W, 0), (645, 300), (645, 620), (955, 1520), (W, H)], (22, 31, 33))
    c.rectangle(435, 300, 210, 320); c.set_source_rgb(*col((4, 7, 9))); c.fill(); c.rectangle(125, 1520, 830, 400); c.set_source_rgb(*col((58, 52, 45))); c.fill()
    for sg in (-1, 1): c.set_source_rgb(*col((70, 58, 44))); c.set_line_width(22); c.move_to(540 + sg * 120, 470); c.line_to(540 + sg * 470, 1180); c.stroke()
    dot(c, 900, 420, 120, (120, 104, 76)); dot(c, 900, 420, 102, (196, 204, 192)); 
    for k in range(12): dot(c, 900 + 84 * math.sin(k * math.pi / 6), 420 - 84 * math.cos(k * math.pi / 6), 5, (30, 36, 36))
    c.set_source_rgb(*col((20, 24, 24))); c.set_line_width(10); c.move_to(900, 420); c.line_to(952, 420); c.stroke(); c.set_line_width(7); c.move_to(900, 420); c.line_to(900, 345); c.stroke()
def s13d(c, t, T):
    for k in range(10):
        a0 = .9 + k * .36; a = cl((t - a0) / .18)
        if a <= 0: continue
        q = (k + .42) / 10; y = 620 + 900 * q ** 1.25; w = 60 + 200 * q
        oval(c, 540 + 14 * math.sin(k * 2), y, w * a, w * .17 * a, (140, 186, 192), .8); oval(c, 530, y - 2, w * .5 * a, w * .05 * a, (220, 240, 240), .8)
        for j in range(5):
            u_ = (t - a0) / .4
            if u_ < 1: dot(c, 540 + (j - 2) * w * .5 * u_, y - w * .5 * math.sin(math.pi * u_), 3 + 5 * q, (210, 236, 236), .9)
    a = cl((t - 2.6) / .4)
    if a: eyes(c, 540, 470, 19, .85 * a * (0 if 3.4 < t < 3.48 else 1), (200, 230, 226))

def s14(c):
    vgrad(c, 0, H, (10, 15, 18), (14, 20, 22))
    c.rectangle(230, 220, 620, 1060); c.set_source_rgb(*col((38, 48, 50))); c.fill(); c.rectangle(270, 260, 540, 1010); shaded(c, (48, 56, 56), 270, 810, .8)
    for y, h in ((320, 380), (770, 420)):
        for x in (320, 565): c.rectangle(x, y, 195, h); c.set_source_rgba(0, 0, 0, .28); c.fill()
    dot(c, 770, 760, 24, (170, 146, 92)); c.rectangle(0, 1290, W, 630); shaded(c, (36, 46, 50), 0, W, .6, edge=False)
def s14d(c, t, T):
    c.rectangle(270, 1262, 540, 26); c.set_source_rgb(*col(WARM)); c.fill(); poly(c, [(270, 1290), (810, 1290), (1010, 1560), (70, 1560)], WARM, .16); glow(c, 540, 1275, 420, .35)
    p = ease(cl((t - .3) / 2.1)); x = 60 + 480 * p; w = 170
    lo, hi = max(270, x - w), min(810, x + w)
    if hi > lo: c.rectangle(lo, 1258, hi - lo, 34); c.set_source_rgb(*col((6, 9, 11))); c.fill(); poly(c, [(lo, 1290), (hi, 1290), (540 + (hi - 540) * 1.7, 1560), (540 + (lo - 540) * 1.7, 1560)], (6, 9, 11), .55)
    q = ease(cl((t - 2.7) / 2.2))
    if q: 
        c.new_path(); c.move_to(540 - 250 * q, 1290); c.curve_to(540 - 330 * q, 1290 + 160 * q, 540 - 120 * q, 1290 + 250 * q, 540, 1290 + 235 * q); c.curve_to(540 + 160 * q, 1290 + 270 * q, 540 + 330 * q, 1290 + 120 * q, 540 + 250 * q, 1290); c.close_path(); c.set_source_rgba(*col((120, 170, 178)), .75); c.fill()
        oval(c, 500, 1290 + 110 * q, 130 * q, 18 * q, (230, 240, 230), .6)
    if t > 3.4: r = .5 + .5 * math.sin((t - 3.4) * 16); c.save(); c.translate(770, 760); c.rotate(.25 * r * cl((T - t))); c.rectangle(-70, -9, 80, 18); c.set_source_rgb(*col((190, 164, 104))); c.fill(); c.restore()

def s15(c):
    vgrad(c, 0, 1000, (66, 84, 86), (90, 108, 106)); c.rectangle(330, 180, 420, 800); c.set_source_rgb(*col((104, 118, 116))); c.fill(); c.rectangle(365, 215, 350, 765); c.set_source_rgb(*col((6, 10, 12))); c.fill()
    poly(c, [(365, 215), (190, 160), (190, 1060), (365, 980)], (58, 70, 70)); dot(c, 222, 620, 15, (190, 164, 104))
    vgrad(c, 980, H, (74, 86, 88), (40, 50, 52)); rng = np.random.default_rng(2)
    for k in range(700): x, y = rng.uniform(0, W), rng.uniform(985, H); c.set_source_rgba(0, 0, 0, .16); c.set_line_width(3); c.move_to(x, y); c.line_to(x + 5, y - 9); c.stroke()
    poly(c, [(820, 0), (1080, 0), (1080, 980), (820, 980)], (150, 176, 174), .18)
def s15d(c, t, T):
    c.new_path(); c.move_to(430, 985); c.curve_to(400, 1130, 560, 1240, 420, 1400); c.curve_to(330, 1520, 260, 1700, 200, H); c.line_to(980, H); c.curve_to(860, 1600, 780, 1500, 760, 1380); c.curve_to(760, 1220, 640, 1130, 650, 985); c.close_path()
    c.set_source_rgba(*col((20, 34, 40)), .78); c.fill()
    for k in range(12):
        y = 1010 + k * 48; q = k / 12; oval(c, 545 + 40 * math.sin(k * 1.7), y, 40 + 130 * q, 5 + 12 * q, (190, 222, 224), .22 + .16 * math.sin(t * 2.4 + k))
    for k in range(3): u_ = (t * .8 + k / 3) % 1; dot(c, 470 + k * 70, 215 + 765 * u_ ** 2, 6, (200, 230, 230), .8)

def s16(c):
    vgrad(c, 0, H, (66, 80, 82), (40, 52, 55))
    for k in range(9): rrect(c, 40 + k * 116, 120, 60, 420, 28); shaded(c, (52, 46, 40), 40 + k * 116, 100 + k * 116, .8)
    vgrad(c, 520, H, (132, 152, 152), (74, 92, 96))
    for x, w, L in ((-330, 560, .82), (270, 760, 1.0)):        # my pillow, half out of shot, and the other one
        c.new_path(); c.move_to(x + 30, 610); c.curve_to(x + w * .3, 570, x + w * .7, 570, x + w - 30, 610); c.curve_to(x + w + 40, 760, x + w + 40, 1080, x + w - 20, 1270); c.curve_to(x + w * .7, 1320, x + w * .3, 1320, x + 20, 1270); c.curve_to(x - 40, 1080, x - 40, 760, x + 30, 610); c.close_path()
        g = cairo.RadialGradient(x + w * .4, 800, 60, x + w * .5, 930, w * .75); g.add_color_stop_rgb(0, *col((222, 234, 230), L)); g.add_color_stop_rgb(1, *col((118, 140, 144), L)); c.set_source(g); c.fill_preserve(); c.set_source_rgba(*col((60, 78, 82)), .6); c.set_line_width(5); c.stroke()
    oval(c, 650, 940, 290, 285, (124, 152, 158), .55); oval(c, 650, 945, 250, 245, (150, 176, 180), .6)
    for a in range(16): c.set_source_rgba(*col((84, 110, 116)), .35); c.set_line_width(4); an = a * math.pi / 8 + .1; c.move_to(650 + 300 * math.cos(an), 940 + 292 * math.sin(an)); c.line_to(650 + 345 * math.cos(an + .05), 940 + 335 * math.sin(an + .05)); c.stroke()
    c.new_path(); c.move_to(-20, 1330); c.curve_to(300, 1270, 800, 1400, W + 20, 1320); c.line_to(W + 20, H); c.line_to(-20, H); c.close_path(); shaded(c, (70, 92, 98), 0, W, .9, edge=False)
def s16d(c, t, T):
    t1 = T - 2.15                      # they turn, and look
    p = ease(cl((t - t1) / .35)); blink = t1 + .95 < t < t1 + 1.05
    for sg, sd in ((-1, 5), (1, 8)):
        x, y = 650 + sg * (118 - 12 * p), 880 + (sg * 16) * (1 - p)
        oval(c, x + 6, y + 14, 66, 56, (70, 94, 100), .6)
        coal(c, x, y, 54 * (1 if not blink else 1), sd, rot=(1 - p) * sg * .9)
        if p and not blink: oval(c, x, y, 17 * p, 21 * p, (226, 255, 242), p); glow(c, x, y, 150, .7 * p, (120, 230, 200))
    for k in range(7):                 # the pillow creases into a smile
        a = math.pi * (.14 + .72 * k / 6); q = cl((t - t1 - .35 - k * .05) / .1)
        if q: oval(c, 650 + 165 * math.cos(a), 960 + 135 * math.sin(a), 17 * q, 14 * q, (34, 48, 52), .95)
    u_ = (t * .7) % 1; dot(c, 905, 1290 + 200 * u_ ** 2, 7, (210, 236, 236), .8 * (1 - u_))

B = "n10_"
S = {
 B + "00": lambda: mk(title, None, z=(1.0, 1.04, 540, 800), fog=.15, bright=1.1),
 B + "01": lambda: mk(s01, s01d, z=(1.0, 1.12, 640, 900), key="01", fog=.35),
 B + "02": lambda: mk(s02, s02d, z=(1.0, 1.08, 560, 1100), key="02", fog=.35),
 B + "03": lambda: mk(s03, s03d, z=(1.0, 1.06, 400, 1100), key="03", fog=.3),
 B + "04": lambda: mk(s04, s04d, z=(1.0, 1.04, 400, 1100), key="04", fog=.25),
 B + "05": lambda: mk(s05, s05d, z=(1.0, 1.08, 540, 1300), key="05", fog=.3),
 B + "06": lambda: mk(door9, s06d, z=(1.0, 1.10, 540, 750), key="06", fog=.1),
 B + "07": lambda: mk(s07, s07d, z=(1.0, 1.07, 560, 1080), key="07", fog=.25),
 B + "08": lambda: mk(s08, s08d, z=(1.0, 1.16, 834, 1000), key="08", fog=.35),
 B + "09": lambda: mk(s09, s09d, z=(1.0, 1.04, 540, 850), key="09", fog=.1),
 B + "10": lambda: mk(s10, s10d, z=(1.0, 1.12, 545, 1080), key="10", fog=.15),
 B + "11": lambda: mk(s11, s11d, z=(1.0, 1.14, 540, 680), key="11", fog=.3),
 B + "12": lambda: mk(s12, s12d, z=(1.0, 1.05, 600, 800), key="12", fog=.1),
 B + "13": lambda: mk(s13, s13d, z=(1.0, 1.06, 540, 700), key="13", fog=.2),
 B + "14": lambda: mk(s14, s14d, z=(1.0, 1.09, 540, 1200), key="14", fog=.15, bright=1.2),
 B + "15": lambda: mk(s15, s15d, z=(1.0, 1.06, 540, 1000), key="15", fog=.25),
 B + "16": lambda: mk(s16, s16d, z=(1.0, 1.16, 650, 930), key="16", fog=.15, fin=.3),
 B + "99": lambda: mk(ad_end, None, z=(1.0, 1.02, 540, 960), fog=.15),
}
SOUND = {"rain_default": 0.0, "waves_default": .25, "drone": 0.95,
         "rain": {B + "12": .12}, "waves": {B + "01": .6, B + "02": .5, B + "03": 1.2, B + "13": .08, B + "14": .05, B + "15": .1, B + "16": .05, B + "06": .1},
         "hits": [(B + "00", .2, 40, .5, 2, "thud"), (B + "02", 1.9, 36, .5, 1.5, "thud"), (B + "05", DUR[B + "05"] - 1.0, 35, .4, 1.5, "thud"), (B + "06", 1.2, 34, .45, 1.4, "thud"),
                  (B + "08", 1.35, 32, .6, 1.3, "thud"), (B + "10", .5, 600, .18, 3, "whoosh"), (B + "10", 1.5, 34, .6, 1.3, "thud"), (B + "11", DUR[B + "11"] - 1.6, 33, .5, 1.4, "thud"),
                  (B + "12", .45, 900, .08, 30, "bell"), (B + "14", 2.4, 32, .6, 1.2, "thud"), (B + "14", 3.5, 1250, .05, 25, "bell"), (B + "14", 3.9, 1250, .05, 25, "bell"),
                  (B + "16", DUR[B + "16"] - 2.1, 32, .9, 1.1, "thud"), (B + "16", DUR[B + "16"] - 2.1, 987, .12, 2.2, "bell"), (B + "16", DUR[B + "16"] - 2.1, 1046, .12, 2.2, "bell"), (B + "99", .1, 40, .4, 2.5, "thud")]
                 + [(B + "04", s - .05, 45, .45, 4, "thud") for s in (1.75, 3.3, 4.1, 4.9) if s < DUR[B + "04"] - .3]
                 + [(B + "13", .9 + k * .36, 900 + 130 * (k % 3), .09, 26, "bell") for k in range(10)] + [(B + "15", .4 + k * 1.1, 1050, .05, 26, "bell") for k in range(4)]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=[f"n10_{a}" for a in sys.argv[2:]] or None, name="sheet_n10", at=(0.35, 0.93))
    else: render_episode(EPN, S, DUR, "After Dark - The Snowman.mp4", SOUND)
