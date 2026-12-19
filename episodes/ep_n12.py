"""After Dark - The Advent Calendar. An old calendar from the loft: every night a door opens by itself, and each painting is one step closer to my bed."""
import sys, json; sys.path.insert(0, "/home/claude/ep")
import ep_n9, ep_n10, ep_n11
from ep_n11 import *

EPN = "n12"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = dict(json.load(open(f"{EP}/scripts_{EPN}.json"))[EPN])
ep_n9.CAPT.clear(); ep_n9.CAPT.update(CAPT)          # mk() reads its captions from ep_n9
PAD = {"03": .5, "04": .6, "05": .6, "07": .7, "08": .5, "10": .9, "11": .8, "12": .6, "13": .5, "14": .9, "15": 1.0, "16": 2.6}
DUR = {"n12_00": 2.8}
for k in sorted(CAPT): DUR[f"n12_{k}"] = VO[f"n12_{k}"] + PAD.get(k, .35)
DUR["n12_99"] = 3.6
CARD = (34, 52, 58); CREAM = (196, 188, 160); GOLD = (206, 170, 96); TAPE = (200, 196, 170)
NUMS = [7, 19, 3, 12, 22, 1, 15, 9, 5, 24, 11, 17, 14, 2, 20, 8, 10, 21, 6, 16, 23, 13, 4, 18]   # door numbers, row by row

# ---------- the little paintings ----------
def p_sky(c, w, h, y1):
    vgrad(c, 0, y1, (10, 18, 24), (40, 58, 64))
    for k in range(30): dot(c, (k * 97) % w, (k * 53) % max(1, int(y1 * .8)), 1.5 + (k % 3), (220, 230, 220), .5)
def p_house(c, x, base, w, lit=1, door=True, colr=(40, 50, 54)):
    h = w * 1.0
    c.rectangle(x, base - h, w, h); c.set_source_rgb(*col(colr)); c.fill()
    poly(c, [(x - w * .06, base - h), (x + w * .5, base - h - w * .45), (x + w * 1.06, base - h)], (22, 28, 32))
    for j, (wx, wy) in enumerate(((.15, .2), (.6, .2), (.15, .6))):
        c.rectangle(x + wx * w, base - h + wy * h, w * .26, h * .22); c.set_source_rgb(*col(WARM if (lit and j == 1) else (12, 18, 22))); c.fill()
        if lit and j == 1: glow(c, x + (wx + .13) * w, base - h + (wy + .11) * h, w * .5, .3)
    if door: c.rectangle(x + .6 * w, base - .4 * h, w * .26, .4 * h); c.set_source_rgb(*col((26, 52, 56))); c.fill()

