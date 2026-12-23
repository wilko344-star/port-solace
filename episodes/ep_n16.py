"""After Dark - The Fifth Stocking. On Christmas Eve there is one stocking too many over the fire: old grey wool, soaking wet, with a stranger's name. Next year it has mine."""
import sys, json; sys.path.insert(0, "/home/claude/ep")
import ep_n9, ep_n10, ep_n11, ep_n13
from ep_n11 import *
from ep_n13 import stairs_bg

EPN = "n16"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = dict(json.load(open(f"{EP}/scripts_{EPN}.json"))[EPN])
CAPT["09"] = "I looked her up. Edith Penrose lived in our house, in 1953."
ep_n9.CAPT.clear(); ep_n9.CAPT.update(CAPT)          # mk() reads its captions from ep_n9
PAD = {"01": .5, "02": .9, "03": .6, "04": .9, "05": .5, "06": .7, "07": .9, "08": .8, "09": .6, "10": .9, "11": .9, "12": .7, "13": .7, "14": 1.1, "15": .9, "16": 2.8}
DUR = {"n16_00": 2.8}
for k in sorted(CAPT): DUR[f"n16_{k}"] = VO[f"n16_{k}"] + PAD.get(k, .35)
DUR["n16_99"] = 3.6

WOOL = (104, 112, 112); THREAD = (214, 36, 48); CREAM = (206, 198, 178); WOOD = (150, 112, 72); SAND = (190, 170, 120)
FAM = [("MUM", (128, 38, 40)), ("DAD", (44, 72, 56)), ("JAMIE", (48, 60, 96)), ("POPPY", (128, 38, 40))]
XS = [220, 380, 540, 700, 860]; HANG = 745; SS = 250

# ---------- the stocking ----------
def stock_path(c, x, y, s, fat=1.0):
    w = .22 * s * fat
    c.new_path(); c.move_to(x - w, y + .2 * s); c.line_to(x - w, y + .82 * s)
    c.curve_to(x - w, y + 1.0 * s, x - .05 * s, y + 1.02 * s, x + .1 * s, y + 1.0 * s)
    c.line_to(x + .34 * s, y + 1.0 * s); c.curve_to(x + .48 * s, y + 1.0 * s, x + .48 * s, y + .74 * s, x + .34 * s, y + .74 * s)
    c.line_to(x + w, y + .72 * s); c.line_to(x + w, y + .2 * s); c.close_path()

def stocking(c, x, y, s, colr, name="", grey=False, fat=1.0, L=1.0, stitch=1.0, nsize=.1, roof=0.0, swing=0.0):
    """Hangs from (x, y); s = height. grey = Edith's old wet wool one."""
    c.save(); c.translate(x, y); c.rotate(swing); c.translate(-x, -y)
    c.set_source_rgb(*col((70, 60, 50), L)); c.set_line_width(max(2, .012 * s)); c.move_to(x, y - .04 * s); c.line_to(x, y + .02 * s); c.stroke()
    if roof:          # the wooden house poking out of the top
        poly(c, [(x - .16 * s, y + .06 * s), (x + .02 * s, y - .12 * s * roof), (x + .2 * s, y + .06 * s)], col_scale(WOOD, .8 * L))
    stock_path(c, x, y, s, fat); shaded(c, colr, x - .25 * s, x + .5 * s, L, edge=False)
    if grey:
        c.save(); stock_path(c, x, y, s, fat); c.clip()
        for k in range(40): c.rectangle(x - s, y + .2 * s + k * .022 * s, 2 * s, .006 * s); c.set_source_rgba(0, 0, 0, .18); c.fill()   # knit rows
        for k in range(4): oval(c, x - .12 * s + k * .09 * s, y + (.36 + .11 * (k % 3)) * s, .012 * s, .016 * s, (20, 24, 24), .5)      # moth holes
        vgrad(c, y + .55 * s, y + 1.05 * s, col_scale(colr, 1), (40, 48, 50)); c.restore()            # darker where it's wetter
        c.save(); stock_path(c, x, y, s, fat); c.clip(); c.rectangle(x - s, y + .55 * s, 2 * s, .5 * s); c.set_source_rgba(*col((30, 38, 40)), .45); c.fill(); c.restore()
    cw = .28 * s * max(1, fat)
    if grey:
        c.new_path(); c.move_to(x - cw, y); c.line_to(x + cw, y); c.line_to(x + cw, y + .2 * s)
        for k in range(9): c.line_to(x + cw - (k + .5) * 2 * cw / 9, y + (.2 + .03 * (k % 2)) * s)
        c.line_to(x - cw, y + .2 * s); c.close_path(); c.set_source_rgb(*col((76, 84, 84), L)); c.fill()
    else:
        rrect(c, x - cw, y, 2 * cw, .21 * s, .04 * s); shaded(c, CREAM, x - cw, x + cw, L, edge=False)
    if name:
        if grey: sew(c, name, x, y + .14 * s, nsize * s, stitch, L)
        else: itext(c, name, x, y + .145 * s, nsize * s, col_scale((40, 30, 30), L), 1, True, True)
    c.restore()

