import sys, json; sys.path.insert(0, "/home/claude/ep")
from style2 import *
import ep_s24 as E4
from ep_s24 import glow, AMBER
import ep_s23 as E23
from ep_s23 import harbour_bg, dock, fog_band, ship, harbour_master
from ep_s25 import st, fl, fp, GOLD, TWO
from ep_s28 import anton
from ep_s29 import PAPER, INK, door_light
from ep_s31 import lined_page, RED

EPN = "s32"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = {
 "01": "Midnight. Nova and Dex followed the three flashes round the harbour.",
 "02": "The far side. The container stacks. Hundreds of steel boxes, all dark.",
 "03": "All but one. A thin line of light under the door.",
 "04": "Dex had the lock open in ten seconds.",
 "05": "An old oil lamp. A camp bed. And a man with a white beard.",
 "06": "The Harbour Master. Alive.",
 "07": "“They came for me,” he said. “So I hid where they'd never look. In their own boxes.”",
 "08": "“Three months. I've watched every ship come in. No lights. No names.”",
 "09": "He pushed the logbook across the floor.",
 "10": "Every delivery for twenty years. Every one signed for.",
 "11": "The last page. This Friday. Midnight. Berth nine.",
 "12": "Contents... left blank. Consignee... D. Calloway.",
 "13": "Dex stared at him. “So why the torch? Why bring us here?”",
 "14": "The old man frowned. “What torch? I haven't been outside in three months.”",
 "15": "Somewhere in the stacks... a door slammed shut.",
}
PAD = {"03": .6, "04": .6, "06": 1.0, "08": .6, "10": .6, "11": .7, "12": 1.0, "13": .6, "14": 1.0, "15": 2.6}
DUR = {f"{EPN}_00": 3.0}
for k in sorted(CAPT): DUR[f"{EPN}_{k}"] = VO[f"{EPN}_{k}"] + PAD.get(k, 0.45)
DUR[f"{EPN}_99"] = 4.0
E4.CAPT = CAPT; mk = E4.mk
HM_RIM = (120, 200, 255)
BOXCOLS = [(150, 50, 60), (40, 80, 130), (50, 110, 80), (150, 100, 40), (90, 50, 120), (40, 100, 110)]

# ---------- props ----------
VX, VY = 540, 1040
def wpt(side, d, h, XN=-120, GY=1960, HT=1500):
    """Point on a container wall in the aisle: side -1 left / +1 right, d depth 0..1, h height 0..1."""
    s = 1 / (1 + d * 6); xn = XN if side < 0 else W - XN
    return VX + (xn - VX) * s, VY + (GY - VY) * s - h * HT * s

def aisle(c, light_end=0.0, dim=1.0):
    harbour_bg(c, 1150)
    c.rectangle(0, VY, W, H - VY); fl(c, (14, 10, 18))
    # far wall of containers closing the aisle
    x0, y0 = wpt(-1, 1, 0); x1, y1 = wpt(1, 1, 1)
    for k in range(3):
        ya, yb = y0 - (y0 - y1) * k / 3, y0 - (y0 - y1) * (k + 1) / 3
        c.rectangle(x0, yb, x1 - x0, ya - yb); fl(c, tuple(int(v * .28 * dim) for v in BOXCOLS[(k + 2) % 6])); st(c, TEAL, 2, .25)
    for side in (-1, 1):
        for seg in range(6):
            d0, d1 = seg / 6, (seg + 1) / 6
            for tier in range(3):
                h0, h1 = tier / 3, (tier + 1) / 3
                pts = [wpt(side, d0, h0), wpt(side, d1, h0), wpt(side, d1, h1), wpt(side, d0, h1)]
                c.move_to(*pts[0])
                for p in pts[1:]: c.line_to(*p)
                c.close_path()
                base = BOXCOLS[(seg * 3 + tier * 2 + (side > 0)) % 6]
                shade = .32 * dim * (1 - .5 * d0)
                fl(c, tuple(int(v * shade) for v in base))
                c.move_to(*pts[0])
                for p in pts[1:]: c.line_to(*p)
                c.close_path(); st(c, (0, 0, 0), 3, .6)
                for r in range(1, 7):  # corrugation
                    dd = d0 + (d1 - d0) * r / 7
                    a, b = wpt(side, dd, h0 + .02), wpt(side, dd, h1 - .02)
                    c.move_to(*a); c.line_to(*b); st(c, (0, 0, 0), 2, .3)
        # neon edge along the top
        a, b = wpt(side, 0, 1), wpt(side, 1, 1); c.move_to(*a); c.line_to(*b); st(c, TEAL, 4, .55)
    # wet ground reflections
    for k in range(5):
        a, b = wpt(-1, k / 5, 0), wpt(1, k / 5, 0); c.move_to(a[0] + 40, a[1]); c.line_to(b[0] - 40, b[1]); st(c, PINK, 2, .08)
    if light_end > 0:
        y = wpt(-1, 1, 0)[1]
        c.rectangle(VX - 50, y - 4, 100, 5); fl(c, (255, 220, 150), light_end)
        glow(c, VX, y, 140, AMBER, .35 * light_end)

