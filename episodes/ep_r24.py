import sys, json; sys.path.insert(0, "/home/claude/ep")
import kit
from kit import *
_MIX = kit.mix_audio
from ep_r2 import harbour_day
from ep_r3 import DEREK, street
from ep_r4 import MAG, hall
from ep_r5 import ferret_sit, town_hall
from ep_r6 import ron, STEVE, pub
from ep_r16 import ell, plate_sign, xmas_tree, lounge, dino_pjs, house_front
from ep_r17 import calendar
kit.mix_audio = _MIX   # keep the standard mixer
import caps as CAP

EPN = "r24"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
PAD = {"19": 1.8, "02": 0.6, "03": 0.7, "04": 0.7, "05": 0.7, "06": 0.6, "07": 0.7, "08": 0.7, "09": 0.6, "10": 0.6, "11": 0.6,
       "12": 0.6, "13": 0.8, "14": 0.6, "15": 0.8, "16": 0.8, "17": 0.8, "18": 1.0}
DUR = {f"{EPN}_{k:02d}": VO[f"{EPN}_{k:02d}"] + PAD.get(f"{k:02d}", 0.35) for k in range(1, 20)}
RED = {"illegal", "clive", "cuckoo", "clock", "shouts", "fifteen", "tuesday", "jumps", "sneaky", "hand", "thursday",
       "bingo", "ninety", "fine", "chips", "friday", "daisy", "questions", "chocolate", "pyjamas", "mouth",
       "breath", "stopped", "know", "coins", "pie", "nobody", "knows"}
CAPS = CAP.build(EPN, "scripts_r24.json", RED)
def at(k, word, n=0):
    """when the nth use of a word is spoken in line k"""
    return [w[1] for w in CAPS[f"r24_{k}"] if w[0].strip(".,?!'") == word.upper()][n]

TAU = 2 * math.pi
BACK = (118, 128, 142)      # Clive's grey back
BACK_D = (78, 86, 100)
BELLY = (240, 238, 230)
BAR = (70, 76, 88)
CBEAK = (236, 186, 60)
TIE = (200, 40, 40)         # the one bright accent: Clive's red bow tie
STONE = (186, 180, 166)
WOOD = (132, 88, 52)
ME = dict(coat=(60, 112, 128), hood=False, hair=(60, 40, 30))
SIGN = dict(bg=(246, 236, 210), fg=(196, 38, 34))
TOWNS = [(196, 48, 44), (122, 66, 142), (40, 54, 96), (60, 112, 128), (230, 140, 50), (90, 130, 80)]

def me(c, x, foot, h, **kw): figure(c, x, foot, h, **ME, **kw)
def clamp01(v): return max(0.0, min(1.0, v))
def lerp(a, b, p): return a + (b - a) * p

