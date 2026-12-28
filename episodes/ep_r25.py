import sys, json; sys.path.insert(0, "/home/claude/ep")
import kit
from kit import *
_MIX = kit.mix_audio
from ep_r2 import harbour_day
from ep_r3 import DEREK, street
from ep_r4 import MAG, hall
from ep_r5 import ferret_sit
from ep_r6 import ron, STEVE, pub
from ep_r16 import ell, plate_sign
from ep_r17 import calendar
from ep_r20 import barry, paper_hat, postbox
from ep_r21 import firework
from ep_r23 import waves_front
from ep_r24 import chip_cone, shout_lines
kit.mix_audio = _MIX   # keep the standard mixer
import caps as CAP

EPN = "r25"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
PAD = {"19": 1.8, "02": 0.6, "03": 0.7, "04": 0.7, "05": 0.7, "06": 0.6, "07": 0.7, "08": 0.7, "09": 0.6, "10": 0.6, "11": 0.6,
       "12": 0.7, "13": 0.8, "14": 0.8, "15": 0.7, "16": 0.7, "17": 0.8, "18": 1.0}
DUR = {f"{EPN}_{k:02d}": VO[f"{EPN}_{k:02d}"] + PAD.get(f"{k:02d}", 0.35) for k in range(1, 20)}
RED = {"illegal", "wendy", "whale", "bay", "swallows", "whole", "break", "cheese", "sandwich", "sneaky", "stamp", "small", "himself",
       "bingo", "knot", "four", "seconds", "first", "chips", "anyway", "barry", "loudly", "midnight", "fireworks", "breath",
       "quiet", "stood", "gulp", "gone", "hat", "warm", "minute", "sneezed", "blowhole", "record", "past", "rest"}
CAPS = CAP.build(EPN, "scripts_r25.json", RED)
def at(k, word, n=0):
    """when the nth use of a word is spoken in line k"""
    return [w[1] for w in CAPS[f"r25_{k}"] if w[0].strip(".,?!'") == word.upper()][n]

TAU = 2 * math.pi
SKIN_W = (78, 106, 146)     # Wendy's slate-blue back
SKIN_D = (54, 76, 110)
WBELLY = (214, 222, 230)
HATC = (226, 50, 46)        # Barry's red paper hat, the one bright accent
ME = dict(coat=(60, 112, 128), hood=False, hair=(60, 40, 30))
SIGN = dict(bg=(246, 236, 210), fg=(196, 38, 34))
SEA0, SEA1 = (92, 120, 136), (54, 72, 88)
NSEA0, NSEA1 = (30, 44, 66), (14, 20, 32)
TOWNS = [(196, 48, 44), (122, 66, 142), (40, 54, 96), (60, 112, 128), (230, 140, 50), (90, 130, 80)]
FW = [(240, 200, 70), (230, 70, 80), (120, 200, 240), (160, 230, 120), (240, 140, 220)]

def me(c, x, foot, h, **kw): figure(c, x, foot, h, **ME, **kw)
def clamp01(v): return max(0.0, min(1.0, v))
def lerp(a, b, p): return a + (b - a) * p

def bar(c, x, foot, h, hat=True, **kw):
    """Uncle Barry, with his red paper hat for New Year"""
    barry(c, x, foot, h, **kw)
    if hat: paper_hat(c, x, foot, h, colr=HATC)

