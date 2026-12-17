import sys, json; sys.path.insert(0, "/home/claude/ep")
import kit
from kit import *
from ep_r2 import harbour_day, hand_pos
from ep_r3 import DEREK
from ep_r4 import MAG
from ep_r5 import ferret_sit
from ep_r8 import stan
import caps as CAP

EPN = "r14"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
PAD = {"21": 1.8, "02": 0.6, "03": 0.7, "04": 0.5, "05": 0.6, "08": 0.6, "10": 0.7, "14": 2.0, "15": 0.8, "16": 0.8, "18": 0.5, "20": 0.9}
DUR = {f"{EPN}_{k:02d}": VO[f"{EPN}_{k:02d}"] + PAD.get(f"{k:02d}", 0.35) for k in range(1, 22)}
RED = {"illegal", "moths", "ate", "shush", "files", "forever", "pegs", "ninety", "jar", "nan", "lighthouse", "dusty", "crossed", "away", "friends", "roof", "cardigan", "wool", "dinner", "scarf", "trousers", "chewing"}
CAPS = CAP.build(EPN, "scripts_r14.json", RED)
def at(k, word, n=0):
    """when the nth use of a word is spoken in line k"""
    return [w[1] for w in CAPS[f"r14_{k}"] if w[0] == word.upper()][n]

PINK = (232, 74, 128)
CREAM = (246, 232, 204)
WOOD = (104, 70, 44)
TAU = 2 * math.pi
FISH = dict(coat=(240, 200, 40), pants=(40, 50, 70), hood=False, hat=("bucket", (240, 200, 40)))
BOOKC = [(150, 52, 46), (52, 84, 120), (64, 108, 78), (186, 146, 70), (96, 66, 110), (172, 160, 136), (60, 62, 74), (176, 96, 56)]

# ---------------- props ----------------
def ell(c, x, y, rx, ry):
    c.new_path(); c.save(); c.translate(x, y); c.scale(max(rx, .01), max(ry, .01)); c.arc(0, 0, 1, 0, TAU); c.restore()

def nan(c, x, foot, h, look=(0, 0), eyes="open", mouth="smile", nose=0.0, armL=12, armR=12, card=True, brows=None, cheeks=0.0, step=0.0, light=1.0, cross=0.0):
    """Nan: white bun, huge glasses, raspberry hand-knitted cardigan."""
    u = h / 2.85; ht = foot - 2.85 * u; tt = foot - 2.16 * u; hip = foot - 1.16 * u
    figure(c, x, foot, h, coat=PINK if card else (236, 226, 214), pants=(96, 92, 120), hood=False, hair=(240, 240, 242), bun=True, eyes="closed", mouth="none", brows="none_" if False else None, armL=armL, armR=armR, step=step, light=light)
    # skirt
    c.move_to(x - .5 * u, hip); c.line_to(x + .5 * u, hip); c.line_to(x + .6 * u, foot - .42 * u); c.line_to(x - .6 * u, foot - .42 * u); c.close_path(); shaded(c, (96, 92, 120), x - .6 * u, x + .6 * u, light)
    if card:
        c.move_to(x - .4 * u, tt); c.line_to(x + .4 * u, tt); c.line_to(x + .54 * u, hip + .16 * u); c.line_to(x - .54 * u, hip + .16 * u); c.close_path(); shaded(c, PINK, x - .54 * u, x + .54 * u, light)
        # knit pattern
        c.save(); c.move_to(x - .4 * u, tt); c.line_to(x + .4 * u, tt); c.line_to(x + .54 * u, hip + .16 * u); c.line_to(x - .54 * u, hip + .16 * u); c.close_path(); c.clip(); c.new_path()
        c.set_source_rgba(*col(CREAM), .85); c.set_line_width(.028 * u)
        for row in (.34, .78):
            for k in range(13):
                px = x - .54 * u + k * .09 * u; py = tt + (row + (.07 if k % 2 else 0)) * u
                (c.move_to if k == 0 else c.line_to)(px, py)
            c.stroke()
        c.set_source_rgba(.3, 0, .1, .16); c.set_line_width(.012 * u)
        for k in range(18):
            for j in range(19):
                px, py = x - .54 * u + k * .062 * u, tt + j * .062 * u
                c.move_to(px, py); c.line_to(px + .03 * u, py + .035 * u); c.line_to(px + .06 * u, py)
        c.stroke(); c.restore()
        c.rectangle(x - .045 * u, tt + .02 * u, .09 * u, 1.14 * u); c.set_source_rgb(*col(PINK, .72 * light)); c.fill()
        for k in range(4): ell(c, x, tt + (.17 + k * .28) * u, .04 * u, .04 * u); shaded(c, CREAM, x - .04 * u, x + .04 * u, light)
        c.rectangle(x - .54 * u, hip + .06 * u, 1.08 * u, .1 * u); shaded(c, (200, 52, 104), x - .54 * u, x + .54 * u, light)
    # face: cover the stock eyes, then big glasses
    fy = ht + .31 * u; c.rectangle(x - .24 * u, fy - .16 * u, .48 * u, .22 * u); shaded(c, (214, 172, 132), x - .31 * u, x + .31 * u, light, edge=False)
    for sg in (-1, 1):
        ex = x + sg * .145 * u; r = .125 * u
        ell(c, ex, fy, r, r); c.set_source_rgb(*col((250, 250, 248), light)); c.fill_preserve(); c.set_source_rgb(.16, .12, .2); c.set_line_width(.028 * u); c.stroke()
        c.set_source_rgb(.07, .05, .06)
        if eyes in ("closed", "happy"):
            c.set_line_width(.03 * u); c.new_path()
            if eyes == "happy": c.arc(ex, fy + .035 * u, .06 * u, math.pi * 1.1, math.pi * 1.9)
            else: c.move_to(ex - .07 * u, fy - .02 * u); c.line_to(ex, fy + .015 * u); c.line_to(ex + .07 * u, fy - .02 * u)
            c.stroke()
        else:
            pr = {"wide": .04, "narrow": .05}.get(eyes, .052) * u
            ell(c, ex + (look[0] - sg * cross) * .06 * u, fy + look[1] * .06 * u, pr, pr); c.fill()
            if eyes == "narrow":
                c.new_path(); c.arc(ex, fy, r * .98, math.pi * 1.04, math.pi * 1.96); c.close_path(); c.set_source_rgb(*col((206, 164, 126), light)); c.fill()
        if brows:
            yi, yo = {"worried": (-.2, -.15), "angry": (-.14, -.19), "raised": (-.21, -.19)}[brows]
            c.set_source_rgb(.8, .8, .82); c.set_line_width(.035 * u); c.move_to(ex - sg * .06 * u, fy + yi * u); c.line_to(ex + sg * .08 * u, fy + yo * u); c.stroke()
    c.move_to(x - .03 * u, fy); c.line_to(x + .03 * u, fy); c.set_source_rgb(.16, .12, .2); c.set_line_width(.028 * u); c.stroke()
    if cheeks:
        for sg in (-1, 1): ell(c, x + sg * .24 * u, fy + .17 * u, .1 * u * cheeks, .085 * u * cheeks); c.set_source_rgba(*col((236, 120, 110)), .75); c.fill()
    nr = (.045 + .05 * nose) * u; ell(c, x, fy + .1 * u, nr * 1.15, nr); shaded(c, tuple(int(a + (b - a) * min(1, nose)) for a, b in zip((222, 160, 130), (236, 80, 80))), x - nr, x + nr, light)
    my = fy + .215 * u; c.set_source_rgb(.12, .05, .06); c.set_line_width(.026 * u); c.new_path()
    if mouth == "smile": c.arc(x, my - .05 * u, .075 * u, .2 * math.pi, .8 * math.pi); c.stroke()
    elif mouth == "grin": c.arc(x, my - .03 * u, .085 * u, 0, math.pi); c.close_path(); c.fill()
    elif mouth == "line": c.move_to(x - .05 * u, my); c.line_to(x + .05 * u, my); c.stroke()
    elif mouth == "o": ell(c, x, my, .035 * u, .045 * u); c.fill()
    elif mouth == "big": ell(c, x, my + .02 * u, .12 * u, .085 * u); c.fill()
    elif mouth == "wobble":
        for k in range(25): (c.move_to if k == 0 else c.line_to)(x - .08 * u + k * .00667 * u, my + .016 * u * math.sin(k * TAU / 8))
        c.stroke()
    elif mouth == "frown": c.arc(x, my + .06 * u, .07 * u, 1.2 * math.pi, 1.8 * math.pi); c.stroke()

def moth(c, x, y, s, flap, ang, colr, eyes=0.0, light=1.0):
    c.save(); c.translate(x, y); c.rotate(ang)
    f = .35 + .65 * abs(flap)
    for sg in (-1, 1):
        c.new_path(); c.move_to(0, -.1 * s); c.line_to(sg * .62 * s * f, -.48 * s); c.line_to(sg * .7 * s * f, .02 * s); c.line_to(sg * .34 * s * f, .12 * s); c.line_to(sg * .44 * s * f, .42 * s); c.line_to(0, .22 * s); c.close_path()
        c.set_source_rgb(*col(colr, light * (1.0 if sg < 0 else .8))); c.fill()
        if s > 26: ell(c, sg * .4 * s * f, -.18 * s, .09 * s * f, .09 * s); c.set_source_rgb(*col(colr, light * .5)); c.fill()
    ell(c, 0, 0, .07 * s, .3 * s); c.set_source_rgb(*col(colr, light * .42)); c.fill()
    if eyes > 0:
        for sg in (-1, 1):
            ell(c, sg * .13 * s, -.2 * s, .13 * s, .13 * s * eyes); c.set_source_rgb(1, 1, .92); c.fill()
            ell(c, sg * .13 * s, -.15 * s, .06 * s, .06 * s * eyes); c.set_source_rgb(.04, .03, .05); c.fill()
    c.restore()

