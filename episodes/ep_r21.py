import sys, json; sys.path.insert(0, "/home/claude/ep")
import kit
from kit import *
_MIX = kit.mix_audio
from ep_r2 import hand_pos, harbour_day
from ep_r3 import DEREK, street
from ep_r4 import MAG, hall
from ep_r5 import ferret_sit, town_hall
from ep_r6 import ron, STEVE, pub, chair_back, chair_front
from ep_r13 import dad, daisy
from ep_r16 import ell, plate_sign, xmas_tree, lounge, house_front, window, window_bars, night_house, fireplace, present
from ep_r17 import calendar, harbour_night
from ep_r20 import postbox
kit.mix_audio = _MIX   # keep the standard mixer even if an imported episode patched it
import caps as CAP

EPN = "r21"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
PAD = {"20": 1.8, "02": 0.6, "03": 0.6, "04": 0.7, "05": 0.7, "07": 0.7, "08": 0.7, "09": 0.6, "10": 0.6, "11": 0.6, "12": 0.7,
       "13": 0.8, "14": 0.8, "15": 0.8, "16": 0.9, "17": 0.9, "18": 0.9, "19": 1.0}
DUR = {f"{EPN}_{k:02d}": VO[f"{EPN}_{k:02d}"] + PAD.get(f"{k:02d}", 0.35) for k in range(1, 21)}
RED = {"illegal", "mabel", "dormouse", "lighthouse", "nightcap", "window", "tucks", "house", "twenty", "seventh", "postbox",
       "eleven", "gone", "coat", "stand", "open", "dad", "wrong", "trampoline", "canoe", "dark", "nose", "yawn", "too",
       "instructions", "perfectly", "fur", "either", "screwdriver", "boxing"}
CAPS = CAP.build(EPN, "scripts_r21.json", RED)
def at(k, word, n=0):
    """when the nth use of a word is spoken in line k"""
    return [w[1] for w in CAPS[f"r21_{k}"] if w[0].strip(".,?!") == word.upper()][n]

TAU = 2 * math.pi
FUR = (196, 140, 76)
FUR_D = (156, 104, 54)
BELLY = (246, 228, 196)
EAR_IN = (236, 162, 152)
NOSE = (236, 118, 140)
CAPC = (60, 92, 176)
ME = dict(coat=(60, 112, 128), hood=False, hair=(60, 40, 30))
SIGN = dict(bg=(246, 236, 210), fg=(196, 38, 34))

def me(c, x, foot, h, **kw): figure(c, x, foot, h, **ME, **kw)
def clamp01(v): return max(0.0, min(1.0, v))

# ---------------- Mabel, the dormouse the size of the lighthouse ----------------
def mabel_head(c, x, y, s, t=0.0, eyes="open", mouth="smile", look=(0, 0), cap=True, light=1.0, yawn=0.0, bags=False):
    """head centred at (x, y); s = head height"""
    # ears
    for sg in (-1, 1):
        ell(c, x + sg * .4 * s, y - .36 * s, .24 * s, .24 * s); shaded(c, FUR, x + sg * .4 * s - .24 * s, x + sg * .4 * s + .24 * s, light)
        ell(c, x + sg * .4 * s, y - .35 * s, .15 * s, .15 * s); c.set_source_rgb(*col(EAR_IN, light)); c.fill()
    # head
    ell(c, x, y, .52 * s, .46 * s); shaded(c, FUR, x - .52 * s, x + .52 * s, light)
    ell(c, x, y + .2 * s, .3 * s, .2 * s); shaded(c, BELLY, x - .3 * s, x + .3 * s, light, edge=False)
    # cheeks
    for sg in (-1, 1):
        ell(c, x + sg * .3 * s, y + .14 * s, .08 * s, .05 * s); c.set_source_rgba(.95, .5, .5, .35); c.fill()
    # eyes
    ey = y - .06 * s; ex = .2 * s; dark = col((20, 16, 16))
    for sg in (-1, 1):
        ecx = x + sg * ex
        if eyes in ("open", "wide", "sleepy"):
            r = (.12 if eyes == "wide" else .1) * s
            lx, ly = look[0] * .03 * s, look[1] * .025 * s
            ell(c, ecx + lx, ey + ly, r * .85, r); c.set_source_rgb(*dark); c.fill()
            ell(c, ecx + lx + r * .3, ey + ly - r * .4, r * .25, r * .25); c.set_source_rgb(1, 1, 1); c.fill()
            if eyes == "sleepy":
                c.new_path(); c.rectangle(ecx - r * 1.2, ey - r * 1.3, r * 2.4, r * 1.25); c.set_source_rgb(*col(FUR, light)); c.fill()
                c.new_path(); c.move_to(ecx - r, ey - r * .05); c.line_to(ecx + r, ey - r * .05); c.set_source_rgb(*dark); c.set_line_width(.022 * s); c.stroke()
            if bags:
                c.new_path(); c.arc(ecx, ey + r * .6, r * .9, .15 * math.pi, .85 * math.pi); c.set_source_rgba(.3, .18, .1, .5); c.set_line_width(.016 * s); c.stroke()
        else:   # closed, sleepy curve
            c.new_path(); c.arc(ecx, ey - .02 * s, .075 * s, .15 * math.pi, .85 * math.pi); c.set_source_rgb(*dark); c.set_line_width(.028 * s); c.stroke()
    # nose and whiskers
    ny = y + .1 * s
    ell(c, x, ny, .065 * s, .048 * s); c.set_source_rgb(*col(NOSE, light)); c.fill()
    ell(c, x - .02 * s, ny - .015 * s, .02 * s, .013 * s); c.set_source_rgba(1, 1, 1, .6); c.fill()
    c.set_source_rgba(.25, .18, .12, .8); c.set_line_width(.012 * s)
    for sg in (-1, 1):
        for k in (-1, 0, 1):
            c.new_path(); c.move_to(x + sg * .12 * s, ny + .04 * s); c.line_to(x + sg * .62 * s, ny + .04 * s + k * .1 * s + .02 * s * math.sin(t * 2 + k)); c.stroke()
    # mouth
    my = y + .25 * s
    c.set_source_rgb(*dark); c.set_line_width(.02 * s)
    if yawn > 0:
        ell(c, x, my + .04 * s, .1 * s * (.6 + .4 * yawn), .12 * s * yawn + .01 * s); c.set_source_rgb(*col((90, 30, 36), light)); c.fill()
        ell(c, x, my + .04 * s + .07 * s * yawn, .06 * s * yawn, .04 * s * yawn + .001); c.set_source_rgb(*col((230, 110, 120), light)); c.fill()
        for sg in (-1, 1):
            c.new_path(); c.rectangle(x + sg * .025 * s - .02 * s, my - .08 * s * yawn + .02 * s, .04 * s, .05 * s); c.set_source_rgb(1, 1, 1); c.fill()
    elif mouth == "smile":
        c.new_path(); c.move_to(x, ny + .04 * s); c.line_to(x, my - .02 * s); c.stroke()
        c.new_path(); c.arc(x - .05 * s, my - .03 * s, .05 * s, .1 * math.pi, .9 * math.pi); c.stroke()
        c.new_path(); c.arc(x + .05 * s, my - .03 * s, .05 * s, .1 * math.pi, .9 * math.pi); c.stroke()
    elif mouth == "o":
        ell(c, x, my, .04 * s, .05 * s); c.fill()
    else:
        c.new_path(); c.move_to(x - .06 * s, my); c.line_to(x + .06 * s, my); c.stroke()
    if cap:   # red nightcap with a white band and bobble, flopping to the right
        c.new_path(); c.move_to(x - .44 * s, y - .3 * s)
        c.curve_to(x - .4 * s, y - .95 * s, x + .3 * s, y - 1.05 * s, x + .78 * s, y - .4 * s)
        c.curve_to(x + .5 * s, y - .62 * s, x + .3 * s, y - .58 * s, x + .4 * s, y - .38 * s)
        c.close_path(); shaded(c, CAPC, x - .44 * s, x + .78 * s, light)
        for k in range(3):   # stripes
            q = .25 + .22 * k
            c.new_path(); c.arc(x - .44 * s + q * 1.0 * s, y - .62 * s - .2 * s * math.sin(q * math.pi), .035 * s, 0, TAU); c.set_source_rgba(1, 1, 1, .7); c.fill()
        c.save(); c.translate(x, y - .32 * s); c.rotate(-.06); c.scale(.46 * s, .07 * s); c.new_path(); c.arc(0, 0, 1, 0, TAU); c.restore(); shaded(c, (248, 246, 240), x - .46 * s, x + .46 * s, light)
        ell(c, x + .8 * s, y - .38 * s, .09 * s, .09 * s); shaded(c, (248, 246, 240), x + .71 * s, x + .89 * s, light)
    return (x, my)

