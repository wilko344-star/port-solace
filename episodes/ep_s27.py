import sys, json; sys.path.insert(0, "/home/claude/ep")
from style2 import *
import ep_s24 as E4
import ep_s25 as E5
from ep_s24 import glow, thumb, dark, AMBER, holloway_hat
from ep_s23 import fog_band
from ep_s25 import shop, counter, street, serif, stamp, padlock, old_phone, st, fl, fp, GOLD, TWO
from ep_s26 import doyle, police_cap, photo, BLUE, INK

EPN = "s27"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = {
 "01": "Only one man in Port Solace wears a wide-brim hat.",
 "02": "“Holloway was on that boat,” said Dex. “The night my mother vanished.”",
 "03": "Doyle stood up. “Keep that photo safe. They'll come for it.”",
 "04": "That night, Nova took the car back to the garage. Dex stayed at the shop.",
 "05": "At 2:14, her phone lit up. Fifth Street is on fire.",
 "06": "By the time she got there, the whole street was orange.",
 "07": "The neon sign fell first. Calloway Pawn & Loan.",
 "08": "The shutter was down. Padlocked. From the outside.",
 "09": "She called Dex. It rang inside the shop. And kept ringing.",
 "10": "By sunrise, the fire was out. The firemen found no one.",
 "11": "No Dex. No photo. Just the old safe, standing open.",
 "12": "Then her phone buzzed. A message, from Dex's number.",
 "13": "“Don't look for me.”",
 "14": "Nova had seen that trick before.",
 "15": "Last time, the man who sent it wore a wide-brim hat.",
}
PAD = {"02": .6, "03": .6, "05": .7, "06": .6, "08": .8, "09": .6, "11": .7, "13": 1.0, "14": .8, "15": 2.6}
DUR = {f"{EPN}_00": 3.0}
for k in sorted(CAPT): DUR[f"{EPN}_{k}"] = VO[f"{EPN}_{k}"] + PAD.get(k, 0.45)
DUR[f"{EPN}_99"] = 4.0
E4.CAPT = CAPT; mk = E4.mk
FIRE1 = (255, 150, 40); FIRE2 = (255, 230, 120); FIRE3 = (240, 60, 90)

# ---------- props ----------
def flames(c, x0, x1, y, h, t, a=1.0, seed=0):
    """A row of flickering flame tongues standing on y."""
    r = np.random.default_rng(seed); n = max(3, int((x1 - x0) / 70))
    glow(c, (x0 + x1) / 2, y - h * .4, max(x1 - x0, h) * .75, FIRE1, .35 * a)
    for layer, (rgb, k) in enumerate(((FIRE3, 1.0), (FIRE1, .72), (FIRE2, .42))):
        for j in range(n):
            ph = r.random() * 6; w = (x1 - x0) / n
            cx = x0 + (j + .5) * w + 8 * math.sin(t * 7 + ph)
            hh = h * k * (.65 + .35 * math.sin(t * (5 + j % 3) + ph)) * (.7 + .3 * r.random())
            c.new_path(); c.move_to(cx - w * .75 * k, y)
            c.curve_to(cx - w * .6 * k, y - hh * .5, cx - w * .1, y - hh * .7, cx + 12 * math.sin(t * 9 + ph), y - hh)
            c.curve_to(cx + w * .1, y - hh * .7, cx + w * .6 * k, y - hh * .5, cx + w * .75 * k, y); c.close_path()
            fl(c, rgb, a * (.85 if layer else .7))

def sparks(c, x, y, t, n=24, spread=500, a=1.0, seed=3):
    r = np.random.default_rng(seed)
    for k in range(n):
        q = (t * (.35 + .3 * r.random()) + r.random()) % 1
        sx = x + (r.random() - .5) * spread + 60 * math.sin(q * 6 + k); sy = y - q * 900
        c.new_path(); c.arc(sx, sy, 3 + 4 * r.random(), 0, TWO); fl(c, FIRE2, a * (1 - q))

def smoke(c, x, y, t, a=1.0, n=7, w=500, seed=5, rgb=(60, 40, 70)):
    r = np.random.default_rng(seed)
    for k in range(n):
        q = (t * .12 + k / n) % 1; ph = r.random() * 6
        c.new_path(); c.arc(x + (r.random() - .5) * w + 80 * math.sin(q * 3 + ph), y - q * 1100, 90 + 220 * q, 0, TWO); fl(c, rgb, a * .55 * (1 - q))

