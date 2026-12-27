"""After Dark - Lost Property. A night porter in the ferry terminal's lost property office finds boxes of his own things, every tag dated tomorrow, found under the pier. Then something tall rings the bell to collect."""
import sys, json; sys.path.insert(0, "/home/claude/ep")
import ep_n9, ep_n13, ep_n17
from ep_n11 import *

EPN = "n20"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = dict(json.load(open(f"{EP}/scripts_{EPN}.json"))[EPN])
CAPT["04"] = "The tag said... “Found: 28 December.” That's tomorrow."
CAPT["07"] = "Every tag said the same thing. Found tomorrow. Under the pier."
CAPT["10"] = "It slid a claim ticket under the glass. Number 103."
CAPT["11"] = "I checked the shelves. There was no box 103."
CAPT["14"] = "A brown paper tag. Number 103. One night porter. Found... under the pier."
CAPT["15"] = "Behind the glass, two eyes lit up, cold and green. And it whispered... “I've come to collect.”"
ep_n9.CAPT.clear(); ep_n9.CAPT.update(CAPT)          # mk() reads its captions from ep_n9
PAD = {"01": .5, "02": .6, "03": .9, "04": .9, "05": .8, "06": .8, "07": .9, "08": 1.0, "09": .9, "10": .8, "11": .9, "12": 1.0, "13": .7, "14": .9, "15": 2.8}
DUR = {"n20_00": 2.8}
for k in sorted(CAPT): DUR[f"n20_{k}"] = VO[f"n20_{k}"] + PAD.get(k, .35)
DUR["n20_99"] = 3.6

WARM = (255, 206, 140); GREEN = (120, 255, 190); PAPER = (176, 150, 110); INK = (36, 30, 24); RINK = (170, 30, 40)
CARD = (112, 92, 68); WALL = (22, 28, 30); WOOD = (56, 44, 34)
clock = ep_n13.clock; my_hand = ep_n17.my_hand

# ---------- props ----------
def fit_text(c, txt, x, y, size, maxw, colr=INK, a=1.0, italic=True):
    """Centred text that shrinks to fit maxw."""
    c.select_font_face("Inter", cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size); xb, yb, tw, th, xa, ya = c.text_extents(txt)
    if tw > maxw: size *= maxw / tw; c.set_font_size(size); xb, yb, tw, th, xa, ya = c.text_extents(txt)
    c.set_source_rgba(*col(colr), a); c.move_to(x - tw / 2 - xb, y); c.show_text(txt); c.new_path()
    return tw

def tag(c, x, y, w, h, rot=0.0, rows=(), L=1.0, string=200, hl=0.0, hl_row=None, back=False):
    """A brown paper luggage tag hanging from its hole at (x, y). rows = [(label, value, alpha)]; hl circles row hl_row in red."""
    c.save(); c.translate(x, y); c.rotate(rot)
    c.set_source_rgba(*col((200, 196, 180), L), .8); c.set_line_width(max(2, w * .008))              # the string
    c.move_to(-4, 0); c.curve_to(-30, -string * .4, 20, -string * .7, 0, -string); c.stroke()
    cut = w * .2; top = -w * .16
    c.new_path(); c.move_to(-w / 2 + cut, top); c.line_to(w / 2 - cut, top); c.line_to(w / 2, top + cut); c.line_to(w / 2, top + h)
    c.line_to(-w / 2, top + h); c.line_to(-w / 2, top + cut); c.close_path()
    shaded(c, PAPER if not back else (130, 112, 84), -w / 2, w / 2, .95 * L)
    dot(c, 0, 0, w * .075, (196, 180, 140), L); dot(c, 0, 0, w * .04, (8, 9, 10))                     # the hole and its ring
    yy = top + h * .26
    gap = (h * .7) / max(1, len(rows))
    for j, (lab, val, a) in enumerate(rows):
        if a <= 0: continue
        c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(w * .05)
        xb, yb, tw, th, xa, ya = c.text_extents(lab); c.set_source_rgba(*col((96, 80, 60)), a); c.move_to(-tw / 2 - xb, yy + j * gap); c.show_text(lab)
        red = val.endswith("DEC") or val.startswith("No.")
        tw = fit_text(c, val, 0, yy + j * gap + w * .13, w * .12, w * .84, RINK if red else INK, a)
        if hl_row == j and hl > 0:
            c.save(); c.translate(0, yy + j * gap + w * .085); c.scale(1, .42)
            c.new_path(); c.arc(0, 0, tw * .62 + 20, -1.4, -1.4 + 2 * math.pi * hl * 1.05); c.restore()
            c.set_source_rgba(*col(RINK), .9); c.set_line_width(w * .012); c.stroke(); c.new_path()
    c.restore(); c.new_path()

