import sys, json; sys.path.insert(0, "/home/claude/ep")
import kit
from kit import *
_MIX = kit.mix_audio
from ep_r3 import DEREK, street
from ep_r4 import MAG, hall
from ep_r5 import ferret_sit, town_hall
from ep_r6 import ron, STEVE, pub
from ep_r8 import stan
from ep_r16 import ell, plate_sign, lounge, window, window_bars, night_house, house_front
from ep_r17 import harbour_night
from ep_r21 import firework, zzz, mantel_clock, dong
from ep_r24 import shout_lines
from ep_r25 import bay, prom_front, prom_night, lamp_post, digital_clock, fireworks, townsfolk
kit.mix_audio = _MIX   # keep the standard mixer
import caps as CAP

EPN = "r26"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
PAD = {"20": 1.8, "02": 0.6, "03": 0.7, "04": 0.7, "05": 0.7, "06": 0.5, "07": 0.7, "08": 0.7, "09": 0.6, "10": 0.6, "11": 0.6,
       "12": 0.7, "13": 0.8, "14": 0.8, "15": 0.8, "16": 0.7, "17": 0.8, "18": 0.8, "19": 1.0}
DUR = {f"{EPN}_{k:02d}": VO[f"{EPN}_{k:02d}"] + PAD.get(f"{k:02d}", 0.35) for k in range(1, 21)}
RED = {"illegal", "trevor", "cockerel", "lighthouse", "crows", "ear", "sparkly", "hat", "own", "pardon", "everything", "stamps",
       "first", "class", "louder", "poking", "ninety", "three", "eye", "noticed", "stan", "sixty", "snores", "orange", "window",
       "biggest", "yawns", "dawn", "midnight", "roof", "bells", "himself", "armchair", "miss"}
CAPS = CAP.build(EPN, "scripts_r26.json", RED)
def at(k, word, n=0):
    """when the nth use of a word is spoken in line k"""
    return [w[1] for w in CAPS[f"r26_{k}"] if w[0].strip(".,?!'") == word.upper()][n]

TAU = 2 * math.pi
BODY = (176, 84, 42)       # Trevor's rusty body
BODY_D = (120, 52, 30)
HACK = (232, 152, 52)      # golden neck feathers
HEAD = (206, 98, 44)
COMB = (222, 40, 40)
BEAKC = (242, 194, 64)
TAIL1, TAIL2 = (28, 64, 58), (40, 40, 52)
GOLD = (240, 196, 60)      # the sparkly hat, the one bright accent
ME = dict(coat=(60, 112, 128), hood=False, hair=(60, 40, 30))
SIGN = dict(bg=(246, 236, 210), fg=(196, 38, 34))
TOWNS = [(196, 48, 44), (122, 66, 142), (40, 54, 96), (60, 112, 128), (230, 140, 50), (90, 130, 80)]
FW = [(240, 200, 70), (230, 70, 80), (120, 200, 240), (160, 230, 120), (240, 140, 220)]

def me(c, x, foot, h, **kw): figure(c, x, foot, h, **ME, **kw)
def clamp01(v): return max(0.0, min(1.0, v))
def lerp(a, b, p): return a + (b - a) * p

