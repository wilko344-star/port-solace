import sys, json; sys.path.insert(0, "/home/claude/ep")
import kit
from kit import *
_MIX = kit.mix_audio
from ep_r3 import DEREK, street
from ep_r4 import MAG, hall
from ep_r5 import ferret_sit, town_hall
from ep_r6 import ron, STEVE, pub
from ep_r8 import notes
from ep_r11 import pat
from ep_r16 import ell, plate_sign, night_house, house_front
from ep_r17 import harbour_night, bang
from ep_r21 import firework, ball
from ep_r25 import digital_clock, fireworks
kit.mix_audio = _MIX   # keep the standard mixer
import caps as CAP

EPN = "r27"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
PAD = {"20": 1.8, "02": 0.6, "03": 0.8, "04": 0.7, "05": 0.7, "06": 0.5, "07": 0.7, "08": 0.7, "09": 0.7, "10": 0.6, "11": 0.6,
       "12": 0.7, "13": 0.8, "14": 0.9, "15": 0.8, "16": 0.8, "17": 0.8, "18": 0.8, "19": 1.0}
DUR = {f"{EPN}_{k:02d}": VO[f"{EPN}_{k:02d}"] + PAD.get(f"{k:02d}", 0.35) for k in range(1, 21)}
RED = {"illegal", "gordon", "sheepdog", "town", "hall", "bangs", "hides", "pick", "sparkler", "six", "weeks", "dressing", "gown",
       "quietly", "torches", "ooh", "himself", "seven", "lovely", "whisper", "tinsel", "wonderful", "pat", "big", "one", "lit",
       "bang", "pink", "tipped", "shaking", "earmuffs", "hair", "hummed", "down", "loves", "hates", "bandstand", "together"}
CAPS = CAP.build(EPN, "scripts_r27.json", RED)
def at(k, word, n=0):
    """when the nth use of a word is spoken in line k"""
    return [w[1] for w in CAPS[f"r27_{k}"] if w[0].strip(".,?!'") == word.upper()][n]

TAU = 2 * math.pi
GREY = (122, 130, 146)      # Gordon's shaggy grey coat
GREY_D = (92, 98, 112)
WHITE = (234, 230, 220)     # white head and chest
PINK = (232, 86, 140)       # the knitted earmuffs, the one bright accent
ME = dict(coat=(60, 112, 128), hood=False, hair=(60, 40, 30))
SIGN = dict(bg=(246, 236, 210), fg=(196, 38, 34))
TOWNS = [(196, 48, 44), (122, 66, 142), (40, 54, 96), (60, 112, 128), (230, 140, 50), (90, 130, 80)]
FW = [(240, 200, 70), (230, 70, 80), (120, 200, 240), (160, 230, 120), (240, 140, 220)]

def me(c, x, foot, h, **kw): figure(c, x, foot, h, **ME, **kw)
def clamp01(v): return max(0.0, min(1.0, v))
def lerp(a, b, p): return a + (b - a) * p

# ---------------- Gordon, the sheepdog the size of the town hall ----------------
def shaggy(c, x, y, rx, ry, colr, light=1.0, n=26, tuft=.16, seed=0):
    """a fluffy ellipse: tufts round the edge, then the body"""
    for k in range(n):
        a = k * TAU / n + seed
        r = tuft * min(rx, ry) * (1 + .3 * math.sin(k * 2.7 + seed))
        ell(c, x + rx * .95 * math.cos(a), y + ry * .95 * math.sin(a), r, r); c.set_source_rgb(*col(col_scale(colr, .92), light)); c.fill()
    ell(c, x, y, rx, ry); shaded(c, colr, x - rx, x + rx, light)