# --- Mrs Hush: a lady made of moths. Unit space: x -.5...5, y 0 (top of bun) .. 1 (hem) ---
HC, YB = .0, .0
SHOULD = .395
ARMS = {"down": [[(-.16, .42), (-.22, .56), (-.06, .62)], [(.16, .42), (.22, .56), (.06, .62)]],
        "shush": [[(-.16, .42), (-.24, .56), (-.1, .64)], [(.16, .42), (.27, .5), (.03, .335)]],
        "eat": [[(-.16, .42), (-.25, .52), (-.08, .42)], [(.16, .42), (.25, .52), (.08, .42)]],
        "up": [[(-.16, .42), (-.32, .36), (-.4, .2)], [(.16, .42), (.32, .36), (.4, .2)]]}
def _pts(pose, n=560, seed=5):
    r = np.random.default_rng(seed); out = []
    def add(k, fn, colr, size):
        for _ in range(k):
            x, y = fn(); v = r.uniform(.82, 1.14); out.append((x, y, tuple(min(255, int(a * v)) for a in colr), size * r.uniform(.85, 1.2), r.uniform(0, TAU), r.uniform(0, TAU)))
    def disc(cx, cy, rx, ry):
        a, q = r.uniform(0, TAU), math.sqrt(r.random()); return cx + rx * q * math.cos(a), cy + ry * q * math.sin(a)
    def dress():
        y = SHOULD + (1 - SHOULD) * r.random() ** .8; f = (y - SHOULD) / (1 - SHOULD)
        w = .155 - .06 * math.sin(math.pi * min(1, f / .62)) + .2 * max(0, f - .3) ** 1.1; return r.uniform(-w, w), y
    add(int(n * .5), dress, (118, 92, 128), .052)
    for arm in ARMS[pose]:
        def seg(arm=arm):
            k = r.integers(2); a, b = arm[k], arm[k + 1]; q = r.random(); return a[0] + (b[0] - a[0]) * q + r.normal(0, .014), a[1] + (b[1] - a[1]) * q + r.normal(0, .014)
        add(int(n * .085), seg, (140, 112, 148), .044)
    add(int(n * .05), lambda: disc(0, .05, .065, .055), (150, 140, 136), .042)
    add(int(n * .12), lambda: disc(0, .165, .135, .115), (158, 148, 142), .044)
    add(int(n * .16), lambda: disc(0, .225, .112, .125), (232, 216, 184), .04)
    return out
PTS = {p: _pts(p) for p in ARMS}

def hush(c, x, foot, h, t=0.0, pose="down", eyes="open", mouth="line", brows=None, look=(0, 0), scatter=0.0, light=1.0, spin=0.0, face=True):
    Y = lambda v: foot - h + v * h; X = lambda v: x + v * h
    g = 1 - ease(scatter * 1.6)
    if g > 0.02:   # soft body under the moths so the shape reads
        c.new_path(); c.move_to(X(-.14), Y(SHOULD)); c.curve_to(X(-.06), Y(.6), X(-.14), Y(.75), X(-.27), Y(1.0)); c.line_to(X(.27), Y(1.0)); c.curve_to(X(.14), Y(.75), X(.06), Y(.6), X(.14), Y(SHOULD)); c.close_path(); c.set_source_rgba(*col((58, 42, 68), light), .9 * g); c.fill()
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(.05 * h); c.set_source_rgba(*col((66, 48, 76), light), .9 * g)
        for arm in ARMS[pose]: c.move_to(X(arm[0][0]), Y(arm[0][1])); c.line_to(X(arm[1][0]), Y(arm[1][1])); c.line_to(X(arm[2][0]), Y(arm[2][1])); c.stroke()
        ell(c, X(0), Y(.05), .06 * h, .05 * h); c.set_source_rgba(*col((110, 100, 98), light), .9 * g); c.fill()
        ell(c, X(0), Y(.175), .13 * h, .115 * h); c.fill_preserve(); c.fill()
        ell(c, X(0), Y(.235), .107 * h, .12 * h); c.set_source_rgba(*col((206, 188, 158), light), .95 * g); c.fill()
    for k, (px, py, cl, s, p1, p2) in enumerate(PTS[pose]):
        jx, jy = .012 * math.sin(t * 2.2 + p1 * 3) , .012 * math.cos(t * 2.7 + p2 * 3)
        sx, sy = px + jx, py + jy
        if scatter > 0:
            a = p1 + spin * (1 + .3 * math.sin(p2)); R = scatter * (.35 + .75 * (p2 / TAU)); sx += R * math.cos(a) * .9; sy += R * math.sin(a) * .9 + .1 * scatter * math.sin(t + p2)
        moth(c, X(sx), Y(sy), s * h * (1 + .3 * scatter), math.sin(t * 13 + p1 * 5), .5 * math.sin(p2 * 3 + t * .9), cl, light=light)
    if not face or g < .3: return
    ey = .225
    for sg in (-1, 1):
        ex = X(sg * .05); yy = Y(ey); r = (.043 if eyes != "wide" else .05) * h
        if eyes in ("happy", "closed"):
            c.set_source_rgb(.12, .07, .12); c.set_line_width(.011 * h); c.new_path()
            if eyes == "happy": c.arc(ex, yy + .012 * h, .03 * h, math.pi * 1.1, math.pi * 1.9)
            else: c.arc(ex, yy - .008 * h, .03 * h, .1 * math.pi, .9 * math.pi)
            c.stroke()
        else:
            ell(c, ex, yy, r, r); c.set_source_rgb(*col((255, 252, 236), light)); c.fill()
            q = r * (.42 if eyes == "wide" else .52)
            ell(c, ex + look[0] * r * .42, yy + look[1] * r * .42, q, q); c.set_source_rgb(.06, .03, .07); c.fill()
            ell(c, ex + look[0] * r * .42 + q * .3, yy + look[1] * r * .42 - q * .35, q * .28, q * .28); c.set_source_rgb(1, 1, 1); c.fill()
            if eyes == "narrow": c.new_path(); c.arc(ex, yy, r * 1.04, math.pi * 1.0, math.pi * 2.0); c.close_path(); c.set_source_rgb(*col((166, 146, 140), light)); c.fill()
        c.new_path(); c.arc(ex, yy, .052 * h, 0, TAU); c.set_source_rgb(*col((222, 178, 70), light)); c.set_line_width(.008 * h); c.stroke()
        if brows:
            yi, yo = {"angry": (-.052, -.082), "worried": (-.09, -.062), "raised": (-.088, -.084)}[brows]
            c.move_to(ex - sg * .035 * h, yy + yi * h); c.line_to(ex + sg * .045 * h, yy + yo * h); c.set_source_rgb(.16, .1, .16); c.set_line_width(.014 * h); c.stroke()
    my = Y(.305); c.set_source_rgb(.2, .06, .12); c.set_line_width(.01 * h); c.new_path()
    if mouth == "line": c.move_to(X(-.03), my); c.line_to(X(.03), my); c.stroke()
    elif mouth == "smile": c.arc(x, my - .025 * h, .035 * h, .15 * math.pi, .85 * math.pi); c.stroke()
    elif mouth == "o": ell(c, x, my, .018 * h, .022 * h); c.fill()
    elif mouth == "frown": c.arc(x, my + .03 * h, .035 * h, 1.2 * math.pi, 1.8 * math.pi); c.stroke()
    if pose == "shush":   # one finger up to the lips
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for g_, cl in ((.006, (40, 28, 48)), (0, (164, 134, 172))):
            c.move_to(X(0), Y(.4)); c.line_to(X(0), Y(.29)); c.set_source_rgb(*col(cl)); c.set_line_width((.03 + 2 * g_) * h); c.stroke()
            rrect(c, X(-.045 - g_), Y(.365 - g_), (.095 + 2 * g_) * h, (.07 + 2 * g_) * h, .03 * h); c.set_source_rgb(*col(cl)); c.fill()
        for k in (.39, .412): c.move_to(X(.004), Y(k)); c.line_to(X(.042), Y(k)); c.set_source_rgb(*col((90, 66, 100))); c.set_line_width(.005 * h); c.stroke()

def loose(c, n, t, seed=1, s=34, box=(0, W, 100, 1250), colr=(196, 182, 160)):
    r = np.random.default_rng(seed)
    for k in range(n):
        a, b, p, q = r.random(4); x = box[0] + (box[1] - box[0]) * a + 60 * math.sin(t * (.6 + p) + q * 9); y = box[2] + (box[3] - box[2]) * b + 40 * math.cos(t * (.8 + q) + p * 9)
        moth(c, x, y, s * (.7 + .6 * p), math.sin(t * 13 + k), .6 * math.sin(t + k), colr)

def books(c, x0, x1, base, hmax, seed=1, light=1.0, fill_=1.0):
    r = np.random.default_rng(seed); x = x0 + 4
    while x < x1 - 14:
        w = min(r.uniform(22, 50), x1 - x - 4); hh = hmax * r.uniform(.66, .95); cl = BOOKC[r.integers(len(BOOKC))]
        if r.random() < fill_:
            c.rectangle(x, base - hh, w, hh); shaded(c, cl, x, x + w, light * r.uniform(.75, 1.05))
            c.set_source_rgba(*col((236, 204, 120), light), .7); c.rectangle(x + 3, base - hh * .82, w - 6, 5); c.rectangle(x + 3, base - hh * .2, w - 6, 5); c.fill()
        x += w + 1

