import sys, json; sys.path.insert(0, "/home/claude/ep")
from style2 import *
import ep_s24 as E4
from ep_s24 import glow, dark, AMBER
from ep_s23 import harbour_bg, dock, fog_band
from ep_s25 import delia, counter, serif, stamp, old_phone, handset, st, fl, fp, GOLD, TWO
from ep_s21 import page, caravan, sea_night

EPN = "s28"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = {
 "01": "For two days, Nova looked for Dex anyway.",
 "02": "The marina. The causeway. The caravan. Nothing.",
 "03": "On the third night, the garage phone rang. 2:14.",
 "04": "“I sent the warning,” said a woman. “I wanted you out of that shop.”",
 "05": "Delia Kane.",
 "06": "“Where's Dex?” said Nova. “He's safe,” said Delia. “He's with me.”",
 "07": "Pier Four. The old net loft. One bare bulb.",
 "08": "On the table lay a book. Black leather. Worn soft.",
 "09": "“There was never one Black Book,” said Delia. “Vance kept one. I kept the other.”",
 "10": "Twenty years of names. And one page, torn out.",
 "11": "Payroll. Q4. The page Nova had kept.",
 "12": "On a chair in the back, Dex's jacket. Still warm.",
 "13": "“Where is he?” said Nova.",
 "14": "“You still have something of mine,” said Delia.",
 "15": "“Bring me that page. Then you'll get him back.”",
}
PAD = {"02": .7, "03": .7, "04": .6, "05": 1.0, "06": .6, "08": .7, "09": .7, "10": .8, "11": .8, "12": .9, "13": .7, "14": .9, "15": 2.8}
DUR = {f"{EPN}_00": 3.0}
for k in sorted(CAPT): DUR[f"{EPN}_{k}"] = VO[f"{EPN}_{k}"] + PAD.get(k, 0.45)
DUR[f"{EPN}_99"] = 4.0
E4.CAPT = CAPT; mk = E4.mk
BULB = (255, 226, 160)
WOOD = (70, 44, 50)

# ---------- props ----------
def anton(c, s, x, y, size, rgb, a=1.0):
    c.select_font_face("Anton"); c.set_font_size(size); xb, yb, tw, th, xa, ya = c.text_extents(s)
    c.move_to(x - tw / 2 - xb, y); c.set_source_rgba(*col(rgb), a); c.show_text(s)

def bulb_room(c, x=540, top=0, y=330, floor=1500):
    vgrad(c, 0, H, (22, 14, 30), (8, 5, 12))
    for k in range(9):  # plank walls
        c.rectangle(k * 124, 0, 6, floor); fl(c, (12, 8, 16), .8)
    c.move_to(x - 20, y); c.line_to(x + 20, y); c.line_to(x + 520, floor); c.line_to(x - 520, floor); c.close_path()
    g = cairo.LinearGradient(0, y, 0, floor); g.add_color_stop_rgba(0, 1, .88, .6, .32); g.add_color_stop_rgba(1, 1, .88, .6, .02); c.set_source(g); c.fill()
    c.move_to(x, top); c.line_to(x, y - 26); st(c, (10, 8, 12), 4)
    glow(c, x, y, 260, BULB, .5)
    c.new_path(); c.arc(x, y, 26, 0, TWO); fl(c, (255, 246, 214))
    c.rectangle(0, floor, W, H - floor); fl(c, (30, 20, 28)); c.rectangle(0, floor, W, 6); fl(c, BULB, .25)

def table(c, y, x0=120, x1=960):
    c.rectangle(x0, y, x1 - x0, 34); fp(c, WOOD); st(c, (130, 90, 80), 3)
    for x in (x0 + 40, x1 - 70): c.rectangle(x, y + 34, 30, 420); fl(c, (46, 28, 34))

