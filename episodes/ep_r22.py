import sys, json; sys.path.insert(0, "/home/claude/ep")
import kit
from kit import *
_MIX = kit.mix_audio
from ep_r2 import hand_pos, harbour_day
from ep_r3 import DEREK, street
from ep_r4 import MAG, hall, trophy, table
from ep_r5 import ferret_sit, town_hall
from ep_r6 import ron, STEVE, pub, table_small
from ep_r14 import nan
from ep_r16 import ell, plate_sign, xmas_tree, lounge, window, window_bars, night_house
from ep_r17 import calendar
kit.mix_audio = _MIX   # keep the standard mixer (ep_r14 patches it with its own foley)
import caps as CAP

EPN = "r22"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
PAD = {"20": 1.8, "02": 0.6, "03": 0.7, "04": 0.7, "05": 0.7, "06": 0.6, "07": 0.7, "08": 0.7, "09": 0.7, "10": 0.6, "11": 0.6,
       "12": 0.6, "13": 0.8, "14": 0.8, "15": 0.8, "16": 0.8, "17": 0.7, "18": 0.8, "19": 1.0}
DUR = {f"{EPN}_{k:02d}": VO[f"{EPN}_{k:02d}"] + PAD.get(f"{k:02d}", 0.35) for k in range(1, 21)}
RED = {"illegal", "agnes", "octopus", "pier", "eight", "whistle", "again", "beginning", "new", "year", "cheeks", "one",
       "sneaky", "letters", "postbag", "nobody", "rolled", "eighty", "seven", "winning", "boat", "nan", "lost", "sixty",
       "dark", "eye", "nothing", "biscuit", "long", "good", "arms", "twenty", "rematch", "close"}
CAPS = CAP.build(EPN, "scripts_r22.json", RED)
def at(k, word, n=0):
    """when the nth use of a word is spoken in line k"""
    return [w[1] for w in CAPS[f"r22_{k}"] if w[0].strip(".,?!'") == word.upper()][n]

TAU = 2 * math.pi
CORAL = (234, 112, 86)
CORAL_D = (190, 76, 62)
SUCK = (252, 212, 190)
ME = dict(coat=(60, 112, 128), hood=False, hair=(60, 40, 30))
SIGN = dict(bg=(246, 236, 210), fg=(196, 38, 34))

def me(c, x, foot, h, **kw): figure(c, x, foot, h, **ME, **kw)
def clamp01(v): return max(0.0, min(1.0, v))
def lerp(a, b, p): return a + (b - a) * p

# ---------------- Agnes, the octopus the size of the pier ----------------
def whistle(c, x, y, s, ang=0.0, light=1.0):
    c.save(); c.translate(x, y); c.rotate(ang)
    rrect(c, -.5 * s, -.22 * s, .8 * s, .44 * s, .12 * s); shaded(c, (200, 204, 212), -.5 * s, .3 * s, light)
    ell(c, .3 * s, .04 * s, .3 * s, .3 * s); shaded(c, (200, 204, 212), 0, .6 * s, light)
    ell(c, .3 * s, .04 * s, .12 * s, .12 * s); c.set_source_rgb(.2, .2, .24); c.fill()
    c.restore()

def phweet(c, x, y, size, t, t0, a=1.0):
    if t < t0: return
    p = ((t - t0) % .8) / .8
    text_center(c, "PHWEET!", x, y - 40 * p, size * (1 + .2 * p), (250, 214, 70), alpha=a * (1 - p))