def shelf(c, x0, x1, y0, y1, rows=5, seed=1, light=1.0, fill_=1.0):
    c.rectangle(x0, y0, x1 - x0, y1 - y0); shaded(c, WOOD, x0, x1, light * .55)
    rh = (y1 - y0) / rows
    for k in range(rows):
        books(c, x0 + 22, x1 - 22, y0 + (k + 1) * rh - 12, rh - 30, seed * 31 + k, light, fill_)
        c.rectangle(x0, y0 + (k + 1) * rh - 14, x1 - x0, 20); shaded(c, WOOD, x0, x1, light * 1.1)
    for xx_ in (x0, x1 - 22): c.rectangle(xx_, y0, 22, y1 - y0); shaded(c, WOOD, xx_, xx_ + 22, light * 1.2)
    c.rectangle(x0 - 12, y0 - 26, x1 - x0 + 24, 32); shaded(c, WOOD, x0, x1, light * 1.35)

def library(c, window=True, floor=1500, light=1.0):
    vgrad(c, 0, floor, tuple(v * light for v in (92, 78, 66)), tuple(v * light for v in (120, 102, 84)))
    if window:
        c.new_path(); c.rectangle(410, 420, 260, 700); c.arc(540, 420, 130, math.pi, TAU); c.close_path(); c.set_source_rgb(*col((60, 46, 36), light)); c.fill()
        c.new_path(); c.rectangle(428, 420, 224, 682); c.arc(540, 420, 112, math.pi, TAU); g = cairo.LinearGradient(0, 300, 0, 1100); g.add_color_stop_rgb(0, *col((120, 138, 152), light)); g.add_color_stop_rgb(1, *col((180, 190, 194), light)); c.set_source(g); c.fill()
        c.set_source_rgb(*col((60, 46, 36), light)); c.rectangle(533, 310, 14, 800)
        for y in (420, 640, 860): c.rectangle(428, y, 224, 12)
        c.fill()
        shelf(c, -20, 385, 240, floor, 6, 1, light); shelf(c, 695, 1100, 240, floor, 6, 2, light)
    else: shelf(c, -20, 530, 240, floor, 6, 3, light); shelf(c, 550, 1100, 240, floor, 6, 4, light)
    c.rectangle(0, floor, W, H - floor); g = cairo.LinearGradient(0, floor, 0, H); g.add_color_stop_rgb(0, *col((118, 78, 48), light)); g.add_color_stop_rgb(1, *col((70, 44, 28), light)); c.set_source(g); c.fill()
    c.set_source_rgba(0, 0, 0, .22); c.set_line_width(4)
    for k in range(5): c.move_to(0, floor + 20 + k * k * 22 + k * 20); c.line_to(W, floor + 20 + k * k * 22 + k * 20)
    c.stroke()

def lamp(c, x, y, s=1.0):
    ell(c, x, y, 60 * s, 14 * s); shaded(c, (190, 150, 70), x - 60 * s, x + 60 * s); c.rectangle(x - 7 * s, y - 130 * s, 14 * s, 130 * s); shaded(c, (190, 150, 70), x - 7 * s, x + 7 * s)
    g = cairo.RadialGradient(x, y - 110 * s, 10, x, y - 110 * s, 260 * s); g.add_color_stop_rgba(0, 1, .9, .55, .5); g.add_color_stop_rgba(1, 1, .9, .55, 0); c.set_source(g); c.rectangle(x - 260 * s, y - 370 * s, 520 * s, 420 * s); c.fill()
    c.new_path(); c.arc(x, y - 110 * s, 95 * s, math.pi, TAU); c.close_path(); shaded(c, (36, 140, 92), x - 95 * s, x + 95 * s)

def desk(c, y, x0=0, x1=W, hgt=700):
    c.rectangle(x0, y, x1 - x0, 46); shaded(c, (160, 108, 66), x0, x1); c.rectangle(x0 + 20, y + 46, x1 - x0 - 40, hgt); shaded(c, (116, 76, 46), x0, x1, .9)

def plate_sign(c, text, x, y, size=70, bg=(34, 34, 40), fg=(238, 206, 120)):
    c.select_font_face("Anton"); c.set_font_size(size); e = c.text_extents(text)
    rrect(c, x - e[2] / 2 - 34, y - size * 1.12, e[2] + 68, size * 1.5, 14); c.set_source_rgb(*col(bg)); c.fill_preserve(); c.set_source_rgb(*col(fg)); c.set_line_width(5); c.stroke(); text_center(c, text, x, y, size, fg)

def book_open(c, x, y, w, title=None, colr=(150, 52, 46)):
    for sg in (-1, 1):
        c.move_to(x, y - .02 * w); c.line_to(x + sg * .5 * w, y - .1 * w); c.line_to(x + sg * .5 * w, y - .72 * w); c.line_to(x, y - .62 * w); c.close_path(); shaded(c, colr, x - .5 * w, x + .5 * w, 1 if sg < 0 else .85)
    if title:
        for k, ln in enumerate(title): text_center(c, ln, x, y - .36 * w + k * .17 * w, .15 * w, (246, 228, 180))

def peg(c, x, y, s):
    for sg in (-1, 1):
        c.save(); c.translate(x + sg * .1 * s, y); c.rotate(sg * .12); rrect(c, -.1 * s, -.1 * s, .2 * s, 1.0 * s, .06 * s); shaded(c, (226, 188, 130), -.1 * s, .1 * s); c.restore()
    c.rectangle(x - .24 * s, y + .3 * s, .48 * s, .1 * s); shaded(c, (170, 174, 180), x - .24 * s, x + .24 * s)

def puffs(c, x, foot, h, s=1.0, red=(230, 110, 96)):
    u = h / 2.85; fy = foot - 2.85 * u + .31 * u
    for sg in (-1, 1): ell(c, x + sg * .25 * u, fy + .16 * u, .13 * u * s, .12 * u * s); shaded(c, red, x + sg * .25 * u - .13 * u, x + sg * .25 * u + .13 * u, 1.05)

def dust(c, t, n=80, seed=3, y0=0, y1=H, a=.5, fall=60):
    r = np.random.default_rng(seed)
    for k in range(n):
        x, y, s, p = r.random(4); px = x * W + 30 * math.sin(t + p * 9); py = y0 + ((y * (y1 - y0) + t * fall * (.5 + s)) % (y1 - y0))
        ell(c, px, py, 3 + 6 * s, 3 + 6 * s); c.set_source_rgba(.95, .9, .78, a * (.4 + .6 * p)); c.fill()

def reader(c, k, x, foot, h, **kw):
    P = [dict(coat=(90, 60, 110), hair=(60, 40, 30)), dict(coat=(60, 112, 128), hair=(190, 150, 80)), dict(coat=(150, 120, 60), hair=(40, 36, 34)), dict(coat=(150, 70, 60), hair=(120, 70, 40))][k % 4]
    figure(c, x, foot, h, hood=False, **P, **kw)

# ---------------- scenes ----------------
def s01_bg(c):
    library(c)
    board(c, 90, 330, 900, 800, [("PORT SOLACE - RULE #14", 90, 54, (120, 34, 30)), ("SNEEZING", 265, 160, (25, 25, 28)), ("IN THE LIBRARY", 420, 112, (25, 25, 28)), ("IS ILLEGAL", 590, 140, (196, 38, 34)), ("(YES, EVEN A LITTLE ONE)", 710, 56, (90, 80, 70))], post=False, light=1.0)
    c.set_source_rgb(.2, .15, .1); c.set_line_width(8)
    for x in (200, 880): c.move_to(x, 330); c.line_to(x, 0)
    c.stroke()
def s01_dyn(c, t, T, st):
    desk(c, 1640); lamp(c, 180, 1640, 1.3); loose(c, 14, t, box=(60, 1020, 1120, 1600), s=44)

def s02_dyn(c, t, T, st):
    r = at("02", "SHE"); p = ease((t - r) / 1.1)
    if t < r:
        loose(c, 5 + int(14 * t), t, box=(200, 880, 450, 1350), s=40)
    else:
        hush(c, 540, 1750, 1480, t, pose="down", eyes="open" if p > .97 else "closed", mouth="line", brows="raised", scatter=.75 * (1 - p), spin=3 * (1 - p))
    desk(c, 1640); lamp(c, 170, 1640, 1.2)
    plate_sign(c, "MRS HUSH - LIBRARIAN", 640, 1780, 74)

def grey_card(c, x, foot, h, holes):
    Y = lambda v: foot - h + v * h; X = lambda v: x + v * h
    for sg in (-1, 1):
        c.move_to(X(sg * .12), Y(.385)); c.line_to(X(sg * .18), Y(.4)); c.line_to(X(sg * .27), Y(.56)); c.line_to(X(sg * .2), Y(.6)); c.close_path(); shaded(c, (120, 150, 130), X(-.27), X(.27))
    c.move_to(X(-.14), Y(.385)); c.line_to(X(.14), Y(.385)); c.line_to(X(.17), Y(.72)); c.line_to(X(-.17), Y(.72)); c.close_path(); shaded(c, (120, 150, 130), X(-.17), X(.17))
    c.set_source_rgb(*col((80, 106, 90))); c.set_line_width(.008 * h); c.move_to(x, Y(.39)); c.line_to(x, Y(.72)); c.stroke()
    for k in range(3): ell(c, x, Y(.45 + k * .09), .012 * h, .012 * h); c.set_source_rgb(.95, .9, .8); c.fill()
    r = np.random.default_rng(8)
    for k in range(int(26 * holes)):
        hx, hy, q = r.uniform(-.16, .16), r.uniform(.4, .71), r.uniform(.02, .05)
        ell(c, X(hx), Y(hy), q * h, q * h * .9); c.set_source_rgb(*col((62, 46, 72))); c.fill()
