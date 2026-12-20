import sys, json; sys.path.insert(0, "/home/claude/ep")
import kit
from kit import *
from ep_r2 import harbour_day, hand_pos
from ep_r3 import DEREK, street
from ep_r4 import MAG
from ep_r5 import ferret_sit, town_hall
from ep_r6 import ron, STEVE
from ep_r16 import ell, plate_sign, xmas_tree, lounge, house_front, window, window_bars, night_house
import caps as CAP

EPN = "r17"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
PAD = {"20": 1.8, "02": 0.6, "03": 0.6, "04": 0.7, "05": 0.7, "07": 0.6, "08": 0.7, "10": 0.6, "12": 0.6, "13": 0.8, "14": 0.7, "15": 0.8, "16": 0.8, "17": 0.9, "18": 0.7, "19": 1.0}
DUR = {f"{EPN}_{k:02d}": VO[f"{EPN}_{k:02d}"] + PAD.get(f"{k:02d}", 0.35) for k in range(1, 21)}
RED = {"illegal", "cracker", "gloria", "walrus", "ferry", "bang", "sits", "march", "underwater", "slowly", "february", "ninety-four", "jean", "august", "lights", "canoe", "hard", "woke", "door", "eye", "hat", "small", "joke", "terrible", "flooded", "sprouts", "whispers"}
CAPS = CAP.build(EPN, "scripts_r17.json", RED)
def at(k, word, n=0):
    """when the nth use of a word is spoken in line k"""
    return [w[1] for w in CAPS[f"r17_{k}"] if w[0].strip(".,?!") == word.upper()][n]

TAU = 2 * math.pi
HIDE = (150, 104, 84)
MUZ = (206, 166, 136)
IVORY = (246, 240, 222)
CRK = (40, 120, 70)
GOLD = (240, 200, 90)
JEAN = dict(coat=(196, 48, 44), pants=(56, 60, 80), hood=False, hair=(200, 112, 50), glasses=True)
ME = dict(coat=(60, 112, 128), hood=False, hair=(60, 40, 30))
NIGHT = (20, 26, 44)