def pic_draw(c, kind, w, h):
    if kind == "street":
        p_sky(c, w, h, h * .62); moon(c, w * .78, h * .16, w * .06)
        vgrad(c, h * .62, h, (56, 70, 72), (30, 40, 42))
        for k in range(6):
            s = 1 - k * .13; x = w * (.02 + k * .08); p_house(c, x - 40 * s, h * (.62 + .02 * (5 - k)), w * .22 * s, lit=0, colr=(34 + 3 * k, 44 + 3 * k, 48))
        p_house(c, w * .5, h * .7, w * .34, lit=1)
        poly(c, [(w * .38, h), (w * .48, h * .66), (w * .52, h * .66), (w * .62, h)], (70, 84, 86))
        lamp(c, w * .92, h * .78, h * .4)
    elif kind == "gate":
        p_sky(c, w, h, h * .5); p_house(c, w * .18, h * .62, w * .64, lit=1)
        vgrad(c, h * .62, h, (60, 72, 74), (34, 42, 44))
        gwall(c, h * .86, h * .2, gate=(w * .36, w * .64), snow=True, colr=(44, 54, 56))
        for k in range(7): c.rectangle(w * (.37 + k * .04), h * .58, w * .015, h * .3); c.set_source_rgb(*col((14, 18, 20))); c.fill()
        c.rectangle(w * .36, h * .6, w * .28, h * .02); c.rectangle(w * .36, h * .8, w * .28, h * .02); c.set_source_rgb(*col((14, 18, 20))); c.fill()
    elif kind == "path":
        p_sky(c, w, h, h * .3); c.rectangle(0, h * .05, w, h * .6); c.set_source_rgb(*col((44, 54, 56))); c.fill()
        c.rectangle(w * .3, h * .2, w * .4, h * .45); c.set_source_rgb(*col((26, 52, 56))); c.fill()
        c.rectangle(w * .75, h * .15, w * .2, h * .2); c.set_source_rgb(*col(WARM)); c.fill(); glow(c, w * .85, h * .25, w * .3, .3)
        poly(c, [(w * .3, h * .65), (w * .7, h * .65), (w * 1.0, h), (0, h)], (96, 110, 110))
        vgrad(c, h * .65, h, (40, 52, 54), (26, 34, 36), 0, w * .0001)
    elif kind == "step":
        c.rectangle(0, 0, w, h); c.set_source_rgb(*col((46, 54, 56))); c.fill()
        c.rectangle(w * .18, 0, w * .64, h * .8); c.set_source_rgb(*col((26, 52, 56))); c.fill()
        rrect(c, w * .36, h * .38, w * .28, h * .06, 4); c.set_source_rgb(*col(GOLD)); c.fill()
        text_center(c, "14", w * .5, h * .25, h * .14, GOLD)
        c.rectangle(w * .1, h * .8, w * .8, h * .08); c.set_source_rgb(*col((90, 96, 94))); c.fill()
        c.rectangle(0, h * .88, w, h * .12); c.set_source_rgb(*col((30, 36, 38))); c.fill()
    elif kind == "letterbox":
        c.rectangle(0, 0, w, h); c.set_source_rgb(*col((26, 52, 56))); c.fill()
        for k in range(2): c.rectangle(w * (.08 + .46 * k), h * .06, w * .38, h * .3); c.set_source_rgba(0, 0, 0, .2); c.fill()
        rrect(c, w * .14, h * .48, w * .72, h * .2, 8); c.set_source_rgb(*col(GOLD)); c.fill()
        rrect(c, w * .2, h * .54, w * .6, h * .08, 4); c.set_source_rgb(*col((8, 8, 8))); c.fill()
        for sg in (-1, 1): oval(c, w * .5 + sg * w * .07, h * .58, w * .035, h * .03, (214, 255, 236)); glow(c, w * .5 + sg * w * .07, h * .58, w * .1, .5, (120, 230, 200))
    elif kind == "hall":
        c.rectangle(0, 0, w, h); c.set_source_rgb(*col((52, 54, 50))); c.fill()
        c.rectangle(w * .3, h * .1, w * .4, h * .72); c.set_source_rgb(*col((26, 52, 56))); c.fill()
        c.rectangle(w * .38, h * .16, w * .24, h * .16); c.set_source_rgb(*col((120, 136, 140))); c.fill()
        rrect(c, w * .42, h * .5, w * .16, h * .04, 3); c.set_source_rgb(*col(GOLD)); c.fill()
        c.rectangle(w * .06, h * .2, w * .16, h * .03); c.set_source_rgb(*col((80, 70, 54))); c.fill()
        oval(c, w * .14, h * .42, w * .08, h * .2, (110, 36, 40))                     # my red coat on the hook
        poly(c, [(0, h * .82), (w, h * .82), (w, h), (0, h)], (64, 56, 46))
    elif kind == "stairs":
        c.rectangle(0, 0, w, h); c.set_source_rgb(*col((44, 48, 46))); c.fill()
        for k in range(8):
            y = h - k * h * .11; x0 = w * (.2 + .04 * k); x1 = w * (.8 - .04 * k)
            c.rectangle(x0, y - h * .11, x1 - x0, h * .11); c.set_source_rgb(*col((70 - 4 * k, 60 - 4 * k, 48 - 3 * k))); c.fill()
            c.rectangle(x0, y - h * .11, x1 - x0, h * .015); c.set_source_rgb(*col((100, 90, 72))); c.fill()
        c.rectangle(w * .34, 0, w * .32, h * .14); c.set_source_rgb(*col((14, 16, 16))); c.fill()
        c.set_source_rgb(*col((30, 24, 20))); c.set_line_width(w * .025); c.move_to(w * .14, h * .95); c.line_to(w * .44, h * .14); c.stroke()
    elif kind == "landing":
        c.rectangle(0, 0, w, h); c.set_source_rgb(*col((46, 50, 48))); c.fill()
        for k, x in enumerate((.08, .4, .72)):
            c.rectangle(w * x, h * .18, w * .22, h * .64); c.set_source_rgb(*col((70, 74, 70) if k != 1 else (84, 86, 80))); c.fill()
            dot(c, w * (x + .18), h * .52, w * .015, GOLD)
        text_center(c, "ME", w * .51, h * .3, h * .07, (40, 40, 38))
        c.rectangle(0, h * .82, w, h * .18); c.set_source_rgb(*col((70, 60, 48))); c.fill()
        glow(c, w * .5, h * .02, w * .4, .35)
    elif kind == "door19":
        c.rectangle(0, 0, w, h); c.set_source_rgb(*col((10, 14, 16))); c.fill()
        c.rectangle(w * .32, h * .1, w * .36, h * .78); c.set_source_rgb(*col((20, 26, 28))); c.fill()
        poly(c, [(w * .6, h * .1), (w * .64, h * .1), (w * .64, h * .88), (w * .6, h * .88)], WARM)
        glow(c, w * .62, h * .5, w * .3, .5)
        poly(c, [(w * .6, h * .88), (w * .64, h * .88), (w * .9, h), (w * .7, h)], WARM, .45)
        c.rectangle(0, h * .88, w, h * .12); c.set_source_rgba(*col((30, 26, 24)), .6); c.fill()
        c.rectangle(w * .05, h * .7, w * .2, h * .18); c.set_source_rgb(*col((26, 30, 32))); c.fill()        # end of my bed
    elif kind in ("bed", "bed2"):
        c.rectangle(0, 0, w, h); c.set_source_rgb(*col((14, 18, 20))); c.fill()
        c.rectangle(w * .78, h * .12, w * .18, h * .28); c.set_source_rgb(*col((30, 40, 46))); c.fill(); dot(c, w * .87, h * .22, w * .03, MOON, .6)
        c.rectangle(w * .05, h * .55, w * .9, h * .35); c.set_source_rgb(*col((40, 46, 52))); c.fill()                   # bed
        rrect(c, w * .1, h * .5, w * .26, h * .12, 12); c.set_source_rgb(*col((150, 156, 150))); c.fill()              # pillow
        oval(c, w * .24, h * .53, w * .085, h * .065, (110, 96, 84)); oval(c, w * .22, h * .49, w * .09, h * .045, (40, 32, 28))   # my sleeping head
        c.new_path(); c.arc(w * .26, h * .54, w * .02, .2, math.pi - .2); c.set_source_rgb(*col((30, 24, 20))); c.set_line_width(2); c.stroke()
        c.new_path(); c.move_to(w * .3, h * .6); c.curve_to(w * .5, h * .5, w * .8, h * .55, w * .95, h * .6); c.line_to(w * .95, h * .9); c.line_to(w * .3, h * .9); c.close_path(); c.set_source_rgb(*col((60, 80, 88))); c.fill()
        c.rectangle(0, h * .9, w, h * .1); c.set_source_rgb(*col((26, 24, 22))); c.fill()
        if kind == "bed2":
            k = (4, 6, 7)
            c.new_path(); c.move_to(w * .5, h * .9); c.curve_to(w * .46, h * .4, w * .52, h * .2, w * .58, h * .08); c.curve_to(w * .66, h * .2, w * .7, h * .5, w * .68, h * .9); c.close_path(); c.set_source_rgb(*col(k)); c.fill()
            oval(c, w * .58, h * .1, w * .07, h * .07, k)
            c.set_line_cap(cairo.LINE_CAP_ROUND)
            for sg, ax in ((-1, .52), (1, .66)):
                c.set_source_rgb(*col(k)); c.set_line_width(w * .022); c.move_to(w * ax, h * .26); c.curve_to(w * (ax + sg * .02), h * .4, w * (.3 if sg < 0 else .8), h * .38, w * (.3 if sg < 0 else .82), h * .46); c.stroke()
            for j in range(4):      # very long fingers, reaching down over my face
                c.set_line_width(w * .008); c.move_to(w * .3, h * .46); c.curve_to(w * (.28 + .015 * j), h * .5, w * (.25 + .012 * j), h * .52, w * (.22 + .018 * j), h * .5 + h * .012 * j); c.stroke()
            c.set_line_width(w * .012); c.set_source_rgb(*col((120, 90, 60))); c.move_to(w * .8, h * .46); c.line_to(w * .9, h * .3); c.stroke()      # the paintbrush
            dot(c, w * .9, h * .3, w * .012, RED)
            c.set_line_cap(cairo.LINE_CAP_BUTT)
            eyes(c, w * .58, h * .1, w * .022)