# ---------------- Wendy, the whale the size of the bay ----------------
def whale(c, x, y, s, facing=-1, mouth=0.0, eyes="open", blush=0.0, light=1.0, look=(0.0, 0.0), spout=0.0, t=0.0, tail=True, cheeks=1.0):
    """body centred at (x, y), s = body length. Head on the `facing` side. Top of the head at y - .34 s.
    Returns (mouth corner point, blowhole point)."""
    f = facing
    def P(lx, ly): return (x + f * lx * s, y + ly * s)
    def mv(lx, ly): c.move_to(*P(lx, ly))
    def ln(lx, ly): c.line_to(*P(lx, ly))
    def cv(a, b, d): c.curve_to(*P(*a), *P(*b), *P(*d))
    x0, x1 = min(P(-.85, 0)[0], P(.6, 0)[0]), max(P(-.85, 0)[0], P(.6, 0)[0])
    # tail fluke
    if tail:
        c.new_path(); mv(-.56, -.05); cv((-.66, -.1), (-.74, -.2), (-.86, -.24)); cv((-.82, -.12), (-.78, -.05), (-.74, -.01))
        cv((-.8, .04), (-.84, .1), (-.88, .16)); cv((-.76, .14), (-.66, .08), (-.56, .04)); c.close_path(); shaded(c, SKIN_D, x0, x1, light)
    def body():
        c.new_path(); mv(.56, .02); cv((.57, -.26), (.32, -.35), (.06, -.33)); cv((-.16, -.31), (-.3, -.24), (-.4, -.16))
        cv((-.48, -.11), (-.56, -.08), (-.6, -.05)); ln(-.6, .04); cv((-.45, .14), (-.28, .26), (-.06, .27)); cv((.22, .29), (.5, .22), (.56, .02)); c.close_path()
    body(); shaded(c, SKIN_W, x0, x1, light)
    # pale pleated belly and chin
    c.save(); body(); c.clip()
    ell(c, *P(.16, .25), .44 * s, .12 * s); c.set_source_rgb(*col(WBELLY, light)); c.fill()
    c.set_source_rgba(*col(col_scale(WBELLY, .72), light), 1); c.set_line_width(max(2, .006 * s))
    for k in range(5):
        yy = .17 + k * .022
        c.new_path(); mv(.5 - k * .02, yy - .02); cv((.3, yy + .01), (0, yy + .02), (-.2, yy + .04)); c.stroke()
    c.restore()
    # a few pale spots on the back
    for (lx, ly, r) in ((-.05, -.26, .018), (.02, -.29, .012), (-.15, -.22, .014)):
        ell(c, *P(lx, ly), r * s, r * s * .8); c.set_source_rgba(*col((150, 176, 206), light), .7); c.fill()
    # mouth
    mc = P(.1, .085)
    if mouth > .05:
        m = mouth
        c.new_path(); mv(.57, .0); cv((.4, .05), (.2, .07), (.1, .085)); cv((.25, .12 + .12 * m), (.45, .1 + .25 * m), (.58, .02 + .3 * m)); c.close_path()
        c.set_source_rgb(*col((60, 18, 28), light)); c.fill()
        c.save(); c.new_path(); mv(.57, .0); cv((.4, .05), (.2, .07), (.1, .085)); cv((.25, .12 + .12 * m), (.45, .1 + .25 * m), (.58, .02 + .3 * m)); c.close_path(); c.clip()
        ell(c, *P(.36, .12 + .2 * m), .16 * s, .05 * s * (.5 + m)); c.set_source_rgb(*col((206, 104, 120), light)); c.fill()
        c.restore()
    else:
        c.new_path(); mv(.56, .03); cv((.42, .07), (.22, .08), (.1, .085)); c.set_source_rgb(*col((24, 30, 44), light)); c.set_line_width(max(3, .008 * s)); c.stroke()
        c.new_path(); c.arc(*P(.1, .065), .02 * s, .2 * math.pi, .9 * math.pi) if f < 0 else c.arc(*P(.1, .065), .02 * s, .1 * math.pi, .8 * math.pi); c.stroke()
    # flipper
    fx, fy = P(.08, .2)
    c.save(); c.translate(fx, fy); c.rotate(f * .5); ell(c, -f * .02 * s, .04 * s, .11 * s, .035 * s); shaded(c, SKIN_D, -.13 * s, .13 * s, light); c.restore()
    # eye
    ex, ey = P(.32, -.03)
    er = (.042 if eyes == "wide" else .034) * s
    dark = col((16, 18, 24))
    if eyes in ("happy", "closed"):
        c.new_path()
        if eyes == "happy": c.arc(ex, ey + .01 * s, .028 * s, math.pi * 1.1, math.pi * 1.9)
        else: c.arc(ex, ey - .006 * s, .028 * s, .15 * math.pi, .85 * math.pi)
        c.set_source_rgb(*dark); c.set_line_width(max(3, .01 * s)); c.stroke()
    else:
        ell(c, ex, ey, er, er); c.set_source_rgb(*col((250, 250, 248), light)); c.fill()
        px, py = ex + (f * .15 + look[0] * .35) * er, ey + look[1] * .35 * er
        ell(c, px, py, er * .55, er * .55); c.set_source_rgb(*dark); c.fill()
        ell(c, px + er * .18, py - er * .2, er * .17, er * .17); c.set_source_rgb(1, 1, 1); c.fill()
        if eyes == "narrow":
            c.new_path(); c.rectangle(ex - er * 1.3, ey - er * 1.4, er * 2.6, er * 1.05); c.set_source_rgb(*col(SKIN_W, light)); c.fill()
            c.new_path(); c.move_to(ex - er * 1.2, ey - er * .35); c.line_to(ex + er * 1.2, ey - er * .35); c.set_source_rgb(*dark); c.set_line_width(max(3, .008 * s)); c.stroke()
    if blush:
        ell(c, *P(.4, .06), .05 * s, .025 * s); c.set_source_rgba(.98, .5, .55, .6 * blush); c.fill()
    # blowhole and spout
    bh = P(.16, -.335)
    ell(c, bh[0], bh[1] + .004 * s, .022 * s, .008 * s); c.set_source_rgb(*col((30, 40, 60), light)); c.fill()
    if spout > 0:
        hgt = spout * .55 * s
        for k in range(5):
            a = (k - 2) * .22
            c.new_path(); c.move_to(bh[0], bh[1])
            c.curve_to(bh[0] + a * .2 * hgt, bh[1] - .5 * hgt, bh[0] + a * .6 * hgt, bh[1] - .9 * hgt, bh[0] + a * 1.0 * hgt, bh[1] - .75 * hgt)
            c.set_source_rgba(.85, .93, 1, .85 * light); c.set_line_width(max(6, .022 * s)); c.stroke()
        for k in range(10):
            p = (t * 1.4 + k * .1) % 1
            dx = math.sin(k * 2.3) * .5 * hgt * p; dy = -hgt * (1.1 * p - .9 * p * p) * 1.2
            ell(c, bh[0] + dx, bh[1] + dy, .012 * s, .016 * s); c.set_source_rgba(.85, .93, 1, (1 - p) * light); c.fill()
    return mc, bh

# ---------------- backgrounds ----------------
def bay(c, light=1.0, horizon=1000, night=False):
    if night:
        sky(c, horizon, col_scale((14, 18, 36), light), col_scale((40, 46, 74), light))
        for k in range(40):
            sx = (k * 263) % W; sy = (k * 137) % int(horizon * .8)
            ell(c, sx, sy, 3, 3); c.set_source_rgba(1, 1, 1, .5); c.fill()
        town(c, -20, 520, horizon, sc=.6, dim=.45 * light, seed=11, windows=.6)
        lh = lighthouse(c, 900, horizon - 6, 230, dim=.5 * light); lamp_window(c, lh, True)
        sea(c, horizon, H, col_scale(NSEA0, light), col_scale(NSEA1, light), glint=.05)
    else:
        sky(c, horizon, col_scale((140, 156, 172), light), col_scale((200, 206, 210), light))
        town(c, -20, 520, horizon, sc=.6, dim=.95 * light, seed=11, windows=.1)
        lh = lighthouse(c, 900, horizon - 6, 230, dim=.95 * light); lamp_window(c, lh, False)
        sea(c, horizon, H, col_scale(SEA0, light), col_scale(SEA1, light), glint=.12)

