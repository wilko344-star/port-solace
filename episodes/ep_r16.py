import sys, json; sys.path.insert(0, "/home/claude/ep")
import kit
from kit import *
from ep_r3 import DEREK, street
from ep_r4 import MAG
from ep_r5 import ferret_sit, town_hall
from ep_r6 import ron, STEVE
from ep_r13 import daisy, DAISY
import caps as CAP

EPN = "r16"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
PAD = {"20": 1.8, "02": 0.6, "03": 0.6, "04": 0.7, "05": 0.7, "07": 0.6, "08": 0.7, "10": 0.6, "12": 0.7, "13": 0.8, "14": 0.7, "15": 0.8, "16": 0.9, "17": 0.9, "18": 0.7, "19": 0.9}
DUR = {f"{EPN}_{k:02d}": VO[f"{EPN}_{k:02d}"] + PAD.get(f"{k:02d}", 0.35) for k in range(1, 21)}
RED = {"illegal", "norman", "owl", "hall", "blinks", "once", "sock", "forty", "matched", "blindfolded", "fourteen", "nine", "cupboard", "looked", "sister", "six", "three", "dinosaur", "slowly", "dark", "enormous", "eyes", "everything", "wing", "you", "present", "badly", "tape", "saving"}
CAPS = CAP.build(EPN, "scripts_r16.json", RED)
def at(k, word, n=0):
    """when the nth use of a word is spoken in line k"""
    return [w[1] for w in CAPS[f"r16_{k}"] if w[0].strip(".,?!") == word.upper()][n]

TAU = 2 * math.pi
FEATH = (214, 208, 196)
SPECK = (120, 100, 80)
EYEY = (252, 206, 40)
BEAK = (236, 150, 40)
SOCK = (120, 150, 180)
GOLD = (240, 200, 90)
NIGHT = (26, 32, 52)

def ell(c, x, y, rx, ry):
    c.new_path(); c.save(); c.translate(x, y); c.scale(max(rx, .01), max(ry, .01)); c.arc(0, 0, 1, 0, TAU); c.restore()

def plate_sign(c, text, x, y, size=70, bg=(34, 34, 40), fg=(238, 206, 120)):
    c.new_path(); c.select_font_face("Anton"); c.set_font_size(size); e = c.text_extents(text)
    rrect(c, x - e[2] / 2 - 34, y - size * 1.12, e[2] + 68, size * 1.5, 14); c.set_source_rgb(*col(bg)); c.fill_preserve(); c.set_source_rgb(*col(fg)); c.set_line_width(5); c.stroke(); text_center(c, text, x, y, size, fg)

# ---------------- Norman, the owl the size of the town hall ----------------
def owl_eyes(c, x, y, s, eyes="open", look=(0, 0), light=1.0, glow=0.0, tear=0.0):
    """two eyes centred at (x, y); s = owl body height"""
    er = .13 * s
    for sg in (-1, 1):
        ex = x + sg * .16 * s
        if glow:
            g = cairo.RadialGradient(ex, y, er * .5, ex, y, er * 2.6); g.add_color_stop_rgba(0, 1, .85, .2, .55 * glow); g.add_color_stop_rgba(1, 1, .8, .2, 0)
            c.new_path(); c.arc(ex, y, er * 2.6, 0, TAU); c.set_source(g); c.fill()
        ell(c, ex, y, er * 1.12, er * 1.12); c.set_source_rgb(*col((60, 46, 34), light)); c.fill()
        if eyes in ("closed", "happy"):
            c.new_path(); c.set_source_rgb(*col((60, 46, 34), light)); c.set_line_width(.025 * s)
            if eyes == "happy": c.arc(ex, y + .03 * s, er * .7, math.pi * 1.1, math.pi * 1.9)
            else: c.arc(ex, y - .02 * s, er * .7, .1 * math.pi, .9 * math.pi)
            ell(c, ex, y, er, er); c.set_source_rgb(*col(FEATH, light)); c.fill()
            c.new_path(); c.set_source_rgb(.12, .09, .06); c.set_line_width(.022 * s)
            if eyes == "happy": c.arc(ex, y + .04 * s, er * .7, math.pi * 1.1, math.pi * 1.9)
            else: c.arc(ex, y - .02 * s, er * .7, .1 * math.pi, .9 * math.pi)
            c.stroke(); continue
        ell(c, ex, y, er, er); c.set_source_rgb(*col(EYEY, max(light, glow))); c.fill()
        q = er * (.42 if eyes == "wide" else .6)
        px, py = ex + look[0] * er * .35, y + look[1] * er * .35
        ell(c, px, py, q, q); c.set_source_rgb(.03, .03, .03); c.fill()
        ell(c, px + q * .35, py - q * .35, q * .28, q * .28); c.set_source_rgb(1, 1, 1); c.fill()
        if eyes == "narrow":
            c.new_path(); c.arc(ex, y, er * 1.05, math.pi, TAU); c.line_to(ex + er * 1.05, y - er * .15); c.line_to(ex - er * 1.05, y - er * .15); c.close_path(); c.set_source_rgb(*col(FEATH, light * .85)); c.fill()
        if tear and sg == 1:
            ty = y + er * 1.1 + tear * .2 * s
            c.new_path(); c.move_to(ex + er * .6, ty - .05 * s); c.curve_to(ex + er * .6 + .04 * s, ty, ex + er * .6 + .03 * s, ty + .04 * s, ex + er * .6, ty + .04 * s)
            c.curve_to(ex + er * .6 - .03 * s, ty + .04 * s, ex + er * .6 - .04 * s, ty, ex + er * .6, ty - .05 * s); c.set_source_rgba(.6, .8, 1, .9); c.fill()

