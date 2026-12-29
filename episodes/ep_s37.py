import sys, json; sys.path.insert(0, "/home/claude/ep")
from style2 import *
import ep_s24 as E4
from ep_s24 import glow, AMBER, holloway_hat
from ep_s23 import ship, fog_band
from ep_s25 import st, fl, fp, GOLD, TWO
from ep_s26 import police_car, BLUE
from ep_s31 import RED, lined_page, INK
from ep_s32 import interior, oil_lamp

EPN = "s37"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = {
 "01": "The doors slammed. The bolts went across. And then the engines started.",
 "02": "The floor tilted under us. We weren't on the quay any more. We were at sea.",
 "03": "Ray Holloway didn't get up off his crate. He couldn't.",
 "04": "A chain ran from his ankle to a ring in the floor. Someone had locked him in too.",
 "05": "“Sit down, Nova,” he said. “Nobody's leaving. Not for a while.”",
 "06": "Dex hammered on the doors. “Dad! Dad, open the doors!”",
 "07": "Nothing came back. Just the engines. And the sea.",
 "08": "“Your father isn't saving you, son. He's delivering us. All three of us.”",
 "09": "“Delivering us to who?”",
 "10": "“To the one who writes the payroll. The only name that's survived every book.”",
 "11": "“You know who it is,” I said. He smiled. “I know. And I'll tell you. For a deal.”",
 "12": "He lifted the chain. “You get me off this ship. I give you the name.”",
 "13": "Dex found a crack of light between the doors. He pressed his eye to it.",
 "14": "Outside, a long road slid past across the water. A dashed white line. And blue lights, waiting at the end.",
 "15": "The causeway. Where Holloway first pulled us over. That's where this ship was taking us.",
}
PAD = {"01": .8, "02": .7, "03": .8, "04": .8, "05": .7, "06": .6, "07": 1.0, "08": .8, "09": .9, "10": .8, "11": .8, "12": .9, "13": .7, "14": 1.0, "15": 3.0}
DUR = {f"{EPN}_00": 3.0}
for k in sorted(CAPT): DUR[f"{EPN}_{k}"] = VO[f"{EPN}_{k}"] + PAD.get(k, 0.45)
DUR[f"{EPN}_99"] = 4.0
E4.CAPT = CAPT; mk = E4.mk
BOX = (150, 40, 50)
STEEL = (150, 156, 170)

def K(n): return f"{EPN}_{n}"

# ---------- props ----------
def doors_inside(c, x0=140, y0=300, w=800, h=1240, crack=1.0, dx=0.0):
    """The Friday container's doors, seen from inside. A thin crack of light down the middle."""
    for side in (0, 1):
        x = x0 + side * w / 2 + dx
        c.rectangle(x, y0, w / 2, h); fl(c, tuple(int(v * .3) for v in BOX)); st(c, TEAL, 3, .35)
        for k in range(1, 10):
            xx = x + k * w / 20; c.move_to(xx, y0 + 30); c.line_to(xx, y0 + h - 30); st(c, (0, 0, 0), 3, .3)
    if crack > 0:
        c.rectangle(x0 + w / 2 - 3 + dx, y0 + 10, 6, h - 20); fl(c, (255, 240, 210), .7 * crack)
        glow(c, x0 + w / 2 + dx, y0 + h / 2, 160, (255, 230, 190), .12 * crack)

def chain(c, x1, y1, x2, y2, sag=120, n=16, s=26, rgb=STEEL):
    """Chain links along a sagging curve."""
    for k in range(n + 1):
        f = k / n
        x = x1 + (x2 - x1) * f; y = y1 + (y2 - y1) * f + sag * 4 * f * (1 - f)
        c.new_path(); c.save(); c.translate(x, y)
        ang = math.atan2((y2 - y1) + sag * 4 * (1 - 2 * f), x2 - x1); c.rotate(ang + (math.pi / 2 if k % 2 else 0) * 0)
        c.scale(1, .55 if k % 2 == 0 else .28); c.arc(0, 0, s * .6, 0, TWO); c.restore(); st(c, rgb, s * .22)
    glow(c, (x1 + x2) / 2, (y1 + y2) / 2 + sag, 120, rgb, .06)