def box(c, x, base, w, h, L=1.0, open_=0.0, label=None, small_tag=True, seed=1):
    """A cardboard box, front face centred on x, bottom at base."""
    d = h * .22
    poly(c, [(x - w / 2, base - h), (x - w / 2 + d * .6, base - h - d), (x + w / 2 + d * .6, base - h - d), (x + w / 2, base - h)], (150, 126, 94), L)
    poly(c, [(x + w / 2, base), (x + w / 2, base - h), (x + w / 2 + d * .6, base - h - d), (x + w / 2 + d * .6, base - d)], (84, 68, 50), L)
    c.rectangle(x - w / 2, base - h, w, h); shaded(c, CARD, x - w / 2, x + w / 2, L)
    c.rectangle(x - w / 2, base - h, w, h * .1); c.set_source_rgba(0, 0, 0, .12); c.fill()
    if open_:
        poly(c, [(x - w / 2, base - h), (x - w / 2 - w * .12, base - h - h * .45 * open_), (x - w * .05, base - h - h * .5 * open_), (x, base - h)], (128, 106, 78), L)
        poly(c, [(x + w / 2, base - h), (x + w / 2 + w * .16, base - h - h * .4 * open_), (x + w * .1, base - h - h * .45 * open_), (x, base - h)], (98, 80, 58), L)
    else:
        c.rectangle(x - w * .07, base - h, w * .14, h * .5); c.set_source_rgba(*col((150, 140, 110)), .5); c.fill()   # parcel tape
    if label:
        rrect(c, x - w * .3, base - h * .6, w * .6, h * .36, 6); c.set_source_rgb(*col((206, 204, 192), L)); c.fill()
        fit_text(c, label, x, base - h * .3, h * .26, w * .52, INK, 1, False)
    if small_tag:
        c.set_source_rgba(*col((200, 196, 180), L), .7); c.set_line_width(2)
        c.move_to(x + w * .34, base - h * .78); c.line_to(x + w * .4, base - h * .52); c.stroke()
        c.save(); c.translate(x + w * .4, base - h * .52); c.rotate(.12)
        poly(c, [(-w * .06, 0), (w * .06, 0), (w * .08, h * .3), (-w * .08, h * .3)], PAPER, .85 * L); c.restore()
    c.new_path()

def lamp(c, x, base, s, on=1.0):
    """A desk lamp: the only warm light in the room."""
    if on: glow(c, x + .5 * s, base, 2.6 * s, .38 * on, WARM)
    oval(c, x, base - .05 * s, .45 * s, .1 * s, (44, 46, 46))
    c.set_source_rgb(*col((52, 56, 56))); c.set_line_width(.07 * s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x, base - .08 * s); c.line_to(x - .25 * s, base - 1.1 * s); c.line_to(x + .4 * s, base - 1.6 * s); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    poly(c, [(x + .25 * s, base - 1.75 * s), (x + .55 * s, base - 1.5 * s), (x + .95 * s, base - 1.05 * s), (x + .35 * s, base - .95 * s)], (60, 66, 64))
    if on:
        poly(c, [(x + .95 * s, base - 1.05 * s), (x + .35 * s, base - .95 * s), (x - .3 * s, base), (x + 1.9 * s, base)], WARM, .07 * on)
        dot(c, x + .65 * s, base - 1.0 * s, .12 * s, (255, 236, 200), on)
    c.new_path()

def keys(c, x, y, s, glint=0.0):
    c.set_source_rgb(*col((150, 156, 150))); c.set_line_width(.05 * s); c.new_path(); c.arc(x, y, .22 * s, 0, 2 * math.pi); c.stroke()
    for k, (ang, L) in enumerate([(-2.2, 1.0), (-1.5, .85), (-.8, .95)]):
        ex, ey = x + math.cos(ang) * (.22 * s + L * .6 * s), y + math.sin(ang) * (.22 * s + L * .6 * s)
        sx, sy = x + math.cos(ang) * .22 * s, y + math.sin(ang) * .22 * s
        c.set_line_width(.09 * s); c.move_to(sx, sy); c.line_to(ex, ey); c.stroke()
        dot(c, ex, ey, .16 * s, (150, 156, 150)); dot(c, ex, ey, .05 * s, (30, 30, 30))
    if glint: glow(c, x + .3 * s, y - .5 * s, .6 * s, .5 * glint, (255, 240, 210))
    c.new_path()