def gordon(c, x, base, s, t=0.0, eyes="open", mouth="smile", shake=0.0, muffs=0, light=1.0, look=(0.0, 0.0), ears=0.0,
           body=True, house=None, pat_on=None):
    """front view, sitting. base = paws, s = unit; head top about base - 2.5 s.
    eyes: open/worried/happy/closed/wide. mouth: smile/frown/open/tongue. muffs: 0 none, 1 tiny, 2 big knitted.
    ears: 0 floppy, 1 flat (scared). house: (w,) puts our house on his head. Returns the head top y."""
    x = x + shake * math.sin(t * 46) * .025 * s
    hx, hy = x, base - 1.85 * s
    if body:
        shaggy(c, x, base - .75 * s, .95 * s, .8 * s, GREY, light, n=30, seed=.3)
        shaggy(c, x, base - .85 * s, .5 * s, .55 * s, WHITE, light, n=18, tuft=.2, seed=1.1)
        for sg in (-1, 1):   # front paws
            rrect(c, x + sg * .32 * s - .2 * s, base - .32 * s, .4 * s, .32 * s, .14 * s); shaded(c, WHITE, x + sg * .32 * s - .2 * s, x + sg * .32 * s + .2 * s, light)
            for k in range(3):
                c.new_path(); c.move_to(x + sg * .32 * s + (k - 1) * .09 * s, base - .02 * s); c.line_to(x + sg * .32 * s + (k - 1) * .09 * s, base - .12 * s)
                c.set_source_rgba(0, 0, 0, .25); c.set_line_width(.012 * s); c.stroke()
    # ears
    for sg in (-1, 1):
        c.save(); c.translate(hx + sg * .62 * s, hy - .28 * s); c.rotate(sg * (.25 + .9 * ears))
        ell(c, 0, .3 * s, .17 * s, .36 * s); shaded(c, GREY_D, -.17 * s, .17 * s, light)
        c.restore()
    shaggy(c, hx, hy, .72 * s, .62 * s, WHITE, light, n=28, seed=.7)
    # grey patches over the eyes, like a fringe
    for sg in (-1, 1):
        ell(c, hx + sg * .28 * s, hy - .16 * s, .26 * s, .2 * s); c.set_source_rgb(*col(col_scale(GREY, 1.05), light)); c.fill()
    for k in range(7):   # fringe tufts
        fx = hx + (k - 3) * .14 * s
        c.new_path(); c.move_to(fx - .08 * s, hy - .5 * s); c.line_to(fx + .02 * s, hy - .22 * s + .03 * s * (k % 2)); c.line_to(fx + .1 * s, hy - .48 * s); c.close_path()
        c.set_source_rgb(*col(col_scale(GREY, 1.1), light)); c.fill()
    dark = col((18, 18, 22))
    for sg in (-1, 1):
        ex, ey = hx + sg * .27 * s, hy - .1 * s
        c.new_path()
        if eyes in ("happy", "closed"):
            if eyes == "happy": c.arc(ex, ey + .03 * s, .07 * s, math.pi * 1.1, math.pi * 1.9)
            else: c.arc(ex, ey - .02 * s, .07 * s, .15 * math.pi, .85 * math.pi)
            c.set_source_rgb(*dark); c.set_line_width(.025 * s); c.stroke()
        else:
            r = (.12 if eyes == "wide" else .09) * s
            ell(c, ex, ey, r, r); c.set_source_rgb(1, 1, 1); c.fill()
            px, py = ex + look[0] * .4 * r, ey + look[1] * .4 * r
            ell(c, px, py, r * .62, r * .62); c.set_source_rgb(*dark); c.fill()
            ell(c, px + r * .2, py - r * .25, r * .2, r * .2); c.set_source_rgb(1, 1, 1); c.fill()
            if eyes == "worried":   # brows up in the middle
                c.new_path(); c.move_to(ex - sg * .02 * s, ey - .2 * s); c.line_to(ex + sg * .13 * s, ey - .13 * s)
                c.set_source_rgb(*dark); c.set_line_width(.025 * s); c.stroke()
                ell(c, ex + sg * .05 * s, ey + .14 * s, .02 * s, .035 * s); c.set_source_rgba(.6, .8, 1, .9); c.fill()   # a little tear
    # snout, nose, mouth
    ell(c, hx, hy + .22 * s, .3 * s, .2 * s); shaded(c, WHITE, hx - .3 * s, hx + .3 * s, light)
    ell(c, hx, hy + .12 * s, .13 * s, .09 * s); c.set_source_rgb(*dark); c.fill()
    ell(c, hx + .04 * s, hy + .09 * s, .035 * s, .02 * s); c.set_source_rgba(1, 1, 1, .5); c.fill()
    my = hy + .3 * s
    c.set_source_rgb(*dark); c.set_line_width(.02 * s)
    if mouth in ("smile", "tongue"):
        c.new_path(); c.arc(hx - .08 * s, my - .03 * s, .08 * s, .1 * math.pi, .9 * math.pi); c.stroke()
        c.new_path(); c.arc(hx + .08 * s, my - .03 * s, .08 * s, .1 * math.pi, .9 * math.pi); c.stroke()
        if mouth == "tongue":
            rrect(c, hx - .07 * s, my + .02 * s, .14 * s, .2 * s, .06 * s); c.set_source_rgb(*col((236, 110, 130), light)); c.fill()
    elif mouth == "frown":
        c.new_path(); c.arc(hx, my + .08 * s, .1 * s, 1.15 * math.pi, 1.85 * math.pi); c.stroke()
    elif mouth == "open":
        ell(c, hx, my + .03 * s, .08 * s, .07 * s); c.set_source_rgb(*col((90, 30, 40), light)); c.fill()
    # earmuffs
    if muffs == 1:
        ell(c, hx + .66 * s, hy - .12 * s, .025 * s, .025 * s); c.set_source_rgb(*col(PINK, light)); c.fill()
    elif muffs == 2:
        c.new_path(); c.arc(hx, hy - .1 * s, .72 * s, math.pi * 1.08, math.pi * 1.92); c.set_source_rgb(*col(PINK, light)); c.set_line_width(.08 * s); c.stroke()
        for sg in (-1, 1):
            mx, my2 = hx + sg * .7 * s, hy + .02 * s
            ell(c, mx, my2, .22 * s, .26 * s); shaded(c, PINK, mx - .22 * s, mx + .22 * s, light)
            for k in range(4):   # knitted rows
                c.new_path(); c.move_to(mx - .17 * s, my2 - .15 * s + k * .1 * s); c.line_to(mx + .17 * s, my2 - .15 * s + k * .1 * s)
                c.set_source_rgba(1, 1, 1, .3); c.set_line_width(.012 * s); c.stroke()
    top = hy - .72 * s
    if house:
        w = house
        house_front(c, x, top + .05 * s, w, light=light * .9)
    return top