def floor_ring(c, x, y, s):
    c.new_path(); c.save(); c.translate(x, y); c.scale(1, .4); c.arc(0, 0, s, 0, TWO); c.restore(); fl(c, (60, 60, 70))
    c.new_path(); c.save(); c.translate(x, y - s * .25); c.scale(1, .75); c.arc(0, 0, s * .7, math.pi, TWO); c.restore(); st(c, STEEL, s * .2)
    for bx in (-.8, .8): c.new_path(); c.arc(x + bx * s, y, s * .12, 0, TWO); fl(c, (190, 190, 200))

def boot(c, x, y, s):
    """Holloway's ankle and shoe, side view, toe to the right; (x, y) = heel on the floor."""
    c.rectangle(x - .05 * s, y - 1.6 * s, .6 * s, 1.35 * s); fp(c, (16, 10, 28)); st(c, PINK, 3, .8)  # trouser leg
    c.new_path(); c.move_to(x - .1 * s, y); c.line_to(x - .1 * s, y - .32 * s); c.curve_to(x + .3 * s, y - .42 * s, x + .7 * s, y - .35 * s, x + 1.05 * s, y - .18 * s)
    c.curve_to(x + 1.2 * s, y - .1 * s, x + 1.15 * s, y, x + 1.0 * s, y); c.close_path(); fp(c, (8, 6, 12)); st(c, PINK, 3)
    rrect(c, x - .12 * s, y - .5 * s, .74 * s, .22 * s, .08 * s); fp(c, (90, 94, 104)); st(c, (210, 214, 224), 3)  # shackle

def sea(c, y0=1100, t=0.0):
    vgrad(c, 0, y0, (20, 10, 40), (60, 24, 70))
    for k in range(40):
        rx = (k * 197) % W; ry = (k * 89) % (y0 - 200)
        c.new_path(); c.arc(rx, ry, 2, 0, TWO); fl(c, (255, 255, 255), .35)
    vgrad(c, y0, H, (14, 8, 30), (4, 2, 10))
    for k in range(14):
        y = y0 + 20 + k * k * 4.5
        c.new_path()
        for x in range(0, W + 40, 40):
            yy = y + 6 * math.sin(x * .02 + t * 2 + k)
            (c.move_to if x == 0 else c.line_to)(x, yy)
        st(c, TEAL, 2, .12 + .015 * k)

def causeway_far(c, horizon, x0, flash, ship_x=None):
    """A long causeway running off across the water to the horizon; blue lights at the far end."""
    vgrad(c, 0, horizon, (24, 10, 44), (70, 26, 70))
    glow(c, 540, horizon, 900, (255, 110, 120), .12)
    vgrad(c, horizon, H, (14, 8, 30), (4, 2, 10))
    vx = x0
    c.move_to(vx - 8, horizon); c.line_to(vx + 8, horizon); c.line_to(vx + 700, H); c.line_to(vx - 700, H); c.close_path(); fl(c, (26, 18, 36))
    for sg in (-1, 1): c.move_to(vx + sg * 8, horizon); c.line_to(vx + sg * 700, H); st(c, TEAL, 4, .8)
    for k in range(12):
        f = (k / 12) ** 2; y = horizon + (H - horizon) * f
        c.rectangle(vx - 3 - 8 * f, y, 6 + 16 * f, 10 + 70 * f); fl(c, (255, 255, 255), .85)
    for k in range(7):
        f = (k / 7) ** 1.8; y = horizon + (H - horizon) * f
        for sg in (-1, 1):
            c.new_path(); c.arc(vx + sg * (40 + 760 * f), y - 30 - 200 * f, 3 + 7 * f, 0, TWO); fl(c, (255, 220, 140))
    for sg, ph in ((-1, 0), (1, 1)):
        on = .5 + .5 * math.sin(flash * 9 + ph * math.pi)
        glow(c, vx + sg * 26, horizon - 6, 70, (60, 120, 255) if sg < 0 else (255, 60, 80), .5 * on + .1)
        c.new_path(); c.arc(vx + sg * 26, horizon - 6, 7, 0, TWO); fl(c, (180, 210, 255) if sg < 0 else (255, 160, 170), .6 + .4 * on)