def neon_sign(c, x, y, s, on=1.0, flick=1.0):
    rrect(c, x - 1.0 * s, y - .42 * s, 2.0 * s, .84 * s, .08 * s); fp(c, (16, 8, 28)); st(c, TEAL, max(3, s * .02), .4 + .6 * on * flick)
    if on * flick > 0.05:
        glow(c, x, y, 1.1 * s, PINK, .3 * on * flick)
    text_center(c, "CALLOWAY", x, y - .02 * s, .36 * s, (255, 150, 200), alpha=.25 + .75 * on * flick)
    text_center(c, "PAWN & LOAN", x, y + .3 * s, .2 * s, (150, 255, 245), alpha=.25 + .75 * on * flick)

def shutter(c, x0, y0, w, h, rgb=(70, 60, 90), burnt=0.0):
    c.rectangle(x0, y0, w, h); fl(c, tuple(int(v * (1 - .55 * burnt)) for v in rgb))
    for k in range(int(h / 34)): c.rectangle(x0, y0 + k * 34, w, 5); fl(c, (30, 22, 44))
    c.rectangle(x0, y0, w, h); st(c, TEAL, 4, .7 - .4 * burnt)

def pawnfront(c, x, base, s=1.0, burnt=0.0, sign=True):
    w, h = 760 * s, 760 * s; x0 = x - w / 2
    c.rectangle(x0, base - h, w, h); fp(c, tuple(int(v * (1 - .6 * burnt)) for v in (58, 30, 80))); st(c, TEAL, 4, .8 - .5 * burnt)
    shutter(c, x0 + 70 * s, base - 430 * s, w - 140 * s, 430 * s, burnt=burnt)
    for k in range(2):
        c.rectangle(x0 + 70 * s + k * 360 * s, base - 690 * s, 260 * s, 180 * s); fp(c, (255, 170, 80) if burnt < .5 else (14, 8, 18)); st(c, TEAL, 3, .6)
    if sign: neon_sign(c, x, base - h - 110 * s, 260 * s)

def safe(c, x, y, s, open_=1.0):
    rrect(c, x - .6 * s, y - 1.3 * s, 1.2 * s, 1.3 * s, .06 * s); fp(c, (44, 40, 60)); st(c, (120, 110, 140), 5)
    rrect(c, x - .5 * s, y - 1.2 * s, 1.0 * s, 1.1 * s, .04 * s); fl(c, (8, 5, 12))
    c.rectangle(x - .5 * s, y - .66 * s, 1.0 * s, .05 * s); fl(c, (60, 56, 76))
    # door swung open to the left, seen edge-on-ish
    k = 1 - .82 * open_
    c.save(); c.translate(x - .5 * s, y - 1.2 * s)
    c.move_to(0, 0); c.line_to(-.95 * s * (1 - k) - 1.0 * s * k * 0 + (1.0 * s * k), -.08 * s * open_); c.line_to(-.95 * s * (1 - k) + 1.0 * s * k, 1.18 * s); c.line_to(0, 1.1 * s); c.close_path()
    fp(c, (58, 54, 76)); st(c, (130, 120, 150), 4)
    dx = (-.95 * s * (1 - k) + 1.0 * s * k) * .5
    c.new_path(); c.arc(dx, .55 * s, .14 * s * max(.25, k + .2), 0, TWO); fp(c, (90, 84, 110)); st(c, GOLD, 3)
    c.restore()

def ash_floor(c, y):
    vgrad(c, y, H, (30, 22, 30), (10, 8, 12))
    r = np.random.default_rng(8)
    for k in range(40):
        c.new_path(); c.arc(r.random() * W, y + r.random() * (H - y), 4 + 10 * r.random(), 0, TWO); fl(c, (70, 60, 66), .6)

def chip_h(c, x, y, s, a=1.0):
    rrect(c, x - s / 2, y - s / 2, s, s, s * .08); fp(c, (20, 24, 30)); st(c, (200, 210, 230), 3, a)
    for k in range(5):
        for sg in (-1, 1): c.rectangle(x + sg * s * .5 - (s * .12 if sg > 0 else 0) * 0 - (0 if sg > 0 else s * .12), y - s * .4 + k * s * .2, s * .12, s * .06); fl(c, (200, 200, 210), a)
    text_center(c, "H", x, y + s * .2, s * .55, (255, 90, 170), alpha=a)