def candle_glow(c, x, y, r, a=.5):
    g = cairo.RadialGradient(x, y, 2, x, y, r); g.add_color_stop_rgba(0, 1, .85, .45, a); g.add_color_stop_rgba(1, 1, .7, .3, 0)
    c.new_path(); c.arc(x, y, r, 0, TAU); c.set_source(g); c.fill()

def candlestick(c, x, y, s, t=0.0, lit=True):
    """(x, y) = the saucer; s = candle height"""
    ell(c, x, y, .5 * s, .12 * s); shaded(c, (226, 190, 90), x - .5 * s, x + .5 * s)
    c.rectangle(x - .14 * s, y - s, .28 * s, s); shaded(c, (244, 236, 214), x - .14 * s, x + .14 * s)
    if lit:
        fh = .4 * s * (1 + .08 * math.sin(t * 11))
        candle_glow(c, x, y - s - fh * .5, 2.4 * s, .45)
        c.new_path(); c.move_to(x - .1 * s, y - s - .04 * s); c.curve_to(x - .12 * s, y - s - fh * .6, x, y - s - fh, x, y - s - fh)
        c.curve_to(x, y - s - fh, x + .12 * s, y - s - fh * .6, x + .1 * s, y - s - .04 * s); c.close_path(); c.set_source_rgb(1, .78, .3); c.fill()

def screwdriver(c, x, y, s, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang)
    rrect(c, -.12 * s, -.5 * s, .24 * s, .5 * s, .08 * s); shaded(c, (220, 60, 50), -.12 * s, .12 * s)
    c.rectangle(-.03 * s, -1.1 * s, .06 * s, .6 * s); shaded(c, (190, 194, 200), -.03 * s, .03 * s)
    c.restore()

def mabel(c, x, base, s, t=0.0, light=1.0, step=0.0, candle=False, paws="down", tool=False, **kw):
    """whole Mabel standing on her back legs. s = head height; about 3.35 s tall with the cap"""
    bob = step * .03 * s * abs(math.sin(t * 4))
    # tail
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(x + .4 * s, base - .35 * s)
    c.curve_to(x + 1.3 * s, base - .3 * s, x + 1.4 * s, base - 1.4 * s, x + 1.0 * s, base - 1.9 * s)
    c.set_source_rgb(*col(FUR_D, light)); c.set_line_width(.26 * s); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    # feet
    for sg in (-1, 1):
        off = step * .05 * s * math.sin(t * 6 + (sg + 1) * 1.5)
        ell(c, x + sg * .34 * s, base - .08 * s - abs(off), .26 * s, .1 * s); shaded(c, (226, 170, 150), x + sg * .34 * s - .26 * s, x + sg * .34 * s + .26 * s, light)
    # body
    by = base - 1.0 * s - bob
    ell(c, x, by, .78 * s, 1.0 * s); shaded(c, FUR, x - .78 * s, x + .78 * s, light)
    ell(c, x, by + .08 * s, .5 * s, .76 * s); shaded(c, BELLY, x - .5 * s, x + .5 * s, light, edge=False)
    # paws
    if paws == "down":
        pp = [(x - .42 * s, by - .2 * s), (x + .42 * s, by - .2 * s)]
    elif paws == "candle":
        pp = [(x - .62 * s, by - .5 * s), (x + .38 * s, by - .2 * s)]
    else:   # "up": holding something in front
        pp = [(x - .28 * s, by - .42 * s), (x + .28 * s, by - .42 * s)]
    if candle:
        candlestick(c, pp[0][0], pp[0][1] - .06 * s, .36 * s, t)
    if tool:
        screwdriver(c, pp[1][0] + .02 * s, pp[1][1], .5 * s, -.5 + .25 * math.sin(t * 7))
    for (px, py) in pp:
        ell(c, px, py, .16 * s, .12 * s); shaded(c, (226, 170, 150), px - .16 * s, px + .16 * s, light)
    return mabel_head(c, x, base - 2.35 * s - bob, s, t, light=light, **kw)