def black_book(c, x, y, w, label=None, glow_a=0.0, rot=0.0, gold=GOLD):
    h = w * 1.3
    c.save(); c.translate(x, y); c.rotate(rot)
    if glow_a > 0: glow(c, 0, 0, w * 1.1, gold, .35 * glow_a)
    rrect(c, -w / 2 + 10, -h / 2 + 14, w, h, w * .05); fl(c, (0, 0, 0), .5)
    rrect(c, -w / 2, -h / 2, w, h, w * .05); fp(c, (16, 12, 18)); st(c, (90, 70, 80), 4)
    c.rectangle(-w / 2 + w * .03, -h / 2 + h * .03, w * .94, h * .94); c.set_dash([10, 8]); st(c, (110, 90, 80), 2, .7); c.set_dash([])
    c.rectangle(-w / 2, -h / 2, w * .09, h); fl(c, (30, 22, 30))
    if label:
        rrect(c, -w * .3, -h * .1, w * .6, h * .16, 8); fp(c, (232, 214, 170), .95); st(c, gold, 3)
        c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(w * .11)
        xb, yb, tw, th, xa, ya = c.text_extents(label); c.move_to(-tw / 2 - xb, h * .02); c.set_source_rgb(.2, .14, .12); c.show_text(label)
    c.restore()

def open_book(c, x, y, w, torn=1.0, t=0.0, names=True):
    """Open black book seen from above; right page torn out to a jagged stub (torn 0..1 shows it)."""
    pw, ph = w / 2, w * .66
    rrect(c, x - w / 2 - 24, y - ph / 2 - 24, w + 48, ph + 48, 18); fp(c, (16, 12, 18)); st(c, (90, 70, 80), 4)
    c.rectangle(x - pw, y - ph / 2, pw, ph); fl(c, (232, 214, 170))
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(pw * .07)
    r = np.random.default_rng(4)
    for k in range(9):
        yy = y - ph / 2 + 70 + k * (ph - 100) / 9
        c.move_to(x - pw + 30, yy + 8); c.line_to(x - 30, yy + 8); st(c, (120, 140, 190), 2, .35)
        if names:
            c.rectangle(x - pw + 34, yy - 20, pw * (.35 + .25 * r.random()), 18); fl(c, (60, 44, 40), .35)
            c.move_to(x - 120, yy); c.set_source_rgba(.25, .18, .16, .7); c.show_text(f"{int(5 + 45 * r.random())}k")
    c.move_to(x, y - ph / 2); c.line_to(x, y + ph / 2); st(c, (60, 40, 40), 4)
    # right side: the stub that is left
    if torn < 1:
        c.rectangle(x, y - ph / 2, pw, ph); fl(c, (232, 214, 170), 1 - torn)
    c.move_to(x, y - ph / 2)
    for k in range(17): c.line_to(x + 26 + (k % 2) * 22, y - ph / 2 + k * ph / 16)
    c.line_to(x, y + ph / 2); c.close_path(); fl(c, (232, 214, 170))
    if torn > .5:
        anton(c, "Q4", x + pw * .55, y + 30, 110, (255, 255, 255), .12 * torn)