def owl(c, x, base, s, t=0.0, eyes="open", look=(0, 0), wings=0.0, light=1.0, glow=0.0, tear=0.0, beak="shut", hat=False):
    """Norman. base = feet line, s = height of the whole owl."""
    yb = base - .04 * s; top = base - s
    # wings behind
    for sg in (-1, 1):
        c.save(); c.translate(x + sg * .36 * s, yb - .55 * s); c.rotate(sg * (-.15 - wings))
        ell(c, 0, .16 * s, .14 * s, .38 * s); shaded(c, (176, 164, 148), -.14 * s, .14 * s, light * .9)
        c.set_source_rgba(.3, .24, .18, .45); c.set_line_width(.008 * s)
        for k in range(4): c.new_path(); c.arc(0, .32 * s + k * .05 * s, .1 * s, .2 * math.pi, .8 * math.pi); c.stroke()
        c.restore()
    # body
    def body():
        c.new_path(); c.move_to(x, top + .12 * s)
        c.curve_to(x + .5 * s, top + .1 * s, x + .48 * s, yb, x + .2 * s, yb)
        c.line_to(x - .2 * s, yb); c.curve_to(x - .48 * s, yb, x - .5 * s, top + .1 * s, x, top + .12 * s); c.close_path()
    body(); shaded(c, FEATH, x - .45 * s, x + .45 * s, light)
    c.save(); body(); c.clip()
    ell(c, x, yb - .3 * s, .27 * s, .3 * s); shaded(c, (238, 232, 220), x - .27 * s, x + .27 * s, light, edge=False)
    rng = np.random.default_rng(16)
    for _ in range(70):
        sx, sy = x + rng.uniform(-.42, .42) * s, top + rng.uniform(.4, .95) * s
        c.new_path(); c.move_to(sx - .018 * s, sy); c.line_to(sx, sy + .02 * s); c.line_to(sx + .018 * s, sy); c.set_source_rgba(*[v / 255 for v in col(SPECK, light)], .55); c.set_line_width(.007 * s); c.stroke()
    c.restore()
    body(); c.set_source_rgba(.15, .12, .1, .5); c.set_line_width(.008 * s); c.stroke()
    # ear tufts
    for sg in (-1, 1):
        c.new_path(); c.move_to(x + sg * .16 * s, top + .14 * s); c.line_to(x + sg * .33 * s, top - .02 * s); c.line_to(x + sg * .3 * s, top + .2 * s); c.close_path(); shaded(c, (176, 164, 148), x - .33 * s, x + .33 * s, light)
    # facial disc
    for sg in (-1, 1):
        ell(c, x + sg * .16 * s, top + .33 * s, .19 * s, .18 * s); shaded(c, (244, 240, 230), x + sg * .16 * s - .19 * s, x + sg * .16 * s + .19 * s, light, edge=False)
    c.new_path(); c.move_to(x, top + .22 * s); c.line_to(x, top + .5 * s); c.set_source_rgba(.4, .3, .2, .35); c.set_line_width(.01 * s); c.stroke()
    owl_eyes(c, x, top + .32 * s, s, eyes, look, light, glow, tear)
    # beak
    c.new_path(); by = top + .44 * s
    if beak == "open":
        c.move_to(x - .05 * s, by); c.line_to(x + .05 * s, by); c.line_to(x, by + .05 * s); c.close_path(); shaded(c, BEAK, x - .05 * s, x + .05 * s, light)
        c.move_to(x - .045 * s, by + .07 * s); c.line_to(x + .045 * s, by + .07 * s); c.line_to(x, by + .11 * s); c.close_path(); shaded(c, BEAK, x - .05 * s, x + .05 * s, light * .85)
    else:
        c.move_to(x - .05 * s, by); c.line_to(x + .05 * s, by); c.line_to(x, by + .1 * s); c.close_path(); shaded(c, BEAK, x - .05 * s, x + .05 * s, light)
    # feet
    for sg in (-1, 1):
        for k in (-1, 0, 1):
            ell(c, x + sg * .14 * s + k * .04 * s, base - .015 * s, .025 * s, .03 * s); c.set_source_rgb(*col((226, 170, 60), light)); c.fill()
    if hat:   # paper crown
        c.new_path(); hx, hy = x, top + .1 * s
        c.move_to(hx - .2 * s, hy); c.line_to(hx - .2 * s, hy - .12 * s); c.line_to(hx - .1 * s, hy - .05 * s); c.line_to(hx, hy - .14 * s); c.line_to(hx + .1 * s, hy - .05 * s); c.line_to(hx + .2 * s, hy - .12 * s); c.line_to(hx + .2 * s, hy); c.close_path(); shaded(c, (230, 70, 60), hx - .2 * s, hx + .2 * s, light)

def owl_head(c, x, y, s, **kw):
    """big face only: (x, y) centre of the eyes, s = scale of the full owl it belongs to"""
    owl(c, x, y - .32 * s + s, s, **kw)

# ---------------- props ----------------
def present(c, x, y, w, h, paper=(196, 48, 44), ribbon=GOLD, light=1.0, lift=0.0, tag=None):
    """box sitting on y (bottom). lift 0..1 = one corner of the paper peeled up."""
    c.rectangle(x - w / 2, y - h, w, h); shaded(c, paper, x - w / 2, x + w / 2, light)
    c.rectangle(x - w * .07, y - h, w * .14, h); shaded(c, ribbon, x - w * .07, x + w * .07, light)
    c.rectangle(x - w / 2, y - h * .58, w, h * .14); shaded(c, ribbon, x - w / 2, x + w / 2, light * .95)
    for sg in (-1, 1):
        ell(c, x + sg * w * .12, y - h - w * .06, w * .13, w * .07); shaded(c, ribbon, x - w * .25, x + w * .25, light)
    if lift:
        cx_, cy_ = x + w / 2, y; k = lift * w * .35
        c.new_path(); c.move_to(cx_ - k, cy_); c.line_to(cx_, cy_ - k); c.line_to(cx_, cy_); c.close_path(); c.set_source_rgb(*col((250, 244, 230), light)); c.fill()
        c.new_path(); c.move_to(cx_ - k, cy_); c.line_to(cx_, cy_ - k); c.line_to(cx_ - k * .9, cy_ - k * .9); c.close_path(); shaded(c, paper, cx_ - k, cx_, light * 1.15)
    if tag:
        rrect(c, x + w * .2, y - h * .9, w * .3, h * .16, 6); c.set_source_rgb(*col((246, 240, 224), light)); c.fill()
        text_center(c, tag, x + w * .35, y - h * .78, h * .1, (60, 40, 30))