# ---------------- Clive, the cuckoo the size of the town hall clock ----------------
def cuckoo(c, x, y, s, facing=1, beak=0.0, eyes="open", wings=0.0, puff=1.0, blush=0.0, look=(0.0, 0.0), light=1.0, legs=True, coin=False, tail=None):
    """body centred at (x, y), s = body size (about the body width). Feet at y + .62 s."""
    rx, ry = .5 * s * puff, .4 * s * puff
    if legs:
        for dx in (-.12, .1):
            lx = x + dx * s
            c.new_path(); c.move_to(lx, y + .3 * s); c.line_to(lx, y + .62 * s); c.set_source_rgb(*col(CBEAK, light * .9)); c.set_line_width(.045 * s); c.stroke()
            c.new_path()
            for a in (-.6, 0, .6):
                c.move_to(lx, y + .62 * s); c.line_to(lx + .1 * s * math.sin(a + facing * .4), y + .62 * s + .02 * s)
            c.set_line_width(.03 * s); c.stroke()
    # long tail with white spots (short when he is in the clock)
    tl = tail if tail is not None else (1.0 if legs else .45)
    c.new_path(); c.move_to(x - facing * .35 * s, y - .05 * s); c.line_to(x - facing * (.35 + .7 * tl) * s, y + (.05 + .17 * tl) * s)
    c.line_to(x - facing * (.35 + .65 * tl) * s, y + (.1 + .26 * tl) * s); c.line_to(x - facing * .3 * s, y + .18 * s); c.close_path(); shaded(c, BACK_D, x - s, x + s, light)
    for k in range(3 if tl > .8 else 1):
        ell(c, x - facing * (.5 + .17 * k) * s, y + (.17 + .05 * k) * s, .025 * s, .025 * s); c.set_source_rgb(*col(BELLY, light)); c.fill()
    # body
    ell(c, x, y, rx, ry); shaded(c, BACK, x - rx, x + rx, light)
    # barred belly
    bx, by = x + facing * .12 * s * puff, y + .08 * s * puff
    brx, bry = .34 * s * puff, .28 * s * puff
    ell(c, bx, by, brx, bry); shaded(c, BELLY, bx - brx, bx + brx, light, edge=False)
    c.save(); ell(c, bx, by, brx, bry); c.clip()
    c.set_source_rgb(*col(BAR, light)); c.set_line_width(.018 * s * puff)
    for k in range(7):
        yy = by - bry + (k + .7) * bry * 2 / 7.5
        c.new_path(); c.move_to(bx - brx, yy - .02 * s); c.curve_to(bx - brx * .3, yy + .04 * s, bx + brx * .3, yy + .04 * s, bx + brx, yy - .02 * s); c.stroke()
    c.restore()
    # wing (rotates up when flapping)
    c.save(); c.translate(x - facing * .1 * s, y - .12 * s * puff); c.rotate(-facing * wings * 1.2)
    ell(c, -facing * .12 * s, .08 * s, .3 * s, .15 * s); shaded(c, BACK_D, -.42 * s, .2 * s, light)
    for k in range(3):
        c.new_path(); c.move_to(-facing * (.05 + .1 * k) * s, .14 * s); c.line_to(-facing * (.12 + .1 * k) * s, .22 * s)
        c.set_source_rgba(*col((40, 44, 54), light), .6); c.set_line_width(.012 * s); c.stroke()
    c.restore()
    # head
    hx, hy = x + facing * .34 * s, y - .48 * s * puff + .06 * s * (puff - 1)
    hr = .24 * s
    ell(c, hx, hy, hr, hr * .95); shaded(c, BACK, hx - hr, hx + hr, light)
    # bow tie
    tx, ty = x + facing * .26 * s, hy + .24 * s
    for sg in (-1, 1):
        c.new_path(); c.move_to(tx, ty); c.line_to(tx + sg * .12 * s, ty - .07 * s); c.line_to(tx + sg * .12 * s, ty + .07 * s); c.close_path(); shaded(c, TIE, tx - .12 * s, tx + .12 * s, light)
    ell(c, tx, ty, .035 * s, .035 * s); c.set_source_rgb(*col(col_scale(TIE, .8), light)); c.fill()
    # beak
    bkx, bky = hx + facing * .2 * s, hy + .03 * s
    L = .22 * s; o = beak * .09 * s
    c.new_path(); c.move_to(bkx - facing * .02 * s, bky - .05 * s); c.line_to(bkx + facing * L, bky - o * .5); c.line_to(bkx - facing * .02 * s, bky); c.close_path(); shaded(c, CBEAK, bkx - L, bkx + L, light)
    c.new_path(); c.move_to(bkx - facing * .02 * s, bky + .005 * s); c.line_to(bkx + facing * L * .9, bky + o); c.line_to(bkx - facing * .02 * s, bky + .045 * s); c.close_path(); shaded(c, col_scale(CBEAK, .82), bkx - L, bkx + L, light)
    if beak > .2:
        c.new_path(); c.move_to(bkx, bky - .01 * s); c.line_to(bkx + facing * L * .7, bky + o * .2); c.line_to(bkx, bky + .03 * s); c.close_path(); c.set_source_rgb(*col((150, 40, 50), light)); c.fill()
    if coin:   # a chocolate coin in the beak
        ell(c, bkx + facing * L * .6, bky + .02 * s, .07 * s, .07 * s); shaded(c, (236, 196, 70), bkx - L, bkx + L, light)
    # eye with a yellow ring
    ex, ey = hx + facing * .07 * s, hy - .05 * s
    dark = col((20, 18, 16))
    er = (.085 if eyes == "wide" else .07) * s
    if eyes in ("happy", "closed"):
        c.new_path()
        if eyes == "happy": c.arc(ex, ey + .02 * s, .05 * s, math.pi * 1.1, math.pi * 1.9)
        else: c.arc(ex, ey - .01 * s, .05 * s, .15 * math.pi, .85 * math.pi)
        c.set_source_rgb(*dark); c.set_line_width(.02 * s); c.stroke()
    else:
        ell(c, ex, ey, er, er); c.set_source_rgb(*col((250, 214, 60), light)); c.fill()
        ell(c, ex, ey, er * .78, er * .78); c.set_source_rgb(1, 1, 1); c.fill()
        px, py = ex + (facing * .2 + look[0] * .35) * er, ey + look[1] * .35 * er
        ell(c, px, py, er * .45, er * .45); c.set_source_rgb(*dark); c.fill()
        ell(c, px + er * .15, py - er * .18, er * .14, er * .14); c.set_source_rgb(1, 1, 1); c.fill()
        if eyes == "narrow":
            c.new_path(); c.rectangle(ex - er * 1.2, ey - er * 1.3, er * 2.4, er * 1.0); c.set_source_rgb(*col(BACK, light)); c.fill()
            c.new_path(); c.move_to(ex - er * 1.1, ey - er * .3); c.line_to(ex + er * 1.1, ey - er * .3); c.set_source_rgb(*dark); c.set_line_width(.016 * s); c.stroke()
    if blush:
        ell(c, hx - facing * .02 * s, hy + .1 * s, .07 * s, .04 * s); c.set_source_rgba(.98, .5, .55, .6 * blush); c.fill()
    return (bkx + facing * L, bky)

def shout_lines(c, x, y, facing, t, n=5, r0=60, r1=170, a=1.0):
    for k in range(n):
        ang = (k - (n - 1) / 2) * .28
        p = (t * 3 + k * .3) % 1
        rr0, rr1 = r0 + 40 * p, r1 + 40 * p
        c.new_path(); c.move_to(x + facing * rr0 * math.cos(ang), y + rr0 * math.sin(ang)); c.line_to(x + facing * rr1 * math.cos(ang), y + rr1 * math.sin(ang))
        c.set_source_rgba(.1, .1, .12, a * (1 - p * .6)); c.set_line_width(8); c.stroke()