def jacket_chair(c, x, y, s, t=0.0, warm=1.0):
    # chair
    c.rectangle(x - .45 * s, y - 1.5 * s, .1 * s, 1.5 * s); fl(c, WOOD)
    c.rectangle(x + .35 * s, y - 1.5 * s, .1 * s, 1.5 * s); fl(c, WOOD)
    c.rectangle(x - .45 * s, y - 1.5 * s, .9 * s, .14 * s); fl(c, (90, 60, 62))
    c.rectangle(x - .5 * s, y - .72 * s, 1.0 * s, .12 * s); fl(c, (90, 60, 62))
    for xx in (-.46, .4): c.rectangle(x + xx * s, y - .6 * s, .08 * s, .6 * s); fl(c, (46, 28, 34))
    # jacket draped over the back
    c.move_to(x - .55 * s, y - 1.42 * s); c.curve_to(x - .3 * s, y - 1.6 * s, x + .3 * s, y - 1.6 * s, x + .55 * s, y - 1.42 * s)
    c.line_to(x + .62 * s, y - .62 * s); c.line_to(x + .2 * s, y - .58 * s); c.line_to(x, y - 1.2 * s); c.line_to(x - .2 * s, y - .58 * s); c.line_to(x - .62 * s, y - .62 * s); c.close_path()
    fp(c, (36, 22, 58)); st(c, TEAL, max(3, s * .012))
    # sleeves hanging down both sides, lapels and buttons
    for sg in (-1, 1):
        c.move_to(x + sg * .55 * s, y - 1.42 * s); c.curve_to(x + sg * .72 * s, y - 1.3 * s, x + sg * .74 * s, y - .9 * s, x + sg * .72 * s, y - .35 * s)
        c.line_to(x + sg * .58 * s, y - .35 * s); c.line_to(x + sg * .56 * s, y - 1.2 * s); c.close_path(); fp(c, (30, 18, 50)); st(c, TEAL, max(3, s * .012))
        c.rectangle(x + sg * .72 * s - (.14 * s if sg > 0 else 0), y - .4 * s, .14 * s, .05 * s); fl(c, TEAL, .6)
        c.move_to(x + sg * .02 * s, y - 1.2 * s); c.line_to(x + sg * .24 * s, y - 1.5 * s); st(c, (255, 255, 255), max(2, s * .01), .8)
    for k in range(2): c.new_path(); c.arc(x - .06 * s, y - .95 * s + k * .18 * s, .025 * s, 0, TWO); fl(c, GOLD)
    # pink tie hanging from the pocket: Dex's colour
    c.move_to(x + .08 * s, y - 1.05 * s); c.line_to(x + .16 * s, y - .5 * s); c.line_to(x + .1 * s, y - .38 * s); c.line_to(x + .03 * s, y - .5 * s); c.close_path(); fl(c, PINK)
    # warmth: rising shimmer
    for k in range(4):
        q = (t * .5 + k / 4) % 1; xx = x - .3 * s + k * .2 * s
        c.move_to(xx, y - 1.6 * s - q * .7 * s)
        c.curve_to(xx + 20, y - 1.7 * s - q * .7 * s, xx - 20, y - 1.8 * s - q * .7 * s, xx, y - 1.9 * s - q * .7 * s)
        st(c, (255, 190, 140), 4, .5 * warm * (1 - q) * min(1, q * 4))

def net_loft(c, x, base, s, lit=1.0):
    w, h = 620 * s, 520 * s; x0 = x - w / 2
    c.move_to(x0 - 30 * s, base - h); c.line_to(x, base - h - 220 * s); c.line_to(x0 + w + 30 * s, base - h); c.close_path(); fp(c, (24, 14, 34)); st(c, TEAL, 4, .7)
    c.rectangle(x0, base - h, w, h); fp(c, (40, 24, 52)); st(c, TEAL, 4, .7)
    for k in range(1, 10): c.move_to(x0 + k * w / 10, base - h); c.line_to(x0 + k * w / 10, base); st(c, (20, 12, 28), 3)
    # one lit window
    wx, wy = x - 90 * s, base - h + 120 * s
    if lit > 0: glow(c, wx + 90 * s, wy + 80 * s, 260 * s, BULB, .4 * lit)
    c.rectangle(wx, wy, 180 * s, 160 * s); fp(c, BULB if lit > .5 else (14, 8, 18)); st(c, (20, 12, 28), 6)
    c.move_to(wx + 90 * s, wy); c.line_to(wx + 90 * s, wy + 160 * s); c.move_to(wx, wy + 80 * s); c.line_to(wx + 180 * s, wy + 80 * s); st(c, (20, 12, 28), 5)
    # nets hanging on the wall
    for nx in (x0 + 40 * s, x0 + w - 160 * s):
        for k in range(7): c.move_to(nx + k * 20 * s, base - h + 40 * s); c.line_to(nx + k * 20 * s + 30 * s, base - 120 * s); st(c, (120, 110, 130), 2, .6)
        for k in range(6): c.move_to(nx, base - h + 70 * s + k * 50 * s); c.line_to(nx + 150 * s, base - h + 80 * s + k * 50 * s); st(c, (120, 110, 130), 2, .5)
    # sign
    rrect(c, x - 130 * s, base - h - 80 * s, 260 * s, 70 * s, 8); fp(c, (16, 8, 28)); st(c, PINK, 4)
    anton(c, "PIER 4", x, base - h - 26 * s, 52 * s, (255, 200, 225))