# ---------------- Gloria, the walrus the size of the ferry ----------------
def walrus(c, x, base, s, t=0.0, eyes="open", mouth="line", look=(0, 0), hat=False, light=1.0, glow=0.0, flip=0.0):
    """Gloria. base = bottom of her body, s = height of the whole walrus."""
    # flippers
    for sg in (-1, 1):
        c.save(); c.translate(x + sg * .52 * s, base - .12 * s); c.rotate(sg * (.5 + flip * math.sin(t * 6)))
        ell(c, 0, 0, .2 * s, .08 * s); shaded(c, col_scale(HIDE, .8), -.2 * s, .2 * s, light); c.restore()
    # body
    c.new_path(); c.move_to(x - .6 * s, base)
    c.curve_to(x - .66 * s, base - .5 * s, x - .4 * s, base - .82 * s, x, base - .84 * s)
    c.curve_to(x + .4 * s, base - .82 * s, x + .66 * s, base - .5 * s, x + .6 * s, base); c.close_path()
    shaded(c, HIDE, x - .6 * s, x + .6 * s, light)
    c.set_source_rgba(.2, .12, .08, .35); c.set_line_width(.008 * s)
    for k in range(4):
        c.new_path(); c.arc(x, base - .18 * s + k * .05 * s, .3 * s, 1.15 * math.pi, 1.85 * math.pi); c.stroke()
    # head
    hy = base - .8 * s
    ell(c, x, hy, .34 * s, .27 * s); shaded(c, HIDE, x - .34 * s, x + .34 * s, light * 1.05)
    # eyes
    for sg in (-1, 1):
        ex, ey = x + sg * .15 * s, hy - .08 * s
        if glow:
            g = cairo.RadialGradient(ex, ey, 2, ex, ey, .08 * s); g.add_color_stop_rgba(0, 1, .9, .5, .5 * glow); g.add_color_stop_rgba(1, 1, .9, .5, 0)
            c.new_path(); c.arc(ex, ey, .08 * s, 0, TAU); c.set_source(g); c.fill()
        if eyes in ("closed", "happy"):
            c.new_path(); c.set_source_rgb(.1, .07, .05); c.set_line_width(.012 * s)
            if eyes == "happy": c.arc(ex, ey + .01 * s, .03 * s, math.pi * 1.1, math.pi * 1.9)
            else: c.arc(ex, ey - .01 * s, .03 * s, .1 * math.pi, .9 * math.pi)
            c.stroke(); continue
        r = .04 * s if eyes == "wide" else .03 * s
        if eyes == "wide":
            ell(c, ex, ey, r * 1.2, r * 1.2); c.set_source_rgb(1, 1, 1); c.fill()
        ell(c, ex + look[0] * r * .4, ey + look[1] * r * .4, r * (.6 if eyes == "wide" else 1), r * (.6 if eyes == "wide" else 1)); c.set_source_rgb(.06, .05, .05); c.fill()
        ell(c, ex + r * .35, ey - r * .35, r * .3, r * .3); c.set_source_rgb(1, 1, 1); c.fill()
        if eyes == "angry":
            c.new_path(); c.move_to(ex - sg * .06 * s, ey - .07 * s); c.line_to(ex + sg * .04 * s, ey - .04 * s); c.set_source_rgb(.15, .1, .08); c.set_line_width(.016 * s); c.stroke()
    # mouth (under the whisker pads)
    my = hy + .12 * s
    if mouth in ("open", "laugh"):
        ell(c, x, my + .02 * s, .09 * s, (.09 if mouth == "laugh" else .06) * s); c.set_source_rgb(.35, .1, .12); c.fill()
        ell(c, x, my + .07 * s, .05 * s, .025 * s); c.set_source_rgb(.85, .4, .45); c.fill()
    elif mouth == "smile":
        c.new_path(); c.arc(x, my - .01 * s, .07 * s, .15 * math.pi, .85 * math.pi); c.set_source_rgb(.2, .1, .08); c.set_line_width(.012 * s); c.stroke()
    # tusks
    for sg in (-1, 1):
        c.new_path(); c.move_to(x + sg * .045 * s, my - .02 * s); c.line_to(x + sg * .1 * s, my - .02 * s)
        c.curve_to(x + sg * .1 * s, my + .12 * s, x + sg * .09 * s, my + .2 * s, x + sg * .07 * s, my + .26 * s)
        c.curve_to(x + sg * .06 * s, my + .18 * s, x + sg * .05 * s, my + .08 * s, x + sg * .045 * s, my - .02 * s); c.close_path()
        shaded(c, IVORY, x + sg * .04 * s, x + sg * .1 * s, light)
    # whisker pads
    for sg in (-1, 1):
        ell(c, x + sg * .1 * s, hy + .06 * s, .12 * s, .085 * s); shaded(c, MUZ, x + sg * .1 * s - .12 * s, x + sg * .1 * s + .12 * s, light, edge=False)
        for k in range(6):
            ell(c, x + sg * (.05 + (k % 3) * .04) * s, hy + (.04 + (k // 3) * .04) * s, .007 * s, .007 * s); c.set_source_rgb(.35, .22, .16); c.fill()
        c.set_source_rgba(.25, .2, .18, .7); c.set_line_width(.004 * s)
        for k in range(3):
            c.new_path(); c.move_to(x + sg * .2 * s, hy + (.04 + k * .03) * s); c.line_to(x + sg * .3 * s, hy + (.02 + k * .05) * s); c.stroke()
    ell(c, x, hy - .005 * s, .035 * s, .025 * s); c.set_source_rgb(.25, .14, .12); c.fill()
    if hat:   # paper crown, much too small
        hx, hy2, hw = x + .02 * s, hy - .245 * s, .07 * s
        c.save(); c.translate(hx, hy2); c.rotate(.12)
        c.new_path(); c.move_to(-hw, 0); c.line_to(-hw, -.06 * s); c.line_to(-hw * .5, -.025 * s); c.line_to(0, -.07 * s); c.line_to(hw * .5, -.025 * s); c.line_to(hw, -.06 * s); c.line_to(hw, 0); c.close_path()
        shaded(c, (240, 200, 60), -hw, hw, light); c.restore()

def walrus_head(c, x, y, s, **kw):
    """(x, y) = centre of the head"""
    walrus(c, x, y + .8 * s, s, **kw)

# ---------------- props ----------------
def cracker(c, x, y, L, r, ang=0.0, colr=CRK, split=0.0, light=1.0):
    """Christmas cracker centred on (x, y), length L, radius r. split > 0 = torn in two."""
    c.save(); c.translate(x, y); c.rotate(ang)
    gap = split * L * .25
    for sg in (-1, 1):
        off = sg * gap / 2
        # middle half
        c.rectangle(off + (0 if sg > 0 else -L * .25), -r, L * .25, 2 * r); shaded(c, colr, -L * .3, L * .3, light)
        c.rectangle(off + (L * .08 if sg > 0 else -L * .1), -r, L * .02, 2 * r); c.set_source_rgb(*col(GOLD, light)); c.fill()
        # neck + end
        nx = off + sg * L * .25
        c.new_path(); c.move_to(nx, -r); c.line_to(nx + sg * L * .06, -r * .45); c.line_to(nx + sg * L * .06, r * .45); c.line_to(nx, r); c.close_path(); shaded(c, colr, -L * .5, L * .5, light * .85)
        ex = nx + sg * L * .06
        c.new_path(); c.move_to(ex, -r * .45); c.line_to(ex + sg * L * .16, -r * 1.05); c.line_to(ex + sg * L * .16, r * 1.05); c.line_to(ex, r * .45); c.close_path(); shaded(c, colr, -L * .5, L * .5, light)
        for k in range(5):
            fy = -r * 1.05 + k * r * .52
            c.new_path(); c.move_to(ex + sg * L * .16, fy); c.line_to(ex + sg * L * .19, fy + r * .26); c.line_to(ex + sg * L * .16, fy + r * .52); c.close_path(); c.set_source_rgb(*col(GOLD, light)); c.fill()
    if split:
        for k in range(6):
            a = k * TAU / 6 + .3
            c.new_path(); c.move_to(0, 0); c.line_to(math.cos(a) * r * 2.2 * min(1, split * 3), math.sin(a) * r * 2.2 * min(1, split * 3)); c.set_source_rgba(1, .9, .4, .8); c.set_line_width(max(3, r * .12)); c.stroke()
    c.restore()

def bang(c, x, y, r, text="BANG!", t=0.0, size=None):
    c.new_path()
    for j in range(24):
        rr = r if j % 2 == 0 else r * .62
        a = j * TAU / 24 + .1 * math.sin(t * 20)
        (c.move_to if j == 0 else c.line_to)(x + rr * math.cos(a), y + rr * math.sin(a))
    c.close_path(); c.set_source_rgb(*col((250, 214, 60))); c.fill_preserve(); c.set_source_rgb(*col((196, 38, 34))); c.set_line_width(max(4, r * .04)); c.stroke()
    text_center(c, text, x, y + (size or r * .35) * .38, size or r * .35, (196, 38, 34))

def ferry(c, x, base, w, light=1.0):
    c.new_path(); c.move_to(x - w / 2, base - .22 * w); c.line_to(x + w / 2, base - .22 * w); c.line_to(x + .42 * w, base); c.line_to(x - .42 * w, base); c.close_path(); shaded(c, (40, 60, 110), x - w / 2, x + w / 2, light)
    c.rectangle(x - .3 * w, base - .38 * w, .55 * w, .16 * w); shaded(c, (236, 234, 226), x - .3 * w, x + .25 * w, light)
    for k in range(5): c.rectangle(x - .26 * w + k * .1 * w, base - .34 * w, .06 * w, .06 * w); c.set_source_rgb(*col((60, 80, 110), light)); c.fill()
    c.rectangle(x + .05 * w, base - .5 * w, .08 * w, .12 * w); shaded(c, (196, 52, 44), x + .05 * w, x + .13 * w, light)

def harbour_night(c):
    sky(c, 1150, (12, 16, 30), (36, 44, 66))
    rng = np.random.default_rng(17)
    for _ in range(50):
        sx, sy = rng.uniform(0, W), rng.uniform(0, 900); ell(c, sx, sy, 2.5, 2.5); c.set_source_rgba(1, 1, 1, rng.uniform(.3, .8)); c.fill()
    sea(c, 1150, 1500, (30, 40, 60), (14, 18, 28), glint=0.08)
    town(c, -20, 520, 1150, sc=0.6, dim=.45, windows=.3)
    lh = lighthouse(c, 900, 1140, 300, dim=0.5); lamp_window(c, lh, False)
    wall(c, 1500, H, c=(48, 48, 52))

def sprout(c, x, y, r, light=1.0):
    ell(c, x, y, r, r); shaded(c, (110, 160, 70), x - r, x + r, light)
    c.new_path(); c.arc(x, y, r * .6, 1.2, 2.4); c.set_source_rgba(0, .2, 0, .4); c.set_line_width(max(2, r * .12)); c.stroke()

def jumper_lights(c, x, foot, h, t, on=True):
    u = h / 2.85; torTop = foot - 2.16 * u
    cols = [(250, 214, 80), (120, 200, 250), (90, 220, 120), (250, 250, 220)]
    for k in range(9):
        lx = x - .32 * u + (k % 3) * .32 * u; ly = torTop + .2 * u + (k // 3) * .28 * u + ((k % 3) == 1) * .1 * u
        lit = on and math.sin(t * 5 + k * 2.1) > -.2
        cc = cols[k % 4]
        if lit:
            g = cairo.RadialGradient(lx, ly, 1, lx, ly, .12 * u); g.add_color_stop_rgba(0, cc[0] / 255, cc[1] / 255, cc[2] / 255, .8); g.add_color_stop_rgba(1, cc[0] / 255, cc[1] / 255, cc[2] / 255, 0)
            c.new_path(); c.arc(lx, ly, .12 * u, 0, TAU); c.set_source(g); c.fill()
        ell(c, lx, ly, .04 * u, .04 * u); c.set_source_rgb(*col(cc, 1 if lit else .45)); c.fill()

def jean(c, x, foot, h, t=0.0, lights=True, **kw):
    figure(c, x, foot, h, **JEAN, **kw)
    jumper_lights(c, x, foot, h, t, on=lights)

def me(c, x, foot, h, **kw):
    figure(c, x, foot, h, **ME, **kw)

def calendar(c, x, y, month, day=None, w=240):
    rrect(c, x - w / 2, y, w, w * 1.05, 18); c.set_source_rgb(.98, .97, .94); c.fill()
    c.rectangle(x - w / 2, y, w, w * .28); c.set_source_rgb(*col((196, 38, 34))); c.fill()
    text_center(c, month, x, y + w * .22, w * .19, (255, 250, 240))
    if day is not None: text_center(c, str(day), x, y + w * .85, w * .45, (30, 30, 36))

def dinner_table(c, y=1480, light=1.0):
    c.rectangle(40, y, W - 80, 60); shaded(c, (246, 244, 236), 40, W - 40, light)
    c.rectangle(40, y + 60, W - 80, 120); shaded(c, (230, 226, 216), 40, W - 40, light * .85)
    ell(c, 540, y - 10, 170, 40); c.set_source_rgb(*col((240, 240, 236), light)); c.fill()
    ell(c, 540, y - 70, 130, 80); shaded(c, (200, 140, 70), 410, 670, light)
    for sg in (-1, 1):
        ell(c, 540 + sg * 120, y - 40, 40, 22); shaded(c, (210, 160, 90), 540 + sg * 80, 540 + sg * 160, light)

def letterbox_door(c, light=1.0):
    vgrad(c, 0, H, col_scale((70, 60, 54), light), col_scale((50, 44, 40), light))
    c.rectangle(170, 0, 740, 1920); shaded(c, (60, 110, 76), 170, 910, light)
    for (x, y, w, h) in ((230, 120, 280, 460), (570, 120, 280, 460), (230, 1150, 280, 600), (570, 1150, 280, 600)):
        c.rectangle(x, y, w, h); c.set_source_rgba(0, 0, 0, .18); c.fill()

# ---------------- scenes ----------------
def s01_bg(c):
    street(c)
    board(c, 90, 250, 900, 860, [("PORT SOLACE - RULE #17", 90, 54, (120, 34, 30)), ("PULLING A", 240, 130, (25, 25, 28)), ("CHRISTMAS CRACKER", 390, 100, (25, 25, 28)), ("IS ILLEGAL", 570, 140, (196, 38, 34)), ("(EVEN A SMALL ONE)", 720, 58, (90, 80, 70))], post=False, light=1.0)
    c.set_source_rgb(.2, .15, .1); c.set_line_width(8)
    for x in (200, 880): c.move_to(x, 250); c.line_to(x, 0)
    c.stroke()
def s01_dyn(c, t, T, st):
    xmas_tree(c, 870, 1900, 520, t)
    hx, hy = hand_pos(330, 1900, 600, 40, 1)
    me(c, 330, 1900, 600, eyes="open" if (t % 2.2) > .12 else "closed", mouth="line", armR=40)
    cracker(c, hx + 60, hy, 220, 26, ang=-.2)

def s02_bg(c): harbour_day(c)
def s02_dyn(c, t, T, st):
    gl = at("02", "GLORIA", 1) - .3
    p = ease(min(1, max(0, (t - gl + .4) / 1.1)))
    ferry(c, 900, 1460, 260)
    c.save(); c.rectangle(0, 0, W, 1480); c.clip()
    walrus(c, 360, 1480 + 700 * (1 - p), 820, t, eyes="open", mouth="line", look=(0, .4))
    c.restore()
    c.rectangle(0, 1440, W, 40); c.set_source_rgba(.75, .85, .95, .35); c.fill()
    if t > at("02", "FERRY") - .2:
        plate_sign(c, "ACTUAL SIZE", 540, 1760, 80, bg=(246, 236, 210), fg=(196, 38, 34))
        c.set_source_rgb(*col((196, 38, 34))); c.set_line_width(8); c.new_path(); c.move_to(900, 1660); c.line_to(900, 1420); c.stroke()

def s03_bg(c): harbour_night(c)
def s03_dyn(c, t, T, st):
    bg_ = at("03", "BANG") - .15
    awake = t > bg_
    c.save(); c.rectangle(0, 0, W, 1480); c.clip()
    walrus(c, 460, 1560, 900, t, eyes="angry" if awake else "closed", mouth="open" if awake else "smile", light=.75, glow=.6 if awake else 0)
    c.restore()
    c.rectangle(0, 1440, W, 40); c.set_source_rgba(.5, .6, .8, .25); c.fill()
    if not awake:
        for k in range(3):
            ph = (t * .5 + k / 3) % 1
            text_center(c, "Z", 760 + 60 * ph + k * 20, 760 - 300 * ph, 60 + 40 * ph, (230, 230, 240), alpha=1 - ph)
        plate_sign(c, "QUIET PLEASE", 540, 1760, 72, bg=(246, 236, 210), fg=(30, 40, 60))
    else:
        bang(c, 790, 420, 210, "BANG", t)

def s04_dyn(c, t, T, st):
    sky(c, 1760, (96, 108, 120), (150, 156, 160))
    c.rectangle(0, 1760, W, 160); shaded(c, (110, 110, 112), 0, W, .8, edge=False)
    pl = at("04", "PULL") - .1; si = at("04", "SITS") - .5
    q = ease(min(1, max(0, (t - si) / 1.0)))
    squash = 1 - .12 * q
    c.save(); c.translate(540, 1760); c.scale(1, squash); c.translate(-540, -1760)
    house_front(c, 540, 1760, 600)
    c.restore()
    if t > pl and t < si + .3:
        cracker(c, 540, 1300, 200, 24, split=min(1, (t - pl) / .4))
    if t > at("04", "GLORIA") - .4:
        yb = -400 + (1760 - 1.0 * 600 * squash + 260 + 400) * q
        walrus(c, 540, yb, 900, t, eyes="narrow" if q < 1 else "happy", mouth="line" if q < 1 else "smile")
    if q >= 1: plate_sign(c, "CREAK", 860, 1700, 70, bg=(246, 236, 210), fg=(196, 38, 34))

def s05_bg(c): town_hall(c)
def s05_dyn(c, t, T, st):
    walrus(c, 540, 640, 560, t, eyes="happy", mouth="smile")
    pu = at("05", "PULLED") - .1
    ferret_sit(c, 280, 1890, 360, blink=(t % 2.4) < .12, chain_=True)
    if t > pu: cracker(c, 520, 1800, 180, 22, split=.6)
    calendar(c, 820, 1520, "UNTIL", None, 260)
    if t > at("05", "MARCH") - .2: text_center(c, "MARCH", 820, 1770, 96, (196, 38, 34))

def s06_dyn(c, t, T, st):
    vgrad(c, 0, H, (40, 110, 150), (14, 40, 70))
    for k in range(8):
        c.new_path(); c.move_to(k * 160 - 80 + 30 * math.sin(t + k), 0); c.line_to(k * 160 + 40 + 30 * math.sin(t + k), 0); c.line_to(k * 160 + 200, 1300); c.line_to(k * 160 + 120, 1300); c.close_path(); c.set_source_rgba(1, 1, 1, .05); c.fill()
    c.rectangle(0, 1700, W, 220); shaded(c, (196, 176, 130), 0, W, .7, edge=False)
    bob = 20 * math.sin(t * 1.5)
    hL = hand_pos(540, 1650 + bob, 800, 70, -1); hR = hand_pos(540, 1650 + bob, 800, 70, 1)
    figure(c, 540, 1650 + bob, 800, **DEREK, eyes="narrow", mouth="tight", armL=70, armR=70)
    u = 800 / 2.85; headT = 1650 + bob - 2.85 * u
    rrect(c, 540 - .34 * u, headT + .1 * u, .68 * u, .3 * u, 20); c.set_source_rgba(.7, .9, 1, .5); c.fill_preserve(); c.set_source_rgb(.1, .1, .12); c.set_line_width(8); c.stroke()
    c.set_source_rgb(*col((240, 200, 40))); c.set_line_width(14); c.new_path(); c.move_to(540 + .35 * u, headT + .3 * u); c.line_to(540 + .45 * u, headT - .3 * u); c.stroke()
    pl = at("06", "PULLS") - .1
    sp = min(1, max(0, (t - pl - .4) / .5))
    cracker(c, 540, (hL[1] + hR[1]) / 2, hR[0] - hL[0] + 60, 30, split=sp)
    for k in range(12):
        ph = (t * .4 + k / 12) % 1
        ell(c, 380 + (k * 53) % 320 + 20 * math.sin(t * 2 + k), 1300 - 1300 * ph, 10 + k % 3 * 6, 10 + k % 3 * 6); c.set_source_rgba(1, 1, 1, .6 * (1 - ph)); c.fill()
    if sp > 0: plate_sign(c, "blub.", 800, 380, 90, bg=(246, 236, 210), fg=(40, 110, 150))

def s07_dyn(c, t, T, st):
    lounge(c, 1.15)
    xmas_tree(c, 900, 1500, 520, t)
    sl = at("07", "SLOWLY") - .2
    p = min(1, max(0, (t - sl) / (T - sl - .3)))
    hL = hand_pos(300, 1900, 820, 70, 1)
    figure(c, 300, 1900, 820, **MAG, eyes="narrow", mouth="tight", armR=70)
    figure(c, 960, 1900, 600, coat=(70, 120, 196), hood=False, hair=(60, 40, 30), eyes="closed", mouth="line", armL=60)
    hR = hand_pos(960, 1900, 600, 60, -1)
    cx = (hL[0] + hR[0]) / 2; cy = (hL[1] + hR[1]) / 2
    cracker(c, cx, cy, hR[0] - hL[0] + 40, 30, ang=math.atan2(hR[1] - hL[1], hR[0] - hL[0]), split=.04 * p)
    months = ["DEC", "JAN", "FEB"]
    mi = 0 if t < sl else min(2, int(p * 3))
    calendar(c, 540, 220, months[mi], [25, 31, 28][mi] if t > sl else 25, 260)

def s08_dyn(c, t, T, st):
    lounge(c, .95)
    hl = hand_pos(150, 1900, 780, 55, 1); hr = hand_pos(930, 1900, 780, 55, -1)
    ron(c, 150, 1900, 780, eyes="narrow", armR=55)
    figure(c, 930, 1900, 780, **STEVE, eyes="narrow", mouth="tight", armL=55)
    cracker(c, (hl[0] + hr[0]) / 2, (hl[1] + hr[1]) / 2, hr[0] - hl[0] + 40, 32)
    si = at("08", "SINCE") - .2
    if t > si:
        c.set_source_rgba(.95, .95, .95, .6); c.set_line_width(3)
        for k in range(7):
            a = k * math.pi / 12
            c.new_path(); c.move_to(0, 0); c.line_to(400 * math.cos(a), 400 * math.sin(a)); c.stroke()
        for r in (120, 220, 320):
            c.new_path()
            for k in range(7):
                a = k * math.pi / 12; (c.move_to if k == 0 else c.line_to)(r * math.cos(a), r * math.sin(a))
            c.stroke()
        plate_sign(c, "WAITING SINCE 1994", 540, 1780, 70, bg=(246, 236, 210), fg=(196, 38, 34))

def s09_dyn(c, t, T, st):
    lounge(c, 1.15)
    xmas_tree(c, 880, 1500, 600, t)
    me(c, 280, 1900, 900, eyes="narrow", mouth="tight", armR=10)
    je = at("09", "JEAN") - .3
    if t > je:
        p = ease(min(1, (t - je) / .5))
        jean(c, 1250 - 480 * p, 1900 - 30 * abs(math.sin(t * 7)), 760, t, eyes="happy", mouth="grin", armL=150, armR=150)

def s10_dyn(c, t, T, st):
    lounge(c, 1.15)
    au = at("10", "AUGUST") - .2; li = at("10", "LIGHTS") - .5
    if t > au: calendar(c, 820, 180, "AUG", 1, 260)
    if t > au: xmas_tree(c, 820, 1500, 420, t)
    jean(c, 420, 1900, 1050, t, lights=t > li, eyes="happy", mouth="grin", armL=20, armR=20)
    if t > li:
        plate_sign(c, "REAL LIGHTS", 760, 900, 70, bg=(246, 236, 210), fg=(196, 38, 34))

def s11_bg(c): street(c)
def s11_dyn(c, t, T, st):
    ca = at("11", "CANOE") - .4
    p = min(1, t / (T * .7))
    x = 1300 - 760 * ease(p)
    hx, hy = hand_pos(x, 1900, 640, 60, -1)
    cracker(c, hx + 200, hy - 40, 1350, 120, ang=-.05)
    jean(c, x, 1900 - 10 * abs(math.sin(t * 5)), 640, t, eyes="happy", mouth="grin", armL=60, armR=60, step=math.sin(t * 5))
    if t > ca: plate_sign(c, "ACTUAL CRACKER", 540, 420, 80, bg=(246, 236, 210), fg=(196, 38, 34))

def s12_dyn(c, t, T, st):
    lounge(c, 1.05)
    hd = at("12", "HARD") - .2; pu = at("12", "PULLED") - .2
    strain = min(1, max(0, (t - pu) / (T - pu))) if t > pu else 0
    sh = 6 * strain * math.sin(t * 50)
    hl = hand_pos(120, 1900, 700, 75, 1); hr = hand_pos(960, 1900, 700, 75, -1)
    me(c, 120 - 20 * strain, 1900, 700, eyes="wide" if strain > .3 else "open", mouth="o" if strain > .3 else "line", armR=75)
    jean(c, 960 + 30 * strain, 1900, 700, t, eyes="narrow" if strain > 0 else "happy", mouth="tight" if strain > 0 else "grin", armL=75)
    cracker(c, (hl[0] + hr[0]) / 2 + sh, (hl[1] + hr[1]) / 2, hr[0] - hl[0] + 160 + 40 * strain, 90, split=.02 * strain)
    dinner_table(c, 1640)
    for k in range(5): sprout(c, 300 + k * 110, 1620, 26)
    if t > hd:
        for k in range(6):
            a = k * TAU / 6
            c.new_path(); c.move_to(540 + 120 * math.cos(a), 1000 + 120 * math.sin(a)); c.line_to(540 + 180 * math.cos(a), 1000 + 180 * math.sin(a)); c.set_source_rgba(.2, .2, .2, .6); c.set_line_width(8); c.stroke()

def s13_dyn(c, t, T, st):
    ou = at("13", "OUT") - .2
    if t < ou:
        street(c)
        sh = 14 * max(0, 1 - t / 2.5) * math.sin(t * 60)
        for x0 in (0, 370, 720):
            c.rectangle(x0 + 30 + sh, 700, 200, 360); c.set_source_rgba(1, 1, 1, .25 * max(0, 1 - t / 2.5)); c.fill()
        bang(c, 540 + sh, 1000, 380 + 30 * math.sin(t * 9), "BANG!", t)
        if t < .25: c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, 1 - t / .25); c.fill()
    else:
        harbour_night(c)
        wo = at("13", "WOKE") - .2
        awake = t > wo
        c.save(); c.rectangle(0, 0, W, 1480); c.clip()
        walrus(c, 480, 1640 - 120 * min(1, max(0, (t - wo) / .6)), 900, t, eyes="wide" if awake else "closed", mouth="line", light=.7, glow=.9 if awake else 0)
        c.restore()
        c.rectangle(0, 1440, W, 40); c.set_source_rgba(.5, .6, .8, .25); c.fill()

def s14_dyn(c, t, T, st):
    sl = at("14", "SLIPWAY"); hs = at("14", "HIGH") - .2; st_ = at("14", "STOPPED") - .2
    if t < hs:
        harbour_night(c)
        p = min(1, t / max(.1, hs))
        c.rectangle(560, 1150, 400, 770); shaded(c, (80, 80, 84), 560, 960, .6)
        walrus(c, 760, 1900 - 500 * p, 380 + 300 * p, t, eyes="narrow", mouth="line", light=.7, flip=.3)
    elif t < st_:
        street(c)
        c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, .1, .45); c.fill()
        p = (t - hs) / max(.1, st_ - hs)
        walrus(c, 1100 - 600 * p, 1900, 500 + 400 * p, t, eyes="narrow", mouth="line", light=.75, flip=.3)
    else:
        night_house(c)
        house_front(c, 300, 1760, 480, glow=1.0)
        walrus(c, 760, 1860, 1100, t, eyes="narrow", mouth="line", light=.75, look=(-.6, .2))

def s15_dyn(c, t, T, st):
    ey = at("15", "EYE") - .3; op = at("15", "OPENED") - .3
    if t < op:
        letterbox_door(c, .8)
        c.rectangle(340, 900, 400, 110); c.set_source_rgb(.04, .04, .05); c.fill()
        if t > ey:
            c.save(); c.rectangle(340, 900, 400, 110); c.clip()
            ell(c, 540, 955, 150, 150); c.set_source_rgb(*col(HIDE, .8)); c.fill()
            ell(c, 540, 955, 60, 60); c.set_source_rgb(1, 1, 1); c.fill()
            ell(c, 540 + 10 * math.sin(t * 2), 960, 36, 36); c.set_source_rgb(.05, .05, .05); c.fill()
            ell(c, 556, 942, 10, 10); c.set_source_rgb(1, 1, 1); c.fill()
            c.restore()
        c.rectangle(330, 890, 420, 20); shaded(c, (210, 180, 90), 330, 750)
        c.rectangle(330, 1000, 420, 20); shaded(c, (210, 180, 90), 330, 750)
    else:
        night_house(c)
        walrus(c, 640, 1880, 1250, t, eyes="narrow", mouth="line", light=.85, look=(-.5, .6))
        hx, hy = hand_pos(230, 1900, 900, 120, 1)
        jean(c, 230, 1900, 900, t, eyes="open", mouth="smile", armR=120)
        if t > at("15", "HAT") - .3:
            c.new_path(); w2 = 70; c.move_to(hx - w2, hy); c.line_to(hx - w2, hy - 50); c.line_to(hx - w2 * .5, hy - 22); c.line_to(hx, hy - 60); c.line_to(hx + w2 * .5, hy - 22); c.line_to(hx + w2, hy - 50); c.line_to(hx + w2, hy); c.close_path(); shaded(c, (240, 200, 60), hx - w2, hx + w2)

def s16_dyn(c, t, T, st):
    night_house(c)
    lo = at("16", "LOWERED") - .2; pt = at("16", "PUT") - .2
    q = ease(min(1, max(0, (t - lo) / 1.0)))
    walrus(c, 640, 1880 + 380 * q, 1250, t, eyes="narrow" if q < 1 else "closed", mouth="line", light=.85, hat=t > pt + .6, look=(-.5, .6))
    jean(c, 230, 1900, 900, t, eyes="happy", mouth="grin", armR=150 if t > pt else 100)
    if t > at("16", "SMALL") - .3: plate_sign(c, "SIZE: CHILD'S", 540, 380, 80, bg=(246, 236, 210), fg=(196, 38, 34))

def s17_dyn(c, t, T, st):
    tj = at("17", "TERRIBLE") - .2; la = at("17", "LAUGHED") - .2; fl = at("17", "FLOODED") - .3
    night_house(c)
    laugh = t > la
    shake = 10 * math.sin(t * 30) if laugh else 0
    walrus(c, 640 + shake, 1880 + 380, 1250, t, eyes="happy" if laugh else "narrow", mouth="laugh" if laugh else "line", light=.85, hat=True, look=(-.5, .6))
    jean(c, 230, 1900, 900, t, eyes="open", mouth="smile", armR=90)
    hx, hy = hand_pos(230, 1900, 900, 90, 1)
    rrect(c, hx - 10, hy - 50, 150, 80, 6); c.set_source_rgb(.98, .97, .94); c.fill()
    for k in range(3): c.rectangle(hx + 5, hy - 35 + k * 20, 120, 6); c.set_source_rgba(0, 0, 0, .4); c.fill()
    if t > tj and not laugh: plate_sign(c, "JOKE: 0/10", 540, 380, 80, bg=(246, 236, 210), fg=(196, 38, 34))
    if laugh:
        for k in range(3):
            text_center(c, "HA", 900 - k * 60, 500 + k * 130 + 10 * math.sin(t * 9 + k), 90, (250, 240, 220))
    if t > fl:
        wl = 1920 - 520 * ease(min(1, (t - fl) / 1.2))
        c.rectangle(0, wl, W, H - wl); c.set_source_rgba(.25, .5, .75, .75); c.fill()
        for k in range(12):
            c.new_path(); c.arc(k * 100 + 50 + 20 * math.sin(t * 3), wl, 50, math.pi, TAU); c.set_source_rgba(.6, .8, 1, .7); c.fill()
        plate_sign(c, "HARBOUR: FLOODED", 540, 380, 80, bg=(246, 236, 210), fg=(40, 110, 150))

def s18_dyn(c, t, T, st):
    lounge(c, 1.1)
    window(c, 600, 160, 440, 600, sky_=(170, 196, 220))
    c.save(); c.rectangle(600, 160, 440, 600); c.clip()
    walrus_head(c, 830, 520, 1100, t=t, eyes="happy", mouth="smile", hat=True)
    c.restore()
    window_bars(c, 600, 160, 440, 600)
    xmas_tree(c, 160, 1500, 520, t)
    me(c, 140, 1900, 520, eyes="happy", mouth="smile")
    jean(c, 400, 1900, 560, t, eyes="happy", mouth="grin", armR=40)
    dinner_table(c, 1640)
    sp = at("18", "SPROUTS") - .3
    if t > sp:
        n = min(40, int((t - sp) * 40))
        rng = np.random.default_rng(3)
        for k in range(n):
            sprout(c, 820 + rng.uniform(-150, 150), 1700 - k * 4 + rng.uniform(-20, 20), 26)
        plate_sign(c, "SPROUTS: ALL", 820, 1260, 64, bg=(246, 236, 210), fg=(60, 130, 60))

def s19_dyn(c, t, T, st):
    night_house(c)
    wh = at("19", "WHISPERS") - .2; bg_ = at("19", "BANG", 1) - .2
    walrus(c, 640, 1880 + 380, 1250, t, eyes="happy" if t > bg_ else "narrow", mouth="smile" if t > bg_ else "line", light=.9, hat=True, look=(-.5, .6))
    jean(c, 230, 1900, 900, t, eyes="closed" if t > wh else "open", mouth="o" if t > wh else "smile", armR=10, armL=40)
    if t > bg_: bubble(c, 420, 820, "bang.", 60, tail=(-1, 1))

S = {
 "r17_01": lambda: scene(s01_bg, s01_dyn, z=(1.0, 1.04, 540, 1000), rain=0.6, fog=0.2),
 "r17_02": lambda: scene(s02_bg, s02_dyn, z=(1.0, 1.04, 540, 1000), rain=0.4, fog=0.1),
 "r17_03": lambda: scene(s03_bg, s03_dyn, z=(1.0, 1.05, 540, 900), rain=0, fog=0.15),
 "r17_04": lambda: scene(lambda c: None, s04_dyn, z=(1.0, 1.03, 540, 1200), rain=0.3, fog=0),
 "r17_05": lambda: scene(s05_bg, s05_dyn, z=(1.0, 1.04, 540, 1000), rain=0.3, fog=0),
 "r17_06": lambda: scene(lambda c: None, s06_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r17_07": lambda: scene(lambda c: None, s07_dyn, z=(1.0, 1.04, 540, 1200), rain=0, fog=0),
 "r17_08": lambda: scene(lambda c: None, s08_dyn, z=(1.0, 1.04, 540, 1200), rain=0, fog=0),
 "r17_09": lambda: scene(lambda c: None, s09_dyn, z=(1.0, 1.05, 540, 1000), rain=0, fog=0),
 "r17_10": lambda: scene(lambda c: None, s10_dyn, z=(1.0, 1.04, 540, 900), rain=0, fog=0),
 "r17_11": lambda: scene(s11_bg, s11_dyn, z=(1.0, 1.03, 540, 1100), rain=0.4, fog=0),
 "r17_12": lambda: scene(lambda c: None, s12_dyn, z=(1.0, 1.06, 540, 1100), rain=0, fog=0),
 "r17_13": lambda: scene(lambda c: None, s13_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r17_14": lambda: scene(lambda c: None, s14_dyn, z=(1.0, 1.03, 540, 1100), rain=0, fog=0),
 "r17_15": lambda: scene(lambda c: None, s15_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r17_16": lambda: scene(lambda c: None, s16_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r17_17": lambda: scene(lambda c: None, s17_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r17_18": lambda: scene(lambda c: None, s18_dyn, z=(1.0, 1.04, 540, 1100), rain=0, fog=0),
 "r17_19": lambda: scene(lambda c: None, s19_dyn, z=(1.0, 1.04, 540, 1100), rain=0, fog=0),
 "r17_20": lambda: endcard("RULE #17", ["NEVER PULL A", "CHRISTMAS CRACKER"]),
}
LAST = CAPS.pop("r17_20")
SOUND = {"rain_default": 0.0, "waves_default": 0.0, "drone": 0.2, "rain": {"r17_01": 0.3, "r17_02": 0.2, "r17_04": 0.2, "r17_05": 0.2, "r17_11": 0.2, "r17_20": 0.5}, "waves": {"r17_02": 0.5, "r17_03": 0.4, "r17_13": 0.3},
         "hits": [("r17_02", at("02", "WALRUS"), 60, .5, 2, "thud"), ("r17_02", at("02", "FERRY"), 0, .3, 0, "whoosh"),
                  ("r17_03", at("03", "BANG") - .1, 45, .7, 2, "thud"),
                  ("r17_04", at("04", "PULL") , 300, .25, 3, "boing"), ("r17_04", at("04", "SITS"), 50, .6, 2.5, "thud"),
                  ("r17_05", at("05", "MARCH"), 300, .25, 3, "boing"),
                  ("r17_06", at("06", "UNDERWATER"), 220, .25, 3, "boing"),
                  ("r17_07", at("07", "FEBRUARY"), 988, .18, 3, "bell"),
                  ("r17_08", at("08", "SINCE"), 300, .25, 3, "boing"),
                  ("r17_10", at("10", "LIGHTS"), 1318, .16, 2, "bell"),
                  ("r17_11", at("11", "CANOE"), 220, .3, 3, "boing"),
                  ("r17_12", at("12", "HARD"), 0, .3, 0, "whoosh"),
                  ("r17_13", 0.0, 40, .8, 2.5, "thud"), ("r17_13", at("13", "WOKE"), 55, .5, 3, "thud"),
                  ("r17_14", at("14", "STOPPED"), 50, .6, 2.5, "thud"),
                  ("r17_15", at("15", "EYE") - .3, 0, .3, 0, "whoosh"), ("r17_15", at("15", "HAT"), 988, .18, 2, "bell"),
                  ("r17_16", at("16", "SMALL"), 300, .25, 3, "boing"),
                  ("r17_17", at("17", "TERRIBLE"), 220, .25, 3, "boing"), ("r17_17", at("17", "FLOODED") - .2, 0, .35, 0, "whoosh"),
                  ("r17_18", at("18", "SPROUTS"), 300, .25, 3, "boing"),
                  ("r17_19", at("19", "BANG", 1), 1046, .15, 2, "bell"), ("r17_19", at("19", "BANG", 1) + .25, 1318, .15, 2, "bell"),
                  ("r17_20", 0.0, 40, .4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview":
        ids = [f"r17_{a}" for a in sys.argv[2].split(",")] if len(sys.argv) > 2 else None
        at_ = tuple(float(a) for a in sys.argv[3].split(",")) if len(sys.argv) > 3 else (0.3, 0.85)
        preview(S, DUR, ids=ids, name=f"sheet_{EPN}", caps=CAPS, at=at_)
    else: render_episode(EPN, S, DUR, "Port Solace - Rule 17 - The Cracker.mp4", SOUND, caps=CAPS)