def prom_front(c, y, light=1.0, night=False):
    """the prom railing and paving in front of the sea, top edge at y"""
    pav = (70, 72, 80) if night else (150, 148, 142)
    c.rectangle(0, y, W, H - y); shaded(c, pav, 0, W, light, edge=False)
    for k in range(5): c.rectangle(0, y + 30 + k * 70, W, 4); c.set_source_rgba(0, 0, 0, .25); c.fill()
    railing(c, y, h=120, c=(30, 32, 36) if not night else (12, 14, 18))

def lamp_post(c, x, base, h, on=True, light=1.0):
    c.rectangle(x - 10, base - h, 20, h); shaded(c, (36, 40, 48), x - 10, x + 10, light)
    c.new_path(); c.arc(x, base - h, 34, math.pi, 0); c.close_path(); c.set_source_rgb(*col((36, 40, 48), light)); c.fill()
    if on:
        g = cairo.RadialGradient(x, base - h + 20, 5, x, base - h + 20, 220)
        g.add_color_stop_rgba(0, 1, .9, .6, .55); g.add_color_stop_rgba(1, 1, .9, .6, 0)
        c.set_source(g); c.arc(x, base - h + 20, 220, 0, TAU); c.fill()
        ell(c, x, base - h + 14, 22, 14); c.set_source_rgb(1, .92, .65); c.fill()

def prom_night(c, light=1.0):
    bay(c, light, horizon=1050, night=True)
    prom_front(c, 1520, light, night=True)
    for x in (120, 960): lamp_post(c, x, 1560, 560, light=light)

def bench(c, x, base, w, light=1.0):
    c.rectangle(x - w / 2, base - .32 * w, w, .06 * w); shaded(c, (120, 84, 52), x - w / 2, x + w / 2, light)
    for k in range(3): c.rectangle(x - w / 2, base - .62 * w + k * .08 * w, w, .05 * w); shaded(c, (132, 92, 58), x - w / 2, x + w / 2, light)
    for sg in (-1, 1):
        c.rectangle(x + sg * .42 * w - 10, base - .32 * w, 20, .32 * w); shaded(c, (30, 30, 34), x + sg * .42 * w - 10, x + sg * .42 * w + 10, light)

def whale_inside(c, light=1.0):
    vgrad(c, 0, H, col_scale((78, 30, 40), light), col_scale((30, 10, 16), light))
    for k in range(5):   # soft arches
        c.new_path(); c.arc(540, 1500, 380 + k * 150, math.pi, 0); c.set_source_rgba(.9, .5, .55, .08); c.set_line_width(40); c.stroke()
    ell(c, 540, 1880, 820, 260); c.set_source_rgb(*col((176, 80, 96), light)); c.fill()   # tongue
    ell(c, 540, 1840, 700, 180); c.set_source_rgba(1, .7, .75, .12); c.fill()

def chip_glow(c, x, y, r=320):
    g = cairo.RadialGradient(x, y, 10, x, y, r)
    g.add_color_stop_rgba(0, 1, .85, .5, .45); g.add_color_stop_rgba(1, 1, .85, .5, 0)
    c.set_source(g); c.arc(x, y, r, 0, TAU); c.fill()

def fireworks(c, t, n=4, y0=200, y1=800, a=1.0, seed=0):
    for k in range(n):
        fx = 150 + ((k * 337 + seed * 101) % 780); fy = y0 + ((k * 211 + seed * 53) % max(1, (y1 - y0)))
        firework(c, fx, fy, 160, ((t * .9 + k * .37) % 1.3) / 1.3, FW[(k + seed) % len(FW)])

def boat(c, x, y, w, light=1.0):
    c.new_path(); c.move_to(x - w / 2, y); c.line_to(x + w / 2, y); c.line_to(x + .36 * w, y + .28 * w); c.line_to(x - .36 * w, y + .28 * w); c.close_path(); shaded(c, (196, 70, 50), x - w / 2, x + w / 2, light)
    c.rectangle(x - w / 2, y, w, .05 * w); shaded(c, (240, 236, 226), x - w / 2, x + w / 2, light)

def stamp(c, x, y, w, text, light=1.0):
    h = 1.2 * w
    c.rectangle(x - w / 2, y - h / 2, w, h); c.set_source_rgb(*col((250, 248, 240), light)); c.fill()
    for k in range(13):   # perforations
        for (px, py) in ((x - w / 2 + k * w / 12, y - h / 2), (x - w / 2 + k * w / 12, y + h / 2)):
            ell(c, px, py, w * .025, w * .025); c.set_source_rgb(*col((150, 160, 170))); c.fill()
    for k in range(15):
        for (px, py) in ((x - w / 2, y - h / 2 + k * h / 14), (x + w / 2, y - h / 2 + k * h / 14)):
            ell(c, px, py, w * .025, w * .025); c.set_source_rgb(*col((150, 160, 170))); c.fill()
    c.rectangle(x - .4 * w, y - .5 * h + .08 * w, .8 * w, h - .16 * w); c.set_source_rgb(*col((196, 38, 34), light)); c.fill()
    c.rectangle(x - .34 * w, y - .5 * h + .14 * w, .68 * w, h - .28 * w); c.set_source_rgb(*col((246, 236, 210), light)); c.fill()
    text_center(c, "2ND", x, y - .2 * h, .18 * w, (196, 38, 34))
    text_center(c, text, x, y + .1 * h, .045 * w, (40, 40, 60))

def magnifier(c, x, y, r, text, size):
    c.save(); c.new_path(); c.arc(x, y, r, 0, TAU); c.clip()
    c.set_source_rgb(.98, .96, .9); c.paint()
    lines = text.split("|")
    for k, ln_ in enumerate(lines): text_center(c, ln_, x, y + (k - (len(lines) - 1) / 2) * size * 1.15 + size * .35, size, (40, 40, 60))
    c.restore()
    c.new_path(); c.arc(x, y, r, 0, TAU); c.set_source_rgb(.15, .15, .18); c.set_line_width(22); c.stroke()
    c.new_path(); c.move_to(x + .72 * r, y + .72 * r); c.line_to(x + 1.25 * r, y + 1.25 * r); c.set_line_width(46); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)