def book_card(c, x, y, w, head, rows, gone, rot):
    """A small payroll page: crossed-out names, and one inked-over line that never goes."""
    c.save(); h = lined_page(c, x, y, w, head, rot)
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(w * .075)
    for k, r in enumerate(rows):
        yy = -h / 2 + h / 12 * (3.4 + k * 1.3)
        c.move_to(-w / 2 + w * .16, yy); c.set_source_rgb(*col(INK)); c.show_text(r)
        if gone[k]:
            c.move_to(-w / 2 + w * .14, yy - w * .025); c.line_to(w / 2 - w * .1, yy - w * .025); st(c, RED, 5, .85)
    yy = -h / 2 + h / 12 * (3.4 + len(rows) * 1.3)
    rrect(c, -w / 2 + w * .15, yy - w * .07, w * .55, w * .085, 6); fl(c, (20, 14, 26))
    c.restore()

def nova_holloway(c, lamp=1.0):
    interior(c, lamp=lamp)
    oil_lamp(c, 260, 1420, 120, a=lamp)
    c.rectangle(560, 1360, 320, 150); fp(c, (70, 44, 30)); st(c, (30, 18, 12), 3)

# ---------- scenes ----------
def s01(c): vgrad(c, 0, H, (10, 6, 12), (2, 1, 4))
def s01d(c, t, T):
    slam = .35
    k = max(0, 1 - (t - slam) / .3) if t > slam else 0
    gap = 0 if t > slam else 60 * (1 - t / slam)
    eng = 2.5 * math.sin(t * 60) if t > 2.6 else 0
    c.save(); c.translate(eng, 0)
    doors_inside(c, crack=1.0 if t > slam else 3.0, dx=0)
    if gap > 0: c.rectangle(540 - gap, 310, 2 * gap, 1220); fl(c, (255, 230, 190), .6)
    for k2, ty in enumerate((1.3, 1.9)):  # the bolts going across, heard as two clunks
        if t > ty:
            p = ease((t - ty) / .25); yb = 700 + k2 * 520
            c.rectangle(540 - 260 * p, yb - 14, 520 * p, 28); fl(c, (80, 84, 94)); st(c, (200, 204, 214), 2, .6)
    c.restore()
    if k > 0: c.rectangle(0, 0, W, H); fl(c, (255, 255, 255), .25 * k)
def s02(c): c.rectangle(0, 0, W, H); fl(c, (0, 0, 0))
def s02d(c, t, T):
    ang = .07 * math.sin(t * 1.6) * min(1, t / .8)
    c.save(); c.translate(540, 960); c.rotate(ang); c.scale(1.15, 1.15); c.translate(-540, -960)
    interior(c); oil_lamp(c, 820, 1420, 110)
    c.restore()
    sway = 30 * math.sin(t * 1.6)
    silhouette(c, 320 - sway, 1980, 230, "nova", rim=PINK); silhouette(c, 700 - sway * 1.3, 1990, 215, "dex", rim=TEAL)
def s03(c): nova_holloway(c)
def s03d(c, t, T):
    holloway_hat(c, 720, 1380, 210, rim=PINK)
    chain(c, 780, 1500, 640, 1640, sag=40, n=8, s=18)
def s04(c):
    vgrad(c, 0, H, (26, 16, 24), (8, 5, 10)); c.rectangle(0, 1450, W, H - 1450); fl(c, (20, 12, 16))
    c.move_to(0, 1450); c.line_to(W, 1450); st(c, TEAL, 3, .3)
    glow(c, 200, 1300, 800, AMBER, .22)
def s04d(c, t, T):
    boot(c, 220, 1640, 260)
    floor_ring(c, 860, 1680, 60)
    p = ease(t / 1.4)
    chain(c, 420, 1540, 420 + (830 - 420) * p, 1540 + (1660 - 1540) * p, sag=60 * p, n=max(2, int(14 * p)), s=34)
def s05(c): vgrad(c, 0, H, (26, 14, 20), (6, 4, 8)); glow(c, 300, 1500, 900, AMBER, .25)
def s05d(c, t, T):
    holloway_hat(c, 540, 1900, 460, rim=PINK, smile=ease((t - .6) / .5))
def s06(c): vgrad(c, 0, H, (10, 6, 12), (2, 1, 4)); glow(c, 540, 1400, 700, AMBER, .12)
def s06d(c, t, T):
    hits = [x for x in (1.2, 1.6, 2.0, 2.9, 3.3) if x < T]
    k = 0
    for h_ in hits:
        if t > h_: k = max(k, 1 - min(1, (t - h_) / .2))
    sh = 8 * k * math.sin(t * 80)
    doors_inside(c, dx=sh)
    if k > .3: glow(c, 540, 900, 260, (255, 255, 255), .15 * k)
    silhouette(c, 540, 1990 - 40 * k, 330, "dex", rim=TEAL)