# ---------------- the town hall clock (with Clive's doors) ----------------
def hall_clock(c, x, base, w, doors=0.0, light=1.0, t=0.0):
    """stone clock tower, w wide, 2.2 w tall. doors 0..1 opens the cuckoo doors.
    Returns (door centre x, door centre y, door width, door height)."""
    top = base - 2.2 * w
    c.rectangle(x - w / 2, top, w, 2.2 * w); shaded(c, STONE, x - w / 2, x + w / 2, light)
    for r in range(int(2.2 * w / (.12 * w))):   # stone courses
        c.rectangle(x - w / 2, top + r * .12 * w, w, 3); c.set_source_rgba(0, 0, 0, .12); c.fill()
    # roof gable
    c.new_path(); c.move_to(x - w / 2 - .08 * w, top + .02 * w); c.line_to(x, top - .28 * w); c.line_to(x + w / 2 + .08 * w, top + .02 * w); c.close_path(); shaded(c, (110, 70, 60), x - w / 2, x + w / 2, light)
    # carved wooden cuckoo house
    dw, dh = .56 * w, .46 * w
    dx, dy = x - dw / 2, top + .12 * w
    c.rectangle(dx - .06 * w, dy - .05 * w, dw + .12 * w, dh + .1 * w); shaded(c, WOOD, dx - .06 * w, dx + dw + .06 * w, light)
    for k in range(9):   # carved leaves along the edge
        ell(c, dx - .04 * w + k * (dw + .08 * w) / 8, dy - .06 * w, .035 * w, .025 * w); c.set_source_rgb(*col((96, 120, 70), light)); c.fill()
    c.rectangle(dx, dy, dw, dh); c.set_source_rgb(*col((22, 16, 14), light)); c.fill()
    # two doors on hinges at the outer edges
    q = clamp01(doors)
    for sg in (-1, 1):
        hxe = x + sg * dw / 2
        lw = dw / 2 * (1 - q * .85)
        x0 = hxe - sg * lw
        c.new_path(); c.move_to(hxe, dy); c.line_to(x0, dy + q * .03 * w); c.line_to(x0, dy + dh - q * .03 * w); c.line_to(hxe, dy + dh); c.close_path()
        shaded(c, (164, 112, 66), min(hxe, x0), max(hxe, x0), light)
        ell(c, lerp(hxe, x0, .8), dy + dh / 2, .015 * w, .015 * w); c.set_source_rgb(*col((230, 190, 80), light)); c.fill()
    # clock face
    cy = top + .95 * w; r = .3 * w
    c.new_path(); c.arc(x, cy, r + .03 * w, 0, TAU); c.set_source_rgb(*col((80, 70, 60), light)); c.fill()
    c.new_path(); c.arc(x, cy, r, 0, TAU); c.set_source_rgb(*col((240, 234, 212), light)); c.fill()
    c.set_source_rgb(*col((40, 36, 34), light))
    for k in range(12):
        a = k * TAU / 12
        c.new_path(); c.move_to(x + .82 * r * math.sin(a), cy - .82 * r * math.cos(a)); c.line_to(x + .95 * r * math.sin(a), cy - .95 * r * math.cos(a)); c.set_line_width(.02 * w); c.stroke()
    am = t * .6; ah = .9 + t * .05
    c.new_path(); c.move_to(x, cy); c.line_to(x + .75 * r * math.sin(am), cy - .75 * r * math.cos(am)); c.set_line_width(.025 * w); c.stroke()
    c.new_path(); c.move_to(x, cy); c.line_to(x + .5 * r * math.sin(ah), cy - .5 * r * math.cos(ah)); c.set_line_width(.035 * w); c.stroke()
    ell(c, x, cy, .03 * w, .03 * w); c.fill()
    # name band
    c.rectangle(x - w / 2, top + 1.35 * w, w, .16 * w); shaded(c, (150, 144, 132), x - w / 2, x + w / 2, light)
    text_center(c, "TOWN HALL", x, top + 1.47 * w, .11 * w, (60, 56, 50))
    # door at the bottom
    c.rectangle(x - .15 * w, base - .42 * w, .3 * w, .42 * w); shaded(c, (90, 60, 40), x - .15 * w, x + .15 * w, light)
    return (x, dy + dh / 2, dw, dh)

def square(c, light=1.0, ground=1700):
    sky(c, ground, col_scale((140, 152, 166), light), col_scale((200, 204, 208), light))
    town(c, -20, W + 20, ground, sc=.9, dim=.85 * light, seed=24, windows=.1)
    c.rectangle(0, ground, W, H - ground); shaded(c, (120, 118, 112), 0, W, light, edge=False)
    for k in range(4): c.rectangle(0, ground + k * 55, W, 4); c.set_source_rgba(0, 0, 0, .22); c.fill()

def clive_out(c, door, p, t=0.0, **kw):
    """Clive sliding out of the clock doors; p = 0 inside, 1 fully out"""
    x, y, dw, dh = door
    s = dw * .95
    c.save(); c.rectangle(x - dw / 2, y - dh / 2, dw, dh); c.clip()
    if p < 1: cuckoo(c, x, y + .1 * s + (1 - p) * 0, s * .9, facing=1, legs=False, **kw)
    c.restore()
    if p > 0:   # out in front of the house
        cuckoo(c, x, y + .05 * s - p * .05 * s, s * (.9 + .2 * p), facing=1, legs=False, **kw)

# ---------------- other props ----------------
def mince_pie(c, x, y, r, light=1.0):
    ell(c, x, y + .2 * r, r, .45 * r); c.set_source_rgb(*col((180, 120, 60), light)); c.fill()
    ell(c, x, y, r, .45 * r); shaded(c, (226, 170, 90), x - r, x + r, light)
    for k in range(14):
        a = k * TAU / 14
        ell(c, x + r * math.cos(a), y + .45 * r * math.sin(a), .12 * r, .08 * r); c.set_source_rgb(*col((236, 186, 104), light)); c.fill()
    c.new_path()
    for j in range(10):
        rr = (.42 if j % 2 == 0 else .18) * r
        (c.move_to if j == 0 else c.line_to)(x + rr * math.sin(j * math.pi / 5), y - .45 * rr * math.cos(j * math.pi / 5) * 2.2 * .45)
    c.close_path(); c.set_source_rgb(*col((246, 214, 150), light)); c.fill()

def choc_coin(c, x, y, r, light=1.0, open_=False):
    ell(c, x, y, r, r * .9); shaded(c, (236, 196, 70) if not open_ else (110, 66, 36), x - r, x + r, light)
    ell(c, x, y, r * .72, r * .65); c.set_source_rgba(1, 1, 1, .18); c.set_line_width(max(2, r * .08)); c.stroke()