# ---------- scenes ----------
def s01(c): vgrad(c, 0, H, (40, 24, 46), (20, 12, 26)); glow(c, 540, 700, 700, AMBER, .14)
def s01d(c, t, T):
    c.save(); c.translate(540, 880); s = 1.0 + .18 * ease(t / T); c.scale(s, s); photo(c, 900, t=t, hat=1.0); c.restore()
    p = (t - 1.2) / .6
    if p > 0:
        c.new_path(); c.save(); c.translate(540 + (150 - 0) * 1.0 * (1.0 + .18 * ease(t / T)) * .8, 880 + 120); c.scale(1, 1.3); c.arc(0, 0, 150, -1.4, -1.4 + TWO * min(1, p)); c.restore(); c.set_line_cap(cairo.LINE_CAP_ROUND); st(c, (220, 20, 50), 9); c.set_line_cap(cairo.LINE_CAP_BUTT)
def s02(c): shop(c, 1560)
def s02d(c, t, T):
    silhouette(c, 540, 1610 + 4 * math.sin(t * 9), 480, "dex")
    c.save(); c.rectangle(0, 1560, W, H); c.clip(); counter(c, 1560); c.restore()
    c.save(); c.translate(780, 1450); c.rotate(-.12 + .02 * math.sin(t * 11)); photo(c, 260, t=t, hat=1.0); c.restore()
    thumb(c, 790, 1430, 70, -1.2)
def s03(c): shop(c, 1430)
def s03d(c, t, T):
    rise = ease(t / 1.0) * 80
    doyle(c, 540, 1480 - rise, 400, cap=t > 1.4, eyes=.8)
    c.save(); c.rectangle(0, 1430, W, H); c.clip(); counter(c, 1430); c.restore()
    if t <= 1.4:
        p = ease(t / 1.4); hy = 1480 - rise - 1.55 * 400; police_cap(c, 720 - 180 * p, 1440 + (hy - 1440) * p, 300 + 80 * p)
def s04(c): road(c)
def s04d(c, t, T):
    p = ease(t / T); car_back(c, 540, 1650 - 380 * p, 640 - 300 * p)
    c.select_font_face("Anton"); c.set_font_size(64); c.move_to(80, 300); c.set_source_rgba(*col((255, 214, 232)), .8); c.show_text("FIFTH STREET  ↓")
def s05(c): lamp_room(c, 540); c.rectangle(0, 1500, W, H); fl(c, (30, 20, 40))
def s05d(c, t, T):
    k = ease(t / .4)
    phone(c, 540, 900, 560 + 40 * k, "2:14", "Saturday", [("UNKNOWN · now", "Fifth Street\nis on fire.")] if t > .5 else [], rot=-.05, glow=FIRE1)
    if t > .5: glow(c, 540, 900, 500, FIRE1, .12 + .06 * math.sin(t * 20))
def s06(c): street(c); c.rectangle(0, 0, W, H); c.set_source_rgba(1, .45, .15, .12); c.fill()
def s06d(c, t, T):
    smoke(c, 540, 700, t, a=.9, w=1000)
    pawnfront(c, 540, 1180, .8)
    for k, (x0, x1) in enumerate(((0, 280), (280, 560), (560, 840), (840, 1080))): flames(c, x0, x1, 1180, 380 + 120 * (k % 2), t, seed=k)
    sparks(c, 540, 1180, t, spread=1000)
    c.rectangle(0, 0, W, H); c.set_source_rgba(1, .5, .15, .08 + .04 * math.sin(t * 13)); c.fill()
def s07(c): vgrad(c, 0, H, (40, 14, 30), (10, 4, 10))
def s07d(c, t, T):
    smoke(c, 540, 1000, t, a=.7, w=900)
    fall = ease((t - 2.0) / .7); fl_ = 1.0 if t < 1.0 else (1.0 if math.sin(t * 40) > 0 else .2) if t < 2.0 else .1
    c.save(); c.translate(540, 760 + 700 * fall); c.rotate(.5 * fall); neon_sign(c, 0, 0, 380, on=1.0, flick=fl_); c.restore()
    if t > 2.6: sparks(c, 540, 1500, t, n=40, spread=900, seed=7)
    flames(c, 0, W, 1560, 260, t, seed=11)
