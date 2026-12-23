import sys, json; sys.path.insert(0, "/home/claude/ep")
import kit
from kit import *
_MIX = kit.mix_audio
from ep_r2 import hand_pos, harbour_day
from ep_r3 import DEREK, street
from ep_r4 import MAG, hall
from ep_r5 import ferret_sit, town_hall
from ep_r6 import ron, STEVE, pub
from ep_r16 import ell, plate_sign, xmas_tree, lounge, house_front, window, window_bars, night_house, sock
from ep_r17 import sprout, calendar
kit.mix_audio = _MIX   # keep the standard mixer even if an imported episode patched it
import caps as CAP

EPN = "r20"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
PAD = {"19": 1.8, "02": 0.6, "03": 0.6, "04": 0.7, "05": 0.7, "07": 0.6, "08": 0.7, "09": 0.6, "10": 0.6, "11": 0.6, "12": 0.7, "13": 0.8, "14": 0.8, "15": 0.8, "16": 0.9, "17": 0.9, "18": 1.0}
DUR = {f"{EPN}_{k:02d}": VO[f"{EPN}_{k:02d}"] + PAD.get(f"{k:02d}", 0.35) for k in range(1, 20)}
RED = {"illegal", "sprouts", "gordon", "goat", "church", "plate", "table", "door", "clock", "late", "wales", "second", "bingo", "whole", "down",
       "ninety", "january", "round", "barry", "fifty", "hat", "socks", "gravy", "eye", "sniffed", "drank", "face", "too", "three", "empty"}
CAPS = CAP.build(EPN, "scripts_r20.json", RED)
def at(k, word, n=0):
    """when the nth use of a word is spoken in line k"""
    return [w[1] for w in CAPS[f"r20_{k}"] if w[0].strip(".,?!") == word.upper()][n]

TAU = 2 * math.pi
FUR = (236, 230, 214)
FUR_D = (204, 196, 178)
HORN = (150, 128, 100)
MUZZ = (228, 196, 186)
IRIS = (226, 176, 60)
RIB = (204, 40, 44)
GREEN = (110, 160, 70)
ME = dict(coat=(60, 112, 128), hood=False, hair=(60, 40, 30))
SIGN = dict(bg=(246, 236, 210), fg=(196, 38, 34))

BARRY = dict(coat=(200, 110, 50), pants=(50, 50, 70), hood=False, hair=None)   # Uncle Barry, as in ep_r12
def barry(c, x, foot, h, **kw):
    figure(c, x, foot, h, **{**BARRY, **kw})
    u = h / 2.85; headT = foot - 2.85 * u
    c.new_path(); c.save(); c.translate(x, headT + 0.42 * u); c.scale(1.6, 0.5); c.arc(0, 0, 0.1 * u, math.pi, 2 * math.pi); c.restore(); c.set_source_rgb(*col((90, 60, 40))); c.fill()

def me(c, x, foot, h, **kw): figure(c, x, foot, h, **ME, **kw)
def clamp01(v): return max(0.0, min(1.0, v))