def s03_dyn(c, t, T, st):
    a, b = at("03", "SHE"), at("03", "SHE", 1)
    fl = 26 * math.sin(t * 2.2); x = 540 + (110 * math.sin(t * 1.5) if t < a else 0)
    done = ease((t - b - .1) / .5)
    hush(c, x, 1800 + fl, 1480, t, pose="down", eyes="narrow" if t < a else ("open" if t < b else "happy"), mouth="line" if t < b else "smile", look=(.8 * math.sin(t * 1.5), 0) if t < a else (0, .7))
    if a <= t and done < 1:
        grey_card(c, x, 1800 + fl, 1480, 0 if t < b else done)
        for k in range(16 if t > b else 4): moth(c, x + 230 * math.sin(k * 2.4 + t * 3), 1150 + 260 * math.cos(k * 1.7 + t * 2.3) + fl, 70, math.sin(t * 14 + k), .5 * math.sin(k + t), (232, 216, 184))
    if done >= 1 and t > b + .7:
        q = t - b - .7
        for k in range(3): ell(c, 500 + 40 * k, 1500 + 60 * k + 700 * q * q, 20, 20); shaded(c, CREAM, 480 + 40 * k, 520 + 40 * k)
        bubble(c, 760, 330, "BURP.", 110, tail=(-1, 1))

def shh(c, x, y, size, a=1.0):
    c.select_font_face("Anton"); c.set_font_size(size); s = "SHHHHHH"; e = c.text_extents(s); c.move_to(x - e[2] / 2 - e[0], y); c.text_path(s); c.set_source_rgba(.1, .05, .12, a); c.set_line_width(22); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke_preserve(); c.set_source_rgba(1, .97, .86, a); c.fill()
def s04_dyn(c, t, T, st):
    a = at("04", "PENCIL"); s = at("04", "SHUSH")
    if t < a + .75:
        desk(c, 1560); reader(c, 1, 540, 1980, 1150, eyes="wide" if t > a + .3 else "open", mouth="o" if t > a + .3 else "line", armR=30)
        desk(c, 1640); lamp(c, 150, 1640, 1.2); book_open(c, 520, 1800, 330)
        q = max(0, t - .5); y = min(1600, 900 + 1500 * q * q); y -= 60 * abs(math.sin(q * 9)) * math.exp(-q * 3) if y >= 1600 else 0
        c.save(); c.translate(860, y); c.rotate(.4 + q * 4 if y < 1500 else 1.35); c.rectangle(-14, -110, 28, 190); shaded(c, (244, 196, 60), -14, 14); c.move_to(-14, 80); c.line_to(14, 80); c.line_to(0, 122); c.close_path(); c.set_source_rgb(*col((236, 208, 170))); c.fill(); c.rectangle(-14, -136, 28, 28); c.set_source_rgb(*col((230, 110, 120))); c.fill(); c.restore()
        if t > a + .2: text_center(c, "tink.", 900, 1500, 80, (250, 240, 210))
    else:
        k = 8 * math.sin(t * 60) if t > s else 0
        hush(c, 540 + k, 2250, 2250, t, pose="shush", eyes="wide" if t > s else "narrow", mouth="o", brows="angry", look=(0, .8))
        reader(c, 1, 540, 2060, 480, eyes="closed" if t > s else "up", mouth="tight" if t > s else "o", armL=20, armR=20)
        if t > s:
            p = ease((t - s) / .35); shh(c, 540 + k, 300, 130 + 110 * p)

def s05_bg(c):
    library(c, window=False, floor=1700, light=.8)
    c.rectangle(0, 560, W, 1000); shaded(c, WOOD, 0, W, .5)
    for y in (540, 1540): c.rectangle(0, y, W, 44); shaded(c, WOOD, 0, W, 1.3)
    books(c, -10, 330, 1540, 1000, 5); books(c, 760, 1090, 1540, 1000, 12)
def s05_dyn(c, t, T, st):
    f = at("05", "FILES"); u_ = at("05", "UNDER"); p = ease((t - f) / .35)
    vis = [(395, 1), (545, 0), (700, 2)]
    for k, (x, who) in enumerate(vis):
        yy = 1540 - (0 if k != 1 else 1300 * (1 - p)); wob = 0 if k != 1 or p < 1 else 8 * math.exp(-(t - f - .35) * 5) * math.sin((t - f) * 40)
        c.save(); c.translate(x + wob, 0); c.scale(.42, 1)
        bl = ((t + k * .7) % 2.1) < .12
        if k == 1: figure(c, 0, yy, 900, coat=(60, 150, 110), hood=False, hair=(70, 46, 30), eyes="closed" if bl else "wide", mouth="o" if t < u_ else "frown", armL=0, armR=0)
        else: reader(c, who + 1, 0, yy, 900, eyes="closed" if bl else "open", mouth="line", armL=0, armR=0)
        c.restore()
    if p >= 1:
        for x in (470, 622): c.rectangle(x - 10, 620, 20, 920); shaded(c, BOOKC[3], x - 10, x + 10)
    c.rectangle(0, 1540, W, 44); shaded(c, WOOD, 0, W, 1.3)
    if t > u_ - .1:
        q = ease((t - u_ + .1) / .25); text_y = 330; c.save(); c.translate(540, 330); c.scale(q, q); c.translate(-540, -330)
        rrect(c, 300, 150, 480, 330, 20); c.set_source_rgb(*col((246, 236, 210))); c.fill(); text_center(c, "S", 540, 380, 250, (196, 38, 34)); text_center(c, "SNEEZERS", 540, 455, 60, (40, 36, 40)); c.restore()
    for k, w_ in enumerate((395, 545, 700)):
        if k != 1 or p >= 1: rrect(c, w_ - 66, 1600, 132, 60, 8); c.set_source_rgb(*col((246, 236, 210))); c.fill(); text_center(c, ["1962", "TODAY", "1987"][k], w_, 1648, 46, (40, 36, 40))

def s06_dyn(c, t, T, st):
    pg = at("06", "FISHERMEN")
    for k, x in enumerate((270, 810)):
        h = 1180; u = h / 2.85
        figure(c, x, 1980, h, **FISH, eyes="narrow" if (t + k) % 2.4 > .14 else "closed", mouth="tight", armL=12, armR=12)
        p = ease((t - pg - k * .18) / .25); fy = 1980 - 2.85 * u + .36 * u
        if p > 0: peg(c, x, fy - 260 * (1 - p), .42 * u)
    desk(c, 1640); lamp(c, 540, 1640, 1.1)
    book_open(c, 250, 1800, 340, ["FISH"], (52, 84, 120)); book_open(c, 830, 1800, 340, ["MORE", "FISH"], (64, 108, 78))
    if t > at("06", "NOSES") - .3: bubble(c, 560, 330, "DIS IS A GOOD BOOG.", 88, tail=(-1, 1))

def s07_bg(c):
    harbour_day(c); c.rectangle(0, 1500, W, 420); shaded(c, (150, 150, 156), 0, W, .8, edge=False)
def s07_dyn(c, t, T, st):
    y0, b = at("07", "NINETEEN"), at("07", "HE'S") if any(w[0] == "HE'S" for w in CAPS["r14_07"]) else T * .7
    late = t > b; sh = (5 if late else 2) * math.sin(t * 40)
    figure(c, 400 + sh, 1840, 1250, **DEREK, eyes="wide", mouth="tight", brows="worried", armL=14, armR=14 if not late else 60)
    puffs(c, 400 + sh, 1840, 1250, 1.0 + (.18 * math.sin(t * 5) + .25 if late else 0), (232, 130, 110) if not late else (226, 70, 60))
    u = 1250 / 2.85; fy = 1840 - 2.85 * u + .36 * u; ell(c, 400 + sh, fy + .05 * u, .07 * u, .06 * u); shaded(c, (232, 80, 70), 400 - .07 * u, 400 + .07 * u)
    # calendar
    yr = 1994 if not late else min(2026, 1994 + int((t - b) / .9 * 32))
    c.rectangle(690, 420, 330, 360); c.set_source_rgb(.98, .97, .94); c.fill(); c.rectangle(690, 420, 330, 90); c.set_source_rgb(*col((196, 38, 34))); c.fill(); text_center(c, "TODAY IS", 855, 490, 60, (255, 250, 240)); text_center(c, str(yr), 855, 690, 150, (30, 30, 36))
    if late:
        for sg in (-1, 1):
            for k in range(3):
                ph = (t * 1.6 + k / 3) % 1; ell(c, 400 + sg * (170 + 130 * ph), 1840 - 2.6 * u - 60 * ph, 14 + 30 * ph, 14 + 30 * ph); c.set_source_rgba(1, 1, 1, .7 * (1 - ph)); c.fill()

def s08_bg(c):
    vgrad(c, 0, 1400, (120, 44, 50), (84, 30, 38)); c.rectangle(0, 1400, W, 520); shaded(c, (90, 60, 40), 0, W, .9, edge=False)
    c.rectangle(60, 300, 330, 420); shaded(c, (200, 160, 70), 60, 390); c.rectangle(90, 330, 270, 360); c.set_source_rgb(*col((70, 96, 110))); c.fill(); ferret_sit(c, 225, 690, 190, chain_=True)