PIC_CACHE = {}
def pic(kind, pw=600, ph=500):
    """A tiny oil painting: drawn, softened, given brush texture and a warm varnish. Returns a cairo surface."""
    key = (kind, pw, ph)
    if key in PIC_CACHE: return PIC_CACHE[key]
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, pw, ph); q = cairo.Context(s); pic_draw(q, kind, pw, ph); s.flush()
    a = np.ndarray((ph, pw, 4), np.uint8, s.get_data()).copy()
    a = cv2.GaussianBlur(a, (0, 0), 1.6)
    rng = np.random.default_rng(len(kind))
    n = cv2.GaussianBlur(rng.normal(0, 1, (ph, pw)).astype(np.float32), (0, 0), 1.2)
    n = cv2.resize(cv2.resize(n, (pw // 3, ph)), (pw, ph))
    out = a.astype(np.float32); out[:, :, :3] += n[:, :, None] * 9
    out[:, :, 2] *= 1.06; out[:, :, 0] *= .94                                          # warm varnish
    yy_, xx_ = np.mgrid[0:ph, 0:pw].astype(np.float32); r2 = ((xx_ - pw / 2) / (pw / 2)) ** 2 + ((yy_ - ph / 2) / (ph / 2)) ** 2
    out[:, :, :3] *= np.clip(1.08 - .3 * r2, 0, 1)[:, :, None]
    out[:, :, 3] = 255
    im = cairo.ImageSurface.create_for_data(bytearray(np.clip(out, 0, 255).astype(np.uint8).tobytes()), cairo.FORMAT_ARGB32, pw, ph)
    PIC_CACHE[key] = im; return im

def framed(c, kind, cx, cy, w, h, door=0.0):
    """A painting seen close, inside its card door frame. door = how far the card flap is still open (0 = fully open)."""
    rrect(c, cx - w / 2 - 34, cy - h / 2 - 34, w + 68, h + 68, 10); c.set_source_rgb(*col(CARD)); c.fill()
    c.rectangle(cx - w / 2 - 8, cy - h / 2 - 8, w + 16, h + 16); c.set_source_rgb(*col((8, 10, 12))); c.fill()
    im = pic(kind); c.save(); c.translate(cx - w / 2, cy - h / 2); c.scale(w / 600, h / 500); c.set_source_surface(im, 0, 0); c.paint(); c.restore()
    if door > 0:
        fw = w * door; poly(c, [(cx - w / 2 - 8, cy - h / 2 - 8), (cx - w / 2 - 8 + fw, cy - h / 2 - 8 - 20 * door), (cx - w / 2 - 8 + fw, cy + h / 2 + 8 + 20 * door), (cx - w / 2 - 8, cy + h / 2 + 8)], (58, 76, 80))

# ---------- the calendar ----------
DOOR_PIC = {1: "street", 2: "gate", 3: "path", 4: "path", 5: "step", 6: "step", 7: "letterbox", 8: "letterbox", 9: "hall", 10: "hall",
            11: "hall", 12: "stairs", 13: "stairs", 14: "stairs", 15: "stairs", 16: "landing", 17: "landing", 18: "landing", 19: "door19", 24: "bed"}
def calendar(c, cx, cy, w, opened=(), taped=(), glowing=(), tear=None, t=0.0, L=1.0):
    h = w * 1.36; x0, y0 = cx - w / 2, cy - h / 2
    c.rectangle(x0 + 16, y0 + 20, w, h); c.set_source_rgba(0, 0, 0, .5); c.fill()
    c.rectangle(x0, y0, w, h); vgrad(c, y0, y0 + h, (22 * L, 34 * L, 40 * L), (44 * L, 60 * L, 64 * L), x0, x0 + w) if False else None
    c.rectangle(x0, y0, w, h); c.set_source_rgb(*col(CARD, L)); c.fill()
    for k in range(40): dot(c, x0 + (k * 131) % w, y0 + (k * 71) % (h * .5), 2 + k % 3, (220, 226, 210), .35 * L)
    poly(c, [(x0, y0 + h * .86)] + [(x0 + w * k / 10, y0 + h * (.8 - .05 * ((k * 7) % 3))) for k in range(11)] + [(x0 + w, y0 + h)], (20, 30, 34))
    c.select_font_face("Anton"); c.set_font_size(w * .11); xb, yb, tw, th, xa, ya = c.text_extents("ADVENT")
    c.move_to(cx - tw / 2 - xb, y0 + h * .12); c.set_source_rgba(*col(GOLD, L), .85); c.show_text("ADVENT")
    c.rectangle(x0 + 10, y0 + 10, w - 20, h - 20); c.set_source_rgba(*col(GOLD, L), .5); c.set_line_width(4); c.stroke()
    dw = w * .19; dh = dw * .86; gx = (w - 4 * dw) / 5; gy = h * .16
    for i, n in enumerate(NUMS):
        r, k = divmod(i, 4); dx = x0 + gx + k * (dw + gx); dy = y0 + gy + r * (dh + gx * .9)
        isopen = n in opened
        tp = None
        if tear and tear[0] == n: tp = tear[1]
        if isopen or (tp is not None and tp > 0):
            c.rectangle(dx, dy, dw, dh); c.set_source_rgb(*col((6, 8, 9))); c.fill()
            if n in DOOR_PIC:
                im = pic(DOOR_PIC[n]); c.save(); c.translate(dx + 3, dy + 3); c.scale((dw - 6) / 600, (dh - 6) / 500); c.set_source_surface(im, 0, 0); c.paint_with_alpha(L); c.restore()
            o = 1.0 if isopen else tp
            fw = dw * (1 - o) + dw * .28 * o                                             # flap swings open to the left
            poly(c, [(dx, dy), (dx - fw * .0 - dw * .28 * o, dy - 6 * o), (dx - dw * .28 * o, dy + dh + 6 * o), (dx, dy + dh)], (70 * L, 88 * L, 90 * L)) if o > .02 else None
            if o < .98:
                cw_ = dw * (1 - o); c.rectangle(dx, dy, cw_, dh); c.set_source_rgb(*col((52, 72, 76), L)); c.fill()
        else:
            c.rectangle(dx, dy, dw, dh); c.set_source_rgb(*col((50, 70, 74), L)); c.fill()
            c.set_source_rgba(0, 0, 0, .35); c.set_line_width(3); c.set_dash([8, 6]); c.rectangle(dx + 3, dy + 3, dw - 6, dh - 6); c.stroke(); c.set_dash([])
            text_center(c, str(n), dx + dw / 2, dy + dh * .66, dh * .44, (232 * L, 222 * L, 190 * L) if n != 24 else (220 * L, 60 * L, 64 * L))
        if n in glowing:
            g = .5 + .5 * math.sin(t * 3 + n)
            c.rectangle(dx - 4, dy - 4, dw + 8, dh + 8); c.set_source_rgba(*col((120, 230, 200)), .35 + .4 * g); c.set_line_width(5); c.stroke()
        if n in taped:
            c.save(); c.translate(dx + dw / 2, dy + dh / 2); c.rotate(-.18 + .05 * (n % 3))
            c.rectangle(-dw * .62, -dh * .17, dw * 1.24, dh * .34); c.set_source_rgba(*col(TAPE), .82); c.fill(); c.restore()
    return x0, y0, w, h

def door_xy(cx, cy, w, n):
    h = w * 1.36; x0, y0 = cx - w / 2, cy - h / 2; dw = w * .19; dh = dw * .86; gx = (w - 4 * dw) / 5; gy = h * .16
    r, k = divmod(NUMS.index(n), 4); return x0 + gx + k * (dw + gx) + dw / 2, y0 + gy + r * (dh + gx * .9) + dh / 2

def shelf_wall(c, day=False):
    if day: vgrad(c, 0, H, (92, 102, 104), (54, 62, 64))
    else: vgrad(c, 0, H, (22, 26, 28), (10, 12, 14))
    for k in range(14): c.rectangle(k * 80, 0, 3, H); c.set_source_rgba(0, 0, 0, .12); c.fill()
    c.rectangle(80, 1260, 920, 44); shaded(c, (74, 60, 46) if day else (40, 32, 26), 80, 1000, .9, edge=False)
    c.rectangle(80, 1304, 920, 18); c.set_source_rgba(0, 0, 0, .4); c.fill()

UP_TO = lambda n: set(range(1, n + 1))

# ---------- scenes ----------
def title(c): ad_title(c, "THE ADVENT CALENDAR")

def s01(c):
    vgrad(c, 0, H, (6, 8, 10), (14, 16, 18))
    poly(c, [(0, 300), (540, 40), (W, 300), (W, 360), (540, 100), (0, 360)], (24, 22, 20))          # roof beams
    for k in range(6): c.rectangle(80 + k * 170, 160 + abs(k - 2.5) * 70, 20, 1400); c.set_source_rgb(*col((18, 16, 14))); c.fill()
    for (x, y, w, h) in ((40, 1200, 300, 260), (300, 1300, 260, 200), (780, 1150, 260, 320), (680, 1380, 200, 140)):
        c.rectangle(x, y, w, h); shaded(c, (60, 50, 38), x, x + w, .5); c.rectangle(x, y + h * .4, w, 14); c.set_source_rgba(0, 0, 0, .3); c.fill()
    c.rectangle(0, 1460, W, 460); c.set_source_rgb(*col((16, 14, 12))); c.fill()
def s01d(c, t, T):
    bx = 540 + 80 * math.sin(t * .8)
    c.move_to(540, H + 100); c.line_to(bx - 330, 300); c.line_to(bx + 330, 300); c.close_path()
    g = cairo.LinearGradient(0, H, 0, 300); g.add_color_stop_rgba(0, 1, .9, .7, .35); g.add_color_stop_rgba(1, 1, .9, .7, .04); c.set_source(g); c.fill()
    calendar(c, 540, 760, 520, L=.55 + .45 * cl(1 - abs(bx - 540) / 200))
    glow(c, bx, 760, 360, .25)
    for k in range(30): dot(c, (k * 157 + t * 9 * (k % 3)) % W, (k * 89 + t * 14) % 1400 + 200, 2, (230, 220, 190), .3)

def s02(c): shelf_wall(c)
def s02d(c, t, T):
    o = ease(cl((t - .8) / 1.2))
    calendar(c, 540, 760, 620, tear=(1, o), t=t)
    if o > .5:
        x, y = door_xy(540, 760, 620, 1); glow(c, x, y, 160, .3 * o)
    c.set_source_rgb(*col((14, 16, 18))); c.set_line_width(70); c.set_line_cap(cairo.LINE_CAP_ROUND)
    x, y = door_xy(540, 760, 620, 1); c.move_to(x + 420, y + 600); c.line_to(x + 60 + 40 * (1 - o), y + 30); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)

def s03(c):
    vgrad(c, 0, H, (8, 10, 12), (14, 16, 18)); framed(c, "street", 540, 720, 900, 750)
    text_center(c, "1", 980, 300, 70, CREAM)
def s03d(c, t, T): glow(c, 540 + 900 * (.5 + .17 - .5), 720 + 750 * (.7 - .5) - 220, 200, .15 + .1 * math.sin(t * 2))

def s04(c): shelf_wall(c, day=True)
def s04d(c, t, T):
    calendar(c, 540, 760, 620, opened={1, 2}, t=t, L=1.0)
    a = ease(cl((t - 1.6) / .5)); x, y = door_xy(540, 760, 620, 2)
    if a: c.new_path(); c.arc(x, y, 120 * a, 0, 2 * math.pi); c.set_source_rgba(*col(RED), .8 * a); c.set_line_width(8); c.stroke()

def frame_scene(kind, num):
    def bg(c):
        vgrad(c, 0, H, (8, 10, 12), (14, 16, 18)); framed(c, kind, 540, 720, 900, 750); text_center(c, str(num), 980, 300, 70, CREAM)
    return bg
def opening(c, t, T, d=.9):
    """the card flap still swinging shut-to-open at the start of a painting scene"""
    o = cl(1 - t / d)
    if o > 0: poly(c, [(82, 337), (82 + 900 * o, 337 - 20 * o), (82 + 900 * o, 1103 + 20 * o), (82, 1103)], (50, 70, 74))

def s05d(c, t, T): opening(c, t, T)
def s06(c): vgrad(c, 0, H, (8, 10, 12), (14, 16, 18))
def s06d(c, t, T):
    seq = (("path", 3), ("step", 5), ("letterbox", 7)); j = min(2, int(t / (T / 3))); kind, n = seq[j]
    framed(c, kind, 540, 720, 900, 750); text_center(c, str(n), 980, 300, 70, CREAM)
    opening(c, t - j * T / 3, T, .5)
def s07d(c, t, T): opening(c, t, T)

def bin_scene(c):
    vgrad(c, 0, H, (16, 20, 22), (8, 10, 12))
    c.rectangle(0, 1400, W, 520); c.set_source_rgb(*col((26, 28, 28))); c.fill()
def s08(c): bin_scene(c)
def s08d(c, t, T):
    if t < T * .5:
        rrect(c, 300, 820, 480, 640, 30); shaded(c, (60, 70, 72), 300, 780, .7)
        c.save(); c.translate(540, 760); c.rotate(-.25 + .4 * ease(cl(t / .6))); calendar(c, 0, 0, 380, opened=UP_TO(10), L=.7); c.restore()
        rrect(c, 300, 820, 480, 640, 30); c.set_source_rgba(*col((60, 70, 72)), .0); c.fill()
        c.rectangle(300, 820, 480, 80); c.set_source_rgb(*col((70, 82, 84))); c.fill()
        rrect(c, 290, 880, 500, 600, 30); shaded(c, (56, 66, 68), 290, 790, .75)
        for k in range(6): c.rectangle(330 + k * 75, 920, 14, 520); c.set_source_rgba(0, 0, 0, .25); c.fill()
    else:
        shelf_wall(c, day=True); calendar(c, 540, 760, 620, opened=UP_TO(11), t=t)
        a = cl((t - T * .5) / .3); c.rectangle(0, 0, W, H); c.set_source_rgba(1, 1, 1, .5 * (1 - a)); c.fill()
def s09(c): vgrad(c, 0, H, (8, 10, 12), (14, 16, 18))
def s09d(c, t, T):
    seq = (("stairs", 12), ("landing", 16)); j = min(1, int(t / (T / 2))); kind, n = seq[j]
    framed(c, kind, 540, 720, 900, 750); text_center(c, str(n), 980, 300, 70, CREAM); opening(c, t - j * T / 2, T, .5)

def lounge2(c):
    vgrad(c, 0, H, (16, 18, 18), (8, 9, 10))
    c.rectangle(0, 1250, W, 670); c.set_source_rgb(*col((18, 18, 18))); c.fill()
    c.rectangle(560, 600, 420, 30); c.set_source_rgb(*col((40, 32, 26))); c.fill()                 # shelf
    rrect(c, 60, 1000, 600, 220, 40); shaded(c, (40, 42, 44), 60, 660, .7); rrect(c, 30, 1140, 660, 220, 40); shaded(c, (48, 50, 52), 30, 690, .75)
    c.rectangle(110, 980, 14, 160); c.set_source_rgb(*col((30, 30, 28))); c.fill()
def s10(c): lounge2(c)
def s10d(c, t, T):
    calendar(c, 770, 430, 250, opened=UP_TO(18), t=t)
    glow(c, 117, 940, 300, .45); poly(c, [(70, 980), (164, 980), (140, 900), (94, 900)], (230, 200, 140))
    k = (8, 10, 11); oval(c, 330, 1030, 120, 160, k); oval(c, 330, 810, 74, 86, k)
    m = int(t / T * 59); hh = 2 if t < T * .75 else 3; mm = m if hh == 2 else 0
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(54)
    rrect(c, 820, 900, 210, 90, 12); c.set_source_rgb(*col((6, 8, 8))); c.fill(); c.set_source_rgb(*col((220, 60, 60))); c.move_to(845, 966); c.show_text(f"{hh}:{min(mm, 59):02d}" if hh == 2 else "3:00")
    b = cl((t - (T - .9)) / .12) * cl((T - .3 - t) / .12)
    if b: c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .97 * b); c.fill()
def s11(c): frame_scene("door19", 19)(c)
def s11d(c, t, T): opening(c, t, T, .7)

def s12(c): shelf_wall(c, day=True)
def s12d(c, t, T):
    calendar(c, 540, 740, 640, opened=UP_TO(19), glowing={20, 21, 22, 23, 24}, t=t)
def s13(c): shelf_wall(c)
def s13d(c, t, T):
    taped = set(n for j, n in enumerate((20, 21, 22, 23, 24)) if t > .3 + j * .45)
    calendar(c, 540, 740, 640, opened=UP_TO(19), taped=taped, t=t, L=.8)
    lamp_l = 1; glow(c, 900, 200, 500, .2)
    j = min(4, int((t - .3) / .45)); n = (20, 21, 22, 23, 24)[max(0, j)]; x, y = door_xy(540, 740, 640, n)
    c.set_source_rgb(*col((14, 16, 18))); c.set_line_width(70); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(x + 500, y + 700); c.line_to(x + 90, y + 20); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)