def chip_cone(c, x, y, w, t=0.0, steam=0.0, light=1.0):
    """paper cone of chips, top centred at (x, y)"""
    for k in range(9):
        a = (k - 4) * .12
        c.save(); c.translate(x + (k - 4) * w * .09, y + .05 * w); c.rotate(a)
        rrect(c, -.04 * w, -.35 * w, .08 * w, .4 * w, .02 * w); shaded(c, (238, 200, 100), -.04 * w, .04 * w, light); c.restore()
    c.new_path(); c.move_to(x - w / 2, y); c.line_to(x + w / 2, y); c.line_to(x, y + 1.1 * w); c.close_path(); shaded(c, (236, 232, 222), x - w / 2, x + w / 2, light)
    c.new_path(); c.move_to(x - w / 2, y); c.line_to(x + w / 2, y); c.line_to(x + .3 * w, y + .45 * w); c.line_to(x - .3 * w, y + .45 * w); c.close_path(); c.set_source_rgba(*col((60, 110, 170), light), .8); c.fill()
    if steam:
        for k in range(3):
            p = (t * .7 + k / 3) % 1
            sx = x + (k - 1) * .25 * w
            c.new_path(); c.move_to(sx, y - .4 * w - p * .5 * w)
            for j in range(6): c.line_to(sx + 18 * math.sin(j * 1.3 + t * 3), y - .4 * w - p * .5 * w - j * 22)
            c.set_source_rgba(1, 1, 1, steam * (1 - p) * .8); c.set_line_width(7); c.stroke()

def big_hand(c, x, y, w, text, light=1.0):
    """an open palm, centre at (x, y), w wide, with writing on it; arm comes up from below"""
    c.rectangle(x - .3 * w, y + .3 * w, .6 * w, H); shaded(c, DEREK["coat"], x - .3 * w, x + .3 * w, light)
    c.rectangle(x - .32 * w, y + .3 * w, .64 * w, .12 * w); shaded(c, (230, 226, 216), x - .32 * w, x + .32 * w, light)
    skin = (214, 172, 132)
    for k in range(4):
        fx = x - .36 * w + k * .24 * w; fh = (.5, .6, .58, .45)[k] * w
        rrect(c, fx - .1 * w, y - .35 * w - fh + .25 * w, .2 * w, fh, .1 * w); shaded(c, skin, fx - .1 * w, fx + .1 * w, light)
    c.save(); c.translate(x + .5 * w, y + .05 * w); c.rotate(-.7)
    rrect(c, -.1 * w, -.4 * w, .2 * w, .45 * w, .1 * w); shaded(c, skin, -.1 * w, .1 * w, light); c.restore()
    rrect(c, x - .5 * w, y - .35 * w, w, .7 * w, .22 * w); shaded(c, skin, x - .5 * w, x + .5 * w, light)
    text_center(c, text, x, y + .08 * w, .2 * w, (40, 60, 160))

def stink(c, x, y, w, t, a=1.0):
    for k in range(3):
        sx = x + (k - 1) * w * .4; p = (t * .5 + k * .33) % 1
        c.new_path()
        for j in range(8): (c.move_to if j == 0 else c.line_to)(sx + 20 * math.sin(j * 1.1 + t * 4 + k), y - j * 26 - p * 60)
        c.set_source_rgba(.5, .7, .3, a * (1 - p)); c.set_line_width(8); c.stroke()
    for k in range(2):   # flies
        fx = x + 160 * math.sin(t * 2.3 + k * 2); fy = y - 120 + 60 * math.cos(t * 3.1 + k)
        ell(c, fx, fy, 9, 7); c.set_source_rgb(.08, .08, .1); c.fill()
        for sg in (-1, 1): ell(c, fx + sg * 9, fy - 8, 8, 5); c.set_source_rgba(1, 1, 1, .7); c.fill()

def garden(c, light=1.0, wall_top=1500):
    sky(c, 1300, col_scale((140, 152, 166), light), col_scale((200, 204, 208), light))
    town(c, -20, W + 20, 1300, sc=.6, dim=.85 * light, seed=7, windows=.1)
    hall_clock(c, 900, 1300, 120, light=.9 * light)
    house_front(c, 300, 1500, 420, light=light, glow=.5)
    c.rectangle(0, 1500, W, H - 1500); shaded(c, (96, 140, 84), 0, W, light, edge=False)
    # brick garden wall across the front
    c.rectangle(0, wall_top, W, 170); shaded(c, (170, 92, 70), 0, W, light, edge=False)
    for r in range(4):
        for k in range(12):
            c.rectangle(k * 100 + (r % 2) * 50, wall_top + r * 42, 96, 38); c.set_source_rgba(0, 0, 0, .1); c.set_line_width(3); c.stroke()
    c.rectangle(0, wall_top - 20, W, 26); shaded(c, (190, 186, 176), 0, W, light, edge=False)

def wall_front(c, wall_top=1500, light=1.0):
    """the front part of the garden wall, drawn over feet that stand behind it"""
    c.rectangle(0, wall_top + 170, W, H); shaded(c, (96, 140, 84), 0, W, light, edge=False)

def daisy_choc(c, x, foot, h, **kw):
    dino_pjs(c, x, foot, h, **kw)

def townsfolk(c, y, h, t, pies=False, n=6, x0=110, dx=170, look_up=False, mouths="smile"):
    for k in range(n):
        x = x0 + k * dx
        figure(c, x, y - 6 * (k % 2), h, coat=TOWNS[k % 6], hood=False, hair=[(60, 40, 30), (200, 200, 200), (180, 110, 50)][k % 3],
               eyes="up" if look_up else "happy", mouth=mouths, armR=60 if pies else 10)
        if pies:
            u = h / 2.85
            mince_pie(c, x + .75 * u, y - h * .62, .22 * u)

# ---------------- scenes ----------------
def s01_bg(c):
    street(c)
    board(c, 90, 220, 900, 900, [("PORT SOLACE - RULE #24", 90, 54, (120, 34, 30)), ("ASKING WHAT DAY IT IS", 230, 82, (25, 25, 28)),
                                 ("BETWEEN CHRISTMAS", 360, 96, (25, 25, 28)), ("AND NEW YEAR", 490, 104, (25, 25, 28)),
                                 ("IS ILLEGAL", 670, 136, (196, 38, 34)), ("(IT'S ONE OF THE DAYS)", 810, 50, (90, 80, 70))], post=False, light=1.0)
    c.set_source_rgb(.2, .15, .1); c.set_line_width(8)
    for x in (200, 880): c.move_to(x, 220); c.line_to(x, 0)
    c.stroke()