def s08_dyn(c, t, T, st):
    o = at("08", "NOBODY"); late = t > o
    ferret_sit(c, 330, 1640, 620, blink=(t % 1.9) < .12, chain_=True)
    desk(c, 1560)
    sh = (4 + (12 if late else 0)) * math.sin(t * 47); x = 750 + sh; hop = 18 * abs(math.sin(t * 12)) if late else 0; b = 1560 - hop
    rrect(c, x - 190, b - 560, 380, 560, 60); c.set_source_rgba(.72, .86, .9, .4); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .8); c.set_line_width(8); c.stroke()
    for k in range(13):
        a = t * (3 + k % 4) + k * 2.1; px, py = x + 130 * math.sin(a), b - 270 + 200 * math.cos(a * 1.3 + k); ell(c, px, py, 46, 40); c.set_source_rgba(.62, .9, .62, .75); c.fill()
        for sg in (-1, 1): ell(c, px + sg * 14, py - 4, 7, 9); c.set_source_rgb(.05, .12, .06); c.fill()
    rrect(c, x - 205, b - 640, 410, 100, 18); shaded(c, (196, 160, 80), x - 205, x + 205)
    rrect(c, x - 160, b - 535, 320, 190, 10); c.set_source_rgb(*col((246, 236, 210))); c.fill(); text_center(c, "SNEEZES", x, b - 455, 72, (30, 30, 36)); text_center(c, "DO NOT OPEN", x, b - 375, 52, (196, 38, 34))

def parlour(c):
    vgrad(c, 0, 1350, (226, 206, 190), (206, 182, 166))
    for k in range(9):
        for j in range(9): ell(c, 60 + k * 120 + (j % 2) * 60, 100 + j * 140, 16, 16); c.set_source_rgba(.85, .45, .5, .35); c.fill()
    c.rectangle(0, 1350, W, 570); shaded(c, (140, 96, 66), 0, W, .85, edge=False)
    c.rectangle(700, 330, 280, 340); shaded(c, (150, 110, 60), 700, 980); c.rectangle(725, 355, 230, 290); c.set_source_rgb(*col((168, 190, 200))); c.fill()
def yarn(c, x, y, r, colr=PINK):
    ell(c, x, y, r, r); shaded(c, colr, x - r, x + r); c.set_source_rgba(1, 1, 1, .35); c.set_line_width(r * .06)
    for k in range(4): c.new_path(); c.arc(x, y - r * (1.4 - k * .4), r * 1.1, .28 * math.pi, .72 * math.pi); c.stroke()
def knitting(c, x, y, s, t, colr, n=6):
    for k in range(n): c.rectangle(x - .5 * s, y + k * .16 * s, s, .16 * s); shaded(c, colr if k % 2 == 0 else CREAM, x - .5 * s, x + .5 * s)
    for sg in (-1, 1):
        c.save(); c.translate(x + sg * .3 * s, y); c.rotate(sg * (.75 + .18 * math.sin(t * 14 + sg))); c.rectangle(-.025 * s, -.75 * s, .05 * s, 1.0 * s); shaded(c, (200, 206, 214), -.03 * s, .03 * s); ell(c, 0, -.75 * s, .06 * s, .06 * s); shaded(c, (230, 190, 70), -.06 * s, .06 * s); c.restore()
def s09_bg(c):
    parlour(c); c.save(); c.rectangle(725, 355, 230, 290); c.clip(); nan(c, 840, 1010, 600); c.restore()
def s09_dyn(c, t, T, st):
    rrect(c, 150, 760, 780, 900, 120); shaded(c, (90, 130, 110), 150, 930)
    nan(c, 540, 2000, 1250 + 6 * math.sin(t * 3), look=(0, .3), eyes="open" if (t % 2) > .12 else "closed", mouth="smile", armL=20, armR=20)
    for x in (130, 790): rrect(c, x, 1280, 160, 520, 60); shaded(c, (80, 118, 100), x, x + 160)
    knitting(c, 540, 1560, 320, t, (70, 150, 180)); yarn(c, 900, 1800, 90, (70, 150, 180))

def s10_wall(c):
    parlour(c); c.rectangle(660, 420, 130, 1420); shaded(c, (238, 208, 110), 660, 790); c.set_source_rgb(.15, .12, .08); c.set_line_width(5)
    for k in range(28): c.move_to(660, 440 + k * 50); c.line_to(660 + (80 if k % 4 == 0 else 40), 440 + k * 50)
    c.stroke()
def s10_night(c):
    sky(c, 1250, (12, 18, 38), (50, 60, 88)); sea(c, 1250, H, (34, 48, 70), (12, 18, 30)); rocks(c, 560, 1330, 480, 150, c=(40, 44, 52))
def s10_dyn(c, t, T, st):
    cut = at("10", "BUT"); z = at("10", "LIGHTHOUSE") - .1
    if t < cut:
        s10_wall(c); nan(c, 420, 1840, 820, look=(.4, -.5), mouth="line", eyes="open"); u = 820 / 2.85
        c.rectangle(380, 1840 - 2.85 * u - .28 * u, 420, 12); c.set_source_rgb(*col((196, 38, 34))); c.fill(); rrect(c, 700, 830, 320, 130, 18); c.set_source_rgb(*col((196, 38, 34))); c.fill(); text_center(c, "4 FT 11", 860, 930, 92, (255, 250, 240))
    else:
        s10_night(c); on = t < z + .15; l_ = lighthouse(c, 790, 1340, 900, dim=.85); lamp_window(c, l_, on)
        lx, ly = l_["lamp"]
        if on:
            a = 2.6 + .5 * math.sin(t * 1.6)
            c.new_path(); c.move_to(lx, ly); c.line_to(lx + 1500 * math.cos(a), ly + 1500 * math.sin(a) * .4 - 160); c.line_to(lx + 1500 * math.cos(a), ly + 1500 * math.sin(a) * .4 + 190); c.close_path(); c.set_source_rgba(1, .93, .65, .35); c.fill()
        ready = t < z - .15
        c.rectangle(0, 1560, W, 360); shaded(c, (60, 58, 66), 0, W, .8, edge=False)
        nan(c, 250, 1860, 780, eyes="closed", mouth="o" if ready else "big", nose=.9, armL=20, armR=20, light=.8, cheeks=1)
        if not ready:
            q = t - z + .15
            for k in range(14):
                ph = min(1, q * 1.8 - k * .03)
                if ph <= 0: continue
                c.set_source_rgba(.9, .95, 1, .7 * max(0, 1 - q * .8)); c.set_line_width(9); x0 = 330 + 380 * ph; y0 = 1200 - 620 * ph + (k - 7) * 30 * (0.4 + ph); c.move_to(x0, y0); c.line_to(x0 - 130, y0 + 190); c.stroke()
        if not on:
            for k in range(3):
                ph = min(1, (t - z) * .5 + k * .1); ell(c, lx + 30 * math.sin(t * 3 + k), ly - 50 - 200 * ph, 24 + 36 * ph, 24 + 36 * ph); c.set_source_rgba(.75, .77, .82, .6 * (1 - ph)); c.fill()

def s11_dyn(c, t, T, st):
    d = at("11", "DUSTY")
    late = t > d - .25
    # the dusty top shelf, close enough to read
    c.rectangle(380, 300, 720, 560); shaded(c, WOOD, 380, 1100, .5); books(c, 400, 700, 830, 470, 4); books(c, 860, 1100, 830, 470, 9)
    tip = .18 * ease((t - 2.0) / .5) if t > 2 else 0
    c.save(); c.translate(780, 830); c.rotate(-tip); rrect(c, -62, -480, 124, 480, 8); shaded(c, (236, 184, 60), -62, 62); c.save(); c.rotate(-math.pi / 2); c.select_font_face("Anton"); c.set_font_size(82); e = c.text_extents("KNITTING"); c.move_to(305 - e[2] / 2, 32); c.set_source_rgb(.45, .08, .2); c.show_text("KNITTING"); c.restore(); c.restore()
    c.rectangle(360, 830, 740, 46); shaded(c, WOOD, 360, 1100, 1.4)
    for k in range(9): ell(c, 400 + k * 85, 830, 60, 12 + 8 * (k % 3)); c.set_source_rgb(*col((204, 196, 180))); c.fill()
    rrect(c, 230, 1640, 420, 60, 12); shaded(c, (160, 108, 66), 230, 650); c.rectangle(270, 1700, 40, 160); shaded(c, WOOD, 270, 310); c.rectangle(570, 1700, 40, 160); shaded(c, WOOD, 570, 610)
    nan(c, 440, 1645 - (8 * abs(math.sin(t * 7)) if not late else 0), 950, look=(.7, -.8), mouth="smile" if not late else "line", eyes="open" if not late else "wide", armR=142, armL=14, brows="raised" if late else None, nose=.35 if late else 0)
    if late:
        dust(c, t, 150, y0=830, y1=1700, a=.8, fall=260)
        rrect(c, 420, 250, 560, 2, 2); c.new_path(); plate_sign(c, "DUSTED: NEVER", 740, 250, 80)