def s07(c): sea(c, 1150)
def s07d(c, t, T):
    sea(c, 1150, t)
    bob = 10 * math.sin(t * 1.4)
    ship(c, 700 - 120 * t / T, 1250 + bob, 440)
    fog_band(c, t, 1250, .25)
def s08(c): s05(c)
def s08d(c, t, T): holloway_hat(c, 540, 1900, 520, rim=PINK, smile=1.0)
def s09(c): nova_holloway(c)
def s09d(c, t, T):
    holloway_hat(c, 720, 1380, 190, rim=PINK)
    silhouette(c, 340, 1990, 330, "nova", rim=PINK)
def s10(c): vgrad(c, 0, H, (30, 16, 30), (6, 4, 10)); glow(c, 540, 900, 700, PINK, .1)
def s10d(c, t, T):
    cards = [("PAYROLL — Q3", ["Cllr. M. Vance", "Det. R. Holloway"], [1, 1], -.12, 330, 720),
             ("PAYROLL — Q4", ["Judge T. Okafor", "A. Marsh"], [0, 1], .06, 560, 860),
             ("PAYROLL — Q1", ["D. Calloway", "? ? ?"], [0, 0], -.03, 760, 1000)]
    for k, (hd, rows, gone, rot, x, y) in enumerate(cards):
        p = ease((t - k * .6) / .6)
        if p <= 0: continue
        c.save(); c.translate(0, 140 * (1 - p)); book_card(c, x, y, 440, hd, rows, gone, rot); c.restore()
    if t > 2.4:
        q = min(1, (t - 2.4) / .8)
        for (x, y, rot) in ((330, 720, -.12), (560, 860, .06), (760, 1000, -.03)):
            c.save(); c.translate(x, y); c.rotate(rot); c.new_path(); c.save(); c.translate(-440 / 2 + 440 * .425, -440 * 1.3 / 2 + 440 * 1.3 / 12 * 6.0 - 440 * .03); c.scale(2.6, .6)
            c.arc(0, 0, 70, -1.6, -1.6 + TWO * q); c.restore(); st(c, PINK, 6); c.restore()
def s11(c): s05(c)
def s11d(c, t, T): holloway_hat(c, 540, 1900, 480, rim=PINK, smile=1.0)
def s12(c): nova_holloway(c)
def s12d(c, t, T):
    p = ease((t - .3) / 1.0)
    holloway_hat(c, 700, 1380, 210, rim=PINK, smile=1.0)
    hx, hy = 960, 1420 - 300 * p
    c.move_to(800, 1220); c.line_to(hx, hy); st(c, PINK, 18); c.move_to(800, 1220); c.line_to(hx, hy); st(c, (16, 10, 28), 12)
    c.new_path(); c.arc(hx, hy, 24, 0, TWO); fp(c, (16, 10, 28)); st(c, PINK, 3)
    chain(c, hx, hy + 20, 980, 1650, sag=10, n=14, s=26)
    floor_ring(c, 980, 1660, 40)
def s13(c): vgrad(c, 0, H, (10, 6, 12), (2, 1, 4))
def s13d(c, t, T):
    doors_inside(c, crack=1.0)
    p = ease((t - .5) / 1.2)
    silhouette(c, 760 - 180 * p, 1990, 300, "dex", rim=TEAL)
def s14(c): c.rectangle(0, 0, W, H); fl(c, (0, 0, 0))
def s14d(c, t, T):
    c.save(); c.rectangle(440, 0, 200, H); c.clip()
    causeway_far(c, 1100, 620 - 160 * t / T, t)
    c.restore()
    for x in (440, 640):
        c.rectangle(x - 4, 0, 8, H); fl(c, (60, 20, 26))
    c.rectangle(0, 0, 440, H); fl(c, (30, 8, 12)); c.rectangle(640, 0, W - 640, H); fl(c, (30, 8, 12))
