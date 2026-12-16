import sys, json; sys.path.insert(0, "/home/claude/ep")
from kit import *
from ep_r2 import hand_pos
from ep_r3 import DEREK
from ep_r4 import MAG
import caps as CAP

EPN = "r13"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
PAD = {"21": 1.8, "02": 0.6, "05": 0.6, "14": 1.0, "15": 0.5, "17": 0.7, "19": 0.9, "20": 0.6}
DUR = {f"{EPN}_{k:02d}": VO[f"{EPN}_{k:02d}"] + PAD.get(f"{k:02d}", 0.35) for k in range(1, 22)}
RED = {"illegal", "bucket", "party", "ruler", "castle", "forever", "bungalows", "nine", "done", "dad", "spade", "gift", "weather", "shadow", "twice", "cry", "play", "daisy", "forty", "complained"}

SAND = (222, 194, 138)
REDB = (206, 52, 44)
YEL = (244, 200, 60)
DAD = dict(coat=(88, 140, 200), pants=(196, 176, 130), hood=False, hair=(92, 62, 40), glasses=True)
DAISY = dict(coat=(236, 120, 60), pants=(240, 220, 200), hood=False, hair=(240, 196, 90))
FISH = dict(coat=(240, 200, 40), pants=(40, 50, 70), hood=False, hat=("bucket", (240, 200, 40)))

# ---------------- props ----------------
def ell(c, x, y, rx, ry):
    c.new_path(); c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()

def pig(c, x, foot, h):
    u = h / 2.85; headT = foot - 2.85 * u
    for sg in (-1, 1):
        ell(c, x + sg * 0.4 * u, headT + 0.22 * u, 0.14 * u, 0.14 * u); shaded(c, DAISY["hair"], x + sg * .4 * u - .14 * u, x + sg * .4 * u + .14 * u)

def daisy(c, x, foot, h, **kw):
    pig(c, x, foot, h); figure(c, x, foot, h, **DAISY, **kw)

def dad(c, x, foot, h, hanky=True, **kw):
    figure(c, x, foot, h, **DAD, **kw)
    u = h / 2.85; tt = foot - 2.16 * u; ht = foot - 2.85 * u
    # tie
    c.move_to(x - .07 * u, tt + .02 * u); c.line_to(x + .07 * u, tt + .02 * u); c.line_to(x + .1 * u, tt + .6 * u); c.line_to(x, tt + .72 * u); c.line_to(x - .1 * u, tt + .6 * u); c.close_path()
    shaded(c, (170, 40, 50), x - .1 * u, x + .1 * u)
    if hanky:
        rrect(c, x - .36 * u, ht - .13 * u, .72 * u, .22 * u, .08 * u); shaded(c, (244, 244, 240), x - .36 * u, x + .36 * u)
        for sg in (-1, 1): ell(c, x + sg * .38 * u, ht + .03 * u, .07 * u, .06 * u); shaded(c, (232, 232, 228), x + sg * .38 * u - .07 * u, x + sg * .38 * u + .07 * u)

def spade(c, x, y, s, ang=0.0, colr=YEL):
    """(x, y) = middle of the handle, blade points up at ang 0"""
    c.save(); c.translate(x, y); c.rotate(ang)
    rrect(c, -.05 * s, -.5 * s, .1 * s, .95 * s, .04 * s); shaded(c, colr, -.05 * s, .05 * s)
    rrect(c, -.18 * s, .4 * s, .36 * s, .1 * s, .05 * s); shaded(c, colr, -.18 * s, .18 * s)
    c.move_to(-.2 * s, -.45 * s); c.line_to(.2 * s, -.45 * s); c.line_to(.2 * s, -.8 * s); c.curve_to(.2 * s, -1.0 * s, -.2 * s, -1.0 * s, -.2 * s, -.8 * s); c.close_path()
    shaded(c, colr, -.2 * s, .2 * s)
    c.restore()

def ruler(c, x, y0, y1, w, off=0):
    c.rectangle(x - w / 2, y0, w, y1 - y0); shaded(c, (238, 208, 110), x - w / 2, x + w / 2)
    c.set_source_rgb(.15, .12, .08); c.set_line_width(4)
    n = int((y1 - y0) / 40)
    for k in range(1, n):
        L = w * (.6 if k % 5 == 0 else .3); c.move_to(x - w / 2, y0 + k * 40); c.line_to(x - w / 2 + L, y0 + k * 40)
    c.stroke()

def clipboard(c, x, y, s, ang=0.0, txt=True):
    c.save(); c.translate(x, y); c.rotate(ang)
    rrect(c, -.5 * s, -.65 * s, s, 1.3 * s, .06 * s); shaded(c, (134, 92, 56), -.5 * s, .5 * s)
    c.rectangle(-.42 * s, -.5 * s, .84 * s, 1.08 * s); c.set_source_rgb(.97, .97, .94); c.fill()
    rrect(c, -.2 * s, -.72 * s, .4 * s, .16 * s, .04 * s); shaded(c, (170, 174, 180), -.2 * s, .2 * s)
    for k in range(4):
        yy = -.3 * s + k * .24 * s
        c.rectangle(-.34 * s, yy - .06 * s, .12 * s, .12 * s); c.set_source_rgb(.2, .2, .22); c.set_line_width(.02 * s); c.stroke()
        c.move_to(-.14 * s, yy); c.line_to(.32 * s, yy); c.stroke()
    c.restore()