def torch_beam(c, x, y, ang, L=1400, spread=.13, a=.35):
    c.new_path(); c.move_to(x, y)
    c.line_to(x + L * math.cos(ang - spread), y + L * math.sin(ang - spread)); c.line_to(x + L * math.cos(ang + spread), y + L * math.sin(ang + spread)); c.close_path()
    c.set_source_rgba(1, .96, .75, a); c.fill()

def tinsel(c, x, y, w, t, light=1.0):
    c.new_path()
    for k in range(25):
        px = x - w / 2 + k * w / 24; py = y + 22 * math.sin(k * .9 + t * 3) + 30 * math.sin(k / 24 * math.pi)
        (c.move_to if k == 0 else c.line_to)(px, py)
    c.set_source_rgb(*col((240, 196, 60), light)); c.set_line_width(26); c.stroke()
    for k in range(12):
        px = x - w / 2 + k * w / 11; py = y + 30 * math.sin(k / 11 * math.pi) + 22 * math.sin(k * 1.8 + t * 3)
        tw_ = .5 + .5 * math.sin(t * 7 + k)
        ell(c, px, py, 7, 7); c.set_source_rgba(1, 1, 1, .4 + .6 * tw_); c.fill()

def fw_box(c, x, y, w, light=1.0, lit=False, t=0.0):
    h = .7 * w
    rrect(c, x - w / 2, y - h, w, h, 10); shaded(c, (170, 46, 40), x - w / 2, x + w / 2, light)
    for k in range(4):   # stars on the box
        ell(c, x - .35 * w + k * .23 * w, y - .2 * h, .03 * w, .03 * w); c.set_source_rgb(*col((240, 200, 70), light)); c.fill()
    rrect(c, x - .38 * w, y - .85 * h, .76 * w, .42 * h, 6); c.set_source_rgb(*col((246, 236, 210), light)); c.fill()
    text_center(c, "BIG ONE", x, y - .52 * h, .17 * w, (196, 38, 34))
    c.new_path(); c.move_to(x + .3 * w, y - h); c.curve_to(x + .36 * w, y - h - 40, x + .44 * w, y - h - 30, x + .46 * w, y - h - 70)
    c.set_source_rgb(*col((60, 50, 40), light)); c.set_line_width(5); c.stroke()
    if lit:
        for k in range(8):
            a = k * TAU / 8 + t * 9; r = 18 + 10 * math.sin(t * 30 + k)
            c.new_path(); c.move_to(x + .46 * w, y - h - 70); c.line_to(x + .46 * w + r * math.cos(a), y - h - 70 + r * math.sin(a))
            c.set_source_rgb(1, .85, .3); c.set_line_width(4); c.stroke()