# ---------------- Gordon, the goat the size of the church ----------------
def goat_head(c, x, y, s, t=0.0, eyes="open", mouth="line", look=(0, 0), brows=None, light=1.0, chew=False, hat=None, tongue=False):
    """head centred at (x, y); s = head height"""
    # horns
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sg in (-1, 1):
        c.new_path(); c.move_to(x + sg * .2 * s, y - .4 * s)
        c.curve_to(x + sg * .26 * s, y - .82 * s, x + sg * .62 * s, y - .9 * s, x + sg * .66 * s, y - .58 * s)
        c.set_source_rgb(*col(HORN, light)); c.set_line_width(.15 * s); c.stroke()
        for k in range(3):
            q = .25 + .2 * k
            hx = x + sg * (.2 + .4 * q) * s; hy = y - (.4 + .45 * math.sin(q * math.pi)) * s
            c.new_path(); c.arc(hx, hy, .06 * s, 0, TAU); c.set_source_rgba(0, 0, 0, .12); c.set_line_width(.02 * s); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    # ears
    for sg in (-1, 1):
        c.save(); c.translate(x + sg * .5 * s, y - .18 * s); c.rotate(sg * .35)
        ell(c, 0, 0, .26 * s, .1 * s); c.restore(); shaded(c, FUR_D, x + sg * .3 * s - .26 * s, x + sg * .3 * s + .26 * s, light)
        c.save(); c.translate(x + sg * .52 * s, y - .17 * s); c.rotate(sg * .35)
        ell(c, 0, 0, .17 * s, .05 * s); c.restore(); c.set_source_rgb(*col((230, 170, 170), light)); c.fill()
    # beard
    c.new_path(); c.move_to(x - .14 * s, y + .44 * s); c.line_to(x + .14 * s, y + .44 * s); c.line_to(x + .03 * s, y + .82 * s); c.line_to(x - .03 * s, y + .78 * s); c.close_path()
    shaded(c, FUR_D, x - .14 * s, x + .14 * s, light)
    # head
    rrect(c, x - .4 * s, y - .5 * s, .8 * s, 1.0 * s, .34 * s); shaded(c, FUR, x - .4 * s, x + .4 * s, light)
    # fringe
    for k in range(4):
        ell(c, x - .15 * s + k * .1 * s, y - .48 * s, .08 * s, .06 * s); c.set_source_rgb(*col(FUR_D, light)); c.fill()
    # muzzle
    ell(c, x, y + .3 * s, .3 * s, .2 * s); shaded(c, MUZZ, x - .3 * s, x + .3 * s, light)
    for sg in (-1, 1):
        ell(c, x + sg * .09 * s, y + .23 * s, .035 * s, .025 * s); c.set_source_rgb(*col((90, 60, 60), light)); c.fill()
    # eyes
    ey = y - .1 * s; ex = .19 * s
    dark = col((24, 20, 20))
    for sg in (-1, 1):
        ecx = x + sg * ex
        if eyes in ("open", "wide", "narrow"):
            r = .13 * s if eyes == "wide" else .115 * s
            ell(c, ecx, ey, r, r * .9); c.set_source_rgb(*col((252, 250, 244), light)); c.fill()
            lx, ly = look[0] * .035 * s, look[1] * .03 * s
            ell(c, ecx + lx, ey + ly, r * .72, r * .66); c.set_source_rgb(*col(IRIS, light)); c.fill()
            rrect(c, ecx + lx - r * .5, ey + ly - r * .14, r, r * .28, r * .13); c.set_source_rgb(*dark); c.fill()
            ell(c, ecx + lx + r * .25, ey + ly - r * .3, r * .1, r * .1); c.set_source_rgb(1, 1, 1); c.fill()
            if eyes == "narrow":
                c.new_path(); c.rectangle(ecx - r - 2, ey - r - 4, 2 * r + 4, r * 1.05); c.set_source_rgb(*col(FUR, light * .95)); c.fill()
                c.new_path(); c.move_to(ecx - r, ey - r * .02); c.line_to(ecx + r, ey - r * .02); c.set_source_rgb(*dark); c.set_line_width(.025 * s); c.stroke()
            ell(c, ecx, ey, r, r * .9); c.set_source_rgba(0, 0, 0, .5); c.set_line_width(.012 * s); c.stroke()
        elif eyes == "happy":
            c.new_path(); c.arc(ecx, ey + .03 * s, .07 * s, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(*dark); c.set_line_width(.03 * s); c.stroke()
        elif eyes == "squeeze":   # > <
            c.new_path(); c.move_to(ecx - sg * .07 * s, ey - .06 * s); c.line_to(ecx + sg * .05 * s, ey); c.line_to(ecx - sg * .07 * s, ey + .06 * s)
            c.set_source_rgb(*dark); c.set_line_width(.03 * s); c.stroke()
        elif eyes == "closed":
            c.new_path(); c.move_to(ecx - .07 * s, ey); c.line_to(ecx + .07 * s, ey); c.set_source_rgb(*dark); c.set_line_width(.03 * s); c.stroke()
    if brows:
        yi, yo = {"stern": (-.14, -.22), "worried": (-.24, -.17), "raised": (-.27, -.25)}[brows]
        c.set_source_rgb(*col((120, 110, 96), light)); c.set_line_width(.035 * s); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for sg in (-1, 1):
            ecx = x + sg * ex
            c.new_path(); c.move_to(ecx - sg * .08 * s, ey + yi * s); c.line_to(ecx + sg * .09 * s, ey + yo * s); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_BUTT)
    # mouth
    my = y + .38 * s
    c.set_source_rgb(*dark); c.set_line_width(.022 * s)
    wob = .03 * s * math.sin(t * 14) if chew else 0
    if mouth == "line":
        c.new_path(); c.move_to(x - .1 * s + wob, my); c.curve_to(x - .03 * s, my + .03 * s + abs(wob), x + .03 * s, my + .03 * s, x + .1 * s + wob, my); c.stroke()
    elif mouth == "smile":
        c.new_path(); c.arc(x, my - .06 * s, .1 * s, .2 * math.pi, .8 * math.pi); c.stroke()
    elif mouth == "open":
        ell(c, x, my + .02 * s, .11 * s, .07 * s + abs(wob)); c.set_source_rgb(*col((70, 30, 34), light)); c.fill()
    elif mouth == "o":
        ell(c, x, my, .045 * s, .05 * s); c.fill()
    elif mouth == "yuck":
        c.new_path(); c.move_to(x - .14 * s, my)
        for k in range(1, 7): c.line_to(x - .14 * s + k * .28 * s / 6, my + (.03 if k % 2 else -.03) * s)
        c.stroke()
        tongue = True
    if tongue:
        ell(c, x + .03 * s, my + .07 * s, .05 * s, .06 * s); c.set_source_rgb(*col((230, 110, 120), light)); c.fill()
    if hat:   # paper crown between the horns
        cc = hat
        c.new_path(); x0, x1, yb, yt = x - .24 * s, x + .24 * s, y - .44 * s, y - .66 * s
        c.move_to(x0, yb)
        for k in range(7): c.line_to(x0 + (k + .5) * (x1 - x0) / 7 if k % 2 == 0 else x0 + (k + .5) * (x1 - x0) / 7, yt if k % 2 == 0 else yb - .08 * s)
        c.line_to(x1, yt); c.line_to(x1, yb); c.close_path(); shaded(c, cc, x0, x1, light)
    return (x, my)

def goat(c, x, base, s, t=0.0, light=1.0, step=0.0, **kw):
    """whole goat, front view. s = head height; about 3.2 s tall"""
    # legs
    for k, lx in enumerate((-.62, -.26, .26, .62)):
        off = step * .1 * s * math.sin(t * 6 + k * 1.6)
        c.rectangle(x + lx * s - .1 * s, base - 1.05 * s - off * (k % 2), .2 * s, 1.05 * s + off * (k % 2)); shaded(c, FUR_D if abs(lx) > .5 else FUR, x + lx * s - .1 * s, x + lx * s + .1 * s, light * (.85 if abs(lx) > .5 else 1))
        c.rectangle(x + lx * s - .11 * s, base - .14 * s, .22 * s, .14 * s); c.set_source_rgb(*col((60, 52, 46), light)); c.fill()
    # body
    ell(c, x, base - 1.35 * s, .98 * s, .58 * s); shaded(c, FUR, x - .98 * s, x + .98 * s, light)
    for k in range(5):
        ell(c, x - .6 * s + k * .3 * s, base - .84 * s, .14 * s, .08 * s); c.set_source_rgb(*col(FUR_D, light)); c.fill()
    # neck
    c.rectangle(x - .22 * s, base - 2.1 * s, .44 * s, .7 * s); shaded(c, FUR, x - .22 * s, x + .22 * s, light * .9)
    return goat_head(c, x, base - 2.35 * s, s, t, light=light, **kw)