def inspector(c, x, foot, h, eyes="open", mouth="line", armL=14, armR=14, step=0.0, tears=0.0, t=0.0, light=1.0, clip=True, look=(0, 0), brows=None, badge=True):
    """The Sandcastle Inspector: a giant seaside bucket with a tie and a clipboard."""
    yb, yt = foot - .17 * h, foot - .84 * h          # body bottom / rim
    wb, wt = .21 * h, .31 * h
    # handle
    c.new_path(); c.save(); c.translate(x, yt); c.scale(wt * .96, .2 * h); c.arc(0, 0, 1, math.pi, 2 * math.pi); c.restore()
    c.set_source_rgb(*col((240, 240, 236), light)); c.set_line_width(.035 * h); c.stroke()
    # legs
    for sg in (-1, 1):
        off = sg * step * .04 * h; lx = x + sg * .1 * h
        c.rectangle(lx - .045 * h, yb - .02 * h, .09 * h, .17 * h - max(0, off)); shaded(c, (48, 52, 70), lx - .045 * h, lx + .045 * h, light)
        rrect(c, lx - .07 * h, foot - .05 * h - max(0, off), .14 * h, .05 * h, .02 * h); shaded(c, (24, 24, 28), lx - .07 * h, lx + .07 * h, light)
    # arms
    def arm(sg, ang):
        c.save(); c.translate(x + sg * .27 * h, yt + .27 * h); c.rotate(-sg * math.radians(ang))
        rrect(c, -.035 * h, -.03 * h, .07 * h, .32 * h, .03 * h); shaded(c, REDB, -.035 * h, .035 * h, light * .85)
        ell(c, 0, .31 * h, .048 * h, .048 * h); shaded(c, (250, 250, 246), -.05 * h, .05 * h, light)
        c.restore()
    arm(-1, armL)
    # body
    c.move_to(x - wt, yt); c.line_to(x + wt, yt); c.line_to(x + wb, yb); c.line_to(x - wb, yb); c.close_path(); shaded(c, REDB, x - wt, x + wt, light)
    rrect(c, x - wt - .025 * h, yt - .035 * h, 2 * wt + .05 * h, .07 * h, .03 * h); shaded(c, (226, 72, 60), x - wt, x + wt, light)
    # collar + tie
    ty = yt + .42 * h
    c.move_to(x - .035 * h, ty); c.line_to(x + .035 * h, ty); c.line_to(x + .045 * h, ty + .17 * h); c.line_to(x, ty + .21 * h); c.line_to(x - .045 * h, ty + .17 * h); c.close_path(); shaded(c, (36, 48, 92), x - .05 * h, x + .05 * h, light)
    for sg in (-1, 1): c.move_to(x, ty - .005 * h); c.line_to(x + sg * .09 * h, ty - .03 * h); c.line_to(x + sg * .075 * h, ty + .04 * h); c.close_path(); c.set_source_rgb(*col((248, 248, 244), light)); c.fill()
    if badge:
        rrect(c, x + .085 * h, ty + .06 * h, .085 * h, .06 * h, .01 * h); c.set_source_rgb(*col(YEL, light)); c.fill()
    # face
    ey, dx = yt + .16 * h, .105 * h
    for sg in (-1, 1):
        ex = x + sg * dx; r = .052 * h if eyes != "wide" else .064 * h
        if eyes in ("closed", "happy"):
            c.set_source_rgb(.08, .03, .03); c.set_line_width(.014 * h); c.new_path()
            if eyes == "happy": c.arc(ex, ey + .02 * h, .042 * h, math.pi * 1.1, math.pi * 1.9)
            else: c.arc(ex, ey - .015 * h, .042 * h, math.pi * .12, math.pi * .88)
            c.stroke()
        else:
            ell(c, ex, ey, r, r); c.set_source_rgb(*col((252, 252, 246), light)); c.fill()
            ell(c, ex + look[0] * .02 * h, ey + look[1] * .02 * h, r * .52, r * .52); c.set_source_rgb(.05, .04, .05); c.fill()
            ell(c, ex + look[0] * .02 * h + r * .18, ey + look[1] * .02 * h - r * .2, r * .15, r * .15); c.set_source_rgb(1, 1, 1); c.fill()
            if eyes == "narrow":
                c.new_path(); c.arc(ex, ey - r * .15, r * 1.03, math.pi, 2 * math.pi); c.close_path(); c.set_source_rgb(*col(REDB, .78 * light)); c.fill()
                c.move_to(ex - r, ey - r * .15); c.line_to(ex + r, ey - r * .15); c.set_source_rgb(.15, .03, .03); c.set_line_width(.012 * h); c.stroke()
        if brows:
            yi, yo = {"worried": (-.1, -.065), "angry": (-.055, -.095), "raised": (-.1, -.095)}[brows]
            c.set_source_rgb(.1, .03, .03); c.set_line_width(.018 * h); c.move_to(ex - sg * .045 * h, ey + yi * h); c.line_to(ex + sg * .045 * h, ey + yo * h); c.stroke()
    my = ey + .125 * h; c.set_source_rgb(.12, .03, .03); c.set_line_width(.014 * h); c.new_path()
    if mouth == "line": c.move_to(x - .05 * h, my); c.line_to(x + .05 * h, my); c.stroke()
    elif mouth == "smile": c.arc(x, my - .04 * h, .06 * h, .18 * math.pi, .82 * math.pi); c.stroke()
    elif mouth == "grin": c.arc(x, my - .03 * h, .075 * h, 0, math.pi); c.close_path(); c.fill()
    elif mouth == "frown": c.arc(x, my + .05 * h, .055 * h, 1.2 * math.pi, 1.8 * math.pi); c.stroke()
    elif mouth == "wobble":
        for k in range(21):
            px = x - .06 * h + k * .006 * h; py = my + .008 * h * math.sin(k * .95 + t * 16)
            (c.move_to if k == 0 else c.line_to)(px, py)
        c.stroke()
    elif mouth == "o": ell(c, x, my, .022 * h, .03 * h); c.fill()
    if tears > 0:
        for sg in (-1, 1):
            for k in range(3):
                ph = (t * .8 + k / 3 + (.16 if sg > 0 else 0)) % 1
                tx, ty_ = x + sg * (dx + .05 * h * ph), ey + .05 * h + .42 * h * ph
                c.new_path(); c.move_to(tx, ty_ - .05 * h); c.curve_to(tx + .035 * h, ty_, tx + .02 * h, ty_ + .025 * h, tx, ty_ + .025 * h); c.curve_to(tx - .02 * h, ty_ + .025 * h, tx - .035 * h, ty_, tx, ty_ - .05 * h)
                c.set_source_rgba(.55, .82, 1, .95 * tears * min(1, (1 - ph) * 3)); c.fill()
    arm(1, armR)
    if clip:
        a = math.radians(armL); hx, hy = x - .27 * h - .31 * h * math.sin(a), yt + .27 * h + .31 * h * math.cos(a)
        clipboard(c, hx, hy, .17 * h, ang=-.12)