def container_doors(c, gap=0.0, light=1.0, x0=140, y0=360, w=800, h=1260, rgb=(40, 80, 130)):
    c.rectangle(x0, y0, w, h); fl(c, tuple(int(v * .38) for v in rgb)); st(c, TEAL, 4, .5)
    for k in range(1, 24):
        x = x0 + k * w / 24; c.move_to(x, y0 + 30); c.line_to(x, y0 + h - 30); st(c, (0, 0, 0), 3, .25)
    c.move_to(x0 + w / 2, y0); c.line_to(x0 + w / 2, y0 + h); st(c, (0, 0, 0), 6, .8)
    for bx in (x0 + w * .3, x0 + w * .42, x0 + w * .58, x0 + w * .7):  # locking bars
        c.move_to(bx, y0 + 20); c.line_to(bx, y0 + h - 20); st(c, (120, 130, 140), 10, .7)
        rrect(c, bx - 18, y0 + h * .55, 36, 70, 8); fl(c, (90, 96, 104))
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(46)
    c.move_to(x0 + 50, y0 + 90); c.set_source_rgba(.85, .85, .9, .5); c.show_text("PSCU 400917 · 2")
    if light > 0:  # light under the door
        c.rectangle(x0 + 20, y0 + h - 6, w - 40, 8); fl(c, (255, 222, 160), light)
        c.save(); c.scale(1, .25); glow(c, x0 + w / 2, (y0 + h) * 4, 520, AMBER, .5 * light); c.restore()
    c.rectangle(0, y0 + h, W, H - y0 - h); fl(c, (12, 8, 16), .6)
    if gap > 0:
        door_light(c, x0 + w / 2 - 10, y0, 220, h, gap)

def padlock(c, x, y, s, open_=0.0):
    c.new_path(); c.arc(x, y - .1 * s - .35 * s * open_, .32 * s, math.pi, TWO); st(c, (180, 186, 196), .12 * s)
    rrect(c, x - .45 * s, y - .1 * s, .9 * s, .8 * s, .1 * s); fp(c, (150, 120, 50)); st(c, (60, 40, 20), 4)
    c.new_path(); c.arc(x, y + .25 * s, .08 * s, 0, TWO); fl(c, (30, 20, 10))

def interior(c, lamp=1.0):
    vgrad(c, 0, H, (26, 16, 24), (8, 5, 10))
    for k in range(18):
        x = k * 64; c.rectangle(x, 0, 30, 1500); fl(c, (0, 0, 0), .22)
    c.rectangle(0, 1500, W, H - 1500); fl(c, (16, 10, 14))
    c.move_to(0, 1500); c.line_to(W, 1500); st(c, TEAL, 3, .35)
    glow(c, 250, 1260, 900, AMBER, .22 * lamp)