def shed(c, light=1.0):
    vgrad(c, 0, H, col_scale((96, 70, 50), light), col_scale((60, 44, 32), light))
    for k in range(12):
        c.rectangle(k * 92, 0, 4, 1700); c.set_source_rgba(0, 0, 0, .25); c.fill()
    c.rectangle(0, 1700, W, H - 1700); shaded(c, (70, 60, 50), 0, W, light, edge=False)
    c.rectangle(60, 820, 960, 30); shaded(c, (130, 96, 64), 60, 1020, light, edge=False)    # shelf
    for k, (px, ph, colr) in enumerate(((150, 140, (90, 110, 130)), (290, 90, (150, 140, 120)), (820, 120, (110, 130, 90)))):
        rrect(c, px - 50, 820 - ph, 100, ph, 10); shaded(c, colr, px - 50, px + 50, light)
    # a dusty window
    c.rectangle(640, 260, 300, 240); c.set_source_rgb(*col((40, 50, 74), light)); c.fill()
    c.rectangle(640, 260, 300, 240); c.set_source_rgb(*col((150, 120, 90), light)); c.set_line_width(16); c.stroke()

def garden_night(c, light=1.0):
    night_house(c, light)
    c.rectangle(0, 1620, W, H - 1620); shaded(c, (40, 70, 46), 0, W, light, edge=False)
    for k in range(9):   # fence
        c.rectangle(30 + k * 120, 1460, 60, 200); shaded(c, (90, 70, 56), 30 + k * 120, 90 + k * 120, light * .8)
    c.rectangle(0, 1500, W, 20); c.set_source_rgb(*col((80, 62, 50), light * .8)); c.fill()

def pink_sky(c, a):
    c.rectangle(0, 0, W, 1500); c.set_source_rgba(1, .45, .72, a); c.fill()

# ---------------- scenes ----------------
def s01_bg(c):
    street(c)
    board(c, 70, 200, 940, 960, [("PORT SOLACE - RULE #27", 86, 54, (120, 34, 30)), ("LETTING OFF", 240, 110, (25, 25, 28)),
                                 ("FIREWORKS", 400, 130, (25, 25, 28)), ("IS ILLEGAL", 640, 150, (196, 38, 34)),
                                 ("(EVEN SPARKLERS)", 820, 56, (90, 80, 70))], post=False, light=1.0)
    c.set_source_rgb(.2, .15, .1); c.set_line_width(8)
    for x in (200, 880): c.move_to(x, 200); c.line_to(x, 0)
    c.stroke()
def s01_dyn(c, t, T, st):
    me(c, 540, 1910, 470, eyes="narrow", mouth="line", armR=10, armL=10)

def s02_bg(c): night_house(c, .9)
def s02_dyn(c, t, T, st):
    go = at("02", "GORDON", 1) - .5; th = at("02", "TOWN") - .3
    p = ease(clamp01((t - go) / 1.0)) if t > go else 0
    gordon(c, 540, lerp(2700, 1720, p), 470, t, eyes="open", mouth="tongue", light=.85)
    c.rectangle(0, 1700, W, 220); shaded(c, (40, 44, 50), 0, W, .9, edge=False)
    for k, x in enumerate((170, 910)):
        figure(c, x, 1900, 300, coat=TOWNS[k + 1], hood=False, hair=(60, 40, 30), eyes="up" if p > .3 else "open", mouth="o" if p > .5 else "line", light=.85)
    if t > th: plate_sign(c, "ACTUAL SIZE: THE TOWN HALL", 540, 1840, 62, **SIGN)
    elif t > go: plate_sign(c, "GORDON (SHEEPDOG)", 540, 1840, 70, **SIGN)

def s03_bg(c): night_house(c, .8)
def s03_dyn(c, t, T, st):
    bg_ = at("03", "BANGS") - .2
    scared = t > bg_
    gordon(c, 560, 2330, 700, t, eyes="worried" if scared else "open", mouth="frown" if scared else "smile", shake=1.0 if scared else 0, ears=1.0 if scared else 0, look=(-.5, 0))
    if scared:
        p = clamp01((t - bg_) / .3)
        bang(c, 190, 420, 110 + 30 * p, "bang", t, size=46)
        plate_sign(c, "DOES NOT LIKE BANGS", 540, 300 if False else 1840, 76, **SIGN)