# ---------------- Trevor, the cockerel the size of the lighthouse ----------------
def trevor_head(c, hx, hy, s, facing=1, beak=0.0, eyes="open", look=(0.0, 0.0), light=1.0, lid=0.0):
    """head centred at (hx, hy), s = Trevor's body size. Returns the beak tip."""
    f = facing
    hr = .2 * s
    # comb: four red lobes
    for k in range(4):
        cx = hx + f * (-.1 + k * .07) * s; cy = hy - hr * .85 - (.05 if k in (1, 2) else .02) * s
        ell(c, cx, cy, .055 * s, .08 * s); shaded(c, COMB, cx - .06 * s, cx + .06 * s, light)
    ell(c, hx, hy, hr, hr * .95); shaded(c, HEAD, hx - hr, hx + hr, light)
    # beak
    bkx, bky = hx + f * .17 * s, hy + .02 * s
    L = .17 * s; o = beak * .12 * s
    c.new_path(); c.move_to(bkx - f * .02 * s, bky - .05 * s); c.line_to(bkx + f * L, bky - o * .45); c.line_to(bkx - f * .02 * s, bky); c.close_path(); shaded(c, BEAKC, bkx - L, bkx + L, light)
    c.new_path(); c.move_to(bkx - f * .02 * s, bky + .005 * s); c.line_to(bkx + f * L * .88, bky + o); c.line_to(bkx - f * .02 * s, bky + .045 * s); c.close_path(); shaded(c, col_scale(BEAKC, .82), bkx - L, bkx + L, light)
    if beak > .2:
        c.new_path(); c.move_to(bkx, bky - .01 * s); c.line_to(bkx + f * L * .7, bky + o * .2); c.line_to(bkx, bky + .03 * s); c.close_path(); c.set_source_rgb(*col((150, 40, 50), light)); c.fill()
    # wattle
    wx, wy = hx + f * .1 * s, hy + .14 * s + o * .6
    ell(c, wx, wy, .045 * s, .08 * s); shaded(c, COMB, wx - .05 * s, wx + .05 * s, light)
    # big orange eye
    ex, ey = hx + f * .06 * s, hy - .05 * s
    dark = col((20, 18, 16))
    er = (.08 if eyes == "wide" else .065) * s
    if eyes in ("happy", "closed"):
        c.new_path()
        if eyes == "happy": c.arc(ex, ey + .02 * s, .045 * s, math.pi * 1.1, math.pi * 1.9)
        else: c.arc(ex, ey - .01 * s, .045 * s, .15 * math.pi, .85 * math.pi)
        c.set_source_rgb(*dark); c.set_line_width(.018 * s); c.stroke()
    else:
        ell(c, ex, ey, er, er); c.set_source_rgb(*col((246, 140, 40), light)); c.fill()
        px, py = ex + (f * .15 + look[0] * .35) * er, ey + look[1] * .35 * er
        ell(c, px, py, er * .42, er * .42); c.set_source_rgb(*dark); c.fill()
        ell(c, px + er * .15, py - er * .18, er * .14, er * .14); c.set_source_rgb(1, 1, 1); c.fill()
        if lid > 0:   # sleepy lid coming down
            c.save(); ell(c, ex, ey, er * 1.02, er * 1.02); c.clip()
            c.rectangle(ex - er * 1.2, ey - er * 1.2, er * 2.4, er * 2.2 * lid); c.set_source_rgb(*col(HEAD, light * .85)); c.fill()
            c.restore()
            c.new_path(); c.move_to(ex - er, ey - er + 2 * er * lid); c.line_to(ex + er, ey - er + 2 * er * lid); c.set_source_rgb(*dark); c.set_line_width(.012 * s); c.stroke()
    return (bkx + f * L, bky)

def trevor(c, x, y, s, facing=1, beak=0.0, eyes="open", wings=0.0, puff=1.0, look=(0.0, 0.0), light=1.0, legs=True, lid=0.0, head_dy=0.0):
    """body centred at (x, y), s = body size. Feet at y + .7 s, comb top at about y - .95 s. Returns beak tip."""
    f = facing
    rx, ry = .5 * s * puff, .4 * s * puff
    if legs:
        for dx in (-.12, .1):
            lx = x + dx * s
            c.new_path(); c.move_to(lx, y + .3 * s); c.line_to(lx, y + .7 * s); c.set_source_rgb(*col(BEAKC, light * .9)); c.set_line_width(.05 * s); c.stroke()
            c.new_path()
            for a in (-.6, 0, .6):
                c.move_to(lx, y + .7 * s); c.line_to(lx + .12 * s * math.sin(a + f * .4), y + .72 * s)
            c.set_line_width(.035 * s); c.stroke()
    # tall sickle tail feathers
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k, (dx, hh, colr) in enumerate(((.3, .75, TAIL2), (.42, .9, TAIL1), (.55, .8, TAIL2), (.66, .6, TAIL1))):
        bx, by = x - f * .3 * s, y - .1 * s
        c.new_path(); c.move_to(bx, by)
        c.curve_to(bx - f * dx * .4 * s, by - hh * s, bx - f * dx * 1.3 * s, by - hh * s, bx - f * (dx + .3) * s, by - (hh * .25) * s)
        c.set_source_rgb(*col(colr, light)); c.set_line_width(.09 * s); c.stroke()
        c.new_path(); c.move_to(bx, by)
        c.curve_to(bx - f * dx * .4 * s, by - hh * s, bx - f * dx * 1.3 * s, by - hh * s, bx - f * (dx + .3) * s, by - (hh * .25) * s)
        c.set_source_rgba(*col((90, 150, 130), light), .35); c.set_line_width(.025 * s); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    # body
    ell(c, x, y, rx, ry); shaded(c, BODY, x - rx, x + rx, light)
    # wing
    c.save(); c.translate(x - f * .05 * s, y - .08 * s * puff); c.rotate(-f * wings * 1.1)
    ell(c, -f * .1 * s, .06 * s, .32 * s, .17 * s); shaded(c, BODY_D, -.42 * s, .3 * s, light)
    for k in range(3):
        c.new_path(); c.move_to(-f * (.08 + .1 * k) * s, .12 * s); c.line_to(-f * (.16 + .1 * k) * s, .21 * s)
        c.set_source_rgba(*col((60, 30, 20), light), .6); c.set_line_width(.014 * s); c.stroke()
    c.restore()
    # golden neck feathers
    hx, hy = x + f * .32 * s, y - .5 * s * puff + head_dy * s
    nx, ny = x + f * .26 * s, (y - .18 * s * puff + hy) / 2 + .04 * s
    ell(c, nx, ny, .2 * s, .26 * s); shaded(c, HACK, nx - .2 * s, nx + .2 * s, light)
    for k in range(5):
        c.new_path(); c.move_to(nx - .14 * s + k * .07 * s, ny + .05 * s); c.line_to(nx - .12 * s + k * .07 * s, ny + .22 * s)
        c.set_source_rgba(*col((190, 110, 30), light), .7); c.set_line_width(.012 * s); c.stroke()
    return trevor_head(c, hx, hy, s, facing=f, beak=beak, eyes=eyes, look=look, light=light, lid=lid)