def bell(c, x, y, s, press=0.0):
    """The brass counter bell; (x, y) = its bottom centre."""
    oval(c, x, y, .62 * s, .12 * s, (30, 30, 30))
    c.new_path(); c.arc(x, y - .1 * s, .55 * s, math.pi, 2 * math.pi); c.close_path(); shaded(c, (150, 128, 76), x - .55 * s, x + .55 * s, 1.0)
    c.rectangle(x - .05 * s, y - (.85 - .12 * press) * s, .1 * s, .25 * s); c.set_source_rgb(*col((120, 104, 70))); c.fill()
    oval(c, x, y - (.86 - .12 * press) * s, .14 * s, .05 * s, (140, 120, 80))
    glow(c, x - .2 * s, y - .45 * s, .4 * s, .25, WARM); c.new_path()

# ---------- the hatch (counter window with frosted glass); local coords: glass 0..400 x 0..560 ----------
GW, GH = 400, 560
FROST = np.random.default_rng(7)
FROSTDOTS = [(FROST.uniform(0, GW), FROST.uniform(0, GH), FROST.uniform(1, 4), FROST.uniform(0, 1)) for _ in range(500)]
def hatch(c, fig=0.0, eyes=0.0, tap=0.0, point=0.0, t=0.0, L=1.0, drips=True):
    c.rectangle(-30, -30, GW + 60, GH + 60); shaded(c, WOOD, -30, GW + 30, L)                       # frame
    c.save(); c.rectangle(0, 0, GW, GH); c.clip()
    g = cairo.LinearGradient(0, 0, 0, GH); g.add_color_stop_rgb(0, *col((78, 98, 100), L)); g.add_color_stop_rgb(1, *col((44, 58, 60), L))
    c.set_source(g); c.paint()
    if fig > 0:
        for k in range(7):                                                  # a soft, blurred tall shape behind the glass
            a = fig * .16; e = k * 9
            oval(c, 200, 40, 78 + e, 96 + e, (10, 13, 14), a)               # head, its top above the glass
            oval(c, 200, 420, 200 + e, 300 + e, (10, 13, 14), a)            # shoulders
            c.rectangle(170 - e / 2, 90, 60 + e, 120); c.set_source_rgba(*col((10, 13, 14)), a * .8); c.fill()
        if point > 0:                                                       # an arm raised towards me, blurred
            for k in range(6):
                e = k * 7
                c.set_source_rgba(*col((10, 13, 14)), fig * .15 * point); c.set_line_width(70 + e); c.set_line_cap(cairo.LINE_CAP_ROUND)
                c.move_to(310, 470); c.line_to(250, 300); c.stroke()
            c.set_line_cap(cairo.LINE_CAP_BUTT)
        if tap > 0:                                                         # a fingertip pressed flat on the glass: sharp
            oval(c, 236, 286, 22, 30, (16, 20, 21), .95 * tap)
            oval(c, 236, 286, 22, 30, (110, 130, 130), .5 * tap, stroke=3)
            c.set_source_rgba(*col((16, 20, 21)), .7 * tap); c.set_line_width(36); c.move_to(240, 300); c.line_to(262, 380); c.stroke()
    for (fx, fy, r, q) in FROSTDOTS: dot(c, fx, fy, r, (150, 170, 170) if q > .5 else (20, 26, 26), .08 * L)
    for k in range(9):                                                      # condensation runs
        xx = 20 + k * 45 + (k * 37) % 20; yl = 60 + (k * 97) % 300
        c.set_source_rgba(*col((140, 165, 165)), .18); c.set_line_width(3); c.move_to(xx, yl); c.line_to(xx + 2, yl + 120 + (k * 53) % 160); c.stroke()
    if eyes > 0:
        for sg in (-1, 1):
            glow(c, 200 + sg * 30, 70, 90, .7 * eyes, GREEN)
            oval(c, 200 + sg * 30, 70, 13, 7, (220, 255, 236), eyes)
    c.restore()
    c.rectangle(0, GH - 14, GW, 14); c.set_source_rgb(*col((4, 5, 6))); c.fill()                     # the gap under the glass
    rrect(c, -60, GH, GW + 120, 50, 6); shaded(c, (70, 56, 42), -60, GW + 60, L)                       # the counter ledge
    c.new_path()