# ---------------- props ----------------
def plate(c, x, y, r, n=0, seed=1, light=1.0):
    ell(c, x, y, r, r * .32); c.set_source_rgb(*col((246, 246, 242), light)); c.fill()
    ell(c, x, y, r * .7, r * .22); c.set_source_rgba(0, 0, 0, .06); c.fill()
    rng = np.random.default_rng(seed)
    for k in range(n):
        sprout(c, x + (k - (n - 1) / 2) * r * .32 + rng.uniform(-6, 6), y - r * .12 + rng.uniform(-6, 4), r * .16, light)

def church(c, x, base, h, light=1.0):
    w = .55 * h
    c.rectangle(x - w / 2, base - .45 * h, w, .45 * h); shaded(c, (170, 164, 156), x - w / 2, x + w / 2, light)
    c.new_path(); c.move_to(x - w / 2 - 20, base - .45 * h); c.line_to(x, base - .62 * h); c.line_to(x + w / 2 + 20, base - .45 * h); c.close_path(); shaded(c, (90, 84, 86), x - w / 2, x + w / 2, light)
    tw = .2 * h
    c.rectangle(x - tw / 2, base - .78 * h, tw, .4 * h); shaded(c, (160, 154, 146), x - tw / 2, x + tw / 2, light)
    c.new_path(); c.move_to(x - tw / 2 - 10, base - .78 * h); c.line_to(x, base - 1.0 * h); c.line_to(x + tw / 2 + 10, base - .78 * h); c.close_path(); shaded(c, (90, 84, 86), x - tw / 2, x + tw / 2, light)
    c.new_path(); c.arc(x, base - .68 * h, .05 * h, 0, TAU); c.set_source_rgb(*col((236, 228, 200), light)); c.fill()
    for wx in (-.17, 0, .17):
        c.new_path(); c.rectangle(x + wx * h - .03 * h, base - .32 * h, .06 * h, .14 * h); c.arc(x + wx * h, base - .32 * h, .03 * h, math.pi, 0)
        c.set_source_rgb(*col((240, 200, 110), light)); c.fill()
    c.rectangle(x - .05 * h, base - .14 * h, .1 * h, .14 * h); c.set_source_rgb(*col((90, 60, 40), light)); c.fill()

def paper_hat(c, x, foot, h, colr=(240, 200, 70), bulge=0, light=1.0):
    u = h / 2.85; headT = foot - 2.85 * u; hw = .62 * u; x0, x1 = x - hw / 2 - .02 * u, x + hw / 2 + .02 * u
    yb, yt = headT + .04 * u, headT - .24 * u
    if bulge:
        for k in range(bulge):
            sprout(c, x0 + (k + .5) * (x1 - x0) / bulge, yt + .04 * u, .09 * u, light)
    c.new_path(); c.move_to(x0, yb); c.line_to(x0, yt)
    for k in range(1, 7): c.line_to(x0 + k * (x1 - x0) / 6, yt + (.12 * u if k % 2 else 0))
    c.line_to(x1, yb); c.close_path(); shaded(c, colr, x0, x1, light)

def gravy_boat(c, x, y, s, light=1.0, sprouts=0, empty=False):
    c.new_path(); c.move_to(x - .5 * s, y - .3 * s); c.curve_to(x - .5 * s, y + .1 * s, x + .4 * s, y + .1 * s, x + .5 * s, y - .3 * s)
    c.line_to(x + .8 * s, y - .42 * s); c.line_to(x + .45 * s, y - .38 * s); c.close_path(); shaded(c, (246, 244, 236), x - .5 * s, x + .8 * s, light)
    c.new_path(); c.arc(x - .58 * s, y - .18 * s, .12 * s, 0, TAU); c.set_source_rgb(*col((230, 226, 216), light)); c.set_line_width(.06 * s); c.stroke()
    if not empty:
        ell(c, x, y - .32 * s, .46 * s, .07 * s); c.set_source_rgb(*col((120, 70, 40), light)); c.fill()
    for k in range(sprouts):
        sprout(c, x - .28 * s + k * .2 * s, y - .38 * s - (k % 2) * .06 * s, .1 * s, light)
    ell(c, x, y + .02 * s, .55 * s, .08 * s); c.set_source_rgb(*col((236, 234, 226), light)); c.fill()

def pudding(c, x, y, s, wob=0.0, light=1.0):
    c.save(); c.translate(x, y); c.scale(1 + wob * .06, 1 - wob * .06)
    c.new_path(); c.arc(0, 0, s, math.pi, 0); c.close_path(); shaded(c, (110, 66, 40), -s, s, light)
    c.new_path(); c.move_to(-s * .8, -s * .6)
    for k in range(9): c.line_to(-s * .8 + k * s * .2, -s * (.6 if k % 2 == 0 else .4))
    c.line_to(s * .8, -s * .6); c.arc_negative(0, 0, s, -math.pi * .2, -math.pi * .8); c.close_path(); c.set_source_rgb(*col((250, 248, 240), light)); c.fill()
    for sg in (-1, 1):
        ell(c, sg * s * .14, -s * 1.0, s * .16, s * .07); c.set_source_rgb(*col((60, 130, 70), light)); c.fill()
    for k in range(3): ell(c, (k - 1) * s * .07, -s * .98, s * .05, s * .05); c.set_source_rgb(*col((210, 40, 40), light)); c.fill()
    c.restore()