# ---------------- props ----------------
def sparkly_hat(c, x, foot, h, t=0.0, light=1.0, tilt=0.0):
    u = h / 2.85; headT = foot - 2.85 * u
    c.save(); c.translate(x, headT + .05 * u); c.rotate(tilt)
    c.new_path(); c.move_to(-.3 * u, 0); c.line_to(0, -.85 * u); c.line_to(.3 * u, 0); c.close_path(); shaded(c, GOLD, -.3 * u, .3 * u, light)
    for k in range(9):
        px = math.sin(k * 2.1) * .18 * u * (1 - (k % 4) / 5); py = -(.1 + (k % 4) * .17) * u
        tw_ = .5 + .5 * math.sin(t * 6 + k * 1.7)
        ell(c, px, py, .03 * u, .03 * u); c.set_source_rgba(1, 1, 1, .4 + .6 * tw_); c.fill()
    ell(c, 0, -.88 * u, .08 * u, .08 * u); c.set_source_rgb(*col((230, 60, 80), light)); c.fill()
    c.rectangle(-.31 * u, -.05 * u, .62 * u, .07 * u); c.set_source_rgb(*col((196, 38, 34), light)); c.fill()
    c.restore()

def armchair(c, x, base, w, light=1.0, back=True, front=True):
    """big green armchair; back first, then sit someone with foot at base - .05 w, then front"""
    if back:
        rrect(c, x - .5 * w, base - 1.4 * w, w, 1.15 * w, .16 * w); shaded(c, (70, 110, 80), x - .5 * w, x + .5 * w, light)
        for k in range(3):
            ell(c, x - .25 * w + k * .25 * w, base - 1.15 * w, .02 * w, .02 * w); c.set_source_rgba(0, 0, 0, .25); c.fill()
    if front:
        rrect(c, x - .5 * w, base - .5 * w, w, .5 * w, .08 * w); shaded(c, (60, 98, 70), x - .5 * w, x + .5 * w, light)
        for sg in (-1, 1):
            rrect(c, x + sg * .5 * w - .14 * w, base - .72 * w, .28 * w, .72 * w, .1 * w); shaded(c, (76, 118, 86), x + sg * .5 * w - .14 * w, x + sg * .5 * w + .14 * w, light)
        for sg in (-1, 1):
            c.rectangle(x + sg * .5 * w - .06 * w, base, .12 * w, .06 * w); c.set_source_rgb(*col((60, 40, 30), light)); c.fill()

def stan_chair(c, x, base, w, t=0.0, eyes="closed", mouth="line", hat=False, head_down=0.0, armR=10, armL=10, light=1.0, snore=False):
    """Grandad Stan sitting in his armchair"""
    armchair(c, x, base, w, light, front=False)
    h = 1.5 * w
    foot = base - .3 * w
    stan(c, x, foot, h, eyes=eyes, mouth=mouth, head_down=head_down, armR=armR, armL=armL, light=light, gap=mouth == "grin")
    if hat: sparkly_hat(c, x, foot, h, t, light, tilt=-.15 + .3 * head_down)
    armchair(c, x, base, w, light, back=False)
    u = h / 2.85
    if snore: zzz(c, x + .5 * u, foot - 2.9 * u, 120, t)
    return foot, h

def stamp1(c, x, y, w):
    h = 1.2 * w
    c.rectangle(x - w / 2, y - h / 2, w, h); c.set_source_rgb(.98, .97, .92); c.fill()
    c.rectangle(x - .38 * w, y - .4 * h, .76 * w, .8 * h); c.set_source_rgb(*col((196, 38, 34))); c.fill()
    text_center(c, "1ST", x, y + .14 * h, .36 * w, (255, 246, 230))
    c.set_source_rgba(.4, .4, .4, .8)
    for k in range(7):
        for (px, py) in ((x - w / 2 + k * w / 6, y - h / 2), (x - w / 2 + k * w / 6, y + h / 2)):
            ell(c, px, py, w * .04, w * .04); c.fill()

def tea(c, x, y, s, t=0.0, steam=True):
    rrect(c, x - .5 * s, y - .6 * s, s, .8 * s, .12 * s); shaded(c, (240, 236, 226), x - .5 * s, x + .5 * s)
    c.new_path(); c.arc(x + .5 * s, y - .25 * s, .2 * s, -math.pi / 2, math.pi / 2); c.set_source_rgb(*col((220, 214, 204))); c.set_line_width(.08 * s); c.stroke()
    if steam:
        for k in range(2):
            p = (t * .6 + k / 2) % 1
            c.new_path(); c.move_to(x - .15 * s + k * .3 * s, y - .7 * s - p * .6 * s); c.rel_curve_to(.1 * s, -.1 * s, -.1 * s, -.2 * s, 0, -.3 * s)
            c.set_source_rgba(1, 1, 1, .5 * (1 - p)); c.set_line_width(5); c.stroke()

