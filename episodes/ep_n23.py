"""After Dark - The Time Capsule. 30 December: the school time capsule from 1996 is dug up on the cliff. One letter is left over, addressed to me in my own handwriting, though I was born in 2004: "Don't go back up the cliff tonight." At 2am I go back. A dry envelope on the filled-in hole: a photo of me asleep, taken from inside my room. Digging behind me; a second hole, a spade; something climbs out wearing my coat. "Thirty years down there. Now it's your turn." """
import sys, json; sys.path.insert(0, "/home/claude/ep")
import ep_n9, ep_n13
from ep_n11 import *
from ep_n7 import torch_beam
clock = ep_n13.clock

EPN = "n23"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = dict(json.load(open(f"{EP}/scripts_{EPN}.json"))[EPN])
CAPT["06"] = "Inside, just one line. “Don't go back up the cliff tonight.”"
CAPT["10"] = "On the back, in my handwriting. “You never listen.”"
CAPT["15"] = "“Thirty years down there. Now it's your turn.”"
ep_n9.CAPT.clear(); ep_n9.CAPT.update(CAPT)          # mk() reads its captions from ep_n9
PAD = {"01": .5, "02": .6, "03": .9, "04": 1.0, "05": .9, "06": 1.1, "07": .9, "08": .9, "09": 1.2, "10": 1.3, "11": 1.0, "12": 1.0, "13": 1.1, "14": 1.0, "15": 3.0}
DUR = {"n23_00": 2.8}
for k in sorted(CAPT): DUR[f"n23_{k}"] = VO[f"n23_{k}"] + PAD.get(k, .35)
DUR["n23_99"] = 3.6

COAT = (104, 84, 38); SIL = (6, 8, 9); PALE = (214, 255, 236); PAPER = (196, 186, 160); INK = (34, 40, 66)
MUD = (34, 28, 22); GRASS = (22, 32, 28); TIN = (96, 104, 104); MOONC = (200, 214, 206); STAMPR = (190, 40, 44)

def hw(c, txt, x, y, size, colr=INK, a=1.0, rot=-.03, center=True):
    """'Handwriting': a slanted serif italic, a little uneven."""
    c.save(); c.translate(x, y); c.rotate(rot)
    c.select_font_face("Gelasio", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
    xb, yb, tw, th, xa, ya = c.text_extents(txt)
    c.move_to(-tw / 2 - xb if center else 0, 0); c.set_source_rgba(*col(colr), a); c.show_text(txt); c.new_path(); c.restore()

def fit_text(c, txt, x, y, size, maxw, colr=(236, 242, 240), a=1.0, bold=True):
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size); xb, yb, tw, th, xa, ya = c.text_extents(txt)
    if tw > maxw: size *= maxw / tw; c.set_font_size(size); xb, yb, tw, th, xa, ya = c.text_extents(txt)
    c.set_source_rgba(*col(colr), a); c.move_to(x - tw / 2 - xb, y); c.show_text(txt); c.new_path()

# ---------- props ----------
def envelope(c, cx, cy, w, rot=0.0, name="Alex Morgan", sub="To be opened 30.12.2026", stamp=True, L=1.0, glowa=0.0):
    h = w * .62
    c.save(); c.translate(cx, cy); c.rotate(rot)
    if glowa: glow(c, 0, 0, w * .9, .35 * glowa, (230, 230, 200))
    rrect(c, -w / 2 + 10, -h / 2 + 14, w, h, 8); c.set_source_rgba(0, 0, 0, .45); c.fill()
    rrect(c, -w / 2, -h / 2, w, h, 8); c.set_source_rgb(*col(PAPER, L)); c.fill()
    c.set_source_rgba(*col((150, 140, 116), L), 1); c.set_line_width(max(2, w * .006))
    c.move_to(-w / 2, -h / 2); c.line_to(0, h * .08); c.line_to(w / 2, -h / 2); c.stroke()
    if name: hw(c, name, 0, h * .22, w * .1, INK, .95 * L)
    if sub: hw(c, sub, 0, h * .38, w * .048, INK, .8 * L, rot=0)
    if stamp:
        c.save(); c.translate(w * .3, -h * .28); c.rotate(.18)
        rrect(c, -w * .14, -w * .05, w * .28, w * .1, 6); c.set_source_rgba(*col(STAMPR), .85 * L); c.set_line_width(max(2, w * .008)); c.stroke()
        fit_text(c, "SEALED 1996", 0, w * .02, w * .045, w * .25, STAMPR, .9 * L)
        c.restore()
    c.restore()