def sew(c, name, x, y, size, p=1.0, L=1.0):
    """Thin red thread letters, revealed left to right as they're stitched."""
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
    xb, yb, tw, th, xa, ya = c.text_extents(name); x0 = x - tw / 2 - xb
    c.save(); c.rectangle(x0 - 10, y - size * 1.2, (tw + 20) * p, size * 1.6); c.clip()
    c.move_to(x0, y); c.text_path(name); c.set_source_rgb(*col(THREAD, L)); c.set_line_width(max(1.5, size * .035)); c.stroke()
    c.restore()

def drips(c, x, y, s, t, n=3, a=.8):
    """Drops falling from the toe (x, y) with a puddle growing below."""
    for k in range(n):
        ph = (t * .9 + k / n) % 1
        dy = ph * ph * s
        oval(c, x + (k - 1) * .02 * s, y + dy, .012 * s, .02 * s, (150, 180, 186), a * (1 - ph * .5))

# ---------- the room ----------
def room(c, day=0.0, embers=0.0):
    L = 1 + .7 * day
    vgrad(c, 0, H, col_scale((20, 26, 28), L), col_scale((10, 13, 14), L))
    c.rectangle(130, 0, 820, 1460); c.set_source_rgb(*col((28, 34, 35), L)); c.fill()                         # chimney breast
    rng = np.random.default_rng(16)
    for r in range(36):
        for k in range(7): c.rectangle(130 + k * 124 - 60 * (r % 2), r * 42, 118, 36); c.set_source_rgba(0, 0, 0, rng.uniform(.05, .15)); c.fill()
    c.rectangle(310, 960, 460, 440); c.set_source_rgb(*col((40, 40, 38), L)); c.fill()                         # surround
    c.new_path(); c.move_to(340, 1400); c.line_to(340, 1060); c.curve_to(340, 990, 740, 990, 740, 1060); c.line_to(740, 1400); c.close_path()
    c.set_source_rgb(*col((4, 4, 5))); c.fill()                                                                    # the opening
    for k in range(5): c.rectangle(380 + k * 70, 1330, 54, 14); c.set_source_rgb(*col((30, 30, 30), L)); c.fill()   # grate
    if embers: glow(c, 540, 1340, 200, .3 * embers, (230, 90, 40))
    rrect(c, 90, 690, 900, 56, 8); shaded(c, (64, 48, 36), 90, 990, L)                                             # mantel
    c.rectangle(240, 1400, 600, 50); c.set_source_rgb(*col((38, 38, 38), L)); c.fill()                            # hearth
    c.rectangle(0, 1450, W, H); c.set_source_rgb(*col((16, 14, 13), L)); c.fill()
    oval(c, 540, 1560, 470, 70, (40, 26, 24), .8)                                                                  # rug
    for x in (170, 910):                                                                                            # candles, unlit
        c.rectangle(x - 18, 600, 36, 90); c.set_source_rgb(*col((180, 172, 150), L * .8)); c.fill()
    # a sprig of holly in the middle
    for k in range(3): oval(c, 520 + k * 22, 676, 26, 10, (30, 56, 40), 1, -.4 + k * .4)
    for k in range(3): dot(c, 532 + k * 12, 670, 7, (160, 30, 36))