def sock(c, x, y, s, t=0.0, drip=True, colr=SOCK, ang=0.0, light=1.0):
    """wet sock hanging from (x, y), s = length"""
    c.save(); c.translate(x, y); c.rotate(ang)
    c.new_path(); c.move_to(-.16 * s, 0); c.line_to(.16 * s, 0); c.line_to(.16 * s, .62 * s)
    c.curve_to(.16 * s, .9 * s, .05 * s, 1.0 * s, -.25 * s, 1.0 * s); c.curve_to(-.5 * s, 1.0 * s, -.52 * s, .76 * s, -.3 * s, .7 * s)
    c.line_to(-.16 * s, .66 * s); c.close_path(); shaded(c, colr, -.5 * s, .16 * s, light * .8)
    c.rectangle(-.16 * s, 0, .32 * s, .14 * s); shaded(c, (230, 230, 230), -.16 * s, .16 * s, light * .85)
    for k in range(3): c.rectangle(-.16 * s, .2 * s + k * .1 * s, .32 * s, .03 * s); c.set_source_rgba(1, 1, 1, .35); c.fill()
    c.restore()
    if drip:
        for k in range(3):
            ph = (t * 1.3 + k / 3) % 1
            dx = x - .2 * s + k * .14 * s; dy = y + s * (.95 + .9 * ph)
            ell(c, dx, dy, .025 * s, .04 * s); c.set_source_rgba(.6, .8, 1, .9 * (1 - ph)); c.fill()

def xmas_tree(c, x, base, h, t=0.0, light=1.0, lights=True):
    c.rectangle(x - .05 * h, base - .12 * h, .1 * h, .12 * h); shaded(c, (110, 70, 40), x - .05 * h, x + .05 * h, light)
    for k in range(3):
        w = (.5 - .12 * k) * h; yb = base - .1 * h - k * .26 * h
        c.new_path(); c.move_to(x - w / 2, yb); c.line_to(x + w / 2, yb); c.line_to(x, yb - .42 * h); c.close_path(); shaded(c, (52, 110, 66), x - w / 2, x + w / 2, light)
    if lights:
        rng = np.random.default_rng(3)
        for k in range(16):
            fy = rng.uniform(.18, .82); ly = base - fy * h; wd = (1 - fy) * .44 * h
            lx = x + rng.uniform(-.4, .4) * wd; on = (math.sin(t * 3 + k * 1.7) > -.3)
            cc = [(250, 200, 80), (240, 90, 80), (120, 200, 250), (250, 250, 220)][k % 4]
            if on:
                g = cairo.RadialGradient(lx, ly, 2, lx, ly, .045 * h); g.add_color_stop_rgba(0, cc[0] / 255, cc[1] / 255, cc[2] / 255, .7); g.add_color_stop_rgba(1, cc[0] / 255, cc[1] / 255, cc[2] / 255, 0)
                c.new_path(); c.arc(lx, ly, .045 * h, 0, TAU); c.set_source(g); c.fill()
            ell(c, lx, ly, .012 * h, .012 * h); c.set_source_rgb(*col(cc, 1.0 if on else .4)); c.fill()
    c.new_path(); sx, sy, r = x, base - .9 * h, .05 * h
    for j in range(10): (c.move_to if j == 0 else c.line_to)(sx + (r if j % 2 == 0 else r * .45) * math.sin(j * math.pi / 5), sy - (r if j % 2 == 0 else r * .45) * math.cos(j * math.pi / 5))
    c.close_path(); c.set_source_rgb(*col((250, 214, 80), max(light, .8))); c.fill()

def lounge(c, light=1.0, lamp=True):
    """the family living room at night"""
    vgrad(c, 0, 1500, col_scale((92, 98, 130), light), col_scale((120, 124, 150), light))
    for k in range(10): c.rectangle(k * 120, 0, 60, 1500); c.set_source_rgba(1, 1, 1, .04 * light); c.fill()
    c.rectangle(0, 1500, W, 420); shaded(c, (96, 70, 56), 0, W, .8 * light, edge=False)
    c.rectangle(0, 1500, W, 18); c.set_source_rgba(0, 0, 0, .3); c.fill()

def fireplace(c, x, base, w, light=1.0, fire=0.0, t=0.0):
    c.rectangle(x - w / 2, base - .9 * w, w, .9 * w); shaded(c, (150, 80, 64), x - w / 2, x + w / 2, light)
    for r in range(8):
        for k in range(6):
            bx = x - w / 2 + (k + (r % 2) * .5) * w / 6; c.rectangle(bx, base - .9 * w + r * w * .11, w / 6 - 4, w * .11 - 4); c.set_source_rgba(0, 0, 0, .12); c.fill()
    c.rectangle(x - w / 2 - 30, base - .95 * w, w + 60, .08 * w); shaded(c, (120, 84, 60), x - w / 2 - 30, x + w / 2 + 30, light)
    c.new_path(); c.rectangle(x - .3 * w, base - .5 * w, .6 * w, .5 * w); c.set_source_rgb(.04, .04, .05); c.fill()
    if fire:
        for k in range(3):
            fx = x + (k - 1) * .12 * w; fh = (.18 + .05 * math.sin(t * 9 + k)) * w * fire
            c.new_path(); c.move_to(fx - .07 * w, base - .02 * w); c.curve_to(fx - .07 * w, base - fh * .6, fx, base - fh, fx, base - fh); c.curve_to(fx, base - fh, fx + .07 * w, base - fh * .6, fx + .07 * w, base - .02 * w); c.close_path(); c.set_source_rgb(*col((250, 150, 50))); c.fill()

def window(c, x, y, w, h, sky_=(20, 26, 44), light=1.0, frame=(220, 214, 200)):
    c.rectangle(x - 20, y - 20, w + 40, h + 40); shaded(c, frame, x - 20, x + w + 20, light)
    c.rectangle(x, y, w, h); c.set_source_rgb(*col(sky_)); c.fill()
    rng = np.random.default_rng(5)
    for _ in range(14):
        sx, sy = rng.uniform(x, x + w), rng.uniform(y, y + h * .6); ell(c, sx, sy, 3, 3); c.set_source_rgba(1, 1, 1, .5); c.fill()

def window_bars(c, x, y, w, h, light=1.0, frame=(220, 214, 200)):
    c.rectangle(x + w / 2 - 10, y, 20, h); shaded(c, frame, x + w / 2 - 10, x + w / 2 + 10, light)
    c.rectangle(x, y + h / 2 - 10, w, 20); shaded(c, frame, x, x + w, light)