def envelope2(c, x, y, w, ang=0.0, text=None):
    c.save(); c.translate(x, y); c.rotate(ang)
    h = .62 * w
    c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(.98, .96, .9); c.fill()
    c.new_path(); c.move_to(-w / 2, -h / 2); c.line_to(0, h * .05); c.line_to(w / 2, -h / 2); c.set_source_rgba(0, 0, 0, .25); c.set_line_width(4); c.stroke()
    c.rectangle(w / 2 - .22 * w, -h / 2 + .06 * w, .16 * w, .18 * w); c.set_source_rgb(*col((196, 38, 34))); c.fill()
    if text: text_center(c, text, 0, h * .32, .13 * w, (40, 40, 60))
    c.restore()

def bingo_bag(c, x, y, w, knot=0.0, light=1.0):
    """drawstring cloth bag, bottom centre at (x, y)"""
    h = 1.0 * w
    c.new_path(); c.move_to(x - .3 * w, y - h); c.curve_to(x - .6 * w, y - .6 * h, x - .6 * w, y, x, y); c.curve_to(x + .6 * w, y, x + .6 * w, y - .6 * h, x + .3 * w, y - h); c.close_path()
    shaded(c, (40, 110, 80), x - .6 * w, x + .6 * w, light)
    text_center(c, "BINGO", x, y - .35 * h, .2 * w, (246, 236, 210))
    neck = y - h
    q = clamp01(knot)
    c.new_path(); c.move_to(x - .3 * w, neck); c.line_to(x - .12 * w * (1 - q * .6), neck - .18 * w); c.line_to(x + .12 * w * (1 - q * .6), neck - .18 * w); c.line_to(x + .3 * w, neck); c.close_path(); shaded(c, (40, 110, 80), x - .3 * w, x + .3 * w, light)
    if q > 0:
        ell(c, x, neck - .2 * w, .12 * w * q, .08 * w * q); shaded(c, (30, 90, 64), x - .12 * w, x + .12 * w, light)
        for sg in (-1, 1):
            c.new_path(); c.move_to(x, neck - .22 * w); c.line_to(x + sg * .2 * w * q, neck - .38 * w * q); c.set_source_rgb(*col((236, 200, 90), light)); c.set_line_width(10); c.stroke()

def cheese_sandwich(c, x, y, w, bite=False, light=1.0):
    c.new_path(); c.move_to(x - w / 2, y); c.line_to(x + w / 2, y); c.line_to(x, y - .8 * w); c.close_path(); shaded(c, (230, 200, 150), x - w / 2, x + w / 2, light)
    c.new_path(); c.move_to(x - .42 * w, y - .07 * w); c.line_to(x + .42 * w, y - .07 * w); c.line_to(x + .36 * w, y - .2 * w); c.line_to(x - .36 * w, y - .2 * w); c.close_path(); c.set_source_rgb(*col((246, 196, 60), light)); c.fill()
    if bite:
        ell(c, x, y - .8 * w, .18 * w, .18 * w); c.set_source_rgb(*col((30, 10, 16))); c.fill()

def digital_clock(c, x, y, w, text, light=1.0):
    rrect(c, x - w / 2, y - .22 * w, w, .44 * w, 18); c.set_source_rgb(*col((20, 20, 24), light)); c.fill()
    text_center(c, text, x, y + .13 * w, .3 * w, (255, 80, 70))

def townsfolk(c, y, h, t, n=6, x0=110, dx=170, eyes="happy", mouth="smile", chips=False, light=1.0):
    for k in range(n):
        x = x0 + k * dx
        figure(c, x, y - 6 * (k % 2), h, coat=TOWNS[k % 6], hood=False, hair=[(60, 40, 30), (200, 200, 200), (180, 110, 50)][k % 3],
               eyes=eyes, mouth=mouth, armR=60 if chips else 10, light=light)

def splash(c, x, y, w, t, a=1.0):
    for k in range(9):
        an = math.pi + (k + .5) * math.pi / 9
        p = (t * 1.5 + k * .13) % 1
        ell(c, x + math.cos(an) * w * (.3 + .7 * p), y + math.sin(an) * w * .6 * (p * 2 - p * p), 14, 18); c.set_source_rgba(.85, .93, 1, a * (1 - p)); c.fill()

# ---------------- scenes ----------------
def s01_bg(c):
    street(c)
    board(c, 90, 220, 900, 900, [("PORT SOLACE - RULE #25", 90, 54, (120, 34, 30)), ("MAKING A", 230, 90, (25, 25, 28)),
                                 ("NEW YEAR'S", 360, 104, (25, 25, 28)), ("RESOLUTION", 490, 110, (25, 25, 28)),
                                 ("IS ILLEGAL", 670, 136, (196, 38, 34)), ("(EVEN SMALL ONES)", 810, 52, (90, 80, 70))], post=False, light=1.0)
    c.set_source_rgb(.2, .15, .1); c.set_line_width(8)
    for x in (200, 880): c.move_to(x, 220); c.line_to(x, 0)
    c.stroke()
def s01_dyn(c, t, T, st):
    me(c, 540, 1910, 470, eyes="open" if (t % 2.2) > .12 else "closed", mouth="line", armR=40, armL=10)
    u = 470 / 2.85
    rrect(c, 540 + .7 * u, 1910 - 470 * .62, 70, 90, 6); c.set_source_rgb(.97, .96, .92); c.fill()   # notepad, blank
    for k in range(4): c.rectangle(540 + .7 * u + 10, 1910 - 470 * .62 + 18 + k * 18, 50, 3); c.set_source_rgba(.4, .5, .7, .6); c.fill()