def s04_bg(c): night_house(c, .85)
def s04_dyn(c, t, T, st):
    fw = at("04", "FIREWORK") - .3; hi = at("04", "HIDES") - .3; pk = at("04", "PICK") - .3
    if t > fw: firework(c, 860, 360, 200, clamp01((t - fw) / 1.4), FW[1])
    if t < hi:
        house_front(c, 540, 1760, 420, light=.85)
    else:
        q = ease(clamp01((t - hi) / .8))
        gordon(c, 540, lerp(2500, 1880, q), 380, t, eyes="worried", mouth="frown", shake=1.0, ears=1.0, house=420, light=.85)
    if t > pk: plate_sign(c, "HE PICKS IT UP FIRST", 540, 1840, 72, **SIGN)

def s05_bg(c): town_hall(c)
def s05_dyn(c, t, T, st):
    tw_ = at("05", "TWENTY") - .3; si = at("05", "SIX") - .3; dr = at("05", "DRESSING") - .3
    ferret_sit(c, 380, 1780, 700, blink=(t % 2.5) < .12, chain_=True)
    if tw_ < t < si:
        rrect(c, 640, 420, 360, 200, 20); c.set_source_rgb(.98, .97, .94); c.fill()
        text_center(c, "2016", 820, 560, 120, (196, 38, 34))
        plate_sign(c, "ONE SPARKLER. 2016.", 540, 1840, 74, **SIGN)
    if t > si:
        rrect(c, 620, 380, 400, 300, 20); c.set_source_rgb(.98, .97, .94); c.fill()
        text_center(c, "6 WEEKS", 820, 500, 90, (196, 38, 34))
        text_center(c, "ON GORDON", 820, 620, 70, (40, 40, 44))
    if t > dr: plate_sign(c, "IN HIS DRESSING GOWN", 540, 1840, 74, **SIGN)

def s06_bg(c): harbour_night(c)
def s06_dyn(c, t, T, st):
    for k in range(4):
        x = 150 + k * 260
        figure(c, x, 1900 - 8 * (k % 2), 860, coat=TOWNS[k], hood=False, hair=[(60, 40, 30), (200, 200, 200), (180, 110, 50)][k % 3], eyes="narrow", mouth="tight", armR=150, armL=10, light=.85)
        if (t * 1.3 + k * .4) % 1.6 < 1.0: text_center(c, "shh", x + 60, 1900 - 860 - 60, 60, (240, 236, 220))
    plate_sign(c, "VERY QUIETLY", 540, 300, 90, **SIGN)

def s07_bg(c): harbour_night(c)
def s07_dyn(c, t, T, st):
    oo = at("07", "OOH") - .3; hi = at("07", "HIMSELF") - .3
    h = 1100; x = 540; u = h / 2.85
    for sg in (-1, 1):
        ang = -math.pi / 2 + sg * (.35 + .25 * math.sin(t * 2.2 + sg))
        torch_beam(c, x + sg * .75 * u, 1920 - 2.25 * u, ang)
    figure(c, x, 1920, h, **DEREK, eyes="up", mouth="o" if t > oo else "line", armR=150, armL=150)
    if t > oo: bubble(c, 820, 360, "ooh...", 100, tail=(-1, 1))
    if t > hi: plate_sign(c, "SAYS OOH. HIMSELF.", 540, 1840, 76, **SIGN)

def s08_bg(c): hall(c)
def s08_dyn(c, t, T, st):
    th = at("08", "THROWS") - .3; se = at("08", "SEVEN") - .3
    figure(c, 330, 1880, 1000, **MAG, eyes="happy", mouth="grin" if t > se else "o", armR=150 if t > th else 40, armL=10, glasses=True)
    if t > th:
        for k, num in enumerate((3, 22, 7, 45, 11)):
            p = clamp01((t - th - k * .12) / 1.2)
            bx = 520 + k * 110; by = lerp(1050, 380 + 60 * (k % 2), ease(p))
            if num == 7 and t > se:
                firework(c, bx, by, 220, ((t - se) % 1.3) / 1.3, FW[0]); firework(c, bx, by, 140, ((t - se + .5) % 1.3) / 1.3, FW[4])
            else: ball(c, bx, by, 50, num, colr=TOWNS[k])
    if t > se: plate_sign(c, "NUMBER 7: LOVELY", 540, 1840, 80, **SIGN)

def s09_bg(c): pub(c)
def s09_dyn(c, t, T, st):
    fl = at("09", "FLICK") - .3; bg_ = at("09", "BANGS") - .3; wh = at("09", "WHISPER") - .3
    off = t > fl and int(t / .45) % 2 == 1
    ron(c, 320, 1880, 920, eyes="happy", armR=95 if t > fl else 20)
    figure(c, 770, 1880, 920, **STEVE, eyes="narrow", mouth="o" if t > bg_ else "tight", armL=20)
    if off:
        c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, .05, .6); c.fill()
    if t > bg_ and int(t / .45) % 2 == 0:
        text_center(c, "bang", 890, 820, 44, (250, 236, 180))
    if t > wh: plate_sign(c, "BANGS: IN A WHISPER", 540, 300, 76, **SIGN)

