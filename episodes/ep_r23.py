import sys, json; sys.path.insert(0, "/home/claude/ep")
import kit
from kit import *
_MIX = kit.mix_audio
from ep_r2 import hand_pos, harbour_day
from ep_r3 import DEREK, street
from ep_r4 import MAG
from ep_r5 import ferret_sit
from ep_r6 import ron, STEVE
from ep_r16 import ell, plate_sign, xmas_tree, lounge
from ep_r17 import jean, calendar, JEAN
kit.mix_audio = _MIX   # keep the standard mixer
import caps as CAP

EPN = "r23"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
PAD = {"19": 1.8, "02": 0.6, "03": 0.7, "04": 0.8, "05": 0.7, "06": 0.6, "07": 0.7, "08": 0.7, "09": 0.7, "10": 0.6, "11": 0.6,
       "12": 0.6, "13": 0.8, "14": 0.8, "15": 0.8, "16": 0.8, "17": 0.7, "18": 1.0}
DUR = {f"{EPN}_{k:02d}": VO[f"{EPN}_{k:02d}"] + PAD.get(f"{k:02d}", 0.35) for k in range(1, 20)}
RED = {"illegal", "boxing", "harold", "heron", "crane", "pegs", "dry", "march", "toe", "easter", "sneaky", "buoy",
       "bucket", "buckets", "seal", "back", "half", "bird", "slowly", "jean", "forty", "jumper", "shouting", "beak",
       "socks", "view", "queue", "thousand", "tea"}
CAPS = CAP.build(EPN, "scripts_r23.json", RED)
def at(k, word, n=0):
    """when the nth use of a word is spoken in line k"""
    return [w[1] for w in CAPS[f"r23_{k}"] if w[0].strip(".,?!'") == word.upper()][n]

TAU = 2 * math.pi
GREY = (150, 162, 176)
GREY_D = (96, 106, 122)
NECK = (206, 212, 220)
BEAK = (238, 178, 56)
LEG = (196, 160, 80)
ME = dict(coat=(60, 112, 128), hood=False, hair=(60, 40, 30))
SIGN = dict(bg=(246, 236, 210), fg=(196, 38, 34))
SEA0, SEA1 = (92, 120, 136), (54, 72, 88)

def me(c, x, foot, h, **kw): figure(c, x, foot, h, **ME, **kw)
def clamp01(v): return max(0.0, min(1.0, v))
def lerp(a, b, p): return a + (b - a) * p

# ---------------- Harold, the heron the size of the harbour crane ----------------
def heron_head(c, hx, hy, s, facing=-1, beak_ang=0.0, eyes="open", beak_open=0.0, light=1.0, blush=0.0, look=0.0):
    """head centred at (hx, hy); s = body size. Returns the beak tip."""
    r = .16 * s
    # plume trailing back
    c.new_path(); c.move_to(hx - facing * .05 * s, hy - .08 * s)
    c.curve_to(hx - facing * .3 * s, hy - .14 * s, hx - facing * .45 * s, hy - .02 * s, hx - facing * .55 * s, hy + .06 * s)
    c.set_source_rgb(*col((30, 32, 40), light)); c.set_line_width(.045 * s); c.stroke()
    ell(c, hx, hy, r * 1.15, r); shaded(c, (236, 238, 242), hx - r, hx + r, light)
    # black stripe over the eye
    c.new_path(); c.move_to(hx + facing * .06 * s, hy - .1 * s); c.line_to(hx - facing * .2 * s, hy - .08 * s)
    c.set_source_rgb(*col((30, 32, 40), light)); c.set_line_width(.05 * s); c.stroke()
    # beak
    c.save(); c.translate(hx + facing * .12 * s, hy + .02 * s); c.rotate(beak_ang * facing); c.scale(facing, 1)
    L = .75 * s; o = beak_open * .12 * s
    c.new_path(); c.move_to(0, -.055 * s); c.line_to(L, -o * .4); c.line_to(0, .01 * s); c.close_path(); shaded(c, BEAK, 0, L, light)
    c.new_path(); c.move_to(0, .0); c.line_to(L * .95, o); c.line_to(0, .05 * s); c.close_path(); shaded(c, col_scale(BEAK, .85), 0, L, light)
    c.restore()
    tip = (hx + facing * (.12 * s + L * math.cos(beak_ang)), hy + .02 * s + L * math.sin(beak_ang))
    # eye
    ex, ey = hx + facing * .04 * s, hy - .02 * s
    dark = col((20, 18, 16))
    if eyes in ("happy", "closed"):
        c.new_path()
        if eyes == "happy": c.arc(ex, ey + .02 * s, .04 * s, math.pi * 1.1, math.pi * 1.9)
        else: c.arc(ex, ey - .01 * s, .04 * s, .15 * math.pi, .85 * math.pi)
        c.set_source_rgb(*dark); c.set_line_width(.018 * s); c.stroke()
    else:
        rr = (.065 if eyes == "wide" else .05) * s
        ell(c, ex, ey, rr, rr); c.set_source_rgb(*col((250, 214, 60), light)); c.fill()
        ell(c, ex + facing * .012 * s + look * .02 * s, ey + .005 * s, rr * .5, rr * .5); c.set_source_rgb(*dark); c.fill()
        ell(c, ex + facing * .012 * s + rr * .2, ey - rr * .25, rr * .16, rr * .16); c.set_source_rgb(1, 1, 1); c.fill()
        if eyes == "narrow":
            c.new_path(); c.rectangle(ex - rr * 1.2, ey - rr * 1.3, rr * 2.4, rr * 1.05); c.set_source_rgb(*col((236, 238, 242), light)); c.fill()
            c.new_path(); c.move_to(ex - rr * 1.1, ey - rr * .3); c.line_to(ex + rr * 1.1, ey - rr * .3); c.set_source_rgb(*dark); c.set_line_width(.012 * s); c.stroke()
    if blush:
        ell(c, hx - facing * .02 * s, hy + .07 * s, .06 * s, .035 * s); c.set_source_rgba(.98, .5, .55, .55 * blush); c.fill()
    return tip