def insp_hand(x, foot, h, ang, side=1):
    a = math.radians(ang); return x + side * (.27 * h + .31 * h * math.sin(a)), foot - .57 * h + .31 * h * math.cos(a)

def flag(c, x, y, s, t=0.0, colr=(206, 52, 44)):
    c.rectangle(x - .03 * s, y - s, .06 * s, s); shaded(c, (110, 80, 50), x - .03 * s, x + .03 * s)
    w = .08 * s * math.sin(t * 5 + x)
    c.move_to(x, y - s); c.line_to(x + .62 * s, y - .78 * s + w); c.line_to(x, y - .52 * s); c.close_path(); c.set_source_rgb(*col(colr)); c.fill()

def tower(c, x, base, w, h, light=1.0, win=True, lit=False, cren=4, colr=SAND, taper=.06):
    top = base - h
    c.move_to(x - w / 2 - taper * w, base); c.line_to(x - w / 2, top); c.line_to(x + w / 2, top); c.line_to(x + w / 2 + taper * w, base); c.close_path(); shaded(c, colr, x - w / 2, x + w / 2, light)
    rw = w * 1.16; mh = min(.2 * w, 60)
    c.rectangle(x - rw / 2, top - .5 * mh, rw, mh); shaded(c, colr, x - rw / 2, x + rw / 2, light)
    mw = rw / (2 * cren - 1)
    for k in range(cren): c.rectangle(x - rw / 2 + 2 * k * mw, top - 1.4 * mh, mw, mh); shaded(c, colr, x - rw / 2, x + rw / 2, light * 1.02)
    if win:
        ww, wh = .2 * w, .32 * w; n = max(1, int((h - .5 * w) / (.75 * w)))
        for k in range(n):
            wy = top + .45 * w + k * .75 * w
            if wy + wh > base - 20: break
            c.new_path(); c.rectangle(x - ww / 2, wy, ww, wh); c.arc(x, wy, ww / 2, math.pi, 2 * math.pi); c.set_source_rgb(*(col((255, 214, 120)) if lit else col((92, 70, 44), light))); c.fill()

def grains(c, x0, x1, y0, y1, n, seed=4, a=.25):
    r = np.random.default_rng(seed)
    for _ in range(n):
        c.rectangle(r.uniform(x0, x1), r.uniform(y0, y1), 4, 3); c.set_source_rgba(*( (.35, .25, .12) if r.random() < .6 else (1, .95, .8)), a); c.fill()

def castle(c, x, base, s, t=0.0, level=3, light=1.0, lit=False, flags=True, gate=True):
    """Big sandcastle. s = height of the tallest tower."""
    if level >= 3:
        for sg in (-1, 1): tower(c, x + sg * .2 * s, base, .15 * s, .78 * s, light * .86, lit=lit)
        tower(c, x, base, .2 * s, s, light * .94, lit=lit)
        if flags:
            flag(c, x, base - s - .03 * s, .13 * s, t)
            for sg in (-1, 1): flag(c, x + sg * .2 * s, base - .8 * s, .1 * s, t, YEL if sg < 0 else (60, 130, 190))
    if level >= 2:
        for sg in (-1, 1):
            tower(c, x + sg * .33 * s, base, .15 * s, .46 * s, light, lit=lit)
            if flags: flag(c, x + sg * .33 * s, base - .48 * s, .09 * s, t)
    c.rectangle(x - .3 * s, base - .28 * s, .6 * s, .28 * s); shaded(c, SAND, x - .34 * s, x + .34 * s, light * 1.03)
    n = 8; mw = .6 * s / (2 * n - 1)
    for k in range(n): c.rectangle(x - .3 * s + 2 * k * mw, base - .31 * s, mw, .035 * s); shaded(c, SAND, x - .34 * s, x + .34 * s, light * 1.03)
    if gate:
        c.new_path(); c.arc(x, base - .12 * s, .065 * s, math.pi, 2 * math.pi); c.line_to(x + .065 * s, base); c.line_to(x - .065 * s, base); c.close_path(); c.set_source_rgb(*col((70, 50, 32))); c.fill()

def small_castle(c, x, base, s):
    for dx in (-.42, .42): tower(c, x + dx * s, base, .34 * s, .5 * s, win=False, cren=3)
    tower(c, x, base, .5 * s, .85 * s, win=True, cren=3)

# ---------------- backgrounds ----------------
def beach(c, hz=1050, sand_y=1400, lh=300, lhx=900, sunset=False, dark=1.0):
    if sunset:
        vgrad(c, 0, hz, (92, 60, 110), (250, 160, 96)); sea(c, hz, sand_y, (190, 120, 110), (90, 70, 100), glint=.2)
        sc = (206, 156, 108)
    else:
        sky(c, hz, (104, 122, 138), (168, 176, 180)); sea(c, hz, sand_y, (96, 118, 130), (70, 88, 98), glint=.14); sc = (214, 188, 136)
    town(c, -20, 430, hz, sc=.55, dim=.95, windows=.2)
    if lh:
        rocks(c, lhx - lh * .35, hz + 4, lh * .6, 40); l_ = lighthouse(c, lhx, hz - 4, lh, dim=.98); lamp_window(c, l_, sunset)
    vgrad(c, sand_y, H, sc, tuple(v * .72 for v in sc))
    c.set_source_rgba(1, 1, 1, .5); c.set_line_width(7); c.new_path()
    for k in range(55):
        (c.move_to if k == 0 else c.line_to)(k * 20, sand_y + 7 * math.sin(k * .55))
    c.stroke(); grains(c, 0, W, sand_y + 15, H, 900)