def s15(c): pass
def s15d(c, t, T):
    causeway_far(c, 1050, 540, t)
    p = ease(t / T)
    police_car(c, 560, 1052, 34, bar=.6 + .4 * math.sin(t * 9))
    ship(c, 1250 - 330 * p, 1260, 260)
    fog_band(c, t, 1260, .25)

def sc(n, bg, d, cy, z, rain): return lambda: mk(bg, d, key=n, cy=cy, z=z, rain=rain)
C = 540
S = {
 K("00"): lambda: mk(lambda c: title_card(c, "PORT SOLACE", "SEASON 3 · EPISODE 7", "LOCKED IN"), None, z=(1.0, 1.03, 540, 700), rain=0.3),
 K("01"): sc("01", s01, s01d, 1700, (1, 1.03, C, 900), 0),
 K("02"): sc("02", s02, s02d, 380, (1, 1.0, C, 960), 0),
 K("03"): sc("03", s03, s03d, 380, (1, 1.04, C, 1300), 0),
 K("04"): sc("04", s04, s04d, 380, (1, 1.04, C, 1500), 0),
 K("05"): sc("05", s05, s05d, 380, (1, 1.04, C, 1100), 0),
 K("06"): sc("06", s06, s06d, 380, (1, 1.02, C, 900), 0),
 K("07"): sc("07", s07, s07d, 380, (1, 1.04, C, 1200), .35),
 K("08"): sc("08", s08, s08d, 380, (1, 1.04, C, 1100), 0),
 K("09"): sc("09", s09, s09d, 380, (1, 1.04, C, 1300), 0),
 K("10"): sc("10", s10, s10d, 1600, (1, 1.03, C, 900), 0),
 K("11"): sc("11", s11, s11d, 380, (1, 1.04, C, 1100), 0),
 K("12"): sc("12", s12, s12d, 380, (1, 1.04, C, 1300), 0),
 K("13"): sc("13", s13, s13d, 380, (1, 1.04, C, 900), 0),
 K("14"): sc("14", s14, s14d, 300, (1, 1.0, C, 960), 0),
 K("15"): sc("15", s15, s15d, 380, (1, 1.04, C, 1100), .3),
 K("99"): lambda: mk(lambda c: end_card_synth(c, 8, "THE CAUSEWAY"), None, z=(1.0, 1.02, 540, 960), rain=0.3),
}
Z = {K(n): .05 for n in ("01", "02", "03", "04", "05", "06", "08", "09", "10", "11", "12", "13", "14")}
SOUND = {"rain_default": 0.35, "waves_default": 0.0, "drone": 0.75, "rain": Z,
         "waves": {K("02"): .35, K("07"): .5, K("13"): .2, K("14"): .35, K("15"): .4},
         "hits": [(K("00"), 0.2, 40, 0.5, 2, "thud"),
                  (K("01"), 0.35, 30, 1.0, 1.5, "thud"), (K("01"), 0.4, 50, 0.9, 3, "thud"),
                  (K("01"), 1.3, 60, 0.5, 4, "thud"), (K("01"), 1.9, 60, 0.5, 4, "thud"),
                  (K("02"), 0.2, 0, 0.3, 0, "whoosh"), (K("04"), 0.3, 45, 0.5, 3, "thud"),
                  (K("05"), 0.6, 35, 0.6, 2, "thud"),
                  (K("06"), 1.2, 50, 0.6, 4, "thud"), (K("06"), 1.6, 50, 0.6, 4, "thud"), (K("06"), 2.0, 50, 0.6, 4, "thud"),
                  (K("06"), 2.9, 50, 0.6, 4, "thud"), (K("06"), 3.3, 50, 0.6, 4, "thud"),
                  (K("08"), 0.3, 35, 0.6, 2, "thud"), (K("10"), 2.4, 40, 0.6, 2.5, "thud"),
                  (K("12"), 0.4, 0, 0.3, 0, "whoosh"), (K("14"), 0.2, 0, 0.3, 0, "whoosh"),
                  (K("15"), 0.4, 30, 0.9, 1.5, "thud"), (K("99"), 0.1, 40, 0.5, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=sys.argv[2:] and [K(n) for n in sys.argv[2:]], name=f"sheet_{EPN}", at=(0.3, 0.85))
    else: print(sum(DUR.values())); render_episode(EPN, S, DUR, "Port Solace S3 Ep7 - Locked In.mp4", SOUND)