def s14(c): vgrad(c, 0, H, (6, 8, 9), (12, 14, 15))
def s14d(c, t, T):
    o = ease(cl((t - 1.6) / 2.2)) * .9
    calendar(c, 540, 700, 640, opened=UP_TO(19), taped={20, 21, 22, 23}, tear=(24, o), t=t, L=.55)
    x, y = door_xy(540, 700, 640, 24)
    if t > 1.6:
        c.save(); c.translate(x, y); c.rotate(-.18 + .5 * o); c.rectangle(-60 - 40 * o, -20, 130, 36); c.set_source_rgba(*col(TAPE), .7); c.fill(); c.restore()
        glow(c, x, y, 140, .4 * o, (120, 230, 200))
    oval(c, 180, 1500, 260, 420, (4, 5, 6)); oval(c, 180, 1000, 150, 170, (4, 5, 6))              # me, from behind, frozen
def s15(c): frame_scene("bed", 24)(c)
def s15d(c, t, T): opening(c, t, T, 1.0)
def s16(c): vgrad(c, 0, H, (6, 8, 9), (12, 14, 15))
def s16d(c, t, T):
    a = ease(cl((t - .4) / 2.0)); kind = "bed2"
    framed(c, "bed" if a < .02 else kind, 540, 720, 900, 750)
    if 0 < a < 1:
        c.save(); c.rectangle(90, 345, 900, 750); c.clip(); im = pic("bed"); c.translate(90, 345); c.scale(1.5, 1.5); c.set_source_surface(im, 0, 0); c.paint_with_alpha(1 - a); c.restore()
    text_center(c, "24", 980, 300, 70, (220, 60, 64))
    e = ease(cl((t - (T - 2.2)) / .4))
    if e: eyes(c, 90 + 900 * .58, 345 + 750 * .1, 30, e * (0 if T - 1.3 < t < T - 1.22 else 1))