def garland(c, t, a=1.0):
    for k in range(18):
        x = 110 + k * 50; y = 752 + 10 * math.sin(k * 1.1)
        f = .5 + .5 * math.sin(t * 2 + k * 1.7); dot(c, x, y, 6, (255, 170, 90), a * (.4 + .6 * f)); glow(c, x, y, 30, .2 * a * f, (255, 170, 90))

def fire(c, t, a=1.0):
    glow(c, 540, 1300, 420, .45 * a, (255, 150, 60))
    for k in range(7):
        x = 400 + k * 46; h = 120 + 50 * math.sin(t * 6 + k * 2.1) + 30 * math.sin(t * 9.3 + k)
        poly(c, [(x - 34, 1336), (x + 4 * math.sin(t * 5 + k), 1336 - h), (x + 34, 1336)], (255, 140, 50), .8 * a)
        poly(c, [(x - 18, 1336), (x + 3 * math.sin(t * 7 + k), 1336 - .55 * h), (x + 18, 1336)], (255, 220, 140), .8 * a)

def mclock(c, txt, x=860, y=640):
    rrect(c, x - 70, y - 40, 140, 80, 10); c.set_source_rgb(*col((6, 8, 8))); c.fill()
    itext(c, txt, x, y + 18, 46, (220, 60, 60), 1, True, True)

def family(c, L=1.0, t=0.0, appear=None):
    for k, (nm, cc) in enumerate(FAM):
        if appear is not None and t < appear[k]: continue
        sw = 0
        if appear is not None: sw = .08 * math.exp(-3 * (t - appear[k])) * math.sin((t - appear[k]) * 10)
        stocking(c, XS[k], HANG, SS, cc, nm, L=L, swing=sw)

def moonlight(c):
    poly(c, [(0, 300), (0, 520), (1080, 1500), (1080, 1100)], (150, 190, 200), .06)

# ---------- people ----------
def person(c, x, y, h, colr=(8, 10, 11), bun=False, arms=0.0, rim=.2):
    oval(c, x, y - .36 * h, .2 * h, .38 * h, colr); oval(c, x, y - .86 * h, .1 * h, .12 * h, colr)
    if bun: dot(c, x, y - .99 * h, .055 * h, colr)
    c.set_source_rgb(*col(colr)); c.set_line_width(.07 * h); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sg in (-1, 1):
        c.move_to(x + sg * .15 * h, y - .62 * h); c.line_to(x + sg * (.24 + .1 * arms) * h, y - (.3 + .32 * arms) * h); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    c.new_path(); c.arc(x, y - .86 * h, .1 * h, math.pi * 1.1, math.pi * 1.6); c.set_source_rgba(*col((150, 190, 200)), rim); c.set_line_width(3); c.stroke()