def s01_dyn(c, t, T, st):
    me(c, 540, 1910, 470, eyes="open" if (t % 2.2) > .12 else "closed", mouth="line", armR=40, armL=10)
    mince_pie(c, 540 + 120, 1910 - 470 * .58, 34)

def s02_bg(c): square(c)
def s02_dyn(c, t, T, st):
    cl = at("02", "CLIVE", 1) - .3; ck = at("02", "CLOCK") - .3
    p = ease(clamp01((t - cl) / .6)) if t > cl else 0
    door = hall_clock(c, 540, 1700, 520, doors=p, t=t)
    if p > 0: clive_out(c, door, 0, t, eyes="narrow" if t > ck else "open", look=(0, .3))
    for k, x in enumerate((150, 930)):
        figure(c, x, 1880, 260, coat=TOWNS[k + 1], hood=False, hair=(60, 40, 30), eyes="up", mouth="line")
    if t > ck: plate_sign(c, "ACTUAL SIZE: CLOCK", 540, 1830, 70, **SIGN)
    elif t > at("02", "CUCKOO") - .3: plate_sign(c, "CLIVE (CUCKOO)", 540, 1830, 70, **SIGN)

def s03_bg(c): square(c, ground=2100)
def s03_dyn(c, t, T, st):
    bu = at("03", "BURSTS") - .3; sh = at("03", "SHOUTS") - .2; fi = at("03", "FIFTEEN") - .3; ny = at("03", "NEW") - .3
    p = ease(clamp01((t - bu) / .4)) if t > bu else 0
    shake = 6 * math.sin(t * 60) if bu < t < bu + .5 else 0
    c.save(); c.translate(shake, 0)
    door = hall_clock(c, 540, 2620, 1000, doors=p, t=t)
    c.restore()
    if p > 0:
        x, y, dw, dh = door
        q = ease(clamp01((t - bu) / .6))
        s = 620
        cy_ = lerp(y + 40, 700, q)
        tip = cuckoo(c, 520, cy_, s * lerp(.8, 1.0, q), facing=1, beak=1.0 if t > sh else .3, eyes="wide", wings=.6 * abs(math.sin(t * 8)) if t > sh else 0, legs=False)
        if t > sh:
            shout_lines(c, tip[0] + 20, tip[1], 1, t, r0=20, r1=110)
            bubble(c, 540, 220, "IT'S THE 28TH!!", 96, tail=(1, 1))
    # someone below with fingers in their ears
    figure(c, 300, 1900, 420, coat=TOWNS[2], hood=False, hair=(200, 200, 200), eyes="closed" if t > sh else "open", mouth="tight", armL=165 if t > sh else 10, armR=165 if t > sh else 10)
    if t > ny: plate_sign(c, "UNTIL NEW YEAR", 700, 1830, 70, **SIGN)
    elif t > fi: plate_sign(c, "EVERY 15 MINUTES", 700, 1830, 70, **SIGN)

def s04_bg(c): town_hall(c)
def s04_dyn(c, t, T, st):
    tu = at("04", "TUESDAY") - .3; ju = at("04", "JUMPS") - .3
    s = 500
    hop = 0
    if t > ju:
        ph = ((t - ju) % 1.2) / 1.2
        hop = 260 * max(0, math.sin(ph * math.pi)) if ph < 1 else 0
    ferret_sit(c, 540, 1760 - hop, s, blink=(t % 2.5) < .12, chain_=True)
    if hop > 30:
        for sg in (-1, 1):
            c.new_path(); c.move_to(540 + sg * 230, 1000 - hop); c.line_to(540 + sg * 300, 940 - hop); c.set_source_rgb(.1, .1, .1); c.set_line_width(10); c.stroke()
        text_center(c, "!", 760, 900 - hop, 120, (196, 38, 34))
    if t > ju:
        plate_sign(c, "JUMPS: EVERY 15 MINS", 540, 1840, 70, **SIGN)
        # little clock face, minute hand going round
        cx, cy, r = 880, 1560, 90
        c.new_path(); c.arc(cx, cy, r, 0, TAU); c.set_source_rgb(.97, .95, .9); c.fill_preserve(); c.set_source_rgb(.2, .2, .2); c.set_line_width(8); c.stroke()
        a = ((t - ju) / 1.2) * TAU / 4
        c.new_path(); c.move_to(cx, cy); c.line_to(cx + .8 * r * math.sin(a), cy - .8 * r * math.cos(a)); c.set_line_width(8); c.stroke()
    elif t > tu: bubble(c, 540, 300, "IS IT TUESDAY?", 90, tail=(-1, 1))

def s05_bg(c): street(c)
def s05_dyn(c, t, T, st):
    sn = at("05", "SNEAKY") - .3; ha = at("05", "HAND") - .3; wa = at("05", "WASHED") - .3
    figure(c, 290, 1890, 900, **DEREK, eyes="narrow" if t > sn else "open", mouth="smile", armR=30, armL=8)
    c.rectangle(130, 1890 - 900 * .45, 140, 160); shaded(c, (150, 110, 60), 130, 270)   # postbag
    if t > ha:
        q = ease(clamp01((t - ha) / .5))
        big_hand(c, 760, lerp(1900, 820, q), 440, "THURSDAY")
        if t > wa: stink(c, 760, 560, 360, t)
    if t > wa: plate_sign(c, "LAST WASHED: THURSDAY", 540, 300, 72, **SIGN)
    elif t > sn: plate_sign(c, "SNEAKY", 540, 300, 90, **SIGN)