def s08(c): vgrad(c, 0, H, (30, 12, 26), (8, 4, 10))
def s08d(c, t, T):
    shutter(c, 0, 0, W, 1460, rgb=(84, 70, 104))
    glow(c, 540, 1460, 800, FIRE1, .5 + .1 * math.sin(t * 17))
    c.save(); c.translate(540, 1180); c.rotate(.05 * math.sin(t * 2)); c.move_to(-160, -300); c.line_to(-160, -60); c.move_to(160, -300); c.line_to(160, -60); st(c, (160, 160, 180), 18); c.restore()
    padlock(c, 540, 1060, 190, 0.0)
    flames(c, 0, W, 1520, 140, t, seed=2, a=.8)
    stamp(c, "FROM THE OUTSIDE", 540, 1700, 64, (t - 2.6) / .2, rot=-.06, rgb=FIRE3)
def s09(c): vgrad(c, 0, H, (50, 16, 30), (12, 4, 10)); c.rectangle(0, 1200, W, H); fl(c, (36, 20, 34))
def s09d(c, t, T):
    smoke(c, 540, 1100, t, a=.9, w=1000, rgb=(80, 50, 60))
    old_phone(c, 540, 1180, 330, ring=1.0, t=t)
    for k in range(3):
        q = (t * 1.3 + k / 3) % 1; c.new_path(); c.arc(540, 900, 200 + 300 * q, -2.4, -.7); st(c, (255, 220, 200), 6, .6 * (1 - q))
    flames(c, 0, W, 1520, 200, t, seed=4, a=.7)
    c.save(); c.translate(860, 380); c.rotate(.08); rrect(c, -170, -120, 340, 240, 30); fp(c, (12, 30, 36)); st(c, FIRE1, 5)
    text_center(c, "Calling…", 0, -30, 46, (220, 240, 240)); text_center(c, "DEX", 0, 60, 80, (255, 255, 255)); c.restore()
def s10(c):
    synth_sky(c, 1100); sun(c, 540, 1100, 230); skyline(c, 1100, 160, dim=.5, seed=6); vgrad(c, 1180, H, (40, 26, 50), (14, 8, 18)); c.rectangle(0, 1180, W, 12); fl(c, (90, 60, 120))
def s10d(c, t, T):
    pawnfront(c, 540, 1300, .9, burnt=1.0, sign=False)
    smoke(c, 540, 1000, t, a=.8, w=700, rgb=(90, 80, 100))
    for k, x in enumerate((150, 930)): silhouette(c, x, 1720, 190, "x", rim=(255, 210, 120)); c.rectangle(x - 120, 1460, 240, 30); fl(c, (40, 30, 30))
def s11(c): vgrad(c, 0, H, (34, 26, 40), (10, 8, 14)); ash_floor(c, 1500)
def s11d(c, t, T):
    safe(c, 560, 1560, 520, open_=1.0)
    glow(c, 560, 1100, 500, (255, 236, 200), .15)
    smoke(c, 540, 1300, t, a=.4, w=700, rgb=(110, 100, 120))
def s12(c): lamp_room(c, 540); c.rectangle(0, 1500, W, H); fl(c, (30, 20, 40))
def s12d(c, t, T):
    sh = 6 * math.sin(t * 70) if 0.3 < t < 1.3 else 0
    phone(c, 540 + sh, 900, 600, "6:02", "Saturday", [("DEX · now", "1 new message")] if t > .3 else [], rot=-.04, glow=TEAL)
def s13(c): vgrad(c, 0, H, (10, 22, 30), (4, 8, 12))
def s13d(c, t, T):
    rrect(c, 60, 140, W - 120, 1640, 70); fp(c, (12, 30, 36)); st(c, TEAL, 8)
    text_center(c, "DEX", 540, 300, 80, (255, 255, 255))
    rrect(c, 120, 640, 760, 170, 50); fl(c, (60, 70, 90))
    msg = "Don't look for me."; n = int(len(msg) * min(1, max(0, (t - .1) / .7)))
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(66); c.move_to(170, 750); c.set_source_rgb(1, 1, 1); c.show_text(msg[:n])
    c.select_font_face("Inter"); c.set_font_size(36); c.move_to(140, 870); c.set_source_rgba(.7, .8, .8, .8); c.show_text("Delivered 6:02")
def s14(c): lamp_room(c, 540)
def s14d(c, t, T):
    silhouette(c, 540, H + 80, 760, "nova", rim=PINK)
    chip_h(c, 540, 470, 150 + 40 * ease(t / T), a=ease((t - .4) / .8))