def at_hatch(c, tx, ty, s, **k):
    c.save(); c.translate(tx, ty); c.scale(s, s); hatch(c, **k); c.restore()

def drip(c, x, y0, y1, t, n=3, a=1.0, sp=1.0, seed=0):
    for k in range(n):
        ph = ((t * sp + k / n + seed * .37) % 1.0)
        y = y0 + (y1 - y0) * ph ** 1.6
        oval(c, x + k * 9 - 9, y, 5, 9, (120, 150, 152), .7 * a)

def puddle(c, x, y, r, t, a=1.0):
    oval(c, x, y, r, r * .16, (40, 56, 58), .8 * a)
    oval(c, x - r * .2, y - r * .03, r * .5, r * .05, (110, 140, 140), .25 * a)
    for k in range(2):
        rr = r * .2 + (t * 60 + k * 80) % (r * .8)
        c.save(); c.translate(x, y); c.scale(1, .16); c.new_path(); c.arc(0, 0, rr, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*col((140, 170, 170)), .3 * a * (1 - rr / r)); c.set_line_width(2); c.stroke()
    c.new_path()

# ---------- places ----------
def office(c, L=1.0):
    """The lost property office at night: the counter hatch on the left, shelves of boxes on the right, my desk."""
    vgrad(c, 0, H, (24, 30, 32), (12, 15, 16))
    for k in range(10): c.rectangle(k * 112 + 30, 0, 3, 1500); c.set_source_rgba(0, 0, 0, .18); c.fill()
    rrect(c, 70, 170, 940, 110, 8); c.set_source_rgb(*col((30, 40, 42))); c.fill()                          # the sign
    rrect(c, 70, 170, 940, 110, 8); c.set_source_rgba(*col((140, 160, 160)), .5); c.set_line_width(3); c.stroke()
    fit_text(c, "LOST PROPERTY", 540, 250, 76, 860, (210, 222, 218), 1, False)
    fit_text(c, "PORT SOLACE FERRY TERMINAL", 540, 330, 30, 700, (130, 150, 150), 1, False)
    at_hatch(c, 80, 470, .95, L=L)
    # the shelves
    for r in range(4):
        y = 520 + r * 230
        c.rectangle(560, y + 190, 480, 16); c.set_source_rgb(*col((60, 50, 40), L)); c.fill()
        for j in range(3):
            bw = 120 + (r * 3 + j * 7) % 3 * 12
            box(c, 625 + j * 150, y + 190, bw, 110 + (r + j) % 2 * 30, .75 * L, label=f"{1 + r * 3 + j + 90}" if r == 3 else None, small_tag=(r + j) % 2 == 0)
    c.rectangle(556, 500, 14, 940); c.set_source_rgb(*col((50, 42, 34))); c.fill(); c.rectangle(1030, 500, 14, 940); c.fill()
    c.rectangle(0, 1450, W, 470); c.set_source_rgb(*col((18, 18, 18))); c.fill()                         # floor
    rrect(c, 160, 1270, 820, 60, 6); shaded(c, WOOD, 160, 980, L)                                         # my desk
    c.rectangle(200, 1330, 30, 150); c.rectangle(910, 1330, 30, 150); c.set_source_rgb(*col((40, 32, 24))); c.fill()

def me_back(c, x=420, y=1290, L=1.0):
    """Me at my desk, from behind."""
    k = (6, 7, 8)
    oval(c, x, y - 40, 150, 120, k); oval(c, x, y - 200, 70, 82, k)
    c.new_path(); c.arc(x, y - 200, 72, -1.0, .2); c.set_source_rgba(*col(WARM), .35); c.set_line_width(4); c.stroke(); c.new_path()