def heron(c, bx, by, s, foot=None, head=None, facing=-1, t=0.0, light=1.0, legs=True, **kw):
    """body centred at (bx, by), s = body size. head = (x, y) of the head; foot = y the feet stand on."""
    foot = foot if foot is not None else by + 1.5 * s
    if head is None: head = (bx + facing * .55 * s, by - .95 * s)
    if legs:
        for k, dx in enumerate((-.08, .12)):
            x0 = bx + dx * s; kx = x0 - facing * .06 * s; ky = lerp(by, foot, .5)
            c.new_path(); c.move_to(x0, by + .2 * s); c.line_to(kx, ky); c.line_to(x0 + facing * .02 * s, foot)
            c.set_source_rgb(*col(LEG, light * (.8 if k == 0 else 1))); c.set_line_width(.055 * s); c.stroke()
            ell(c, kx, ky, .04 * s, .04 * s); c.set_source_rgb(*col(LEG, light)); c.fill()
            # toes
            c.new_path()
            for a in (-.5, 0, .5):
                c.move_to(x0 + facing * .02 * s, foot); c.line_to(x0 + facing * .02 * s + .14 * s * math.sin(a + facing * .3), foot + .03 * s)
            c.set_line_width(.03 * s); c.stroke()
    # tail
    c.new_path(); c.move_to(bx - facing * .4 * s, by - .05 * s); c.line_to(bx - facing * .78 * s, by + .22 * s); c.line_to(bx - facing * .38 * s, by + .18 * s); c.close_path()
    c.set_source_rgb(*col(GREY_D, light)); c.fill()
    # body
    c.save(); c.translate(bx, by); c.rotate(-facing * .28); ell(c, 0, 0, .6 * s, .32 * s); c.restore(); shaded(c, GREY, bx - .6 * s, bx + .6 * s, light)
    c.save(); c.translate(bx - facing * .08 * s, by - .02 * s); c.rotate(-facing * .25); ell(c, 0, 0, .42 * s, .2 * s); c.restore(); shaded(c, GREY_D, bx - .5 * s, bx + .4 * s, light)
    # neck: an S from the chest to the head
    nx0, ny0 = bx + facing * .42 * s, by - .16 * s
    hx, hy = head
    c.new_path(); c.move_to(nx0, ny0)
    c.curve_to(nx0 + facing * .3 * s, ny0 - .25 * s, hx - facing * .35 * s, lerp(ny0, hy, .6), hx, hy + .05 * s)
    c.set_source_rgb(*col(NECK, light)); c.set_line_width(.17 * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.new_path(); c.move_to(nx0 - facing * .02 * s, ny0 + .03 * s)
    c.curve_to(nx0 + facing * .28 * s, ny0 - .22 * s, hx - facing * .37 * s, lerp(ny0, hy, .6) + .03 * s, hx - facing * .03 * s, hy + .1 * s)
    c.set_source_rgba(*col((120, 126, 140), light), .5); c.set_line_width(.03 * s); c.set_dash([.04 * s, .05 * s]); c.stroke(); c.set_dash([])
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    return heron_head(c, hx, hy, s, facing=facing, light=light, **kw)

def crane(c, x, base, h, light=1.0, colr=(220, 170, 50)):
    """a harbour crane: lattice tower and jib"""
    w = .08 * h
    cc = col(colr, light)
    c.set_source_rgb(*cc); c.set_line_width(max(3, .008 * h))
    for sx in (-w / 2, w / 2):
        c.new_path(); c.move_to(x + sx, base); c.line_to(x + sx, base - h); c.stroke()
    n = 12
    for k in range(n):
        y0 = base - k * h / n; y1 = base - (k + 1) * h / n
        c.new_path(); c.move_to(x - w / 2, y0); c.line_to(x + w / 2, y1); c.move_to(x - w / 2, y1); c.line_to(x + w / 2, y1); c.stroke()
    jy = base - h
    c.new_path(); c.move_to(x - .25 * h, jy); c.line_to(x + .6 * h, jy); c.set_line_width(max(4, .014 * h)); c.stroke()
    c.new_path(); c.move_to(x, jy - .12 * h); c.line_to(x + .6 * h, jy); c.move_to(x, jy - .12 * h); c.line_to(x - .25 * h, jy); c.set_line_width(max(2, .005 * h)); c.stroke()
    c.rectangle(x - .26 * h, jy, .1 * h, .06 * h); c.set_source_rgb(*col((80, 84, 90), light)); c.fill()
    c.new_path(); c.move_to(x + .5 * h, jy); c.line_to(x + .5 * h, jy + .3 * h); c.set_source_rgb(.15, .15, .17); c.set_line_width(2); c.stroke()

# ---------------- washing line ----------------
def line_y(x0, y0, x1, y1, sag, x):
    u = clamp01((x - x0) / (x1 - x0))
    return lerp(y0, y1, u) + sag * 4 * u * (1 - u)

def washing_line(c, x0, y0, x1, y1, sag=60, light=1.0, posts=True):
    if posts:
        for (px, py) in ((x0, y0), (x1, y1)):
            c.rectangle(px - 14, py - 20, 28, H - py + 20); shaded(c, (120, 96, 70), px - 14, px + 14, light)
    c.new_path(); c.move_to(x0, y0)
    for k in range(1, 41):
        x = lerp(x0, x1, k / 40); c.line_to(x, line_y(x0, y0, x1, y1, sag, x))
    c.set_source_rgb(*col((240, 236, 226), light)); c.set_line_width(6); c.stroke()

def peg(c, x, y, s, light=1.0, colr=(214, 168, 100)):
    for sg in (-1, 1):
        rrect(c, x + sg * .07 * s - .07 * s, y - .45 * s, .14 * s, .9 * s, .05 * s); shaded(c, colr, x - .15 * s, x + .15 * s, light)
    c.rectangle(x - .16 * s, y - .06 * s, .32 * s, .12 * s); c.set_source_rgb(*col((150, 150, 156), light)); c.fill()

def drips(c, x, y, w, t, n=4, a=1.0):
    for k in range(n):
        p = (t * .9 + k / n) % 1
        dx = x + (k - (n - 1) / 2) * w / max(1, n - 1) * .9
        dy = y + 140 * p
        c.new_path(); c.move_to(dx, dy - 14); c.curve_to(dx + 9, dy, dx + 8, dy + 8, dx, dy + 8); c.curve_to(dx - 8, dy + 8, dx - 9, dy, dx, dy - 14)
        c.set_source_rgba(.6, .82, 1, a * (1 - p)); c.fill()

def hung(c, x, yl, h, t=0.0, who=None, drip=True, sway=0.0, **kw):
    """a person pegged on the line at y = yl by the shoulders"""
    u = h / 2.85
    foot = yl + 2.16 * u
    c.save(); c.translate(x, yl); c.rotate(sway * math.sin(t * 1.6 + x)); c.translate(-x, -yl)
    (who or (lambda c, x, f, h, **k: figure(c, x, f, h, **ME, **k)))(c, x, foot, h, armL=kw.pop("armL", 30), armR=kw.pop("armR", 30), **kw)
    for sg in (-1, 1): peg(c, x + sg * .45 * u, yl, .55 * u)
    if drip: drips(c, x, foot + 10, .8 * u, t)
    c.restore()

# ---------------- other props ----------------
def beach(c, light=1.0, sea_y=1100, sand_y=1450, dim=1.0):
    sky(c, sea_y, col_scale((150, 168, 184), light), col_scale((206, 212, 214), light))
    town(c, -20, 600, sea_y, sc=.55, dim=.95 * light, seed=23, windows=.1)
    lh = lighthouse(c, 900, sea_y - 10, 260, dim=.95 * light); lamp_window(c, lh, False)
    sea(c, sea_y, sand_y, col_scale(SEA0, light), col_scale(SEA1, light), glint=.12)
    c.rectangle(0, sand_y, W, H - sand_y); shaded(c, (214, 194, 150), 0, W, light * dim, edge=False)
    c.new_path(); c.move_to(0, sand_y)
    for k in range(25): c.line_to(k * 45, sand_y + 10 * math.sin(k * 1.3))
    c.line_to(W, sand_y); c.line_to(W, sand_y + 30); c.line_to(0, sand_y + 30); c.close_path(); c.set_source_rgba(1, 1, 1, .35 * light); c.fill()

def waves_front(c, y, t, light=1.0, amp=14, colr=None, alpha=1.0):
    colr = colr or SEA0
    c.new_path(); c.move_to(0, H)
    for k in range(0, W + 41, 40): c.line_to(k, y + amp * math.sin(k * .02 + t * 2.2))
    c.line_to(W, H); c.close_path(); c.set_source_rgba(*col(colr, light), alpha); c.fill()
    c.new_path()
    for k in range(0, W + 41, 40): (c.move_to if k == 0 else c.line_to)(k, y + amp * math.sin(k * .02 + t * 2.2))
    c.set_source_rgba(1, 1, 1, .5 * light); c.set_line_width(5); c.stroke()

def open_sea(c, light=1.0, horizon=900):
    sky(c, horizon, col_scale((150, 168, 184), light), col_scale((206, 212, 214), light))
    lh = lighthouse(c, 860, horizon - 6, 200, dim=.95 * light); lamp_window(c, lh, False)
    sea(c, horizon, H, col_scale(SEA0, light), col_scale(SEA1, light), glint=.12)

def buoy(c, x, y, s, light=1.0):
    """striped buoy body, top at y, s wide"""
    c.save(); c.new_path(); c.move_to(x - .32 * s, y); c.line_to(x + .32 * s, y); c.line_to(x + .5 * s, y + 1.3 * s); c.line_to(x - .5 * s, y + 1.3 * s); c.close_path(); c.clip()
    for k in range(6):
        c.rectangle(x - s, y + k * .22 * s, 2 * s, .22 * s); shaded(c, (210, 50, 44) if k % 2 == 0 else (246, 244, 238), x - .5 * s, x + .5 * s, light, edge=False)
    c.restore()

def bucket(c, x, y, w, light=1.0, water=True):
    """bucket standing on y, w wide at the top"""
    h = .8 * w
    c.new_path(); c.move_to(x - w / 2, y - h); c.line_to(x + w / 2, y - h); c.line_to(x + .38 * w, y); c.line_to(x - .38 * w, y); c.close_path(); shaded(c, (230, 200, 60), x - w / 2, x + w / 2, light)
    ell(c, x, y - h, w / 2, .1 * w); c.set_source_rgb(*col((80, 130, 160) if water else (60, 50, 30), light)); c.fill()
    c.new_path(); c.arc(x, y - h, w * .55, math.pi * 1.05, math.pi * 1.95); c.set_source_rgb(*col((120, 120, 126), light)); c.set_line_width(6); c.stroke()

def seal_suit(c, x, y, s, t=0.0, light=1.0):
    """a pantomime seal floating, centred at (x, y), s long"""
    bob = 8 * math.sin(t * 2)
    y += bob
    ell(c, x, y, .5 * s, .2 * s); shaded(c, (104, 110, 120), x - .5 * s, x + .5 * s, light)
    ell(c, x - .52 * s, y - .16 * s, .17 * s, .15 * s); shaded(c, (110, 116, 126), x - .7 * s, x - .35 * s, light)   # head
    for sg in (-1, 1):
        ell(c, x - .56 * s + sg * .06 * s, y - .2 * s, .025 * s, .03 * s); c.set_source_rgb(.06, .06, .08); c.fill()
    ell(c, x - .66 * s, y - .12 * s, .03 * s, .025 * s); c.set_source_rgb(.06, .06, .08); c.fill()
    c.set_source_rgb(*col((230, 230, 230), light)); c.set_line_width(2)
    for a in (-.2, 0, .2):
        c.new_path(); c.move_to(x - .64 * s, y - .1 * s); c.line_to(x - .8 * s, y - .1 * s + a * .2 * s); c.stroke()
    # zip down the middle
    c.new_path(); c.move_to(x, y - .2 * s); c.line_to(x, y + .2 * s); c.set_source_rgb(*col((200, 200, 206), light)); c.set_line_width(5); c.set_dash([8, 6]); c.stroke(); c.set_dash([])
    # tail flippers and two pairs of wellies sticking out
    c.new_path(); c.move_to(x + .45 * s, y - .02 * s); c.line_to(x + .7 * s, y - .16 * s); c.line_to(x + .66 * s, y + .06 * s); c.close_path(); shaded(c, (90, 96, 106), x + .45 * s, x + .7 * s, light)
    for k, dx in enumerate((-.25, .25)):
        rrect(c, x + dx * s - .05 * s, y + .14 * s, .1 * s, .14 * s, .02 * s); c.set_source_rgb(*col((40, 90, 50) if k else (40, 50, 90), light)); c.fill()

def socks(c, x, yl, s, light=1.0):
    for k, dx in enumerate((-.3, .3)):
        c.new_path(); c.move_to(x + dx * s - .14 * s, yl); c.line_to(x + dx * s + .14 * s, yl); c.line_to(x + dx * s + .14 * s, yl + .8 * s)
        c.line_to(x + dx * s + .4 * s, yl + .9 * s); c.line_to(x + dx * s + .4 * s, yl + 1.1 * s); c.line_to(x + dx * s - .14 * s, yl + 1.1 * s); c.close_path()
        shaded(c, (226, 120, 40), x + dx * s - .14 * s, x + dx * s + .4 * s, light)
        for j in range(3): c.rectangle(x + dx * s - .14 * s, yl + .15 * s + j * .2 * s, .28 * s, .07 * s); c.set_source_rgb(*col((60, 110, 70), light)); c.fill()
        peg(c, x + dx * s, yl, .3 * s, light)

def tea_stall(c, x, base, w, light=1.0):
    c.rectangle(x - w / 2, base - .55 * w, w, .55 * w); shaded(c, (236, 228, 214), x - w / 2, x + w / 2, light)
    for k in range(8):
        c.rectangle(x - w / 2 - 20 + k * (w + 40) / 8, base - .8 * w, (w + 40) / 8, .18 * w); c.set_source_rgb(*col((196, 52, 46) if k % 2 == 0 else (250, 248, 240), light)); c.fill()
    c.rectangle(x - w / 2 + 30, base - .5 * w, w - 60, .2 * w); c.set_source_rgb(*col((60, 70, 90), light)); c.fill()
    text_center(c, "HAROLD'S TEAS", x, base - .34 * w, .12 * w, (250, 240, 200))
    for k in range(3):
        cx_ = x - .3 * w + k * .3 * w
        c.new_path(); c.move_to(cx_ - 22, base - .2 * w); c.line_to(cx_ + 22, base - .2 * w); c.line_to(cx_ + 17, base - .2 * w + 46); c.line_to(cx_ - 17, base - .2 * w + 46); c.close_path(); shaded(c, (246, 244, 238), cx_ - 22, cx_ + 22, light)

def peg_pile(c, x, base, w, light=1.0):
    import random
    rnd = random.Random(23)
    for k in range(70):
        px = x + rnd.uniform(-w / 2, w / 2) * (1 - k / 90); py = base - rnd.uniform(0, w * .5) * (k / 70) ** .6
        c.save(); c.translate(px, py); c.rotate(rnd.uniform(-1.5, 1.5)); peg(c, 0, 0, 60, light, colr=rnd.choice([(214, 168, 100), (220, 90, 80), (90, 150, 210), (240, 200, 70)])); c.restore()

def ring(c, x, y, r, light=1.0):
    c.new_path(); c.arc(x, y, r, 0, TAU); c.set_line_width(r * .5); c.set_source_rgb(*col((240, 120, 60), light)); c.stroke()
    for k in range(4):
        c.new_path(); c.arc(x, y, r, k * TAU / 4, k * TAU / 4 + .5); c.set_source_rgb(*col((250, 248, 240), light)); c.stroke()

def shadow_over(c, p):
    """a long grey heron-shaped shadow sliding over the beach"""
    if p <= 0: return
    c.save(); c.translate(lerp(-700, 0, p), 0)
    c.set_source_rgba(.05, .06, .09, .45 * p)
    c.new_path(); c.move_to(-200, 1500); c.curve_to(200, 1300, 600, 1250, 900, 1350); c.line_to(1300, 1380); c.line_to(1300, H); c.line_to(-200, H); c.close_path(); c.fill()
    c.restore()

# ---------------- scenes ----------------
def s01_bg(c):
    street(c)
    board(c, 90, 230, 900, 880, [("PORT SOLACE - RULE #23", 90, 54, (120, 34, 30)), ("SWIMMING IN THE SEA", 240, 92, (25, 25, 28)), ("ON", 360, 90, (25, 25, 28)), ("BOXING DAY", 500, 130, (25, 25, 28)), ("IS ILLEGAL", 660, 130, (196, 38, 34)), ("(EVEN A PADDLE)", 790, 50, (90, 80, 70))], post=False, light=1.0)
    c.set_source_rgb(.2, .15, .1); c.set_line_width(8)
    for x in (200, 880): c.move_to(x, 230); c.line_to(x, 0)
    c.stroke()
def s01_dyn(c, t, T, st):
    me(c, 330, 1900, 600, eyes="open" if (t % 2.2) > .12 else "closed", mouth="line", armR=10, armL=10)
    ring(c, 330, 1900 - 600 * .56, 120)

def s02_bg(c):
    harbour_day(c, wall_y=1650)
def s02_dyn(c, t, T, st):
    go = at("02", "HAROLD", 1) - .4
    p = ease(clamp01((t - go) / 1.4))
    cr = t > at("02", "CRANE") - .3
    crane(c, 230, 1650, 1300, colr=(220, 170, 50))
    s = 420
    by = 1250 - 330 * p
    heron(c, 700, by, s, foot=1700, head=(700 - .45 * s, by - 1.2 * s), facing=-1, t=t, eyes="open" if p < 1 else "narrow", beak_ang=.25)
    c.rectangle(0, 1650, W, 270); c.set_source_rgb(*col((84, 84, 86))); c.fill()
    if cr:
        c.new_path(); c.move_to(980, 1640); c.line_to(980, 1640 - 1300); c.set_source_rgb(.85, .2, .2); c.set_line_width(8); c.stroke()
        for yy in (1640, 340): c.new_path(); c.move_to(950, yy); c.line_to(1010, yy); c.stroke()
        plate_sign(c, "ACTUAL SIZE: CRANE", 540, 1830, 70, **SIGN)

def s03_bg(c): open_sea(c)
def s03_dyn(c, t, T, st):
    pl = at("03", "PLUCKS") - .3; pg = at("03", "PEGS") - .3; dr = at("03", "DRY") - .3
    s = 520
    if t < pg:
        q = ease(clamp01((t - pl) / .8)) if t > pl else 0
        sy = 1380 - 500 * q
        me(c, 540, sy + 520 * .95, 520, eyes="wide" if t > pl else "happy", mouth="o" if t > pl else "smile", armL=140, armR=140)
        waves_front(c, 1330, t)
        # beak comes down from the top right
        hx, hy = 860, lerp(-200, sy - 260, ease(clamp01((t - pl + .6) / .6))) if t > pl - .6 else (860, -400)
        if t > pl - .6:
            c.new_path(); c.move_to(hx + 40, -40); c.curve_to(hx + 80, hy - 300, hx + 70, hy - 120, hx, hy); c.set_source_rgb(*col(NECK)); c.set_line_width(80); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
            heron_head(c, hx, hy, s, facing=-1, beak_ang=.9, eyes="narrow")
    else:
        washing_line(c, 60, 700, 1020, 700, sag=80)
        hung(c, 540, line_y(60, 700, 1020, 700, 80, 540), 600, t, eyes="wide", mouth="o")
        waves_front(c, 1600, t)
        if t > dr: plate_sign(c, "TO DRY", 540, 300, 100, **SIGN)

def s04_bg(c): open_sea(c, .9)
def s04_dyn(c, t, T, st):
    ma = at("04", "MARCH") - .3
    washing_line(c, 60, 760, 1020, 760, sag=80, light=.95)
    p = clamp01((t - ma) / .5) if t > ma else 0
    yl = line_y(60, 760, 1020, 760, 80, 380)
    hung(c, 380, yl, 620, t, eyes="narrow", mouth="tight", drip=True)
    if p > 0:   # icicles and a frosty nose
        u = 620 / 2.85
        for k in range(5):
            ix = 380 - .5 * u + k * .25 * u; iy = yl + 2.16 * u
            c.new_path(); c.move_to(ix - 10, iy); c.line_to(ix + 10, iy); c.line_to(ix, iy + 70 * p); c.close_path(); c.set_source_rgba(.85, .95, 1, .9); c.fill()
    calendar(c, 800, 1440, "DECEMBER" if t < ma else "MARCH", 26 if t < ma else 31, 280)
    waves_front(c, 1800, t, light=.9)
    if t > ma: plate_sign(c, "STILL DRYING", 540, 300, 90, **SIGN)

def s05_bg(c): open_sea(c)
def s05_dyn(c, t, T, st):
    to = at("05", "TOE") - .3; ea = at("05", "EASTER") - .3
    washing_line(c, 60, 640, 1020, 640, sag=70)
    s = 420; x = 420
    yl = line_y(60, 640, 1020, 640, 70, x)
    sw = .05 * math.sin(t * 1.4)
    c.save(); c.translate(x, yl); c.rotate(sw); c.translate(-x, -yl)
    ferret_sit(c, x, yl + 1.7 * s, s, blink=(t % 2.5) < .12, chain_=True)
    peg(c, x, yl, 120)
    drips(c, x, yl + 1.75 * s, 120, t, 3)
    c.restore()
    if t > to:
        ell(c, 820, 1700, 60, 40); shaded(c, (226, 206, 170), 760, 880)
        plate_sign(c, "ONE TOE", 820, 1600, 70, **SIGN)
    calendar(c, 820, 860, "LAST YEAR" if t < ea else "EASTER", "26" if t < ea else "", 260)
    if t > ea:
        for k in range(3):   # little eggs on the calendar
            ell(c, 760 + k * 60, 1080, 22, 30); c.set_source_rgb(*[(.95, .6, .7), (.6, .8, .95), (.95, .85, .4)][k]); c.fill()
        plate_sign(c, "CAME DOWN: EASTER", 540, 300, 80, **SIGN)
    waves_front(c, 1720, t)

def s06_bg(c): open_sea(c)
def s06_dyn(c, t, T, st):
    bu = at("06", "BUOY") - .3
    x, foot, h = 540, 1820, 900; u = h / 2.85
    bob = 10 * math.sin(t * 2)
    figure(c, x, foot + bob, h, **DEREK, eyes="narrow" if t > bu else "open", mouth="smile", armR=8, armL=8)
    buoy(c, x, foot + bob - 2.2 * u, 1.6 * u)
    ell(c, x, foot + bob - h - .2 * u, .1 * u, .1 * u); c.set_source_rgb(1, .9, .4) if int(t * 2) % 2 else c.set_source_rgb(.6, .5, .3); c.fill()
    waves_front(c, 1500, t)
    # Harold's legs behind, his head peering in, puzzled
    c.new_path(); c.move_to(1000, -40); c.curve_to(1060, 160, 1020, 300, 920, 370); c.set_source_rgb(*col(NECK)); c.set_line_width(80); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    heron_head(c, 900, 360, 520, facing=-1, beak_ang=.5, eyes="open", look=.5)
    if t > bu: plate_sign(c, "NOT A SWIMMER. A BUOY.", 540, 1800, 62, **SIGN)
    elif t > at("06", "SNEAKY") - .3: plate_sign(c, "SNEAKY", 540, 1800, 90, **SIGN)

def s07_dyn(c, t, T, st):
    lounge(c, 1.05)
    nb = at("07", "NOBODY") - .3; bk = at("07", "BUCKET") - .3
    xmas_tree(c, 900, 1500, 460, t, lights=True)
    x = 470
    figure(c, x, 1760, 1000, **MAG, eyes="happy", mouth="smile", armR=150, armL=150, glasses=True)
    bucket(c, x, 1900, 560)
    for k in range(3):
        p = (t * .8 + k / 3) % 1
        ell(c, x - 150 + k * 150, 1450 - 60 * p, 14, 14); c.set_source_rgba(.8, .92, 1, 1 - p); c.fill()
    if t > nb: plate_sign(c, "NOBODY CHECKS BUCKETS", 540, 300, 70, **SIGN)
    elif t > bk: plate_sign(c, "ONE BUCKET OF SEA", 540, 300, 76, **SIGN)

def s08_bg(c): open_sea(c)
def s08_dyn(c, t, T, st):
    se = at("08", "SEAL") - .3; ba = at("08", "BACK") - .3
    seal_suit(c, 560, 1360, 820, t)
    waves_front(c, 1420, t)
    if t > ba:
        bubble(c, 300, 820, "YOU'RE THE BACK", 62, tail=(1, 1))
        bubble(c, 790, 1080, "NO, YOU ARE", 62, tail=(-1, 1))
    if t > se: plate_sign(c, "ONE VERY LARGE SEAL", 540, 300, 74, **SIGN)

def s09_bg(c): open_sea(c)
def s09_dyn(c, t, T, st):
    al = at("09", "ALLOWED") - .3; sl = at("09", "SLOWLY") - .3
    # Harold's legs
    for lx in (760, 880):
        c.new_path(); c.move_to(lx, -20); c.line_to(lx + 20, 1500); c.set_source_rgb(*col(LEG)); c.set_line_width(26); c.stroke()
    gx = 260 + (40 * (t - sl) if t > sl else 0)
    gull(c, gx, 1440 + 8 * math.sin(t * 2), 4.2, facing=1, hat=True, eye="narrow")
    waves_front(c, 1400, t)
    if t > sl: plate_sign(c, "VERY SLOWLY", 540, 300, 90, **SIGN)
    elif t > al: plate_sign(c, "BIRDS: ALLOWED", 540, 300, 90, **SIGN)

def s10_dyn(c, t, T, st):
    lounge(c, 1.1)
    xmas_tree(c, 880, 1500, 600, t, lights=True)
    me(c, 280, 1900, 900, eyes="narrow", mouth="tight", armR=10)
    je = at("10", "JEAN") - .4
    if t > je:
        p = ease(clamp01((t - je) / .5))
        jean(c, 1250 - 450 * p, 1900, 860, t, eyes="open", mouth="smile", armR=12)

def s11_bg(c): beach(c)
def s11_dyn(c, t, T, st):
    fo = at("11", "FORTY") - .3; ju = at("11", "JUMPER") - .3
    jean(c, 540, 1880, 1150, t, lights=t > ju - .2, eyes="happy", mouth="grin", armL=150, armR=150)
    if t > ju: plate_sign(c, "LIGHT-UP JUMPER: ON", 540, 300, 74, **SIGN)
    elif t > fo: plate_sign(c, "BOXING DAY DIPS: 40", 540, 300, 74, **SIGN)

def s12_bg(c): beach(c)
def s12_dyn(c, t, T, st):
    sh = at("12", "SHOUTING") - .3
    p = ease(clamp01(t / (T * .8)))
    x = lerp(300, 620, p); foot = lerp(1860, 1560, p)
    jean(c, x, foot, lerp(900, 640, p), t, eyes="happy", mouth="shout", armL=160, armR=160, step=math.sin(t * 12))
    if foot < 1600:
        waves_front(c, 1540, t, amp=8, alpha=.85)
    if t > sh: bubble(c, 620, 700, "WAHOOOO!", 90, tail=(-1, 1))

def s13_bg(c): beach(c)
def s13_dyn(c, t, T, st):
    so = at("13", "SUN") - .3; sh = at("13", "SHADOW") - .3; bk = at("13", "BEAK") - .3
    jean(c, 600, 1560, 640, t, eyes="wide" if t > so else "happy", mouth="o" if t > so else "smile", armL=150, armR=150)
    waves_front(c, 1520, t, amp=8, alpha=.85)
    dark = clamp01((t - so) / .5) if t > so else 0
    if dark:
        c.rectangle(0, 0, W, H); c.set_source_rgba(.02, .03, .06, .45 * dark); c.fill()
    shadow_over(c, clamp01((t - sh) / .8) if t > sh else 0)
    if t > bk:
        q = ease(clamp01((t - bk) / .5))
        hx, hy = 900, lerp(-300, 520, q)
        c.new_path(); c.move_to(1000, -60); c.curve_to(1040, hy - 300, 1010, hy - 120, hx, hy); c.set_source_rgb(*col(NECK, .7)); c.set_line_width(80); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
        heron_head(c, hx, hy, 560, facing=-1, beak_ang=.75, eyes="narrow", light=.75)

def s14_bg(c): open_sea(c)
def s14_dyn(c, t, T, st):
    pg = at("14", "PEGGED") - .3; so = at("14", "SOCKS") - .3
    if t < pg:
        q = ease(clamp01(t / 1.2))
        jy = lerp(1500, 900, q)
        hx, hy = 700, jy - 120
        jean(c, 300, jy + 900, 860, t, eyes="wide", mouth="o", armL=150, armR=150)
        c.new_path(); c.move_to(760, -60); c.curve_to(800, hy - 300, 760, hy - 120, hx, hy); c.set_source_rgb(*col(NECK)); c.set_line_width(80); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
        heron_head(c, hx, hy, 520, facing=-1, beak_ang=1.2, eyes="narrow")
        waves_front(c, 1600, t)
    else:
        washing_line(c, 60, 700, 1020, 700, sag=80)
        hung(c, 360, line_y(60, 700, 1020, 700, 80, 360), 760, t, who=lambda c, x, f, h, **k: jean(c, x, f, h, t, **k), eyes="wide", mouth="o")
        if t > so:
            socks(c, 800, line_y(60, 700, 1020, 700, 80, 800), 200)
            plate_sign(c, "MAYOR'S SOCKS", 760, 1580, 56, **SIGN)
        waves_front(c, 1620, t)

def s15_dyn(c, t, T, st):
    # high above the town: the line runs from the lighthouse top, the town far below
    vgrad(c, 0, H, (150, 170, 190), (210, 214, 216))
    town(c, -20, W + 20, 1900, sc=.45, dim=.95, seed=31, windows=.1)
    sea(c, 1700, 1760, SEA0, SEA1, glint=.1)
    for k in range(6):
        cloud(c, 200 + k * 180 + 30 * math.sin(t * .4 + k), 1250 + 50 * (k % 2), .35)
    washing_line(c, -40, 640, 1120, 640, sag=60, posts=False)
    lo = at("15", "LONG") - .3
    look = (t > lo)
    hung(c, 540, line_y(-40, 640, 1120, 640, 60, 540), 900, t, who=lambda c, x, f, h, **k: jean(c, x, f, h, t, **k),
         eyes="open" if not look else "wide", mouth="o", drip=False, head_down=.3)
    if look: plate_sign(c, "THE WHOLE TOWN", 540, 1650, 72, **SIGN)

def s16_dyn(c, t, T, st):
    vgrad(c, 0, H, (150, 170, 190), (210, 214, 216))
    town(c, -20, W + 20, 1900, sc=.45, dim=.95, seed=31, windows=.1)
    washing_line(c, -40, 760, 1120, 760, sag=60, posts=False)
    vi = at("16", "VIEW") - .3
    hung(c, 300, line_y(-40, 760, 1120, 760, 60, 300), 900, t, who=lambda c, x, f, h, **k: jean(c, x, f, h, t, **k),
         eyes="happy" if t > vi else "open", mouth="grin" if t > vi else "smile", drip=False, armL=40, armR=150)
    c.new_path(); c.move_to(1140, -60); c.curve_to(1150, 120, 1100, 260, 900, 310); c.set_source_rgb(*col(NECK)); c.set_line_width(80); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    heron_head(c, 880, 300, 520, facing=-1, beak_ang=.1, eyes="wide" if t > vi else "open", blush=1.0 if t > vi else 0)
    if t > vi: bubble(c, 540, 1500, "BEST VIEW IN PORT SOLACE!", 64, tail=(-1, -1))
    else: bubble(c, 540, 1500, "HAROLD...", 76, tail=(-1, -1))

def s17_bg(c):
    harbour_day(c, wall_y=1450)
def s17_dyn(c, t, T, st):
    qu = at("17", "QUEUE") - .3
    washing_line(c, 40, 560, 1040, 560, sag=60)
    cols = [(196, 48, 44), (122, 66, 142), (40, 54, 96), (60, 112, 128), (230, 140, 50)]
    for k, x in enumerate((160, 360, 560, 760, 940)):
        hung(c, x, line_y(40, 560, 1040, 560, 60, x), 380, t, who=lambda c, xx, f, h, k=k, **kw: figure(c, xx, f, h, coat=cols[k], hood=False, hair=(90, 70, 50), **kw), eyes="happy", mouth="smile", sway=.04)
    railing(c, 1450, h=110)
    for k in range(7):
        x = 980 - k * 150
        figure(c, x, 1880 - 6 * (k % 2), 470, coat=cols[k % 5], hood=False, hair=[(60, 40, 30), (200, 200, 200), (180, 110, 50)][k % 3], eyes="happy", mouth="smile", armR=30)
        c.rectangle(x - 70, 1880 - 470 * .55, 140, 26); c.set_source_rgb(*[(.9, .3, .3), (.3, .6, .9), (.95, .8, .3)][k % 3]); c.fill()   # towels
    if t > qu: plate_sign(c, "QUEUE STARTS HERE", 540, 300, 76, **SIGN)

def s18_bg(c): harbour_day(c, wall_y=1450)
def s18_dyn(c, t, T, st):
    pe = at("18", "PEGS") - .3; te = at("18", "TEA") - .3
    heron(c, 760, 900, 330, foot=1500, head=(760 - .5 * 330, 900 - 1.1 * 330), facing=-1, t=t, eyes="happy" if t > te else "open", beak_ang=.35, blush=.6 if t > te else 0)
    if t < te:
        peg_pile(c, 330, 1850, 520)
        if t > pe: plate_sign(c, "NEW PEGS: 4,000", 540, 300, 80, **SIGN)
    else:
        tea_stall(c, 330, 1880, 520)
        plate_sign(c, "NOW SERVING TEA", 540, 300, 80, **SIGN)

S = {
 "r23_01": lambda: scene(s01_bg, s01_dyn, z=(1.0, 1.04, 540, 1000), rain=0.5, fog=0.2),
 "r23_02": lambda: scene(s02_bg, s02_dyn, z=(1.0, 1.03, 540, 1000), rain=0.3, fog=0.1),
 "r23_03": lambda: scene(s03_bg, s03_dyn, z=(1.0, 1.03, 540, 1000), rain=0.2, fog=0.1),
 "r23_04": lambda: scene(s04_bg, s04_dyn, z=(1.0, 1.03, 540, 1000), rain=0.3, fog=0.2),
 "r23_05": lambda: scene(s05_bg, s05_dyn, z=(1.0, 1.04, 540, 1000), rain=0.2, fog=0),
 "r23_06": lambda: scene(s06_bg, s06_dyn, z=(1.0, 1.04, 540, 1000), rain=0.2, fog=0),
 "r23_07": lambda: scene(lambda c: None, s07_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r23_08": lambda: scene(s08_bg, s08_dyn, z=(1.0, 1.04, 540, 1100), rain=0.2, fog=0),
 "r23_09": lambda: scene(s09_bg, s09_dyn, z=(1.0, 1.04, 540, 1100), rain=0.2, fog=0.1),
 "r23_10": lambda: scene(lambda c: None, s10_dyn, z=(1.0, 1.05, 540, 1000), rain=0, fog=0),
 "r23_11": lambda: scene(s11_bg, s11_dyn, z=(1.0, 1.04, 540, 1000), rain=0.2, fog=0),
 "r23_12": lambda: scene(s12_bg, s12_dyn, z=(1.0, 1.03, 540, 1100), rain=0.2, fog=0),
 "r23_13": lambda: scene(s13_bg, s13_dyn, z=(1.0, 1.03, 540, 1000), rain=0.3, fog=0.1),
 "r23_14": lambda: scene(s14_bg, s14_dyn, z=(1.0, 1.02, 540, 1000), rain=0.2, fog=0),
 "r23_15": lambda: scene(lambda c: None, s15_dyn, z=(1.0, 1.03, 540, 900), rain=0, fog=0.1),
 "r23_16": lambda: scene(lambda c: None, s16_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r23_17": lambda: scene(s17_bg, s17_dyn, z=(1.0, 1.03, 540, 1000), rain=0.2, fog=0),
 "r23_18": lambda: scene(s18_bg, s18_dyn, z=(1.0, 1.03, 540, 1000), rain=0.2, fog=0),
 "r23_19": lambda: endcard("RULE #23", ["NEVER SWIM IN THE", "SEA ON BOXING DAY"]),
}
LAST = CAPS.pop("r23_19")
SOUND = {"rain_default": 0.0, "waves_default": 0.0, "drone": 0.2,
         "rain": {"r23_01": 0.3, "r23_02": 0.3, "r23_04": 0.3, "r23_13": 0.3, "r23_19": 0.5},
         "waves": {"r23_02": 0.4, "r23_03": 0.5, "r23_04": 0.4, "r23_05": 0.4, "r23_06": 0.5, "r23_08": 0.5, "r23_09": 0.5,
                   "r23_11": 0.4, "r23_12": 0.5, "r23_13": 0.4, "r23_14": 0.4, "r23_17": 0.3, "r23_18": 0.3},
         "hits": [("r23_02", at("02", "CRANE"), 60, .5, 2, "thud"),
                  ("r23_03", at("03", "PLUCKS"), 0, .3, 0, "whoosh"), ("r23_03", at("03", "DRY"), 300, .25, 3, "boing"),
                  ("r23_04", at("04", "MARCH"), 988, .16, 2, "bell"),
                  ("r23_05", at("05", "EASTER"), 300, .25, 3, "boing"),
                  ("r23_06", at("06", "BUOY"), 1318, .16, 2, "bell"),
                  ("r23_07", at("07", "BUCKETS"), 220, .25, 3, "boing"),
                  ("r23_08", at("08", "HALF"), 300, .25, 3, "boing"),
                  ("r23_09", at("09", "SLOWLY"), 220, .25, 3, "boing"),
                  ("r23_11", at("11", "JUMPER"), 1318, .16, 2, "bell"),
                  ("r23_13", at("13", "SUN"), 60, .45, 2, "thud"), ("r23_13", at("13", "BEAK"), 0, .3, 0, "whoosh"),
                  ("r23_14", at("14", "PEGGED"), 300, .25, 3, "boing"), ("r23_14", at("14", "SOCKS"), 220, .25, 3, "boing"),
                  ("r23_16", at("16", "VIEW"), 988, .16, 2, "bell"),
                  ("r23_17", at("17", "QUEUE"), 300, .25, 3, "boing"),
                  ("r23_18", at("18", "TEA"), 1318, .16, 2, "bell"),
                  ("r23_19", 0.0, 40, .4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview":
        ids = [f"r23_{a}" for a in sys.argv[2].split(",")] if len(sys.argv) > 2 else None
        at_ = tuple(float(a) for a in sys.argv[3].split(",")) if len(sys.argv) > 3 else (0.3, 0.85)
        preview(S, DUR, ids=ids, name=f"sheet_{EPN}", caps=CAPS, at=at_)
    else: render_episode(EPN, S, DUR, "Port Solace - Rule 23 - The Boxing Day Dip.mp4", SOUND, caps=CAPS)