def mini(c, i, x0, y0, w, h, t):
    """One of the three search panels, drawn into a clip box."""
    c.save(); c.rectangle(x0, y0, w, h); c.clip(); c.translate(x0, y0); c.scale(w / W, h / H)
    if i == 0: harbour_bg(c, 1100); dock(c, 1400)
    elif i == 1: road(c)
    else: sea_night(c); caravan(c, 540, 1700, 330, lit=False)
    c.restore()
    c.rectangle(x0, y0, w, h); st(c, TEAL, 5)

# ---------- scenes ----------
def s01(c): road(c)
def s01d(c, t, T):
    p = ease(t / T); car_back(c, 540, 1700 - 300 * p, 620 - 220 * p)
    phone(c, 860, 520, 300, "11:48", "Saturday", [("DEX", "Call failed"), ("DEX", "Call failed")], rot=.08, glow=PINK)
def s02(c): vgrad(c, 0, H, (16, 8, 28), (6, 3, 12))
PANELS = [(60, 90, "THE MARINA"), (60, 640, "THE CAUSEWAY"), (60, 1190, "THE CARAVAN")]
def s02d(c, t, T):
    for i, (x0, y0, lab) in enumerate(PANELS):
        a = ease((t - i * 1.0) / .3)
        if a <= 0: continue
        c.push_group(); mini(c, i, x0, y0, 960, 520, t)
        c.rectangle(x0, y0 + 400, 360, 90); fl(c, (10, 6, 18), .8); anton(c, lab, x0 + 180, y0 + 466, 54, (255, 214, 232))
        c.pop_group_to_source(); c.paint_with_alpha(a)
    stamp(c, "NOTHING", 540, 1040, 130, (t - 3.1) / .2, rot=-.1, rgb=(230, 40, 60))
def s03(c):
    lamp_room(c, 540); c.rectangle(0, 1500, W, H); fl(c, (30, 20, 40)); c.rectangle(0, 1500, W, 10); fl(c, AMBER, .5)
def s03d(c, t, T):
    old_phone(c, 540, 1480, 330, ring=1.0, t=t)
    for k in range(3):
        q = (t * 1.3 + k / 3) % 1; c.new_path(); c.arc(540, 1200, 200 + 300 * q, -2.4, -.7); st(c, (255, 220, 200), 6, .6 * (1 - q))
    rrect(c, 300, 420, 480, 220, 30); fp(c, (8, 6, 12)); st(c, (240, 40, 60), 5)
    anton(c, "2:14", 540, 600, 170, (255, 60, 80), .6 + .4 * (math.sin(t * 6) > 0))
def s04(c): lamp_room(c, 540)
def s04d(c, t, T):
    silhouette(c, 540, H + 60, 700, "nova", rim=PINK)
    c.save(); c.translate(250, 1080); c.rotate(-1.1); handset(c, 260); c.restore()
    for k in range(5):  # her voice in gold, coming out of the receiver
        q = (t * .9 + k / 5) % 1; c.new_path(); c.arc(170, 980, 60 + 260 * q, -2.6, -1.4); st(c, GOLD, 6, .8 * (1 - q))
def s05(c): vgrad(c, 0, H, (30, 14, 46), (6, 4, 14)); glow(c, 540, 900, 760, GOLD, .18)
def s05d(c, t, T):
    a = ease(t / .9)
    delia(c, 540, 1560, 470, a=a, eyes=ease((t - .7) / .3))
    c.rectangle(0, 1560, W, H); fl(c, (12, 6, 20))
    serif(c, "Delia Kane", 300, 400, 100, GOLD, a=ease((t - .3) / .6), bold=True)