def desk_close(c, L=1.0):
    vgrad(c, 0, H, (22, 28, 30), (12, 15, 16))
    for k in range(10): c.rectangle(k * 112 + 30, 0, 3, 1200); c.set_source_rgba(0, 0, 0, .18); c.fill()
    for r in range(2):                                                       # shelves behind, out of focus
        y = 420 + r * 300
        c.rectangle(0, y + 200, W, 18); c.set_source_rgb(*col((44, 38, 30))); c.fill()
        for j in range(5): box(c, 110 + j * 220, y + 200, 170, 130 + (r + j) % 2 * 30, .45, small_tag=False)
    rrect(c, -20, 1250, W + 40, 700, 10); shaded(c, WOOD, 0, W, .9 * L)
    c.rectangle(0, 1250, W, 20); c.set_source_rgb(*col((84, 66, 50))); c.fill()

def tag_bg(c):
    vgrad(c, 0, H, (18, 22, 24), (8, 10, 11))
    glow(c, 540, 760, 700, .18, WARM)

def floor_bg(c, L=1.0):
    """Close on the hatch, with the wall below it and the floor."""
    vgrad(c, 0, H, (22, 28, 30), (12, 15, 16))
    c.rectangle(0, 1440, W, 480); c.set_source_rgb(*col((18, 18, 18))); c.fill()
    for k in range(6): c.rectangle(0, 1440 + k * 60, W, 2); c.set_source_rgba(1, 1, 1, .03); c.fill()

# ---------- scenes ----------
def title(c): ad_title(c, "LOST PROPERTY")

def s01(c): office(c)
def s01d(c, t, T):
    lamp(c, 760, 1270, 150, on=1.0); me_back(c); clock(c, 800, 380, "02:55", .55)

def s02(c): tag_bg(c)
def s02d(c, t, T):
    rows = [("ITEM", "UMBRELLA", ease(cl((t - 1.4) / .3))), ("FOUND", "FERRY DECK", ease(cl((t - 2.6) / .3))), ("DATE", "14 DEC", ease(cl((t - 3.6) / .3)))]
    tag(c, 540, 380, 600, 900, -.03 + .02 * math.sin(t * 1.3), rows, string=300)

def s03(c): desk_close(c)
def s03d(c, t, T):
    lamp(c, 190, 1270, 260, on=1.0)
    a = cl((t - .3) / .25)
    box(c, 640, 1290, 420, 300, .95, small_tag=True)
    c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .35 * (1 - a)); c.fill()
    clock(c, 160, 230, "03:00", .85)

def s04(c): tag_bg(c)
def s04d(c, t, T):
    rows = [("ITEM", "KEYS", 1), ("FOUND", "UNDER THE PIER", 1), ("DATE", "28 DEC", 1)]
    tag(c, 540, 380, 640, 940, .02 + .015 * math.sin(t * 1.1), rows, string=300, hl=ease(cl((t - 1.3) / .8)), hl_row=2)

def s05(c): desk_close(c)
def s05d(c, t, T):
    lamp(c, 190, 1270, 260, on=1.0)
    box(c, 600, 1290, 420, 300, .95, open_=1.0)
    c.save(); c.rectangle(0, 0, W, 1000); c.clip(); keys(c, 600, 1040, 300, glint=.5 + .5 * math.sin(t * 3)); c.restore()
    up = ease(cl((t - 2.5) / .6))
    my_hand(c, 900, 1560, 120, up=up * 1.6)

def s06(c): desk_close(c)
def s06d(c, t, T):
    lamp(c, 150, 1270, 220, on=1.0)
    clock(c, 160, 230, "03:15", .85)
    def pop(t0): return ease(cl((t - t0) / .35))
    p = pop(2.4)
    if p:
        box(c, 330, 1290, 300, 220 * p, .95, open_=p)
        for k in range(5): c.rectangle(260 + k * 0, 1290 - 220 * p - 30 + k * 34, 120, 26); c.set_source_rgb(*col((120, 36, 42) if k % 2 == 0 else (170, 160, 140))); c.fill()
    p = pop(3.6)
    if p:
        box(c, 640, 1300, 300, 200 * p, .95, open_=p)
        for sg in (-1, 1):
            c.new_path(); c.arc(640 + sg * 52, 1300 - 200 * p - 28, 40, 0, 2 * math.pi); c.set_source_rgb(*col((30, 30, 30))); c.set_line_width(9); c.stroke()
            c.new_path(); c.arc(640 + sg * 52, 1300 - 200 * p - 28, 36, 0, 2 * math.pi); c.set_source_rgba(*col((170, 200, 200)), .18); c.fill()
        c.set_line_width(8); c.set_source_rgb(*col((30, 30, 30))); c.move_to(628, 1300 - 200 * p - 34); c.line_to(652, 1300 - 200 * p - 34); c.stroke()
    p = pop(4.7)
    if p:
        box(c, 900, 1290, 260, 190 * p, .95, open_=p)
        c.save(); c.translate(900, 1290 - 190 * p - 40); c.rotate(-.15)
        rrect(c, -60, -100, 120, 200, 18); c.set_source_rgb(*col((10, 12, 14))); c.fill()
        rrect(c, -52, -90, 104, 180, 14); c.set_source_rgba(*col((90, 170, 175)), .8 * p); c.fill()
        c.restore(); glow(c, 900, 1060, 160, .35 * p, (90, 180, 180))
    c.new_path()