def crow_text(c, x, y, size, t, t0, a=1.0):
    if t < t0: return
    p = clamp01((t - t0) / .4)
    text_center(c, "COCK-A-DOODLE-DOO!", x, y, size * (.6 + .4 * ease(p)), (250, 236, 180), alpha=a)

def sun_bubble(c, x, y, r):
    """thought bubble with a sunrise and 5AM"""
    for k, (dx, dy, rr) in enumerate(((-.9, 1.25, .1), (-.7, 1.0, .16))):
        ell(c, x + dx * r, y + dy * r, rr * r, rr * r); c.set_source_rgb(1, 1, 1); c.fill()
    ell(c, x, y, r, r * .75); c.set_source_rgb(1, 1, 1); c.fill()
    c.save(); ell(c, x, y, r * .88, r * .64); c.clip()
    vgrad(c, y - r, y + r, (250, 170, 90), (255, 220, 150))
    ell(c, x, y + .25 * r, .3 * r, .3 * r); c.set_source_rgb(*col((250, 200, 60))); c.fill()
    c.rectangle(x - r, y + .25 * r, 2 * r, r); c.set_source_rgb(*col((70, 110, 130))); c.fill()
    c.restore()
    text_center(c, "05:00", x, y - .2 * r, .36 * r, (120, 40, 30))

def lounge_room(c, light=1.0, win=(560, 300, 420, 520), sky_=(20, 26, 44)):
    lounge(c, light)
    x, y, w, h = win
    window(c, x, y, w, h, sky_=sky_, light=light)

# ---------------- scenes ----------------
def s01_bg(c):
    street(c)
    board(c, 70, 200, 940, 960, [("PORT SOLACE - RULE #26", 86, 54, (120, 34, 30)), ("FALLING ASLEEP", 220, 100, (25, 25, 28)),
                                 ("BEFORE MIDNIGHT", 340, 92, (25, 25, 28)), ("ON NEW YEAR'S EVE", 460, 84, (25, 25, 28)),
                                 ("IS ILLEGAL", 660, 140, (196, 38, 34)), ("(EVEN FOR A MINUTE)", 820, 52, (90, 80, 70))], post=False, light=1.0)
    c.set_source_rgb(.2, .15, .1); c.set_line_width(8)
    for x in (200, 880): c.move_to(x, 200); c.line_to(x, 0)
    c.stroke()
def s01_dyn(c, t, T, st):
    blink = (t % 1.6) < .25
    me(c, 540, 1910, 470, eyes="closed" if blink else "narrow", mouth="line", armR=10, armL=10)

def s02_bg(c): bay(c, horizon=1150, night=True)
def s02_dyn(c, t, T, st):
    tr = at("02", "TREVOR", 1) - .4; lh = at("02", "LIGHTHOUSE") - .3
    lighthouse(c, 250, 1640, 1350, dim=.7)
    p = ease(clamp01((t - tr + .4) / 1.0)) if t > tr - .4 else 0
    s = 820
    trevor(c, 740, lerp(2300, 1640 - .7 * s, p), s, facing=-1, eyes="open", look=(-.4, 0), light=.85)
    prom_front(c, 1640, night=True)
    for k, x in enumerate((180, 900)):
        figure(c, x, 1900, 280, coat=TOWNS[k + 1], hood=False, hair=(60, 40, 30), eyes="up" if p > .3 else "open", mouth="o" if p > .5 else "line", light=.8)
    if t > lh: plate_sign(c, "ACTUAL SIZE: THE LIGHTHOUSE", 540, 1840, 64, **SIGN)
    elif t > tr: plate_sign(c, "TREVOR (COCKEREL)", 540, 1840, 70, **SIGN)

def s03_bg(c):
    lounge_room(c, .85, win=(560, 260, 440, 560))
def s03_dyn(c, t, T, st):
    hd = at("03", "HEAD") - .4; cr = at("03", "CROWS") - .3; ea = at("03", "EAR") - .3
    figure(c, 300, 1900, 1100, coat=TOWNS[4], hood=False, hair=(180, 110, 50), eyes="closed" if t < cr else "wide", mouth="line" if t < cr else "o",
           head_down=.25 if t < cr else 0, armL=10 if t < cr else 120, armR=10 if t < cr else 120, light=.85)
    if t < cr: zzz(c, 420, 760, 120, t)
    if t > hd:
        q = ease(clamp01((t - hd) / .6))
        beak = clamp01((t - cr) / .15) if t > cr else 0
        tip = trevor_head(c, lerp(1250, 760, q), 600, 900, facing=-1, beak=beak, eyes="wide" if t > cr else "open", look=(-.5, .3))
        if t > cr:
            shout_lines(c, tip[0], tip[1], -1, t, r0=60, r1=240)
            crow_text(c, 540, 1060, 100, t, cr)
    if t > ea: plate_sign(c, "RIGHT IN YOUR EAR", 540, 1840, 80, **SIGN)