def dinner(c, y=1480, light=1.0, cloth=(246, 244, 236)):
    c.rectangle(20, y, W - 40, 60); shaded(c, cloth, 20, W - 20, light)
    c.rectangle(20, y + 60, W - 40, 140); shaded(c, (226, 222, 212), 20, W - 20, light * .85)
    for k in range(9): c.rectangle(40 + k * 115, y + 60, 6, 140); c.set_source_rgba(0, 0, 0, .05); c.fill()

def postbox(c, x, base, h, light=1.0):
    w = .42 * h
    rrect(c, x - w / 2, base - h, w, h, w * .4); shaded(c, (204, 40, 44), x - w / 2, x + w / 2, light)
    c.rectangle(x - w * .3, base - .8 * h, w * .6, .05 * h); c.set_source_rgb(.08, .08, .08); c.fill()
    text_center(c, "POST", x, base - .6 * h, .1 * h, (250, 220, 120))
    c.rectangle(x - w / 2 - 6, base - .08 * h, w + 12, .08 * h); c.set_source_rgb(*col((30, 30, 32), light)); c.fill()

def envelope(c, x, y, w, ang=0.0, text=None):
    c.save(); c.translate(x, y); c.rotate(ang)
    h = .62 * w
    c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(.98, .96, .9); c.fill()
    c.new_path(); c.move_to(-w / 2, -h / 2); c.line_to(0, h * .05); c.line_to(w / 2, -h / 2); c.set_source_rgba(0, 0, 0, .25); c.set_line_width(4); c.stroke()
    c.rectangle(w / 2 - .22 * w, -h / 2 + .06 * w, .16 * w, .18 * w); c.set_source_rgb(*col((196, 38, 34))); c.fill()
    text_center(c, "2", w / 2 - .14 * w, -h / 2 + .2 * w, .12 * w, (255, 240, 220))
    if text: text_center(c, text, 0, h * .32, .12 * w, (40, 40, 60))
    for k in range(3): sprout(c, -w * .2 + k * w * .2, h * .02 + 0, w * .045)
    c.restore()

def round_captain(c, x, y, sc, fat=1.6, eye="narrow", head_tilt=0.0, facing=1):
    c.save(); c.translate(x, y); c.scale(fat, 1.0)
    gull(c, 0, 0, sc, facing=facing, hat=True, eye=eye, head_tilt=head_tilt)
    c.restore()
    # belly
    ell(c, x - facing * 10 * sc * fat * .4, y - 50 * sc, 46 * sc * fat * .55, 30 * sc); c.set_source_rgba(1, 1, 1, .5); c.fill()

def sniff(c, x, y, s, t, a=1.0):
    for k in range(3):
        ph = (t * 1.5 + k / 3) % 1
        c.new_path(); c.arc(x - ph * s, y + (k - 1) * s * .25, s * .16, -1.2, 1.2); c.set_source_rgba(1, 1, 1, a * (1 - ph)); c.set_line_width(8); c.stroke()

def dining(c, light=1.0, win=True, shake=0.0):
    lounge(c, light)
    if win:
        window(c, 600 + shake, 220, 380, 520, sky_=(20, 26, 44), light=light)
        window_bars(c, 600 + shake, 220, 380, 520, light=light)

# ---------------- scenes ----------------
def s01_bg(c):
    street(c)
    board(c, 90, 230, 900, 880, [("PORT SOLACE - RULE #20", 90, 54, (120, 34, 30)), ("LEAVING YOUR", 230, 110, (25, 25, 28)), ("SPROUTS", 390, 140, (25, 25, 28)), ("IS ILLEGAL", 570, 140, (196, 38, 34)), ("(PLATES WILL BE CHECKED)", 710, 50, (90, 80, 70))], post=False, light=1.0)
    c.set_source_rgb(.2, .15, .1); c.set_line_width(8)
    for x in (200, 880): c.move_to(x, 230); c.line_to(x, 0)
    c.stroke()
def s01_dyn(c, t, T, st):
    me(c, 330, 1900, 600, eyes="open" if (t % 2.2) > .12 else "closed", mouth="line", armR=40)
    hx, hy = hand_pos(330, 1900, 600, 40, 1)
    plate(c, hx + 120, hy + 30, 130, n=3, seed=2)

def s02_bg(c): street(c)
def s02_dyn(c, t, T, st):
    church(c, 230, 1880, 1000)
    go = at("02", "GORDON", 1) - .3
    p = ease(clamp01((t - go) / 1.4))
    goat(c, 1450 - 690 * p, 1880, 400, t, step=1 - p, eyes="open", mouth="line", look=(-.5, 0), chew=True)
    if t > at("02", "CHURCH") - .2:
        plate_sign(c, "ACTUAL SIZE: CHURCH", 540, 330, 70, **SIGN)