def tentacle(c, p0, pc, p1, w0, t=0.0, ph=0.0, amp=30.0, light=1.0, suck=True, tip_w=.22):
    """a thick tapering arm along a quadratic curve p0 -> pc -> p1, wobbling a little"""
    n = 28; P = []
    for i in range(n + 1):
        u = i / n
        x = (1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * pc[0] + u * u * p1[0]
        y = (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * pc[1] + u * u * p1[1]
        P.append((x, y))
    L, R, N = [], [], []
    for i, (x, y) in enumerate(P):
        a, b = P[max(0, i - 1)], P[min(n, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or 1
        nx, ny = -dy / d, dx / d
        u = i / n
        wob = amp * u * math.sin(u * 5 + t * 2.4 + ph)
        x, y = x + nx * wob, y + ny * wob
        w = w0 * (1 - (1 - tip_w) * u)
        L.append((x + nx * w / 2, y + ny * w / 2)); R.append((x - nx * w / 2, y - ny * w / 2)); N.append((x, y, nx, ny, w))
    c.new_path(); c.move_to(*L[0])
    for q in L[1:]: c.line_to(*q)
    ex, ey, _, _, ew = N[-1]
    c.arc(ex, ey, ew / 2, 0, TAU) if False else None
    for q in reversed(R): c.line_to(*q)
    c.close_path()
    xs = [q[0] for q in L + R]
    shaded(c, CORAL, min(xs), max(xs), light)
    ell(c, ex, ey, ew / 2, ew / 2); c.set_source_rgb(*col(CORAL, light)); c.fill()
    if suck:
        for i in range(3, n - 1, 3):
            x, y, nx, ny, w = N[i]
            ell(c, x - nx * w * .28, y - ny * w * .28, w * .15, w * .15); c.set_source_rgb(*col(SUCK, light)); c.fill()
    return (ex, ey)

def agnes_head(c, x, y, s, t=0.0, eyes="open", look=(0, 0), mouth="smile", light=1.0, brows=None, sweat=0.0):
    """dome head centred at (x, y); s = head height"""
    c.new_path(); c.move_to(x - .5 * s, y + .3 * s)
    c.curve_to(x - .62 * s, y - .3 * s, x - .4 * s, y - .72 * s, x, y - .72 * s)
    c.curve_to(x + .4 * s, y - .72 * s, x + .62 * s, y - .3 * s, x + .5 * s, y + .3 * s)
    c.curve_to(x + .3 * s, y + .5 * s, x - .3 * s, y + .5 * s, x - .5 * s, y + .3 * s)
    c.close_path(); shaded(c, CORAL, x - .62 * s, x + .62 * s, light)
    for (sx, sy, r) in ((-.25, -.48, .06), (.18, -.55, .045), (.32, -.32, .05), (-.36, -.2, .04), (.02, -.4, .035)):
        ell(c, x + sx * s, y + sy * s, r * s, r * s); c.set_source_rgba(*col(CORAL_D, light), .6); c.fill()
    for sg in (-1, 1):
        ell(c, x + sg * .32 * s, y + .2 * s, .07 * s, .045 * s); c.set_source_rgba(.98, .5, .55, .45); c.fill()
    ey = y + .02 * s; dark = col((20, 16, 18))
    for sg in (-1, 1):
        ex = x + sg * .21 * s; r = .14 * s
        if eyes in ("closed", "happy"):
            c.new_path()
            if eyes == "happy": c.arc(ex, ey + .03 * s, .08 * s, math.pi * 1.1, math.pi * 1.9)
            else: c.arc(ex, ey - .02 * s, .08 * s, .15 * math.pi, .85 * math.pi)
            c.set_source_rgb(*dark); c.set_line_width(.03 * s); c.stroke(); continue
        ell(c, ex, ey, r, r * 1.1); c.set_source_rgb(*col((252, 250, 244), light)); c.fill_preserve(); c.set_source_rgba(0, 0, 0, .35); c.set_line_width(.012 * s); c.stroke()
        pr = (.055 if eyes == "wide" else .075) * s
        ell(c, ex + look[0] * .055 * s, ey + look[1] * .06 * s, pr, pr * 1.1); c.set_source_rgb(*dark); c.fill()
        ell(c, ex + look[0] * .055 * s + pr * .35, ey + look[1] * .06 * s - pr * .4, pr * .3, pr * .3); c.set_source_rgb(1, 1, 1); c.fill()
        if eyes == "narrow":
            c.new_path(); c.rectangle(ex - r * 1.1, ey - r * 1.25, r * 2.2, r * .95); c.set_source_rgb(*col(CORAL, light)); c.fill()
            c.new_path(); c.move_to(ex - r, ey - r * .3); c.line_to(ex + r, ey - r * .3); c.set_source_rgb(*dark); c.set_line_width(.02 * s); c.stroke()
        if brows:
            yi, yo = {"worried": (-.2, -.27), "angry": (-.17, -.25), "raised": (-.28, -.26)}[brows]
            c.new_path(); c.move_to(ex - sg * .05 * s, ey + yi * s); c.line_to(ex + sg * .12 * s, ey + yo * s)
            c.set_source_rgb(*col(CORAL_D, .6 * light)); c.set_line_width(.03 * s); c.stroke()
    my = y + .3 * s; c.set_source_rgb(*dark); c.set_line_width(.022 * s); c.new_path()
    if mouth == "smile": c.arc(x, my - .06 * s, .07 * s, .2 * math.pi, .8 * math.pi); c.stroke()
    elif mouth == "o": ell(c, x, my, .04 * s, .05 * s); c.fill()
    elif mouth == "frown": c.arc(x, my + .06 * s, .06 * s, 1.2 * math.pi, 1.8 * math.pi); c.stroke()
    elif mouth == "wobble":
        for k in range(25): (c.move_to if k == 0 else c.line_to)(x - .07 * s + k * .0058 * s, my + .012 * s * math.sin(k * TAU / 8))
        c.stroke()
    else: c.move_to(x - .05 * s, my); c.line_to(x + .05 * s, my); c.stroke()
    if sweat:
        for k, (sx, sy) in enumerate(((.46, -.3), (-.5, -.2))):
            p = ((t * .8 + k * .5) % 1)
            yy = y + (sy + .25 * p) * s
            c.new_path(); c.move_to(x + sx * s, yy - .06 * s); c.curve_to(x + sx * s + .035 * s, yy, x + sx * s + .03 * s, yy + .04 * s, x + sx * s, yy + .04 * s)
            c.curve_to(x + sx * s - .03 * s, yy + .04 * s, x + sx * s - .035 * s, yy, x + sx * s, yy - .06 * s)
            c.set_source_rgba(.7, .88, 1, sweat * (1 - p * .6)); c.fill()

def agnes(c, x, y, s, t=0.0, ends=None, light=1.0, whistles=False, w0=None, **kw):
    """Agnes: head centred at (x, y), s = head height. ends = 8 arm tips (x, y). Arms drawn behind the head."""
    if ends is None:
        ends = [(x + (k - 3.5) * .62 * s, y + 1.6 * s) for k in range(8)]
    w0 = w0 or .2 * s
    tips = []
    order = [0, 7, 1, 6, 2, 5, 3, 4]
    for k in order:
        ex, ey = ends[k]
        sx = x + (k - 3.5) * .09 * s; sy = y + .3 * s
        pc = (sx + (ex - sx) * .3, sy + (ey - sy) * .7 + .25 * s)
        tp = tentacle(c, (sx, sy), pc, (ex, ey), w0, t, ph=k * .8, amp=.06 * s, light=light)
        tips.append((k, tp))
    if whistles:
        for k, (ex, ey) in tips:
            whistle(c, ex, ey - .03 * s, .14 * s, -.4 if ex < x else .4, light)
    return agnes_head(c, x, y, s, t, light=light, **kw)

def big_eye(c, x, y, r, look=(0, 0), lid=0.0, light=1.0):
    """one huge eye filling a window"""
    c.rectangle(x - 4 * r, y - 4 * r, 8 * r, 8 * r); shaded(c, CORAL, x - 4 * r, x + 4 * r, light, edge=False)
    for (sx, sy, rr) in ((-1.5, -1.3, .3), (1.6, -1.0, .22), (1.3, 1.4, .28), (-1.7, 1.2, .2)):
        ell(c, x + sx * r, y + sy * r, rr * r, rr * r); c.set_source_rgba(*col(CORAL_D, light), .6); c.fill()
    ell(c, x, y, r, r * 1.1); c.set_source_rgb(*col((252, 250, 244), light)); c.fill()
    ell(c, x + look[0] * .35 * r, y + look[1] * .35 * r, .5 * r, .55 * r); c.set_source_rgb(.08, .06, .07); c.fill()
    ell(c, x + look[0] * .35 * r + .18 * r, y + look[1] * .35 * r - .2 * r, .14 * r, .14 * r); c.set_source_rgb(1, 1, 1); c.fill()
    if lid > 0:
        c.new_path(); c.rectangle(x - 1.2 * r, y - 1.2 * r, 2.4 * r, 2.4 * r * lid * .5); c.set_source_rgb(*col(CORAL, light)); c.fill()

# ---------------- the board game ----------------
RING = 24
SQC = [(196, 52, 46), (246, 240, 222), (60, 120, 190), (246, 240, 222), (240, 190, 60), (246, 240, 222)]
def sq_pos(x, y, w, i, sq=.55):
    """screen centre of ring square i on a board centred at (x, y), w wide, squashed by sq"""
    i %= RING; n = RING // 4; cell = w / (n + 1)
    side, k = divmod(i, n)
    h = w / 2 - cell / 2
    if side == 0: px, py = -h + k * cell, h
    elif side == 1: px, py = h, h - k * cell
    elif side == 2: px, py = h - k * cell, -h
    else: px, py = -h, -h + k * cell
    return x + px, y + py * sq

def game_board(c, x, y, w, light=1.0, sq=.55, cobweb=False):
    n = RING // 4; cell = w / (n + 1)
    c.save(); c.translate(x, y); c.scale(1, sq)
    rrect(c, -w / 2 - 14, -w / 2 - 14 + 22, w + 28, w + 28, 16); c.set_source_rgba(0, 0, 0, .35); c.fill()
    rrect(c, -w / 2 - 14, -w / 2 - 14, w + 28, w + 28, 16); c.set_source_rgb(*col((40, 70, 110), light)); c.fill()
    c.rectangle(-w / 2, -w / 2, w, w); c.set_source_rgb(*col((236, 228, 206), light)); c.fill()
    c.restore()
    for i in range(RING):
        px, py = sq_pos(x, y, w, i, sq)
        c.save(); c.translate(px, py); c.scale(1, sq)
        c.rectangle(-cell / 2 + 3, -cell / 2 + 3, cell - 6, cell - 6); c.set_source_rgb(*col(SQC[i % 6] if i else (90, 170, 100), light)); c.fill()
        c.restore()
    # centre: sea and a little boat, the game's name
    c.save(); c.translate(x, y); c.scale(1, sq)
    c.rectangle(-w / 2 + cell * 1.1, -w / 2 + cell * 1.1, w - cell * 2.2, w - cell * 2.2); c.set_source_rgb(*col((110, 170, 210), light)); c.fill()
    c.restore()
    text_center(c, "HARBOUR HOPS", x, y + .06 * w * sq, .1 * w, (250, 246, 232), alpha=.95)
    if cobweb:
        c.set_source_rgba(1, 1, 1, .55); c.set_line_width(2)
        cx, cy = x - w / 2, y - w / 2 * sq
        for k in range(6):
            an = k * math.pi / 10; c.new_path(); c.move_to(cx, cy); c.line_to(cx + 200 * math.cos(an), cy + 200 * math.sin(an)); c.stroke()
        for r in (60, 110, 160):
            c.new_path()
            for k in range(6):
                an = k * math.pi / 10; (c.move_to if k == 0 else c.line_to)(cx + r * math.cos(an), cy + r * math.sin(an))
            c.stroke()

def piece(c, x, y, s, colr, light=1.0):
    """a cone playing piece standing on (x, y)"""
    ell(c, x, y, .4 * s, .14 * s); c.set_source_rgba(0, 0, 0, .3); c.fill()
    c.new_path(); c.move_to(x - .35 * s, y); c.line_to(x + .35 * s, y); c.line_to(x + .12 * s, y - .8 * s); c.line_to(x - .12 * s, y - .8 * s); c.close_path(); shaded(c, colr, x - .35 * s, x + .35 * s, light)
    ell(c, x, y - .92 * s, .22 * s, .22 * s); shaded(c, colr, x - .22 * s, x + .22 * s, light)

def boat_piece(c, x, y, s, light=1.0):
    c.new_path(); c.move_to(x - .6 * s, y - .3 * s); c.line_to(x + .6 * s, y - .3 * s); c.line_to(x + .4 * s, y); c.line_to(x - .4 * s, y); c.close_path(); shaded(c, (200, 170, 60), x - .6 * s, x + .6 * s, light)
    c.rectangle(x - .04 * s, y - 1.1 * s, .08 * s, .8 * s); c.set_source_rgb(*col((120, 90, 40), light)); c.fill()
    c.new_path(); c.move_to(x + .06 * s, y - 1.05 * s); c.line_to(x + .5 * s, y - .4 * s); c.line_to(x + .06 * s, y - .4 * s); c.close_path(); c.set_source_rgb(*col((250, 246, 236), light)); c.fill()

def die(c, x, y, s, n, ang=0.0, light=1.0):
    c.save(); c.translate(x, y); c.rotate(ang)
    rrect(c, -s / 2, -s / 2, s, s, s * .18); shaded(c, (250, 250, 246), -s / 2, s / 2, light)
    P = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
         5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}[n]
    for (a, b) in P:
        ell(c, a * s * .26, b * s * .26, s * .09, s * .09); c.set_source_rgb(.1, .1, .12); c.fill()
    c.restore()

def tile(c, x, y, s, letter, ang=0.0, light=1.0):
    c.save(); c.translate(x, y); c.rotate(ang)
    rrect(c, -s / 2, -s / 2, s, s, s * .1); shaded(c, (238, 216, 170), -s / 2, s / 2, light)
    c.restore()
    text_center(c, letter, x, y + s * .3, s * .7, (50, 36, 24))

def card(c, x, y, s, ang=0.0, colr=(196, 52, 46), light=1.0):
    c.save(); c.translate(x, y); c.rotate(ang)
    rrect(c, -.35 * s, -.5 * s, .7 * s, s, .06 * s); c.set_source_rgb(*col((250, 248, 240), light)); c.fill()
    rrect(c, -.28 * s, -.42 * s, .56 * s, .84 * s, .04 * s); c.set_source_rgb(*col(colr, light)); c.fill()
    c.restore()

def handbag(c, x, y, s, light=1.0, open_=False):
    c.new_path(); c.arc(x, y - .55 * s, .32 * s, math.pi, 2 * math.pi); c.set_source_rgb(*col((60, 40, 30), light)); c.set_line_width(.07 * s); c.stroke()
    rrect(c, x - .55 * s, y - .6 * s, 1.1 * s, .6 * s, .12 * s); shaded(c, (120, 60, 110), x - .55 * s, x + .55 * s, light)
    ell(c, x, y - .58 * s, .06 * s, .06 * s); c.set_source_rgb(*col((230, 190, 70), light)); c.fill()
    if open_:
        c.new_path(); c.move_to(x - .5 * s, y - .6 * s); c.line_to(x - .3 * s, y - .8 * s); c.line_to(x + .3 * s, y - .8 * s); c.line_to(x + .5 * s, y - .6 * s); c.close_path(); c.set_source_rgb(*col((70, 30, 60), light)); c.fill()

def biscuit(c, x, y, r, light=1.0):
    ell(c, x, y, r, r); shaded(c, (214, 160, 90), x - r, x + r, light)
    for (a, b) in ((-.4, -.3), (.3, -.2), (0, .35), (-.2, .1), (.4, .3)):
        ell(c, x + a * r, y + b * r, .08 * r, .08 * r); c.set_source_rgb(*col((150, 100, 50), light)); c.fill()

def cuppa(c, x, y, s, light=1.0):
    c.new_path(); c.move_to(x - .4 * s, y - .8 * s); c.line_to(x + .4 * s, y - .8 * s); c.line_to(x + .32 * s, y); c.line_to(x - .32 * s, y); c.close_path(); shaded(c, (246, 244, 238), x - .4 * s, x + .4 * s, light)
    c.new_path(); c.arc(x + .45 * s, y - .45 * s, .18 * s, -.5 * math.pi, .5 * math.pi); c.set_source_rgb(*col((246, 244, 238), light)); c.set_line_width(.08 * s); c.stroke()
    ell(c, x, y - .8 * s, .4 * s, .08 * s); c.set_source_rgb(*col((150, 96, 56), light)); c.fill()

def game_table(c, y, light=1.0, cloth=(190, 50, 50)):
    c.rectangle(20, y, W - 40, 40); shaded(c, cloth, 20, W - 20, light)
    c.rectangle(20, y + 40, W - 40, H - y); shaded(c, col_scale(cloth, .8), 20, W - 20, light * .85, edge=False)
    c.set_source_rgba(1, 1, 1, .35); c.set_line_width(5); c.set_dash([18, 12]); c.move_to(20, y + 34); c.line_to(W - 20, y + 34); c.stroke(); c.set_dash([])

def simple_pier(c, x0, x1, y, light=1.0):
    for lx in range(int(x0) + 30, int(x1), 90):
        c.rectangle(lx, y, 18, 260); shaded(c, (70, 60, 52), lx, lx + 18, light)
    c.rectangle(x0, y - 30, x1 - x0, 40); shaded(c, (120, 100, 80), x0, x1, light)
    for px in range(int(x0), int(x1), 60):
        c.rectangle(px, y - 90, 8, 60); c.set_source_rgb(*col((236, 232, 222), light)); c.fill()
    c.rectangle(x0, y - 94, x1 - x0, 10); c.set_source_rgb(*col((236, 232, 222), light)); c.fill()
    # pavilion at the far end
    px = x1 - 150
    c.rectangle(px - 90, y - 230, 200, 200); shaded(c, (236, 228, 214), px - 90, px + 110, light)
    c.new_path(); c.arc(px + 10, y - 230, 100, math.pi, 2 * math.pi); c.close_path(); shaded(c, (70, 140, 130), px - 90, px + 110, light)
    for k in range(3): c.rectangle(px - 70 + k * 60, y - 190, 40, 70); c.set_source_rgb(*col((60, 70, 90), light)); c.fill()

def garden(c, light=1.0, dusk=True):
    if dusk: vgrad(c, 0, 1300, col_scale((70, 70, 110), light), col_scale((200, 130, 120), light))
    else: vgrad(c, 0, 1300, col_scale((176, 200, 222), light), col_scale((226, 230, 228), light))
    town(c, -20, W + 20, 1300, sc=.9, dim=.6 if dusk else .85, seed=21, windows=.4 if dusk else .1)
    c.rectangle(0, 1300, W, 620); shaded(c, (86, 140, 80), 0, W, light * (.75 if dusk else 1), edge=False)
    for k in range(9): c.rectangle(k * 125, 1200, 18, 120); c.set_source_rgb(*col((236, 230, 220), light * (.8 if dusk else 1))); c.fill()
    c.rectangle(0, 1220, W, 14); c.set_source_rgb(*col((236, 230, 220), light * (.8 if dusk else 1))); c.fill()

def scoreboard(c, x, y, rows, size=56):
    w = 520; h = size * 1.5 * len(rows) + 50
    rrect(c, x - w / 2, y, w, h, 18); c.set_source_rgb(.12, .16, .14); c.fill_preserve(); c.set_source_rgb(.9, .86, .7); c.set_line_width(6); c.stroke()
    for k, (name, val) in enumerate(rows):
        yy = y + 40 + size + k * size * 1.5
        c.select_font_face("Anton"); c.set_font_size(size); c.set_source_rgb(.95, .95, .9); c.move_to(x - w / 2 + 40, yy); c.show_text(name)
        e = c.text_extents(val); c.move_to(x + w / 2 - 40 - e[2], yy); c.set_source_rgb(.98, .82, .3); c.show_text(val)

# ---------------- scenes ----------------
def s01_bg(c):
    street(c)
    board(c, 90, 230, 900, 880, [("PORT SOLACE - RULE #22", 90, 54, (120, 34, 30)), ("CHEATING AT THE", 230, 96, (25, 25, 28)), ("CHRISTMAS", 370, 120, (25, 25, 28)), ("BOARD GAME", 500, 120, (25, 25, 28)), ("IS ILLEGAL", 660, 130, (196, 38, 34)), ("(NO PEEKING AT THE CARDS)", 790, 46, (90, 80, 70))], post=False, light=1.0)
    c.set_source_rgb(.2, .15, .1); c.set_line_width(8)
    for x in (200, 880): c.move_to(x, 230); c.line_to(x, 0)
    c.stroke()
def s01_dyn(c, t, T, st):
    me(c, 330, 1900, 600, eyes="open" if (t % 2.2) > .12 else "closed", mouth="line", armR=40)
    hx, hy = hand_pos(330, 1900, 600, 40, 1)
    die(c, hx + 30, hy - 10, 70, 1 + int(t * 3) % 6, .3 * math.sin(t * 2))

def s02_bg(c):
    harbour_day(c, wall_y=1650)
def s02_dyn(c, t, T, st):
    go = at("02", "AGNES", 1) - .4
    p = ease(clamp01((t - go) / 1.4))
    hy = 1500 - 900 * p
    s = 520
    ends = [(60 + k * 140, 1250 + 40 * math.sin(t * 2 + k)) for k in range(8)]
    c.save(); c.rectangle(0, 0, W, 1260); c.clip()
    agnes(c, 560, hy, s, t, ends=[(ex, max(ey, hy + .4 * s)) for ex, ey in ends], eyes="open", look=(-.3, .5), mouth="smile")
    c.restore()
    simple_pier(c, 40, 1040, 1300)
    if t > at("02", "PIER") - .2:
        c.new_path(); c.move_to(40, 1380); c.line_to(1040, 1380); c.set_source_rgb(.85, .2, .2); c.set_line_width(8); c.stroke()
        for xx in (40, 1040): c.new_path(); c.move_to(xx, 1350); c.line_to(xx, 1410); c.stroke()
        plate_sign(c, "ACTUAL SIZE: PIER", 540, 1800, 70, **SIGN)

def s03_bg(c): harbour_day(c, wall_y=1650)
def s03_dyn(c, t, T, st):
    ei = at("03", "EIGHT") - .3; wh = at("03", "WHISTLE") - .3
    s = 600
    up = ease(clamp01((t - wh) / .6)) if t > wh else 0
    ends = []
    for k in range(8):
        a = math.pi * (1.08 + .84 * k / 7)
        rx, ry = 1.05 * s, (.9 + .5 * up) * s
        dx = rx * math.cos(a); dy = -ry * math.sin(a) * (1 if up else -.15) + (0 if up else .55 * s)
        ends.append((540 + dx, 660 + dy * (1 if up else 1)))
    if not up:
        ends = [(540 + (k - 3.5) * 150, 1480 + 30 * math.sin(t * 2 + k)) for k in range(8)]
    else:
        ends = [(lerp(540 + (k - 3.5) * 150, ex, up), lerp(1480, ey, up)) for k, (ex, ey) in enumerate(ends)]
    agnes(c, 540, 700, s, t, ends=ends, whistles=t > wh, eyes="narrow" if t > wh else "open", mouth="o" if t > wh else "smile", w0=.17 * s)
    if t > wh:
        phweet(c, 220, 260, 80, t, wh + .1); phweet(c, 860, 320, 80, t, wh + .45)
        plate_sign(c, "WHISTLES: 8", 540, 1800, 84, **SIGN)
    elif t > ei:
        plate_sign(c, "ARMS: 8", 540, 1800, 84, **SIGN)

def s04_dyn(c, t, T, st):
    lounge(c, 1.0)
    ch = at("04", "CHEAT") - .3; ag = at("04", "AGAIN") - .3; ny = at("04", "NEW") - .3
    calendar(c, 840, 420, "DECEMBER" if t < ny else "JANUARY", 25 if t < ny else 1, 240)
    me(c, 330, 1900, 1000, eyes="wide" if t > ag else "narrow", mouth="o" if t > ag else "tight", armR=30)
    game_table(c, 1500)
    game_board(c, 540, 1660, 560)
    back = ease(clamp01((t - ag) / .8)) if t > ag else 0
    i0 = 15
    i = int(round(i0 * (1 - back)))
    px, py = sq_pos(540, 1660, 560, i); piece(c, px, py, 60, (60, 120, 200))
    px, py = sq_pos(540, 1660, 560, 7); piece(c, px, py, 60, (240, 190, 60))
    if t > ch:   # an arm points in from the right
        q = ease(clamp01((t - ch) / .6))
        tentacle(c, (W + 80, 900), (W - 100, 980), (W + 60 - 420 * q, 760), 110, t, amp=10)
    if t > ny: plate_sign(c, "UNTIL NEW YEAR", 540, 300, 80, **SIGN)
    elif t > ag: plate_sign(c, "START AGAIN", 540, 300, 84, **SIGN)
    elif t > ch: plate_sign(c, "CHEAT ONCE...", 540, 300, 84, **SIGN)

def s05_bg(c): town_hall(c)
def s05_dyn(c, t, T, st):
    ch = at("05", "CHEEKS") - .3; on = at("05", "ONE") - .3
    s = 560; x = 400; y = 1900
    c.rectangle(x - 260, y - 190, 520, 150); shaded(c, (90, 170, 100), x - 260, x + 260)
    text_center(c, "SQUARE 1", x, y - 60, 64, (250, 250, 240))
    ferret_sit(c, x, y - 40, s, blink=(t % 2.5) < .12, chain_=True)
    if t > ch:
        for sg in (-1, 1):
            cx, cy = x + sg * .34 * s, y - 40 - 1.24 * s
            ell(c, cx, cy, .15 * s, .13 * s); shaded(c, (226, 206, 170), cx - .15 * s, cx + .15 * s)
            c.save(); c.translate(cx, cy); c.rotate(.3 * sg); c.rectangle(-.06 * s, -.06 * s, .12 * s, .12 * s); c.set_source_rgba(.2, .15, .1, .35); c.set_line_width(4); c.stroke(); c.restore()
        plate_sign(c, "DICE: IN CHEEKS", 760, 1500, 56, **SIGN)
    else:
        die(c, 800, 1650, 120, 6, .2); die(c, 900, 1720, 120, 4, -.3)
    calendar(c, 800, 420, "LAST YEAR" if t < on else "THIS YEAR", "1" if t < on else "1?", 300)
    if t > on: plate_sign(c, "STILL ON SQUARE ONE", 540, 300, 70, **SIGN)

def s06_bg(c): street(c)
def s06_dyn(c, t, T, st):
    le = at("06", "LETTERS") - .3; bg = at("06", "POSTBAG") - .3
    x, foot, h = 420, 1900, 1050
    u = h / 2.85
    figure(c, x, foot, h, **DEREK, eyes="narrow" if t > le else "open", mouth="smile", armR=20, armL=10)
    # postbag on his hip, strap over the shoulder
    c.new_path(); c.move_to(x - .4 * u, foot - 2.1 * u); c.line_to(x + .7 * u, foot - 1.25 * u); c.set_source_rgb(*col((90, 50, 30))); c.set_line_width(.09 * u); c.stroke()
    bx, by = x + .75 * u, foot - 1.2 * u
    rrect(c, bx - .5 * u, by - .4 * u, 1.0 * u, .8 * u, .12 * u); shaded(c, (170, 40, 40), bx - .5 * u, bx + .5 * u)
    text_center(c, "ROYAL", bx, by + .02 * u, .18 * u, (250, 220, 120)) if False else None
    if t > le:
        for k, L in enumerate("QZXJKEA"):
            ph = ((t - le) * .6 + k / 7) % 1
            tx = bx - .2 * u + 380 * ph * (1 if k % 2 else .6); ty = by - .4 * u - 420 * math.sin(ph * math.pi) + 100 * ph
            tile(c, tx, ty, 80, L, .4 * math.sin(k + t))
    if t > bg: plate_sign(c, "SPARE LETTERS: IN THE POSTBAG", 540, 300, 58, **SIGN)
    elif t > at("06", "SNEAKY") - .3: plate_sign(c, "SNEAKY", 540, 300, 90, **SIGN)

def s07_bg(c): hall(c); table(c, 1560)
def s07_dyn(c, t, T, st):
    nr = at("07", "ROLLED") - .3; na = at("07", "NOBODY", 1) - .3
    figure(c, 360, 1700, 1000, **MAG, eyes="narrow", mouth="shout" if t < na else "smile", armR=150, glasses=True)
    die(c, 760, 1700, 130, 2, .2); die(c, 920, 1740, 130, 1, -.25)
    if t < na:
        bubble(c, 760, 520, "NINETY SIX!", 76, tail=(-1, 1))
    else:
        for k, hx in enumerate((700, 860, 1000)):
            figure(c, hx, 1560, 520, coat=[(80, 90, 120), (120, 80, 60), (60, 110, 90)][k], hood=False, hair=(90, 70, 50), eyes="wide", mouth="tight")
        plate_sign(c, "NOBODY ARGUES", 540, 330, 84, **SIGN)
    if nr < t < na: plate_sign(c, "ROLLED: 3", 760, 1880, 64, **SIGN)

def s08_bg(c): pub(c)
def s08_dyn(c, t, T, st):
    yr = at("08", "SEVEN") - .3; wi = at("08", "WINNING") - .3
    ron(c, 240, 1900, 980, eyes="narrow", armR=30)
    figure(c, 840, 1900, 980, **STEVE, eyes="narrow", mouth="tight", armL=30)
    table_small(c, 540, 1560, 520, pint=False)
    game_board(c, 540, 1540, 360, cobweb=True)
    px, py = sq_pos(540, 1540, 360, 3); piece(c, px, py, 40, (60, 120, 200))
    px, py = sq_pos(540, 1540, 360, 4); piece(c, px, py, 40, (196, 52, 46))
    if t > wi: plate_sign(c, "WHO'S WINNING? NOT SAYING", 540, 330, 62, **SIGN)
    elif t > yr: plate_sign(c, "SINCE 1987", 540, 330, 90, **SIGN)

def s09_bg(c): harbour_day(c, wall_y=1500)
def s09_dyn(c, t, T, st):
    ea = at("09", "EATS") - .3
    game_board(c, 640, 1700, 520)
    px, py = sq_pos(640, 1700, 520, 2); piece(c, px, py, 56, (196, 52, 46))
    gull(c, 330, 1640, 4.6, facing=1, hat=True, eye="narrow" if t < ea else "happy")
    if t < ea:
        bx, by = sq_pos(640, 1700, 520, 9); boat_piece(c, bx, by, 70)
        plate_sign(c, "CHEATING: NONE", 540, 330, 84, **SIGN)
    else:
        p = clamp01((t - ea) / .4)
        if p < 1: boat_piece(c, lerp(560, 470, p), lerp(1600, 1520, p), 70 * (1 - p))
        text_center(c, "GULP", 560, 1250, 90, (250, 250, 250), alpha=1 - clamp01((t - ea - .4) / .8))
        plate_sign(c, "LITTLE BOAT: EATEN", 540, 330, 80, **SIGN)

def s10_dyn(c, t, T, st):
    lounge(c, 1.1)
    xmas_tree(c, 880, 1500, 600, t, lights=True)
    me(c, 280, 1900, 900, eyes="narrow", mouth="tight", armR=10)
    na = at("10", "NAN") - .4
    if t > na:
        p = ease(clamp01((t - na) / .5))
        nan(c, 1250 - 450 * p, 1900, 860, eyes="open", mouth="smile", cheeks=.6, armR=12)

def s11_dyn(c, t, T, st):
    lounge(c, 1.05)
    c.rectangle(80, 640, 920, 26); shaded(c, (120, 84, 60), 80, 1000)
    lo = at("11", "LOST") - .3; si = at("11", "SIXTY") - .3
    n = 7 if t > si else 3
    for k in range(n): trophy(c, 140 + k * 130, 640, 140 + 10 * (k % 2))
    nan(c, 540, 1900, 1000, eyes="happy", mouth="smile", cheeks=.7, armL=12, armR=12)
    if t > si: plate_sign(c, "GAMES LOST: 0 IN 60 YEARS", 540, 330, 62, **SIGN)
    elif t > lo: plate_sign(c, "GAMES LOST: 0", 540, 330, 80, **SIGN)

def s12_dyn(c, t, T, st):
    lounge(c, 1.0)
    xmas_tree(c, 960, 1500, 420, t, lights=True)
    wi = at("12", "WINNING") - .3; lo = at("12", "LOT") - .3
    nan(c, 280, 1900, 1000, eyes="happy" if t > wi else "open", mouth="smile", cheeks=.5)
    me(c, 780, 1900, 950, eyes="narrow", mouth="frown" if t > lo else "tight")
    game_table(c, 1500)
    game_board(c, 540, 1660, 560)
    px, py = sq_pos(540, 1660, 560, 22); piece(c, px, py, 56, (220, 90, 150))
    px, py = sq_pos(540, 1660, 560, 2); piece(c, px, py, 56, (60, 120, 200))
    if t > lo: scoreboard(c, 540, 180, [("NAN", "940"), ("ME", "3")], 64)

def s13_dyn(c, t, T, st):
    dk = at("13", "DARK") - .3; ey = at("13", "EYE") - .3; wh = at("13", "WHISTLE") - .3
    dark = t > dk
    L = .4 if dark else 1.0
    lounge(c, L)
    wx, wy, ww, wh_ = 300, 200, 480, 560
    window(c, wx, wy, ww, wh_, sky_=(4, 5, 8) if dark else (30, 36, 60), light=L)
    if t > ey:
        q = ease(clamp01((t - ey) / .5))
        c.save(); c.rectangle(wx, wy, ww, wh_); c.clip()
        big_eye(c, wx + ww / 2, wy + wh_ / 2 + 600 * (1 - q), 200, look=(-.2, .6), light=.85)
        c.restore()
    window_bars(c, wx, wy, ww, wh_, light=L)
    nan(c, 260, 1900, 900, eyes="wide" if dark else "happy", mouth="o" if dark else "smile", light=max(L, .6))
    me(c, 800, 1900, 860, eyes="wide" if dark else "narrow", mouth="o" if dark else "tight", light=max(L, .6))
    game_table(c, 1560, light=L)
    game_board(c, 540, 1700, 480, light=L)
    if t > wh: phweet(c, 540, 1000, 120, t, wh)

def s14_dyn(c, t, T, st):
    lounge(c, .7)
    sl = at("14", "SLEEVES") - .3; hb = at("14", "HANDBAG") - .3; bu = at("14", "BUN") - .3; bi = at("14", "BISCUIT") - .3
    window(c, 40, 260, 320, 420, sky_=(4, 5, 8), light=.7)
    x, foot, h = 620, 1900, 1100
    u = h / 2.85
    nan(c, x, foot, h, eyes="wide", mouth="o" if t < bi else "smile", armL=40, armR=12, cheeks=.4 if t > bi else 0)
    handbag(c, 930, 1880, 200, open_=hb < t < bu + .3)
    sleeve = hand_pos(x, foot, h, 40, -1)
    bag = (930, 1720)
    bun_ = (x, foot - h - .08 * u)
    rest = (330, 700)
    tgts = [(0, rest), (sl, sleeve), (hb, bag), (bu, bun_)]
    tx, ty = rest
    for (t0, p0), (t1, p1) in zip(tgts, tgts[1:]):
        if t > t1 - .6:
            q = ease(clamp01((t - (t1 - .6)) / .6))
            tx, ty = lerp(p0[0], p1[0], q), lerp(p0[1], p1[1], q)
    if t < sl - .6:
        q = ease(clamp01(t / 1.0)); tx, ty = lerp(60, rest[0], q), lerp(470, rest[1], q)
    window_bars(c, 40, 260, 320, 420, light=.7)
    tip = tentacle(c, (60, 470), (max(tx - 60, 260) , min(470, ty) - 180), (tx, ty), 130, t, amp=12)
    if t > bi:
        biscuit(c, tip[0], tip[1] - 30, 46)
        plate_sign(c, "BUN: ONE BISCUIT", 540, 170, 70, **SIGN)
    elif t > bu: plate_sign(c, "BUN...", 540, 170, 80, **SIGN)
    elif t > hb + .6: plate_sign(c, "HANDBAG: NOTHING", 540, 170, 70, **SIGN)
    elif t > hb: plate_sign(c, "HANDBAG...", 540, 170, 80, **SIGN)
    elif t > sl + .6: plate_sign(c, "SLEEVES: NOTHING", 540, 170, 70, **SIGN)

def s15_dyn(c, t, T, st):
    lounge(c, .7)
    wx, wy, ww, wh_ = 270, 160, 540, 560
    window(c, wx, wy, ww, wh_, sky_=(4, 5, 8), light=.7)
    c.save(); c.rectangle(wx, wy, ww, wh_); c.clip()
    big_eye(c, wx + ww / 2, wy + wh_ / 2, 210, look=(.3 * math.sin(t * 1.3), .8), lid=.5, light=.85)
    c.restore()
    window_bars(c, wx, wy, ww, wh_, light=.7)
    nan(c, 220, 1900, 900, eyes="happy", mouth="smile", armR=30)
    hx, hy = hand_pos(220, 1900, 900, 30, 1)
    cuppa(c, hx + 10, hy + 20, 70)
    game_table(c, 1560, light=.85)
    game_board(c, 600, 1710, 520, light=.9)
    px, py = sq_pos(600, 1710, 520, 22); piece(c, px, py, 52, (220, 90, 150), light=.9)
    if t > at("15", "LONG") - .3: plate_sign(c, "STILL LOOKING...", 540, 1880, 64, **SIGN)

def s16_dyn(c, t, T, st):
    lounge(c, 1.0)
    ch = at("16", "CHEATING") - .3; go = at("16", "GOOD") - .3
    nan(c, 540, 1900, 1150, eyes="happy" if t > go else "open", mouth="smile", cheeks=.8 if t > go else .4, armL=12, armR=12)
    if t > go: plate_sign(c, "JUST VERY, VERY GOOD", 540, 330, 74, **SIGN)
    elif t > ch: plate_sign(c, "CHEATING: NONE", 540, 330, 84, **SIGN)

def play_scene(c, t, s=480, ax=700, ay=560, nan_kw=None, agnes_kw=None, light=1.0, cards=True, dusk=True):
    ends = [(ax - 420, 640 + 20 * math.sin(t * 2)), (ax - 330, 820), (ax - 330, 1500), (ax - 120, 1560),
            (ax + 120, 1560), (ax + 330, 1500), (ax + 470, 760), (ax + 540, 1060 + 20 * math.sin(t * 2 + 1))]
    agnes(c, ax, ay, s, t, ends=ends, light=light, w0=.16 * s, **(agnes_kw or {}))
    if cards:
        for k, (ex, ey) in enumerate([ends[1], ends[6]]):
            for j in range(3): card(c, ex - 30 + j * 30, ey - 50, 90, (j - 1) * .25, light=light)
        cuppa(c, ends[0][0] + 10, ends[0][1] - 20, 70, light)
        die(c, ends[7][0], ends[7][1] - 40, 70, 1 + int(t * 2) % 6, t, light)
    nan(c, 170, 1900, 1000, light=light, **(nan_kw or {}))
    c.rectangle(40, 1580, W - 80, 30); shaded(c, (230, 226, 216), 40, W - 40, light)
    for lx in (120, W - 140): c.rectangle(lx, 1610, 24, 320); shaded(c, (200, 196, 186), lx, lx + 24, light)
    game_board(c, 600, 1560, 460, light=light, sq=.45)

def s17_bg(c): garden(c, 1.0)
def s17_dyn(c, t, T, st):
    ar = at("17", "ARMS") - .3
    sit = ease(clamp01(t / 1.2))
    play_scene(c, t, ay=560 + 200 * (1 - sit), nan_kw=dict(eyes="happy", mouth="smile", cheeks=.5), agnes_kw=dict(eyes="narrow", mouth="line", look=(-.4, .6)), cards=t > ar)
    if t > ar: plate_sign(c, "ALL EIGHT ARMS", 540, 200, 80, **SIGN)

def s18_bg(c): garden(c, 1.0)
def s18_dyn(c, t, T, st):
    mi = at("18", "MINUTES") - .3; re = at("18", "REMATCH") - .3
    won = t > mi
    play_scene(c, t, nan_kw=dict(eyes="happy" if won else "open", mouth="grin" if won else "smile", cheeks=.7, armL=150 if won else 12, armR=150 if won else 12),
               agnes_kw=dict(eyes="open", mouth="wobble" if won else "line", brows="worried" if won else None, look=(-.6, .5)))
    if t > re: bubble(c, 820, 200, "REMATCH?", 76, tail=(-1, 1))
    elif won: plate_sign(c, "NAN WINS: 20 MINUTES", 540, 200, 70, **SIGN)

def s19_bg(c): garden(c, 1.0, dusk=False)
def s19_dyn(c, t, T, st):
    cl = at("19", "CLOSE") - .3
    play_scene(c, t, nan_kw=dict(eyes="happy", mouth="smile", cheeks=.5), agnes_kw=dict(eyes="narrow", mouth="wobble", brows="worried", sweat=1.0, look=(-.3, .7)), dusk=False)
    calendar(c, 140, 120, "DECEMBER", 26, 200)
    scoreboard(c, 680, 70, [("NAN", "412"), ("AGNES", "0")], 54)
    if t > cl: plate_sign(c, "AGNES: \"VERY CLOSE\"", 540, 1880, 64, **SIGN)

S = {
 "r22_01": lambda: scene(s01_bg, s01_dyn, z=(1.0, 1.04, 540, 1000), rain=0.5, fog=0.2),
 "r22_02": lambda: scene(s02_bg, s02_dyn, z=(1.0, 1.03, 540, 1100), rain=0.3, fog=0.1),
 "r22_03": lambda: scene(s03_bg, s03_dyn, z=(1.0, 1.03, 540, 1000), rain=0.2, fog=0.1),
 "r22_04": lambda: scene(lambda c: None, s04_dyn, z=(1.0, 1.03, 540, 1100), rain=0, fog=0),
 "r22_05": lambda: scene(s05_bg, s05_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r22_06": lambda: scene(s06_bg, s06_dyn, z=(1.0, 1.04, 540, 1000), rain=0.3, fog=0),
 "r22_07": lambda: scene(s07_bg, s07_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r22_08": lambda: scene(s08_bg, s08_dyn, z=(1.0, 1.04, 540, 1200), rain=0, fog=0),
 "r22_09": lambda: scene(s09_bg, s09_dyn, z=(1.0, 1.04, 540, 1100), rain=0.2, fog=0.1),
 "r22_10": lambda: scene(lambda c: None, s10_dyn, z=(1.0, 1.05, 540, 1000), rain=0, fog=0),
 "r22_11": lambda: scene(lambda c: None, s11_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r22_12": lambda: scene(lambda c: None, s12_dyn, z=(1.0, 1.03, 540, 1100), rain=0, fog=0),
 "r22_13": lambda: scene(lambda c: None, s13_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r22_14": lambda: scene(lambda c: None, s14_dyn, z=(1.0, 1.02, 540, 1000), rain=0, fog=0),
 "r22_15": lambda: scene(lambda c: None, s15_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r22_16": lambda: scene(lambda c: None, s16_dyn, z=(1.0, 1.05, 540, 1000), rain=0, fog=0),
 "r22_17": lambda: scene(s17_bg, s17_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r22_18": lambda: scene(s18_bg, s18_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r22_19": lambda: scene(s19_bg, s19_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r22_20": lambda: endcard("RULE #22", ["NEVER CHEAT AT", "THE BOARD GAME"]),
}
LAST = CAPS.pop("r22_20")
SOUND = {"rain_default": 0.0, "waves_default": 0.0, "drone": 0.2, "rain": {"r22_01": 0.3, "r22_02": 0.3, "r22_06": 0.3, "r22_09": 0.2, "r22_20": 0.5}, "waves": {"r22_02": 0.5, "r22_03": 0.4, "r22_09": 0.4},
         "hits": [("r22_02", at("02", "PIER"), 60, .5, 2, "thud"),
                  ("r22_03", at("03", "WHISTLE"), 1975, .12, 1.2, "bell"),
                  ("r22_04", at("04", "AGAIN"), 0, .3, 0, "whoosh"), ("r22_04", at("04", "NEW"), 300, .25, 3, "boing"),
                  ("r22_05", at("05", "ONE"), 300, .25, 3, "boing"),
                  ("r22_06", at("06", "POSTBAG"), 1318, .16, 2, "bell"),
                  ("r22_07", at("07", "NOBODY", 1), 220, .25, 3, "boing"),
                  ("r22_08", at("08", "WINNING"), 300, .25, 3, "boing"),
                  ("r22_09", at("09", "EATS"), 220, .3, 3, "boing"),
                  ("r22_11", at("11", "SIXTY"), 988, .16, 2, "bell"),
                  ("r22_12", at("12", "LOT"), 300, .25, 3, "boing"),
                  ("r22_13", at("13", "DARK"), 60, .45, 2, "thud"), ("r22_13", at("13", "WHISTLE"), 1975, .12, 1.2, "bell"),
                  ("r22_14", at("14", "NOTHING"), 220, .2, 3, "boing"), ("r22_14", at("14", "NOTHING", 1), 220, .2, 3, "boing"), ("r22_14", at("14", "BISCUIT"), 1318, .16, 2, "bell"),
                  ("r22_16", at("16", "GOOD"), 988, .16, 2, "bell"),
                  ("r22_17", at("17", "ARMS"), 0, .3, 0, "whoosh"),
                  ("r22_18", at("18", "REMATCH"), 300, .25, 3, "boing"),
                  ("r22_19", at("19", "CLOSE"), 220, .25, 3, "boing"),
                  ("r22_20", 0.0, 40, .4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview":
        ids = [f"r22_{a}" for a in sys.argv[2].split(",")] if len(sys.argv) > 2 else None
        at_ = tuple(float(a) for a in sys.argv[3].split(",")) if len(sys.argv) > 3 else (0.3, 0.85)
        preview(S, DUR, ids=ids, name=f"sheet_{EPN}", caps=CAPS, at=at_)
    else: render_episode(EPN, S, DUR, "Port Solace - Rule 22 - The Board Game.mp4", SOUND, caps=CAPS)
