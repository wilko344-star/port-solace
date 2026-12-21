import sys, json; sys.path.insert(0, "/home/claude/ep")
import kit
from kit import *
from ep_r2 import harbour_day, hand_pos
from ep_r3 import DEREK, street
from ep_r4 import MAG
from ep_r5 import ferret_sit, town_hall
from ep_r6 import ron, STEVE
from ep_r10 import MUM
from ep_r16 import ell, plate_sign, xmas_tree, lounge, house_front, window, window_bars, night_house
from ep_r17 import jumper_lights, calendar, ferry, harbour_night
import caps as CAP

EPN = "r18"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
PAD = {"19": 1.8, "02": 0.6, "03": 0.6, "04": 0.7, "05": 0.7, "07": 0.6, "08": 0.7, "10": 0.6, "12": 0.8, "13": 0.8, "14": 0.7, "15": 0.8, "16": 0.9, "17": 0.8, "18": 1.0}
DUR = {f"{EPN}_{k:02d}": VO[f"{EPN}_{k:02d}"] + PAD.get(f"{k:02d}", 0.35) for k in range(1, 20)}
RED = {"illegal", "bernard", "glow-worm", "glowworm", "bus", "only", "glows", "night", "november", "easter", "coat", "paints", "lovely", "candle", "ninety-eight", "ninetyeight", "mum", "forty", "aeroplanes", "test", "second", "bright", "sunglasses", "woke", "furiously", "slippers", "pink", "ladder", "brigade", "star", "big"}
CAPS = CAP.build(EPN, "scripts_r18.json", RED)
def at(k, word, n=0):
    """when the nth use of a word is spoken in line k"""
    return [w[1] for w in CAPS[f"r18_{k}"] if w[0].strip(".,?!") == word.upper()][n]

TAU = 2 * math.pi
WORM = (178, 196, 120)
BELLY = (214, 222, 160)
GLOWC = (210, 255, 120)
PINK = (250, 150, 190)
ME = dict(coat=(60, 112, 128), hood=False, hair=(60, 40, 30))
BULBS = [(250, 214, 80), (240, 90, 80), (120, 200, 250), (90, 220, 120)]

def mix(a, b, p): return tuple(int(a[i] + (b[i] - a[i]) * p) for i in range(3))

def halo(c, x, y, r, colr, a):
    g = cairo.RadialGradient(x, y, 1, x, y, r)
    g.add_color_stop_rgba(0, colr[0] / 255, colr[1] / 255, colr[2] / 255, a); g.add_color_stop_rgba(1, colr[0] / 255, colr[1] / 255, colr[2] / 255, 0)
    c.new_path(); c.arc(x, y, r, 0, TAU); c.set_source(g); c.fill()