def s06(c): vgrad(c, 0, H, (26, 12, 40), (6, 4, 14)); c.rectangle(538, 0, 4, H); fl(c, (90, 60, 120), .5)
def s06d(c, t, T):
    silhouette(c, 270, 1500, 300, "nova", rim=PINK)
    delia(c, 810, 1500, 300, eyes=.9 if t > 2.4 else 0)
    c.rectangle(0, 1500, W, H); fl(c, (12, 6, 20))
    if t < 2.2: anton(c, "?", 270, 640, 200, PINK, ease(t / .3))
    else: anton(c, "SAFE", 810, 640, 120, GOLD, ease((t - 2.2) / .3))
def s07(c):
    harbour_bg(c, 1150); dock(c, 1560)
def s07d(c, t, T):
    net_loft(c, 540, 1560, 1.15, lit=1.0 if math.sin(t * 23) > -.9 else .4)
    fog_band(c, t, 1500, .3)
    silhouette(c, 900, 1840, 150, "nova", rim=PINK)
def s08(c): bulb_room(c); table(c, 1420)
def s08d(c, t, T):
    p = ease(t / T)
    black_book(c, 540, 1180 + 20 * (1 - p), 420, glow_a=.5 + .3 * p)
def s09(c): bulb_room(c); table(c, 1420)
def s09d(c, t, T):
    p = ease((t - 2.6) / .8)
    black_book(c, 540 - 240 * p, 1180, 380, label="VANCE" if p > .5 else None, rot=-.05 * p)
    if p > 0:
        c.push_group(); black_book(c, 540 + 240 * p, 1180, 380, label="D.K.", glow_a=1.0, rot=.05 * p); c.pop_group_to_source(); c.paint_with_alpha(p)
    stamp(c, "TWO", 540, 650, 150, (t - 3.3) / .2, rot=-.08, rgb=(230, 40, 60))
def s10(c): vgrad(c, 0, H, (26, 16, 30), (8, 5, 12)); glow(c, 540, 900, 700, BULB, .2)
def s10d(c, t, T):
    open_book(c, 540, 900, 900, torn=ease((t - 1.6) / .5), t=t)
    if t > 2.2: stamp(c, "TORN OUT", 760, 1420, 70, (t - 2.2) / .2, rot=.08, rgb=(230, 40, 60))
def s11(c): vgrad(c, 0, H, (26, 16, 30), (8, 5, 12)); glow(c, 540, 900, 700, BULB, .2)
def s11d(c, t, T):
    open_book(c, 350, 760, 600, torn=1.0, t=t, names=True)
    p = ease(t / 1.4)
    page(c, 980 - 260 * p, 1180 - 180 * p, 420, circle=ease((t - 1.6) / .8))
def s12(c): bulb_room(c, x=640, floor=1560)
def s12d(c, t, T):
    jacket_chair(c, 600, 1580, 520, t=t)
def s13(c): lamp_room(c, 540)
def s13d(c, t, T):
    silhouette(c, 540, H + 120, 860, "nova", rim=PINK)
def s14(c): vgrad(c, 0, H, (34, 16, 50), (8, 4, 16)); glow(c, 540, 900, 760, GOLD, .2)
def s14d(c, t, T):
    delia(c, 540, H + 120, 800, eyes=ease((t - .4) / .4))
def s15(c): bulb_room(c, x=540, floor=1600)
def s15d(c, t, T):
    end = T - 1.0
    delia(c, 540, 1600, 380, eyes=.9)
    c.rectangle(0, 1600, W, H); fl(c, (24, 14, 24))
    # her hand held out, palm up, waiting
    p = ease(t / 1.0)
    hx, hy = 540 + 60, 1520 - 60 * p
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(700, 1600); c.line_to(hx + 100, hy + 40); st(c, (14, 9, 26), 70); c.set_line_cap(cairo.LINE_CAP_BUTT)
    c.save(); c.translate(hx, hy); c.scale(1, .45); c.new_path(); c.arc(0, 0, 90, 0, TWO); c.restore(); fp(c, (14, 9, 26)); st(c, GOLD, 4)
    a = ease((t - 1.4) / .8)
    if a > 0:
        c.push_group(); page(c, 540, 500, 250); c.pop_group_to_source(); c.paint_with_alpha(.85 * a)
    if t > end:
        k = min(1, (t - end) / .3); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .85 * k); c.fill()