# ---------- the wooden house ----------
def wood_house(c, cx, base, s, faces=4, new=0.0, eye=0.0, L=1.0):
    """A little carved model of our house. s = width."""
    w = s; h = .8 * s; x0 = cx - w / 2
    c.rectangle(x0, base - h, w, h); shaded(c, WOOD, x0, x0 + w, L)
    for k in range(8): c.rectangle(x0, base - h + k * h / 8, w, 3); c.set_source_rgba(0, 0, 0, .18); c.fill()      # planks
    poly(c, [(x0 - .08 * w, base - h), (cx, base - h - .5 * s), (x0 + 1.08 * w, base - h)], col_scale((110, 76, 50), L))
    c.rectangle(x0 + .66 * w, base - h - .44 * s, .12 * w, .26 * s); c.set_source_rgb(*col((100, 70, 46), L)); c.fill()   # chimney
    c.rectangle(cx - .1 * w, base - .34 * h, .2 * w, .34 * h); c.set_source_rgb(*col((70, 46, 30), L)); c.fill()        # door
    itext(c, "14", cx, base - .2 * h, .06 * s, (230, 210, 150), .8 * L, True, True)
    # the big front window, lit, with the little faces in it
    wx, wy, ww, wh = x0 + .12 * w, base - .9 * h, .76 * w, .46 * h
    c.rectangle(wx, wy, ww, wh); c.set_source_rgb(*col((236, 196, 120), L)); c.fill(); glow(c, cx, wy + wh / 2, s * .6, .35 * L, (240, 190, 110))
    c.save(); c.rectangle(wx, wy, ww, wh); c.clip()
    fs = ww / 5.2
    pos = [wx + ww * (.14 + .24 * k) for k in range(4)]
    if new:
        nx = pos[2] + .2 * fs; ny = wy + wh * .42
        c.save(); c.translate(0, (1 - new) * wh * .6)
        oval(c, nx, ny + .9 * fs, .55 * fs, 1.1 * fs, (60, 66, 66)); oval(c, nx, ny, .4 * fs, .5 * fs, (120, 126, 124))          # tall grey one
        for k in range(3): c.rectangle(nx - .4 * fs, ny - .4 * fs + k * .12 * fs, .8 * fs, .04 * fs); c.set_source_rgba(*col((70, 90, 90)), .5); c.fill()   # wet hair
        if eye: eyes(c, nx, ny - .02 * fs, .16 * fs, eye)
        else:
            for sg in (-1, 1): dot(c, nx + sg * .15 * fs, ny, .05 * fs, (20, 20, 20))
        c.restore()
    for k in range(faces):
        px = pos[k]; py = wy + wh * (.62 if k in (2, 3) else .52) + (k == 3) * .12 * wh
        r = .42 * fs * (1 if k < 2 else .82 if k == 2 else .7)
        oval(c, px, py + 1.3 * r, .9 * r, 1.0 * r, col_scale((140, 100, 64), L)); dot(c, px, py, r, col_scale((206, 170, 120), L))
        for sg in (-1, 1): dot(c, px + sg * .35 * r, py - .05 * r, .1 * r, (30, 20, 14))
        c.new_path(); c.arc(px, py + .2 * r, .3 * r, .3, math.pi - .3); c.set_source_rgb(*col((30, 20, 14))); c.set_line_width(max(1, .07 * r)); c.stroke()
    if new and new > .9:       # the long grey hand on my shoulder
        k = 2; px = pos[k]; py = wy + wh * .62; r = .42 * fs * .82
        c.set_source_rgb(*col((120, 126, 124))); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for j in range(4):
            c.set_line_width(.09 * fs); c.move_to(px + .9 * r, py + .7 * r); c.line_to(px + (.2 - .18 * j) * r, py + (1.25 + .04 * j) * r); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_BUTT)
    c.restore()
    c.set_source_rgb(*col((90, 62, 40), L)); c.set_line_width(.025 * s); c.rectangle(wx, wy, ww, wh); c.stroke()
    c.move_to(wx + ww / 2, wy); c.line_to(wx + ww / 2, wy + wh); c.set_line_width(.012 * s); c.stroke()

def table_bg(c):
    vgrad(c, 0, H, (10, 12, 13), (18, 20, 20))
    c.rectangle(0, 1180, W, 740); c.set_source_rgb(*col((34, 26, 20))); c.fill()
    for k in range(6): c.rectangle(0, 1200 + k * 60, W, 3); c.set_source_rgba(0, 0, 0, .25); c.fill()