def s02_bg(c): bay(c, horizon=1000)
def s02_dyn(c, t, T, st):
    we = at("02", "WENDY", 1) - .4; ba = at("02", "BAY") - .3
    p = ease(clamp01((t - we + .6) / 1.2)) if t > we - .6 else 0
    s = 1500
    y = lerp(1700, 1180, p)
    whale(c, 1120, y, s, facing=-1, eyes="open" if p > .6 else "closed", t=t, spout=.5 if t > ba else 0)
    waves_front(c, 1330, t, colr=SEA0, amp=18)
    prom_front(c, 1640)
    for k, x in enumerate((180, 900)):
        figure(c, x, 1900, 300, coat=TOWNS[k + 1], hood=False, hair=(60, 40, 30), eyes="up" if p > .3 else "open", mouth="o" if p > .5 else "line")
    if t > ba: plate_sign(c, "ACTUAL SIZE: THE BAY", 540, 1830, 70, **SIGN)
    elif t > we: plate_sign(c, "WENDY (WHALE)", 540, 1830, 70, **SIGN)

def s03_bg(c): bay(c, horizon=900)
def s03_dyn(c, t, T, st):
    sw = at("03", "SWALLOWS") - .5; br = at("03", "BREAK") - .3
    s = 1200
    if t < sw + .35:
        boat(c, 560, 1360 + 8 * math.sin(t * 2), 380)
        figure(c, 560, 1380 + 8 * math.sin(t * 2), 420, coat=TOWNS[4], hood=False, hair=(180, 110, 50), eyes="happy" if t < sw else "wide", mouth="grin" if t < sw else "o", armR=150, armL=20)
        if t < sw - .1: bubble(c, 540, 520, "I'LL GO TO THE GYM!", 84, tail=(1, 1))
    if t > sw - .4:
        q = ease(clamp01((t - sw + .4) / .7))
        shut = clamp01((t - sw - .35) / .2)
        whale(c, lerp(1500, 1230, q), lerp(1900, 1250, q) + 120 * clamp01((t - sw - .8) / .8), s, facing=-1, mouth=(1 - shut) * q, eyes="happy" if shut >= 1 else "wide", t=t, tail=False)
        if shut >= 1 and t < sw + 1.2: splash(c, 560, 1380, 420, t)
    waves_front(c, 1420, t, amp=16)
    if t > br: plate_sign(c, "UNTIL YOU BREAK IT", 540, 1830, 76, **SIGN)

def s04_dyn(c, t, T, st):
    whale_inside(c)
    ch = at("04", "CHEESE") - .3; we = at("04", "WEEKS") - .3; sa = at("04", "SANDWICH") - .3
    ferret_sit(c, 420, 1760, 620, blink=(t % 2.5) < .12, chain_=True)
    calendar(c, 840, 380, "WEEK", 3 if t > we else 1, 260)
    if t > sa:
        cheese_sandwich(c, 690, 1300, 200, bite=t > sa + .8)
        plate_sign(c, "BROKEN: CHEESE SANDWICH", 540, 1840, 66, **SIGN)
    elif t > ch: plate_sign(c, "GAVE UP: CHEESE", 540, 1840, 72, **SIGN)

def s05_bg(c): street(c)
def s05_dyn(c, t, T, st):
    sn = at("05", "SNEAKY") - .3; stp = at("05", "STAMP") - .3; sm = at("05", "SMALL") - .3; po = at("05", "POSTS") - .3
    if t < po:
        figure(c, 260, 1890, 900, **DEREK, eyes="narrow" if t > sn else "open", mouth="smile", armR=60, armL=8)
        if t > stp:
            stamp(c, 740, 900, 420, "EAT FEWER BISCUITS")
            if t > sm: magnifier(c, 720, 1000, 200, "EAT FEWER|BISCUITS", 66)
        if t > sm: plate_sign(c, "VERY SMALL", 540, 300, 90, **SIGN)
        elif t > sn: plate_sign(c, "SNEAKY", 540, 300, 90, **SIGN)
    else:
        q = ease(clamp01((t - po) / .7))
        postbox(c, 700, 1900, 820)
        figure(c, 300, 1890, 900, **DEREK, eyes="happy", mouth="grin", armR=80, armL=8)
        envelope2(c, lerp(470, 700, q), lerp(1150, 1220, q), 300, ang=-.1, text="TO: DEREK")
        plate_sign(c, "TO: HIMSELF", 540, 300, 90, **SIGN)

def s06_bg(c): hall(c)
def s06_dyn(c, t, T, st):
    wh = at("06", "WHISPERS") - .3; kn = at("06", "KNOT") - .4
    figure(c, 330, 1880, 1000, **MAG, eyes="narrow", mouth="o" if wh < t < kn else "smile", armR=60, armL=10, glasses=True)
    bingo_bag(c, 760, 1520, 360, knot=clamp01((t - kn) / .5) if t > kn else 0)
    if wh < t < kn:
        for k in range(3):
            p = (t * .8 + k / 3) % 1
            text_center(c, "psst", lerp(520, 700, p), 820 - 40 * k, 50, (240, 230, 200), alpha=1 - p)
    if t > kn: plate_sign(c, "SECRET: IN THE BAG", 540, 1840, 80, **SIGN)

def s07_bg(c): pub(c)
def s07_dyn(c, t, T, st):
    pr = at("07", "PROMISED") - .3; fo = at("07", "FOUR") - .3; ar = at("07", "ARGUING") - .3
    if t < fo:
        ron(c, 320, 1880, 920, eyes="happy", armR=40)
        figure(c, 770, 1880, 920, **STEVE, eyes="happy", mouth="smile", armL=40)
        if t > pr: bubble(c, 540, 400, "WE'LL ARGUE LESS!", 84, tail=(1, 1))
    else:
        ron(c, 320, 1880, 920, eyes="narrow", armR=100)
        figure(c, 770, 1880, 920, **STEVE, eyes="narrow", mouth="shout", armL=100)
        if t > ar:
            bubble(c, 330, 330, "I SAID IT FIRST!", 66, tail=(1, 1))
            bubble(c, 770, 640, "NO, I DID!", 66, tail=(-1, 1))
        plate_sign(c, "BROKEN IN: 4 SECONDS", 540, 1840, 72, **SIGN)