def s10_bg(c): harbour_night(c)
def s10_dyn(c, t, T, st):
    go = at("10", "GORDON") - .5; wo = at("10", "WONDERFUL") - .3
    if t > go:
        q = ease(clamp01((t - go) / .8))
        gordon(c, 800, lerp(2600, 1600, q), 330, t, eyes="happy", mouth="tongue", body=True, light=.75)
    flap = math.sin(t * 9)
    gull(c, 400, 1180, 6.0, facing=1, hat=True, eye="angry", flap=flap, head_tilt=0)
    tinsel(c, 400, 900, 420, t)
    if t > wo: plate_sign(c, "GORDON: BIG FAN", 540, 1840, 80, **SIGN)
    else: plate_sign(c, "TINSEL. NO BANGS.", 540, 1840, 76, **SIGN)

def s11_bg(c): night_house(c, .9); house_front(c, 760, 1760, 520, light=.8)
def s11_dyn(c, t, T, st):
    me(c, 240, 1900, 900, eyes="narrow", mouth="tight", armR=10)
    pa = at("11", "PAT") - .5
    if t > pa:
        p = ease(clamp01((t - pa) / .5))
        pat(c, lerp(1300, 760, p), 1900, 960, eyes="happy", mouth="grin", armR=40)
        plate_sign(c, "AUNTIE PAT", 540, 300, 90, **SIGN)

def s12_bg(c): shed(c, .9)
def s12_dyn(c, t, T, st):
    bx = at("12", "BOX") - .3; ni = at("12", "NINETEEN") - .3
    pat(c, 300, 1900, 1000, eyes="happy", mouth="grin", armR=70)
    if t > bx:
        fw_box(c, 770, 1700, 400)
    if t > ni:
        rrect(c, 600, 560, 340, 180, 16); c.set_source_rgb(.98, .97, .94); c.fill()
        text_center(c, "1971", 770, 690, 110, (196, 38, 34))
        plate_sign(c, "SAVED SINCE 1971", 540, 1840, 80, **SIGN)

def s13_bg(c): garden_night(c, .85)
def s13_dyn(c, t, T, st):
    ca = at("13", "CARRIED") - .3; li = at("13", "LIT") - .3
    digital_clock(c, 860, 520, 260, "00:00")
    if t < li:
        p = clamp01((t - ca) / 2.5) if t > ca else 0
        x = lerp(260, 560, p)
        pat(c, x, 1900, 1080, eyes="happy", mouth="grin", armR=60, armL=60, step=math.sin(t * 7) * .3 if 0 < p < 1 else 0)
        fw_box(c, x, 1900 - 1080 * .4, 300)
    else:
        fw_box(c, 720, 1840, 340, lit=True, t=t)
        pat(c, 280, 1900, 1080, eyes="wide", mouth="grin", armR=40, armL=10)
        plate_sign(c, "LIT IT", 540, 300, 90, **SIGN)

def s14_bg(c): garden_night(c, .8)
def s14_dyn(c, t, T, st):
    wh = at("14", "WHOOSH") - .3; bg_ = at("14", "BANG") - .3; pk = at("14", "PINK") - .4
    if t > pk: pink_sky(c, .45 * ease(clamp01((t - pk) / .6)))
    if t > wh and t < bg_ + .2:
        p = clamp01((t - wh) / max(.3, bg_ - wh))
        c.new_path(); c.move_to(880, 1700); c.line_to(880, lerp(1700, 420, p)); c.set_source_rgba(1, .9, .6, .8); c.set_line_width(10); c.stroke()
    if t > bg_:
        for k in range(5):
            firework(c, 200 + k * 170, 300 + 140 * (k % 2), 260, clamp01((t - bg_ - k * .2) % 1.6 / 1.6), FW[k])
        if t < bg_ + 1.0: bang(c, 540, 600, 260, "BANG!", t)
    pat(c, 540, 1920, 1080, eyes="up", mouth="grin", armR=150, armL=150)
    if t > pk: plate_sign(c, "THE WHOLE SKY: PINK", 540, 1840, 76, **SIGN)