def tin_trunk(c, x, y, s, open_=0.0, L=1.0, label=True):
    """The capsule: a dented metal trunk. x, y = bottom centre."""
    w, h = 420 * s, 230 * s
    oval(c, x, y + 6 * s, w * .56, 22 * s, (0, 0, 0), .5)
    rrect(c, x - w / 2, y - h, w, h, 18 * s); shaded(c, col_scale(TIN, L), x - w / 2, x + w / 2)
    for k in (-.3, .3): c.rectangle(x + k * w - 8 * s, y - h, 16 * s, h); c.set_source_rgb(*col((70, 76, 76), L)); c.fill()
    if label:
        rrect(c, x - 130 * s, y - h * .7, 260 * s, 90 * s, 6 * s); c.set_source_rgb(*col((170, 164, 140), L)); c.fill()
        fit_text(c, "TIME CAPSULE", x, y - h * .7 + 40 * s, 34 * s, 240 * s, (40, 40, 40), L)
        fit_text(c, "1996", x, y - h * .7 + 78 * s, 30 * s, 240 * s, (40, 40, 40), L)
    lh = 60 * s
    if open_ < .5: rrect(c, x - w / 2 - 8 * s, y - h - lh, w + 16 * s, lh, 16 * s); shaded(c, col_scale(TIN, L * 1.1), x - w / 2, x + w / 2)
    else:
        poly(c, [(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2 + 10 * s, y - h - 120 * s), (x - w / 2 - 10 * s, y - h - 120 * s)], col_scale(TIN, L * .8))

def hole(c, x, y, rx, ry, filled=False, L=1.0, fresh=False):
    oval(c, x, y, rx * 1.25, ry * 1.4, MUD, L)                                   # spoil round the edge
    if filled:
        oval(c, x, y - ry * .2, rx * 1.05, ry * 1.1, col_scale(MUD, 1.25), L)
        for k in range(14):
            a = k * .9; dot(c, x + rx * .8 * math.cos(a) * (k % 3) / 3, y + ry * .6 * math.sin(a) * (k % 4) / 4, 8, col_scale(MUD, .7), L)
    else:
        oval(c, x, y, rx, ry, (2, 2, 2))
        if fresh:
            for k in range(9): oval(c, x - rx * 1.3 + k * rx * .33, y - ry * 1.3 - (k % 3) * 8, 30, 16, col_scale(MUD, 1.3), L)

def spade(c, x, y, s, L=1.0):
    c.rectangle(x - 7 * s, y - 330 * s, 14 * s, 260 * s); c.set_source_rgb(*col((70, 54, 38), L)); c.fill()
    rrect(c, x - 40 * s, y - 360 * s, 80 * s, 22 * s, 8 * s); c.fill()
    poly(c, [(x - 52 * s, y - 80 * s), (x + 52 * s, y - 80 * s), (x + 48 * s, y + 20 * s), (x, y + 50 * s), (x - 48 * s, y + 20 * s)], (110, 116, 116), L)
    oval(c, x, y + 30 * s, 90 * s, 20 * s, col_scale(MUD, 1.2), L)