def home(c):
    vgrad(c, 0, 1350, (226, 210, 186), (200, 182, 156)); c.rectangle(0, 1350, W, 570); shaded(c, (130, 92, 62), 0, W, .85, edge=False)
    c.rectangle(660, 330, 290, 350); shaded(c, (92, 62, 42), 660, 950); c.rectangle(685, 355, 240, 300); c.set_source_rgb(*col((168, 190, 200))); c.fill()
    c.rectangle(685, 560, 240, 95); c.set_source_rgb(*col(SAND)); c.fill(); c.save(); small_castle(c, 805, 630, 170); c.restore()

def tag(c, text, y=260, size=90, bg=(36, 48, 92)):
    c.select_font_face("Anton"); c.set_font_size(size); e = c.text_extents(text)
    rrect(c, 540 - e[2] / 2 - 44, y - size * 1.12, e[2] + 88, size * 1.5, 22); c.set_source_rgb(*col(bg)); c.fill(); text_center(c, text, 540, y, size, (250, 246, 236))

# ---------------- scenes ----------------
def s01_bg(c):
    beach(c, lh=330, lhx=930)
    board(c, 90, 330, 800, 800, [("PORT SOLACE - RULE #13", 90, 54, (120, 34, 30)), ("SANDCASTLES", 240, 122, (25, 25, 28)), ("TALLER THAN", 385, 112, (25, 25, 28)), ("THE LIGHTHOUSE", 525, 112, (25, 25, 28)), ("ARE ILLEGAL", 690, 132, (196, 38, 34))])
    small_castle(c, 860, 1800, 200)
def s02_dyn(c, t, T, st):
    cut = VO["r13_02"] * .79
    if t < cut:
        inspector(c, 540, 1800, 1500, light=.1, clip=True, eyes="closed", badge=False)
        c.rectangle(0, 0, W, H); c.set_source_rgba(.08, .1, .16, .55); c.fill()
    else:
        p = t - cut; b = 26 * math.exp(-p * 5) * math.sin(p * 30)
        inspector(c, 540, 1800 + b, 1500, eyes="open", mouth="line", brows="raised")
def party(c):
    vgrad(c, 0, 1400, (120, 70, 130), (170, 100, 140)); c.rectangle(0, 1400, W, 520); shaded(c, (90, 60, 50), 0, W, .9, edge=False)
    c.rectangle(220, 380, 640, 640); c.set_source_rgb(*col((240, 236, 226))); c.fill(); c.rectangle(250, 410, 580, 580); c.set_source_rgb(*col((70, 88, 108))); c.fill()
    r = np.random.default_rng(3)
    for k in range(12):
        x = k * 98; c.move_to(x, 180 + 30 * math.sin(k)); c.line_to(x + 90, 180 + 30 * math.sin(k)); c.line_to(x + 45, 270 + 30 * math.sin(k)); c.close_path(); c.set_source_rgb(*col([YEL, REDB, (70, 160, 190), (100, 180, 90)][k % 4])); c.fill()
def s03_bg(c):
    beach(c, hz=1250, sand_y=1480, lh=560, lhx=900)
def s03_dyn(c, t, T, st):
    if t < VO["r13_03"] * .6:
        inspector(c, 370, 1780, 1420, eyes="narrow", mouth="line", look=(.6, .4), armL=40)
        for k, x in enumerate((690, 780, 990)): figure(c, x, 1860, 210, coat=[(90, 60, 110), (60, 100, 120), (150, 120, 60)][k], hood=False, hair=(60, 50, 40), view="back")
    else:
        party(c)
        c.save(); c.rectangle(250, 410, 580, 580); c.clip(); inspector(c, 540, 1900, 1500, eyes="open", mouth="frown", brows="worried", look=(0, .7), clip=False); c.restore()
        c.rectangle(532, 410, 16, 580); c.set_source_rgb(*col((240, 236, 226))); c.fill()
        for k, x in enumerate((170, 420, 680, 920)):
            b = 22 * abs(math.sin(t * 6 + k)); figure(c, x, 2040 - b, 620, coat=[(60, 150, 160), (200, 90, 120), (90, 150, 80), (230, 170, 60)][k], hood=False, hair=[(60, 50, 40), (200, 160, 80), (30, 30, 30), (150, 80, 40)][k], eyes="happy", mouth="grin", armL=162, armR=162)
            u = 620 / 2.85; top = 2040 - b - 2.88 * u
            c.move_to(x - .2 * u, top); c.line_to(x, top - .5 * u); c.line_to(x + .2 * u, top); c.close_path(); shaded(c, [YEL, REDB, (70, 160, 190), YEL][k], x - .2 * u, x + .2 * u)
def s04_bg(c):
    beach(c, hz=1150, sand_y=1450, lh=380, lhx=940)
    for k, x in enumerate((150, 480, 820)): small_castle(c, x, 1860, 150)
def s04_dyn(c, t, T, st):
    x = 620 - 230 * t / T; sp = math.sin(t * 6); b = 12 * abs(math.cos(t * 6))
    inspector(c, x, 1740 - b, 1250, eyes="narrow", mouth="line", look=(.3, .9), step=sp, armR=35)
    hx, hy = insp_hand(x, 1740 - b, 1250, 35); ruler(c, hx, 330, 1800, 70); ell(c, hx, hy, 60, 60); shaded(c, (250, 250, 246), hx - 60, hx + 60)
TOUR = dict(coat=(70, 160, 110), pants=(172, 150, 112), hood=False, hair=(70, 46, 30))
def sand_man(c, x, base, s, t):
    for sg in (-1, 1): tower(c, x + sg * 330, base, 220, .5 * s, win=False, cren=3)
    tower(c, x, base, 470, s, win=False, cren=4)
    y = base - .81 * s; bl = (t % 2.2) < .12
    for sg in (-1, 1):
        if bl: c.move_to(x + sg * 100 - 26, y); c.line_to(x + sg * 100 + 26, y); c.set_source_rgb(.1, .07, .04); c.set_line_width(10); c.stroke()
        else:
            ell(c, x + sg * 100, y, 50, 50); c.set_source_rgb(1, 1, .96); c.fill(); ell(c, x + sg * 100, y, 25, 25); c.set_source_rgb(.06, .05, .05); c.fill()
    ell(c, x, y + 130, 24, 34); c.set_source_rgb(.2, .12, .06); c.fill()