def s15_bg(c): night_house(c, .8)
def s15_dyn(c, t, T, st):
    ti = at("15", "TIPPED") - .3; go = at("15", "GORDON") - .4; sh = at("15", "SHAKING") - .3
    pink_sky(c, .25)
    c.save()
    tilt = .12 * math.sin(t * 2.5) if t > ti else 0
    c.translate(540, 1000); c.rotate(tilt); c.translate(-540, -1000)
    gordon(c, 540, 1900, 420, t, eyes="worried", mouth="frown", shake=1.0 if t > sh else .3, ears=1.0, house=440, light=.85)
    c.restore()
    if t > sh: plate_sign(c, "GORDON: SHAKING", 540, 300, 84, **SIGN)
    elif t > go: plate_sign(c, "OUR HOUSE: ON GORDON", 540, 300, 76, **SIGN)

def s16_bg(c): night_house(c, .8)
def s16_dyn(c, t, T, st):
    cl = at("16", "CLIMBED") - .3; ea = at("16", "EARMUFFS") - .3; ha = at("16", "HAIR") - .3
    pink_sky(c, .2)
    top = gordon(c, 540, 2120, 560, t, eyes="worried", mouth="frown", shake=.4, ears=0.3, muffs=1 if t > ea else 0, light=.85)
    p = ease(clamp01((t - cl) / 1.2)) if t > cl else 0
    pat(c, lerp(1000, 820, p), lerp(1500, top + 140, p), 300, eyes="happy", mouth="smile", armR=110, armL=20)
    if t > ea:   # a pointer to the tiny earmuffs
        c.new_path(); c.arc(540 + .66 * 560, 2120 - 1.85 * 560 - .12 * 560, 46, 0, TAU); c.set_source_rgb(*col((196, 38, 34))); c.set_line_width(6); c.stroke()
    if t > ha: plate_sign(c, "COVERED: ONE HAIR", 540, 300, 84, **SIGN)

def s17_bg(c): night_house(c, .85)
def s17_dyn(c, t, T, st):
    hu = at("17", "HUMMED") - .3; dn = at("17", "DOWN") - .4
    calm = t > hu + 1.2
    if t > dn: house_front(c, 210, 1760, 300, light=.85)
    top = gordon(c, 620, 1890, 400, t, eyes="closed" if calm else "worried", mouth="smile" if calm else "frown", shake=0 if calm else .4,
                 ears=0 if calm else .6, house=None if t > dn else 380, light=.85)
    pat(c, 760 if t > dn else 620, top + (40 if t > dn else -440), 280, eyes="closed", mouth="o", armR=10)
    if t > hu: notes(c, 780, top - 120 if t > dn else top - 500, t, n=4, s=60, colr=(240, 236, 220), spread=240)
    if t > dn: plate_sign(c, "HOUSE: PUT DOWN", 540, 1840 if False else 300, 84, **SIGN)

def s18_bg(c): night_house(c, .85)
def s18_dyn(c, t, T, st):
    lo = at("18", "LOVES") - .3; ha = at("18", "HATES") - .3
    fireworks(c, t, n=4, y0=120, y1=420, seed=2)
    gordon(c, 540, 1900, 440, t, eyes="happy" if t < ha else "worried", mouth="tongue" if t < ha else "frown", look=(0, -1), light=.85)
    if t > ha:
        bang(c, 880, 380, 110, "BANG", t, size=40)
        c.new_path(); c.move_to(780, 280); c.line_to(980, 480); c.move_to(980, 280); c.line_to(780, 480); c.set_source_rgb(*col((196, 38, 34))); c.set_line_width(14); c.stroke()
        plate_sign(c, "BANGS: NO", 540, 1840, 84, **SIGN)
    elif t > lo: plate_sign(c, "FIREWORKS: YES", 540, 1840, 84, **SIGN)

def s19_bg(c): night_house(c, .9)
def s19_dyn(c, t, T, st):
    kn = at("19", "KNITS") - .3; ba = at("19", "BANDSTAND") - .3; to = at("19", "TOGETHER") - .3
    fireworks(c, t, n=4, y0=120, y1=420, seed=5)
    big = t > kn
    top = gordon(c, 540, 1900, 430, t, eyes="happy", mouth="tongue", muffs=2 if big else 0, light=.9)
    pat(c, 610, top + 30, 230, eyes="happy", mouth="grin", armR=150 if t > to else 40)
    if t > to: plate_sign(c, "AND THEY WATCH TOGETHER", 540, 1840, 66, **SIGN)
    elif t > ba: plate_sign(c, "EARMUFFS: BANDSTAND SIZE", 540, 1840, 64, **SIGN)