def s12_bg(c): library(c, window=False, floor=1800)
def s12_dyn(c, t, T, st):
    cr = at("12", "EYES"); hold = at("12", "SHE"); n = .3 + .7 * min(1, t / hold)
    tw = 10 * math.sin(t * 34) * (1 if t < cr else .5); sh = 7 * math.sin(t * 50) if t > hold else 0
    if t > hold: c.rectangle(820 + sh, 0, 260, 1800); shaded(c, WOOD, 820, 1080, 1.2); books(c, 850 + sh, 1060 + sh, 700, 420, 6); books(c, 850 + sh, 1060 + sh, 1300, 420, 7)
    nan(c, 480 + sh, 2560, 2350, eyes="wide" if t > cr else "open", cross=1.0 * ease((t - cr) / .3), look=(0, .8 * ease((t - cr) / .3)), mouth="wobble" if t > cr else "line", nose=n + .1 * math.sin(t * 34), brows="worried", armR=58 if t > hold else 10, cheeks=.6 * n)
    dust(c, t, 50, a=.6)

def s13_dyn(c, t, T, st):
    a = at("13", "AND"); g = at("13", "WENT")
    if t < a:
        hush(c, 540, 1420, 1150, t, eyes="wide", mouth="line", brows="raised", look=(0, .8))
        for k, x in enumerate((100, 295, 785, 980)):
            reader(c, k, x, 1560, 760, eyes="wide", mouth="tight", brows="raised"); puffs(c, x, 1560, 760, 1.05 + .06 * math.sin(t * 3 + k))
        nan(c, 540, 1900, 820, eyes="closed", mouth="wobble", nose=1.0, cheeks=1, brows="worried", armL=-10, armR=-10)
    else:
        p = ease((t - g) / .4)
        g_ = cairo.RadialGradient(540, 800, 60, 540, 800, 900); g_.add_color_stop_rgba(0, 1, .92, .65, .75 * p); g_.add_color_stop_rgba(1, 1, .92, .65, 0); c.set_source(g_); c.rectangle(0, 0, W, H); c.fill()
        nan(c, 540, 2300, 1950, eyes="closed" if p < .4 else "happy", mouth="wobble" if p < .4 else "smile", nose=1 - p, cheeks=.6, brows="worried" if p < .4 else None)
        if p > .5:
            for k in range(8): x, y, q = 130 + 820 * ((k * .37) % 1), 250 + 560 * ((k * .61) % 1), .6 + .4 * math.sin(t * 5 + k); c.save(); c.translate(x, y); c.scale(q, q); c.new_path(); [(c.move_to if j == 0 else c.line_to)((46 if j % 2 == 0 else 13) * math.sin(j * math.pi / 4), -(46 if j % 2 == 0 else 13) * math.cos(j * math.pi / 4)) for j in range(8)]; c.close_path(); c.set_source_rgba(1, 1, .85, .95); c.fill(); c.restore()

ACH = VO["r14_14"] + .25
def s14_dyn(c, t, T, st):
    if t < ACH:
        p = t / ACH; sh = 14 * p * math.sin(t * 60)
        nan(c, 540 + sh, 2700 - 120 * p, 2700, eyes="wide" if t < at("14", "WITH") else "closed", cross=1, look=(0, .7), mouth="wobble" if p < .6 else "big", nose=.6 + 1.0 * p, cheeks=1, brows="worried", armL=30 * p, armR=30 * p)
    else:
        q = t - ACH; c.rectangle(0, 0, W, H); c.set_source_rgb(*col((250, 226, 120))); c.fill()
        for k in range(22):
            a = k * TAU / 22 + q * .5; c.move_to(540, 900); c.line_to(540 + 2200 * math.cos(a), 900 + 2200 * math.sin(a)); c.line_to(540 + 2200 * math.cos(a + .14), 900 + 2200 * math.sin(a + .14)); c.close_path(); c.set_source_rgb(*col((240, 120, 70))); c.fill()
        s = 1 + .25 * math.exp(-q * 6) ; sh = 16 * math.exp(-q * 1.2); c.save(); c.translate(540 + sh * math.sin(q * 70), 560 + sh * math.cos(q * 57)); c.rotate(-.1); c.scale(s, s)
        c.select_font_face("Anton"); c.set_font_size(330); e = c.text_extents("ACHOO!"); c.move_to(-e[2] / 2 - e[0], 120); c.text_path("ACHOO!"); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(.1, .04, .06); c.set_line_width(46); c.stroke_preserve(); c.set_source_rgb(1, 1, 1); c.fill(); c.restore()
        nan(c, 540, 1960 + 10 * math.sin(q * 60), 1150, eyes="closed", mouth="big", nose=1.5, cheeks=1, armL=70, armR=70)
        r = np.random.default_rng(2)
        for k in range(26):
            a, v, w = r.uniform(0, TAU), r.uniform(500, 1500), r.integers(len(BOOKC)); c.save(); c.translate(540 + v * q * math.cos(a) * 1.2, 1100 + v * q * math.sin(a)); c.rotate(a + q * 8); c.rectangle(-45, -60, 90, 120); shaded(c, BOOKC[w], -45, 45); c.restore()

def lib_front(c):
    sky(c, 1500, (104, 122, 138), (172, 180, 184)); town(c, -20, W + 20, 1560, sc=.8, dim=.95, windows=.2)
    c.rectangle(0, 1560, W, 360); shaded(c, (118, 118, 122), 0, W, .9, edge=False)
def lib_building(c, sh=0):
    c.rectangle(170 + sh, 980, 740, 640); shaded(c, (176, 150, 122), 170, 910)
    for k in range(5): c.rectangle(200 + k * 160 + sh, 1060, 40, 560); shaded(c, (220, 208, 188), 200 + k * 160, 240 + k * 160)
    for k in (0, 1, 2, 3):
        c.rectangle(262 + k * 160 + sh, 1110, 78, 200); c.set_source_rgb(*col((250, 210, 120))); c.fill()
    c.rectangle(170 + sh, 980, 740, 80); shaded(c, (200, 186, 164), 170, 910); text_center(c, "LIBRARY", 540 + sh, 1048, 70, (60, 46, 36))
    rrect(c, 470 + sh, 1400, 140, 220, 10); shaded(c, (70, 44, 30), 470, 610)
def lib_roof(c, x, y, a):
    c.save(); c.translate(x, y); c.rotate(a); c.move_to(-430, 0); c.line_to(0, -260); c.line_to(430, 0); c.close_path(); shaded(c, (70, 78, 96), -430, 430); c.rectangle(-440, -14, 880, 34); shaded(c, (200, 186, 164), -440, 440); c.restore()
def s15_dyn(c, t, T, st):
    b = at("15", "A") - .1; bk = at("15", "BOOKS") - .5
    if t < b:
        sh = 8 * math.sin(t * 50) * max(0, 1 - t * .5)
        q = max(0, t - .35); y = 980 - 1500 * q + 330 * q * q
        g = cairo.LinearGradient(0, 980, 0, 100); g.add_color_stop_rgba(0, 1, .97, .8, .85); g.add_color_stop_rgba(1, 1, .97, .8, 0); c.move_to(220, 985); c.line_to(860, 985); c.line_to(1000, 0); c.line_to(80, 0); c.close_path(); c.set_source(g); c.fill() if q > 0 else c.new_path()
        if t > bk:
            r = np.random.default_rng(6)
            for k in range(60):
                d, vx, vy, w = r.uniform(0, 1.2), r.uniform(-420, 420), r.uniform(900, 1500), r.integers(len(BOOKC)); e = t - bk - d
                if e <= 0: continue
                bx, by = 540 + vx * e, 1000 - vy * e + 620 * e * e
                if by > 1000 and abs(bx - 540) < 370: continue
                c.save(); c.translate(bx, by); c.rotate(e * 5 + k)
                f = abs(math.sin(e * 12 + k))
                for sg in (-1, 1): c.move_to(0, -44); c.line_to(sg * 62 * (.4 + .6 * f), -56); c.line_to(sg * 62 * (.4 + .6 * f), 36); c.line_to(0, 44); c.close_path(); c.set_source_rgb(*col(BOOKC[w] if sg < 0 else (244, 238, 222))); c.fill()
                c.restore()
        lib_building(c, sh); lib_roof(c, 540 + 60 * q + sh, y, .5 * q)
    else:
        harbour_day(c); sky(c, 1600, (150, 166, 178), (204, 208, 206)); vgrad(c, 1600, H, (110, 150, 90), (70, 104, 60))
        c.rectangle(250, 700, 580, 1000); shaded(c, (170, 166, 156), 250, 830); c.move_to(210, 705); c.line_to(540, 300); c.line_to(870, 705); c.close_path(); shaded(c, (70, 78, 96), 210, 870)
        c.new_path(); c.rectangle(370, 900, 340, 400); c.arc(540, 900, 170, math.pi, TAU); c.close_path(); c.set_source_rgb(*col((48, 44, 48))); c.fill()
        q = t - b; a = .6 * math.sin(q * 7) * min(1, q * 2)
        c.save(); c.translate(540, 780); c.rotate(a); c.move_to(-50, 20); c.curve_to(-120, 60, -110, 270, -160, 320); c.line_to(160, 320); c.curve_to(110, 270, 120, 60, 50, 20); c.close_path(); shaded(c, (220, 176, 70), -160, 160); ell(c, 40 * math.sin(q * 7 + 1), 330, 36, 36); shaded(c, (150, 110, 40), -40, 40); c.restore()
        plate_sign(c, "2 TOWNS AWAY", 540, 230, 100)
        for sg in (-1, 1):
            if q > .3: text_center(c, "DONG", 540 + sg * 395, 620 + 60 * sg, 84, (60, 50, 50))
        figure(c, 210, 1860, 520, coat=(30, 30, 36), hood=False, hair=(150, 150, 150), eyes="wide", mouth="o", armL=100, armR=20)