def dino_pjs(c, x, foot, h, **kw):
    """Daisy in green dinosaur pyjamas with spikes on the hood"""
    kw2 = dict(DAISY); kw2.update(coat=(90, 170, 90), pants=(90, 170, 90), hood=True)
    figure(c, x, foot, h, **kw2, **kw)
    u = h / 2.85; headT = foot - 2.85 * u
    for k in range(4):
        sx = x - .3 * u + k * .2 * u; sy = headT - .02 * u + abs(k - 1.5) * .05 * u
        c.new_path(); c.move_to(sx - .08 * u, sy + .05 * u); c.line_to(sx, sy - .14 * u); c.line_to(sx + .08 * u, sy + .05 * u); c.close_path(); shaded(c, (240, 200, 70), sx - .08 * u, sx + .08 * u)

def night_house(c, light=1.0):
    vgrad(c, 0, 1900, col_scale(NIGHT, light), col_scale((44, 50, 72), light))
    rng = np.random.default_rng(9)
    for _ in range(60):
        sx, sy = rng.uniform(0, W), rng.uniform(0, 900); ell(c, sx, sy, 2.5, 2.5); c.set_source_rgba(1, 1, 1, rng.uniform(.3, .8)); c.fill()
    ell(c, 860, 220, 70, 70); c.set_source_rgb(*col((240, 236, 210))); c.fill()
    town(c, 0, W, 1500, sc=1.0, dim=.5, seed=16, windows=.25)
    c.rectangle(0, 1700, W, 220); shaded(c, (40, 44, 50), 0, W, light, edge=False)

def house_front(c, x, base, w, light=1.0, glow=1.0):
    c.rectangle(x - w / 2, base - .8 * w, w, .8 * w); shaded(c, (176, 150, 130), x - w / 2, x + w / 2, light)
    c.new_path(); c.move_to(x - w / 2 - 40, base - .8 * w); c.line_to(x, base - 1.25 * w); c.line_to(x + w / 2 + 40, base - .8 * w); c.close_path(); shaded(c, (70, 62, 66), x - w / 2, x + w / 2, light)
    c.rectangle(x + .2 * w, base - 1.25 * w, .12 * w, .3 * w); shaded(c, (130, 70, 60), x + .2 * w, x + .32 * w, light)
    for wx in (x - .32 * w, x + .1 * w):
        c.rectangle(wx, base - .62 * w, .22 * w, .2 * w); c.set_source_rgb(*col((250, 210, 120), glow)); c.fill()
    c.rectangle(x - .08 * w, base - .3 * w, .16 * w, .3 * w); shaded(c, (60, 90, 70), x - .08 * w, x + .08 * w, light)
    ell(c, x, base - .38 * w, .06 * w, .06 * w); c.set_source_rgb(*col((60, 120, 70), light)); c.set_line_width(14); c.stroke()

def cupboard(c, x, y, w, h, light=1.0):
    c.rectangle(x, y, w, h); shaded(c, (150, 110, 70), x, x + w, light)
    c.rectangle(x + 20, y + 20, w - 40, h - 40); c.set_source_rgb(*col((40, 30, 24), light)); c.fill()
    c.rectangle(x + 20, y + h * .55, w - 40, 16); shaded(c, (130, 96, 60), x, x + w, light)

def tape_bits(c, x, y, w, h, n=18, seed=4):
    rng = np.random.default_rng(seed)
    for _ in range(n):
        tx, ty, a = rng.uniform(x - w / 2, x + w / 2), rng.uniform(y - h, y), rng.uniform(-1.4, 1.4)
        c.save(); c.translate(tx, ty); c.rotate(a); c.rectangle(-70, -14, 140, 28); c.set_source_rgba(.92, .94, .96, .75); c.fill(); c.restore()

def tape_roll(c, x, y, r):
    c.new_path(); c.arc(x, y, r, 0, TAU); shaded(c, (230, 232, 236), x - r, x + r); c.new_path(); c.arc(x, y, r * .5, 0, TAU); c.set_source_rgb(*col((150, 110, 70))); c.fill()

def socks_pile(c, x, y, n, t, seed=2, spread=380):
    rng = np.random.default_rng(seed); cols = [(196, 60, 60), (60, 120, 196), (240, 200, 70), (90, 170, 90), (170, 90, 190), (250, 150, 60), (240, 240, 240)]
    for k in range(n):
        sx, sy = x + rng.uniform(-spread, spread), y + rng.uniform(-spread * .4, 0) - k * 1.5
        sock(c, sx, sy, rng.uniform(90, 130), t, drip=False, colr=cols[k % len(cols)], ang=rng.uniform(-2, 2))

# ---------------- scenes ----------------
def s01_bg(c):
    street(c)
    board(c, 90, 280, 900, 820, [("PORT SOLACE - RULE #16", 90, 54, (120, 34, 30)), ("PEEKING AT", 250, 140, (25, 25, 28)), ("YOUR PRESENTS", 400, 116, (25, 25, 28)), ("IS ILLEGAL", 580, 140, (196, 38, 34)), ("(EVEN A LITTLE BIT)", 720, 58, (90, 80, 70))], post=False, light=1.0)
    c.set_source_rgb(.2, .15, .1); c.set_line_width(8)
    for x in (200, 880): c.move_to(x, 280); c.line_to(x, 0)
    c.stroke()
def s01_dyn(c, t, T, st):
    xmas_tree(c, 860, 1900, 560, t)
    present(c, 640, 1900, 200, 150, paper=(60, 120, 196))
    figure(c, 260, 1900, 560, coat=(60, 112, 128), hood=True, eyes="open" if (t % 2.2) > .12 else "closed", mouth="line", armR=12)

def s02_bg(c):
    town_hall(c)
def s02_dyn(c, t, T, st):
    nm = at("02", "NORMAN", 1) - .3
    p = ease(min(1, max(0, (t - nm + .6) / 1.0)))
    owl(c, 540, 1620 + 1400 * (1 - p), 1500, t, eyes="open", look=(0, .3), wings=.05 * math.sin(t * 2))
    for k, x in enumerate((140, 940)):
        figure(c, x, 1900, 380, coat=[(150, 70, 60), (60, 100, 120)][k], hood=False, hair=(60, 40, 30), eyes="wide" if t > nm + .5 else "open", mouth="o" if t > nm + .5 else "line")
    if t > at("02", "HALL") - .2:
        plate_sign(c, "ACTUAL SIZE", 540, 1830, 70, bg=(246, 236, 210), fg=(196, 38, 34))