def s08_bg(c):
    harbour_day(c, wall_y=1500)
    c.rectangle(250, 1000, 340, 920); shaded(c, (84, 84, 86), 250, 590)   # stone post
    c.rectangle(700, 1040, 300, 26); shaded(c, (120, 90, 60), 700, 1000)   # little table
    for x in (720, 980): c.rectangle(x - 10, 1066, 20, 860); shaded(c, (110, 80, 50), x - 10, x + 10)
def s08_dyn(c, t, T, st):
    ch = at("08", "CHIPS") - .3; wa = at("08", "ALLOWS") - .5; an = at("08", "ANYWAY") - .3
    if t > wa:   # Wendy's eye and back peek up out of the harbour behind
        q = ease(clamp01((t - wa) / .7))
        whale(c, 1260, lerp(1560, 1330, q), 900, facing=-1, eyes="happy", t=t, tail=False)
        c.rectangle(0, 1500, W, H - 1500); shaded(c, (84, 84, 86), 0, W, edge=False)
        c.rectangle(250, 1000, 340, 920); shaded(c, (84, 84, 86), 250, 590)
        c.rectangle(700, 1040, 300, 26); shaded(c, (120, 90, 60), 700, 1000)
        for x in (720, 980): c.rectangle(x - 10, 1066, 20, 860); shaded(c, (110, 80, 50), x - 10, x + 10)
    gull(c, 420, 1000, 5.6, facing=1, hat=True, eye="narrow", chip=t > ch, head_tilt=.15 * math.sin(t * 1.5))
    chip_cone(c, 850, 820, 210, t, steam=1.0 if t > ch else 0)
    if t > an: plate_sign(c, "HE WAS GOING TO ANYWAY", 540, 1830, 66, **SIGN)
    elif t > wa: plate_sign(c, "ALLOWED", 540, 1830, 80, **SIGN)
    elif t > ch: plate_sign(c, "RESOLUTION: MORE CHIPS", 540, 1830, 66, **SIGN)

def s09_bg(c): harbour_day(c, wall_y=1500)
def s09_dyn(c, t, T, st):
    me(c, 230, 1900, 900, eyes="narrow", mouth="tight", armR=10)
    ba = at("09", "BARRY") - .4
    if t > ba:
        p = ease(clamp01((t - ba) / .5))
        bx = lerp(1300, 740, p)
        bar(c, bx, 1900, 1000, eyes="happy", mouth="grin", armR=50)
        chip_cone(c, bx + 220, 1900 - 1000 * .62, 140, t, steam=1.0)
        plate_sign(c, "UNCLE BARRY", 540, 300, 90, **SIGN)

def s10_bg(c): street(c)
def s10_dyn(c, t, T, st):
    sa = at("10", "SAME") - .3; lo = at("10", "LOUDLY") - .3
    if t < lo:
        bar(c, 300, 1890, 1000, eyes="happy", mouth="smile", armR=40)
        rrect(c, 560, 380, 470, 760, 20); c.set_source_rgb(.98, .97, .94); c.fill()
        c.rectangle(560, 380, 470, 100); c.set_source_rgb(*col((196, 38, 34))); c.fill()
        text_center(c, "RESOLUTIONS", 795, 455, 60, (255, 250, 240))
        yrs = ["2023", "2024", "2025", "2026"]
        n = 1 + int(max(0, t - .4) / .45)
        for k in range(min(4, n)):
            text_center(c, f"{yrs[k]}: NO CHIPS", 795, 580 + k * 120, 62, (30, 30, 36))
            if k < 3:
                c.new_path(); c.move_to(600, 560 + k * 120); c.line_to(990, 560 + k * 120); c.set_source_rgb(*col((196, 38, 34))); c.set_line_width(8); c.stroke()
    else:
        bar(c, 540, 1890, 1100, eyes="closed", mouth="shout", armL=140, armR=140)
        u = 1100 / 2.85
        shout_lines(c, 540, 1890 - 2.4 * u, 1, t, r0=260, r1=420)
        shout_lines(c, 540, 1890 - 2.4 * u, -1, t, r0=260, r1=420)
        bubble(c, 540, 300, "NO MORE CHIPS!!", 110, tail=(-1, 1))

def s11_bg(c):
    prom_night(c)
def s11_dyn(c, t, T, st):
    fi = at("11", "FIREWORKS") - .3; be = at("11", "BENCH") - .4; br = at("11", "BREATH") - .3
    if t > fi: fireworks(c, t, n=5, y0=150, y1=700)
    bench(c, 600, 1880, 520)
    q = ease(clamp01((t - be) / .5)) if t > be else 0
    by = lerp(1890, 1880 - .32 * 520, q)
    bar(c, lerp(380, 600, q), by, 820, eyes="closed" if t > br else "happy", mouth="tight" if t > br else "smile", armL=60 if t > br else 10, armR=60 if t > br else 40, light=.85)
    if t > br:
        u = 820 / 2.85
        for sg in (-1, 1):
            c.new_path(); c.move_to(600 + sg * 1.1 * u, by - 2.3 * u); c.line_to(600 + sg * .7 * u, by - 2.3 * u); c.set_source_rgba(1, 1, 1, .7); c.set_line_width(8); c.stroke()
    digital_clock(c, 860, 560, 260, "00:00")
    plate_sign(c, "MIDNIGHT", 400, 300, 90, **SIGN) if t < br else plate_sign(c, "DEEP BREATH", 400, 300, 90, **SIGN)

def s12_bg(c): prom_night(c)
def s12_dyn(c, t, T, st):
    fireworks(c, t, n=4, y0=100, y1=500, seed=2)
    ch = at("12", "CHIPS") - .3
    bar(c, 540, 2500, 1900, eyes="closed" if t > ch else "wide", mouth="shout", armL=150, armR=20, light=.9)
    if t > .1: bubble(c, 540, 300, "I AM GIVING UP CHIPS!", 92, tail=(-1, 1))