def mabel_curled(c, x, y, s, t=0.0, light=1.0):
    """Mabel asleep, curled up on her side; s = head height"""
    br = 1 + .02 * math.sin(t * 1.6)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.move_to(x + 1.1 * s, y + .3 * s); c.curve_to(x + 1.0 * s, y + .9 * s, x - .4 * s, y + 1.0 * s, x - .9 * s, y + .55 * s)
    c.set_source_rgb(*col(FUR_D, light)); c.set_line_width(.26 * s); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    ell(c, x + .2 * s, y, 1.15 * s * br, .72 * s * br); shaded(c, FUR, x - .95 * s, x + 1.35 * s, light)
    ell(c, x - .1 * s, y + .2 * s, .6 * s, .38 * s); shaded(c, BELLY, x - .7 * s, x + .5 * s, light, edge=False)
    mabel_head(c, x - .55 * s, y - .15 * s, s, t, eyes="closed", mouth="smile", light=light)

def zzz(c, x, y, s, t, a=1.0):
    for k in range(3):
        ph = (t * .5 + k / 3) % 1
        text_center(c, "Z", x + ph * s * .8, y - ph * s * 1.6, s * (.4 + .5 * ph), (240, 240, 250), alpha=a * (1 - ph) ** .7)

def quilt(c, x0, y0, x1, y1, seed=3, light=1.0, n=6):
    cols = [(200, 60, 60), (240, 200, 80), (70, 140, 190), (250, 246, 236), (90, 160, 100), (220, 130, 170)]
    rng = np.random.default_rng(seed)
    w = (x1 - x0) / n; rows = max(1, int(round((y1 - y0) / w)))
    h = (y1 - y0) / rows
    for r in range(rows):
        for k in range(n):
            c.rectangle(x0 + k * w, y0 + r * h, w + 1, h + 1); c.set_source_rgb(*col(cols[int(rng.integers(0, 6))], light)); c.fill()
    c.set_source_rgba(1, 1, 1, .45); c.set_line_width(4); c.set_dash([14, 10])
    for k in range(1, n): c.move_to(x0 + k * w, y0); c.line_to(x0 + k * w, y1)
    for r in range(1, rows): c.move_to(x0, y0 + r * h); c.line_to(x1, y0 + r * h)
    c.stroke(); c.set_dash([])
    c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source_rgba(0, 0, 0, .3); c.set_line_width(6); c.stroke()

def firework(c, x, y, r, p, colr):
    if p <= 0 or p >= 1: return
    a = 1 - p; rr = r * ease(min(1, p * 1.6))
    c.set_source_rgba(colr[0] / 255, colr[1] / 255, colr[2] / 255, a); c.set_line_width(7)
    for k in range(12):
        an = k * TAU / 12
        c.new_path(); c.move_to(x + .6 * rr * math.cos(an), y + .6 * rr * math.sin(an)); c.line_to(x + rr * math.cos(an), y + rr * math.sin(an)); c.stroke()

def ball(c, x, y, r, num, colr=(220, 60, 60)):
    ell(c, x, y, r, r); shaded(c, colr, x - r, x + r)
    ell(c, x, y, r * .6, r * .6); c.set_source_rgb(1, 1, 1); c.fill()
    text_center(c, str(num), x, y + r * .3, r * .78, (30, 30, 36))

def fence(c, x, y, w, h):
    for k in range(4):
        c.rectangle(x + k * w / 3 - 8, y - h, 16, h); shaded(c, (230, 220, 200), x + k * w / 3 - 8, x + k * w / 3 + 8)
    for yy in (y - .75 * h, y - .35 * h):
        c.rectangle(x - 10, yy, w + 20, 14); shaded(c, (230, 220, 200), x - 10, x + w + 10)

def coat(c, x, y, s, colr):
    c.new_path(); c.move_to(x - .3 * s, y); c.line_to(x + .3 * s, y); c.line_to(x + .45 * s, y + s); c.line_to(x - .45 * s, y + s); c.close_path(); shaded(c, colr, x - .45 * s, x + .45 * s)
    c.new_path(); c.move_to(x, y); c.line_to(x, y + s); c.set_source_rgba(0, 0, 0, .3); c.set_line_width(4); c.stroke()

def wonky_bike(c, x, base, s):
    for wx in (-.5, .5):
        c.save(); c.translate(x + wx * s, base - .3 * s); c.rotate(.3 if wx < 0 else -.2)
        c.rectangle(-.28 * s, -.28 * s, .56 * s, .56 * s); c.set_source_rgb(.1, .1, .12); c.set_line_width(.06 * s); c.stroke(); c.restore()
    c.set_source_rgb(*col((60, 140, 200))); c.set_line_width(.07 * s)
    c.new_path(); c.move_to(x - .5 * s, base - .3 * s); c.line_to(x, base - .75 * s); c.line_to(x + .5 * s, base - .3 * s); c.line_to(x - .1 * s, base - .3 * s); c.close_path(); c.stroke()
    c.new_path(); c.move_to(x, base - .75 * s); c.line_to(x + .2 * s, base - 1.05 * s); c.stroke()   # handlebars on the seat
    c.new_path(); c.move_to(x + .1 * s, base - 1.05 * s); c.line_to(x + .3 * s, base - 1.05 * s); c.stroke()