def cliff(c, night=True, L=1.0):
    """The cliff top: sky, the sea far below on the left, wet grass, a fence."""
    if night: vgrad(c, 0, 900, (6, 10, 13), (22, 34, 38))
    else: vgrad(c, 0, 900, (44, 54, 58), (92, 104, 104))
    if night:
        rng = np.random.default_rng(4)
        for k in range(50): dot(c, rng.uniform(0, W), rng.uniform(0, 500), rng.uniform(1, 2.2), MOONC, rng.uniform(.1, .4))
    vgrad(c, 760, 960, (12, 22, 26) if night else (60, 76, 78), (8, 14, 16) if night else (40, 52, 54))       # the sea
    for k in range(5): c.rectangle(0, 790 + k * 34, W, 2); c.set_source_rgba(*col(MOONC), .06 if night else .12); c.fill()
    # lighthouse far off on the point, dark
    c.rectangle(930, 610, 26, 160); c.set_source_rgb(*col((18, 24, 26) if night else (54, 62, 64))); c.fill()
    poly(c, [(920, 610), (966, 610), (943, 580)], (18, 24, 26) if night else (54, 62, 64))
    c.new_path(); c.move_to(-20, 900); c.curve_to(300, 860, 700, 840, 1100, 880); c.line_to(1100, H); c.line_to(-20, H); c.close_path()
    g = cairo.LinearGradient(0, 860, 0, H); g.add_color_stop_rgb(0, *col(GRASS if night else (50, 64, 54), L)); g.add_color_stop_rgb(1, *col((8, 12, 11) if night else (24, 32, 28), L)); c.set_source(g); c.fill()
    rng = np.random.default_rng(7)
    for k in range(160):
        x = rng.uniform(0, W); y = rng.uniform(880, 1900); h = 10 + (y - 880) * .03
        c.set_source_rgba(*col((40, 60, 50) if night else (80, 100, 84)), .35); c.set_line_width(2); c.move_to(x, y); c.line_to(x + rng.uniform(-6, 6), y - h); c.stroke()
    for k in range(6):                                                                  # fence posts along the edge
        x = 60 + k * 190; y = 880 - 8 * math.sin(k)
        c.rectangle(x, y - 90, 12, 96); c.set_source_rgb(*col((14, 18, 18) if night else (40, 44, 42))); c.fill()
    c.set_source_rgba(*col((14, 18, 18) if night else (40, 44, 42)), 1); c.set_line_width(3)
    c.move_to(60, 820); c.line_to(1030, 812); c.stroke(); c.move_to(60, 850); c.line_to(1030, 842); c.stroke()

def board(c, x, y, lines, s=1.0, L=1.0):
    for dx in (-150, 150): c.rectangle(x + dx * s - 8 * s, y, 16 * s, 220 * s); c.set_source_rgb(*col((50, 40, 30), L)); c.fill()
    rrect(c, x - 220 * s, y - 120 * s, 440 * s, 150 * s, 10 * s); c.set_source_rgb(*col((170, 170, 160), L)); c.fill()
    for k, ln in enumerate(lines): fit_text(c, ln, x, y - 70 * s + k * 52 * s, 40 * s, 400 * s, (30, 40, 60), L)

def photo(c, cx, cy, w, rot=0.0, back=False, t=0.0, L=1.0):
    """A square instant photo: my bedroom, me asleep, from inside the room. back=True shows the writing."""
    h = w * 1.18
    c.save(); c.translate(cx, cy); c.rotate(rot)
    rrect(c, -w / 2 + 12, -h / 2 + 16, w, h, 6); c.set_source_rgba(0, 0, 0, .5); c.fill()
    rrect(c, -w / 2, -h / 2, w, h, 6); c.set_source_rgb(*col((214, 210, 196), L)); c.fill()
    if back:
        hw(c, "You never listen.", 0, -h * .02, w * .12, INK, .95 * L, rot=-.05)
        c.restore(); return
    iw = w * .88; ix, iy = -iw / 2, -h / 2 + w * .06
    c.save(); c.rectangle(ix, iy, iw, iw); c.clip()
    vgrad(c, iy, iy + iw, (26, 34, 46), (10, 14, 20))
    # window with curtains, streetlight glow
    c.rectangle(ix + iw * .58, iy + iw * .1, iw * .3, iw * .34); c.set_source_rgb(*col((60, 74, 84))); c.fill()
    c.rectangle(ix + iw * .52, iy + iw * .06, iw * .08, iw * .44); c.rectangle(ix + iw * .86, iy + iw * .06, iw * .08, iw * .44); c.set_source_rgb(*col((40, 30, 44))); c.fill()
    # the bed and me asleep in it
    rrect(c, ix + iw * .06, iy + iw * .52, iw * .76, iw * .34, 14); c.set_source_rgb(*col((60, 54, 74))); c.fill()
    oval(c, ix + iw * .2, iy + iw * .55, iw * .12, iw * .06, (196, 196, 200))                         # pillow
    oval(c, ix + iw * .22, iy + iw * .54, iw * .065, iw * .06, (150, 120, 100))                        # my head
    c.new_path(); c.arc(ix + iw * .2, iy + iw * .52, iw * .07, math.pi * 1.05, math.pi * 1.95); c.set_source_rgb(*col((60, 40, 30))); c.fill()   # hair
    c.new_path(); c.move_to(ix + iw * .28, iy + iw * .6); c.curve_to(ix + iw * .45, iy + iw * .5, ix + iw * .65, iy + iw * .52, ix + iw * .8, iy + iw * .6)
    c.line_to(ix + iw * .8, iy + iw * .78); c.line_to(ix + iw * .28, iy + iw * .78); c.close_path(); c.set_source_rgb(*col((84, 96, 120))); c.fill()
    # my coat on the chair
    poly(c, [(ix + iw * .84, iy + iw * .62), (ix + iw * .98, iy + iw * .62), (ix + iw * 1.0, iy + iw * .9), (ix + iw * .82, iy + iw * .9)], COAT)
    # flash falloff
    glow(c, 0, iy + iw * .62, iw * .7, .25, (230, 230, 230))
    c.restore()
    fit_text(c, "30.12  01:14", ix + iw * .78, iy + iw * .95, w * .06, iw * .4, (255, 150, 60), .95, True)
    c.restore()