def s13_bg(c): bay(c, light=1.0, horizon=1000, night=True)
def s13_dyn(c, t, T, st):
    qu = at("13", "QUIET") - .3; sto = at("13", "STOOD") - .4
    if t < qu: fireworks(c, t, n=3, y0=150, y1=600, a=.8, seed=4)
    p = ease(clamp01((t - sto) / 1.0)) if t > sto else 0
    if p > 0:
        whale(c, 1150, lerp(1900, 1050, p), 1700, facing=-1, eyes="wide" if p > .7 else "closed", light=.62, t=t, tail=False)
        if p < 1:
            for k in range(8):   # water pouring off
                xx = 120 + k * 120
                c.new_path(); c.move_to(xx, lerp(1900, 1050, p) - 300); c.line_to(xx + 10, 1500); c.set_source_rgba(.7, .8, .95, .35); c.set_line_width(14); c.stroke()
    waves_front(c, 1420, t, colr=NSEA0, amp=10 + 20 * p)
    prom_front(c, 1640, night=True)
    if t > sto: plate_sign(c, "THE WHOLE BAY", 540, 1830, 80, **SIGN)
    elif t > qu: plate_sign(c, "VERY QUIET", 540, 1830, 80, **SIGN)

def s14_bg(c): bay(c, light=1.0, horizon=1000, night=True)
def s14_dyn(c, t, T, st):
    go = at("14", "GONE") - .3; ha = at("14", "HAT") - .3
    if t < go:
        whale(c, 1150, lerp(1050, 1500, ease(clamp01(t / (go + .2)))), 1700, facing=-1, eyes="happy", light=.62, t=t, tail=False, blush=.6)
    if t < go + .8: text_center(c, "GULP", 540, 560, 220, (246, 236, 210))
    # floating paper hat
    hx, hy = 540, 1430 + 10 * math.sin(t * 2)
    waves_front(c, 1440, t, colr=NSEA0, amp=10)
    if t > go - .2:
        c.save(); c.translate(hx, hy); c.rotate(.15 * math.sin(t * 1.6))
        paper_hat(c, 0, 600, 600, colr=HATC, light=.85)
        c.restore()
        for k in range(3):   # ripples
            p = (t * .6 + k / 3) % 1
            ell(c, hx, hy + 30, 120 + 260 * p, 20 + 40 * p); c.set_source_rgba(1, 1, 1, .4 * (1 - p)); c.set_line_width(4); c.stroke()
    prom_front(c, 1640, night=True)
    if t > ha: plate_sign(c, "JUST HIS HAT", 540, 1830, 80, **SIGN)
    elif t > go: plate_sign(c, "BARRY: GONE", 540, 1830, 80, **SIGN)

def s15_dyn(c, t, T, st):
    whale_inside(c)
    ch = at("15", "CHIPS") - .3; wa = at("15", "WARM") - .3
    chip_glow(c, 720, 1180, 360 if t > ch else 120)
    bar(c, 470, 1800, 1000, hat=False, eyes="open" if t < ch else "wide", mouth="line" if t < ch else "o", armR=60)
    chip_cone(c, 720, 1180, 200, t, steam=1.0 if t > ch else .3)
    if t > ch: plate_sign(c, "STILL HAD: CHIPS", 540, 300, 80, **SIGN)
    elif t > wa: plate_sign(c, "DARK. WARM.", 540, 300, 80, **SIGN)

def s16_dyn(c, t, T, st):
    whale_inside(c)
    mi = at("16", "MINUTE") - .3
    chip_glow(c, 640, 1250, 360)
    bar(c, 420, 1900, 1150, hat=False, eyes="narrow", mouth="tight", armR=60)
    chip_cone(c, 660, 1250, 220, t, steam=1.0)
    digital_clock(c, 760, 420, 380, "00:01" if t > mi else "00:00")
    if t > mi: plate_sign(c, "ABOUT A MINUTE", 540, 1840, 76, **SIGN)

def s17_dyn(c, t, T, st):
    sn = at("17", "SNEEZED") - .3; re = at("17", "RECORD") - .3
    if t < sn:
        whale_inside(c)
        chip_glow(c, 640, 1250, 360)
        bar(c, 420, 1900, 1150, hat=False, eyes="happy", mouth="grin", armR=120)
        u = 1150 / 2.85
        rrect(c, 420 + .45 * u, 1900 - 2.55 * u, .1 * u, .5 * u, .03 * u); shaded(c, (238, 200, 100), 420 + .45 * u, 420 + .55 * u)   # the chip
        chip_cone(c, 700, 1300, 200, t, steam=1.0)
        plate_sign(c, "ONE CHIP", 540, 300, 90, **SIGN)
    else:
        bay(c, light=1.0, horizon=1000, night=True)
        k = t - sn
        _, bh = whale(c, 1150, 1250, 1500, facing=-1, eyes="closed" if k < .4 else "happy", light=.62, t=t, spout=clamp01(k / .25), tail=False)
        waves_front(c, 1420, t, colr=NSEA0, amp=12)
        prom_front(c, 1640, night=True)
        p = clamp01(k / 1.6)
        bx = lerp(bh[0], 300, p); by = lerp(bh[1], 1900, p) - 900 * math.sin(p * math.pi) * .8
        c.save(); c.translate(bx, by - 200); c.rotate(-p * TAU * .8 if p < 1 else 0); c.translate(-bx, -(by - 200))
        bar(c, bx, by, 420, hat=False, eyes="wide" if p < 1 else "happy", mouth="o" if p < 1 else "grin", armL=150, armR=150)
        c.restore()
        if t > re: plate_sign(c, "NEW RECORD: 1 MINUTE", 540, 1830, 72, **SIGN)