def trampoline(c, x, base, w, light=1.0, fur=False, bounce=0.0):
    h = .32 * w
    for lx in (-.42, -.14, .14, .42):
        c.rectangle(x + lx * w - 8, base - h, 16, h); shaded(c, (70, 80, 96), x + lx * w - 8, x + lx * w + 8, light)
    ell(c, x, base - h, .5 * w, .1 * w); c.set_source_rgb(*col((40, 110, 190), light)); c.set_line_width(22); c.stroke()
    ell(c, x, base - h + bounce, .42 * w, .075 * w); c.set_source_rgb(*col((24, 26, 30), light)); c.fill()
    c.set_source_rgb(*col((170, 176, 186), light)); c.set_line_width(3)
    for k in range(18):
        an = k * TAU / 18
        ax, ay = x + .42 * w * math.cos(an), base - h + bounce + .075 * w * math.sin(an)
        bx, by = x + .5 * w * math.cos(an), base - h + .1 * w * math.sin(an)
        c.new_path(); c.move_to(ax, ay); c.line_to(bx, by); c.stroke()
    if fur:
        for k in range(5):
            fx = x + .44 * w * math.cos(1.0 + k * .07); fy = base - h + .085 * w * math.sin(1.0 + k * .07)
            c.new_path(); c.move_to(fx, fy); c.line_to(fx + 6 - k * 3, fy - 26 - k * 4); c.set_source_rgb(*col(FUR_D)); c.set_line_width(5); c.stroke()

def box(c, x, base, w, h, label):
    c.rectangle(x - w / 2, base - h, w, h); shaded(c, (196, 160, 110), x - w / 2, x + w / 2)
    c.rectangle(x - w / 2, base - h + 30, w, 26); c.set_source_rgba(.3, .2, .1, .3); c.fill()
    text_center(c, label, x, base - h * .4, w * .13, (60, 40, 24))

def screws(c, x, y, n=40, seed=3):
    rng = np.random.default_rng(seed)
    for _ in range(n):
        sx, sy = x + rng.normal(0, 70), y + rng.normal(0, 14)
        c.save(); c.translate(sx, sy); c.rotate(rng.uniform(0, math.pi)); c.rectangle(-10, -2.5, 20, 5); c.set_source_rgb(.7, .72, .76); c.fill(); c.restore()

def instructions(c, x, y, w, ang=0.0, canoe=True):
    c.save(); c.translate(x, y); c.rotate(ang)
    h = 1.3 * w
    c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(.98, .97, .93); c.fill()
    c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgba(0, 0, 0, .3); c.set_line_width(3); c.stroke()
    text_center(c, "STEP 1", 0, -h / 2 + .16 * w, .12 * w, (40, 40, 60))
    if canoe:
        c.new_path(); c.move_to(-.38 * w, -.02 * w); c.curve_to(-.2 * w, .2 * w, .2 * w, .2 * w, .38 * w, -.02 * w); c.close_path(); c.set_source_rgb(*col((200, 120, 50))); c.fill()
        c.new_path(); c.move_to(.05 * w, -.35 * w); c.line_to(-.1 * w, .3 * w); c.set_source_rgb(.3, .2, .1); c.set_line_width(.03 * w); c.stroke()
        ell(c, -.12 * w, .33 * w, .05 * w, .1 * w); c.set_source_rgb(.3, .2, .1); c.fill()
    c.restore()

def mantel_clock(c, x, y, s, text="11:59", glow=1.0):
    rrect(c, x - s, y - .6 * s, 2 * s, 1.2 * s, .2 * s); shaded(c, (110, 70, 44), x - s, x + s)
    rrect(c, x - .8 * s, y - .38 * s, 1.6 * s, .76 * s, .1 * s); c.set_source_rgb(.06, .08, .06); c.fill()
    text_center(c, text, x, y + .27 * s, .62 * s, (120, 250, 130), alpha=glow)

def dong(c, x, y, size, t, t0):
    if t < t0: return
    p = (t - t0) % .7 / .7
    text_center(c, "DONG", x, y - 30 * p, size, (250, 230, 160), alpha=1 - p)

def morning(c, light=1.0):
    vgrad(c, 0, 1650, col_scale((176, 200, 222), light), col_scale((226, 230, 228), light))
    town(c, -20, W + 20, 1500, sc=.9, dim=.85, seed=21, windows=.1)
    c.rectangle(0, 1620, W, 300); shaded(c, (96, 150, 86), 0, W, light, edge=False)
    for k in range(9): c.rectangle(k * 125, 1540, 18, 110); c.set_source_rgb(*col((236, 230, 220), light)); c.fill()
    c.rectangle(0, 1560, W, 14); c.set_source_rgb(*col((236, 230, 220), light)); c.fill()

# ---------------- scenes ----------------
def s01_bg(c):
    street(c)
    board(c, 90, 230, 900, 880, [("PORT SOLACE - RULE #21", 90, 54, (120, 34, 30)), ("STAYING UP ON", 230, 100, (25, 25, 28)), ("CHRISTMAS EVE", 380, 120, (25, 25, 28)), ("IS ILLEGAL", 560, 140, (196, 38, 34)), ("(LIGHTS OUT BY MIDNIGHT)", 710, 50, (90, 80, 70))], post=False, light=1.0)
    c.set_source_rgb(.2, .15, .1); c.set_line_width(8)
    for x in (200, 880): c.move_to(x, 230); c.line_to(x, 0)
    c.stroke()