def card(c, cx, cy, w, L=1.0):
    """My library card: name and date of birth."""
    h = w * .6
    rrect(c, cx - w / 2 + 10, cy - h / 2 + 12, w, h, 18); c.set_source_rgba(0, 0, 0, .5); c.fill()
    rrect(c, cx - w / 2, cy - h / 2, w, h, 18); c.set_source_rgb(*col((70, 110, 120), L)); c.fill()
    rrect(c, cx - w / 2, cy - h / 2, w, h * .24, 18); c.set_source_rgb(*col((40, 70, 80), L)); c.fill()
    fit_text(c, "PORT SOLACE LIBRARY", cx, cy - h / 2 + h * .16, w * .06, w * .8, (220, 230, 230), L)
    rrect(c, cx - w * .44, cy - h * .16, w * .26, h * .56, 10); c.set_source_rgb(*col((40, 50, 56), L)); c.fill()
    dot(c, cx - w * .31, cy - h * .02, w * .06, (150, 120, 100), L); oval(c, cx - w * .31, cy + h * .3, w * .1, w * .07, COAT, L)
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    for k, (a, b) in enumerate((("NAME", "ALEX MORGAN"), ("BORN", "03 . 05 . 2004"))):
        fit_text(c, a, cx + w * .14, cy - h * .06 + k * h * .3, w * .04, w * .5, (190, 210, 210), L, False)
        fit_text(c, b, cx + w * .14, cy + h * .06 + k * h * .3, w * .07, w * .5, (240, 246, 246), L)

def me(c, x, y, h, t, ph=0.0, torch=None, colr=COAT, L=1.0):
    """Me in my mustard raincoat with the hood up. torch = (x1, y1, w) beam target."""
    if torch: torch_beam(c, x + .2 * h, y - .45 * h, torch[0], torch[1], torch[2], .32)
    ep_n9.walker(c, x, y, h, ph=ph, t=t, colr=col_scale(colr, L), kind=1, rim=.2)
    if torch: dot(c, x + .2 * h, y - .45 * h, .02 * h, (255, 250, 220)); glow(c, x + .2 * h, y - .45 * h, .25 * h, .5, (230, 240, 210))

def thing(c, x, base, h, rise, eye=0.0, L=1.0):
    """It climbs out of the hole: my coat, a dark head under the hood. base = the hole's front lip."""
    c.save(); c.rectangle(0, 0, W, base); c.clip()
    yfeet = base + h * (1 - rise) * .9 + h * .1
    ep_n9.walker(c, x, yfeet, h, colr=col_scale(COAT, .42 * L), kind=1, rim=.12)
    u = h; hx, hy = x, yfeet - .9 * u
    oval(c, hx, hy + .01 * u, .075 * u, .085 * u, SIL)                                                    # no face, only dark
    for sg in (-1, 1):                                                                                  # muddy hands gripping the rim
        if rise > .35: oval(c, x + sg * .3 * u, base - .02 * u, .06 * u, .03 * u, (20, 16, 12))
    c.restore()
    if eye:
        for sg in (-1, 1):
            oval(c, hx + sg * .03 * u, hy, .014 * u, .009 * u, PALE, eye); glow(c, hx + sg * .03 * u, hy, .11 * u, .8 * eye, (120, 230, 200))

def rainfall(c, t, a=.35, n=90, seed=3):
    rng = np.random.default_rng(seed)
    for k in range(n):
        x = rng.uniform(0, W + 200); y0 = rng.uniform(0, H); sp = rng.uniform(1400, 2000)
        y = (y0 + t * sp) % (H + 100) - 50; x2 = x - 40 - (y / H) * 30
        c.set_source_rgba(*col(MOONC), a * rng.uniform(.3, 1)); c.set_line_width(1.6); c.move_to(x2, y); c.line_to(x2 - 10, y + 50); c.stroke()