# ---------------- Bernard, the glow-worm the size of a bus ----------------
def worm(c, x, base, L, t=0.0, facing=1, eyes="open", mouth="line", look=(0, 0), glow=0.6, pink=0.0, light=1.0, crawl=1.0, brows=None, rear=0.0):
    """Bernard. x = middle of his body, base = ground, L = length nose to tail."""
    n = 7; r = .1 * L
    body = mix(WORM, PINK, pink); gc = mix(GLOWC, PINK, pink)
    segs = []
    for k in range(n):
        u = k / (n - 1)                      # 0 = tail, 1 = just behind head
        sx = x + facing * (-.45 * L + u * .72 * L)
        hump = .55 * r * max(0, math.sin(u * math.pi * 2 - t * 3 * crawl)) * crawl
        rr = r * (.75 + .25 * math.sin(u * math.pi))
        lift = rear * .55 * L * max(0, (u - .45) / .55) ** 2
        segs.append((sx, base - rr - hump - lift, rr))
    # glow round the whole body
    if glow > 0:
        halo(c, x, base - .25 * L, .75 * L, gc, .35 * glow)
    for k, (sx, sy, rr) in enumerate(segs):
        ell(c, sx, sy, rr * 1.05, rr); shaded(c, body, sx - rr, sx + rr, light)
        c.new_path(); c.arc(sx, sy, rr * .7, .2 * math.pi, .8 * math.pi); c.set_source_rgba(0, 0, 0, .15); c.set_line_width(max(2, rr * .06)); c.stroke()
        # stubby feet
        for sg in (-1, 1):
            ell(c, sx + sg * rr * .4, base - rr * .08, rr * .18, rr * .1); c.set_source_rgb(*col(col_scale(body, .7), light)); c.fill()
    # glowing tail
    tx, ty, tr = segs[0]
    pulse = .8 + .2 * math.sin(t * 4)
    if glow > 0: halo(c, tx, ty, tr * 3.2, gc, .8 * glow * pulse)
    ell(c, tx, ty, tr * 1.05, tr); c.set_source_rgb(*col(mix(body, gc, min(1, glow * 1.3)), max(light, .6 + .6 * glow))); c.fill()
    # head
    hx = x + facing * .38 * L; hy = base - 1.55 * r - .12 * r * math.sin(t * 2) - rear * .72 * L
    hr = 1.35 * r
    if rear > 0:   # neck joining the front segment to the raised head
        fx, fy, fr = segs[-1]
        for j in range(1, 6):
            u = j / 6
            nx = fx + (hx - fx) * u; ny = fy + (hy + .5 * hr - fy) * u
            ell(c, nx, ny, fr * 1.02, fr * .95); shaded(c, body, nx - fr, nx + fr, light)
    ell(c, hx, hy, hr, hr * .95); shaded(c, body, hx - hr, hx + hr, light * 1.05)
    ell(c, hx + facing * .1 * hr, hy + .45 * hr, hr * .6, hr * .35); shaded(c, mix(BELLY, PINK, pink * .6), hx - .6 * hr, hx + .6 * hr, light, edge=False)
    # antennae
    for sg in (-1, 1):
        ax0, ay0 = hx + sg * .35 * hr, hy - .85 * hr
        ax1, ay1 = ax0 + sg * .3 * hr + .05 * hr * math.sin(t * 3 + sg), ay0 - .7 * hr
        c.new_path(); c.move_to(ax0, ay0); c.curve_to(ax0, ay0 - .3 * hr, ax1, ay1 + .2 * hr, ax1, ay1); c.set_source_rgb(*col(col_scale(body, .6), light)); c.set_line_width(max(3, .07 * hr)); c.stroke()
        if glow > 0: halo(c, ax1, ay1, .3 * hr, gc, .7 * glow)
        ell(c, ax1, ay1, .1 * hr, .1 * hr); c.set_source_rgb(*col(gc, max(light, .9))); c.fill()
    # eyes
    for sg in (-1, 1):
        ex, ey = hx + sg * .38 * hr + facing * .08 * hr, hy - .15 * hr
        if eyes in ("closed", "happy"):
            c.new_path(); c.set_source_rgb(.1, .08, .06); c.set_line_width(max(3, .07 * hr))
            if eyes == "happy": c.arc(ex, ey + .05 * hr, .17 * hr, math.pi * 1.1, math.pi * 1.9)
            else: c.arc(ex, ey - .05 * hr, .17 * hr, .1 * math.pi, .9 * math.pi)
            c.stroke(); continue
        er = (.26 if eyes == "wide" else .22) * hr
        ell(c, ex, ey, er, er * 1.1); c.set_source_rgb(*col((250, 250, 244), max(light, .8))); c.fill()
        pr = er * (.45 if eyes == "wide" else .58)
        ell(c, ex + look[0] * er * .4, ey + look[1] * er * .4, pr, pr); c.set_source_rgb(.06, .05, .05); c.fill()
        ell(c, ex + look[0] * er * .4 + pr * .35, ey + look[1] * er * .4 - pr * .35, pr * .3, pr * .3); c.set_source_rgb(1, 1, 1); c.fill()
        if eyes == "narrow":
            c.rectangle(ex - er * 1.1, ey - er * 1.3, er * 2.2, er * 1.0); c.set_source_rgb(*col(body, light)); c.fill()
        if eyes == "angry" or brows == "angry":
            c.new_path(); c.move_to(ex - sg * .3 * hr, ey - .4 * hr); c.line_to(ex + sg * .15 * hr, ey - .25 * hr); c.set_source_rgb(.15, .12, .08); c.set_line_width(max(4, .08 * hr)); c.stroke()
    # mouth
    mx, my = hx + facing * .1 * hr, hy + .42 * hr
    c.new_path(); c.set_source_rgb(.2, .12, .08); c.set_line_width(max(3, .06 * hr))
    if mouth == "smile": c.arc(mx, my - .12 * hr, .25 * hr, .2 * math.pi, .8 * math.pi); c.stroke()
    elif mouth == "frown": c.arc(mx, my + .18 * hr, .2 * hr, 1.2 * math.pi, 1.8 * math.pi); c.stroke()
    elif mouth == "o": ell(c, mx, my, .1 * hr, .12 * hr); c.set_source_rgb(.3, .1, .1); c.fill()
    else: c.move_to(mx - .15 * hr, my); c.line_to(mx + .15 * hr, my); c.stroke()
    if pink > .3:
        for sg in (-1, 1):
            ell(c, hx + sg * .62 * hr, hy + .2 * hr, .14 * hr, .09 * hr); c.set_source_rgba(.95, .4, .55, .6 * pink); c.fill()
    return hx, hy, hr

# ---------------- props ----------------
def me(c, x, foot, h, **kw): figure(c, x, foot, h, **ME, **kw)

def mum(c, x, foot, h, slippers=False, **kw):
    figure(c, x, foot, h, **MUM, **kw)
    if slippers:
        u = h / 2.85
        for sg in (-1, 1):
            ell(c, x + sg * .28 * u, foot - .04 * u, .26 * u, .1 * u); shaded(c, (240, 150, 190), x + sg * .28 * u - .26 * u, x + sg * .28 * u + .26 * u)
            ell(c, x + sg * .28 * u + .12 * u, foot - .14 * u, .08 * u, .06 * u); c.set_source_rgb(1, 1, 1); c.fill()