def s01_dyn(c, t, T, st):
    me(c, 330, 1900, 600, eyes="open" if (t % 2.2) > .12 else "closed", mouth="line", armR=40)
    hx, hy = hand_pos(330, 1900, 600, 40, 1)
    candlestick(c, hx + 40, hy + 10, 70, t)

def s02_bg(c):
    harbour_night(c)
def s02_dyn(c, t, T, st):
    lighthouse(c, 270, 1560, 1150, dim=.7)
    go = at("02", "MABEL", 1) - .3
    p = ease(clamp01((t - go) / 1.4))
    mabel(c, 1400 - 640 * p, 1560, 330, t, step=1 - p, eyes="open", mouth="smile", look=(-.6, 0), paws="candle", candle=True)
    if t > at("02", "LIGHTHOUSE") - .2:
        plate_sign(c, "ACTUAL SIZE: LIGHTHOUSE", 600, 260, 64, **SIGN)

def s03_bg(c): night_house(c, .9)
def s03_dyn(c, t, T, st):
    for k, hx in enumerate((150, 430, 710, 990)):
        house_front(c, hx, 1760, 250, glow=.9 if (t < 2.0 + k * .8) else .15)
    p = clamp01(t / T)
    mabel(c, 980 - 420 * p, 1900, 400, t, step=1, eyes="open", mouth="line", look=(-.4, .6), paws="candle", candle=True)
    if t > at("03", "NIGHTCAP") - .2: plate_sign(c, "NIGHTCAP: ON", 540, 230, 70, **SIGN)
    if t > at("03", "WINDOW") - .3: plate_sign(c, "CHECKING EVERY WINDOW", 540, 230, 64, **SIGN)

def s04_bg(c): night_house(c, .9)
def s04_dyn(c, t, T, st):
    tu = at("04", "TUCKS") - .3; ho = at("04", "HOUSE") - .3
    w = 560
    house_front(c, 420, 1760, w, glow=.15)
    c.rectangle(420 + .1 * w, 1760 - .62 * w, .22 * w, .2 * w); c.set_source_rgb(*col((250, 210, 120))); c.fill()
    candle_glow(c, 420 + .21 * w, 1760 - .52 * w, 160, .4)
    p = ease(clamp01((t - 1.0) / 1.0))
    mabel_head(c, 1250 - 330 * p, 960, 560, t, eyes="open", mouth="line", look=(-.8, .5))
    if t > tu:
        q = ease(clamp01((t - tu) / .7))
        top = 1760 - 1.3 * w
        quilt(c, 420 - w / 2 - 70, top - 900 * (1 - q), 420 + w / 2 + 70, 1760 - 900 * (1 - q) + 20, seed=4)
        if q >= 1:   # a pillow on the roof
            rrect(c, 330, top - 80, 180, 90, 40); shaded(c, (250, 250, 246), 330, 510)
        plate_sign(c, "WHOLE HOUSE: TUCKED IN" if t > ho else "TUCKED IN", 540, 230, 64, **SIGN)
    elif t > at("04", "LIGHT") - .2:
        plate_sign(c, "ONE LIGHT ON", 540, 230, 76, **SIGN)

def s05_bg(c): town_hall(c)
def s05_dyn(c, t, T, st):
    wo = at("05", "WOKE") - .2; se = at("05", "SEVENTH") - .3
    if t < wo:
        c.rectangle(0, 0, W, H); c.set_source_rgba(.02, .03, .08, .5); c.fill()
        for k, (fx, fy, cc) in enumerate(((240, 260, (250, 200, 80)), (820, 380, (120, 200, 250)), (560, 160, (240, 90, 120)))):
            firework(c, fx, fy, 150, ((t + k * .4) % 1.2) / 1.2, cc)
    ferret_sit(c, 300, 1890, 380, blink=t > wo, chain_=True)
    if t > wo:
        quilt(c, 100, 1640, 520, 1900, seed=7, n=5)
        zzz(c, 360, 1380, 90, t)
        calendar(c, 820, 470, "DECEMBER", 27 if t > se else 25, 260)
    if t > se: plate_sign(c, "WOKE UP: 27TH", 700, 1780, 70, **SIGN)

def s06_bg(c): night_house(c, .85)
def s06_dyn(c, t, T, st):
    pb = at("06", "POSTBOX") - .3; su = at("06", "STANDING") - .3
    if t < pb:
        figure(c, 420, 1900, 950, **DEREK, eyes="closed" if t > su else "open", mouth="line", armR=10, armL=10)
        if t > su:
            zzz(c, 560, 920, 110, t)
            plate_sign(c, "ASLEEP. STANDING UP.", 540, 300, 70, **SIGN)
    else:
        figure(c, 600, 1900, 1250, **DEREK, eyes="closed", mouth="line", armR=10, armL=10)
        postbox(c, 600, 1900, 920)
        zzz(c, 760, 700, 110, t)
        plate_sign(c, "ASLEEP. IN A POSTBOX.", 540, 300, 70, **SIGN)

def s07_bg(c): hall(c)
def s07_dyn(c, t, T, st):
    el = at("07", "ELEVEN") - .3; gn = at("07", "GONE") - .3; bi = at("07", "BINGO") - .3
    gone = t > gn
    figure(c, 330, 1900, 1000, **MAG, eyes="closed" if gone else "narrow", mouth="o" if gone else "smile", armR=10, glasses=True)
    fence(c, 700, 1100, 240, 160)
    if t > bi:
        for k in range(3):
            ph = ((t - bi) * .55 + k / 3) % 1
            num = 11 if (t > el and k == 0) else [7, 22, 45][k]
            ball(c, 560 + 460 * ph, 1040 - 300 * math.sin(ph * math.pi), 56, num, colr=[(220, 60, 60), (60, 120, 200), (240, 180, 50)][k])
    if gone: zzz(c, 460, 860, 100, t)
    if t > gn: plate_sign(c, "GONE.", 540, 330, 90, **SIGN)
    elif t > el: plate_sign(c, "LEGS ELEVEN", 540, 330, 84, **SIGN)
    elif t > at("07", "SHEEP") - .2: plate_sign(c, "SHEEP: NOT COUNTED", 540, 330, 68, **SIGN)