def table_bg(c, L=1.0):
    vgrad(c, 0, H, (30, 30, 30), (12, 12, 12))
    for k in range(12): c.rectangle(0, k * 170 + 40, W, 3); c.set_source_rgba(0, 0, 0, .35 * L); c.fill()
    glow(c, 540, 760, 760, .2 * L, (220, 200, 160))

def dark_bg(c): vgrad(c, 0, H, (8, 11, 13), (14, 18, 20))

# ---------- scenes ----------
def title(c): ad_title(c, "THE TIME CAPSULE")

def s01(c):
    cliff(c, night=False, L=.85)
    hole(c, 540, 1150, 170, 54)
    board(c, 820, 930, ["PORT SOLACE PRIMARY", "TIME CAPSULE 1996 - 2026"], .9)
    tin_trunk(c, 360, 1220, .6, label=True)
    for k, (x, hh, kd) in enumerate(((120, 360, 0), (220, 330, 2), (600, 300, 1), (720, 350, 1), (980, 380, 0))):
        ep_n9.walker(c, x, 1300 + (k % 2) * 40, hh, colr=(20, 26, 28), kind=kd, rim=.15)
def s01d(c, t, T): rainfall(c, t, .25, 60)

def s02(c):
    table_bg(c)
    rrect(c, 120, 520, 840, 820, 30); shaded(c, TIN, 120, 960)                       # the open trunk, from above
    rrect(c, 160, 560, 760, 740, 20); c.set_source_rgb(*col((30, 32, 32))); c.fill()
    envelope(c, 360, 760, 330, -.2, name="Sophie P.", sub=None, stamp=False)
    envelope(c, 700, 720, 300, .15, name="Liam O.", sub=None, stamp=False)
    envelope(c, 560, 1000, 320, .05, name="Mr Hughes", sub=None, stamp=False)
    rrect(c, 230, 1060, 230, 150, 10); c.set_source_rgb(*col((30, 30, 34))); c.fill()                   # cassette
    rrect(c, 250, 1080, 190, 60, 6); c.set_source_rgb(*col((200, 180, 120))); c.fill()
    fit_text(c, "CLASS 4 1996", 345, 1122, 24, 170, (40, 40, 40))
    for dx in (300, 390): dot(c, dx, 1172, 18, (200, 200, 200)); dot(c, dx, 1172, 7, (30, 30, 30))
    c.save(); c.translate(780, 1130); c.rotate(.2)                                                       # a faded photo
    rrect(c, -110, -120, 220, 240, 6); c.set_source_rgb(*col((200, 196, 180))); c.fill()
    c.rectangle(-95, -105, 190, 170); c.set_source_rgb(*col((90, 104, 110))); c.fill()
    for k in range(5): dot(c, -70 + k * 35, -30, 14, (60, 56, 50)); c.rectangle(-82 + k * 35, -16, 24, 60); c.set_source_rgb(*col((60, 56, 50))); c.fill()
    c.restore()
def s02d(c, t, T): pass

def s03(c): table_bg(c)
def s03d(c, t, T):
    envelope(c, 540, 860, 820, -.04)
    glow(c, 540, 900, 500, .15 * cl(t / 1.5), (230, 230, 200))

def s04(c): table_bg(c, .8)
def s04d(c, t, T):
    envelope(c, 540, 560, 620, -.04, L=.8)
    card(c, 540, 1140, 640)
    a = ease(cl((t - .6) / .5))
    if a:
        c.new_path(); c.set_source_rgba(*col(STAMPR), .85 * a); c.set_line_width(8)
        c.save(); c.translate(540 + 640 * .14, 1140 + 384 * .06 + 384 * .3 - 18); c.scale(200, 50); c.arc(0, 0, 1, 0, 2 * math.pi * a); c.restore(); c.stroke(); c.new_path()