def mould(c, x, rim, h):
    """upside-down bucket, open rim at the bottom"""
    c.move_to(x - .5 * h, rim); c.line_to(x + .5 * h, rim); c.line_to(x + .35 * h, rim - h); c.line_to(x - .35 * h, rim - h); c.close_path(); shaded(c, REDB, x - .5 * h, x + .5 * h)
    rrect(c, x - .54 * h, rim - .05 * h, 1.08 * h, .1 * h, .04 * h); shaded(c, (226, 72, 60), x - .5 * h, x + .5 * h)
    for sg in (-1, 1): ell(c, x + sg * .15 * h, rim - .42 * h, .07 * h, .07 * h); c.set_source_rgb(1, 1, .96); c.fill(); ell(c, x + sg * .15 * h, rim - .38 * h, .035 * h, .035 * h); c.set_source_rgb(.05, .04, .05); c.fill()
    c.move_to(x - .08 * h, rim - .62 * h); c.line_to(x + .08 * h, rim - .62 * h); c.set_source_rgb(.12, .03, .03); c.set_line_width(.02 * h); c.stroke()
def s05_dyn(c, t, T, st):
    v = VO["r13_05"]; a, b, d = v * .25, v * .42, v * .67
    if t < b:
        figure(c, 540, 1800, 760, **TOUR, eyes="up" if t > a * .5 else "happy", mouth="o" if t > a * .5 else "smile"); small_castle(c, 880, 1800, 300)
    else: sand_man(c, 540, 1800, 930, t)
    if t > a:
        if t < b: rim = 500 + 1330 * ease((t - a) / (b - a))
        elif t < d: rim = 1830 + (14 * math.sin(t * 45) if t < d - .3 else 0)
        else: rim = 1830 - 1500 * ease((t - d) / .7)
        mould(c, 540, rim, 1080)
def bungalow(c, x, base, w):
    h = .34 * w; c.rectangle(x - w / 2, base - h, w, h); shaded(c, SAND, x - w / 2, x + w / 2)
    c.move_to(x - .58 * w, base - h); c.line_to(x - .38 * w, base - h - .24 * w); c.line_to(x + .38 * w, base - h - .24 * w); c.line_to(x + .58 * w, base - h); c.close_path(); shaded(c, (204, 172, 116), x - .58 * w, x + .58 * w)
    c.rectangle(x - .06 * w, base - .25 * w, .12 * w, .25 * w); c.set_source_rgb(*col((100, 74, 46))); c.fill()
    for sg in (-1, 1): c.rectangle(x + sg * .28 * w - .08 * w, base - .24 * w, .16 * w, .12 * w); c.set_source_rgb(*col((100, 74, 46))); c.fill()
def s06_dyn(c, t, T, st):
    for k, x in enumerate((290, 790)):
        figure(c, x, 1660, 960, **FISH, eyes="narrow" if k else "open", mouth="tight", armR=14 + (26 * abs(math.sin(t * 3)) if k == 0 else 0)); bungalow(c, x, 1830, 400)
    if t > T * .3: bubble(c, 540, 400, "LOVELY. NO STAIRS.", 82, tail=(-1, 1))
def s07_dyn(c, t, T, st):
    figure(c, 330, 1830, 1080, **DEREK, eyes="happy", mouth="smile", armR=70)
    u = 1080 / 2.85; hy = 1830 - 2.85 * u
    if t > VO["r13_07"] * .64:
        p = ease((t - VO["r13_07"] * .64) / .5); y0 = hy + .5 * u
        c.move_to(330 - .3 * u, y0 - .06 * u); c.line_to(330 + .3 * u, y0 - .06 * u); c.curve_to(330 + .3 * u, y0 + .6 * u * p, 330 + .1 * u, y0 + 1.15 * u * p, 330, y0 + 1.3 * u * p); c.curve_to(330 - .1 * u, y0 + 1.15 * u * p, 330 - .3 * u, y0 + .6 * u * p, 330 - .3 * u, y0 - .06 * u); shaded(c, (226, 226, 224), 330 - .3 * u, 330 + .3 * u)
        c.move_to(330 - .06 * u, y0 + .02 * u); c.line_to(330 + .06 * u, y0 + .02 * u); c.set_source_rgb(.1, .08, .08); c.set_line_width(.03 * u); c.stroke()
        tag(c, "9 YEARS LATER", 270, 96)
    x = 790; rrect(c, x - 150, 1000, 300, 830, 20); shaded(c, SAND, x - 150, x + 150); c.new_path(); c.arc(x, 1010, 175, math.pi, 2 * math.pi); c.close_path(); shaded(c, SAND, x - 175, x + 175, 1.03)
    rrect(c, x - 95, 1090, 190, 34, 12); c.set_source_rgb(*col((80, 58, 34))); c.fill(); c.rectangle(x - 80, 1160, 160, 100); c.set_source_rgba(.4, .28, .14, .5); c.set_line_width(6); c.stroke()
def s08_dyn(c, t, T, st):
    p = ease((t - .5) / .5); gy = 1780
    figure(c, 400, 1830, 1150, **MAG, glasses=True, eyes="narrow", mouth="shout" if t > T * .86 else "line", brows="angry", armR=48)
    flag(c, 770, gy - 300 * (1 - p), 480, t)
    ell(c, 770, gy + 6, 100, 24); shaded(c, SAND, 670, 870, .9)
    if t > T * .86: bubble(c, 640, 330, "DONE.", 170, tail=(-1, 1))
def s09_dyn(c, t, T, st): dad(c, 420, 1860 - 4 * abs(math.sin(t * 3)), 1200, hanky=False, eyes="open" if (t % 2) > .12 else "closed", mouth="smile", brows="raised")
def s10_bg(c):
    vgrad(c, 0, 1350, (190, 198, 200), (160, 168, 170)); c.rectangle(0, 1350, W, 570); shaded(c, (96, 100, 108), 0, W, .8, edge=False)
    c.rectangle(90, 300, 380, 420); c.set_source_rgb(.97, .97, .95); c.fill(); c.rectangle(90, 300, 380, 100); c.set_source_rgb(*col(REDB)); c.fill()
    text_center(c, "WEEK", 280, 378, 70, (250, 250, 246)); text_center(c, "51", 280, 660, 230, (40, 40, 46))
    c.rectangle(600, 300, 400, 300); c.set_source_rgb(.97, .97, .95); c.fill(); c.set_source_rgb(.3, .34, .4); c.set_line_width(5)
    for k in range(5): c.move_to(630, 350 + k * 50); c.line_to(970, 350 + k * 50)
    for k in range(4): c.move_to(660 + k * 95, 330); c.line_to(660 + k * 95, 570)
    c.stroke()