def s18_bg(c): prom_night(c)
def s18_dyn(c, t, T, st):
    mi = at("18", "MIDNIGHT") - .3; pa = at("18", "PAST") - .3; re = at("18", "REST") - .3
    fireworks(c, t, n=4, y0=120, y1=520, seed=6)
    if t > re - .8:
        q = ease(clamp01((t - re + .8) / .8))
        whale(c, 1380, lerp(1650, 1120, q), 1300, facing=-1, mouth=q, eyes="happy", light=.7, t=t, tail=False)
        prom_front(c, 1520, night=True)
        lamp_post(c, 960, 1560, 560)
    townsfolk(c, 1900, 300, t, n=6, mouth="smile", light=.85)
    bar(c, 330, 1880, 820, eyes="happy", mouth="grin", armR=100 if t > re else 40, light=.9)
    u = 820 / 2.85
    chip_cone(c, 330 + 1.0 * u, 1880 - 2.2 * u, 150, t, steam=1.0)
    if t > re:
        for k in range(6):   # chips flying into Wendy's mouth
            p = (t * 1.2 + k / 6) % 1
            cx = lerp(330 + 1.0 * u, 840, p); cy = lerp(1880 - 2.4 * u, 1300, p) - 260 * math.sin(p * math.pi)
            c.save(); c.translate(cx, cy); c.rotate(p * 6 + k)
            rrect(c, -10, -36, 20, 72, 6); shaded(c, (238, 200, 100), -10, 10); c.restore()
    digital_clock(c, 540, 860, 280, "00:01" if t > pa else "00:00")
    if t > re: plate_sign(c, "WENDY GETS THE REST", 540, 300, 74, **SIGN)
    elif t > pa: plate_sign(c, "00:01: CHIPS AGAIN", 540, 300, 74, **SIGN)
    elif t > mi: plate_sign(c, "00:00: NO CHIPS", 540, 300, 74, **SIGN)

S = {
 "r25_01": lambda: scene(s01_bg, s01_dyn, z=(1.0, 1.04, 540, 1000), rain=0.5, fog=0.2),
 "r25_02": lambda: scene(s02_bg, s02_dyn, z=(1.0, 1.03, 540, 1000), rain=0.3, fog=0.1),
 "r25_03": lambda: scene(s03_bg, s03_dyn, z=(1.0, 1.03, 540, 1000), rain=0.2, fog=0.1),
 "r25_04": lambda: scene(lambda c: None, s04_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r25_05": lambda: scene(s05_bg, s05_dyn, z=(1.0, 1.03, 540, 1000), rain=0.3, fog=0.1),
 "r25_06": lambda: scene(s06_bg, s06_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r25_07": lambda: scene(s07_bg, s07_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r25_08": lambda: scene(s08_bg, s08_dyn, z=(1.0, 1.03, 540, 1000), rain=0.3, fog=0.1),
 "r25_09": lambda: scene(s09_bg, s09_dyn, z=(1.0, 1.04, 540, 1000), rain=0.3, fog=0.1),
 "r25_10": lambda: scene(s10_bg, s10_dyn, z=(1.0, 1.03, 540, 1000), rain=0.2, fog=0),
 "r25_11": lambda: scene(s11_bg, s11_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0.1),
 "r25_12": lambda: scene(s12_bg, s12_dyn, z=(1.0, 1.05, 540, 900), rain=0, fog=0),
 "r25_13": lambda: scene(s13_bg, s13_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0.1),
 "r25_14": lambda: scene(s14_bg, s14_dyn, z=(1.0, 1.04, 540, 1100), rain=0, fog=0.1),
 "r25_15": lambda: scene(lambda c: None, s15_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r25_16": lambda: scene(lambda c: None, s16_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r25_17": lambda: scene(lambda c: None, s17_dyn, z=(1.0, 1.02, 540, 1000), rain=0, fog=0),
 "r25_18": lambda: scene(s18_bg, s18_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r25_19": lambda: endcard("RULE #25", ["NEVER MAKE A", "NEW YEAR'S RESOLUTION"]),
}
LAST = CAPS.pop("r25_19")
SOUND = {"rain_default": 0.0, "waves_default": 0.0, "drone": 0.2,
         "rain": {"r25_01": 0.3, "r25_02": 0.2, "r25_05": 0.3, "r25_09": 0.2, "r25_19": 0.5},
         "waves": {"r25_02": 0.5, "r25_03": 0.5, "r25_08": 0.4, "r25_13": 0.5, "r25_14": 0.5},
         "hits": [("r25_02", at("02", "BAY"), 60, .5, 2, "thud"),
                  ("r25_03", at("03", "SWALLOWS"), 0, .3, 0, "whoosh"), ("r25_03", at("03", "WHOLE"), 60, .5, 2, "thud"),
                  ("r25_04", at("04", "SANDWICH"), 300, .25, 3, "boing"),
                  ("r25_05", at("05", "SMALL"), 1318, .16, 2, "bell"),
                  ("r25_06", at("06", "KNOT"), 220, .25, 3, "boing"),
                  ("r25_07", at("07", "FOUR"), 300, .25, 3, "boing"),
                  ("r25_08", at("08", "ANYWAY"), 1318, .16, 2, "bell"),
                  ("r25_10", at("10", "LOUDLY"), 220, .25, 3, "boing"),
                  ("r25_11", at("11", "FIREWORKS"), 0, .3, 0, "whoosh"),
                  ("r25_13", at("13", "STOOD"), 40, .6, 2.5, "thud"),
                  ("r25_14", at("14", "GULP"), 60, .5, 2, "thud"),
                  ("r25_16", at("16", "MINUTE"), 1318, .16, 2, "bell"),
                  ("r25_17", at("17", "SNEEZED"), 0, .3, 0, "whoosh"), ("r25_17", at("17", "RECORD"), 988, .16, 2, "bell"),
                  ("r25_18", at("18", "REST"), 300, .25, 3, "boing"),
                  ("r25_19", 0.0, 40, .4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview":
        ids = [f"r25_{a}" for a in sys.argv[2].split(",")] if len(sys.argv) > 2 else None
        at_ = tuple(float(a) for a in sys.argv[3].split(",")) if len(sys.argv) > 3 else (0.3, 0.85)
        preview(S, DUR, ids=ids, name=f"sheet_{EPN}", caps=CAPS, at=at_)
    else: render_episode(EPN, S, DUR, "Port Solace - Rule 25 - The Resolution.mp4", SOUND, caps=CAPS)