# ---------- the phone: the archive ----------
def archive(page):
    def scr(c, w, h, t):
        vgrad(c, 0, h, (236, 232, 222), (222, 218, 206))
        c.rectangle(0, 0, w, 200); c.set_source_rgb(*col((30, 36, 40))); c.fill()
        itext(c, "00:14", 40, 70, 30, (230, 236, 236)); itext(c, "Solace Archive", w / 2, 160, 40, (240, 240, 236), 1, True, True)
        c.rectangle(30, 240, w - 60, 2); c.set_source_rgb(*col((60, 60, 60))); c.fill()
        c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        if page == 1:
            itext(c, "PORT SOLACE GAZETTE · 1953", w / 2, 300, 30, (40, 40, 40), 1, True, True)
            # an old photo of the house
            c.rectangle(60, 340, w - 120, 380); c.set_source_rgb(*col((120, 116, 106))); c.fill()
            c.save(); c.rectangle(60, 340, w - 120, 380); c.clip()
            poly(c, [(130, 520), (w / 2, 380), (w - 130, 520)], (70, 66, 60)); c.rectangle(150, 520, w - 300, 200); c.set_source_rgb(*col((90, 86, 78))); c.fill()
            c.rectangle(190, 550, w - 380, 80); c.set_source_rgb(*col((50, 48, 44))); c.fill()
            person(c, w - 170, 720, 170, (40, 38, 34), bun=True, rim=0)
            c.restore()
            itext(c, "Miss Edith Penrose,", 50, 790, 36, (30, 30, 30), 1, True)
            itext(c, "at home, Christmas 1953", 50, 836, 30, (70, 70, 66), 1, False)
            a = cl((t - 2.2) / .3)
            rrect(c, 40, 880, w - 80, 110, 18); c.set_source_rgba(*col(RED), .14 * a); c.fill()
            itext(c, "14 Harbour Row", w / 2, 952, 52, RED, a, True, True)
            itext(c, "(our house)", w / 2, 1040, 32, (110, 60, 60), a, False, True)
        else:
            itext(c, "PORT SOLACE GAZETTE · 28 DEC 1953", w / 2, 300, 26, (40, 40, 40), 1, True, True)
            for j, ln in enumerate(["LOST IN", "CHRISTMAS EVE", "STORM"]):
                itext(c, ln, w / 2, 400 + j * 70, 58, (20, 20, 20), 1, True, True)
            c.rectangle(30, 600, w - 60, 2); c.set_source_rgb(*col((60, 60, 60))); c.fill()
            for k in range(7):
                c.rectangle(50, 640 + k * 38, (w - 100) * (.95 if k % 3 else .7), 14); c.set_source_rgba(0, 0, 0, .25); c.fill()
            a = cl((t - 2.8) / .3)
            rrect(c, 40, 930, w - 80, 120, 18); c.set_source_rgba(*col(RED), .14 * a); c.fill()
            itext(c, "SEARCH CALLED OFF", w / 2, 1008, 48, RED, a, True, True)
    return scr

# ---------- the landing ----------
def landing(c, t, n=8):
    vgrad(c, 0, H, (78, 58, 54), (54, 40, 38))
    rng = np.random.default_rng(5)
    for k in range(900): dot(c, rng.uniform(0, W), rng.uniform(0, H), 2, (96, 72, 66), .5)                 # carpet pile
    for x0 in (0, 900):                                                                                   # skirting either side
        c.rectangle(x0, 0, 180, H); c.set_source_rgb(*col((34, 38, 38))); c.fill()
    c.rectangle(170, 0, 14, H); c.set_source_rgb(*col((70, 70, 66))); c.fill(); c.rectangle(896, 0, 14, H); c.fill()
    for (y, side) in ((300, 1), (900, -1)):                                                              # doorways
        x = 896 if side == 1 else 170
        c.rectangle(x - (0 if side == 1 else 10), y, 24, 360); c.set_source_rgb(*col((90, 84, 70))); c.fill()
    oval(c, 540, 1000, 300, 880, (30, 22, 22), .35)                                                        # the big wet patch
    for k in range(n):
        x = 470 + (90 if k % 2 else 0) + 20 * math.sin(k); y = 1650 - k * 175
        foot(c, x, y, 150, (18, 14, 14), .9, .05 * math.sin(k), k % 2 == 0); foot(c, x + 4, y - 4, 140, (150, 170, 176), .12, .05 * math.sin(k), k % 2 == 0)
    for k in range(400):                                                                                   # sand
        x = rng.normal(540, 200); y = rng.uniform(150, 1800); dot(c, x, y, rng.uniform(1.5, 3.5), SAND, rng.uniform(.3, .8))
    poly(c, [(1080, 0), (1080, 500), (300, 0)], (200, 210, 200), .07)                                   # grey morning light