def s04_bg(c): prom_night(c)
def s04_dyn(c, t, T, st):
    ow = at("04", "OWN") - .3; sp = at("04", "SPARKLY") - .3
    fireworks(c, t, n=3, y0=120, y1=520, seed=1)
    trevor(c, 1060, 880, 700, facing=-1, eyes="narrow" if False else "open", look=(-.6, .4), light=.6)
    prom_front(c, 1520, night=True)
    lamp_post(c, 120, 1560, 560)
    h = 820; x = 520
    figure(c, x, 1900, h, coat=TOWNS[2], hood=False, hair=(200, 200, 200), eyes="wide", mouth="o", armR=70, armL=10, light=.95)
    if t > sp: sparkly_hat(c, x, 1900, h, t)
    n = 10 - int(t / .6)
    bubble(c, 540, 300, f"{max(1, n)}...", 110, tail=(-1, 1))
    if t > sp: plate_sign(c, "IN A SPARKLY HAT", 540, 1840, 80, **SIGN)
    elif t > ow: plate_sign(c, "ON YOUR OWN", 540, 1840, 80, **SIGN)

def s05_bg(c): town_hall(c)
def s05_dyn(c, t, T, st):
    tw_ = at("05", "TWENTY") - .3; pa = at("05", "PARDON") - .3
    ferret_sit(c, 380, 1780, 700, blink=(t % 2.5) < .12, chain_=True)
    if t > tw_ and t < pa:
        rrect(c, 640, 420, 360, 200, 20); c.set_source_rgb(.98, .97, .94); c.fill()
        text_center(c, "2019", 820, 560, 120, (196, 38, 34))
        plate_sign(c, "23:58, 2019", 540, 1840, 80, **SIGN)
    if t > pa:
        bubble(c, 720, 520, "PARDON?", 110, tail=(-1, 1))
        for k in range(3):   # ringing ear lines
            p = (t * 1.2 + k / 3) % 1
            c.new_path(); c.arc(300, 900, 80 + 120 * p, math.pi * .8, math.pi * 1.2); c.set_source_rgba(1, 1, .8, .8 * (1 - p)); c.set_line_width(8); c.stroke()
        plate_sign(c, "STILL RINGING", 540, 1840, 80, **SIGN)

def s06_bg(c): harbour_night(c)
def s06_dyn(c, t, T, st):
    for k in range(4):
        x = 150 + k * 260
        figure(c, x, 1900 - 8 * (k % 2), 860, coat=TOWNS[k], hood=False, hair=[(60, 40, 30), (200, 200, 200), (180, 110, 50)][k % 3], eyes="wide", mouth="tight", armR=40, light=.85)
        tea(c, x + 130, 1900 - 860 * .55, 80, t)
    plate_sign(c, "STAYING AWAKE", 540, 300, 90, **SIGN)

def s07_bg(c): street(c)
def s07_dyn(c, t, T, st):
    stp = at("07", "STAMPS") - .3; fi = at("07", "FIRST") - .3
    h = 1100; x = 540
    figure(c, x, 1920, h, **DEREK, eyes="closed" if t < stp else "wide", mouth="tight", armR=150 if t < stp + .3 else 10, armL=150 if t < stp + .3 else 10)
    if t > stp:
        u = h / 2.85; headT = 1920 - 2.85 * u
        for sg in (-1, 1):
            stamp1(c, x + sg * .16 * u, headT + .3 * u, .22 * u)
            ell(c, x + sg * .16 * u, headT + .32 * u, .05 * u, .05 * u); c.set_source_rgb(.1, .1, .12); c.fill()
    if t > fi: plate_sign(c, "FIRST CLASS", 540, 300, 90, **SIGN)

def s08_bg(c): hall(c)
def s08_dyn(c, t, T, st):
    l1 = at("08", "LOUDER", 0) - .3; l2 = at("08", "LOUDER", 1) - .3; l3 = at("08", "LOUDER", 2) - .3
    lvl = 0 if t < l1 else 1 if t < l2 else 2 if t < l3 else 3
    figure(c, 330, 1880, 1000, **MAG, eyes="narrow" if lvl < 2 else "closed", mouth="shout" if lvl else "o", armR=60 + 25 * lvl, armL=10, glasses=True)
    sizes = [60, 80, 104, 132]
    bubble(c, 640 if lvl < 3 else 560, 420, ["LEGS ELEVEN!", "TWO LITTLE DUCKS!", "KELLY'S EYE!", "HOUSE!!"][lvl], sizes[lvl], tail=(-1, 1))
    if lvl: shout_lines(c, 470, 1880 - 1000 * .8, 1, t, r0=120, r1=200 + 60 * lvl)
    if lvl == 3: plate_sign(c, "11:59 PM. STILL GOING", 540, 1840, 70, **SIGN)