def camp_bed(c, x, y, w):
    c.rectangle(x, y, w, 50); fp(c, (60, 70, 50)); st(c, (20, 20, 16), 3)
    rrect(c, x + 20, y - 40, w * .55, 50, 20); fl(c, (110, 60, 70))
    rrect(c, x + w - 170, y - 30, 150, 40, 18); fl(c, (200, 196, 180))
    for xx in (x + 20, x + w - 40): c.move_to(xx, y + 50); c.line_to(xx + 20, y + 130); st(c, (30, 30, 26), 6)

def oil_lamp(c, x, y, s, a=1.0):
    c.rectangle(x - 80, y, 160, 150); fp(c, (70, 44, 30)); st(c, (30, 18, 12), 3)  # crate
    glow(c, x, y - .5 * s, 2.2 * s, AMBER, .5 * a)
    rrect(c, x - .32 * s, y - .25 * s, .64 * s, .25 * s, .06 * s); fl(c, (120, 90, 40))
    c.new_path(); c.save(); c.translate(x, y - .6 * s); c.scale(.7, 1); c.arc(0, 0, .38 * s, 0, TWO); c.restore(); fl(c, (255, 214, 140), .35 + .5 * a); st(c, (150, 120, 60), 4)
    c.new_path(); c.save(); c.translate(x, y - .6 * s); c.scale(.5, 1); c.arc(0, 0, .14 * s, 0, TWO); c.restore(); fl(c, (255, 250, 220), a)