def s06_bg(c): hall(c)
def s06_dyn(c, t, T, st):
    bi = at("06", "BINGO") - .3; ev = at("06", "EVERY") - .3
    figure(c, 330, 1880, 1000, **MAG, eyes="happy", mouth="smile", armR=60, armL=10, glasses=True)
    if t > ev:
        rrect(c, 640, 440, 390, 700, 20); c.set_source_rgb(.98, .97, .94); c.fill()
        c.rectangle(640, 440, 390, 90); c.set_source_rgb(*col((196, 38, 34))); c.fill()
        text_center(c, "THIS WEEK", 835, 510, 56, (255, 250, 240))
        days = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]
        n = min(7, 1 + int((t - ev) / .25))
        for k in range(n):
            text_center(c, f"{days[k]}: BINGO", 835, 600 + k * 74, 54, (30, 30, 36))
    if t > bi: plate_sign(c, "TODAY: BINGO DAY", 540, 1830, 74, **SIGN)

def s07_bg(c): pub(c)
def s07_dyn(c, t, T, st):
    ni = at("07", "NINETY") - .3; fi = at("07", "FINE") - .3
    calendar(c, 820, 440, "LAST CHECKED", "1991" if t > ni else "?", 300)
    ron(c, 320, 1880, 920, eyes="happy" if t > fi else "narrow", armR=40)
    figure(c, 770, 1880, 920, **STEVE, eyes="happy" if t > fi else "open", mouth="smile" if t > fi else "line", armL=40)
    for x in (420, 670):   # two pints
        c.rectangle(x - 40, 1880 - 920 * .5, 80, 130); c.set_source_rgba(.85, .6, .2, .9); c.fill()
        c.rectangle(x - 40, 1880 - 920 * .5, 80, 26); c.set_source_rgb(.97, .95, .9); c.fill()
    if t > fi: plate_sign(c, "THEY'RE FINE", 540, 1840, 80, **SIGN)

def s08_bg(c):
    harbour_day(c, wall_y=1500)
    c.rectangle(250, 1000, 340, 920); shaded(c, (84, 84, 86), 250, 590)   # stone post
    c.rectangle(700, 1040, 300, 26); shaded(c, (120, 90, 60), 700, 1000)   # little table
    for x in (720, 980): c.rectangle(x - 10, 1066, 20, 860); shaded(c, (110, 80, 50), x - 10, x + 10)
def s08_dyn(c, t, T, st):
    ch = at("08", "CHIPS") - .3; fr = at("08", "FRESH") - .3; fd = at("08", "FRIDAY") - .3
    gull(c, 420, 1000, 5.6, facing=1, hat=True, eye="narrow" if t < fr else "angry", chip=t > fr, head_tilt=.15 * math.sin(t * 1.5))
    chip_cone(c, 850, 820, 210, t, steam=1.0 if t > fr else 0)
    if t > fd: plate_sign(c, "FRESH CHIPS = FRIDAY", 540, 1830, 72, **SIGN)
    elif t > ch: plate_sign(c, "THE CHIP CALENDAR", 540, 1830, 72, **SIGN)

def s09_dyn(c, t, T, st):
    lounge(c, 1.1)
    xmas_tree(c, 880, 1500, 600, t, lights=True)
    me(c, 260, 1900, 940, eyes="narrow", mouth="tight", armR=10)
    da = at("09", "DAISY") - .4
    if t > da:
        p = ease(clamp01((t - da) / .5))
        dino_pjs(c, lerp(1250, 760, p), 1900, 860, eyes="happy", mouth="grin", armR=40)

def s10_dyn(c, t, T, st):
    lounge(c, 1.1)
    dino_pjs(c, 540, 1900, 980, eyes="wide", mouth="o" if int(t * 3) % 2 else "grin", armL=140, armR=140)
    qs = ["WHY?", "HOW?", "WHO?", "WHAT?", "WHEN?", "WHERE?", "WHY?", "BUT WHY?"]
    pos = [(250, 300), (800, 260), (520, 520), (200, 720), (860, 660), (520, 180), (300, 1010), (800, 950)]
    n = min(len(qs), int(t / (T * .85) * len(qs)) + 1)
    for k in range(n):
        bubble(c, pos[k][0], pos[k][1], qs[k], 64, tail=(1 if pos[k][0] < 540 else -1, 1))

def window_day(c, x, y, w, h):
    c.rectangle(x - 22, y - 22, w + 44, h + 44); shaded(c, (226, 220, 206), x - 22, x + w + 22)
    c.save(); c.rectangle(x, y, w, h); c.clip()
    vgrad(c, y, y + h, (150, 162, 176), (204, 208, 212), x, x + w)
    town(c, x - 20, x + w + 20, y + h, sc=.6, dim=.85, seed=3, windows=.1)
    hall_clock(c, x + w * .5, y + h, 150, light=.95)
    c.restore()
    c.rectangle(x + w / 2 - 10, y, 20, h); shaded(c, (226, 220, 206), x + w / 2 - 10, x + w / 2 + 10)

def s11_dyn(c, t, T, st):
    lounge(c, 1.1)
    window_day(c, 160, 220, 760, 640)
    ch = at("11", "CHOCOLATE") - .3; py = at("11", "PYJAMAS") - .3; mo = at("11", "MOUTH") - .3
    dino_pjs(c, 540, 1900, 960, eyes="wide" if t > mo else "happy", mouth="o" if t > mo else "smile", armR=70, armL=10)
    u = 960 / 2.85
    rrect(c, 540 + .9 * u, 1900 - 960 * .66, 110, 70, 8); c.set_source_rgb(*col((100, 60, 34))); c.fill()   # chocolate bar
    c.rectangle(540 + .9 * u, 1900 - 960 * .66 + 40, 110, 30); c.set_source_rgb(*col((196, 38, 34))); c.fill()
    if t > mo: pass
    elif t > py: plate_sign(c, "PYJAMAS SINCE: THE 25TH", 540, 1840, 66, **SIGN)
    elif t > ch: plate_sign(c, "BREAKFAST: CHOCOLATE", 540, 1840, 66, **SIGN)

def s12_dyn(c, t, T, st):
    lounge(c, 1.1)
    dino_pjs(c, 540, 2650, 1900, eyes="up", mouth="o")
    if t > .15: bubble(c, 540, 380, "WHAT DAY IS IT?", 100, tail=(-1, 1))