def clock_tower(c, light=1.0):
    vgrad(c, 0, 1900, col_scale(NIGHT, light), col_scale((50, 58, 80), light))
    rng = np.random.default_rng(12)
    for _ in range(50):
        sx, sy = rng.uniform(0, W), rng.uniform(0, 1200); ell(c, sx, sy, 2.5, 2.5); c.set_source_rgba(1, 1, 1, rng.uniform(.3, .7)); c.fill()
    town(c, 0, W, 1900, sc=1.1, dim=.45, seed=4, windows=.3)
    c.rectangle(300, 1000, 480, 920); shaded(c, (120, 112, 104), 300, 780, light)
    c.new_path(); c.arc(540, 1180, 140, 0, TAU); c.set_source_rgb(*col((236, 228, 200), light)); c.fill()
    c.set_source_rgb(.1, .1, .1); c.set_line_width(14); c.move_to(540, 1180); c.line_to(540, 1080); c.move_to(540, 1180); c.line_to(610, 1200); c.stroke()
    c.rectangle(270, 960, 540, 50); shaded(c, (90, 84, 80), 270, 810, light)
def s03_dyn(c, t, T, st):
    owl(c, 540, 975, 860, t, eyes="wide", look=(0, .2), glow=.6)
    for k in range(10):
        a = (t * .2 + k / 10) % 1; xx = (k * 137 + t * 30) % W; yy = (k * 211 + t * 90) % 1900
        ell(c, xx, yy, 6, 6); c.set_source_rgba(1, 1, 1, .7); c.fill()
    if t > at("03", "BLINKS") - .1:
        plate_sign(c, "BLINKS: 0", 540, 1700, 90, bg=(246, 236, 210), fg=(196, 38, 34))
    days = min(24, 1 + int(t / T * 24))
    rrect(c, 70, 1520, 220, 240, 18); c.set_source_rgb(.98, .97, .94); c.fill(); c.rectangle(70, 1520, 220, 64); c.set_source_rgb(*col((196, 38, 34))); c.fill()
    text_center(c, "DEC", 180, 1572, 46, (255, 250, 240)); text_center(c, str(days), 180, 1720, 120, (30, 30, 36))

def s04_dyn(c, t, T, st):
    lounge(c)
    c.rectangle(80, 1500, 920, 40); shaded(c, (130, 90, 60), 80, 1000)
    sw = at("04", "SWAPS") - .1
    if t < sw:
        present(c, 540, 1500, 520, 420, lift=min(1, t / 1.2))
        figure(c, 880, 1900, 440, coat=(150, 70, 60), hood=False, hair=(60, 40, 30), eyes="narrow", mouth="tight", armL=60)
    else:
        q = min(1, (t - sw) / .35)
        if q < 1:
            for k in range(10):
                a = k * TAU / 10; r = 300 * q
                ell(c, 540 + r * math.cos(a), 1300 + r * math.sin(a), 80 * (1 - q) + 10, 80 * (1 - q) + 10); c.set_source_rgba(.95, .95, .95, 1 - q); c.fill()
        sock(c, 540, 760, 520, t)
        figure(c, 880, 1900, 440, coat=(150, 70, 60), hood=False, hair=(60, 40, 30), eyes="wide", mouth="o", armL=10)
        if t > at("04", "WET") - .1: plate_sign(c, "WET", 300, 900, 100, bg=(246, 236, 210), fg=(60, 120, 196))
    if t > sw - .5:
        owl_head(c, 540, 260, 700, eyes="narrow", look=(0, .6))

def s05_dyn(c, t, T, st):
    town_hall(c)
    fo = at("05", "FORTY") - .2
    n = 1 if t < fo else min(40, 1 + int((t - fo) * 30))
    socks_pile(c, 540, 1880, n, t, spread=420)
    ferret_sit(c, 540, 1760 - min(n, 40) * 4, 520, blink=(t % 2.4) < .12, chain_=True)
    rrect(c, 760, 600, 260, 220, 20); c.set_source_rgb(.98, .97, .94); c.fill()
    text_center(c, "SOCKS", 890, 670, 50, (90, 80, 70)); text_center(c, str(n), 890, 790, 110, (196, 38, 34))
    if t > at("05", "MATCHED") - .2: plate_sign(c, "0 PAIRS", 300, 760, 80, bg=(246, 236, 210), fg=(196, 38, 34))

def s06_dyn(c, t, T, st):
    street(c)
    x = 1150 - 600 * t / T; bob = 8 * abs(math.sin(t * 5))
    figure(c, x, 1880 - bob, 760, **DEREK, eyes="closed", mouth="smile", armL=70, armR=70, step=math.sin(t * 5))
    u = 760 / 2.85; headT = 1880 - bob - 2.85 * u
    c.rectangle(x - .36 * u, headT + .2 * u, .72 * u, .16 * u); shaded(c, (30, 30, 34), x - .36 * u, x + .36 * u)
    c.new_path(); c.move_to(x + .36 * u, headT + .28 * u); c.line_to(x + .6 * u, headT + .2 * u); c.line_to(x + .58 * u, headT + .38 * u); c.close_path(); c.set_source_rgb(.12, .12, .14); c.fill()
    for k in range(4):
        present(c, x - 20 + (k % 2) * 30 - 30, 1880 - bob - 1.3 * u - k * 110, 240 - k * 20, 110, paper=[(196, 48, 44), (60, 120, 196), (90, 170, 90), (240, 200, 70)][k], ribbon=(250, 250, 250))
    if t > at("06", "BLINDFOLDED") - .2: plate_sign(c, "DELIVERED: ALL OF THEM", 540, 1760, 64, bg=(246, 236, 210), fg=(196, 38, 34))