def tally(c, x, y, n, sz=60):
    for g in range(n // 5 + 1):
        m = min(5, n - g * 5)
        if m <= 0: break
        gx = x + (g % 6) * sz * 1.4; gy = y + (g // 6) * sz * 1.5
        for k in range(min(4, m)): c.move_to(gx + k * sz * .25, gy); c.line_to(gx + k * sz * .25, gy + sz); st(c, (200, 190, 170), 4, .7)
        if m == 5: c.move_to(gx - 8, gy + sz * .8); c.line_to(gx + sz, gy + sz * .2); st(c, (200, 190, 170), 4, .7)

def hm(c, t, x, y, s, frown=0.0, lamp=0.0, shake=0.0):
    E23.time_hack[0] = t
    harbour_master(c, x, y, s, rim=HM_RIM, lamp=lamp, shake=shake)
    if frown > 0:
        for sg in (-1, 1):
            c.move_to(x + sg * .22 * s, y - 1.47 * s + .05 * s * frown); c.line_to(x + sg * .05 * s, y - 1.43 * s - .02 * s * frown); st(c, (230, 230, 240), .035 * s)

def logbook_closed(c, x, y, w, rot=0.0):
    h = w * 1.3; c.save(); c.translate(x, y); c.rotate(rot)
    rrect(c, -w / 2, -h / 2, w, h, 16); fp(c, (60, 30, 26)); st(c, GOLD, 5)
    c.rectangle(-w / 2 + 30, -h / 2, 26, h); fl(c, (40, 20, 18))
    rrect(c, -w * .3, -h * .22, w * .7, h * .2, 10); fl(c, (230, 220, 190))
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(w * .1)
    xb, yb, tw, th, xa, ya = c.text_extents("LOGBOOK"); c.move_to(w * .05 - tw / 2 - xb, -h * .1); c.set_source_rgb(*col(INK)); c.show_text("LOGBOOK")
    c.restore()

def log_rows(c, x, y, w, n, seed=4, a=1.0):
    import random; R = random.Random(seed); h = w * 1.3
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(w * .05)
    for k in range(n):
        yy = y - h / 2 + h / 12 * (3 + k * .9)
        c.move_to(x - w / 2 + 100, yy); c.set_source_rgba(*col(INK), .75 * a); c.show_text(f"FRI   BERTH {R.choice([3, 5, 9, 9, 11])}   —")
        sx = x + w * .12; c.move_to(sx, yy - 6)
        for q in range(5): c.rel_curve_to(12, -22, 26, 18, 38, -4)
        st(c, (40, 40, 120), 3, .7 * a)

def last_page(c, x, y, w, rows=3.0, blank=0.0, name=0.0, circle=0.0):
    c.save(); h = lined_page(c, x, y, w, "LOGBOOK", rot=-.02)
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(w * .075)
    items = ["FRIDAY", "00:00", "BERTH 9"]
    for k, s in enumerate(items):
        if rows > k:
            n = int(len(s) * min(1, rows - k) + .5)
            c.move_to(-w / 2 + 100, -h / 2 + h / 12 * (3 + k)); c.set_source_rgb(*col(INK)); c.show_text(s[:n])
    c.set_font_size(w * .058)
    if blank > 0:
        c.move_to(-w / 2 + 100, -h / 2 + h / 12 * 7); c.set_source_rgba(*col(INK), min(1, blank)); c.show_text("CONTENTS:")
        c.move_to(-w / 2 + 100 + w * .4, -h / 2 + h / 12 * 7 + 4); c.line_to(w / 2 - 50, -h / 2 + h / 12 * 7 + 4); c.set_dash([10, 10]); st(c, INK, 3, min(1, blank) * .6); c.set_dash([])
    if name > 0:
        c.move_to(-w / 2 + 100, -h / 2 + h / 12 * 9); c.set_source_rgba(*col(INK), min(1, name * 3)); c.show_text("CONSIGNEE:")
        c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); c.set_font_size(w * .1)
        txt = "D. Calloway"; k = int(len(txt) * min(1, name) + .5)
        c.move_to(-w / 2 + 100, -h / 2 + h / 12 * 10.4); c.set_source_rgb(*col(RED)); c.show_text(txt[:k])
    if circle > 0:
        c.new_path(); c.save(); c.translate(-w / 2 + 100 + w * .3, -h / 2 + h / 12 * 10.1); c.scale(2.2, .6)
        c.arc_negative(0, 0, w * .17, 0, -TWO * min(1, circle)); c.restore(); st(c, PINK, 8)
    c.restore()

def torch_flashes(c, t, x, y, start=1.0, gap=.7):
    for k in range(3):
        f = max(0, 1 - abs(t - (start + k * gap)) / .18)
        if f > 0:
            glow(c, x, y, 160, (255, 250, 210), .8 * f); c.new_path(); c.arc(x, y, 10, 0, TWO); fl(c, (255, 255, 230), f)

# ---------- scenes ----------
def s01(c): harbour_bg(c, 1150); dock(c, 1640)
def s01d(c, t, T):
    for k in range(4):  # far side stacks
        c.rectangle(560 + k * 110, 1080 - (k % 2) * 40, 100, 70 + (k % 2) * 40); fp(c, (8, 6, 14)); st(c, TEAL, 3, .6)
    torch_flashes(c, t, 760, 1050, start=.8, gap=.8)
    w = 8 * math.sin(t * 6)
    silhouette(c, 400, 1950 + w, 180, "nova", rim=PINK); silhouette(c, 690, 1950 - w, 170, "dex", rim=TEAL)
def s02(c): aisle(c)
def s02d(c, t, T):
    silhouette(c, 470, 1880, 90, "nova", rim=PINK); silhouette(c, 610, 1880, 85, "dex", rim=TEAL)
def s03(c): container_doors(c, light=0.0)
def s03d(c, t, T):
    a = ease((t - 1.0) / .8) * (.85 + .15 * math.sin(t * 9))
    c.rectangle(160, 1614, 760, 8); fl(c, (255, 222, 160), a)
    c.save(); c.scale(1, .25); glow(c, 540, 1620 * 4, 520, AMBER, .5 * a); c.restore()
def s04(c): container_doors(c, light=1.0)
def s04d(c, t, T):
    o = ease((t - 1.6) / .6)
    if t < 2.4:
        padlock(c, 540, 1050 + 260 * ease((t - 1.6) / .5), 110, open_=ease((t - 1.0) / .4))
    door_light(c, 530, 360, 220, 1260, o)
    silhouette(c, 300, 1990, 260, "dex", rim=TEAL)
def s05(c): interior(c)
def s05d(c, t, T):
    oil_lamp(c, 250, 1300, 120, a=.85 + .15 * math.sin(t * 7))
    if t > 1.6: camp_bed(c, 360, 1420, 340)
    if t > 3.0:
        c.push_group(); hm(c, t, 860, 1520, 210); c.pop_group_to_source(); c.paint_with_alpha(ease((t - 3.0) / .6))
def s06(c): interior(c)
def s06d(c, t, T):
    oil_lamp(c, 160, 1500, 110, a=.85 + .15 * math.sin(t * 7))
    hm(c, t, 560, 1640, 420, shake=.4)
def s07(c): interior(c); tally(c, 90, 340, 92, 54)
def s07d(c, t, T):
    oil_lamp(c, 180, 1360, 110, a=.85 + .15 * math.sin(t * 7))
    hm(c, t, 700, 1700, 330)
def s08(c):
    harbour_bg(c, 1150)
def s08d(c, t, T):
    ship(c, 1350 - 900 * ease(t / T), 1180, 360, lit=False)
    fog_band(c, t, 1220, .3)
    c.rectangle(0, 0, 300, H); fl(c, (14, 9, 16)); c.rectangle(780, 0, 300, H); fl(c, (14, 9, 16))
    for x in (300, 780): c.move_to(x, 0); c.line_to(x, H); st(c, AMBER, 4, .35)
    for k in range(5): c.rectangle(40 + k * 50, 0, 18, H); fl(c, (0, 0, 0), .3); c.rectangle(820 + k * 50, 0, 18, H); fl(c, (0, 0, 0), .3)
def s09(c):
    interior(c); c.rectangle(0, 900, W, H - 900); fl(c, (18, 12, 14))
    for k in range(9): c.move_to(0, 900 + k * k * 14); c.line_to(W, 900 + k * k * 14); st(c, (0, 0, 0), 3, .3)
def s09d(c, t, T):
    p = ease((t - .3) / 1.6)
    logbook_closed(c, 540, 400 + 700 * p, 420, rot=.4 * (1 - p) - .05)
    glow(c, 200, 300, 400, AMBER, .15)
def s10(c): lamp_room(c, 540)
def s10d(c, t, T):
    for k in range(3):  # pages flipping
        off = (k - 1) * 18
        c.save(); lined_page(c, 540 + off, 860 - off, 620, "LOGBOOK", rot=-.03 + k * .02, dim=.7 + .1 * k); c.restore()
    log_rows(c, 540, 860, 620, int(min(8, t * 3)), seed=int(t * 2.5))
def s11(c): lamp_room(c, 540)
def s11d(c, t, T): last_page(c, 540, 840, 680, rows=(t - .8) * 1.2)
def s12(c): lamp_room(c, 540)
def s12d(c, t, T):
    last_page(c, 540, 840, 680, rows=3, blank=(t - .4) / .5, name=(t - 2.1) / 1.0, circle=(t - 3.4) / .8)
def s13(c): interior(c)
def s13d(c, t, T):
    oil_lamp(c, 540, 1360, 100, a=.85 + .15 * math.sin(t * 7))
    hm(c, t, 820, 1560, 250)
    silhouette(c, 230, 2000, 380, "dex", rim=TEAL)
def s14(c): interior(c)
def s14d(c, t, T):
    oil_lamp(c, 160, 1500, 110, a=.85 + .15 * math.sin(t * 7))
    hm(c, t, 560, 1640, 420, frown=ease((t - .5) / .6))
def s15(c): aisle(c, dim=.8)
def s15d(c, t, T):
    slam = 2.7
    lt = 1.0 if t < slam else 0.0
    if lt:
        y = wpt(-1, 1, 0)[1]; c.rectangle(VX - 50, y - 4, 100, 5); fl(c, (255, 220, 150), .9); glow(c, VX, y, 140, AMBER, .3)
    if slam <= t < slam + .25:
        c.rectangle(0, 0, W, H); fl(c, (255, 255, 255), .12 * (1 - (t - slam) / .25))
    jump = 6 * math.sin(t * 80) if slam <= t < slam + .3 else 0
    silhouette(c, 430 + jump, 1990, 200, "nova", rim=PINK); silhouette(c, 680 - jump, 1990, 190, "dex", rim=TEAL)
    end = T - 1.0
    if t > end:
        k = min(1, (t - end) / .3); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .85 * k); c.fill()