def s05(c): table_bg(c)
def s05d(c, t, T):
    # today's shopping list, and the letter from 1996: the same hand
    c.save(); c.translate(300, 820); c.rotate(-.06)
    rrect(c, -230, -320, 460, 640, 8); c.set_source_rgb(*col((226, 222, 210))); c.fill()
    for k in range(9): c.rectangle(-210, -240 + k * 64, 420, 2); c.set_source_rgba(.3, .4, .6, .25); c.fill()
    for k, ln in enumerate(("milk", "bread", "cat food", "batteries")): hw(c, ln, -170, -190 + k * 64, 50, INK, .95, 0, False)
    hw(c, "Alex Morgan", 0, 220, 64, INK, .95)
    c.restore()
    envelope(c, 790, 860, 480, .08, sub=None)
    fit_text(c, "TODAY", 300, 480, 40, 300, (200, 210, 210), .9)
    fit_text(c, "1996", 790, 600, 40, 300, STAMPR, .9)
    a = ease(cl((t - .8) / .6))
    if a:
        for x in (300, 790):
            c.new_path(); c.set_source_rgba(*col(STAMPR), .8 * a); c.set_line_width(7)
            c.save(); c.translate(x, 1050 if x == 300 else 925); c.scale(210, 62); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.stroke(); c.new_path()

def s06(c): table_bg(c, .7)
def s06d(c, t, T):
    c.save(); c.translate(540, 840); c.rotate(-.03)
    rrect(c, -380, -460, 760, 920, 8); c.set_source_rgb(*col((222, 216, 200))); c.fill()
    c.set_source_rgba(.4, .36, .3, .4); c.set_line_width(3)
    for y in (-150, 150): c.move_to(-380, y); c.line_to(380, y); c.stroke()                               # fold lines
    n = int(len("Don't go back up") * cl(t / 1.6)); m = int(len("the cliff tonight.") * cl((t - 1.4) / 1.4))
    hw(c, "Don't go back up"[:max(n, 0)], -300, -40, 76, INK, .95, 0, False)
    hw(c, "the cliff tonight."[:max(m, 0)], -300, 70, 76, INK, .95, 0, False)
    hw(c, "Alex", 220, 300, 56, INK, .9, -.05)
    c.restore()

def s07(c): cliff(c, night=True)
def s07d(c, t, T):
    x = 360 + t * 40
    me(c, x, 1330, 420, t, ph=t * 5, torch=(x + 520, 1260, 120), L=.75)
    rainfall(c, t, .4)
    clock(c, 760, 140, "02:00", .9)

def s08(c):
    cliff(c, night=True, L=.8)
    hole(c, 540, 1180, 190, 60, filled=True, L=.7)
def s08d(c, t, T):
    torch_beam(c, 540, 1950, 560, 1160, 260, .3)
    glow(c, 550, 1150, 380, .3, (200, 220, 190))
    envelope(c, 550, 1130, 300, .12, name="Alex", sub=None, stamp=False, glowa=1.0)
    rainfall(c, t, .4)

def s09(c): dark_bg(c)
def s09d(c, t, T):
    torch_beam(c, 540, 1950, 540, 820, 380, .22)
    photo(c, 540, 820, 760, -.04, t=t)

def s10(c): dark_bg(c)
def s10d(c, t, T):
    torch_beam(c, 540, 1950, 540, 820, 380, .22)
    photo(c, 540, 820, 760, .05, back=True)

def s11(c): cliff(c, night=True, L=.7)
def s11d(c, t, T):
    me(c, 320, 1420, 560, t, torch=(560, 1300, 90), L=.7)
    if t > .8:                                                                                         # earth flying up in the dark, right
        for k in range(10):
            p = ((t - .8) * 1.1 + k * .37) % 1.6
            if p < 1: dot(c, 860 + 30 * math.sin(k), 1040 - 260 * p + 300 * p * p, 12, (80, 70, 56), .8 * (1 - p))
    rainfall(c, t, .35)

def s12(c):
    cliff(c, night=True, L=.6)
    hole(c, 640, 1200, 210, 64, fresh=True, L=.8)
def s12d(c, t, T):
    a = ease(cl(t / .8))
    torch_beam(c, 120, 1950, 640, 1150, 330 * a + 30, .33)
    glow(c, 640, 1150, 480, .25 * a, (200, 220, 190))
    spade(c, 900, 1170, 1.0, .4 + .6 * a)
    rainfall(c, t, .35)

def s13(c):
    cliff(c, night=True, L=.55)
    hole(c, 540, 1240, 230, 70, L=.8)