# ---------- the bin ----------
def bin_bg(c):
    vgrad(c, 0, H, (12, 16, 18), (24, 30, 32))
    c.rectangle(0, 1420, W, 500); c.set_source_rgb(*col((22, 24, 24))); c.fill()
    for k in range(9): c.rectangle(k * 130, 1420, 6, 500); c.set_source_rgba(0, 0, 0, .3); c.fill()
    c.rectangle(0, 300, W, 1120); c.set_source_rgb(*col((26, 30, 30))); c.fill()
    rng = np.random.default_rng(3)
    for r in range(26):
        for k in range(8): c.rectangle(k * 150 - 70 * (r % 2), 300 + r * 43, 142, 36); c.set_source_rgba(*col((44, 48, 46)), rng.uniform(.2, .5)); c.fill()

def wheelie(c, lid=0.0):
    rrect(c, 280, 760, 520, 700, 30); shaded(c, (40, 56, 50), 280, 800, .9)
    for k in range(5): c.rectangle(330 + k * 95, 820, 12, 600); c.set_source_rgba(0, 0, 0, .25); c.fill()
    dot(c, 330, 1470, 50, (12, 12, 12)); dot(c, 750, 1470, 50, (12, 12, 12))
    c.save(); c.translate(800, 760); c.rotate(-1.9 * lid)
    rrect(c, -540, -40, 560, 60, 14); c.set_source_rgb(*col((50, 68, 62))); c.fill()
    c.restore()

def dark_bg(c): vgrad(c, 0, H, (6, 8, 10), (12, 15, 17))

# ---------- scenes ----------
def title(c): ad_title(c, "THE FIFTH STOCKING")

def s01(c): room(c)
def s01d(c, t, T):
    fire(c, t); garland(c, t); family(c, 1.0, t, appear=[.4, 1.2, 2.0, 2.8])

def s02(c): room(c, embers=.5); moonlight(c)
def s02d(c, t, T):
    garland(c, t, .5); family(c, .8); mclock(c, "12:00")
    a = cl((t - 3.4) / .15)
    if a: stocking(c, XS[4], HANG, SS, WOOL, grey=True, L=.85 * a); drips(c, XS[4] + 30, HANG + SS, 220, t, 2, .7 * a)

def s03(c): dark_bg(c); glow(c, 540, 700, 700, .18, (150, 190, 200))
def s03d(c, t, T):
    stocking(c, 470, 230, 1100, WOOL, grey=True, swing=.01 * math.sin(t * 1.3))
    drips(c, 600, 1330, 260, t, 3)
    oval(c, 560, 1470, 200 + 30 * cl(t / T), 30, (90, 120, 126), .4)

def s04(c): dark_bg(c); glow(c, 540, 760, 800, .18, (150, 190, 200))
def s04d(c, t, T):
    stocking(c, 480, 330, 1250, WOOL, "Edith", grey=True, stitch=cl((t - 2.6) / 1.6), nsize=.11)

def s05(c): room(c, day=.6); poly(c, [(0, 200), (0, 600), (1080, 1600), (1080, 1000)], (200, 210, 210), .06)
def s05d(c, t, T):
    family(c, 1.1); stocking(c, XS[4], HANG, SS, WOOL, grey=True)
    person(c, 260, 1660, 760, bun=True)
    person(c, 830, 1700, 820, arms=ease(cl((t - 3.0) / .5)))