def s09_bg(c): pub(c)
def s09_dyn(c, t, T, st):
    po = at("09", "POKING", 0) - .3; si = at("09", "SINCE") - .3
    turn = int(t / .7) % 2 if t > po else 0
    ron(c, 320, 1880, 920, eyes="closed" if turn == 1 else "wide", armR=95 if turn == 0 and t > po else 20)
    figure(c, 770, 1880, 920, **STEVE, eyes="closed" if turn == 0 and t > po else "wide", mouth="tight", armL=95 if turn == 1 else 20)
    if t > po:
        px = 545 + (-1 if turn else 1) * 60
        text_center(c, "POKE", px, 900, 70, (250, 236, 180))
    if t > si: plate_sign(c, "POKING SINCE 1993", 540, 300, 84, **SIGN)

def s10_bg(c): harbour_night(c)
def s10_dyn(c, t, T, st):
    st_ = at("10", "STANDING") - .3; ey = at("10", "EYE") - .3; no = at("10", "NOTICED") - .5
    if t > ey - .5:   # Trevor walks past behind, looking the other way
        q = clamp01((t - ey + .5) / 3.0)
        trevor(c, lerp(1400, 860, q), 820, 640, facing=1, eyes="open", look=(.6, 0), light=.7)
    gull(c, 540, 1180, 6.2, facing=1, hat=True, eye="angry" if t > ey else "narrow", head_tilt=0)
    if t < ey: zzz(c, 720, 700, 110, t)
    if t > no: plate_sign(c, "TREVOR: NEVER NOTICED", 540, 1840, 74, **SIGN)
    elif t > ey: plate_sign(c, "ONE EYE OPEN", 540, 1840, 80, **SIGN)
    elif t > st_: plate_sign(c, "ASLEEP. STANDING UP.", 540, 1840, 74, **SIGN)

def s11_bg(c): night_house(c, .9); house_front(c, 760, 1760, 520, light=.8)
def s11_dyn(c, t, T, st):
    me(c, 240, 1900, 900, eyes="narrow", mouth="tight", armR=10)
    sn = at("11", "STAN") - .4
    if t > sn:
        p = ease(clamp01((t - sn) / .5))
        stan(c, lerp(1300, 760, p), 1900, 980, eyes="happy", mouth="grin", armR=40)
        plate_sign(c, "GRANDAD STAN", 540, 300, 90, **SIGN)

def s12_bg(c): lounge_room(c, .9, win=(600, 300, 400, 460))
def s12_dyn(c, t, T, st):
    ha = at("12", "HALF") - .3; ev = at("12", "EVERY") - .3; si = at("12", "SIXTY") - .3
    asleep = t > ha + .5
    mantel_clock(c, 300, 500, 150, "20:30" if t < si else "20:30")
    stan_chair(c, 560, 1900, 620, t, eyes="closed" if asleep else "open", mouth="line", head_down=.3 if asleep else 0, snore=asleep)
    if t > si:
        rrect(c, 640, 860, 380, 200, 16); c.set_source_rgb(.98, .97, .94); c.fill()
        text_center(c, "60 YEARS", 830, 990, 90, (196, 38, 34))
    if t > ev: plate_sign(c, "EVERY NIGHT. 8:30 PM.", 540, 1840, 74, **SIGN)

def s13_bg(c): lounge_room(c, .8, win=(600, 300, 400, 460))
def s13_dyn(c, t, T, st):
    cl = at("13", "CLOSE") - .3; ch = at("13", "CHIN") - .3; sn = at("13", "SNORES") - .3
    mantel_clock(c, 300, 500, 150, "23:57")
    hd = .35 * clamp01((t - ch) / .6) if t > ch else 0
    stan_chair(c, 560, 1900, 620, t, eyes="closed" if t > cl else "narrow", mouth="o" if t > sn else "line", head_down=hd, snore=t > sn)
    if t > sn: plate_sign(c, "23:57. SNORING.", 540, 1840, 80, **SIGN)
    else: plate_sign(c, "3 MINUTES TO MIDNIGHT", 540, 1840, 70, **SIGN)

def s14_bg(c): lounge_room(c, .75, win=(560, 260, 440, 600))
def s14_dyn(c, t, T, st):
    ey = at("14", "EYE") - .4; wi = at("14", "WINDOW") - .3
    mantel_clock(c, 300, 500, 150, "23:58")
    if t > ey:
        q = ease(clamp01((t - ey) / .5))
        c.save(); c.rectangle(560, 260, 440, 600); c.clip()
        trevor_head(c, lerp(1000, 880, q), 660, 2200, facing=-1, eyes="open", look=(-.6, .5))
        c.restore()
        window_bars(c, 560, 260, 440, 600, light=.75)
    stan_chair(c, 380, 1900, 560, t, eyes="closed", mouth="o", head_down=.35, snore=True, light=.8)
    if t > wi: plate_sign(c, "BIG. ORANGE. EYE.", 540, 1840, 80, **SIGN)

