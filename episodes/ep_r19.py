import sys, json; sys.path.insert(0, "/home/claude/ep")
import kit
from kit import *
from ep_r2 import hand_pos
from ep_r3 import DEREK, street
from ep_r4 import MAG
from ep_r5 import ferret_sit, town_hall
from ep_r6 import ron, STEVE, pub
from ep_r8 import stan, STAN
from ep_r14 import nan
import ep_r14 as _r14
kit.mix_audio = _r14._mix   # ep_r14 patches the mixer with its own foley; undo that
from ep_r16 import ell, plate_sign, xmas_tree, lounge, house_front, window, window_bars, night_house, present, tape_roll, tape_bits, fireplace
from ep_r17 import calendar
import caps as CAP

EPN = "r19"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
PAD = {"18": 1.8, "02": 0.6, "03": 0.6, "04": 0.7, "05": 0.7, "07": 0.6, "08": 0.7, "10": 0.6, "11": 0.7, "12": 0.8, "13": 0.8, "14": 0.8, "15": 0.9, "16": 0.8, "17": 1.0}
DUR = {f"{EPN}_{k:02d}": VO[f"{EPN}_{k:02d}"] + PAD.get(f"{k:02d}", 0.35) for k in range(1, 19)}
RED = {"illegal", "badly", "doreen", "spider", "bandstand", "eight", "high", "chimney", "whole", "bow", "carrier", "february", "perfect", "square", "deciding", "biscuits", "eightythree", "grandad", "newspaper", "tape", "price", "bike", "tap", "first", "unrolled", "thirty", "perfectly", "nan", "best", "christmas", "web"}
CAPS = CAP.build(EPN, "scripts_r19.json", RED)
def at(k, word, n=0):
    """when the nth use of a word is spoken in line k"""
    return [w[1] for w in CAPS[f"r19_{k}"] if w[0].strip(".,?!") == word.upper()][n]

TAU = 2 * math.pi
PLUM = (122, 78, 132)
PLUM_D = (84, 52, 96)
GOLD = (240, 196, 80)
RIB = (204, 40, 44)
NEWS = (214, 210, 198)
ME = dict(coat=(60, 112, 128), hood=False, hair=(60, 40, 30))
SIGN = dict(bg=(246, 236, 210), fg=(196, 38, 34))

def mix(a, b, p): return tuple(int(a[i] + (b[i] - a[i]) * p) for i in range(3))
def me(c, x, foot, h, **kw): figure(c, x, foot, h, **ME, **kw)