def s07(c): tag_bg(c)
def s07d(c, t, T):
    sway = .015 * math.sin(t * 1.2)
    tag(c, 300, 330, 440, 680, -.2 + sway, [("ITEM", "SCARF", 1), ("FOUND", "UNDER THE PIER", 1), ("DATE", "28 DEC", 1)], L=.6, string=260, back=True)
    tag(c, 780, 300, 440, 680, .18 - sway, [("ITEM", "GLASSES", 1), ("FOUND", "UNDER THE PIER", 1), ("DATE", "28 DEC", 1)], L=.6, string=260, back=True)
    tag(c, 540, 420, 560, 860, .01 + sway, [("ITEM", "PHONE", 1), ("FOUND", "UNDER THE PIER", 1), ("DATE", "28 DEC", 1)], string=360,
        hl=ease(cl((t - 2.4) / .8)), hl_row=1)

def s08(c): vgrad(c, 0, H, (22, 28, 30), (12, 15, 16))
def s08d(c, t, T):
    at_hatch(c, 600 - 330 * 2.4, 1150 - 560 * 2.4, 2.4)
    press = ease(cl((t - .2) / .08)) * cl((.6 - t) / .2)
    bell(c, 600, 1230, 210, press)
    for k in range(3):                                                       # the ring
        r = 120 + ((t - .25) * 260 + k * 70)
        if t > .25: c.new_path(); c.arc(600, 1090, r, math.pi * 1.1, math.pi * 1.9); c.set_source_rgba(*col(WARM), max(0, .6 - r / 700)); c.set_line_width(5); c.stroke()
    c.new_path()

def s09(c): floor_bg(c)
def s09d(c, t, T):
    f = ease(cl((t - .6) / 1.6))
    at_hatch(c, 220, 250, 1.6, fig=f, t=t)
    lx = 220 + 1.6 * GW + 40
    yL = 250 + 1.6 * (GH + 50)
    w = ease(cl((t - 3.2) / .5))
    for k, x in enumerate((300, 520, 760)): drip(c, x, yL, 1440, t, n=2, a=w, sp=.7 + k * .15, seed=k)
    puddle(c, 540, 1460, 140 + 260 * ease(cl((t - 3.3) / 4.0)), t, w)

def s10(c): vgrad(c, 0, H, (22, 28, 30), (12, 15, 16))
def s10d(c, t, T):
    s = 2.6; tx, ty = 540 - 200 * s, 860 - (GH - 7) * s
    at_hatch(c, tx, ty, s, fig=.8)
    gy = 860 + 7 * s                                                         # the bottom of the gap = the top of the ledge
    slide = ease(cl((t - .4) / 1.6)); back = ease(cl((t - 2.6) / .8))
    c.save(); c.rectangle(0, gy, W, H); c.clip()
    ty2 = gy - 260 + 300 * slide
    c.save(); c.translate(540, ty2); c.rotate(-.04)
    rrect(c, -230, 0, 460, 260, 8); shaded(c, (196, 190, 170), -230, 230, 1.0)
    for k in range(9): dot(c, -230, 30 + k * 26, 7, (12, 14, 15))
    fit_text(c, "CLAIM TICKET", 0, 80, 40, 380, (90, 80, 64), 1, False)
    fit_text(c, "No. 103", 0, 200, 110, 400, RINK, 1, False)
    c.restore()
    fx = ty2 - 40 - 280 * back                                                # long grey fingertips pushing it out, then going back
    for k in range(3):
        c.set_source_rgb(*col((70, 80, 80))); c.set_line_width(30); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(470 + k * 50, gy - 40); c.line_to(470 + k * 50 + 6, min(fx + 40, ty2 + 10) - k * 8); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT); c.restore()
    c.rectangle(0, gy - 14 * s, W, 14 * s); c.set_source_rgba(*col((4, 5, 6)), .0); c.fill(); c.new_path()