def s08_bg(c): pub(c); chair_back(c, 300, 1450, 420)
def s08_dyn(c, t, T, st):
    ch = at("08", "CHAIR") - .3; co = at("08", "COAT") - .3
    if t > ch:
        ron(c, 300, 1900, 760, eyes="closed", armR=10, armL=10)
        zzz(c, 420, 1150, 90, t)
    chair_front(c, 300, 1450, 420)
    up = t > co
    figure(c, 820, 1900, 950, **STEVE, eyes="open" if (t % 3) > .1 else "closed", mouth="tight", armL=170 if up else 10, armR=170 if up else 10)
    if up:
        u = 950 / 2.85
        coat(c, 820 - .75 * u, 1900 - 3.0 * u, 200, (170, 60, 50))
        coat(c, 820 + .75 * u, 1900 - 3.0 * u, 200, (60, 110, 80))
        ell(c, 820, 1900 - 2.9 * u, .45 * u, .12 * u); c.set_source_rgb(*col((60, 50, 44))); c.fill()
        rrect(c, 820 - .3 * u, 1900 - 3.3 * u, .6 * u, .38 * u, .1 * u); shaded(c, (60, 50, 44), 820 - .3 * u, 820 + .3 * u)
        plate_sign(c, "STEVE: A COAT STAND", 540, 1780, 72, **SIGN)
    elif t > ch: plate_sign(c, "RON: ASLEEP", 540, 1780, 76, **SIGN)

def s09_bg(c): harbour_night(c)
def s09_dyn(c, t, T, st):
    mabel(c, 700, 1150, 86, t, eyes="open", paws="candle", candle=True)
    wa = at("09", "WATCHING") - .3
    gull(c, 420, 1900, 3.6, facing=1, hat=True, eye="angry" if t > wa else "narrow")
    if t < wa: zzz(c, 560, 1500, 90, t)
    if t > wa: plate_sign(c, "WATCHING: MABEL", 540, 330, 80, **SIGN)
    elif t > at("09", "OPEN") - .3: plate_sign(c, "ONE EYE OPEN", 540, 330, 80, **SIGN)

def s10_dyn(c, t, T, st):
    lounge(c, 1.1)
    xmas_tree(c, 880, 1500, 600, t, lights=True)
    me(c, 280, 1900, 900, eyes="narrow", mouth="tight", armR=10)
    da = at("10", "DAD") - .4
    if t > da:
        p = ease(clamp01((t - da) / .5))
        dad(c, 1250 - 470 * p, 1900, 960, hanky=False, eyes="happy", mouth="grin", armL=40, armR=40)

def s11_dyn(c, t, T, st):
    lounge(c, 1.05)
    xmas_tree(c, 920, 1500, 500, t, lights=True)
    wr = at("11", "WRONG") - .3
    dad(c, 330, 1900, 1000, hanky=False, eyes="open", mouth="smile" if t < wr else "frown", armR=40)
    hx, hy = hand_pos(330, 1900, 1000, 40, 1)
    screwdriver(c, hx + 10, hy, 120, .4)
    present(c, 760, 1700, 260, 200)
    if t > wr:
        wonky_bike(c, 760, 1900, 300)
        plate_sign(c, "LAST YEAR'S BIKE", 540, 330, 76, **SIGN)

def s12_dyn(c, t, T, st):
    lounge(c, 1.05)
    hu = at("12", "HUNDRED") - .3; ca = at("12", "CANOE") - .3
    box(c, 800, 1880, 420, 520, "TRAMPOLINE")
    dad(c, 300, 1900, 1000, hanky=False, eyes="wide" if t > ca else "open", mouth="o" if t > ca else "line", armR=60)
    if t > hu: screws(c, 560, 1830, 70)
    if t > ca:
        hx, hy = hand_pos(300, 1900, 1000, 60, 1)
        instructions(c, hx + 120, hy - 120, 260, .12)
        plate_sign(c, "INSTRUCTIONS: CANOE", 540, 330, 70, **SIGN)
    elif t > hu: plate_sign(c, "400 SCREWS", 540, 330, 84, **SIGN)

def s13_dyn(c, t, T, st):
    dk = at("13", "DARK") - .3
    dark = t > dk
    L = .35 if dark else 1.0
    lounge(c, L)
    window(c, 640, 240, 340, 440, sky_=(8, 10, 20) if dark else (30, 36, 60), light=L)
    if not dark:
        for k in range(4): c.rectangle(660 + k * 80, 560, 50, 60); c.set_source_rgb(*col((250, 210, 120))); c.fill()
    window_bars(c, 640, 240, 340, 440, light=L)
    mantel_clock(c, 270, 420, 120, "11:59")
    box(c, 800, 1880, 420, 520, "TRAMPOLINE")
    screws(c, 560, 1830, 70)
    dad(c, 330, 1900, 1000, hanky=False, eyes="wide" if dark else "narrow", mouth="o" if dark else "tight", armR=40, light=L)
    if dark: plate_sign(c, "STREET: DARK", 540, 1780, 76, **SIGN)