def s10_dyn(c, t, T, st):
    dad(c, 540, 2050, 1250, hanky=False, eyes="narrow", mouth="line", armL=20 + 4 * math.sin(t * 14), armR=20 - 4 * math.sin(t * 14))
    c.rectangle(0, 1520, W, 60); shaded(c, (150, 110, 74), 0, W); c.rectangle(0, 1580, W, 340); shaded(c, (116, 84, 56), 0, W, .9)
    for k in range(7): c.rectangle(90, 1500 - k * 22, 220, 20); shaded(c, (240, 240, 234), 90, 310)
    rrect(c, 720, 1430, 210, 90, 14); shaded(c, (60, 64, 72), 720, 930); c.rectangle(740, 1445, 170, 34); c.set_source_rgb(*col((160, 220, 160))); c.fill()
def s11_dyn(c, t, T, st):
    cut = VO["r13_11"] * .5
    for k, x in enumerate((150, 930)):
        figure(c, x, 1840, 560, coat=[(90, 160, 180), (200, 110, 160)][k], pants=(70, 80, 110), hood=False, hair=[(60, 40, 30), (30, 26, 26)][k], eyes="wide" if t > cut else "happy", mouth="frown" if t > cut else "grin", brows="worried" if t > cut else None, armR=20 if k else 60, armL=60 if k else 20)
    if t < cut:
        dad(c, 540, 1840, 1150, eyes="wide", mouth="line"); spade(c, 830, 1520, 170, 0)
    else:
        sh = 6 * math.sin(t * 34); dad(c, 540 + sh, 1840, 1150, eyes="wide", mouth="grin", brows="angry", armR=158, armL=40)
        hx, hy = hand_pos(540 + sh, 1840, 1150, 158); spade(c, hx, hy - 20, 330, .15)
def s12_dyn(c, t, T, st):
    late = t > VO["r13_12"] * .81
    dad(c, 300, 1840, 1150, eyes="narrow" if late else "open", mouth="grin" if late else "smile", brows="angry" if late else None)
    daisy(c, 760, 1840, 800, eyes="happy", mouth="grin", armR=30)
    hx, hy = hand_pos(760, 1840, 800, 30); spade(c, hx, hy, 150, .3)
    if late: bubble(c, 600, 420, "JUST A SMALL ONE.", 92, tail=(1, 1))
def s13_bg(c): beach(c, hz=1150, sand_y=1450, lh=420, lhx=960)
def s13_dyn(c, t, T, st):
    late = t > VO["r13_13"] * .56
    if not late:
        castle(c, 500, 1640, 900, t, level=2); p = ease((t - .7) / .8)
        c.move_to(440, 1640); c.line_to(560, 1640); c.line_to(560 + 40 * p, 1640 - 130 * (1 - p) + 110 * p); c.line_to(440 - 40 * p, 1640 - 130 * (1 - p) + 110 * p); c.close_path(); shaded(c, (134, 92, 56), 400, 600)
        tag(c, "1 PM", 270, 110); dad(c, 880, 1860, 520, eyes="wide", mouth="grin", armR=60 + 20 * math.sin(t * 9))
    else:
        castle(c, 440, 1640, 1080, t, level=3)
        c.rectangle(620, 1560, 400, 270); shaded(c, SAND, 620, 1020, 1.05)
        for k in range(8): c.rectangle(600 + k * 55, 1500, 55, 80); c.set_source_rgb(*col(REDB if k % 2 else (246, 242, 232))); c.fill()
        c.rectangle(660, 1610, 320, 130); c.set_source_rgb(*col((92, 70, 44))); c.fill()
        rrect(c, 590, 1110, 440, 120, 16); shaded(c, (36, 48, 92), 590, 1030); text_center(c, "GIFT SHOP", 810, 1205, 96, YEL)
        for x in (640, 975): c.rectangle(x, 1230, 12, 270); c.set_source_rgb(.3, .22, .14); c.fill()
        tag(c, "3 PM", 270, 110); daisy(c, 820, 1755, 330, eyes="open", mouth="line"); c.rectangle(640, 1735, 360, 100); shaded(c, SAND, 620, 1020, 1.0)
def s14_bg(c): beach(c, hz=1350, sand_y=1560, lh=330, lhx=930, sunset=True)
def s14_dyn(c, t, T, st):
    castle(c, 470, 1720, 1400, t, level=3, lit=True, light=.92)
    for k, (x, y, s) in enumerate(((330, 420, 250), (640, 540, 290), (300, 760, 210))): cloud(c, x + 18 * math.sin(t * .8 + k), y, s, base=(84, 80, 104))
    if (t % 1.3) < .16 and t > .6:
        c.new_path(); c.move_to(690, 620); c.line_to(640, 760); c.line_to(700, 760); c.line_to(650, 920); c.set_source_rgb(1, .97, .7); c.set_line_width(14); c.stroke()
        c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, .12); c.fill()
    dad(c, 800, 1860, 250, eyes="happy", mouth="grin", armL=140, armR=140); daisy(c, 910, 1860, 160, eyes="up", mouth="o")