def s06(c): bin_bg(c)
def s06d(c, t, T):
    lid = ease(cl(t / .6)) * (1 - ease(cl((t - 3.6) / .4)))
    p = ease(cl((t - .8) / 2.4))
    if lid > .02 or p < 1:
        c.save(); c.rectangle(0, 0, W, 800 + 40 * (1 - lid)); c.clip()
        stocking(c, 520, 380 + 520 * p, 420, WOOL, grey=True, L=.85, swing=.3)
        c.restore()
    wheelie(c, lid)
    if p < .95:     # my hand, pushing it down
        c.set_source_rgb(*col((10, 12, 13))); c.set_line_width(110); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(1180, 100); c.line_to(640, 300 + 520 * p); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
        rrect(c, 520, 250 + 520 * p, 150, 110, 40); c.set_source_rgb(*col((10, 12, 13))); c.fill()
        c.set_source_rgba(*col((150, 190, 200)), .25); c.set_line_width(4); c.move_to(1180, 30); c.line_to(660, 230 + 520 * p); c.stroke()
    rain_lines(c, t)

def rain_lines(c, t, n=80, a=.22, seed=3):
    rng = np.random.default_rng(seed); c.set_line_width(2)
    for k in range(n):
        x = rng.uniform(0, W + 200); y = (rng.uniform(0, H) + t * 1400) % H; L = rng.uniform(30, 60)
        c.set_source_rgba(.7, .8, .82, a * rng.uniform(.4, 1)); c.move_to(x, y); c.line_to(x - .25 * L, y + L); c.stroke()

def s07(c): room(c, day=.8)
def s07d(c, t, T):
    family(c, 1.2)
    a = cl((t - .2) / .3)
    stocking(c, XS[4] - 20, HANG, SS, WOOL, grey=True, fat=1.35, roof=1, L=a); drips(c, XS[4] + 10, HANG + SS, 200, t, 2, .7 * a)

def s08(c): table_bg(c)
def s08d(c, t, T): wood_house(c, 540, 1230, 700, 4)

def s09(c): dark_bg(c)
def s09d(c, t, T): phone(c, archive(1), 540, 820, -.03, 0, t)

def s10(c): dark_bg(c)
def s10d(c, t, T): phone(c, archive(2), 540, 820, .02, 0, t)

STEPS = [(300, 1470), (390, 1375), (290, 1280), (370, 1185), (270, 1090), (340, 995), (250, 900), (310, 805), (220, 710), (280, 615)]
def s11(c): stairs_bg(c)
def s11d(c, t, T):
    n = int(cl((t - .4) / 4.4) * len(STEPS) + .5)
    for k in range(min(n, len(STEPS))):
        x, y = STEPS[k]; f = 1 - .05 * k
        oval(c, x + 10, y - 50, 60 * f, 22, (6, 8, 9), .55)
        foot(c, x, y - 30, 100 * f, (110, 140, 150), .55, -1.3, k % 2 == 0)
    glow(c, 880, 1100, 300, .08, (150, 190, 200))

def s12(c): landing(c, 0)
def s12d(c, t, T): pass

def s13(c): table_bg(c)
def s13d(c, t, T): wood_house(c, 540, 1230, 700, 4, new=1.0)

def s14(c): table_bg(c)
def s14d(c, t, T): wood_house(c, 540, 1230, 700, 4, new=1.0, eye=cl((t - 2.6) / .3))

def s15(c): room(c); moonlight(c)
def s15d(c, t, T):
    family(c, .8); mclock(c, "00:00")
    stocking(c, XS[4], HANG, SS, WOOL, grey=True, L=.85); drips(c, XS[4] + 30, HANG + SS, 220, t, 2, .7)
    eyes(c, 540, 1180, 24, cl((t - 2.6) / .4))