# ---------------- Doreen, the spider the size of the bandstand ----------------
def spider(c, x, base, s, t=0.0, eyes="open", mouth="smile", look=(0, 0), light=1.0, hang=False, tape=0, glasses=True, wave=0.0, pearls=False, brows=None):
    """Doreen. s = body radius. Standing: feet on base. hang=True: hanging from a thread, base = bottom of her body."""
    by = base - (s if hang else 1.45 * s)
    bc = col_scale(PLUM, 1.0)
    # thread
    if hang:
        c.new_path(); c.move_to(x, 0); c.line_to(x, by - 1.6 * s); c.set_source_rgba(.95, .95, .95, .8); c.set_line_width(5); c.stroke()
    # legs
    legc = col(PLUM_D, light)
    feet = []
    for sg in (-1, 1):
        for i in range(4):
            a = math.radians(-35 + i * 25)
            sx, sy = x + sg * .8 * s * math.cos(a), by + .8 * s * math.sin(a)
            wig = .06 * s * math.sin(t * 3 + i * 1.3 + sg)
            if hang:   # legs dangling, curled a little
                kx, ky = sx + sg * (.75 + .1 * i) * s, sy + (.2 + .25 * i) * s + wig
                fx, fy = kx + sg * .15 * s, ky + (.9 - .1 * i) * s
            else:
                kx, ky = sx + sg * (.7 + .25 * i) * s, by - (.9 - .25 * i) * s + wig
                fx, fy = kx + sg * (.25 + .1 * i) * s, base
                if wave and sg == 1 and i == 0:   # one front leg waving
                    fx, fy = kx + .5 * s, ky - .8 * s * wave + .1 * s * math.sin(t * 6)
            c.new_path(); c.move_to(sx, sy); c.line_to(kx, ky); c.line_to(fx, fy)
            c.set_source_rgb(*legc); c.set_line_width(.16 * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
            c.new_path(); c.move_to(sx, sy); c.line_to(kx, ky); c.line_to(fx, fy)
            c.set_source_rgba(1, 1, 1, .08); c.set_line_width(.06 * s); c.stroke()
            ell(c, kx, ky, .1 * s, .1 * s); c.set_source_rgb(*col(PLUM, light)); c.fill()
            feet.append((fx, fy, sg, i))
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    # abdomen behind
    ell(c, x, by - .55 * s, .85 * s, .7 * s); shaded(c, PLUM_D, x - .85 * s, x + .85 * s, light)
    # body / face
    ell(c, x, by, s, .92 * s); shaded(c, PLUM, x - s, x + s, light)
    # fuzz
    for k in range(18):
        a = k / 18 * TAU
        ex, ey = x + 1.0 * s * math.cos(a), by + .92 * s * math.sin(a)
        c.new_path(); c.move_to(ex, ey); c.line_to(ex + .07 * s * math.cos(a), ey + .07 * s * math.sin(a)); c.set_source_rgb(*col(PLUM_D, light)); c.set_line_width(max(2, .025 * s)); c.stroke()
    # little top eyes
    for sg in (-1, 1):
        ell(c, x + sg * .22 * s, by - .62 * s, .08 * s, .08 * s); c.set_source_rgb(.06, .05, .06); c.fill()
        ell(c, x + sg * .22 * s + .02 * s, by - .64 * s, .025 * s, .025 * s); c.set_source_rgb(1, 1, 1); c.fill()
    # big eyes
    for sg in (-1, 1):
        ex, ey = x + sg * .36 * s, by - .18 * s
        er = .24 * s if eyes != "wide" else .28 * s
        if eyes in ("happy", "closed"):
            c.new_path(); c.set_source_rgb(.08, .06, .06); c.set_line_width(max(3, .05 * s))
            if eyes == "happy": c.arc(ex, ey + .05 * s, .15 * s, math.pi * 1.1, math.pi * 1.9)
            else: c.arc(ex, ey - .05 * s, .15 * s, .1 * math.pi, .9 * math.pi)
            c.stroke()
        else:
            ell(c, ex, ey, er, er * 1.08); c.set_source_rgb(*col((252, 250, 244), max(light, .8))); c.fill()
            pr = er * (.42 if eyes == "wide" else .55)
            px, py = ex + look[0] * er * .42, ey + look[1] * er * .42
            ell(c, px, py, pr, pr); c.set_source_rgb(.06, .05, .05); c.fill()
            ell(c, px + pr * .35, py - pr * .35, pr * .3, pr * .3); c.set_source_rgb(1, 1, 1); c.fill()
            if eyes == "narrow":
                c.rectangle(ex - er * 1.1, ey - er * 1.25, er * 2.2, er * .95); c.set_source_rgb(*col(PLUM, light)); c.fill()
        if brows == "up":
            c.new_path(); c.arc(ex, ey - .3 * s, .14 * s, 1.2 * math.pi, 1.8 * math.pi); c.set_source_rgb(.1, .06, .1); c.set_line_width(max(3, .04 * s)); c.stroke()
        elif brows == "stern":
            c.new_path(); c.move_to(ex - sg * .2 * s, ey - .34 * s); c.line_to(ex + sg * .14 * s, ey - .26 * s); c.set_source_rgb(.1, .06, .1); c.set_line_width(max(4, .05 * s)); c.stroke()
        if glasses:
            c.new_path(); c.move_to(ex - .3 * s, ey - .2 * s); c.line_to(ex + .3 * s, ey - .24 * s); c.curve_to(ex + .34 * s, ey + .1 * s, ex + .2 * s, ey + .28 * s, ex, ey + .27 * s); c.curve_to(ex - .22 * s, ey + .27 * s, ex - .32 * s, ey + .1 * s, ex - .3 * s, ey - .2 * s); c.close_path()
            c.set_source_rgb(*col(RIB, light)); c.set_line_width(max(4, .045 * s)); c.stroke()
    if glasses:
        c.new_path(); c.move_to(x - .07 * s, by - .22 * s); c.line_to(x + .07 * s, by - .22 * s); c.set_source_rgb(*col(RIB, light)); c.set_line_width(max(4, .04 * s)); c.stroke()
    # cheeks
    for sg in (-1, 1):
        ell(c, x + sg * .6 * s, by + .2 * s, .12 * s, .07 * s); c.set_source_rgba(.95, .5, .6, .45); c.fill()
    # mouth
    mx, my = x, by + .3 * s
    c.new_path(); c.set_source_rgb(.18, .06, .12); c.set_line_width(max(3, .04 * s))
    if mouth == "smile": c.arc(mx, my - .1 * s, .18 * s, .2 * math.pi, .8 * math.pi); c.stroke()
    elif mouth == "frown": c.arc(mx, my + .14 * s, .15 * s, 1.2 * math.pi, 1.8 * math.pi); c.stroke()
    elif mouth == "o": ell(c, mx, my, .07 * s, .09 * s); c.set_source_rgb(.3, .08, .14); c.fill()
    else: c.move_to(mx - .12 * s, my); c.line_to(mx + .12 * s, my); c.stroke()
    # pearls
    if pearls:
        for k in range(9):
            u = (k - 4) / 4
            px, py = x + u * .5 * s, by + .62 * s + .1 * s * (1 - u * u)
            ell(c, px, py, .055 * s, .055 * s); c.set_source_rgb(*col((248, 244, 236), light)); c.fill()
    # tape rolls on her feet
    for k, (fx, fy, sg, i) in enumerate(feet[:tape] if tape else []):
        tape_roll(c, fx, fy - .1 * s, .12 * s)
    return x, by, s, feet

def bandstand(c, x, base, w, light=1.0):
    h = .9 * w
    c.rectangle(x - w / 2, base - .12 * w, w, .12 * w); shaded(c, (200, 196, 186), x - w / 2, x + w / 2, light)
    for k in range(6):
        px = x - .44 * w + k * .176 * w
        c.rectangle(px - 8, base - h, 16, h - .12 * w); c.set_source_rgb(*col((40, 90, 70), light)); c.fill()
    c.rectangle(x - .45 * w, base - .3 * w, .9 * w, 10); c.set_source_rgb(*col((40, 90, 70), light)); c.fill()
    c.new_path(); c.move_to(x - .56 * w, base - h); c.curve_to(x - .3 * w, base - h - .25 * w, x - .1 * w, base - h - .45 * w, x, base - h - .5 * w)
    c.curve_to(x + .1 * w, base - h - .45 * w, x + .3 * w, base - h - .25 * w, x + .56 * w, base - h); c.close_path(); shaded(c, (60, 120, 96), x - .56 * w, x + .56 * w, light)
    c.rectangle(x - .58 * w, base - h - 6, 1.16 * w, 22); c.set_source_rgb(*col((236, 230, 214), light)); c.fill()
    c.rectangle(x - 5, base - h - .62 * w, 10, .14 * w); c.set_source_rgb(*col((40, 90, 70), light)); c.fill()

def bow(c, x, y, s, colr=RIB, light=1.0):
    for sg in (-1, 1):
        c.new_path(); c.move_to(x, y); c.curve_to(x + sg * 1.3 * s, y - 1.0 * s, x + sg * 1.4 * s, y + .6 * s, x, y); c.close_path(); shaded(c, colr, x - 1.4 * s, x + 1.4 * s, light)
        c.new_path(); c.move_to(x, y); c.line_to(x + sg * .6 * s, y + 1.0 * s); c.line_to(x + sg * .3 * s, y + 1.05 * s); c.close_path(); c.set_source_rgb(*col(col_scale(colr, .8), light)); c.fill()
    ell(c, x, y, .28 * s, .25 * s); shaded(c, colr, x - .3 * s, x + .3 * s, light * 1.1)

def paper_fill(c, x0, y0, x1, y1, colr, light=1.0, stripes=(250, 244, 230)):
    """fill the current clip with wrapping paper"""
    c.rectangle(x0, y0, x1 - x0, y1 - y0); shaded(c, colr, x0, x1, light, edge=False)
    for k in range(int((x1 - x0 + y1 - y0) / 80) + 2):
        xx = x0 - (y1 - y0) + k * 80
        c.new_path(); c.move_to(xx, y1); c.line_to(xx + (y1 - y0), y0); c.set_source_rgba(stripes[0] / 255, stripes[1] / 255, stripes[2] / 255, .35); c.set_line_width(16); c.stroke()

def wrapped_house(c, x, base, w, light=1.0, colr=GOLD):
    c.save()
    c.new_path(); c.rectangle(x - w / 2, base - .8 * w, w, .8 * w)
    c.move_to(x - w / 2 - 40, base - .8 * w); c.line_to(x, base - 1.25 * w); c.line_to(x + w / 2 + 40, base - .8 * w); c.close_path()
    c.rectangle(x + .2 * w, base - 1.25 * w, .12 * w, .3 * w)
    c.clip()
    paper_fill(c, x - w, base - 1.3 * w, x + w, base, colr, light)
    c.rectangle(x - .05 * w, base - 1.3 * w, .1 * w, 1.3 * w); shaded(c, RIB, x - .05 * w, x + .05 * w, light)
    c.rectangle(x - w, base - .45 * w, 2 * w, .1 * w); shaded(c, RIB, x - w, x + w, light)
    c.restore()
    bow(c, x, base - 1.25 * w, .22 * w, light=light)

def news_tex(c, x0, y0, x1, y1, light=1.0, seed=3):
    """newspaper: grey with headline blocks and column lines, inside the current clip"""
    c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source_rgb(*col(NEWS, light)); c.fill()
    rng = np.random.default_rng(seed)
    yy = y0 + 20
    while yy < y1:
        if rng.uniform() < .2:
            c.rectangle(x0 + 20, yy, (x1 - x0) * rng.uniform(.3, .7), 26); c.set_source_rgba(.15, .15, .15, .7); c.fill(); yy += 44
        else:
            xx = x0 + 10
            while xx < x1:
                ww = rng.uniform(60, 140); c.rectangle(xx, yy, ww, 7); c.set_source_rgba(.3, .3, .3, .45); c.fill(); xx += ww + 30
            yy += 18

def parcel(c, x, y, w, h, light=1.0, seed=2, price=True, tape=True, tag=None):
    """a lumpy newspaper parcel sitting on y"""
    c.save(); c.new_path()
    c.move_to(x - w / 2, y); c.curve_to(x - w * .55, y - h * .4, x - w * .45, y - h * .9, x - w * .3, y - h)
    c.curve_to(x - w * .1, y - h * 1.08, x + w * .2, y - h * .92, x + w * .4, y - h * 1.02); c.curve_to(x + w * .55, y - h * .7, x + w * .48, y - h * .3, x + w / 2, y); c.close_path()
    c.clip(); news_tex(c, x - w, y - 1.2 * h, x + w, y, light, seed)
    c.restore()
    if tape: tape_bits(c, x, y, w * .8, h * .9, n=10, seed=seed)
    if price:
        rrect(c, x - w * .15, y - h * .55, w * .3, h * .2, 6); c.set_source_rgb(*col((250, 230, 90), light)); c.fill()
        text_center(c, "£3.99", x, y - h * .41, h * .13, (180, 30, 30))
    if tag:
        rrect(c, x + w * .1, y - h * .95, w * .34, h * .18, 6); c.set_source_rgb(*col((246, 240, 224), light)); c.fill()
        text_center(c, tag, x + w * .27, y - h * .82, h * .1, (60, 40, 30))

def bike_shape(c, x, base, w, light=1.0, wrapped=True, tag=True):
    """Nan's bike, wrapped in newspaper. Still very obviously a bike."""
    r = .22 * w
    wx = (x - .3 * w, x + .3 * w); wy = base - r
    lw = .07 * w
    def path():
        c.new_path()
        for xx in wx: c.arc(xx, wy, r, 0, TAU); c.new_sub_path()
    fr = (220, 60, 60) if not wrapped else NEWS
    # wheels as fat newspaper rings
    for xx in wx:
        c.new_path(); c.arc(xx, wy, r, 0, TAU); c.set_source_rgb(*col((60, 60, 60) if not wrapped else NEWS, light)); c.set_line_width(lw * 1.4); c.stroke()
        c.new_path(); c.arc(xx, wy, r, 0, TAU); c.set_source_rgba(.3, .3, .3, .4); c.set_line_width(4); c.stroke()
    # frame
    seat = (x - .12 * w, base - .62 * w); bars = (x + .2 * w, base - .7 * w); pedal = (x - .02 * w, wy)
    pts = [(wx[0], wy), pedal, (x + .17 * w, base - .52 * w), seat, (wx[0], wy)]
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.move_to(x + .17 * w, base - .52 * w); c.line_to(wx[1], wy); c.move_to(x + .17 * w, base - .52 * w); c.line_to(*bars)
    c.set_source_rgb(*col(fr, light)); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.new_path(); c.move_to(bars[0] - .08 * w, bars[1]); c.line_to(bars[0] + .1 * w, bars[1] - .02 * w); c.set_line_width(lw * 1.2); c.stroke()
    ell(c, seat[0], seat[1] - .02 * w, .09 * w, .035 * w); c.set_source_rgb(*col(fr, light)); c.fill()
    # basket
    c.rectangle(bars[0] + .02 * w, bars[1] - .02 * w, .14 * w, .12 * w); c.set_source_rgb(*col(fr, light * .95)); c.fill()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    if wrapped:
        # print lines and tape
        rng = np.random.default_rng(7)
        for _ in range(26):
            px, py = rng.uniform(x - .5 * w, x + .5 * w), rng.uniform(base - .75 * w, base)
            c.rectangle(px, py, rng.uniform(15, 40), 4); c.set_source_rgba(.25, .25, .25, .35); c.fill()
        tape_bits(c, x, base - .1 * w, w * .8, .6 * w, n=12, seed=11)
    if tag:
        c.new_path(); c.move_to(bars[0] + .12 * w, bars[1] + .1 * w); c.line_to(bars[0] + .18 * w, bars[1] + .25 * w); c.set_source_rgb(.3, .2, .1); c.set_line_width(3); c.stroke()
        rrect(c, bars[0] - .02 * w, bars[1] + .25 * w, .4 * w, .13 * w, 6); c.set_source_rgb(*col((246, 240, 224), light)); c.fill()
        text_center(c, "NOT A BIKE", bars[0] + .18 * w, bars[1] + .35 * w, .075 * w, (180, 30, 30))

def gift_stan(c, x, foot, h, t=0.0, tag=False, eyes="happy", mouth="grin"):
    """Grandad, perfectly wrapped in gold paper, head poking out"""
    u = h / 2.85
    top = foot - 2.2 * u
    c.save(); c.new_path(); rrect(c, x - .62 * u, top, 1.24 * u, 2.2 * u, .12 * u); c.clip()
    paper_fill(c, x - .7 * u, top, x + .7 * u, foot, GOLD)
    c.rectangle(x - .1 * u, top, .2 * u, 2.2 * u); shaded(c, RIB, x - .1 * u, x + .1 * u)
    c.rectangle(x - .7 * u, top + .9 * u, 1.4 * u, .2 * u); shaded(c, RIB, x - .7 * u, x + .7 * u)
    c.restore()
    # head poking out of the top
    hb = top + .05 * u
    rrect(c, x - .34 * u, hb - .62 * u, .68 * u, .62 * u, .12 * u); shaded(c, (214, 172, 132), x - .34 * u, x + .34 * u)
    # cap and hair
    c.rectangle(x - .36 * u, hb - .68 * u, .72 * u, .16 * u); shaded(c, STAN["cap"], x - .36 * u, x + .36 * u)
    c.rectangle(x - .1 * u, hb - .56 * u, .54 * u, .06 * u); shaded(c, STAN["cap"], x, x + .44 * u)
    for sg in (-1, 1):
        ell(c, x + sg * .32 * u, hb - .38 * u, .06 * u, .1 * u); c.set_source_rgb(*col(STAN["hair"])); c.fill()
        ex, ey = x + sg * .14 * u, hb - .38 * u
        if eyes == "happy":
            c.new_path(); c.arc(ex, ey + .02 * u, .05 * u, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(.1, .08, .06); c.set_line_width(max(3, .025 * u)); c.stroke()
        else:
            ell(c, ex, ey, .045 * u, .05 * u); c.set_source_rgb(.1, .08, .06); c.fill()
    c.new_path(); c.arc(x, hb - .2 * u, .12 * u, .15 * math.pi, .85 * math.pi); c.set_source_rgb(.25, .1, .08); c.set_line_width(max(3, .03 * u)); c.stroke()
    c.rectangle(x - .05 * u, hb - .13 * u, .04 * u, .03 * u); c.set_source_rgb(1, 1, 1); c.fill()
    bow(c, x, top + .02 * u, .32 * u)
    if tag:
        c.new_path(); c.move_to(x + .5 * u, top + 1.1 * u); c.line_to(x + .75 * u, top + 1.35 * u); c.set_source_rgb(.3, .2, .1); c.set_line_width(3); c.stroke()
        rrect(c, x + .58 * u, top + 1.3 * u, .62 * u, .3 * u, 8); c.set_source_rgb(*col((246, 240, 224))); c.fill()
        text_center(c, "TO NAN", x + .89 * u, top + 1.52 * u, .17 * u, (180, 30, 30))

def web(c, x, y, r, light=1.0, a=.55):
    c.set_source_rgba(.95, .95, 1, a * light); c.set_line_width(4)
    n = 12
    for k in range(n):
        ang = k / n * TAU
        c.new_path(); c.move_to(x, y); c.line_to(x + r * math.cos(ang), y + r * math.sin(ang)); c.stroke()
    for ring in range(1, 7):
        rr = r * ring / 7
        c.new_path()
        for k in range(n + 1):
            ang = k / n * TAU
            px, py = x + rr * math.cos(ang), y + rr * math.sin(ang)
            if k == 0: c.move_to(px, py)
            else: c.line_to(px, py)
        c.stroke()

def gift_bag(c, x, y, w, h, light=1.0):
    c.new_path(); c.move_to(x - w / 2, y); c.line_to(x - w * .45, y - h); c.line_to(x + w * .45, y - h); c.line_to(x + w / 2, y); c.close_path(); shaded(c, (60, 140, 110), x - w / 2, x + w / 2, light)
    for sg in (-1, 1):
        c.new_path(); c.arc(x + sg * .2 * w, y - h, .1 * w, math.pi, 0); c.set_source_rgb(*col(RIB, light)); c.set_line_width(8); c.stroke()
    for k in range(3):
        c.new_path(); c.move_to(x - .2 * w + k * .2 * w, y - h); c.line_to(x - .25 * w + k * .22 * w, y - h - .3 * h); c.line_to(x - .1 * w + k * .2 * w, y - h); c.close_path(); c.set_source_rgb(*col((250, 240, 244), light)); c.fill()
    ell(c, x, y - .5 * h, .14 * w, .14 * w); c.set_source_rgb(*col(GOLD, light)); c.fill()

def biscuit_tin(c, x, y, w, light=1.0, dust=True):
    h = .45 * w
    ell(c, x, y, w / 2, .12 * w); c.set_source_rgb(*col((120, 30, 40), light)); c.fill()
    c.rectangle(x - w / 2, y - h, w, h); shaded(c, (170, 40, 52), x - w / 2, x + w / 2, light)
    ell(c, x, y - h, w / 2, .12 * w); shaded(c, (196, 60, 66), x - w / 2, x + w / 2, light)
    ell(c, x, y - h, w * .3, .07 * w); c.set_source_rgb(*col(GOLD, light)); c.fill()
    c.rectangle(x - w / 2, y - .6 * h, w, .14 * h); c.set_source_rgb(*col(GOLD, light)); c.fill()
    if dust:
        ell(c, x, y - h, w * .48, .11 * w); c.set_source_rgba(.85, .82, .75, .55); c.fill()
        rng = np.random.default_rng(3)
        for _ in range(8):
            c.new_path(); px = rng.uniform(x - w / 2, x + w / 2); c.move_to(px, y - h + .05 * w); c.line_to(px + rng.uniform(-60, 60), y - h - rng.uniform(40, 110)); c.set_source_rgba(.9, .9, .9, .5); c.set_line_width(2); c.stroke()

def square_box(c, x, y, s, light=1.0):
    c.rectangle(x - s / 2, y - s, s, s); shaded(c, (190, 150, 100), x - s / 2, x + s / 2, light)
    c.new_path(); c.move_to(x - s / 2, y - s); c.line_to(x - s / 2 + .2 * s, y - 1.18 * s); c.line_to(x + s / 2 + .2 * s, y - 1.18 * s); c.line_to(x + s / 2, y - s); c.close_path(); shaded(c, (214, 176, 126), x - s / 2, x + s / 2, light)
    c.new_path(); c.move_to(x + s / 2, y); c.line_to(x + s / 2 + .2 * s, y - .18 * s); c.line_to(x + s / 2 + .2 * s, y - 1.18 * s); c.line_to(x + s / 2, y - s); c.close_path(); c.set_source_rgb(*col((150, 114, 74), light)); c.fill()
    c.rectangle(x - s * .06, y - s, s * .12, s); c.set_source_rgba(.9, .9, .85, .6); c.fill()

def roof_scene(c, light=1.0):
    night_house(c, light)
    house_front(c, 540, 1760, 700, light=light, glow=.8)

def tap_text(c, x, y, size, a=1.0):
    c.select_font_face("Anton"); c.set_font_size(size)
    xb, yb, tw, th, xa, ya = c.text_extents("TAP")
    c.move_to(x - tw / 2 - xb, y); c.text_path("TAP")
    c.set_source_rgba(.04, .04, .05, a); c.set_line_width(10); c.stroke_preserve(); c.set_source_rgba(1, 1, 1, a); c.fill()
    c.new_path()

def table(c, y=1480, light=1.0):
    c.rectangle(40, y, W - 80, 50); shaded(c, (150, 110, 70), 40, W - 40, light)
    c.rectangle(80, y + 50, 40, 380); c.set_source_rgb(*col((120, 86, 54), light)); c.fill()
    c.rectangle(W - 120, y + 50, 40, 380); c.set_source_rgb(*col((120, 86, 54), light)); c.fill()

def swirl(c, x, y, r, t, n=7):
    for k in range(n):
        a0 = t * 7 + k * TAU / n
        c.new_path(); c.arc(x, y, r * (.4 + .08 * k), a0, a0 + 1.6); c.set_source_rgba(1, .9, .5, .7); c.set_line_width(14); c.stroke()

# ---------------- scenes ----------------
def s01_bg(c):
    street(c)
    board(c, 90, 230, 900, 880, [("PORT SOLACE - RULE #19", 90, 54, (120, 34, 30)), ("WRAPPING A PRESENT", 230, 100, (25, 25, 28)), ("BADLY", 380, 120, (25, 25, 28)), ("IS ILLEGAL", 560, 140, (196, 38, 34)), ("(CORNERS WILL BE CHECKED)", 710, 50, (90, 80, 70))], post=False, light=1.0)
    c.set_source_rgb(.2, .15, .1); c.set_line_width(8)
    for x in (200, 880): c.move_to(x, 230); c.line_to(x, 0)
    c.stroke()
def s01_dyn(c, t, T, st):
    me(c, 330, 1900, 600, eyes="open" if (t % 2.2) > .12 else "closed", mouth="line", armR=40)
    hx, hy = hand_pos(330, 1900, 600, 40, 1)
    parcel(c, hx + 120, hy + 90, 230, 170, price=False, seed=5)

def s02_bg(c): street(c)
def s02_dyn(c, t, T, st):
    bandstand(c, 250, 1880, 380)
    do = at("02", "DOREEN", 1) - .3
    p = ease(min(1, max(0, (t - do) / 1.4)))
    spider(c, 1500 - 820 * p, 1880, 230, t, eyes="open", mouth="line", look=(-.3, .2))
    if t > at("02", "BANDSTAND") - .2:
        plate_sign(c, "ACTUAL SIZE: BANDSTAND", 540, 330, 70, **SIGN)

def s03_dyn(c, t, T, st):
    lounge(c, .95)
    e1 = at("03", "EIGHT", 0) - .2; e2 = at("03", "EIGHT", 1) - .2; hi = at("03", "HIGH") - .3
    ntape = 0 if t < e2 else 8
    spider(c, 540, 1900, 240, t, eyes="narrow" if t > hi else "open", mouth="line", brows="stern" if t > hi else None, tape=ntape)
    if e1 < t < e2: plate_sign(c, "LEGS: 8", 540, 330, 80, **SIGN)
    elif e2 < t < hi: plate_sign(c, "TAPE: 8 ROLLS", 540, 330, 80, **SIGN)
    elif t > hi: plate_sign(c, "STANDARDS: VERY HIGH", 540, 330, 70, **SIGN)

def s04_dyn(c, t, T, st):
    night_house(c, .9)
    ch = at("04", "CHIMNEY") - .3; wh = at("04", "WHOLE") - .3; bo = at("04", "BOW") - .3
    if t < wh:
        house_front(c, 540, 1760, 600, glow=.8)
        if t < ch: parcel(c, 300, 1880, 220, 150, seed=9)
        else:
            p = ease(min(1, (t - ch) / 1.0))
            # legs coming over the roof to the chimney
            spider(c, 690, 1760 - 1.25 * 600 - 200 + 160 * p, 160, t, eyes="narrow", mouth="line", hang=True, glasses=True)
    else:
        p = ease(min(1, (t - wh) / .5))
        house_front(c, 540, 1760, 600, glow=.8)
        c.save(); c.rectangle(0, 0, W, 1900 * p + 1); c.clip(); wrapped_house(c, 540, 1760, 600); c.restore()
        if t < bo: c.rectangle(0, 0, 0, 0)
        if t > bo: plate_sign(c, "WRAPPED. WITH BOW.", 540, 330, 76, **SIGN)

def s05_bg(c): town_hall(c)
def s05_dyn(c, t, T, st):
    ca = at("05", "CARRIER") - .3; gw = at("05", "GIFTWRAPPED") - .3 if any(w[0].strip(".,") == "GIFTWRAPPED" for w in CAPS["r19_05"]) else at("05", "GIFT-WRAPPED") - .3
    if t < gw:
        ferret_sit(c, 380, 1890, 360, blink=False, chain_=True)
        if t > ca:   # a carrier bag with a lump in it
            c.new_path(); c.move_to(620, 1880); c.curve_to(560, 1700, 600, 1600, 660, 1560); c.line_to(860, 1560); c.curve_to(920, 1600, 960, 1700, 900, 1880); c.close_path(); c.set_source_rgba(.95, .95, .96, .85); c.fill()
            for sg in (-1, 1):
                c.new_path(); c.arc(760 + sg * 60, 1560, 40, math.pi, 0); c.set_source_rgba(.9, .9, .92, .9); c.set_line_width(14); c.stroke()
            plate_sign(c, "CARRIER BAG", 760, 1440, 56, **SIGN)
    else:
        u = 360
        c.save(); c.new_path(); rrect(c, 180, 1890 - 1.3 * u, 400, 1.3 * u, 30); c.clip()
        paper_fill(c, 180, 1890 - 1.3 * u, 580, 1890, GOLD)
        c.rectangle(360, 1890 - 1.3 * u, 40, 1.3 * u); shaded(c, RIB, 360, 400)
        c.restore()
        bow(c, 380, 1890 - 1.3 * u, 70)
        for sg in (-1, 1):   # ferret eyes peeking through a gap
            ell(c, 380 + sg * 40, 1890 - .9 * u, 16, 10); c.set_source_rgb(.1, .08, .06); c.fill()
        calendar(c, 800, 1340, "FEB", 28, 240)
        plate_sign(c, "MAYOR (WRAPPED)", 380, 1120, 56, **SIGN)

def s06_bg(c): street(c)
def s06_dyn(c, t, T, st):
    pe = at("06", "PERFECT") - .3
    figure(c, 300, 1900, 1000, **DEREK, eyes="narrow", mouth="tight", armR=55, armL=12)
    hx, hy = hand_pos(300, 1900, 1000, 55, 1)
    square_box(c, hx + 110, hy + 140, 240)
    if t > pe:
        plate_sign(c, "PERFECTLY SQUARE", 540, 330, 80, **SIGN)

def s07_dyn(c, t, T, st):
    lounge(c, .9)
    window(c, 420, 220, 560, 640, sky_=(20, 26, 44))
    de = at("07", "DECIDING") - .5
    if t > at("07", "COUNT") - .5:   # Doreen's huge eye at the window
        c.save(); c.rectangle(420, 220, 560, 640); c.clip()
        spider(c, 700, 1480 + 500 * (1 - min(1, (t - at("07", "COUNT") + .5) / .6)), 520, t, eyes="narrow", mouth="line", look=(-.5, .4), brows="stern")
        c.restore()
    window_bars(c, 420, 220, 560, 640)
    figure(c, 320, 1900, 900, **MAG, eyes="happy", mouth="smile", armR=40)
    hx, hy = hand_pos(320, 1900, 900, 40, 1)
    gift_bag(c, hx + 110, hy + 220, 220, 240)
    if t > de: plate_sign(c, "STILL DECIDING", 700, 1000, 64, **SIGN)

def s08_bg(c): pub(c)
def s08_dyn(c, t, T, st):
    c.rectangle(240, 1560, 600, 40); shaded(c, (150, 110, 70), 240, 840)
    sl = at("08", "GIVE") - .2
    ph = math.sin(max(0, t - sl) * 2.0) if t > sl else 0
    biscuit_tin(c, 540 + 200 * ph, 1560, 220)
    ron(c, 150, 1900, 780, eyes="narrow", armR=60)
    figure(c, 930, 1900, 780, **STEVE, eyes="narrow", mouth="tight", armL=60)
    if t > at("08", "EIGHTYTHREE") - .4:
        plate_sign(c, "UNOPENED SINCE 1983", 540, 300, 70, **SIGN)

def s09_dyn(c, t, T, st):
    lounge(c, 1.1)
    xmas_tree(c, 880, 1500, 600, t, lights=True)
    me(c, 280, 1900, 900, eyes="narrow", mouth="tight", armR=10)
    gr = at("09", "GRANDAD") - .3
    if t > gr:
        p = ease(min(1, (t - gr) / .5))
        stan(c, 1250 - 470 * p, 1900, 820, eyes="happy", mouth="grin", armL=40, armR=40)

def s10_dyn(c, t, T, st):
    lounge(c, 1.0)
    table(c, 1620)
    ne = at("10", "NEWSPAPER") - .3; ta = at("10", "TAPE") - .3; pr = at("10", "PRICE") - .3
    stan(c, 260, 1900, 900, eyes="happy", mouth="grin", armR=70)
    show_tape = t > ta
    parcel(c, 700, 1620, 420, 300, price=t > pr, tape=show_tape, seed=4) if t > ne else None
    if show_tape: tape_roll(c, 940, 1570, 50)
    if t > pr: plate_sign(c, "PRICE: STILL ON", 540, 330, 76, **SIGN)

def s11_dyn(c, t, T, st):
    lounge(c, 1.0)
    calendar(c, 840, 150, "DEC", 22, 220)
    bi = at("11", "BIKE", 0) - .3; tl = at("11", "TELL") - .3
    stan(c, 200, 1900, 820, eyes="happy", mouth="grin", armR=40)
    if t > bi: bike_shape(c, 640, 1820, 620, tag=t > tl)
    else: parcel(c, 640, 1820, 300, 200, price=False, seed=8)

def s12_dyn(c, t, T, st):
    roof_scene(c, .85)
    taps = [w[1] for w in CAPS["r19_12"] if w[0].strip(".,?!") == "TAP"]
    for k, tp in enumerate(taps):
        if t > tp - .1:
            lx = 360 + 180 * k
            c.new_path(); c.move_to(lx - 60, 0); c.line_to(lx + 40, 1760 - 1.25 * 700 + abs(lx - 540) * .64 - 10)
            c.set_source_rgb(*col(PLUM_D)); c.set_line_width(36); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    for k, tp in enumerate(taps):
        if t > tp - .1:
            a = max(0, 1 - (t - tp) / 1.6)
            tap_text(c, 250 + 290 * k, 640 - 50 * k, 110 + 30 * k, max(.35, a))

def s13_dyn(c, t, T, st):
    lounge(c, .95)
    fireplace(c, 540, 1500, 420)
    bike_shape(c, 760, 1860, 400, tag=True)
    le = at("13", "LEGS") - .3; lo = at("13", "LOOKED") - .3
    p = ease(min(1, t / max(.1, le + 1.2)))
    spider(c, 420, 300 + 700 * p, 240, t, eyes="open", mouth="line", hang=True, look=(.6, .7) if t > lo else (0, 0))

def s14_dyn(c, t, T, st):
    lounge(c, .95)
    l1 = at("14", "LOOKED", 0) - .2; l2 = at("14", "LOOKED", 1) - .2; un = at("14", "UNROLLED") - .3
    look = (0, 0)
    if t > l1: look = (-.1, .8)
    if t > l2: look = (-.8, .4)
    bike_shape(c, 540, 1880, 360, tag=True)
    stan(c, 170, 1900, 640, eyes="wide" if t > l2 else "happy", mouth="o" if t > l2 else "grin", armL=10, armR=10)
    x_, by, s, feet = spider(c, 720, 1250, 260, t, eyes="narrow" if t > l2 else "open", mouth="line", look=look, brows="stern" if t > l2 else None)
    if t > un:
        p = ease(min(1, (t - un) / 1.0))
        fx, fy = x_ - 320, by + 40
        tape_roll(c, fx, fy, 50)
        c.rectangle(fx - 600 * p, fy + 30, 600 * p, 34); c.set_source_rgba(.92, .94, .96, .85); c.fill()
        plate_sign(c, "UH OH", 540, 330, 90, **SIGN)

def s15_dyn(c, t, T, st):
    lounge(c, 1.05)
    pf = at("15", "PERFECTLY") - .5; na = at("15", "NAN") - .3
    if t < pf:
        swirl(c, 540, 1300, 500, t)
        spider(c, 540, 1500, 180, t * 3, eyes="narrow", mouth="line")
        plate_sign(c, "30 SECONDS LATER...", 540, 330, 76, **SIGN)
    else:
        gift_stan(c, 360, 1900, 1000, t, tag=t > na)
        spider(c, 900, 1000, 150, t, eyes="happy", mouth="smile", wave=1.0)
        if t > at("15", "GOLD") - .2: plate_sign(c, "PERFECT CORNERS", 540, 330, 76, **SIGN)

def s16_dyn(c, t, T, st):
    lounge(c, 1.1)
    xmas_tree(c, 760, 1520, 900, t, lights=True)
    gift_stan(c, 680, 1880, 620, t, tag=True)
    be = at("16", "BEST") - .3; ch = at("16", "CHRISTMAS") - .3
    nan(c, 220, 1900, 860, eyes="happy" if False else "open", mouth="smile", cheeks=.6, armR=40)
    if t > be: bubble(c, 330, 820, "best present ever.", 54, tail=(-1, 1))
    if t > ch: plate_sign(c, "DO NOT OPEN TILL THE 25TH", 540, 330, 60, **SIGN)

def s17_dyn(c, t, T, st):
    night_house(c, .9)
    web(c, 540, 860, 560)
    we = at("17", "WEB") - .4; ne = at("17", "NEWSPAPER") - .3
    p = ease(min(1, max(0, (t - we) / .8)))
    parcel(c, 540, 860 + 120 + 300 * (1 - p) if t > ne else 2400, 260, 200, price=True, seed=6)
    spider(c, 860, 1560, 190, t, eyes="happy", mouth="smile", wave=1.0)
    stan(c, 200, 1900, 500, eyes="happy", mouth="grin", armR=150 + 10 * math.sin(t * 5))
    if p > .5:
        for k in range(4):
            ph = (t * .5 + k / 4) % 1
            hx, hy = 760 + k * 60, 1150 - 400 * ph
            c.new_path(); c.move_to(hx, hy + 20); c.curve_to(hx - 40, hy - 10, hx - 20, hy - 40, hx, hy - 15); c.curve_to(hx + 20, hy - 40, hx + 40, hy - 10, hx, hy + 20); c.set_source_rgba(.95, .4, .55, 1 - ph); c.fill()

S = {
 "r19_01": lambda: scene(s01_bg, s01_dyn, z=(1.0, 1.04, 540, 1000), rain=0.6, fog=0.2),
 "r19_02": lambda: scene(s02_bg, s02_dyn, z=(1.0, 1.03, 540, 1200), rain=0.4, fog=0.1),
 "r19_03": lambda: scene(lambda c: None, s03_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r19_04": lambda: scene(lambda c: None, s04_dyn, z=(1.0, 1.03, 540, 1200), rain=0.2, fog=0),
 "r19_05": lambda: scene(s05_bg, s05_dyn, z=(1.0, 1.04, 540, 1000), rain=0.2, fog=0),
 "r19_06": lambda: scene(s06_bg, s06_dyn, z=(1.0, 1.04, 540, 1000), rain=0.3, fog=0),
 "r19_07": lambda: scene(lambda c: None, s07_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r19_08": lambda: scene(s08_bg, s08_dyn, z=(1.0, 1.04, 540, 1200), rain=0, fog=0),
 "r19_09": lambda: scene(lambda c: None, s09_dyn, z=(1.0, 1.05, 540, 1000), rain=0, fog=0),
 "r19_10": lambda: scene(lambda c: None, s10_dyn, z=(1.0, 1.04, 540, 1100), rain=0, fog=0),
 "r19_11": lambda: scene(lambda c: None, s11_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r19_12": lambda: scene(lambda c: None, s12_dyn, z=(1.0, 1.05, 540, 1100), rain=0.3, fog=0),
 "r19_13": lambda: scene(lambda c: None, s13_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r19_14": lambda: scene(lambda c: None, s14_dyn, z=(1.0, 1.03, 540, 1100), rain=0, fog=0),
 "r19_15": lambda: scene(lambda c: None, s15_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r19_16": lambda: scene(lambda c: None, s16_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r19_17": lambda: scene(lambda c: None, s17_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r19_18": lambda: endcard("RULE #19", ["NEVER WRAP A", "PRESENT BADLY"]),
}
LAST = CAPS.pop("r19_18")
TAPS = [w[1] for w in CAPS["r19_12"] if w[0].strip(".,?!") == "TAP"]
SOUND = {"rain_default": 0.0, "waves_default": 0.0, "drone": 0.2, "rain": {"r19_01": 0.3, "r19_02": 0.2, "r19_04": 0.2, "r19_05": 0.2, "r19_06": 0.2, "r19_12": 0.3, "r19_18": 0.5}, "waves": {},
         "hits": [("r19_02", at("02", "BANDSTAND"), 60, .5, 2, "thud"),
                  ("r19_03", at("03", "HIGH"), 300, .25, 3, "boing"),
                  ("r19_04", at("04", "CHIMNEY"), 0, .3, 0, "whoosh"), ("r19_04", at("04", "BOW"), 1318, .16, 2, "bell"),
                  ("r19_05", at("05", "FEBRUARY"), 300, .25, 3, "boing"),
                  ("r19_06", at("06", "PERFECT"), 1318, .16, 2, "bell"),
                  ("r19_07", at("07", "DECIDING"), 220, .25, 3, "boing"),
                  ("r19_08", at("08", "EIGHTYTHREE"), 220, .25, 3, "boing"),
                  ("r19_10", at("10", "PRICE"), 300, .25, 3, "boing"),
                  ("r19_11", at("11", "TELL"), 988, .18, 3, "bell"),
                  ] + [("r19_12", tp, 70, .45, 2.5, "thud") for tp in TAPS] + [
                  ("r19_13", at("13", "LEGS"), 0, .3, 0, "whoosh"),
                  ("r19_14", at("14", "UNROLLED"), 0, .35, 0, "whoosh"),
                  ("r19_15", at("15", "PERFECTLY"), 1318, .16, 2, "bell"), ("r19_15", at("15", "NAN"), 988, .18, 2, "bell"),
                  ("r19_16", at("16", "CHRISTMAS"), 300, .25, 3, "boing"),
                  ("r19_17", at("17", "WEB"), 1318, .16, 2, "bell"),
                  ("r19_18", 0.0, 40, .4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview":
        ids = [f"r19_{a}" for a in sys.argv[2].split(",")] if len(sys.argv) > 2 else None
        at_ = tuple(float(a) for a in sys.argv[3].split(",")) if len(sys.argv) > 3 else (0.3, 0.85)
        preview(S, DUR, ids=ids, name=f"sheet_{EPN}", caps=CAPS, at=at_)
    else: render_episode(EPN, S, DUR, "Port Solace - Rule 19 - The Wrapping.mp4", SOUND, caps=CAPS)