def s14_rain(f, t, T, st): return add_rain_region(f, t, 200, 800, 650, 1250, .8)
def s15_bg(c): beach(c, hz=1050, sand_y=1380, lh=300, lhx=920, sunset=True)
def s15_dyn(c, t, T, st):
    p = ease((t - 1.0) / (T - 1.6)); k = 0 if t < .2 else 1
    sh = 14 * math.sin(t * 60) * max(0, 1 - ((t * 1.4) % 1) * 2.2)
    dad(c, 330, 1840 + sh, 1100, eyes="wide" if t > 1.2 else "happy", mouth="o" if t > 1.2 else "grin", armR=20)
    daisy(c, 770, 1840 + sh, 780, eyes="up" if t > 1.2 else "happy", mouth="o" if t > 1.2 else "grin")
    # bucket shaped shadow sliding over everything
    y = H + 200 - 2100 * p
    c.new_path(); c.move_to(120, H + 60); c.line_to(30, y + 260); c.line_to(1050, y + 260); c.line_to(960, H + 60); c.close_path(); c.set_source_rgba(.05, .03, .1, .6); c.fill()
    c.new_path(); c.save(); c.translate(540, y + 260); c.scale(480, 300); c.arc(0, 0, 1, math.pi, 2 * math.pi); c.restore(); c.set_source_rgba(.05, .03, .1, .6); c.set_line_width(46); c.stroke()
def s16_bg(c): beach(c, hz=1250, sand_y=1560, lh=260, lhx=980, sunset=True)
def s16_dyn(c, t, T, st):
    v = VO["r13_16"]; second = t > v * .52
    castle(c, 330, 1740, 1250, t, level=3, lit=True, light=.95)
    inspector(c, 815, 1800, 1280, eyes="narrow" if not second else "open", mouth="line", brows="raised" if second else None, look=(-.9, -.6 + (.9 * math.sin(t * 2.5))), armL=62, clip=False, light=.95)
    hx, hy = insp_hand(815, 1800, 1280, 62, -1); p = ease(t / 1.0); y = 420 if not second else 420 - 60 * abs(math.sin((t - v * .52) * 2))
    ruler(c, hx, y + 1100 * (1 - p), 1760, 74); ell(c, hx, hy, 58, 58); shaded(c, (250, 250, 246), hx - 58, hx + 58)
    for k, x in enumerate((90, 230, 370, 520)):
        if k == 1: dad(c, x, 1890, 270, eyes="wide", mouth="tight")
        elif k == 2: daisy(c, x, 1890, 190, eyes="wide", mouth="tight")
        else: figure(c, x, 1890, 250, coat=(90, 60, 110) if k == 0 else (60, 100, 120), hood=False, hair=(60, 50, 40), eyes="wide", mouth="tight")
def s17_dyn(c, t, T, st):
    cut = VO["r13_17"] * .66; cry = ease((t - cut) / .5)
    inspector(c, 540 + 5 * cry * math.sin(t * 22), 2350, 2350, eyes="open" if cry < .5 else "closed", mouth="line" if cry < .3 else "wobble", brows="worried", tears=cry, t=t, clip=False, look=(0, .3))
    q = t - .5
    if q < 1.6: clipboard(c, 230 - 60 * max(0, q), 1250 + 900 * max(0, q) ** 2, 330, ang=-.1 - 1.2 * max(0, q))
def s18_bg(c): beach(c, hz=1050, sand_y=1380, lh=300, lhx=900)
def s18_dyn(c, t, T, st):
    for k, x in enumerate((90, 230, 360)):
        b = 16 * abs(math.sin(t * 6 + k)); figure(c, x, 1620 - b, 270, coat=[(90, 160, 180), (200, 110, 160), (230, 170, 60)][k], hood=False, hair=(70, 50, 36), eyes="happy", mouth="grin", armL=70, armR=70)
    small_castle(c, 230, 1700, 130)
    inspector(c, 730, 1840, 1000, eyes="open", mouth="frown", brows="worried", look=(-1, .5), clip=False, armL=6, armR=6)
def sepia(f, t, T, st):
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY); s = cv2.merge([cv2.convertScaleAbs(g, alpha=.66), cv2.convertScaleAbs(g, alpha=.88), cv2.convertScaleAbs(g, alpha=1.06)])
    return cv2.addWeighted(s, .82, f, .18, 0)
def s19_dyn(c, t, T, st):
    inspector(c, 760, 1860, 1560, eyes="wide", mouth="o" if t < T * .55 else "smile", brows="raised", look=(-.8, .9), clip=False, armL=34, light=.97)
    daisy(c, 220, 1850, 760, eyes="happy", mouth="grin", armR=118 + 4 * math.sin(t * 5))
    hx, hy = hand_pos(220, 1850, 760, 118); spade(c, hx + 10, hy - 30, 220, .25)
def s20_bg(c): beach(c, hz=1350, sand_y=1560, lh=0)
def s20_dyn(c, t, T, st):
    if t < VO["r13_20"] * .66:
        castle(c, 540, 1740, 1400, t, level=3, lit=True)
        inspector(c, 900, 1860, 620, eyes="happy", mouth="grin", clip=False, armL=20, armR=150 + 10 * math.sin(t * 7)); hx, hy = insp_hand(900, 1860, 620, 150); spade(c, hx, hy - 20, 170, .1)
        dad(c, 190, 1860, 430, eyes="happy", mouth="grin", armL=140, armR=40); daisy(c, 370, 1860, 290, eyes="happy", mouth="grin", armL=60, armR=140)
        rrect(c, 300, 1440 - 10, 480, 110, 14); shaded(c, (134, 92, 56), 300, 780); text_center(c, "40 BEDROOMS", 540, 1512, 74, (250, 246, 236))
    else:
        sky(c, 1500, (104, 122, 138), (168, 176, 180)); sea(c, 1500, H, (96, 118, 130), (70, 88, 98))
        [rocks(c, a, 1700, 420, 190, c=(62, 66, 72), seed=q) for a, q in ((200, 2), (500, 5), (380, 8))]; lh = lighthouse(c, 560, 1700, 1300, dim=1.0); lamp_window(c, lh, True, .8)
        # grumpy face on the tower
        y = 1040
        for sg in (-1, 1):
            ell(c, 560 + sg * 52, y, 40, 40); c.set_source_rgb(1, 1, .96); c.fill(); ell(c, 560 + sg * 52 - 12, y + 6, 20, 20); c.set_source_rgb(.05, .05, .06); c.fill()
            c.move_to(560 + sg * 14, y - 34); c.line_to(560 + sg * 96, y - 66); c.set_source_rgb(.1, .08, .08); c.set_line_width(16); c.stroke()
        c.new_path(); c.arc(560, y + 130, 46, 1.2 * math.pi, 1.8 * math.pi); c.set_line_width(12); c.stroke()
        bubble(c, 560, 250, "I WAS HERE FIRST.", 96, tail=(1, 1))