def s16(c): dark_bg(c); glow(c, 540, 760, 800, .18, (150, 190, 200))
def s16d(c, t, T):
    stocking(c, 480, 330, 1250, WOOL, "Jamie", grey=True, stitch=cl((t - 3.0) / 1.6), nsize=.11)
    drips(c, 600, 1580, 120, t, 3)

B = "n16_"
S = {
 B + "00": lambda: mk(title, None, z=(1.0, 1.04, 540, 800), fog=.15, bright=1.1),
 B + "01": lambda: mk(s01, s01d, z=(1.0, 1.06, 540, 900), key="01", fog=.15),
 B + "02": lambda: mk(s02, s02d, z=(1.0, 1.08, 700, 900), key="02", fog=.2),
 B + "03": lambda: mk(s03, s03d, z=(1.0, 1.06, 540, 800), key="03", fog=.15),
 B + "04": lambda: mk(s04, s04d, z=(1.0, 1.05, 540, 700), key="04", fog=.1),
 B + "05": lambda: mk(s05, s05d, z=(1.0, 1.04, 540, 900), key="05", fog=.15),
 B + "06": lambda: mk(s06, s06d, z=(1.0, 1.05, 540, 900), key="06", fog=.3),
 B + "07": lambda: mk(s07, s07d, z=(1.0, 1.12, 840, 900), key="07", fog=.15),
 B + "08": lambda: mk(s08, s08d, z=(1.0, 1.08, 540, 860), key="08", fog=.1),
 B + "09": lambda: mk(s09, s09d, z=(1.0, 1.05, 540, 800), key="09", fog=.1),
 B + "10": lambda: mk(s10, s10d, z=(1.0, 1.05, 540, 800), key="10", fog=.1),
 B + "11": lambda: mk(s11, s11d, z=(1.0, 1.08, 400, 1000), key="11", fog=.2),
 B + "12": lambda: mk(s12, s12d, z=(1.0, 1.1, 540, 900), key="12", fog=.15),
 B + "13": lambda: mk(s13, s13d, z=(1.0, 1.1, 540, 860), key="13", fog=.1),
 B + "14": lambda: mk(s14, s14d, z=(1.15, 1.7, 560, 900), key="14", fog=.1),
 B + "15": lambda: mk(s15, s15d, z=(1.0, 1.08, 600, 1000), key="15", fog=.2),
 B + "16": lambda: mk(s16, s16d, z=(1.0, 1.06, 540, 700), key="16", fog=.1, fin=.3),
 B + "99": lambda: mk(ad_end, None, z=(1.0, 1.02, 540, 960), fog=.15),
}
DRIP = [(B + "03", .3 + k * 1.1, 1700, .03, 14, "bell") for k in range(5)] + [(B + "16", .5 + k * 1.1, 1700, .03, 14, "bell") for k in range(4)]
STEPS_SFX = [(B + "11", .4 + k * .46, 60, .45, 7, "thud") for k in range(10)]
SOUND = {"rain_default": 0.15, "waves_default": .1, "drone": 0.95,
         "rain": {B + "06": .6}, "waves": {B + "03": .3, B + "10": .3},
         "hits": [(B + "00", .2, 40, .5, 2, "thud"), (B + "02", 3.4, 34, .7, 1.3, "thud"), (B + "04", 2.6, 30, .5, 1.5, "thud"),
                  (B + "06", 3.6, 90, .5, 6, "thud"), (B + "07", .2, 32, .6, 1.3, "thud"), (B + "13", .3, 30, .6, 1.2, "thud"),
                  (B + "14", 2.6, 28, .9, 1.1, "thud"), (B + "15", 2.6, 30, .7, 1.2, "thud"), (B + "16", 3.0, 28, .8, 1.1, "thud"),
                  (B + "99", .1, 40, .4, 2.5, "thud")] + DRIP + STEPS_SFX}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=[f"n16_{a}" for a in sys.argv[2:]] or None, name="sheet_n16", at=(0.35, 0.93))
    else: render_episode(EPN, S, DUR, "After Dark - The Fifth Stocking.mp4", SOUND)