def s11(c):
    vgrad(c, 0, H, (20, 26, 28), (10, 12, 13))
    for r, y in enumerate((760, 1260)):
        c.rectangle(0, y, W, 22); c.set_source_rgb(*col((60, 50, 40))); c.fill()
        nums = ["101", "102", None, "104"] if r == 0 else ["105", "106", "107", "108"]
        for j, n in enumerate(nums):
            x = 150 + j * 260
            if n: box(c, x, y, 210, 240, .8, label=n, small_tag=False)
            else:
                c.rectangle(x - 105, y - 6, 210, 6); c.set_source_rgba(1, 1, 1, .06); c.fill()        # a clean patch in the dust
def s11d(c, t, T):
    a = ease(cl((t - 1.4) / .6))
    glow(c, 670, 640, 260, .3 * a, WARM)
    c.rectangle(565, 520, 210, 240); c.set_source_rgba(*col(WARM), .05 * a); c.fill()
    fit_text(c, "103?", 670, 670, 70, 200, (210, 190, 150), .5 * a, True)

def s12(c): floor_bg(c)
def s12d(c, t, T):
    taps = [1.0, 1.5, 2.0]
    tap = max([cl(1 - abs(t - k) / .12) for k in taps] + [ease(cl((t - 2.4) / .4))])
    point = ease(cl((t - 2.3) / .6))
    at_hatch(c, 220, 250, 1.6, fig=1.0, tap=tap, point=point, t=t)
    for k in taps:
        if t > k:
            r = (t - k) * 400
            c.new_path(); c.arc(220 + 1.6 * 236, 250 + 1.6 * 286, r, 0, 2 * math.pi); c.set_source_rgba(*col((170, 200, 200)), max(0, .4 - r / 900)); c.set_line_width(4); c.stroke()
    c.new_path()
    puddle(c, 540, 1470, 420, t)

def s13(c): desk_close(c, .8)
def s13d(c, t, T):
    lamp(c, 900, 1270, 200, on=1.0)
    k = (8, 10, 11)
    c.set_source_rgb(*col(k)); c.set_line_width(200); c.move_to(-100, 1200); c.line_to(560, 940); c.stroke()     # my arm (sleeve)
    c.set_line_width(120); c.move_to(560, 940); c.line_to(700, 885); c.stroke()                                 # wrist
    oval(c, 760, 860, 95, 80, k)                                                                                  # fist
    c.set_source_rgba(*col((206, 200, 184)), .9); c.set_line_width(5)
    for d in (-8, 8): c.save(); c.translate(640 + d, 910); c.scale(.35, 1); c.new_path(); c.arc(0, 0, 66, 0, 2 * math.pi); c.restore(); c.stroke()
    sw = ease(cl((t - .8) / .8))
    tag(c, 640, 990 + 20 * sw, 300, 450, .12 + .1 * math.sin(t * 2) * (1 - sw), [("No.", "103", 1)], string=60)
    c.new_path()

def s14(c): tag_bg(c)
def s14d(c, t, T):
    k = (8, 10, 11)
    c.set_source_rgb(*col(k)); c.set_line_width(140); c.move_to(-60, 210); c.line_to(1140, 150); c.stroke()         # my wrist across the top
    c.set_source_rgba(*col((206, 200, 184)), .9); c.set_line_width(5)
    c.save(); c.translate(540, 180); c.scale(.3, 1); c.new_path(); c.arc(0, 0, 76, 0, 2 * math.pi); c.restore(); c.stroke()
    rows = [("No.", "No. 103", ease(cl((t - 1.4) / .3))), ("ITEM", "1 NIGHT PORTER", ease(cl((t - 2.9) / .3))),
            ("FOUND", "UNDER THE PIER", ease(cl((t - 4.3) / .3))), ("DATE", "28 DEC", ease(cl((t - 4.8) / .3)))]
    tag(c, 540, 420, 660, 1000, .02 * math.sin(t * 1.3), rows, string=170)