def s07_dyn(c, t, T, st):
    lounge(c, 1.15)
    xmas_tree(c, 880, 1500, 600, t)
    fo = at("07", "FOURTEEN")
    if t < at("07", "HER") - .1:
        figure(c, 300, 1900, 720, **MAG, eyes="happy", mouth="smile", armR=50)
        layers = 1 if t < fo else min(14, 1 + int((t - fo) * 12))
        for k in range(layers):
            r = 70 + k * 8; present(c, 700, 1900, 2 * r, 1.6 * r, paper=[(196, 48, 44), (60, 120, 196), (90, 170, 90), (240, 200, 70)][k % 4])
        text_center(c, f"LAYER {layers}", 700, 1530, 70, (255, 250, 230))
    else:
        rng = np.random.default_rng(1)
        for k in range(60):
            px, py = rng.uniform(60, 1020), rng.uniform(1600, 1900); ang = rng.uniform(0, 3)
            c.save(); c.translate(px, py); c.rotate(ang); c.rectangle(-60, -30, 120, 60); shaded(c, [(196, 48, 44), (60, 120, 196), (90, 170, 90), (240, 200, 70)][k % 4], -60, 60); c.restore()
        age = t - at("07", "HER")
        figure(c, 540, 1880, 820, coat=(60, 112, 128), hood=False, hair=(140, 140, 140), glasses=True, eyes="narrow", mouth="tight", armL=60, armR=60)
        present(c, 540, 1700 + 6 * math.sin(t * 20), 200, 150)
        if t > at("07", "TWO") - .1:
            plate_sign(c, "SINCE 2009", 540, 400, 110, bg=(246, 236, 210), fg=(196, 38, 34))

def s08_dyn(c, t, T, st):
    lounge(c, 1.15)
    cupboard(c, 330, 300, 420, 820)
    present(c, 450, 690, 180, 150, paper=(60, 120, 196), tag="STEVE")
    present(c, 640, 690, 160, 140, paper=(196, 48, 44), tag="RON")
    present(c, 540, 1088, 260, 200, paper=(240, 200, 70), tag="???")
    lk = at("08", "LOOKED") - .2
    ey = "closed" if t > lk else "open"
    ron(c, 170, 1880, 760, eyes=ey, armR=10)
    figure(c, 910, 1880, 760, **STEVE, eyes=ey, mouth="line", armL=10)
    if t > lk: plate_sign(c, "NEVER LOOKED", 540, 1820, 80, bg=(246, 236, 210), fg=(196, 38, 34))

def s09_dyn(c, t, T, st):
    lounge(c, 1.15)
    xmas_tree(c, 850, 1500, 640, t)
    figure(c, 300, 1900, 900, coat=(60, 112, 128), hood=False, hair=(60, 40, 30), eyes="narrow", mouth="tight", brows="worried" if False else None, armR=10)
    if t > at("09", "SISTER") - .2:
        daisy(c, 760, 1900 + 6 * math.sin(t * 9), 560, eyes="happy", mouth="grin", armL=140, armR=140)

def s10_dyn(c, t, T, st):
    lounge(c, 1.15)
    bounce = 40 * abs(math.sin(t * 6))
    daisy(c, 540, 1900 - bounce, 800, eyes="wide", mouth="grin", armL=150, armR=150)
    rrect(c, 120, 220, 840, 420, 24); c.set_source_rgb(.98, .97, .94); c.fill()
    text_center(c, "DAISY", 540, 330, 80, (196, 38, 34))
    text_center(c, "AGE: 6", 540, 450, 70, (40, 40, 46))
    if t > at("10", "WAITED") - .2: text_center(c, "TIMES WAITED: 0", 540, 580, 70, (40, 40, 46))

def s11_dyn(c, t, T, st):
    lounge(c, .55)
    # stairs
    for k in range(7):
        c.rectangle(0, 700 + k * 170, 520 - k * 60, 170); shaded(c, (110, 80, 60), 0, 520 - k * 60, .55)
    p = min(1, t / T); x = 220 + 340 * p; y = 900 + 900 * p
    dino_pjs(c, x, y, 560, eyes="narrow", mouth="tight", armL=60, armR=60, step=math.sin(t * 2))
    rrect(c, 690, 220, 300, 300, 30); c.set_source_rgb(.08, .08, .1); c.fill()
    text_center(c, "3:00", 840, 420, 120, (240, 80, 70))
    text_center(c, "AM", 840, 490, 44, (240, 80, 70))
    xmas_tree(c, 880, 1900, 520, t, light=.7)
    present(c, 700, 1900, 180, 140, light=.7)

def s12_dyn(c, t, T, st):
    lounge(c, .5)
    c.rectangle(0, 1500, W, 420); shaded(c, (96, 70, 56), 0, W, .55, edge=False)
    lift = min(1, max(0, (t - .8) / (T - 1.2)))
    present(c, 540, 1800, 760, 560, lift=lift * .6, light=.8)
    # Daisy's eyes over the top
    owl_like = None
    u = 900 / 2.85
    daisy(c, 540, 1240 + 2.85 * u - 1.0 * u, 900, eyes="wide", mouth=None)
    present(c, 540, 1800, 760, 560, lift=lift * .6, light=.8)
    hx = 540 + 380 - 60 * lift; hy = 1800 - 30 - 120 * lift
    for k in range(4): rrect(c, hx - 40 + k * 22, hy - 30, 20, 70, 10); shaded(c, (214, 172, 132), hx - 40 + k * 22, hx - 20 + k * 22)
    c.set_source_rgba(1, .95, .7, .12); c.rectangle(0, 0, W, H); c.fill()

def s13_dyn(c, t, T, st):
    dk = at("13", "DARK") - .1; en = at("13", "SOMETHING") - .2
    if t < en:
        dim = 1 - .8 * min(1, max(0, (t - dk) / .4))
        lounge(c, .5 * dim + .05)
        xmas_tree(c, 820, 1900, 600, t, light=.7 * dim + .05, lights=dim > .5)
        dino_pjs(c, 330, 1900, 460, eyes="wide" if t > dk else "narrow", mouth="o" if t > dk else "tight", armL=40, armR=40, light=max(.3, dim))
        if dim < .5:
            for k in range(6):
                ell(c, 200 + k * 140 + 10 * math.sin(t * 40 + k), 80, 30, 14); c.set_source_rgba(.6, .55, .5, .7); c.fill()
    else:
        night_house(c)
        q = ease(min(1, (t - en) / 1.2))
        house_front(c, 540, 1760, 640)
        owl(c, 540, 1760 - 1.25 * 640 + 90 + (1 - q) * -900, 900, t, eyes="open", look=(0, .5), wings=.6 * (1 - q) + .05 * math.sin(t * 3), glow=.4)