B = "n12_"
S = {
 B + "00": lambda: mk(title, None, z=(1.0, 1.04, 540, 800), fog=.15, bright=1.1),
 B + "01": lambda: mk(s01, s01d, z=(1.0, 1.08, 540, 800), key="01", fog=.3),
 B + "02": lambda: mk(s02, s02d, z=(1.0, 1.10, 420, 640), key="02", fog=.15),
 B + "03": lambda: mk(s03, s03d, z=(1.0, 1.08, 540, 720), key="03", fog=.1),
 B + "04": lambda: mk(s04, s04d, z=(1.0, 1.06, 540, 760), key="04", fog=.1, bright=1.0),
 B + "05": lambda: mk(frame_scene("gate", 2), s05d, z=(1.0, 1.08, 540, 720), key="05", fog=.1),
 B + "06": lambda: mk(s06, s06d, z=(1.0, 1.06, 540, 720), key="06", fog=.1),
 B + "07": lambda: mk(frame_scene("hall", 10), s07d, z=(1.0, 1.10, 400, 720), key="07", fog=.1),
 B + "08": lambda: mk(s08, s08d, z=(1.0, 1.05, 540, 800), key="08", fog=.15),
 B + "09": lambda: mk(s09, s09d, z=(1.0, 1.06, 540, 720), key="09", fog=.1),
 B + "10": lambda: mk(s10, s10d, z=(1.0, 1.08, 600, 800), key="10", fog=.15),
 B + "11": lambda: mk(s11, s11d, z=(1.0, 1.12, 620, 720), key="11", fog=.1),
 B + "12": lambda: mk(s12, s12d, z=(1.0, 1.10, 540, 900), key="12", fog=.1, bright=1.0),
 B + "13": lambda: mk(s13, s13d, z=(1.0, 1.06, 540, 900), key="13", fog=.15),
 B + "14": lambda: mk(s14, s14d, z=(1.0, 1.14, 600, 1000), key="14", fog=.15),
 B + "15": lambda: mk(s15, s15d, z=(1.0, 1.10, 400, 760), key="15", fog=.1),
 B + "16": lambda: mk(s16, s16d, z=(1.0, 1.12, 610, 600), key="16", fog=.15, fin=.3),
 B + "99": lambda: mk(ad_end, None, z=(1.0, 1.02, 540, 960), fog=.15),
}
SOUND = {"rain_default": 0.0, "waves_default": .1, "drone": 0.95,
         "rain": {}, "waves": {B + "01": .2},
         "hits": [(B + "00", .2, 40, .5, 2, "thud"), (B + "02", .9, 1500, .05, 30, "bell"), (B + "04", 1.6, 35, .4, 1.5, "thud"),
                  (B + "07", .2, 33, .5, 1.4, "thud"), (B + "08", DUR[B + "08"] * .5, 34, .5, 1.4, "thud"),
                  (B + "10", DUR[B + "10"] - .9, 32, .7, 1.2, "thud"), (B + "11", .2, 33, .5, 1.4, "thud"),
                  (B + "14", 1.6, 150, .06, 7, "boing"), (B + "15", .2, 32, .7, 1.2, "thud"),
                  (B + "16", .5, 1500, .06, 30, "bell"), (B + "16", DUR[B + "16"] - 2.2, 32, .9, 1.1, "thud"), (B + "99", .1, 40, .4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=[f"n12_{a}" for a in sys.argv[2:]] or None, name="sheet_n12", at=(0.35, 0.93))
    else: render_episode(EPN, S, DUR, "After Dark - The Advent Calendar.mp4", SOUND)