def s03_dyn(c, t, T, st):
    lounge(c, 1.0)
    pl = at("03", "PLATE", 1) - .2; ta = at("03", "TABLE") - .2
    goat_head(c, 540, 640, 620, t, eyes="open", mouth="open" if (pl - .4 < t < pl + .3 or ta - .4 < t < ta + .3) else "line", look=(0, .8), chew=t > pl)
    if t < ta:
        dinner(c, 1500)
        if t < pl: plate(c, 540, 1490, 200, n=1, seed=3)
        else:
            for k in range(5): ell(c, 440 + k * 50, 1492, 10, 5); c.set_source_rgb(.9, .9, .88); c.fill()
    else:
        for k in range(8): ell(c, 200 + k * 95, 1560 + (k % 3) * 20, 22, 9); c.set_source_rgb(*col((226, 222, 212))); c.fill()
    if t > at("03", "PLATE", 0) - .2 and t < pl: plate_sign(c, "LEFTOVERS: 1 SPROUT", 540, 1780, 64, **SIGN)
    elif pl <= t < ta: plate_sign(c, "PLATE: EATEN", 540, 1780, 76, **SIGN)
    elif t >= ta: plate_sign(c, "TABLE: ALSO EATEN", 540, 1780, 76, **SIGN)

def s04_dyn(c, t, T, st):
    night_house(c, .9)
    ho = at("04", "HOUSE") - .3; ea = at("04", "EATS") - .2
    house_front(c, 420, 1760, 560, glow=.8)
    w = 560
    if t > ea:   # the door is gone
        c.rectangle(420 - .08 * w, 1760 - .3 * w, .16 * w, .3 * w); c.set_source_rgb(.03, .03, .04); c.fill()
        c.rectangle(420 - .08 * w, 1760 - .3 * w, .16 * w, .3 * w); c.set_source_rgba(.98, .8, .4, .4); c.fill()
    if t < ho:
        plate(c, 820, 1820, 170, n=1, seed=4)
        if t > at("04", "SPROUT") - .2: plate_sign(c, "ONE SPROUT LEFT", 540, 330, 76, **SIGN)
    else:
        p = ease(clamp01((t - ho) / 1.0))
        goat(c, 1400 - 520 * p, 1900, 360, t, step=1 - p, eyes="narrow", mouth="open" if ea - .3 < t < ea + .4 else "line", brows="stern", look=(-.8, .3), chew=t > ea)
        if t > ea:
            c.save(); c.translate(880 - 40, 1900 - 2.35 * 360 + .38 * 360 + 38); c.rotate(.3)
            c.rectangle(-30, -6, 60, 70); c.set_source_rgb(*col((60, 90, 70))); c.fill(); c.restore()
            plate_sign(c, "FRONT DOOR: EATEN", 540, 330, 76, **SIGN)
        elif t > at("04", "KNOCK") - .2:
            plate_sign(c, "DOES NOT KNOCK", 540, 330, 76, **SIGN)

def s05_bg(c): town_hall(c)
def s05_dyn(c, t, T, st):
    cl = at("05", "CLOCK") - .2; la = at("05", "LATE") - .3
    if t < cl:
        c.new_path(); c.arc(540, 220, 70, 0, TAU); c.set_source_rgb(*col((240, 234, 214))); c.fill()
        c.set_source_rgb(.1, .1, .1); c.set_line_width(8); c.move_to(540, 220); c.line_to(540, 172); c.move_to(540, 220); c.line_to(575, 236); c.stroke()
    else:
        c.new_path(); c.arc(540, 220, 70, 0, TAU); c.set_source_rgb(.12, .12, .14); c.fill()
        p = ease(clamp01((t - cl + .6) / .6))
        goat_head(c, 1250 - 330 * p, 700, 560, t, eyes="happy", mouth="line", chew=True)
        # clock in the mouth
        c.new_path(); c.arc(1250 - 330 * p - 40, 700 + .38 * 560 + 10, 52, 0, TAU); c.set_source_rgb(*col((240, 234, 214))); c.fill()
        c.set_source_rgb(.1, .1, .1); c.set_line_width(6); c.new_path(); c.arc(1250 - 330 * p - 40, 700 + .38 * 560 + 10, 52, 0, TAU); c.stroke()
    ferret_sit(c, 330, 1890, 360, blink=False, chain_=True)
    plate(c, 330, 1900, 180, n=2, seed=5)
    if t > la: plate_sign(c, "EVERYONE: LATE", 540, 1180, 76, **SIGN)

def s06_bg(c): street(c)
def s06_dyn(c, t, T, st):
    po = at("06", "POSTS") - .3; wa = at("06", "WALES") - .3; se = at("06", "SECOND") - .3
    postbox(c, 800, 1900, 560)
    figure(c, 380, 1900, 950, **DEREK, eyes="narrow", mouth="tight", armR=70, armL=10)
    hx, hy = hand_pos(380, 1900, 950, 70, 1)
    if t < po + .8:
        envelope(c, hx + 100, hy - 20, 240, -.2, text="WALES" if t > wa else None)
    else:
        p = ease(clamp01((t - po - .8) / .6))
        envelope(c, hx + 100 + (800 - hx - 100) * p, hy - 20 + (1900 - .8 * 560 - 10 - hy + 20) * p, 240 * (1 - .4 * p), -.2 + .2 * p, text="WALES")
    if t > se: plate_sign(c, "SECOND CLASS", 540, 330, 84, **SIGN)
    elif t > wa: plate_sign(c, "TO: COUSIN, WALES", 540, 330, 70, **SIGN)