def open_lib(c, night=False):
    """library with the roof gone"""
    library(c, floor=1500, light=.8 if night else 1.0)
    c.save(); c.new_path(); c.move_to(0, 0); c.line_to(W, 0); c.line_to(W, 520)
    for k, y in enumerate((440, 500, 380, 420, 300, 350, 300, 380, 420, 470, 430, 520)): c.line_to(W - k * W / 11, y)
    c.close_path(); g = cairo.LinearGradient(0, 0, 0, 520)
    a, b = ((14, 20, 44), (44, 52, 86)) if night else ((104, 122, 138), (176, 184, 188))
    g.add_color_stop_rgb(0, *col(a)); g.add_color_stop_rgb(1, *col(b)); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*col((50, 36, 28))); c.set_line_width(14); c.stroke(); c.restore()
def s16_dyn(c, t, T, st):
    a, b = at("16", "TURNED"), at("16", "LOOKED")
    dust(c, t, 160, a=.7 * max(.25, 1 - t / 3), fall=90)
    r = np.random.default_rng(12); e = ease((t - a) / .35)
    if t < b + .1:
        pts = []
        for k in range(120):
            x, y = r.uniform(20, 1060), r.uniform(120, 1420); pts.append((y, x, r.uniform(70, 120), r.random()))
        for k, (y, x, s, p) in enumerate(pts):
            moth(c, x + 18 * math.sin(t * 1.3 + p * 9), y + 14 * math.cos(t * 1.1 + p * 7), s, .55 + .45 * math.sin(t * 9 + k), .25 * math.sin(p * 20), tuple(int(v * (.8 + .35 * p)) for v in ((200, 180, 156) if k % 3 else (132, 104, 142))), eyes=e * (0 if ((t + p * 3) % 3) < .1 else 1))
    else:
        p = ease((t - b - .1) / .4); hush(c, 540, 2000, 1900, t, pose="up", eyes="wide", mouth="line", brows="angry", look=(0, .9), scatter=.3 * (1 - p))
    nan(c, 540, 1900, 800, look=(0, -.8), eyes="wide" if t > a else "closed", mouth="line" if t < a else "wobble", brows="raised" if t > a else None, nose=.25, armL=4, armR=4)

def s17_dyn(c, t, T, st):
    h = at("17", "HAND"); p_ = at("17", "PURE")
    nan(c, 540, 2720, 2500, look=(0, .8), eyes="open", mouth="line", brows="raised", armL=16, armR=16)
    for k in range(12):
        x = 540 + (470 + 40 * math.sin(k * 3)) * math.cos(k * TAU / 12 + t * .25); y = 1120 + 660 * math.sin(k * TAU / 12 + t * .25)
        if abs(x - 540) < 230 and y < 900: continue
        moth(c, x, y, 130, math.sin(t * 11 + k), .2 * math.sin(k + t), (210, 190, 162), eyes=1)
    for k in range(6): x, y, q = 360 + 360 * ((k * .37) % 1), 1080 + 600 * ((k * .61) % 1), .5 + .5 * math.sin(t * 6 + k * 2); c.save(); c.translate(x, y); c.scale(q, q); c.new_path(); [(c.move_to if j == 0 else c.line_to)((50 if j % 2 == 0 else 12) * math.sin(j * math.pi / 4), -(50 if j % 2 == 0 else 12) * math.cos(j * math.pi / 4)) for j in range(8)]; c.close_path(); c.set_source_rgb(1, 1, .9); c.fill(); c.restore()
    if t > p_ - .1: plate_sign(c, "100% WOOL", 540, 260, 130, bg=(246, 236, 210), fg=(196, 38, 34))
    elif t > h - .1: plate_sign(c, "HAND KNITTED", 540, 260, 120, bg=(246, 236, 210), fg=(60, 46, 60))

def s18_dyn(c, t, T, st):
    hush(c, 540, 1980, 1550, t, pose="eat", eyes="open", mouth="frown", brows="worried", look=(0, .9))
    desk(c, 1500); c.rectangle(0, 1490, W, 40); c.set_source_rgb(*col((240, 236, 226))); c.fill()
    for k in range(9): c.move_to(k * 120, 1530); c.line_to(k * 120 + 60, 1600); c.line_to(k * 120 + 120, 1530); c.close_path(); c.set_source_rgb(*col((240, 236, 226))); c.fill()
    ell(c, 540, 1490, 260, 50); shaded(c, (236, 238, 242), 280, 800); ell(c, 540, 1484, 180, 32); shaded(c, (210, 214, 222), 360, 720)
    for x, kind in ((200, 0), (880, 1)):
        c.rectangle(x - 9, 1290, 18, 200); shaded(c, (200, 206, 214), x - 9, x + 9)
        if kind == 0:
            for k in (-1, 0, 1): c.rectangle(x + k * 22 - 5, 1210, 10, 70)
            c.rectangle(x - 27, 1275, 54, 20); c.set_source_rgb(*col((200, 206, 214))); c.fill()
        else: rrect(c, x - 22, 1190, 44, 130, 20); shaded(c, (200, 206, 214), x - 22, x + 22)
    c.set_source_rgba(1, 1, 1, .6); c.set_line_width(3)
    for k in range(5): c.move_to(880, 1200); c.line_to(1080, 1110 + k * 90)
    for k in range(3): c.move_to(930 + k * 50, 1180 - k * 24); c.line_to(930 + k * 50, 1270 + k * 60)
    c.stroke()
    if t > at("18", "NINETEEN") - .2: plate_sign(c, "LAST MEAL: 1912", 540, 260, 106, bg=(246, 236, 210), fg=(60, 46, 60))