def s15(c): floor_bg(c, .9)
def s15d(c, t, T):
    e = ease(cl((t - 1.0) / .6))
    at_hatch(c, 220, 250, 1.6, fig=1.0, eyes=e, t=t, L=.9)
    puddle(c, 540, 1480, 520, t)
    w = ease(cl((t - 4.0) / .8))
    for k in range(3):                                                         # the whisper
        r = 40 + ((t * 120 + k * 60) % 200)
        c.new_path(); c.arc(540, 420, r + 60, .3, math.pi - .3); c.set_source_rgba(*col(GREEN), .35 * w * (1 - r / 240)); c.set_line_width(4); c.stroke()
    c.new_path(); clock(c, 150, 270, "03:33", .7)

B = "n20_"
S = {
 B + "00": lambda: mk(title, None, z=(1.0, 1.04, 540, 800), fog=.15, bright=1.1),
 B + "01": lambda: mk(s01, s01d, z=(1.0, 1.06, 540, 900), key="01", fog=.15),
 B + "02": lambda: mk(s02, s02d, z=(1.0, 1.05, 540, 800), key="02", fog=.1),
 B + "03": lambda: mk(s03, s03d, z=(1.0, 1.08, 560, 1000), key="03", fog=.12),
 B + "04": lambda: mk(s04, s04d, z=(1.0, 1.06, 540, 900), key="04", fog=.1),
 B + "05": lambda: mk(s05, s05d, z=(1.0, 1.06, 600, 1000), key="05", fog=.12),
 B + "06": lambda: mk(s06, s06d, z=(1.0, 1.05, 560, 1000), key="06", fog=.12),
 B + "07": lambda: mk(s07, s07d, z=(1.0, 1.06, 540, 800), key="07", fog=.1),
 B + "08": lambda: mk(s08, s08d, z=(1.0, 1.04, 600, 1000), key="08", fog=.12, shake=2),
 B + "09": lambda: mk(s09, s09d, z=(1.0, 1.08, 540, 800), key="09", fog=.15),
 B + "10": lambda: mk(s10, s10d, z=(1.0, 1.05, 540, 1000), key="10", fog=.1),
 B + "11": lambda: mk(s11, s11d, z=(1.0, 1.08, 640, 700), key="11", fog=.12),
 B + "12": lambda: mk(s12, s12d, z=(1.0, 1.1, 560, 700), key="12", fog=.15),
 B + "13": lambda: mk(s13, s13d, z=(1.0, 1.08, 640, 950), key="13", fog=.1),
 B + "14": lambda: mk(s14, s14d, z=(1.0, 1.05, 540, 900), key="14", fog=.1),
 B + "15": lambda: mk(s15, s15d, z=(1.0, 1.14, 540, 600), key="15", fog=.15, fin=.3),
 B + "99": lambda: mk(ad_end, None, z=(1.0, 1.02, 540, 960), fog=.15),
}
SOUND = {"rain_default": 0.12, "waves_default": .12, "drone": 0.95,
         "rain": {}, "waves": {},
         "hits": [(B + "00", .2, 40, .5, 2, "thud"), (B + "03", .3, 30, .5, 1.5, "thud"), (B + "04", 1.3, 34, .5, 2, "thud"),
                  (B + "05", 2.6, 30, .4, 1.5, "thud"), (B + "06", 2.4, 200, .08, 30, "thud"), (B + "06", 3.6, 200, .08, 30, "thud"),
                  (B + "06", 4.7, 200, .08, 30, "thud"), (B + "08", .25, 2100, .05, 5, "bell"), (B + "09", .6, 28, .6, 1.5, "thud"),
                  (B + "10", .5, 60, .3, 3, "thud"), (B + "11", 1.4, 30, .5, 1.5, "thud"),
                  (B + "12", 1.0, 260, .12, 30, "thud"), (B + "12", 1.5, 260, .12, 30, "thud"), (B + "12", 2.0, 260, .12, 30, "thud"),
                  (B + "13", .8, 26, .7, 1.5, "thud"), (B + "15", 1.0, 26, .9, 1.4, "thud"), (B + "15", 4.0, 26, .6, 1.4, "thud"),
                  (B + "99", .1, 40, .4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=[f"n20_{a}" for a in sys.argv[2:]] or None, name="sheet_n20", at=(0.35, 0.93))
    else: render_episode(EPN, S, DUR, "After Dark - Lost Property.mp4", SOUND)