BE = lambda c: beach(c)
S = {
 "r13_01": lambda: scene(s01_bg, None, z=(1.0, 1.06, 540, 900), rain=0.2, fog=0.1),
 "r13_02": lambda: scene(BE, s02_dyn, z=(1.0, 1.05, 540, 800), rain=0.2, fog=0.1),
 "r13_03": lambda: scene(s03_bg, s03_dyn, z=(1.0, 1.04, 540, 900), rain=lambda t, T: 0.2 if t < VO["r13_03"] * .6 else 0, fog=0),
 "r13_04": lambda: scene(s04_bg, s04_dyn, z=(1.0, 1.0, 540, 960), rain=0.2, fog=0.1),
 "r13_05": lambda: scene(BE, s05_dyn, z=(1.0, 1.04, 540, 1300), rain=0.2, fog=0),
 "r13_06": lambda: scene(BE, s06_dyn, z=(1.0, 1.04, 540, 1200), rain=0.2, fog=0),
 "r13_07": lambda: scene(BE, s07_dyn, z=(1.0, 1.04, 540, 1100), rain=0.2, fog=0),
 "r13_08": lambda: scene(BE, s08_dyn, z=(1.0, 1.04, 540, 1000), rain=0.2, fog=0),
 "r13_09": lambda: scene(home, s09_dyn, z=(1.0, 1.06, 420, 1000), rain=0, fog=0),
 "r13_10": lambda: scene(s10_bg, s10_dyn, z=(1.0, 1.05, 540, 1000), rain=0, fog=0),
 "r13_11": lambda: scene(BE, s11_dyn, z=(1.0, 1.05, 540, 1000), rain=0.1, fog=0),
 "r13_12": lambda: scene(BE, s12_dyn, z=(1.0, 1.04, 540, 1100), rain=0.1, fog=0),
 "r13_13": lambda: scene(s13_bg, s13_dyn, z=(1.0, 1.03, 540, 1200), rain=0.1, fog=0),
 "r13_14": lambda: scene(s14_bg, s14_dyn, z=(1.06, 1.0, 540, 1300), rain=0, fog=0.1, rain_fn=s14_rain),
 "r13_15": lambda: scene(s15_bg, s15_dyn, z=(1.0, 1.04, 540, 1200), rain=0, fog=0.1),
 "r13_16": lambda: scene(s16_bg, s16_dyn, z=(1.0, 1.04, 300, 900), rain=0, fog=0.1),
 "r13_17": lambda: scene(s15_bg, s17_dyn, z=(1.0, 1.05, 540, 800), rain=0, fog=0),
 "r13_18": lambda: scene(s18_bg, s18_dyn, z=(1.0, 1.06, 700, 1200), rain=0.2, fog=0.1, post=sepia),
 "r13_19": lambda: scene(s15_bg, s19_dyn, z=(1.0, 1.04, 540, 1100), rain=0, fog=0),
 "r13_20": lambda: scene(s20_bg, s20_dyn, z=(1.0, 1.03, 540, 1200), rain=0.1, fog=0),
 "r13_21": lambda: endcard("RULE #13", ["NEVER BUILD A SANDCASTLE", "TALLER THAN THE LIGHTHOUSE"]),
}
V = lambda k, f: VO[f"r13_{k}"] * f
SOUND = {"rain_default": 0.15, "waves_default": 0.8, "drone": 0.2, "rain": {**{f"r13_{k}": 0 for k in ("09", "10", "15", "16", "17", "19")}, "r13_14": 0.6, "r13_21": 0.5}, "waves": {"r13_09": 0, "r13_10": 0},
         "hits": [("r13_02", V("02", .79), 220, .35, 2, "boing"), ("r13_03", V("03", .6), 660, .15, 4, "bell"), ("r13_04", .3, 45, .4, 3, "thud"), ("r13_04", 1.35, 45, .4, 3, "thud"), ("r13_04", 2.4, 45, .4, 3, "thud"),
                  ("r13_05", V("05", .25), 0, .4, 0, "whoosh"), ("r13_05", V("05", .42), 45, .6, 2.5, "thud"), ("r13_05", V("05", .67), 260, .35, 2, "boing"), ("r13_08", .95, 90, .4, 4, "thud"),
                  ("r13_11", V("11", .5), 0, .4, 0, "whoosh"), ("r13_13", .1, 880, .15, 4, "bell"), ("r13_13", V("13", .56), 880, .15, 4, "bell"), ("r13_14", .7, 32, .7, 1.2, "thud"), ("r13_14", 2.0, 32, .6, 1.2, "thud"),
                  ("r13_15", .1, 38, .7, 2, "thud"), ("r13_15", .8, 38, .8, 2, "thud"), ("r13_15", 1.5, 38, .9, 2, "thud"), ("r13_17", 1.2, 110, .4, 5, "thud"), ("r13_19", V("19", .9), 784, .2, 2, "bell"), ("r13_19", V("19", .9) + .18, 988, .2, 2, "bell"),
                  ("r13_20", V("20", .66), 180, .3, 2, "boing"), ("r13_21", 0.0, 40, .4, 2.5, "thud")]}
CAPS = CAP.build(EPN, "scripts_r13.json", RED); CAPS.pop("r13_21")

if __name__ == "__main__":
    if sys.argv[1] == "preview":
        ids = [f"r13_{a}" for a in sys.argv[2].split(",")] if len(sys.argv) > 2 else None
        at = tuple(float(a) for a in sys.argv[3].split(",")) if len(sys.argv) > 3 else (0.3, 0.85)
        preview(S, DUR, ids=ids, name=f"sheet_{EPN}", caps=CAPS, at=at)
    else: render_episode(EPN, S, DUR, "Port Solace - Rule 13 - The Sandcastle.mp4", SOUND, caps=CAPS)