def s07_bg(c): hall(c)
def s07_dyn(c, t, T, st):
    bi = at("07", "BINGO") - .3; sw = at("07", "SWALLOWS") - .2; dn = at("07", "DOWN") - .3
    gulp = t > sw
    figure(c, 400, 1900, 1000, **MAG, eyes="closed" if gulp and t < dn else "happy", mouth="o" if gulp and t < sw + .6 else "smile", armR=60, glasses=True)
    hx, hy = hand_pos(400, 1900, 1000, 60, 1)
    if not gulp:
        sprout(c, hx + 40, hy - 50, 52)
        text_center(c, "7", hx + 40, hy - 32, 46, (255, 255, 255))
    if t > bi and t < sw: plate_sign(c, "LITTLE GREEN BINGO BALLS", 540, 1200, 60, **SIGN)
    if t > dn: plate_sign(c, "EYES DOWN", 540, 1200, 84, **SIGN)
    for k in range(4):
        x0 = 760 + (k % 2) * 140; y0 = 1500 + (k // 2) * 140
        sprout(c, x0, y0, 54); text_center(c, str([12, 45, 3, 88][k]), x0, y0 + 18, 44, (255, 255, 255))

def s08_bg(c): pub(c)
def s08_dyn(c, t, T, st):
    c.rectangle(240, 1520, 600, 40); shaded(c, (150, 110, 70), 240, 840)
    c.rectangle(520, 1560, 40, 340); c.set_source_rgb(*col((110, 80, 50))); c.fill()
    un = at("08", "UNDER") - .3
    ph = math.sin(max(0, t - un) * 3.0) if t > un else -1
    sx = 540 + 230 * ph
    sprout(c, sx, 1820 - 30 * abs(math.sin(max(0, t - un) * 6)), 40)
    ron(c, 150, 1900, 780, eyes="narrow", armR=30)
    figure(c, 930, 1900, 780, **STEVE, eyes="narrow", mouth="tight", armL=30)
    c.rectangle(420, 1500, 240, 22); c.set_source_rgba(1, 1, 1, 0); c.fill()
    for xx in (360, 720):
        c.rectangle(xx - 30, 1440, 60, 80); c.set_source_rgba(.9, .7, .3, .85); c.fill()
    if t > at("08", "NINETY") - .4:
        plate_sign(c, "SAME SPROUT SINCE 1991", 540, 300, 66, **SIGN)

def s09_bg(c): harbour_day(c)
def s09_dyn(c, t, T, st):
    ja = at("09", "JANUARY") - .3
    fat = 1.15 if t < ja else 1.15 + .55 * ease(clamp01((t - ja) / .8))
    for k in range(4):
        ph = (t * .9 + k / 4) % 1
        sprout(c, 120 + 420 * ph, 900 + 300 * ph - 260 * math.sin(ph * math.pi), 30)
    round_captain(c, 600, 1680, 4.6, fat=fat, eye="narrow" if t < ja else "angry")
    if t > ja:
        calendar(c, 860, 160, "JAN", None, 220)
        plate_sign(c, "VERY ROUND", 420, 330, 84, **SIGN)

def s10_dyn(c, t, T, st):
    lounge(c, 1.1)
    xmas_tree(c, 880, 1500, 600, t, lights=True)
    me(c, 280, 1900, 900, eyes="narrow", mouth="tight", armR=10)
    ba = at("10", "BARRY") - .4
    if t > ba:
        p = ease(clamp01((t - ba) / .5))
        barry(c, 1250 - 470 * p, 1900, 860, eyes="happy", mouth="grin", armL=40, armR=40)
        paper_hat(c, 1250 - 470 * p, 1900, 860, colr=(240, 200, 70))

def s11_dyn(c, t, T, st):
    lounge(c, 1.05)
    fi = at("11", "FIFTY") - .3
    barry(c, 360, 1900, 1000, eyes="narrow", mouth="frown", armL=30, armR=30, brows="angry")
    plate(c, 820, 1700, 200, n=5, seed=6)
    if t > fi: plate_sign(c, "HATING SPROUTS: 50 YEARS", 540, 330, 64, **SIGN)

def s12_dyn(c, t, T, st):
    lounge(c, 1.05)
    ha = at("12", "HAT") - .3; so = at("12", "SOCKS") - .3; gr = at("12", "GRAVY") - .3
    barry(c, 300, 1900, 1000, eyes="narrow", mouth="tight", armL=10, armR=10)
    paper_hat(c, 300, 1900, 1000, colr=(240, 200, 70), bulge=4 if t > ha else 0)
    dinner(c, 1480)
    plate(c, 300, 1470, 170, n=0)
    gravy_boat(c, 760, 1470, 200, sprouts=4 if t > gr else 0)
    if t > so:
        sock(c, 760, 760, 300, t, drip=False, colr=(196, 60, 60), ang=0.0)
        for k in range(3): sprout(c, 740 + (k - 1) * 30, 880 + k * 40, 26)
    if t > gr: plate_sign(c, "GRAVY: 40% SPROUT", 540, 1780, 64, **SIGN)
    elif t > so: plate_sign(c, "SOCKS: SPROUTY", 540, 1780, 70, **SIGN)
    elif t > ha: plate_sign(c, "HAT: FULL OF SPROUTS", 540, 1780, 66, **SIGN)

def s13_dyn(c, t, T, st):
    ra = at("13", "RATTLED") - .3; wo = at("13", "WOBBLED") - .3; ey = at("13", "EYE") - .3
    shake = 8 * math.sin(t * 40) if t > ra else 0
    dining(c, .95, shake=shake)
    if t > ey:   # Gordon's eye fills the window
        p = ease(clamp01((t - ey) / .6))
        c.save(); c.rectangle(600 + shake, 220, 380, 520); c.clip()
        goat_head(c, 505 + shake, 630 + 1400 * (1 - p), 1500, t, eyes="open", mouth="line", look=(-.6, .6))
        c.restore()
        window_bars(c, 600 + shake, 220, 380, 520)
    dinner(c, 1480)
    pudding(c, 540, 1470, 170, wob=math.sin(t * 18) if t > wo else 0)
    barry(c, 200, 1900, 700, eyes="wide" if t > ey else "narrow", mouth="o" if t > ey else "tight")
    paper_hat(c, 200, 1900, 700, bulge=4)
    if t > ey: plate_sign(c, "A VERY BIG EYE", 540, 1780, 76, **SIGN)

def s14_dyn(c, t, T, st):
    dining(c, .95, win=False)
    fd = at("14", "DOOR") - .3; le = at("14", "LEANED") - .3; lo = at("14", "LOOKED") - .3
    # doorway on the right
    c.rectangle(700, 300, 380, 1220); c.set_source_rgb(*col((18, 22, 34))); c.fill()
    if t < fd:
        c.rectangle(700, 300, 380, 1220); shaded(c, (60, 90, 70), 700, 1080)
    p = ease(clamp01((t - le) / 1.0))
    if t > fd:
        goat_head(c, 1060 - 340 * p, 700 + 160 * p, 640, t, eyes="narrow" if t > lo else "open", brows="stern" if t > lo else None, mouth="line", look=(-.7, .8) if t > lo else (-.5, 0), chew=t < le)
    dinner(c, 1480)
    plate(c, 420, 1470, 190, n=0)
    barry(c, 180, 1900, 760, eyes="wide", mouth="o", armL=10, armR=10)
    paper_hat(c, 180, 1900, 760, bulge=4)
    if t > lo: plate_sign(c, "PLATE: SUSPICIOUSLY EMPTY", 540, 1780, 58, **SIGN)
    elif t > fd: plate_sign(c, "FRONT DOOR: GONE", 540, 1780, 72, **SIGN)

def s15_dyn(c, t, T, st):
    dining(c, .95, win=False)
    s1 = at("15", "SNIFFED", 0) - .2; s2 = at("15", "SNIFFED", 1) - .2; dr = at("15", "DRANK") - .2
    dinner(c, 1480)
    barry(c, 220, 1900, 900, eyes="wide", mouth="o", armL=10, armR=10)
    if t < s2:
        gx, gy = 760, 520; tag = "SNIFF"
        paper_hat(c, 220, 1900, 900, bulge=4)
        if t > s1: sniff(c, 560, 640, 160, t)
    elif t < dr:
        paper_hat(c, 220, 1900, 900, bulge=4)
        gx, gy = 700, 1020; tag = "SNIFF SNIFF"
        sock(c, 470, 1580, 220, t, drip=False, colr=(196, 60, 60), ang=-.6)
        sniff(c, 520, 1300, 160, t)
    else:
        paper_hat(c, 220, 1900, 900, bulge=4)
        gx, gy = 760, 980; tag = "SLURP"
        gravy_boat(c, 560, 1300, 200, empty=True)
    if t > s1:
        goat_head(c, gx, gy, 560, t, eyes="narrow", brows="stern", mouth="o" if tag == "SLURP" else "line", look=(-.8, .6), chew=tag == "SLURP")
        plate_sign(c, tag, 540, 1780, 80, **SIGN)

def s16_dyn(c, t, T, st):
    dining(c, 1.0, win=False)
    on = at("16", "SPROUT") - .2; fa = at("16", "FACE") - .2; ex = at("16", "EXACTLY") - .3
    yuck = t > fa
    goat_head(c, 720, 760, 640, t, eyes="squeeze" if yuck else "open", mouth="yuck" if yuck else ("open" if t < on + .4 else "line"), look=(-.5, .5), chew=on < t < fa)
    if on - .5 < t < on + .1:
        sprout(c, 720, 760 + .38 * 640, 40)
    dinner(c, 1480)
    barry(c, 220, 1900, 900, eyes="closed" if t > ex else "wide", mouth="tight" if t > ex else "o")
    paper_hat(c, 220, 1900, 900)
    if t > ex:   # Barry pulls the same face
        u = 900 / 2.85; headT = 1900 - 2.85 * u; my = headT + .31 * u + .15 * u
        c.rectangle(220 - .15 * u, my - .06 * u, .3 * u, .12 * u); c.set_source_rgb(*col((214, 172, 132))); c.fill()
        c.new_path(); c.move_to(220 - .1 * u, my)
        for k in range(1, 7): c.line_to(220 - .1 * u + k * .2 * u / 6, my + (.025 if k % 2 else -.025) * u)
        c.set_source_rgb(.09, .07, .07); c.set_line_width(.026 * u); c.stroke()
        ell(c, 222, my + .06 * u, .04 * u, .045 * u); c.set_source_rgb(*col((230, 110, 120))); c.fill()
        plate_sign(c, "EXACTLY THE SAME FACE", 540, 1780, 64, **SIGN)

def s17_dyn(c, t, T, st):
    dining(c, 1.0, win=False)
    th = at("17", "THREE") - .3; ne = at("17", "NEVER") - .3
    goat(c, 600, 1900, 420, t, eyes="happy" if t < th else "open", mouth="smile" if t < ne else "line", brows="worried", look=(-.3, .4))
    barry(c, 170, 1900, 700, eyes="wide", mouth="o", armL=10, armR=10)
    paper_hat(c, 170, 1900, 700)
    if t > th: plate_sign(c, "HATING SPROUTS: 300 YEARS", 540, 330, 62, **SIGN)
    if t > ne: bubble(c, 540, 1200, "don't tell anyone.", 52, tail=(1, -1))

def s18_dyn(c, t, T, st):
    lounge(c, 1.15)
    xmas_tree(c, 950, 1500, 520, t, lights=True)
    em = at("18", "EMPTY") - .3; ro = at("18", "ROUND") - .3
    goat_head(c, 690, 780, 560, t, eyes="happy", mouth="smile", hat=(220, 70, 70))
    dinner(c, 1480)
    barry(c, 260, 1900 - 6 * abs(math.sin(t * 3)), 900, eyes="happy", mouth="grin", armL=20, armR=20)
    paper_hat(c, 260, 1900 - 6 * abs(math.sin(t * 3)), 900)
    plate(c, 300, 1470, 170, n=0)
    plate(c, 640, 1470, 190, n=0)
    if t > em - 1.2:
        round_captain(c, 760, 1430, 2.2, facing=-1, fat=1.25 + (.7 * ease(clamp01((t - ro) / .8)) if t > ro else 0), eye="narrow")
    if t > ro: plate_sign(c, "VERY, VERY ROUND", 540, 1780, 76, **SIGN)
    elif t > em: plate_sign(c, "PLATES: ALWAYS EMPTY", 540, 1780, 66, **SIGN)

S = {
 "r20_01": lambda: scene(s01_bg, s01_dyn, z=(1.0, 1.04, 540, 1000), rain=0.6, fog=0.2),
 "r20_02": lambda: scene(s02_bg, s02_dyn, z=(1.0, 1.03, 540, 1200), rain=0.4, fog=0.1),
 "r20_03": lambda: scene(lambda c: None, s03_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r20_04": lambda: scene(lambda c: None, s04_dyn, z=(1.0, 1.03, 540, 1200), rain=0.2, fog=0),
 "r20_05": lambda: scene(s05_bg, s05_dyn, z=(1.0, 1.04, 540, 1000), rain=0.2, fog=0),
 "r20_06": lambda: scene(s06_bg, s06_dyn, z=(1.0, 1.04, 540, 1000), rain=0.3, fog=0),
 "r20_07": lambda: scene(s07_bg, s07_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r20_08": lambda: scene(s08_bg, s08_dyn, z=(1.0, 1.04, 540, 1200), rain=0, fog=0),
 "r20_09": lambda: scene(s09_bg, s09_dyn, z=(1.0, 1.04, 540, 1100), rain=0.2, fog=0),
 "r20_10": lambda: scene(lambda c: None, s10_dyn, z=(1.0, 1.05, 540, 1000), rain=0, fog=0),
 "r20_11": lambda: scene(lambda c: None, s11_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r20_12": lambda: scene(lambda c: None, s12_dyn, z=(1.0, 1.04, 540, 1100), rain=0, fog=0),
 "r20_13": lambda: scene(lambda c: None, s13_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r20_14": lambda: scene(lambda c: None, s14_dyn, z=(1.0, 1.03, 540, 1100), rain=0, fog=0),
 "r20_15": lambda: scene(lambda c: None, s15_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r20_16": lambda: scene(lambda c: None, s16_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r20_17": lambda: scene(lambda c: None, s17_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r20_18": lambda: scene(lambda c: None, s18_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r20_19": lambda: endcard("RULE #20", ["NEVER LEAVE", "YOUR SPROUTS"]),
}
LAST = CAPS.pop("r20_19")
SOUND = {"rain_default": 0.0, "waves_default": 0.0, "drone": 0.2, "rain": {"r20_01": 0.3, "r20_02": 0.2, "r20_04": 0.2, "r20_05": 0.2, "r20_06": 0.2, "r20_09": 0.2, "r20_19": 0.5}, "waves": {"r20_09": 0.4},
         "hits": [("r20_02", at("02", "CHURCH"), 60, .5, 2, "thud"),
                  ("r20_03", at("03", "PLATE", 1), 300, .25, 3, "boing"), ("r20_03", at("03", "TABLE"), 60, .45, 2, "thud"),
                  ("r20_04", at("04", "HOUSE"), 0, .3, 0, "whoosh"), ("r20_04", at("04", "DOOR"), 220, .25, 3, "boing"),
                  ("r20_05", at("05", "CLOCK"), 1318, .16, 2, "bell"), ("r20_05", at("05", "LATE"), 300, .25, 3, "boing"),
                  ("r20_06", at("06", "SECOND"), 1318, .16, 2, "bell"),
                  ("r20_07", at("07", "DOWN"), 988, .18, 3, "bell"),
                  ("r20_08", at("08", "NINETY"), 220, .25, 3, "boing"),
                  ("r20_09", at("09", "JANUARY"), 300, .25, 3, "boing"),
                  ("r20_11", at("11", "FIFTY"), 220, .25, 3, "boing"),
                  ("r20_12", at("12", "HAT"), 988, .18, 2, "bell"), ("r20_12", at("12", "SOCKS"), 1318, .16, 2, "bell"), ("r20_12", at("12", "GRAVY"), 988, .18, 2, "bell"),
                  ("r20_13", at("13", "RATTLED"), 70, .4, 2.5, "thud"), ("r20_13", at("13", "EYE"), 40, .5, 2.5, "thud"),
                  ("r20_14", at("14", "DOOR"), 0, .35, 0, "whoosh"),
                  ("r20_15", at("15", "DRANK"), 220, .25, 3, "boing"),
                  ("r20_16", at("16", "FACE"), 300, .25, 3, "boing"),
                  ("r20_17", at("17", "THREE"), 1318, .16, 2, "bell"),
                  ("r20_18", at("18", "ROUND"), 300, .25, 3, "boing"),
                  ("r20_19", 0.0, 40, .4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview":
        ids = [f"r20_{a}" for a in sys.argv[2].split(",")] if len(sys.argv) > 2 else None
        at_ = tuple(float(a) for a in sys.argv[3].split(",")) if len(sys.argv) > 3 else (0.3, 0.85)
        preview(S, DUR, ids=ids, name=f"sheet_{EPN}", caps=CAPS, at=at_)
    else: render_episode(EPN, S, DUR, "Port Solace - Rule 20 - The Sprouts.mp4", SOUND, caps=CAPS)