def s15(c): vgrad(c, 0, H, (30, 10, 30), (8, 4, 14)); skyline(c, 1480, 200, dim=.5, seed=6)
def s15d(c, t, T):
    end = T - 1.0
    smoke(c, 540, 1500, t, a=.6, w=1000)
    a = ease((t - .2) / 1.2)
    c.push_group(); holloway_hat(c, 540, 1560, 560, rim=(255, 90, 170), smile=ease((t - 1.8) / .6) * .9); c.pop_group_to_source(); c.paint_with_alpha(.3 + .7 * a)
    glow(c, 540, 800, 520, FIRE1, .22 * a)
    c.rectangle(0, 1540, W, H); fl(c, (18, 10, 24)); c.rectangle(0, 1540, W, 8); fl(c, FIRE1, .8)
    if t > end:
        k = min(1, (t - end) / .3); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .85 * k); c.fill()

def K(n): return f"{EPN}_{n}"
def sc(n, bg, d, cy, z, rain): return lambda: mk(bg, d, key=n, cy=cy, z=z, rain=rain)
C = 540
S = {
 K("00"): lambda: mk(lambda c: title_card(c, "PORT SOLACE", "SEASON 2 · EPISODE 7", "FIFTH STREET"), None, z=(1.0, 1.03, 540, 700), rain=0.3),
 K("01"): sc("01", s01, s01d, 1640, (1, 1.04, C, 900), 0),
 K("02"): sc("02", s02, s02d, 380, (1, 1.05, 600, 1100), 0),
 K("03"): sc("03", s03, s03d, 380, (1, 1.05, C, 1100), 0),
 K("04"): sc("04", s04, s04d, 560, (1, 1.04, C, 1300), .6),
 K("05"): sc("05", s05, s05d, 1660, (1, 1.05, C, 900), 0),
 K("06"): sc("06", s06, s06d, 1620, (1, 1.07, C, 1000), .3),
 K("07"): sc("07", s07, s07d, 1720, (1, 1.04, C, 900), .2),
 K("08"): sc("08", s08, s08d, 380, (1, 1.05, C, 1100), .2),
 K("09"): sc("09", s09, s09d, 1720, (1, 1.05, C, 1000), 0),
 K("10"): sc("10", s10, s10d, 380, (1, 1.05, C, 1200), .2),
 K("11"): sc("11", s11, s11d, 380, (1, 1.06, C, 1200), 0),
 K("12"): sc("12", s12, s12d, 1660, (1, 1.05, C, 900), 0),
 K("13"): sc("13", s13, s13d, 1300, (1, 1.04, C, 800), 0),
 K("14"): sc("14", s14, s14d, 900, (1, 1.06, C, 1300), .2),
 K("15"): sc("15", s15, s15d, 1740, (1, 1.10, C, 900), .4),
 K("99"): lambda: mk(lambda c: end_card_synth(c, 8, "SECOND BOOK"), None, z=(1.0, 1.02, 540, 960), rain=0.3),
}
Z = {K(n): .05 for n in ("01", "02", "03", "05", "09", "11", "12", "13", "14")}
SOUND = {"rain_default": 0.35, "waves_default": 0.0, "drone": 0.75, "rain": Z, "waves": {},
         "hits": [(K("00"), 0.2, 40, 0.5, 2, "thud"), (K("01"), 1.2, 60, 0.5, 4, "thud"), (K("03"), 1.4, 60, 0.5, 4, "thud"), (K("05"), 0.5, 880, 0.1, 5, "bell"),
                  (K("06"), 0.1, 0, 0.3, 0, "whoosh"), (K("07"), 2.0, 0, 0.3, 0, "whoosh"), (K("07"), 2.6, 45, 0.7, 3, "thud"), (K("08"), 2.6, 70, 0.5, 5, "thud"),
                  (K("09"), 0.2, 1320, 0.08, 5, "bell"), (K("09"), 1.4, 1320, 0.08, 5, "bell"), (K("09"), 2.6, 1320, 0.08, 5, "bell"),
                  (K("12"), 0.3, 880, 0.1, 5, "bell"), (K("13"), 0.1, 50, 0.6, 3, "thud"), (K("15"), 0.3, 40, 0.8, 2, "thud"), (K("15"), DUR[K("15")] - 1.0, 50, 0.8, 3, "thud"), (K("99"), 0.1, 40, 0.5, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=sys.argv[2:] and [K(n) for n in sys.argv[2:]], name=f"sheet_{EPN}", at=(0.3, 0.8))
    else: print(sum(DUR.values())); render_episode(EPN, S, DUR, "Port Solace S2 Ep7 - Fifth Street.mp4", SOUND)