def bulb_string(c, x0, y0, x1, y1, n, t=0.0, on=True, sag=40, r=10, seed=0, painted=False):
    c.new_path(); c.move_to(x0, y0); c.curve_to(x0 + (x1 - x0) / 3, y0 + sag, x0 + 2 * (x1 - x0) / 3, y1 + sag, x1, y1)
    c.set_source_rgba(.1, .1, .1, .7 if not painted else .0); c.set_line_width(3); c.stroke()
    for k in range(n):
        u = (k + .5) / n
        bx = (1 - u) ** 3 * x0 + 3 * (1 - u) ** 2 * u * (x0 + (x1 - x0) / 3) + 3 * (1 - u) * u * u * (x0 + 2 * (x1 - x0) / 3) + u ** 3 * x1
        by = (1 - u) ** 3 * y0 + 3 * (1 - u) ** 2 * u * (y0 + sag) + 3 * (1 - u) * u * u * (y1 + sag) + u ** 3 * y1 + r
        cc = BULBS[(k + seed) % 4]
        lit = on and math.sin(t * 4 + k * 1.9 + seed) > -.5
        if lit: halo(c, bx, by, r * 3.2, cc, .7)
        if painted:
            c.new_path(); c.arc(bx, by, r, 0, TAU); c.set_source_rgb(*col(cc, .9)); c.fill()
            c.new_path(); c.arc(bx - r * .3, by - r * .3, r * .5, 0, TAU); c.set_source_rgba(1, 1, 1, .25); c.fill()
        else:
            ell(c, bx, by, r * .75, r); c.set_source_rgb(*col(cc, 1.0 if lit else .4)); c.fill()

def light_house(c, x, base, w, t, on=1.0, light=1.0):
    """our house, covered in forty thousand fairy lights"""
    house_front(c, x, base, w, light=light, glow=.6 + .4 * on)
    if on <= 0: return
    rows = [(base - .8 * w, base - .8 * w), (base - .55 * w, base - .55 * w), (base - .3 * w, base - .3 * w), (base - .05 * w, base - .05 * w)]
    for k, (ya, yb) in enumerate(rows):
        bulb_string(c, x - w / 2, ya, x + w / 2, yb, 12, t, on=True, sag=18, r=max(6, .016 * w), seed=k)
    # roof edges
    for k in range(14):
        u = k / 13
        for sg in (-1, 1):
            bx = x + sg * (u * (w / 2 + 40)); by = base - 1.25 * w + u * .45 * w
            cc = BULBS[(k + (sg > 0)) % 4]
            if math.sin(t * 4 + k * 2.3 + sg) > -.4: halo(c, bx, by, .05 * w, cc, .7)
            ell(c, bx, by, .012 * w, .016 * w); c.set_source_rgb(*col(cc)); c.fill()

def plane(c, x, y, s, t=0.0):
    c.save(); c.translate(x, y); c.rotate(.12)
    ell(c, 0, 0, s, .14 * s); shaded(c, (210, 214, 222), -s, s)
    c.new_path(); c.move_to(-.1 * s, 0); c.line_to(-.45 * s, .6 * s); c.line_to(-.25 * s, .6 * s); c.line_to(.2 * s, 0); c.close_path(); shaded(c, (170, 176, 188), -.45 * s, .2 * s)
    c.new_path(); c.move_to(-.8 * s, -.05 * s); c.line_to(-1.0 * s, -.45 * s); c.line_to(-.85 * s, -.45 * s); c.line_to(-.6 * s, -.05 * s); c.close_path(); shaded(c, (196, 38, 34), -1.0 * s, -.6 * s)
    for k in range(6): ell(c, -.4 * s + k * .17 * s, -.03 * s, .03 * s, .03 * s); c.set_source_rgb(.2, .25, .35); c.fill()
    halo(c, .95 * s, .03 * s, .3 * s, (255, 250, 220), .9)
    c.restore()

def candle(c, x, y, h, lit=False, t=0.0):
    c.rectangle(x - .12 * h, y - h, .24 * h, h); shaded(c, (240, 232, 210), x - .12 * h, x + .12 * h)
    c.new_path(); c.move_to(x, y - h); c.line_to(x, y - 1.12 * h); c.set_source_rgb(.1, .1, .1); c.set_line_width(4); c.stroke()

def socket(c, x, y, s, on=False):
    rrect(c, x - s / 2, y - s / 2, s, s, s * .12); shaded(c, (240, 238, 230), x - s / 2, x + s / 2)
    c.rectangle(x - .3 * s, y - .25 * s, .1 * s, .2 * s); c.set_source_rgb(.2, .2, .2); c.fill()
    c.rectangle(x + .2 * s, y - .25 * s, .1 * s, .2 * s); c.set_source_rgb(.2, .2, .2); c.fill()
    # switch
    rrect(c, x - .1 * s, y + .05 * s, .2 * s, .3 * s, 4); c.set_source_rgb(*col((196, 38, 34) if on else (200, 200, 196))); c.fill()