def s13_bg(c): square(c)
def s13_dyn(c, t, T, st):
    do = at("13", "DOORS") - .3; ck = at("13", "CUCKOO") - .25
    p = ease(clamp01((t - do) / .5)) if t > do else 0
    shake = 8 * math.sin(t * 70) if t > ck else 0
    c.save(); c.translate(shake, 0)
    door = hall_clock(c, 540, 1700, 560, doors=p, t=t)
    c.restore()
    if t > ck:
        q = ease(clamp01((t - ck) / .3))
        x, y, dw, dh = door
        tip = cuckoo(c, 540, lerp(y + 40, y - 30, q), dw * lerp(.9, 1.4, q), facing=1, beak=1.0, eyes="wide", wings=abs(math.sin(t * 9)), legs=False)
        shout_lines(c, tip[0], tip[1], 1, t, r0=20, r1=120)
        bubble(c, 540, 220, "CUCKOO!", 140, tail=(1, 1))
    elif p > 0: clive_out(c, door, 0, t, eyes="wide")
    townsfolk(c, 1890, 300, t, n=6, look_up=True, mouths="o" if t > ck else "line")

def s14_bg(c): garden(c)
def s14_dyn(c, t, T, st):
    br = at("14", "BREATH") - .3
    p = ease(clamp01(t / 1.0))
    s = 600
    by = lerp(-300, 1500 - .62 * s - 20, p)
    puff = 1.0 + .38 * ease(clamp01((t - br) / 1.6)) if t > br else 1.0
    cuckoo(c, 600, by - 60 * (puff - 1), s, facing=-1, wings=.8 * (1 - p) * abs(math.sin(t * 10)) if p < 1 else 0, puff=puff,
           eyes="narrow" if t > br else "open", beak=0)
    dino_pjs(c, 190, 1890, 420, eyes="up", mouth="o", armR=10)
    if t > br: plate_sign(c, "THE BIGGEST BREATH", 640, 1840, 66, **SIGN)

def s15_bg(c): garden(c)
def s15_dyn(c, t, T, st):
    sp = at("15", "STOPPED") - .3; fe = at("15", "FEET") - .3; da = at("15", "DAISY") - .3
    s = 600
    puff = 1.38 - .38 * ease(clamp01((t - sp) / .5)) if t > sp else 1.38
    look = (0, 0)
    if t > da: look = (-1, .6)
    elif t > fe: look = (0, 1)
    cuckoo(c, 600, 1500 - .62 * s - 20 - 60 * (puff - 1), s, facing=-1, puff=puff, eyes="open", look=look)
    dino_pjs(c, 190, 1890, 420, eyes="up", mouth="line", armR=10)
    if t > sp and t < fe: bubble(c, 640, 380, "...", 100, tail=(-1, 1))

def clock_inside(c, light=.8):
    vgrad(c, 0, H, (40, 30, 26), (20, 14, 12))
    for (gx, gy, gr, sp) in ((200, 400, 180, .3), (880, 300, 140, -.4), (900, 1500, 220, .2), (150, 1650, 120, -.5)):
        c.new_path(); c.arc(gx, gy, gr, 0, TAU); c.set_source_rgba(.75, .6, .3, .25); c.set_line_width(30); c.stroke()
        for k in range(10):
            a = k * TAU / 10
            c.rectangle(gx + (gr + 10) * math.cos(a) - 14, gy + (gr + 10) * math.sin(a) - 14, 28, 28); c.set_source_rgba(.75, .6, .3, .25); c.fill()

def s16_dyn(c, t, T, st):
    ins = at("16", "INSIDE") - .3; co = at("16", "COINS") - .3
    s = 600
    if t < ins:
        garden(c)
        cuckoo(c, 600, 1500 - .62 * s - 20, s, facing=-1, eyes="open", look=(-1, .6), blush=.8, beak=.3)
        dino_pjs(c, 190, 1890, 420, eyes="up", mouth="o", armR=10)
        bubble(c, 600, 300, "I DON'T KNOW", 96, tail=(-1, 1))
    else:
        clock_inside(c)
        # a heap of chocolate coins
        import random
        rnd = random.Random(24)
        for k in range(60):
            x = 540 + rnd.uniform(-430, 430) * (1 - k / 90); y = 1880 - rnd.uniform(0, 260) * (k / 60) ** .6
            choc_coin(c, x, y, 46, open_=rnd.random() < .3)
        cuckoo(c, 540, 1250, 640, facing=1, eyes="happy", beak=.4, coin=t > co, legs=False)
        calendar(c, 880, 470, "DECEMBER", 24, 200)
        if t > co: plate_sign(c, "CHOCOLATE COINS: ALL OF THEM", 520, 330, 56, **SIGN)
        else: plate_sign(c, "SINCE: CHRISTMAS EVE", 400, 330, 60, **SIGN)

def s17_bg(c): garden(c)
def s17_dyn(c, t, T, st):
    mi = at("17", "MINCE") - .4
    s = 560
    q = ease(clamp01(t / .8))
    dino_pjs(c, lerp(190, 300, q), lerp(1890, 1480, q), lerp(420, 520, q), eyes="happy", mouth="grin", armR=lerp(10, 80, ease(clamp01((t - mi) / .5))) if t > mi else 10)
    cuckoo(c, 720, 1480 - .62 * s, s, facing=-1, eyes="happy" if t > mi + .5 else "open", look=(-1, .6), blush=1.0 if t > mi + .5 else .4)
    if t > mi:
        p = ease(clamp01((t - mi) / .7))
        mince_pie(c, lerp(420, 560, p), lerp(1240, 1000, p), 48)
        if t > mi + .7:
            for k in range(3):   # little hearts
                hp = (t * .6 + k / 3) % 1
                hx, hy = 720 + (k - 1) * 90, 520 - hp * 160
                c.new_path(); c.move_to(hx, hy + 18); c.curve_to(hx - 34, hy - 6, hx - 14, hy - 30, hx, hy - 12); c.curve_to(hx + 14, hy - 30, hx + 34, hy - 6, hx, hy + 18)
                c.set_source_rgba(.9, .25, .3, 1 - hp); c.fill()