def K(n): return f"{EPN}_{n}"
def sc(n, bg, d, cy, z, rain): return lambda: mk(bg, d, key=n, cy=cy, z=z, rain=rain)
C = 540
S = {
 K("00"): lambda: mk(lambda c: title_card(c, "PORT SOLACE", "SEASON 2 · EPISODE 8", "SECOND BOOK"), None, z=(1.0, 1.03, 540, 700), rain=0.3),
 K("01"): sc("01", s01, s01d, 1000, (1, 1.04, C, 1300), .6),
 K("02"): sc("02", s02, s02d, 1840, (1, 1.03, C, 960), .2),
 K("03"): sc("03", s03, s03d, 860, (1, 1.05, C, 1100), .2),
 K("04"): sc("04", s04, s04d, 420, (1, 1.05, C, 1200), .1),
 K("05"): sc("05", s05, s05d, 1740, (1, 1.05, C, 1000), 0),
 K("06"): sc("06", s06, s06d, 1760, (1, 1.03, C, 1100), 0),
 K("07"): sc("07", s07, s07d, 380, (1, 1.06, C, 1300), .6),
 K("08"): sc("08", s08, s08d, 1720, (1, 1.07, C, 1180), 0),
 K("09"): sc("09", s09, s09d, 1720, (1, 1.04, C, 1100), 0),
 K("10"): sc("10", s10, s10d, 1700, (1, 1.05, C, 900), 0),
 K("11"): sc("11", s11, s11d, 1700, (1, 1.04, C, 900), 0),
 K("12"): sc("12", s12, s12d, 380, (1, 1.06, 600, 1200), 0),
 K("13"): sc("13", s13, s13d, 420, (1, 1.05, C, 1100), .1),
 K("14"): sc("14", s14, s14d, 420, (1, 1.06, C, 1000), 0),
 K("15"): sc("15", s15, s15d, 1780, (1, 1.08, C, 1000), 0),
 K("99"): lambda: mk(lambda c: end_card_synth(c, 9, "ELECTION NIGHT"), None, z=(1.0, 1.02, 540, 960), rain=0.3),
}
Z = {K(n): .05 for n in ("02", "03", "04", "05", "06", "08", "09", "10", "11", "12", "13", "14", "15")}
SOUND = {"rain_default": 0.35, "waves_default": 0.0, "drone": 0.75, "rain": Z, "waves": {K("07"): .7},
         "hits": [(K("00"), 0.2, 40, 0.5, 2, "thud"), (K("02"), 3.1, 60, 0.5, 4, "thud"),
                  (K("03"), 0.2, 1320, 0.08, 5, "bell"), (K("03"), 1.4, 1320, 0.08, 5, "bell"), (K("03"), 2.6, 1320, 0.08, 5, "bell"),
                  (K("05"), 0.1, 50, 0.6, 3, "thud"), (K("08"), 0.1, 0, 0.3, 0, "whoosh"), (K("09"), 3.3, 60, 0.5, 4, "thud"),
                  (K("10"), 1.6, 0, 0.3, 0, "whoosh"), (K("10"), 2.2, 70, 0.5, 5, "thud"), (K("12"), 0.2, 45, 0.5, 3, "thud"),
                  (K("15"), 0.3, 40, 0.8, 2, "thud"), (K("15"), DUR[K("15")] - 1.0, 50, 0.8, 3, "thud"), (K("99"), 0.1, 40, 0.5, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=sys.argv[2:] and [K(n) for n in sys.argv[2:]], name=f"sheet_{EPN}", at=(0.3, 0.8))
    else: print(sum(DUR.values())); render_episode(EPN, S, DUR, "Port Solace S2 Ep8 - Second Book.mp4", SOUND)