def sunglasses(c, x, y, w):
    for sg in (-1, 1):
        rrect(c, x + sg * .28 * w - .24 * w, y - .14 * w, .48 * w, .3 * w, .1 * w); c.set_source_rgb(.06, .06, .08); c.fill()
    c.rectangle(x - .08 * w, y - .06 * w, .16 * w, .05 * w); c.set_source_rgb(.06, .06, .08); c.fill()

def cave(c, x, base, w, h, light=1.0):
    c.new_path(); c.move_to(x - w / 2, base); c.curve_to(x - w / 2, base - h * 1.2, x + w / 2, base - h * 1.2, x + w / 2, base); c.close_path(); c.set_source_rgb(*col((10, 10, 14), light)); c.fill()

def fire_engine(c, x, base, w, light=1.0, ladder_ang=-.9):
    c.rectangle(x - w / 2, base - .3 * w, w, .22 * w); shaded(c, (200, 36, 36), x - w / 2, x + w / 2, light)
    c.rectangle(x + .18 * w, base - .42 * w, .3 * w, .14 * w); shaded(c, (200, 36, 36), x + .18 * w, x + .48 * w, light)
    c.rectangle(x + .24 * w, base - .4 * w, .18 * w, .08 * w); c.set_source_rgb(*col((150, 190, 220), light)); c.fill()
    for wx in (-.32, .3):
        ell(c, x + wx * w, base - .08 * w, .08 * w, .08 * w); c.set_source_rgb(.1, .1, .1); c.fill()
        ell(c, x + wx * w, base - .08 * w, .035 * w, .035 * w); c.set_source_rgb(.6, .6, .6); c.fill()
    c.save(); c.translate(x - .3 * w, base - .32 * w); c.rotate(ladder_ang)
    L = 1.5 * w
    for yy in (-.03 * w, .03 * w):
        c.rectangle(0, yy - 5, L, 10); c.set_source_rgb(*col((210, 210, 214), light)); c.fill()
    for k in range(14):
        c.rectangle(k * L / 14 + 10, -.03 * w, 6, .06 * w); c.set_source_rgb(*col((210, 210, 214), light)); c.fill()
    c.restore()

def big_tree(c, x, base, h, t, star=False):
    xmas_tree(c, x, base, h, t)
    if star:   # cover the little gold star
        sx, sy = x, base - .9 * h
        ell(c, sx, sy, .06 * h, .06 * h); c.set_source_rgb(*col((52, 110, 66))); c.fill()

def garden(c, light=1.0):
    vgrad(c, 0, 1700, col_scale((20, 26, 50), light), col_scale((50, 56, 90), light))
    rng = np.random.default_rng(18)
    for _ in range(50):
        sx, sy = rng.uniform(0, W), rng.uniform(0, 800); ell(c, sx, sy, 2.5, 2.5); c.set_source_rgba(1, 1, 1, rng.uniform(.3, .8)); c.fill()
    c.rectangle(0, 1700, W, 220); shaded(c, (60, 84, 60), 0, W, .7 * light, edge=False)

# ---------------- scenes ----------------
def s01_bg(c):
    street(c)
    board(c, 90, 230, 900, 900, [("PORT SOLACE - RULE #18", 90, 54, (120, 34, 30)), ("CHRISTMAS LIGHTS", 230, 110, (25, 25, 28)), ("BEFORE CHRISTMAS EVE", 370, 80, (25, 25, 28)), ("ARE ILLEGAL", 560, 140, (196, 38, 34)), ("(EVEN ONE BULB)", 720, 58, (90, 80, 70))], post=False, light=1.0)
    c.set_source_rgb(.2, .15, .1); c.set_line_width(8)
    for x in (200, 880): c.move_to(x, 230); c.line_to(x, 0)
    c.stroke()
def s01_dyn(c, t, T, st):
    xmas_tree(c, 870, 1900, 520, t, lights=False)
    me(c, 330, 1900, 600, eyes="open" if (t % 2.2) > .12 else "closed", mouth="line", armR=40)
    hx, hy = hand_pos(330, 1900, 600, 40, 1)
    bulb_string(c, hx, hy, hx + 260, hy + 20, 5, t, on=False, sag=60, r=12)

def s02_bg(c): street(c)
def s02_dyn(c, t, T, st):
    be = at("02", "BERNARD", 1) - .3
    p = ease(min(1, max(0, (t - be) / 1.6)))
    worm(c, 1700 - 1160 * p, 1880, 1050, t, facing=-1, eyes="open", mouth="line", glow=.4, crawl=1 - .7 * (p >= 1), look=(-.3, .2), rear=.35 * p)
    if t > at("02", "BUS") - .2:
        plate_sign(c, "ACTUAL SIZE: BUS", 540, 420, 80, bg=(246, 236, 210), fg=(196, 38, 34))

def s03_bg(c):
    harbour_night(c)