def s14_dyn(c, t, T, st):
    lounge(c, .5)
    no = at("14", "NOSE") - .3; wh = at("14", "WHISKER") - .3; ya = at("14", "YAWN") - .3
    fw = 700; fb = 1820
    fireplace(c, 540, fb, fw, light=.6)
    ox0, ox1, oy0, oy1 = 540 - .3 * fw, 540 + .3 * fw, fb - .5 * fw, fb
    if t > no:
        p = ease(clamp01((t - no) / .8))
        c.save(); c.rectangle(ox0, oy0, ox1 - ox0, oy1 - oy0); c.clip()
        tip = oy0 - 40 + 230 * p
        c.new_path(); c.move_to(ox0 + 20, oy0 - 10); c.curve_to(ox0 + 40, tip - 60, 540 - 70, tip, 540, tip + 20)
        c.curve_to(540 + 70, tip, ox1 - 40, tip - 60, ox1 - 20, oy0 - 10); c.close_path(); shaded(c, FUR, ox0, ox1)
        ell(c, 540, tip + 6, 60, 44); c.set_source_rgb(*col(NOSE)); c.fill()
        ell(c, 520, tip - 6, 16, 10); c.set_source_rgba(1, 1, 1, .6); c.fill()
        if t > ya:
            yp = clamp01((t - ya) / .5)
            ell(c, 540, tip + 120, 90 * yp + 10, 70 * yp + 5); c.set_source_rgb(*col((90, 30, 36))); c.fill()
        c.restore()
        if t > wh:
            q = ease(clamp01((t - wh) / .4))
            c.set_source_rgba(.95, .9, .8, .9); c.set_line_width(6)
            for k in (-1, 1):
                c.new_path(); c.move_to(540 + k * 50, tip + 20); c.line_to(540 + k * (50 + 380 * q), tip + 40 + 30 * q); c.stroke()
    dad(c, 140, 1900, 600, hanky=False, eyes="wide", mouth="o", armR=10, light=.7)
    if t > ya: plate_sign(c, "A VERY BIG YAWN", 540, 330, 80, **SIGN)
    elif t > wh: plate_sign(c, "A WHISKER", 540, 330, 84, **SIGN)
    elif t > no: plate_sign(c, "A BIG PINK NOSE", 540, 330, 80, **SIGN)

def s15_dyn(c, t, T, st):
    lounge(c, .55)
    window(c, 600, 220, 380, 520, sky_=(8, 10, 20), light=.6)
    l2 = at("15", "MABEL", 0) - .3; yw = at("15", "YAWNED") - .3
    c.save(); c.rectangle(600, 220, 380, 520); c.clip()
    mabel_head(c, 790, 560, 760, t, eyes="sleepy" if t > yw else "open", mouth="line", look=(-.9, .4), cap=True, yawn=clamp01((t - yw + .2) / .5) if t > yw - .2 else 0)
    c.restore()
    window_bars(c, 600, 220, 380, 520, light=.6)
    candle_glow(c, 790, 560, 300, .15)
    dad(c, 300, 1900, 1050, hanky=False, eyes="narrow" if t > yw else "wide", mouth="o", armR=10, light=.8)
    if t > yw: plate_sign(c, "DAD: YAWNED TOO", 540, 1780, 76, **SIGN)

def s16_dyn(c, t, T, st):
    lounge(c, .45)
    mantel_clock(c, 830, 420, 110, "12:00")
    cl = at("16", "CLOCK") - .3; tu = at("16", "TUCKED") - .3; ins = at("16", "INSTRUCTIONS") - .3
    dong(c, 830, 290, 70, t, cl)
    # Dad asleep on the floor, head on a cushion
    rrect(c, 70, 1580, 220, 110, 40); shaded(c, (230, 220, 200), 70, 290)
    c.save(); c.translate(560, 1640); c.rotate(-math.pi / 2)
    dad(c, 0, 480, 960, hanky=False, eyes="closed", mouth="line", armL=10, armR=10, light=.8)
    c.restore()
    zzz(c, 200, 1500, 100, t)
    if t > tu:
        q = ease(clamp01((t - tu) / .6))
        quilt(c, 300, 1530 + 300 * (1 - q), 1080, 1760, seed=9, n=6, light=.8)
        if t > ins: instructions(c, 560, 1500, 200, -.2)
        plate_sign(c, "TUCKED IN. WITH THE INSTRUCTIONS." if t > ins else "TUCKED IN", 540, 330, 56 if t > ins else 84, **SIGN)

def s17_dyn(c, t, T, st):
    lounge(c, 1.3)
    window(c, 640, 220, 340, 440, sky_=(190, 210, 230), light=1.2)
    window_bars(c, 640, 220, 340, 440, light=1.2)
    pe = at("17", "PERFECTLY") - .3; sc = at("17", "SCREW") - .3; fu = at("17", "FUR") - .3
    trampoline(c, 650, 1880, 640, fur=t > fu)
    dad(c, 200, 1900, 900, hanky=False, eyes="wide", mouth="o", armR=10, armL=10)
    if t > fu:
        c.new_path(); c.arc(650 + .44 * 640 * math.cos(1.05), 1880 - .32 * 640 + .085 * 640 * math.sin(1.05), 60, 0, TAU)
        c.set_source_rgb(.85, .2, .2); c.set_line_width(7); c.stroke()
        plate_sign(c, "FUR IN THE SPRINGS", 540, 330, 76, **SIGN)
    elif t > sc: plate_sign(c, "EVERY SCREW", 540, 330, 84, **SIGN)
    elif t > pe: plate_sign(c, "PERFECTLY", 540, 330, 90, **SIGN)

def s18_bg(c): night_house(c, .9)
def s18_dyn(c, t, T, st):
    ei = at("18", "EITHER") - .3; bu = at("18", "BUILDS") - .3; sd = at("18", "SCREWDRIVER") - .3
    present(c, 140, 1880, 200, 160); present(c, 960, 1880, 180, 220, paper=(60, 120, 80))
    if t > bu:
        trampoline(c, 230, 1880, 300)
        present(c, 900, 1660, 150, 120, paper=(70, 110, 190))
    mabel(c, 560, 1890, 390, t, eyes="wide", mouth="smile", look=(0, .3), paws="up", tool=t > bu, bags=True)
    if t > sd: plate_sign(c, "VERY GOOD WITH A SCREWDRIVER", 540, 260, 56, **SIGN)
    elif t > ei: plate_sign(c, "MABEL: CAN'T SLEEP EITHER", 540, 260, 60, **SIGN)