def s13d(c, t, T):
    torch_beam(c, 120, 1950, 540, 1100, 320, .3)
    glow(c, 540, 1100, 520, .22, (200, 220, 190))
    thing(c, 540, 1250, 700, ease(cl((t - .3) / 2.6)))
    spade(c, 870, 1210, 1.0, .9)
    rainfall(c, t, .35)

def s14(c):
    cliff(c, night=True, L=.4)
    hole(c, 540, 1420, 260, 80, L=.7)
def s14d(c, t, T):
    torch_beam(c, 300, 1950, 540, 900, 300, .22 * cl(1 - (t - 2.4) / .6) if t > 2.4 else .22)
    thing(c, 540, 1430, 1250, 1.0, eye=ease(cl((t - 1.2) / .4)))

def s15(c): dark_bg(c)
def s15d(c, t, T):
    thing(c, 540, 2400, 2600, 1.0, eye=1.0, L=.6)

B = "n23_"
S = {
 B + "00": lambda: mk(title, None, z=(1.0, 1.04, 540, 800), fog=.15, bright=1.1),
 B + "01": lambda: mk(s01, s01d, z=(1.0, 1.06, 540, 1100), key="01", fog=.25),
 B + "02": lambda: mk(s02, s02d, z=(1.0, 1.06, 540, 900), key="02", fog=.1),
 B + "03": lambda: mk(s03, s03d, z=(1.0, 1.08, 540, 860), key="03", fog=.08),
 B + "04": lambda: mk(s04, s04d, z=(1.0, 1.05, 540, 900), key="04", fog=.08),
 B + "05": lambda: mk(s05, s05d, z=(1.0, 1.05, 540, 860), key="05", fog=.08),
 B + "06": lambda: mk(s06, s06d, z=(1.0, 1.06, 540, 840), key="06", fog=.08),
 B + "07": lambda: mk(s07, s07d, z=(1.0, 1.06, 540, 1100), key="07", fog=.25),
 B + "08": lambda: mk(s08, s08d, z=(1.0, 1.12, 550, 1130), key="08", fog=.2),
 B + "09": lambda: mk(s09, s09d, z=(1.0, 1.08, 540, 820), key="09", fog=.1),
 B + "10": lambda: mk(s10, s10d, z=(1.0, 1.08, 540, 820), key="10", fog=.1),
 B + "11": lambda: mk(s11, s11d, z=(1.0, 1.06, 540, 1100), key="11", fog=.25),
 B + "12": lambda: mk(s12, s12d, z=(1.0, 1.1, 700, 1150), key="12", fog=.22),
 B + "13": lambda: mk(s13, s13d, z=(1.0, 1.08, 540, 1000), key="13", fog=.22, shake=1),
 B + "14": lambda: mk(s14, s14d, z=(1.0, 1.15, 540, 700), key="14", fog=.2),
 B + "15": lambda: mk(s15, s15d, z=(1.0, 1.2, 540, 500), key="15", fog=.15, fin=.4),
 B + "99": lambda: mk(ad_end, None, z=(1.0, 1.02, 540, 960), fog=.15),
}
DIG = lambda sid, t0, n, gap=.9: [(B + sid, t0 + k * gap, 70, .35, 9, "thud") for k in range(n)]
SOUND = {"rain_default": 0.45, "waves_default": .25, "drone": 0.95,
         "rain": {B + "02": .12, B + "03": .1, B + "04": .1, B + "05": .1, B + "06": .1, B + "09": .2, B + "10": .2, B + "15": .3}, "waves": {},
         "hits": [(B + "00", .2, 40, .5, 2, "thud"), (B + "04", .6, 30, .5, 1.5, "thud"), (B + "06", 3.0, 30, .5, 1.5, "thud"),
                  (B + "08", .5, 30, .4, 1.5, "thud"), (B + "09", 4.6, 26, .6, 1.4, "thud"), (B + "10", .4, 30, .4, 1.5, "thud")] +
                 DIG("11", .8, 5) + DIG("12", .1, 3, 1.2) +
                 [(B + "13", .3, 40, .5, 2, "thud"), (B + "14", 1.2, 26, .8, 1.4, "thud"), (B + "15", .2, 30, .6, 1.2, "thud"),
                  (B + "99", .1, 40, .4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=[f"n23_{a}" for a in sys.argv[2:]] or None, name="sheet_n23", at=(0.35, 0.93))
    else: render_episode(EPN, S, DUR, "After Dark - The Time Capsule.mp4", SOUND)