def s03_dyn(c, t, T, st):
    cave(c, 900, 1150, 240, 120)
    lv = at("03", "LIVES") - .2
    if t > lv:
        halo(c, 900, 1100, 220, GLOWC, .5 + .15 * math.sin(t * 3))
        for sg in (-1, 1):
            ell(c, 900 + sg * 30, 1090, 14, 16); c.set_source_rgb(.95, 1, .8); c.fill()
    on = at("03", "ONLY") - .3
    if t > on:
        worm(c, 520, 1880, 820, t, facing=1, eyes="narrow", mouth="line", glow=.9, light=.75, crawl=.2)
        plate_sign(c, "LIGHTS ALLOWED: 1", 540, 330, 80, bg=(246, 236, 210), fg=(196, 38, 34))

def s04_dyn(c, t, T, st):
    night_house(c, .9)
    house_front(c, 540, 1760, 600, glow=.5)
    li = at("04", "LIGHT") - .2; be = at("04", "BERNARD") - .4; gl = at("04", "GLOWS") - .2
    if t > li:   # one fairy light in the window
        halo(c, 640, 1350, 50, (240, 90, 80), .8); ell(c, 640, 1350, 9, 12); c.set_source_rgb(*col((240, 90, 80))); c.fill()
    if t > be:
        p = ease(min(1, (t - be) / 1.2))
        worm(c, 1500 - 600 * p, 1900, 900, t, facing=-1, eyes="narrow" if t > gl else "open", mouth="line", glow=.5 + .7 * (t > gl), light=.8, crawl=1 - p * .9, look=(-.6, .3))
    if t > at("04", "NIGHT") - .2:
        plate_sign(c, "ALL NIGHT", 540, 380, 90, bg=(246, 236, 210), fg=(196, 38, 34))

def s05_bg(c): town_hall(c)
def s05_dyn(c, t, T, st):
    c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, .12, .55); c.fill()
    worm(c, 640, 1000, 620, t, facing=-1, eyes="narrow", mouth="line", glow=1.0, light=.8, crawl=0, look=(-.5, .6))
    ferret_sit(c, 300, 1890, 360, blink=False, chain_=True)
    for sg in (-1, 1):
        ell(c, 300 + sg * 42, 1890 - 1.06 * 360, 20, 8); c.set_source_rgba(.3, .2, .35, .55); c.fill()
    if t > at("05", "NOVEMBER") - .2: calendar(c, 800, 1400, "NOV", 3, 240)
    if t > at("05", "EASTER") - .2:
        rrect(c, 560, 1700, 480, 120, 20); c.set_source_rgb(.98, .97, .94); c.fill()
        text_center(c, "AWAKE TILL EASTER", 800, 1782, 56, (196, 38, 34))

def s06_bg(c):
    street(c)
    c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, .15, .5); c.fill()
def s06_dyn(c, t, T, st):
    co = at("06", "COAT") - .3
    figure(c, 540, 1900, 1000, **DEREK, eyes="narrow", mouth="tight", armL=12, armR=12)
    jumper_lights(c, 540, 1900, 1000, t, on=t > co)
    if t > co:
        halo(c, 540, 1300, 380, (250, 214, 80), .25)
        plate_sign(c, "NOTHING TO SEE", 540, 330, 80, bg=(246, 236, 210), fg=(196, 38, 34))

def s07_dyn(c, t, T, st):
    lounge(c, .9)
    window(c, 380, 200, 600, 700, sky_=(20, 26, 44))
    window_bars(c, 380, 200, 600, 700)
    pa = at("07", "PAINTS") - .2
    if t > pa:
        n = min(10, int((t - pa) * 4) + 1)
        bulb_string(c, 400, 260, 960, 260, 10, t, on=False, sag=60, r=16, painted=True)
        c.save(); c.rectangle(380, 200, 600, 700); c.clip()
        c.rectangle(400 + n * 56, 250, 600, 120); c.set_source_rgb(*col((20, 26, 44))); c.fill(); c.restore()
        window_bars(c, 380, 200, 600, 700)
    hx, hy = hand_pos(330, 1900, 900, 150 + 10 * math.sin(t * 5), 1)
    figure(c, 330, 1900, 900, **MAG, eyes="happy", mouth="smile", armR=150 + 10 * math.sin(t * 5))
    c.new_path(); c.move_to(hx, hy); c.line_to(hx + 60, hy - 90); c.set_source_rgb(*col((150, 100, 60))); c.set_line_width(14); c.stroke()
    ell(c, hx + 66, hy - 100, 14, 18); c.set_source_rgb(*col((240, 90, 80))); c.fill()
    if t > at("07", "LOVELY") - .3: bubble(c, 760, 1100, "lovely.", 70, tail=(-1, 1))