S = {
 "r27_01": lambda: scene(s01_bg, s01_dyn, z=(1.0, 1.04, 540, 1000), rain=0.5, fog=0.2),
 "r27_02": lambda: scene(s02_bg, s02_dyn, z=(1.0, 1.03, 540, 1000), rain=0.2, fog=0.1),
 "r27_03": lambda: scene(s03_bg, s03_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0.1),
 "r27_04": lambda: scene(s04_bg, s04_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0.1),
 "r27_05": lambda: scene(s05_bg, s05_dyn, z=(1.0, 1.03, 540, 1000), rain=0.2, fog=0.1),
 "r27_06": lambda: scene(s06_bg, s06_dyn, z=(1.0, 1.04, 540, 1000), rain=0.3, fog=0.1),
 "r27_07": lambda: scene(s07_bg, s07_dyn, z=(1.0, 1.04, 540, 1000), rain=0.2, fog=0.1),
 "r27_08": lambda: scene(s08_bg, s08_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r27_09": lambda: scene(s09_bg, s09_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r27_10": lambda: scene(s10_bg, s10_dyn, z=(1.0, 1.03, 540, 1000), rain=0.2, fog=0.1),
 "r27_11": lambda: scene(s11_bg, s11_dyn, z=(1.0, 1.04, 540, 1000), rain=0.2, fog=0.1),
 "r27_12": lambda: scene(s12_bg, s12_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r27_13": lambda: scene(s13_bg, s13_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0.1),
 "r27_14": lambda: scene(s14_bg, s14_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r27_15": lambda: scene(s15_bg, s15_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0.1),
 "r27_16": lambda: scene(s16_bg, s16_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0.1),
 "r27_17": lambda: scene(s17_bg, s17_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0.1),
 "r27_18": lambda: scene(s18_bg, s18_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r27_19": lambda: scene(s19_bg, s19_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0.1),
 "r27_20": lambda: endcard("RULE #27", ["NEVER LET OFF", "A FIREWORK"]),
}
LAST = CAPS.pop("r27_20")
SOUND = {"rain_default": 0.0, "waves_default": 0.0, "drone": 0.2,
         "rain": {"r27_01": 0.3, "r27_05": 0.2, "r27_06": 0.2, "r27_20": 0.5},
         "waves": {"r27_06": 0.4, "r27_07": 0.3, "r27_10": 0.4},
         "hits": [("r27_02", at("02", "TOWN"), 60, .5, 2, "thud"),
                  ("r27_03", at("03", "BANGS"), 40, .4, 2.5, "thud"),
                  ("r27_04", at("04", "FIREWORK"), 0, .3, 0, "whoosh"), ("r27_04", at("04", "PICK"), 220, .25, 3, "boing"),
                  ("r27_05", at("05", "DRESSING"), 300, .25, 3, "boing"),
                  ("r27_07", at("07", "HIMSELF"), 1318, .16, 2, "bell"),
                  ("r27_08", at("08", "SEVEN"), 1318, .16, 2, "bell"),
                  ("r27_09", at("09", "WHISPER"), 220, .25, 3, "boing"),
                  ("r27_10", at("10", "WONDERFUL"), 1318, .16, 2, "bell"),
                  ("r27_13", at("13", "LIT"), 0, .3, 0, "whoosh"),
                  ("r27_14", at("14", "WHOOSH"), 0, .3, 0, "whoosh"), ("r27_14", at("14", "BANG"), 40, .6, 2.5, "thud"),
                  ("r27_15", at("15", "TIPPED"), 60, .5, 2, "thud"),
                  ("r27_16", at("16", "HAIR"), 300, .25, 3, "boing"),
                  ("r27_17", at("17", "DOWN"), 60, .4, 2, "thud"),
                  ("r27_19", at("19", "TOGETHER"), 988, .16, 2, "bell"),
                  ("r27_20", 0.0, 40, .4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview":
        ids = [f"r27_{a}" for a in sys.argv[2].split(",")] if len(sys.argv) > 2 else None
        at_ = tuple(float(a) for a in sys.argv[3].split(",")) if len(sys.argv) > 3 else (0.3, 0.85)
        preview(S, DUR, ids=ids, name=f"sheet_{EPN}", caps=CAPS, at=at_)
    else: render_episode(EPN, S, DUR, "Port Solace - Rule 27 - The Fireworks.mp4", SOUND, caps=CAPS)