def s15_bg(c): night_house(c, .85)
def s15_dyn(c, t, T, st):
    br = at("15", "BREATH") - .4; op = at("15", "BEAK") - .4; ya = at("15", "YAWNS") - .3
    house_front(c, 300, 1760, 420, light=.8)
    puff = 1.0 + .25 * clamp01((t - br) / 1.5) if t > br else 1.0
    if t > ya: puff = lerp(1.25, 1.0, clamp01((t - ya) / .5))
    beak = clamp01((t - op) / .4) * .5 if t > op else 0
    if t > ya: beak = 1.0
    eyes = "wide" if t < ya else "closed"
    trevor(c, 760, 1200, 700, facing=-1, beak=beak, eyes=eyes, puff=puff, look=(-.5, .4), light=.85)
    if t > ya:
        text_center(c, "...yawn", 600, 560, 90, (240, 236, 220))
        plate_sign(c, "NOT A CROW. A YAWN.", 540, 300, 80, **SIGN)
    elif t > br: plate_sign(c, "THE BIGGEST BREATH", 540, 300, 80, **SIGN)

def s16_bg(c): night_house(c, .85)
def s16_dyn(c, t, T, st):
    da = at("16", "DAWN") - .3; mi = at("16", "MIDNIGHT") - .3
    house_front(c, 260, 1760, 400, light=.8)
    lid = .2 + .5 * clamp01(t / T)
    trevor(c, 760, 1200, 700, facing=-1, eyes="open", lid=lid, look=(-.3, .3), light=.85, head_dy=.03 * clamp01(t / T))
    if t > da: sun_bubble(c, 380, 520, 230)
    if t > mi: plate_sign(c, "AWAKE AT MIDNIGHT: NEVER", 540, 1840, 66, **SIGN)
    elif t > da: plate_sign(c, "UP AT DAWN", 540, 1840, 80, **SIGN)

def s17_bg(c): night_house(c, .85)
def s17_dyn(c, t, T, st):
    ro = at("17", "ROOF") - .3; be = at("17", "BELLS") - .3; sn = at("17", "SNORING") - .3
    base = 1760; w = 560; hx = 540
    house_front(c, hx, base, w, light=.8)
    roof_y = base - 1.25 * w
    trevor(c, hx, roof_y + 60, 520, facing=-1, eyes="closed", legs=False, head_dy=.18, light=.8)
    zzz(c, hx - 150, roof_y - 160, 160, t)
    if t > be:
        dong(c, 830, 500, 90, t, be)
    if t > sn: plate_sign(c, "SNORING: LOUDER THAN STAN", 540, 300, 66, **SIGN)
    elif t > ro: plate_sign(c, "ASLEEP ON OUR ROOF", 540, 300, 76, **SIGN)

def s18_bg(c): lounge_room(c, .9, win=(600, 280, 400, 460))
def s18_dyn(c, t, T, st):
    wo = at("18", "WOKE") - .3; sp = at("18", "SPARKLY") - .3; co = at("18", "COUNTDOWN") - .3; ar = at("18", "ARMCHAIR") - .3
    c.save(); c.rectangle(600, 280, 400, 460); c.clip()
    if t > co: fireworks(c, t, n=3, y0=330, y1=640, seed=3)
    c.restore()
    window_bars(c, 600, 280, 400, 460, light=.9)
    mantel_clock(c, 300, 500, 150, "00:00" if t > co + 1.6 else "23:59")
    awake = t > wo
    stan_chair(c, 560, 1900, 620, t, eyes="open" if awake else "closed", mouth="grin" if t > co else "o", head_down=0 if awake else .35, hat=t > sp,
               armR=150 if t > co else 20, armL=10, snore=not awake)
    if t > co:
        n = 3 - int((t - co) / .55)
        bubble(c, 330, 780, f"{n}..." if n > 0 else "HAPPY NEW YEAR!", 90 if n > 0 else 70, tail=(1, 1))
    if t > ar: plate_sign(c, "FROM HIS ARMCHAIR", 540, 1840, 80, **SIGN)
    elif t > co: plate_sign(c, "STAN DOES THE COUNTDOWN", 540, 1840, 68, **SIGN)

def s19_bg(c): night_house(c, .9)
def s19_dyn(c, t, T, st):
    up = at("19", "UP") - .3; mi = at("19", "MISS") - .3
    fireworks(c, t, n=4, y0=120, y1=560, seed=5)
    base = 1760; w = 560; hx = 540
    house_front(c, hx, base, w, light=.85)
    roof_y = base - 1.25 * w
    awake = t > mi
    trevor(c, hx, roof_y + 60, 520, facing=-1, eyes="happy" if awake else "closed", legs=False, head_dy=0 if awake else .18, beak=.6 if awake else 0, light=.85)
    if not awake: zzz(c, hx - 150, roof_y - 160, 140, t)
    stan(c, 870, 1900, 640, eyes="happy", mouth="grin", armR=150 if awake else 40, armL=10)
    sparkly_hat(c, 870, 1900, 640, t)
    tea(c, 870 - 130, 1900 - 640 * .55, 70, t)
    digital_clock(c, 200, 1500, 240, "00:00" if awake else "23:59")
    if awake: plate_sign(c, "WAKE UP, TREVOR!", 540, 300, 84, **SIGN)
    elif t > up: plate_sign(c, "STAN: STAYS UP", 540, 300, 84, **SIGN)