def s14_dyn(c, t, T, st):
    lounge(c, .35)
    window(c, 150, 260, 780, 820, sky_=(14, 18, 32))
    ey = at("14", "EYES") - .3
    if t > ey:
        q = min(1, (t - ey) / .5)
        c.save(); c.rectangle(150, 260, 780, 820); c.clip()
        owl_eyes(c, 540, 640, 1300, eyes="wide" if t > at("14", "EVERYTHING") - .2 else "open", look=(0, .7), light=q * .9, glow=q)
        c.restore()
    window_bars(c, 150, 260, 780, 820, light=.6)
    dino_pjs(c, 540, 1900, 450, eyes="wide", mouth="o", armL=10, armR=10, light=.6)
    present(c, 860, 1900, 220, 170, lift=.6, light=.5)

def s15_dyn(c, t, T, st):
    lounge(c, .45)
    fireplace(c, 540, 1500, 760, light=.7)
    wg = at("15", "WING") - .3; so = at("15", "SOCK") - .5
    q = ease(min(1, max(0, (t - wg) / 1.0)))
    if q:
        c.save(); c.rectangle(540 - .3 * 760, 1500 - .5 * 760, .6 * 760, .5 * 760); c.clip()
        yy = 1500 - .5 * 760 - 400 + 520 * q
        ell(c, 540, yy, 170, 360); shaded(c, (176, 164, 148), 370, 710, .8)
        c.set_source_rgba(.3, .24, .18, .45); c.set_line_width(6)
        for k in range(5): c.new_path(); c.arc(540, yy + 120 + k * 40, 120, .2 * math.pi, .8 * math.pi); c.stroke()
        c.restore()
        if t > so:
            sock(c, 540, 1500 - .5 * 760 + 120 * q + 160, 260, t)
    dino_pjs(c, 880, 1900, 450, eyes="wide", mouth="o", armL=20, armR=20, light=.7)

def s16_dyn(c, t, T, st):
    lounge(c, .5)
    window(c, 100, 160, 880, 760, sky_=(14, 18, 32))
    c.save(); c.rectangle(100, 160, 880, 760); c.clip()
    sd = at("16", "SAID") - .2
    owl_head(c, 540, 520, 1300, eyes="wide" if t < sd else "open", look=(0, .7) if t < at("16", "THEN") else (0, .9), light=.9, glow=.5)
    c.restore()
    window_bars(c, 100, 160, 880, 760, light=.6)
    lk = at("16", "LOOKED", 1) - .2
    dino_pjs(c, 330, 1900, 450, eyes="up" if t > lk else "open", mouth="smile" if t > sd else "line", armR=60 if t < lk else 20)
    sock(c, 450, 1580, 120, t)
    if t > sd + .4: bubble(c, 640, 1050, "IS THAT FOR YOU?", 66, tail=(-1, 1))

def s17_dyn(c, t, T, st):
    vgrad(c, 0, H, (14, 18, 32), (40, 46, 70))
    pr = at("17", "PRESENT") - .2
    owl_head(c, 540, 700, 1700, eyes="happy" if t > pr else "wide", look=(0, .3), tear=min(1, max(0, (t - pr) / 1.5)), light=.95, glow=.3)
    if t > pr: plate_sign(c, "PRESENTS RECEIVED: 0", 540, 1780, 70, bg=(246, 236, 210), fg=(196, 38, 34))

def s18_dyn(c, t, T, st):
    lounge(c, .9)
    c.rectangle(60, 1460, 960, 60); shaded(c, (130, 90, 60), 60, 1020)
    tp = at("18", "TAPE") - .3; bd = at("18", "BADLY") - .2
    rng = np.random.default_rng(8)
    c.new_path(); pts = [(540 + (260 + rng.uniform(-60, 60)) * math.cos(a), 1250 + (200 + rng.uniform(-50, 50)) * math.sin(a)) for a in np.linspace(0, TAU, 13)[:-1]]
    for j, (px, py) in enumerate(pts): (c.move_to if j == 0 else c.line_to)(px, py)
    c.close_path(); shaded(c, (196, 48, 44), 280, 800)
    for k in range(5):
        c.new_path(); c.move_to(320 + k * 90, 1080); c.line_to(360 + k * 80, 1440); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(14); c.stroke()
    n = 0 if t < bd else (6 if t < tp else 6 + int((t - tp) * 20))
    tape_bits(c, 540, 1440, 520, 380, n=min(40, n))
    sock(c, 820, 1060, 120, t, drip=False) if t < bd else None
    tape_roll(c, 880, 1420, 70)
    dino_pjs(c, 200, 1900, 500, eyes="happy", mouth="grin", armR=120)
    if t > tp: plate_sign(c, "TAPE USED: ALL OF IT", 540, 1780, 66, bg=(246, 236, 210), fg=(196, 38, 34))

def s19_dyn(c, t, T, st):
    lounge(c, 1.15)
    window(c, 680, 180, 330, 360, sky_=(170, 196, 220))
    xmas_tree(c, 160, 1500, 520, t)
    owl(c, 560, 1520, 1180, t, eyes="happy" if (t % 2.6) > .15 else "closed", wings=.05 * math.sin(t * 2), hat=True)
    # the wrapped sock on his lap
    rng = np.random.default_rng(8)
    c.new_path(); pts = [(560 + (120 + rng.uniform(-25, 25)) * math.cos(a), 1600 + (90 + rng.uniform(-20, 20)) * math.sin(a)) for a in np.linspace(0, TAU, 13)[:-1]]
    for j, (px, py) in enumerate(pts): (c.move_to if j == 0 else c.line_to)(px, py)
    c.close_path(); shaded(c, (196, 48, 44), 440, 680)
    tape_bits(c, 560, 1690, 220, 170, n=14, seed=2)
    dino_pjs(c, 920, 1900, 460, eyes="happy", mouth="grin", armL=30)
    figure(c, 110, 1900, 480, coat=(60, 112, 128), hood=False, hair=(60, 40, 30), eyes="happy", mouth="smile")
    if t > at("19", "SAVING") - .3: plate_sign(c, "DO NOT OPEN", 560, 1860, 60, bg=(246, 236, 210), fg=(196, 38, 34))