def s18_bg(c): square(c)
def s18_dyn(c, t, T, st):
    nb = at("18", "NOBODY") - .3; mi = at("18", "MINCE") - .3
    ph = (t % 2.4) / 2.4
    out = clamp01(math.sin(ph * math.pi) * 2.5) if ph < 1 else 0
    door = hall_clock(c, 540, 1700, 560, doors=max(.15, out), t=t * 4)
    if out > .3:
        x, y, dw, dh = door
        tip = cuckoo(c, 540, y - 20 * out, dw * lerp(.9, 1.2, out), facing=1, beak=1.0 * out, eyes="happy", wings=.5 * out * abs(math.sin(t * 8)), legs=False)
        if t > nb - .1: bubble(c, 540, 230, "NOBODY KNOWS!", 110, tail=(1, 1))
        else: bubble(c, 540, 230, "CUCKOO!", 110, tail=(1, 1))
    townsfolk(c, 1890, 330, t, pies=t > mi, n=6)
    if t > mi: plate_sign(c, "ANOTHER MINCE PIE", 540, 1830, 70, **SIGN)

S = {
 "r24_01": lambda: scene(s01_bg, s01_dyn, z=(1.0, 1.04, 540, 1000), rain=0.5, fog=0.2),
 "r24_02": lambda: scene(s02_bg, s02_dyn, z=(1.0, 1.03, 540, 1000), rain=0.3, fog=0.1),
 "r24_03": lambda: scene(s03_bg, s03_dyn, z=(1.0, 1.03, 540, 900), rain=0.2, fog=0.1),
 "r24_04": lambda: scene(s04_bg, s04_dyn, z=(1.0, 1.03, 540, 1000), rain=0.3, fog=0.1),
 "r24_05": lambda: scene(s05_bg, s05_dyn, z=(1.0, 1.04, 540, 1000), rain=0.3, fog=0.1),
 "r24_06": lambda: scene(s06_bg, s06_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r24_07": lambda: scene(s07_bg, s07_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r24_08": lambda: scene(s08_bg, s08_dyn, z=(1.0, 1.04, 540, 1000), rain=0.3, fog=0.1),
 "r24_09": lambda: scene(lambda c: None, s09_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r24_10": lambda: scene(lambda c: None, s10_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r24_11": lambda: scene(lambda c: None, s11_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r24_12": lambda: scene(lambda c: None, s12_dyn, z=(1.0, 1.06, 540, 900), rain=0, fog=0),
 "r24_13": lambda: scene(s13_bg, s13_dyn, z=(1.0, 1.03, 540, 1000), rain=0.2, fog=0.1),
 "r24_14": lambda: scene(s14_bg, s14_dyn, z=(1.0, 1.03, 540, 1000), rain=0.2, fog=0),
 "r24_15": lambda: scene(s15_bg, s15_dyn, z=(1.0, 1.04, 540, 900), rain=0.2, fog=0),
 "r24_16": lambda: scene(lambda c: None, s16_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r24_17": lambda: scene(s17_bg, s17_dyn, z=(1.0, 1.04, 540, 1000), rain=0.1, fog=0),
 "r24_18": lambda: scene(s18_bg, s18_dyn, z=(1.0, 1.03, 540, 1000), rain=0.2, fog=0),
 "r24_19": lambda: endcard("RULE #24", ["NEVER ASK WHAT DAY IT IS", "BETWEEN CHRISTMAS AND NEW YEAR"]),
}
LAST = CAPS.pop("r24_19")
SOUND = {"rain_default": 0.0, "waves_default": 0.0, "drone": 0.2,
         "rain": {"r24_01": 0.3, "r24_02": 0.3, "r24_04": 0.3, "r24_05": 0.3, "r24_13": 0.2, "r24_19": 0.5},
         "waves": {"r24_08": 0.4},
         "hits": [("r24_02", at("02", "CLOCK"), 60, .5, 2, "thud"),
                  ("r24_03", at("03", "BURSTS"), 0, .3, 0, "whoosh"), ("r24_03", at("03", "FIFTEEN"), 988, .16, 2, "bell"),
                  ("r24_04", at("04", "JUMPS"), 300, .25, 3, "boing"),
                  ("r24_05", at("05", "WASHED"), 220, .25, 3, "boing"),
                  ("r24_06", at("06", "EVERY"), 1318, .16, 2, "bell"),
                  ("r24_07", at("07", "FINE"), 300, .25, 3, "boing"),
                  ("r24_08", at("08", "FRIDAY"), 1318, .16, 2, "bell"),
                  ("r24_12", 0.1, 220, .25, 3, "boing"),
                  ("r24_13", at("13", "DOORS"), 0, .3, 0, "whoosh"), ("r24_13", at("13", "CUCKOO"), 60, .5, 2, "thud"),
                  ("r24_15", at("15", "STOPPED"), 220, .25, 3, "boing"),
                  ("r24_16", at("16", "COINS"), 1318, .16, 2, "bell"),
                  ("r24_17", at("17", "MINCE"), 988, .16, 2, "bell"),
                  ("r24_18", at("18", "NOBODY"), 300, .25, 3, "boing"),
                  ("r24_19", 0.0, 40, .4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview":
        ids = [f"r24_{a}" for a in sys.argv[2].split(",")] if len(sys.argv) > 2 else None
        at_ = tuple(float(a) for a in sys.argv[3].split(",")) if len(sys.argv) > 3 else (0.3, 0.85)
        preview(S, DUR, ids=ids, name=f"sheet_{EPN}", caps=CAPS, at=at_)
    else: render_episode(EPN, S, DUR, "Port Solace - Rule 24 - The Cuckoo.mp4", SOUND, caps=CAPS)