def s19_dyn(c, t, T, st):
    g = at("19", "SHE")
    if t < g:
        hush(c, 800, 1880, 1300, t, pose="eat", eyes="happy", mouth="o" if int(t * 6) % 2 else "line")
        nan(c, 260, 1960, 950, look=(.5, .6), mouth="smile", armL=24, armR=24, eyes="open")
        # scarf runs from the needles into her mouth
        x0, y0, x1, y1 = 330, 1560, 800, 1880 - 1300 * (1 - .31)
        n = 34; w = 62
        for k in range(n):
            q = k / n; px = x0 + (x1 - x0) * q; py = y0 + (y1 - y0) * q + 190 * math.sin(math.pi * q)
            st_ = int(k + t * 10) % 4 < 2; ell(c, px, py, w * .62, w * .62); c.set_source_rgb(*col([(70, 150, 180), CREAM][0 if st_ else 1])); c.fill()
        knitting(c, 270, 1540, 230, t * 1.5, (70, 150, 180), n=3); yarn(c, 120, 1800, 80, (70, 150, 180))
        if t > 1.8: plate_sign(c, "SCARF 412", 540, 260, 110, bg=(246, 236, 210), fg=(60, 46, 60))
    else:
        x, foot, h = 360, 1860, 1200; u = h / 2.85; tr = at("19", "TROUSERS"); bare = t > tr - .35
        stan(c, x, foot, h, eyes="wide" if bare else "happy", mouth="o" if bare else "grin", armL=12 if not bare else -14, armR=12 if not bare else -14)
        if bare:
            legs = foot - 1.0 * u
            for sg in (-1, 1):
                lx = x + (.03 * u if sg > 0 else -.48 * u); c.rectangle(lx, legs, .45 * u, .84 * u); shaded(c, (222, 180, 142), lx, lx + .45 * u)
                c.rectangle(lx - .03 * u, legs - .02 * u, .5 * u, .4 * u); shaded(c, (250, 248, 240), lx, lx + .45 * u)
                for k in range(4): ell(c, lx + (.1 + .24 * (k % 2)) * u, legs + (.1 + .17 * (k // 2)) * u, .045 * u, .045 * u); c.set_source_rgb(*col((220, 50, 60))); c.fill()
                c.rectangle(lx + .02 * u, foot - .42 * u, .41 * u, .26 * u); shaded(c, (90, 90, 100), lx, lx + .45 * u)
            hush(c, 820, 1690, 900, t, pose="eat", eyes="happy", mouth="smile", look=(0, 0)); c.save(); c.translate(820, 1085); c.rotate(.1 * math.sin(t * 9))
            for sg in (-1, 1): c.rectangle(-62 if sg < 0 else 6, 0, 56, 170 - 50 * (sg > 0)); shaded(c, (70, 66, 60), -62, 62)
            c.rectangle(-64, -44, 128, 50); shaded(c, (70, 66, 60), -64, 64); c.restore()
        else: loose(c, 14, t, box=(120, 700, 1300, 1800), s=60)

def s20_bg(c):
    open_lib(c, night=True); r = np.random.default_rng(4)
    for k in range(40): ell(c, r.uniform(0, W), r.uniform(0, 290), 3, 3); c.set_source_rgba(1, 1, .9, r.uniform(.4, 1)); c.fill()
    ell(c, 850, 170, 70, 70); c.set_source_rgb(*col((248, 240, 208))); c.fill()
def s20_dyn(c, t, T, st):
    ch = at("20", "APART")
    hush(c, 540, 1560, 1150, t, pose="eat", eyes="happy" if t > ch else "open", mouth=("o" if int(t * 7) % 2 else "line") if t > ch else "line", look=(0, .5), light=.95)
    desk(c, 1600)
    for k, x in enumerate((170, 910)):
        reader(c, k + 1, x, 2000, 900, eyes="open" if (t + k) % 2 > .12 else "closed", mouth="smile"); umbrella(c, x + (130 if k == 0 else -130), 960, 190, [(200, 60, 60), (60, 120, 180)][k])
        c.rectangle(x + (124 if k == 0 else -136), 1150, 12, 470); shaded(c, (30, 30, 32), x - 140, x + 140)
    if t > ch - .1:
        for k in range(40):
            q = k / 39; ell(c, 540 + 200 * math.sin(math.pi * q) + 8 * math.sin(t * 8 + q * 5), 835 + 860 * q, 36, 36); c.set_source_rgb(*col(PINK if int(k + t * 9) % 6 < 3 else CREAM)); c.fill()
    nan(c, 540, 1990, 900, eyes="happy", mouth="smile", armL=24, armR=24, look=(0, .5)); knitting(c, 540, 1690, 190, t * 1.4, PINK, n=3)
    desk(c, 1690, 0, 380); desk(c, 1690, 700, W)
    book_open(c, 180, 1790, 250, None, BOOKC[2]); book_open(c, 900, 1790, 250, None, BOOKC[0])
    if t > ch + .5:
        for k, (x, y) in enumerate(((250, 560), (820, 640), (300, 800))):
            if t > ch + .5 + k * .35: text_center(c, "nom", x, y - 12 * math.sin(t * 6 + k), 110 - 14 * k, (255, 246, 216))

LI = lambda c: library(c)
LF = lambda c: library(c, window=False)
S = {
 "r14_01": lambda: scene(s01_bg, s01_dyn, z=(1.0, 1.05, 540, 800), rain=0, fog=0),
 "r14_02": lambda: scene(LI, s02_dyn, z=(1.0, 1.06, 540, 700), rain=0, fog=0.1),
 "r14_03": lambda: scene(LI, s03_dyn, z=(1.0, 1.04, 540, 800), rain=0, fog=0.1),
 "r14_04": lambda: scene(LI, s04_dyn, z=(1.0, 1.04, 540, 800), rain=0, fog=0),
 "r14_05": lambda: scene(s05_bg, s05_dyn, z=(1.0, 1.05, 540, 900), rain=0, fog=0),
 "r14_06": lambda: scene(LI, s06_dyn, z=(1.0, 1.05, 540, 1000), rain=0, fog=0),
 "r14_07": lambda: scene(s07_bg, s07_dyn, z=(1.0, 1.06, 450, 900), rain=0.3, fog=0.1),
 "r14_08": lambda: scene(s08_bg, s08_dyn, z=(1.0, 1.06, 700, 1200), rain=0, fog=0),
 "r14_09": lambda: scene(s09_bg, s09_dyn, z=(1.0, 1.05, 540, 1000), rain=0, fog=0),
 "r14_10": lambda: scene(s10_wall, s10_dyn, z=(1.0, 1.03, 540, 960), rain=0, fog=0),
 "r14_11": lambda: scene(LF, s11_dyn, z=(1.0, 1.04, 600, 800), rain=0, fog=0),
 "r14_12": lambda: scene(s12_bg, s12_dyn, z=(1.0, 1.1, 480, 850), rain=0, fog=0),
 "r14_13": lambda: scene(LI, s13_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r14_14": lambda: scene(LI, s14_dyn, z=(1.0, 1.0, 540, 900), rain=0, fog=0),
 "r14_15": lambda: scene(lib_front, s15_dyn, z=(1.0, 1.02, 540, 1000), rain=0, fog=0),
 "r14_16": lambda: scene(lambda c: open_lib(c), s16_dyn, z=(1.0, 1.05, 540, 1100), rain=0, fog=0.3),
 "r14_17": lambda: scene(lambda c: open_lib(c), s17_dyn, z=(1.0, 1.06, 540, 1250), rain=0, fog=0),
 "r14_18": lambda: scene(lambda c: open_lib(c), s18_dyn, z=(1.0, 1.05, 540, 900), rain=0, fog=0),
 "r14_19": lambda: scene(parlour, s19_dyn, z=(1.0, 1.03, 540, 1100), rain=0, fog=0),
 "r14_20": lambda: scene(s20_bg, s20_dyn, z=(1.0, 1.04, 540, 900), rain=0.25, fog=0),
 "r14_21": lambda: endcard("RULE #14", ["NEVER SNEEZE", "IN THE LIBRARY"]),
}
LAST = CAPS.pop("r14_21")
SOUND = {"rain_default": 0.12, "waves_default": 0.0, "drone": 0.2, "rain": {**{f"r14_{k}": 0 for k in ("08", "09", "10", "14", "15")}, "r14_07": 0.4, "r14_20": 0.3, "r14_21": 0.5}, "waves": {"r14_07": 0.6, "r14_10": 0.4},
         "hits": [("r14_02", at("02", "SHE"), 0, .4, 0, "whoosh"), ("r14_03", at("03", "SHE", 1) + .75, 150, .3, 5, "boing"), ("r14_04", at("04", "PENCIL") + .25, 1500, .22, 9, "bell"),
                  ("r14_05", at("05", "FILES"), 0, .35, 0, "whoosh"), ("r14_05", at("05", "FILES") + .35, 60, .6, 4, "thud"), ("r14_06", at("06", "FISHERMEN") + .25, 900, .15, 14, "bell"), ("r14_06", at("06", "FISHERMEN") + .43, 1000, .15, 14, "bell"),
                  ("r14_08", at("08", "NOBODY"), 300, .25, 3, "boing"), ("r14_08", at("08", "NOBODY") + .6, 340, .25, 3, "boing"),
                  ("r14_12", at("12", "EYES"), 260, .25, 3, "boing"), ("r14_13", at("13", "WENT"), 784, .2, 2, "bell"), ("r14_13", at("13", "WENT") + .16, 1174, .2, 2, "bell"),
                  ("r14_14", .05, 120, .3, 3, "thud"), ("r14_15", .3, 38, .5, 1.6, "thud"), ("r14_15", .35, 0, .5, 0, "whoosh"), ("r14_15", at("15", "A") + .2, 330, .14, 1.2, "bell"), ("r14_15", at("15", "A") + 1.3, 330, .12, 1.2, "bell"), ("r14_15", at("15", "A") + 2.3, 330, .1, 1.2, "bell"),
                  ("r14_16", at("16", "TURNED"), 70, .4, 1.5, "thud"), ("r14_16", at("16", "LOOKED"), 0, .4, 0, "whoosh"), ("r14_17", at("17", "PURE"), 988, .2, 2, "bell"),
                  ("r14_19", at("19", "TROUSERS") - .35, 220, .35, 2, "boing"), ("r14_21", 0.0, 40, .4, 2.5, "thud")]}

# extra foley on top of the shared mixer: the mass shush, two sneezes, chewing
_mix = kit.mix_audio
def mix_audio(ep, ids, dur, sound):
    _mix(ep, ids, dur, sound)
    SR = 24000; mix, _ = sf.read(f"{EP}/mix_{ep}.wav"); rng = np.random.default_rng(7); st, t = {}, 0.0
    for k in ids: st[k] = t; t += round(dur[k] * FPS) / FPS
    def band(lo, hi, n): return sosfilt(butter(2, [lo, hi], "bandpass", fs=SR, output="sos"), rng.standard_normal(n))
    def put(at_, seg, peak):
        seg = seg * peak / np.abs(seg).max()
        i = int(at_ * SR); n = min(len(seg), len(mix) - i); mix[i:i + n] += seg[:n]
    n = int(1.3 * SR); x = np.arange(n) / SR
    put(st["r14_04"] + at("04", "SHUSH") + .45, band(2500, 9000, n) * np.clip(x / .12, 0, 1) * np.clip((1.3 - x) / .5, 0, 1), .3)
    def sneeze(at_, amp):
        m = int(1.1 * SR); x = np.arange(m) / SR; env = np.clip(x / .015, 0, 1) * np.exp(-x * 4.2)
        f = 520 * np.exp(-x * 1.6) + 160; ph = 2 * np.pi * np.cumsum(f) / SR
        voice = sum(np.sin(ph * h_) / h_ for h_ in range(1, 7)) * .5
        put(at_, band(900, 7000, m) * np.exp(-x * 9) * 1.4 + band(200, 2500, m) * env * .6 + voice * env * np.clip((x - .05) / .05, 0, 1), amp)
    sneeze(st["r14_14"] + ACH, .85); sneeze(st["r14_10"] + at("10", "LIGHTHOUSE") - .25, .4)
    m = int(1.6 * SR); x = np.arange(m) / SR; put(st["r14_14"] + ACH, np.sin(2 * np.pi * 42 * x) * np.exp(-x * 2.2), .3)
    c0 = st["r14_20"] + at("20", "APART") + .5
    for k in range(12): q = int(.09 * SR); put(c0 + k * .2, band(500, 3500, q) * np.hanning(q), .13)
    mix /= np.abs(mix).max() / .92; sf.write(f"{EP}/mix_{ep}.wav", mix.astype(np.float32), SR)
kit.mix_audio = mix_audio

if __name__ == "__main__":
    if sys.argv[1] == "preview":
        ids = [f"r14_{a}" for a in sys.argv[2].split(",")] if len(sys.argv) > 2 else None
        at_ = tuple(float(a) for a in sys.argv[3].split(",")) if len(sys.argv) > 3 else (0.3, 0.85)
        preview(S, DUR, ids=ids, name=f"sheet_{EPN}", caps=CAPS, at=at_)
    else: render_episode(EPN, S, DUR, "Port Solace - Rule 14 - The Library.mp4", SOUND, caps=CAPS)