S = {
 "r16_01": lambda: scene(s01_bg, s01_dyn, z=(1.0, 1.04, 540, 1000), rain=0.6, fog=0.2),
 "r16_02": lambda: scene(s02_bg, s02_dyn, z=(1.0, 1.04, 540, 1000), rain=0.5, fog=0.1),
 "r16_03": lambda: scene(clock_tower, s03_dyn, z=(1.0, 1.05, 540, 900), rain=0, fog=0.15),
 "r16_04": lambda: scene(lambda c: None, s04_dyn, z=(1.0, 1.04, 540, 1100), rain=0, fog=0),
 "r16_05": lambda: scene(lambda c: None, s05_dyn, z=(1.0, 1.04, 540, 1200), rain=0.3, fog=0),
 "r16_06": lambda: scene(lambda c: None, s06_dyn, z=(1.0, 1.03, 540, 1200), rain=0.5, fog=0.1),
 "r16_07": lambda: scene(lambda c: None, s07_dyn, z=(1.0, 1.04, 540, 1200), rain=0, fog=0),
 "r16_08": lambda: scene(lambda c: None, s08_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r16_09": lambda: scene(lambda c: None, s09_dyn, z=(1.0, 1.05, 540, 1000), rain=0, fog=0),
 "r16_10": lambda: scene(lambda c: None, s10_dyn, z=(1.0, 1.04, 540, 900), rain=0, fog=0),
 "r16_11": lambda: scene(lambda c: None, s11_dyn, z=(1.0, 1.03, 540, 1100), rain=0, fog=0),
 "r16_12": lambda: scene(lambda c: None, s12_dyn, z=(1.0, 1.08, 840, 1600), rain=0, fog=0),
 "r16_13": lambda: scene(lambda c: None, s13_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r16_14": lambda: scene(lambda c: None, s14_dyn, z=(1.0, 1.05, 540, 700), rain=0, fog=0),
 "r16_15": lambda: scene(lambda c: None, s15_dyn, z=(1.0, 1.04, 540, 1200), rain=0, fog=0),
 "r16_16": lambda: scene(lambda c: None, s16_dyn, z=(1.0, 1.03, 540, 900), rain=0, fog=0),
 "r16_17": lambda: scene(lambda c: None, s17_dyn, z=(1.0, 1.06, 540, 700), rain=0, fog=0),
 "r16_18": lambda: scene(lambda c: None, s18_dyn, z=(1.0, 1.04, 540, 1200), rain=0, fog=0),
 "r16_19": lambda: scene(lambda c: None, s19_dyn, z=(1.0, 1.04, 540, 1100), rain=0, fog=0),
 "r16_20": lambda: endcard("RULE #16", ["NEVER PEEK AT", "YOUR PRESENTS"]),
}
LAST = CAPS.pop("r16_20")
SOUND = {"rain_default": 0.0, "waves_default": 0.0, "drone": 0.2, "rain": {"r16_01": 0.3, "r16_02": 0.3, "r16_05": 0.2, "r16_06": 0.3, "r16_20": 0.5}, "waves": {},
         "hits": [("r16_02", at("02", "OWL"), 60, .5, 2, "thud"), ("r16_02", at("02", "HALL"), 0, .3, 0, "whoosh"),
                  ("r16_03", at("03", "BLINKS") - .1, 300, .2, 3, "boing"), ("r16_03", at("03", "ONCE"), 55, .5, 4, "thud"),
                  ("r16_04", at("04", "SWAPS") - .1, 0, .35, 0, "whoosh"), ("r16_04", at("04", "SOCK"), 220, .3, 3, "boing"),
                  ("r16_05", at("05", "FORTY") - .2, 0, .3, 0, "whoosh"), ("r16_05", at("05", "MATCHED"), 300, .25, 3, "boing"),
                  ("r16_06", at("06", "BLINDFOLDED"), 784, .18, 3, "bell"),
                  ("r16_07", at("07", "NINE"), 300, .25, 3, "boing"),
                  ("r16_08", at("08", "LOOKED"), 988, .18, 3, "bell"),
                  ("r16_11", at("11", "THREE"), 1500, .16, 6, "bell"), ("r16_11", at("11", "DINOSAUR"), 220, .25, 3, "boing"),
                  ("r16_13", at("13", "DARK") - .1, 50, .5, 2, "thud"), ("r16_13", at("13", "ROOF") - .1, 45, .7, 2.5, "thud"),
                  ("r16_14", at("14", "EYES") - .3, 0, .35, 0, "whoosh"), ("r16_14", at("14", "EVERYTHING"), 55, .5, 3, "thud"),
                  ("r16_15", at("15", "WING") - .3, 0, .3, 0, "whoosh"), ("r16_15", at("15", "SOCK"), 220, .3, 3, "boing"),
                  ("r16_16", at("16", "YOU") , 988, .2, 2, "bell"),
                  ("r16_17", at("17", "PRESENT") - .1, 988, .22, 1.5, "bell"), ("r16_17", at("17", "PRESENT") + .2, 1318, .2, 1.5, "bell"),
                  ("r16_18", at("18", "TAPE"), 300, .25, 3, "boing"),
                  ("r16_19", at("19", "SAVING"), 1046, .15, 2, "bell"), ("r16_19", at("19", "SAVING") + .25, 1318, .15, 2, "bell"), ("r16_19", at("19", "SAVING") + .5, 1568, .15, 2, "bell"),
                  ("r16_20", 0.0, 40, .4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview":
        ids = [f"r16_{a}" for a in sys.argv[2].split(",")] if len(sys.argv) > 2 else None
        at_ = tuple(float(a) for a in sys.argv[3].split(",")) if len(sys.argv) > 3 else (0.3, 0.85)
        preview(S, DUR, ids=ids, name=f"sheet_{EPN}", caps=CAPS, at=at_)
    else: render_episode(EPN, S, DUR, "Port Solace - Rule 16 - The Presents.mp4", SOUND, caps=CAPS)