def s19_bg(c): morning(c)
def s19_dyn(c, t, T, st):
    bx = at("19", "BOXING") - .3
    mabel_curled(c, 820, 1640, 340, t)
    zzz(c, 620, 1380, 110, t)
    trampoline(c, 260, 1890, 420, bounce=10 * abs(math.sin(t * 4.5)))
    hop = 260 * abs(math.sin(t * 2.25))
    daisy(c, 260, 1890 - .32 * 420 - hop, 470, eyes="happy", mouth="grin", armL=150, armR=150)
    if t > bx: plate_sign(c, "MABEL: ASLEEP TILL BOXING DAY", 540, 300, 56, **SIGN)

S = {
 "r21_01": lambda: scene(s01_bg, s01_dyn, z=(1.0, 1.04, 540, 1000), rain=0.5, fog=0.2),
 "r21_02": lambda: scene(s02_bg, s02_dyn, z=(1.0, 1.03, 540, 1100), rain=0.2, fog=0.1),
 "r21_03": lambda: scene(s03_bg, s03_dyn, z=(1.0, 1.03, 540, 1100), rain=0.1, fog=0.1),
 "r21_04": lambda: scene(s04_bg, s04_dyn, z=(1.0, 1.03, 540, 1100), rain=0.1, fog=0),
 "r21_05": lambda: scene(s05_bg, s05_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r21_06": lambda: scene(s06_bg, s06_dyn, z=(1.0, 1.04, 540, 1000), rain=0.2, fog=0),
 "r21_07": lambda: scene(s07_bg, s07_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r21_08": lambda: scene(s08_bg, s08_dyn, z=(1.0, 1.04, 540, 1200), rain=0, fog=0),
 "r21_09": lambda: scene(s09_bg, s09_dyn, z=(1.0, 1.04, 540, 1100), rain=0.2, fog=0.1),
 "r21_10": lambda: scene(lambda c: None, s10_dyn, z=(1.0, 1.05, 540, 1000), rain=0, fog=0),
 "r21_11": lambda: scene(lambda c: None, s11_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r21_12": lambda: scene(lambda c: None, s12_dyn, z=(1.0, 1.04, 540, 1100), rain=0, fog=0),
 "r21_13": lambda: scene(lambda c: None, s13_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r21_14": lambda: scene(lambda c: None, s14_dyn, z=(1.0, 1.03, 540, 1300), rain=0, fog=0),
 "r21_15": lambda: scene(lambda c: None, s15_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r21_16": lambda: scene(lambda c: None, s16_dyn, z=(1.0, 1.03, 540, 1200), rain=0, fog=0),
 "r21_17": lambda: scene(lambda c: None, s17_dyn, z=(1.0, 1.03, 540, 1100), rain=0, fog=0),
 "r21_18": lambda: scene(s18_bg, s18_dyn, z=(1.0, 1.03, 540, 1100), rain=0, fog=0),
 "r21_19": lambda: scene(s19_bg, s19_dyn, z=(1.0, 1.03, 540, 1200), rain=0, fog=0),
 "r21_20": lambda: endcard("RULE #21", ["NEVER STAY UP", "ON CHRISTMAS EVE"]),
}
LAST = CAPS.pop("r21_20")
SOUND = {"rain_default": 0.0, "waves_default": 0.0, "drone": 0.2, "rain": {"r21_01": 0.3, "r21_02": 0.2, "r21_06": 0.2, "r21_09": 0.2, "r21_20": 0.5}, "waves": {"r21_02": 0.4, "r21_09": 0.4},
         "hits": [("r21_02", at("02", "LIGHTHOUSE"), 60, .5, 2, "thud"),
                  ("r21_03", at("03", "WINDOW"), 988, .16, 2, "bell"),
                  ("r21_04", at("04", "TUCKS"), 0, .3, 0, "whoosh"), ("r21_04", at("04", "HOUSE"), 300, .25, 3, "boing"),
                  ("r21_05", at("05", "SEVENTH"), 300, .25, 3, "boing"),
                  ("r21_06", at("06", "POSTBOX"), 1318, .16, 2, "bell"),
                  ("r21_07", at("07", "GONE"), 220, .25, 3, "boing"),
                  ("r21_08", at("08", "STAND"), 300, .25, 3, "boing"),
                  ("r21_09", at("09", "WATCHING"), 988, .16, 2, "bell"),
                  ("r21_11", at("11", "WRONG"), 220, .25, 3, "boing"),
                  ("r21_12", at("12", "CANOE"), 300, .25, 3, "boing"),
                  ("r21_13", at("13", "DARK"), 60, .45, 2, "thud"),
                  ("r21_14", at("14", "NOSE"), 40, .5, 2.5, "thud"), ("r21_14", at("14", "YAWN"), 0, .35, 0, "whoosh"),
                  ("r21_15", at("15", "YAWNED"), 220, .25, 3, "boing"),
                  ("r21_16", at("16", "CLOCK"), 660, .25, 3, "bell"), ("r21_16", at("16", "INSTRUCTIONS"), 300, .25, 3, "boing"),
                  ("r21_17", at("17", "FUR"), 1318, .16, 2, "bell"),
                  ("r21_18", at("18", "SCREWDRIVER"), 988, .18, 2, "bell"),
                  ("r21_19", at("19", "BOXING"), 300, .25, 3, "boing"),
                  ("r21_20", 0.0, 40, .4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview":
        ids = [f"r21_{a}" for a in sys.argv[2].split(",")] if len(sys.argv) > 2 else None
        at_ = tuple(float(a) for a in sys.argv[3].split(",")) if len(sys.argv) > 3 else (0.3, 0.85)
        preview(S, DUR, ids=ids, name=f"sheet_{EPN}", caps=CAPS, at=at_)
    else: render_episode(EPN, S, DUR, "Port Solace - Rule 21 - The Dormouse.mp4", SOUND, caps=CAPS)