def s08_dyn(c, t, T, st):
    lounge(c, .95)
    c.rectangle(240, 1560, 600, 40); shaded(c, (150, 110, 70), 240, 840)
    candle(c, 540, 1560, 170)
    ar = at("08", "ARGUING") - .2
    argue = t > ar
    ron(c, 150, 1900, 780, eyes="narrow", armR=60 if argue else 15)
    figure(c, 930, 1900, 780, **STEVE, eyes="narrow", mouth="shout" if argue and (t * 3) % 2 < 1 else "tight", armL=60 if argue else 15)
    if argue:
        bubble(c, 280, 700, "you light it.", 54, tail=(-1, 1))
        if t > ar + 1.0: bubble(c, 800, 900, "no, YOU.", 54, tail=(1, 1))
    if t > at("08", "NINETYEIGHT") - .4:
        plate_sign(c, "UNLIT SINCE 1998", 540, 300, 72, bg=(246, 236, 210), fg=(196, 38, 34))

def s09_dyn(c, t, T, st):
    lounge(c, 1.1)
    xmas_tree(c, 880, 1500, 600, t, lights=False)
    me(c, 280, 1900, 900, eyes="narrow", mouth="tight", armR=10)
    mu = at("09", "MUM") - .3
    if t > mu:
        p = ease(min(1, (t - mu) / .5))
        mum(c, 1250 - 480 * p, 1900 - 30 * abs(math.sin(t * 7)), 820, eyes="happy", mouth="grin", armL=150, armR=150)
        bulb_string(c, 1250 - 480 * p - 260, 1000, 1250 - 480 * p + 260, 1000, 8, t, on=False, sag=80, r=14)

def s10_dyn(c, t, T, st):
    night_house(c, .9)
    light_house(c, 540, 1760, 620, t, on=1.0)
    ae = at("10", "AEROPLANES") - .4
    if t > ae:
        p = min(1, (t - ae) / (T - ae))
        plane(c, -150 + 760 * p, 260 + 520 * p, 170, t)
    if t > at("10", "FORTY") - .2:
        plate_sign(c, "40,000 LIGHTS", 540, 1840, 70, bg=(246, 236, 210), fg=(196, 38, 34))

def s11_dyn(c, t, T, st):
    lounge(c, 1.0)
    calendar(c, 820, 150, "DEC", 21, 250)
    socket(c, 880, 1300, 140)
    hx, hy = hand_pos(480, 1900, 900, 80, 1)
    mum(c, 480, 1900, 900, eyes="happy", mouth="smile", armR=80)
    c.new_path(); c.move_to(0, 1250); c.curve_to(200, 1400, hx - 100, hy + 120, hx, hy); c.set_source_rgb(.15, .15, .15); c.set_line_width(10); c.stroke()
    rrect(c, hx - 10, hy - 30, 70, 60, 8); c.set_source_rgb(*col((240, 238, 230))); c.fill()
    if t > at("11", "TEST") - .3: bubble(c, 420, 760, "just one second.", 58, tail=(-1, 1))

def s12_dyn(c, t, T, st):
    fl = at("12", "FLICKED") - .1; br = at("12", "BRIGHT", 0) - .6
    if t < fl + .6:
        lounge(c, 1.0)
        socket(c, 540, 900, 300, on=t > fl)
        hx = 540 + 120 * (1 - min(1, max(0, (t - fl + .5) / .5)))
        figure_hand = (hx + 40, 960)
        ell(c, figure_hand[0], figure_hand[1], 40, 40); c.set_source_rgb(*col((214, 172, 132))); c.fill()
        c.rectangle(figure_hand[0] + 20, 930, 600, 70); c.set_source_rgb(*col(MUM["coat"])); c.fill()
        if t > fl: plate_sign(c, "CLICK", 540, 1300, 100, bg=(246, 236, 210), fg=(196, 38, 34))
    else:
        night_house(c, 1.0)
        light_house(c, 540, 1760, 620, t, on=1.0)
        w = min(1, max(0, (t - br) / (T - br - .3))) if t > br else 0
        halo(c, 540, 1300, 1400, (255, 250, 220), .3 + .7 * w)
        c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, .95, .85 * w); c.fill()

def s13_dyn(c, t, T, st):
    ca = at("13", "CAPTAIN") - .2; un = at("13", "UNDER") - .2
    if t < ca:
        harbour_night(c)
        c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, .9, .35); c.fill()
        ferry(c, 400, 1440, 420, light=1.1)
        plate_sign(c, "ALL SHIPS: STOPPED", 540, 380, 76, bg=(246, 236, 210), fg=(196, 38, 34))
    elif t < un:
        vgrad(c, 0, H, (250, 246, 220), (240, 220, 160))
        gull(c, 460, 1620, 7.0, facing=1, hat=True, eye="angry")
        if t > at("13", "SUNGLASSES") - .3: sunglasses(c, 460 + 7.0 * 40, 1620 - 7.0 * 98, 7.0 * 30)
    else:
        harbour_night(c)
        cave(c, 900, 1150, 240, 120)
        wo = at("13", "WOKE") - .2
        awake = t > wo
        halo(c, 900, 1100, 220, GLOWC, .3 + .5 * awake)
        if awake:
            for sg in (-1, 1): ell(c, 900 + sg * 30, 1090, 14, 16); c.set_source_rgb(.95, 1, .8); c.fill()
        c.save(); c.rectangle(0, 1500, W, 420); c.clip()
        c.restore()
        worm(c, 520, 1880, 820, t, facing=1, eyes="wide" if awake else "closed", mouth="line", glow=1.0 if awake else .3, light=.7, crawl=0)