def K(n): return f"{EPN}_{n}"
def sc(n, bg, d, cy, z, rain): return lambda: mk(bg, d, key=n, cy=cy, z=z, rain=rain)
C = 540
S = {
 K("00"): lambda: mk(lambda c: title_card(c, "PORT SOLACE", "SEASON 3 · EPISODE 2", "THREE FLASHES"), None, z=(1.0, 1.03, 540, 700), rain=0.3),
 K("01"): sc("01", s01, s01d, 380, (1, 1.04, C, 1300), .3),
 K("02"): sc("02", s02, s02d, 380, (1, 1.06, C, 1100), .3),
 K("03"): sc("03", s03, s03d, 220, (1, 1.04, C, 1300), .3),
 K("04"): sc("04", s04, s04d, 220, (1, 1.04, C, 1100), .3),
 K("05"): sc("05", s05, s05d, 380, (1, 1.04, C, 1300), 0),
 K("06"): sc("06", s06, s06d, 380, (1, 1.05, C, 1100), 0),
 K("07"): sc("07", s07, s07d, 1780, (1, 1.04, C, 1100), 0),
 K("08"): sc("08", s08, s08d, 1650, (1, 1.03, C, 1100), .3),
 K("09"): sc("09", s09, s09d, 380, (1, 1.04, C, 1100), 0),
 K("10"): sc("10", s10, s10d, 1650, (1, 1.03, C, 900), 0),
 K("11"): sc("11", s11, s11d, 1650, (1, 1.04, C, 900), 0),
 K("12"): sc("12", s12, s12d, 1650, (1, 1.05, C, 900), 0),
 K("13"): sc("13", s13, s13d, 380, (1, 1.04, C, 1300), 0),
 K("14"): sc("14", s14, s14d, 380, (1, 1.05, C, 1100), 0),
 K("15"): sc("15", s15, s15d, 380, (1, 1.04, C, 1100), .3),
 K("99"): lambda: mk(lambda c: end_card_synth(c, 3, "BIG LOU"), None, z=(1.0, 1.02, 540, 960), rain=0.3),
}
Z = {K(n): .05 for n in ("05", "06", "07", "09", "10", "11", "12", "13", "14")}
SOUND = {"rain_default": 0.35, "waves_default": 0.0, "drone": 0.75, "rain": Z, "waves": {K("01"): .6, K("08"): .5},
         "hits": [(K("00"), 0.2, 40, 0.5, 2, "thud"),
                  (K("01"), 0.8, 60, 0.2, 4, "thud"), (K("01"), 1.6, 60, 0.2, 4, "thud"), (K("01"), 2.4, 60, 0.2, 4, "thud"),
                  (K("03"), 1.0, 0, 0.3, 0, "whoosh"), (K("04"), 1.4, 60, 0.4, 4, "thud"), (K("04"), 1.6, 0, 0.3, 0, "whoosh"),
                  (K("06"), 0.1, 45, 0.6, 3, "thud"), (K("09"), 1.6, 50, 0.4, 3, "thud"),
                  (K("11"), 0.8, 0, 0.3, 0, "whoosh"), (K("12"), 2.1, 45, 0.6, 3, "thud"),
                  (K("14"), 0.5, 50, 0.4, 3, "thud"),
                  (K("15"), 2.7, 35, 1.0, 2, "thud"), (K("15"), DUR[K("15")] - 1.0, 50, 0.8, 3, "thud"), (K("99"), 0.1, 40, 0.5, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=sys.argv[2:] and [K(n) for n in sys.argv[2:]], name=f"sheet_{EPN}", at=(0.3, 0.85))
    else: print(sum(DUR.values())); render_episode(EPN, S, DUR, "Port Solace S3 Ep2 - Three Flashes.mp4", SOUND)