S = {
 "r26_01": lambda: scene(s01_bg, s01_dyn, z=(1.0, 1.04, 540, 1000), rain=0.5, fog=0.2),
 "r26_02": lambda: scene(s02_bg, s02_dyn, z=(1.0, 1.03, 540, 1000), rain=0.2, fog=0.1),
 "r26_03": lambda: scene(s03_bg, s03_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r26_04": lambda: scene(s04_bg, s04_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0.1),
 "r26_05": lambda: scene(s05_bg, s05_dyn, z=(1.0, 1.03, 540, 1000), rain=0.2, fog=0.1),
 "r26_06": lambda: scene(s06_bg, s06_dyn, z=(1.0, 1.04, 540, 1000), rain=0.3, fog=0.1),
 "r26_07": lambda: scene(s07_bg, s07_dyn, z=(1.0, 1.04, 540, 1000), rain=0.3, fog=0.1),
 "r26_08": lambda: scene(s08_bg, s08_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r26_09": lambda: scene(s09_bg, s09_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r26_10": lambda: scene(s10_bg, s10_dyn, z=(1.0, 1.03, 540, 1000), rain=0.2, fog=0.1),
 "r26_11": lambda: scene(s11_bg, s11_dyn, z=(1.0, 1.04, 540, 1000), rain=0.2, fog=0.1),
 "r26_12": lambda: scene(s12_bg, s12_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r26_13": lambda: scene(s13_bg, s13_dyn, z=(1.0, 1.05, 540, 1100), rain=0, fog=0),
 "r26_14": lambda: scene(s14_bg, s14_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r26_15": lambda: scene(s15_bg, s15_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0.1),
 "r26_16": lambda: scene(s16_bg, s16_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0.1),
 "r26_17": lambda: scene(s17_bg, s17_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0.1),
 "r26_18": lambda: scene(s18_bg, s18_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r26_19": lambda: scene(s19_bg, s19_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0.1),
 "r26_20": lambda: endcard("RULE #26", ["NEVER NOD OFF", "BEFORE MIDNIGHT"]),
}
LAST = CAPS.pop("r26_20")
SOUND = {"rain_default": 0.0, "waves_default": 0.0, "drone": 0.2,
         "rain": {"r26_01": 0.3, "r26_06": 0.2, "r26_07": 0.3, "r26_20": 0.5},
         "waves": {"r26_02": 0.5, "r26_06": 0.4, "r26_10": 0.4},
         "hits": [("r26_02", at("02", "LIGHTHOUSE"), 60, .5, 2, "thud"),
                  ("r26_03", at("03", "CROWS"), 0, .3, 0, "whoosh"), ("r26_03", at("03", "EAR"), 220, .25, 3, "boing"),
                  ("r26_04", at("04", "SPARKLY"), 1318, .16, 2, "bell"),
                  ("r26_05", at("05", "PARDON"), 300, .25, 3, "boing"),
                  ("r26_07", at("07", "STAMPS"), 220, .25, 3, "boing"), ("r26_07", at("07", "CLASS"), 1318, .16, 2, "bell"),
                  ("r26_08", at("08", "LOUDER", 2), 300, .25, 3, "boing"),
                  ("r26_09", at("09", "POKING", 0), 220, .25, 3, "boing"),
                  ("r26_10", at("10", "NOTICED"), 1318, .16, 2, "bell"),
                  ("r26_13", at("13", "SNORES"), 220, .25, 3, "boing"),
                  ("r26_14", at("14", "EYE"), 40, .6, 2.5, "thud"),
                  ("r26_15", at("15", "YAWNS"), 300, .25, 3, "boing"),
                  ("r26_17", at("17", "BELLS"), 988, .4, 2, "bell"),
                  ("r26_18", at("18", "COUNTDOWN"), 1318, .16, 2, "bell"),
                  ("r26_19", at("19", "MISS"), 988, .16, 2, "bell"),
                  ("r26_20", 0.0, 40, .4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview":
        ids = [f"r26_{a}" for a in sys.argv[2].split(",")] if len(sys.argv) > 2 else None
        at_ = tuple(float(a) for a in sys.argv[3].split(",")) if len(sys.argv) > 3 else (0.3, 0.85)
        preview(S, DUR, ids=ids, name=f"sheet_{EPN}", caps=CAPS, at=at_)
    else: render_episode(EPN, S, DUR, "Port Solace - Rule 26 - The Countdown.mp4", SOUND, caps=CAPS)