def s14_dyn(c, t, T, st):
    hs = at("14", "HIGH") - .2; st_ = at("14", "STOPPED") - .2
    if t < st_:
        street(c)
        c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, .12, .5); c.fill()
        p = min(1, t / max(.1, st_))
        worm(c, 1500 - 1000 * p, 1900, 500 + 500 * p, t, facing=-1, eyes="angry", mouth="frown", glow=1.2, light=.8)
    else:
        night_house(c)
        light_house(c, 300, 1760, 480, t, on=1.0)
        c.rectangle(560, 1640, 300, 14); c.set_source_rgb(.85, .85, .85); c.fill()
        for k in range(6): c.rectangle(570 + k * 50, 1600, 12, 100); c.set_source_rgb(.85, .85, .85); c.fill()
        worm(c, 820, 1900, 1100, t, facing=-1, eyes="angry", mouth="frown", glow=1.2, light=.8, crawl=.1, look=(-.6, .3))

def s15_dyn(c, t, T, st):
    night_house(c)
    sl = at("15", "SLIPPERS") - .3; oo = at("15", "OOH") - .2
    worm(c, 760, 1900, 1100, t, rear=1.0, facing=-1, eyes="angry" if t < oo + .8 else "wide", mouth="frown" if t < oo + .8 else "o", glow=1.1, light=.85, crawl=0, look=(-.7, .5))
    x = 110 + 50 * min(1, t / max(.1, sl))
    mum(c, x, 1900, 760, slippers=True, eyes="open" if t < oo else "happy", mouth="line" if t < oo else "smile", armL=10, armR=10 if t < oo else 120)
    if t > oo: bubble(c, 300, 600, "ooh. you're lovely.", 58, tail=(-1, 1))

def s16_dyn(c, t, T, st):
    night_house(c)
    pk = at("16", "PINK") - .4
    p = ease(min(1, max(0, (t - pk) / .8)))
    worm(c, 760, 1900, 1100, t, rear=1.0, facing=-1, eyes="happy" if p > .5 else "wide", mouth="smile" if p > .3 else "o", glow=1.1, pink=p, light=.85, crawl=0)
    mum(c, 150, 1900, 760, slippers=True, eyes="happy", mouth="smile", armR=40)
    if p > .5:
        for k in range(4):
            ph = (t * .5 + k / 4) % 1
            hx, hy = 520 + k * 90, 900 - 400 * ph
            c.new_path(); c.move_to(hx, hy + 20); c.curve_to(hx - 40, hy - 10, hx - 20, hy - 40, hx, hy - 15); c.curve_to(hx + 20, hy - 40, hx + 40, hy - 10, hx, hy + 20); c.set_source_rgba(.95, .4, .55, 1 - ph); c.fill()

def s17_dyn(c, t, T, st):
    garden(c, .9)
    la = at("17", "LADDER") - .3; fb = at("17", "BRIGADE") - .4
    tree_h = 1500
    big_tree(c, 420, 1760, tree_h, t, star=True)
    p = ease(min(1, max(0, (t - .3) / max(.1, la - .3))))
    # Bernard rising up to the top of the tree
    ty = 1760 - .9 * tree_h
    worm(c, 420, ty + 60 + 900 * (1 - p), 420, t, facing=1, eyes="happy", mouth="smile", glow=1.0, pink=1.0, crawl=0)
    if t > la:
        c.save(); c.translate(780, 1760); c.rotate(-.35)
        for xx in (-30, 30): c.rectangle(xx - 6, -1300, 12, 1300); c.set_source_rgb(.8, .8, .82); c.fill()
        for k in range(16): c.rectangle(-30, -80 * k - 40, 60, 10); c.set_source_rgb(.8, .8, .82); c.fill()
        c.restore()
    if t > fb:
        fire_engine(c, 800, 1900, 420, ladder_ang=-1.25)
        plate_sign(c, "FIRE BRIGADE", 800, 1450, 60, bg=(246, 236, 210), fg=(196, 38, 34))
    mum(c, 150, 1900, 420, slippers=True, eyes="happy", mouth="grin", armL=150, armR=150)

def s18_dyn(c, t, T, st):
    garden(c, 1.0)
    light_house(c, 830, 1760, 360, t, on=1.0)
    big_tree(c, 380, 1760, 1500, t, star=True)
    worm(c, 380, 1760 - .9 * 1500 + 60, 420, t, facing=1, eyes="happy", mouth="smile", glow=1.2, pink=1.0, crawl=0)
    me(c, 700, 1900, 330, eyes="happy", mouth="smile", armR=150)
    mum(c, 900, 1900, 360, slippers=True, eyes="happy", mouth="grin", armL=150)
    if t > at("18", "STAR") - .2:
        plate_sign(c, "STAR: BERNARD", 540, 1840, 60, bg=(246, 236, 210), fg=(196, 38, 34))
    if t > at("18", "BIG") - .3:
        plate_sign(c, "VERY BIG", 800, 400, 76, bg=(246, 236, 210), fg=(40, 110, 70))

S = {
 "r18_01": lambda: scene(s01_bg, s01_dyn, z=(1.0, 1.04, 540, 1000), rain=0.6, fog=0.2),
 "r18_02": lambda: scene(s02_bg, s02_dyn, z=(1.0, 1.03, 540, 1200), rain=0.4, fog=0.1),
 "r18_03": lambda: scene(s03_bg, s03_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0.15),
 "r18_04": lambda: scene(lambda c: None, s04_dyn, z=(1.0, 1.03, 540, 1200), rain=0.2, fog=0),
 "r18_05": lambda: scene(s05_bg, s05_dyn, z=(1.0, 1.04, 540, 1000), rain=0.2, fog=0),
 "r18_06": lambda: scene(s06_bg, s06_dyn, z=(1.0, 1.04, 540, 1000), rain=0.3, fog=0),
 "r18_07": lambda: scene(lambda c: None, s07_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r18_08": lambda: scene(lambda c: None, s08_dyn, z=(1.0, 1.04, 540, 1200), rain=0, fog=0),
 "r18_09": lambda: scene(lambda c: None, s09_dyn, z=(1.0, 1.05, 540, 1000), rain=0, fog=0),
 "r18_10": lambda: scene(lambda c: None, s10_dyn, z=(1.0, 1.04, 540, 1100), rain=0, fog=0),
 "r18_11": lambda: scene(lambda c: None, s11_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r18_12": lambda: scene(lambda c: None, s12_dyn, z=(1.0, 1.05, 540, 1100), rain=0, fog=0),
 "r18_13": lambda: scene(lambda c: None, s13_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r18_14": lambda: scene(lambda c: None, s14_dyn, z=(1.0, 1.03, 540, 1100), rain=0, fog=0),
 "r18_15": lambda: scene(lambda c: None, s15_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r18_16": lambda: scene(lambda c: None, s16_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r18_17": lambda: scene(lambda c: None, s17_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r18_18": lambda: scene(lambda c: None, s18_dyn, z=(1.0, 1.04, 540, 1100), rain=0, fog=0),
 "r18_19": lambda: endcard("RULE #18", ["NEVER SWITCH ON YOUR", "CHRISTMAS LIGHTS EARLY"]),
}
LAST = CAPS.pop("r18_19")
SOUND = {"rain_default": 0.0, "waves_default": 0.0, "drone": 0.2, "rain": {"r18_01": 0.3, "r18_02": 0.2, "r18_04": 0.2, "r18_05": 0.2, "r18_06": 0.2, "r18_19": 0.5}, "waves": {"r18_03": 0.4, "r18_13": 0.3},
         "hits": [("r18_02", at("02", "BUS"), 60, .5, 2, "thud"),
                  ("r18_03", at("03", "ONLY"), 0, .3, 0, "whoosh"),
                  ("r18_04", at("04", "LIGHT"), 1318, .16, 2, "bell"), ("r18_04", at("04", "GLOWS"), 50, .5, 2.5, "thud"),
                  ("r18_05", at("05", "EASTER"), 300, .25, 3, "boing"),
                  ("r18_06", at("06", "COAT"), 1318, .16, 2, "bell"),
                  ("r18_07", at("07", "LOVELY"), 300, .25, 3, "boing"),
                  ("r18_08", at("08", "NINETYEIGHT"), 220, .25, 3, "boing"),
                  ("r18_10", at("10", "AEROPLANES"), 0, .3, 0, "whoosh"),
                  ("r18_11", at("11", "SECOND"), 988, .18, 3, "bell"),
                  ("r18_12", at("12", "FLICKED"), 1500, .2, 1, "bell"), ("r18_12", at("12", "BRIGHT"), 0, .4, 0, "whoosh"),
                  ("r18_13", at("13", "SUNGLASSES"), 300, .25, 3, "boing"), ("r18_13", at("13", "WOKE"), 55, .5, 3, "thud"),
                  ("r18_14", at("14", "STOPPED"), 50, .6, 2.5, "thud"),
                  ("r18_15", at("15", "LOVELY"), 988, .18, 2, "bell"),
                  ("r18_16", at("16", "PINK"), 1318, .16, 2, "bell"),
                  ("r18_17", at("17", "BRIGADE"), 220, .3, 3, "boing"),
                  ("r18_18", at("18", "BIG"), 300, .25, 3, "boing"),
                  ("r18_19", 0.0, 40, .4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview":
        ids = [f"r18_{a}" for a in sys.argv[2].split(",")] if len(sys.argv) > 2 else None
        at_ = tuple(float(a) for a in sys.argv[3].split(",")) if len(sys.argv) > 3 else (0.3, 0.85)
        preview(S, DUR, ids=ids, name=f"sheet_{EPN}", caps=CAPS, at=at_)
    else: render_episode(EPN, S, DUR, "Port Solace - Rule 18 - The Lights.mp4", SOUND, caps=CAPS)
