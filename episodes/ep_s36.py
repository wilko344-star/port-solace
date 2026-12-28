import sys, json; sys.path.insert(0, "/home/claude/ep")
from style2 import *
import ep_s24 as E4
from ep_s24 import glow, AMBER, holloway_hat
from ep_s23 import harbour_bg, dock, fog_band, ship
from ep_s25 import st, fl, fp, GOLD, TWO
from ep_s28 import anton, BULB
from ep_s31 import RED
from ep_s32 import padlock, interior, oil_lamp
from ep_s34 import crates, lamp_post
from ep_s35 import father

EPN = "s36"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = {
 "01": "Friday. 11:50. Berth nine.",
 "02": "Where the Serenity used to sleep. Where all of this began.",
 "03": "At midnight, a ship slid in. No lights. No name.",
 "04": "The crane lowered one container onto the quay. Just one.",
 "05": "A man with a walking stick was waiting for it. Daniel Calloway.",
 "06": "Dex was on his feet before I could stop him. “Dad?”",
 "07": "His father didn't even turn round. “You got my message, son.”",
 "08": "He tapped the doors with his stick. “Friday was never a delivery. It's a collection.”",
 "09": "The label on the door said: 1 passenger. Dexter Calloway.",
 "10": "Then the torches came. Every crew in Port Solace. 90k. Alive.",
 "11": "Daniel swung the doors open. “Get in. Both of you. It's the only way out.”",
 "12": "Dex took my hand. And we stepped into the dark.",
 "13": "But the container wasn't empty.",
 "14": "A lamp clicked on. Someone was sitting on a crate. Waiting.",
 "15": "Wide-brim hat. Red tie. That smile.",
 "16": "“Right on time,” said Ray Holloway. And the doors slammed shut behind us.",
}
PAD = {"01": .8, "02": .6, "03": .7, "04": .6, "06": .6, "07": .7, "08": .7, "09": 1.0, "10": .7, "11": .6, "12": .8, "13": 1.0, "14": .8, "15": 1.0, "16": 3.0}
DUR = {f"{EPN}_00": 3.0}
for k in sorted(CAPT): DUR[f"{EPN}_{k}"] = VO[f"{EPN}_{k}"] + PAD.get(k, 0.45)
DUR[f"{EPN}_99"] = 4.0
E4.CAPT = CAPT; mk = E4.mk
BOX = (150, 40, 50)  # the Friday container: dull red

# ---------- props ----------
def berth_sign(c, x, y, s, a=1.0):
    c.rectangle(x - 10, y, 20, 1640 - y); fl(c, (20, 16, 28))
    rrect(c, x - 1.1 * s, y - .9 * s, 2.2 * s, 1.0 * s, .12 * s); fp(c, (14, 10, 26)); st(c, TEAL, max(3, s * .04), a)
    glow(c, x, y - .4 * s, 1.6 * s, TEAL, .18 * a)
    anton(c, "BERTH 9", x, y - .16 * s, .62 * s, (210, 255, 250))

def yacht_ghost(c, x, y, s, a):
    c.push_group()
    c.move_to(x - s, y); c.line_to(x + 1.1 * s, y); c.line_to(x + .85 * s, y + .22 * s); c.line_to(x - .8 * s, y + .22 * s); c.close_path(); st(c, PINK, 4)
    c.move_to(x - .5 * s, y); c.line_to(x - .3 * s, y - .3 * s); c.line_to(x + .5 * s, y - .3 * s); c.line_to(x + .7 * s, y); st(c, PINK, 4)
    c.move_to(x, y - .3 * s); c.line_to(x, y - 1.3 * s); st(c, PINK, 3)
    c.select_font_face("Inter", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); c.set_font_size(.16 * s)
    c.move_to(x - .55 * s, y + .16 * s); c.set_source_rgb(*col(PINK)); c.show_text("SERENITY")
    c.pop_group_to_source(); c.paint_with_alpha(a)

def crane(c, cx=540, top=140):
    for lx in (cx - 430, cx + 430):
        c.move_to(lx - 30, 1640); c.line_to(lx - 14, top); c.line_to(lx + 14, top); c.line_to(lx + 30, 1640); c.close_path(); fp(c, (16, 12, 24)); st(c, (240, 160, 40), 3, .5)
    c.rectangle(cx - 520, top - 60, 1040, 70); fp(c, (16, 12, 24)); st(c, (240, 160, 40), 3, .6)
    for k in range(14):
        x = cx - 500 + k * 75; c.move_to(x, top - 55); c.line_to(x + 37, top + 5); c.line_to(x + 75, top - 55); st(c, (240, 160, 40), 2, .3)

def box_side(c, x, y, w, h, a=1.0):
    """Container seen side-on; (x, y) = bottom-left."""
    c.rectangle(x, y - h, w, h); fp(c, tuple(int(v * .5) for v in BOX)); st(c, TEAL, 3, .5 * a)
    for k in range(1, 20):
        xx = x + k * w / 20; c.move_to(xx, y - h + 8); c.line_to(xx, y - 8); st(c, (0, 0, 0), 2, .3)

def box_doors(c, gap=0.0, x0=140, y0=360, w=800, h=1260, label=1.0, dark_in=0.0, glowin=0.0):
    """End doors of the Friday container. gap 0..1 = doors swung open (dark inside)."""
    if gap > 0:
        g = w / 2 * gap
        c.rectangle(x0 + w / 2 - g, y0, 2 * g, h); fl(c, (2, 1, 4))
        if glowin > 0: glow(c, x0 + w / 2, y0 + h * .7, 380, AMBER, .3 * glowin)
    for side in (-1, 1):
        c.save()
        if side < 0: c.rectangle(0, 0, x0 + w / 2 - w / 2 * gap, H)
        else: c.rectangle(x0 + w / 2 + w / 2 * gap, 0, W, H)
        c.clip()
        sx = x0 if side < 0 else x0 + w / 2
        off = (-1 if side < 0 else 1) * w / 2 * gap * 1.02
        c.rectangle(sx + off, y0, w / 2, h); fl(c, tuple(int(v * .42) for v in BOX)); st(c, TEAL, 4, .5)
        for k in range(1, 12):
            x = sx + off + k * w / 24; c.move_to(x, y0 + 30); c.line_to(x, y0 + h - 30); st(c, (0, 0, 0), 3, .25)
        for bx in ((.3, .42) if side < 0 else (.58, .7)):
            xx = x0 + w * bx + off; c.move_to(xx, y0 + 20); c.line_to(xx, y0 + h - 20); st(c, (120, 130, 140), 10, .7)
            rrect(c, xx - 18, y0 + h * .55, 36, 70, 8); fl(c, (90, 96, 104))
        c.restore()
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(46)
    if gap < .05:
        c.move_to(x0 + 50, y0 + 90); c.set_source_rgba(.9, .85, .85, .55); c.show_text("PSCU 900001 · F")
        if label > 0: label_card(c, x0 + w * .25, y0 + h * .3, 300, a=label)
    c.rectangle(0, y0 + h, W, H - y0 - h); fl(c, (12, 8, 16), .6)

def label_card(c, x, y, w, a=1.0, big=False, name=1.0, circle=0.0):
    h = w * .62
    c.push_group()
    c.rectangle(x - w / 2, y - h / 2, w, h); fl(c, (236, 228, 206)); st(c, (40, 30, 30), 3)
    ink = (40, 26, 40)
    text_center(c, "CONSIGNMENT", x, y - h * .3, w * .085, ink)
    text_center(c, "BERTH 9 · FRIDAY 00:00", x, y - h * .14, w * .06, ink)
    c.rectangle(x - w * .42, y - h * .07, w * .84, 3); fl(c, ink)
    text_center(c, "CONTENTS:", x, y + h * .03, w * .055, ink)
    text_center(c, "1 PASSENGER", x, y + h * .22, w * .09, ink)
    if name > 0:
        c.push_group(); text_center(c, "DEXTER CALLOWAY", x, y + h * .4, w * .085, RED); c.pop_group_to_source(); c.paint_with_alpha(min(1, name))
    if circle > 0:
        k = min(1, circle); c.new_path(); c.save(); c.translate(x, y + h * .4); c.scale(3.2, .55); c.arc(0, 0, w * .16, -1.6, -1.6 + TWO * k); c.restore(); st(c, PINK, w * .012)
    c.pop_group_to_source(); c.paint_with_alpha(a)

def torch(c, x, y, s, ang, a=1.0):
    """A torch beam pointing at angle ang (radians) from (x, y)."""
    L = 700 * s
    c.move_to(x, y); c.line_to(x + L * math.cos(ang - .14), y + L * math.sin(ang - .14)); c.line_to(x + L * math.cos(ang + .14), y + L * math.sin(ang + .14)); c.close_path()
    g = cairo.RadialGradient(x, y, 0, x, y, L); g.add_color_stop_rgba(0, 1, .95, .8, .35 * a); g.add_color_stop_rgba(1, 1, .95, .8, 0); c.set_source(g); c.fill()
    c.new_path(); c.arc(x, y, 12 * s, 0, TWO); fl(c, (255, 250, 230), a)
    glow(c, x, y, 50 * s, (255, 240, 200), .5 * a)

def quay(c):
    harbour_bg(c, 1150); dock(c, 1640)

def holding(c, x1, x2, y):
    c.move_to(x1, y); c.curve_to(x1 + 40, y + 30, x2 - 40, y + 30, x2, y); st(c, (255, 255, 255), 10, .85)

# ---------- scenes ----------
def s01(c):
    quay(c); berth_sign(c, 780, 980, 200)
    crates(c, H)
def s01d(c, t, T):
    silhouette(c, 300, 1960, 240, "nova", rim=PINK); silhouette(c, 620, 1980, 220, "dex", rim=TEAL)
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(70)
    c.move_to(110, 640); c.set_source_rgba(1, .4, .55, .9); c.show_text("FRI  11:50")
    fog_band(c, t, 1550, .2)
def s02(c): quay(c); berth_sign(c, 780, 980, 200)
def s02d(c, t, T):
    yacht_ghost(c, 420, 1380, 300, .65 * ease(t / 1.2) * (.85 + .15 * math.sin(t * 3)))
    fog_band(c, t, 1450, .25)
def s03(c): harbour_bg(c, 1150)
def s03d(c, t, T):
    ship(c, 1500 - 1000 * ease(t / T), 1300, 460); fog_band(c, t, 1300, .3)
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(70)
    c.move_to(110, 640); c.set_source_rgba(1, .4, .55, .9); c.show_text("00:00")
def s04(c): quay(c); crane(c)
def s04d(c, t, T):
    p = ease(t / (T * .8)); by = 700 + 940 * p
    c.move_to(540, 150); c.line_to(540, by - 300); st(c, (180, 180, 190), 5)
    c.move_to(540, by - 300); c.line_to(300, by - 260); c.move_to(540, by - 300); c.line_to(780, by - 260); st(c, (180, 180, 190), 3)
    box_side(c, 290, by, 500, 260)
    if p > .98: glow(c, 540, 1640, 300, AMBER, .1)
def s05(c): quay(c); box_side(c, 140, 1640, 640, 330); lamp_post(c, 980, 1640)
def s05d(c, t, T):
    father(c, 880, 1560, 125)
    fog_band(c, t, 1580, .2)
def s06(c): s05(c); crates(c, H)
def s06d(c, t, T):
    father(c, 880, 1560, 125)
    p = ease((t - .4) / 1.0)
    silhouette(c, 200, 1980, 220, "nova", rim=PINK)
    silhouette(c, 520, 1980 - 220 * p, 200, "dex", rim=TEAL)
def s07(c): quay(c); box_side(c, 60, 1640, 560, 330); lamp_post(c, 1000, 1640)
def s07d(c, t, T):
    father(c, 800, 1560, 110)
    p = ease(t / T)
    silhouette(c, 260 + 60 * p, 1990, 240, "dex", rim=TEAL)
def s08(c): vgrad(c, 0, H, (14, 8, 20), (4, 2, 8)); box_doors(c, label=1.0, y0=520, h=1150)
def s08d(c, t, T):
    k = 0
    for tap in (1.0, 1.5, 2.0):
        if t > tap: k = max(k, 1 - min(1, (t - tap) / .25))
    ang = .55 - .12 * k
    c.move_to(1000, 1540); c.line_to(1000 + 520 * math.cos(math.pi + ang), 1560 + 520 * math.sin(math.pi + ang)); st(c, (150, 110, 70), 16)
    if k > .5: glow(c, 1000 + 520 * math.cos(math.pi + ang), 1540 + 520 * math.sin(math.pi + ang), 60, (255, 255, 255), .3)
def s09(c): vgrad(c, 0, H, (30, 16, 30), (6, 4, 10)); glow(c, 540, 820, 700, (200, 30, 45), .14)
def s09d(c, t, T):
    s = 1 + .04 * ease(t / T)
    c.save(); c.translate(540, 840); c.scale(s, s); c.translate(-540, -840)
    label_card(c, 540, 840, 860, name=ease((t - 1.6) / .5), circle=(t - 2.4) / .7); c.restore()
def s10(c): quay(c); box_side(c, 260, 1640, 560, 330)
def s10d(c, t, T):
    for k, (x0, y, ang) in enumerate([(-60, 1500, -.15), (1140, 1460, math.pi + .12), (-40, 1720, -.3), (1120, 1760, math.pi + .3), (200, 1260, .3), (900, 1250, math.pi - .3)]):
        p = ease((t - k * .35) / 2.5)
        if p <= 0: continue
        x = x0 + (160 if x0 < 540 else -160) * p
        torch(c, x, y, .8, ang, a=p)
    fog_band(c, t, 1500, .2)
def s11(c): vgrad(c, 0, H, (14, 8, 20), (4, 2, 8))
def s11d(c, t, T):
    box_doors(c, gap=ease((t - .4) / 1.2) * .8, y0=300, h=1200)
    father(c, 880, 1500, 130, stick=False)
def s12(c): vgrad(c, 0, H, (14, 8, 20), (4, 2, 8))
def s12d(c, t, T):
    box_doors(c, gap=.8, y0=300, h=1200)
    p = ease(t / T)
    sc_ = 1 - .35 * p; cy = 1940 - 260 * p
    silhouette(c, 540 - 170 * sc_, cy, 230 * sc_, "nova", rim=PINK)
    silhouette(c, 540 + 170 * sc_, cy, 230 * sc_, "dex", rim=TEAL)
    holding(c, 540 - 170 * sc_ + 160 * sc_, 540 + 170 * sc_ - 160 * sc_, cy - 60 * sc_)
    if t > T - .8:
        k = (t - (T - .8)) / .8; c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .9 * k); c.fill()
def s13(c): vgrad(c, 0, H, (4, 2, 6), (0, 0, 0))
def s13d(c, t, T):
    a = .25 + .15 * math.sin(t * 2)
    for sg in (-1, 1):  # two faint eyes of reflected light: something there
        pass
    c.new_path(); c.arc(540, 1160, 60, 0, TWO); fl(c, (255, 255, 255), 0)
    glow(c, 540, 1300, 500, (60, 40, 80), a)
def s14(c): interior(c, lamp=0.0)
def s14d(c, t, T):
    on = 1.0 if t > .5 else 0.0
    if on < 1:
        c.rectangle(0, 0, W, H); fl(c, (0, 0, 0), .85); return
    c.rectangle(540, 1360, 300, 140); fp(c, (70, 44, 30)); st(c, (30, 18, 12), 3)
    holloway_hat(c, 690, 1380, 210, rim=PINK)
    oil_lamp(c, 300, 1420, 130, a=1.0)
def s15(c): vgrad(c, 0, H, (26, 14, 20), (6, 4, 8)); glow(c, 300, 1500, 900, AMBER, .25)
def s15d(c, t, T):
    holloway_hat(c, 540, 1900, 520, rim=PINK, smile=ease((t - 1.4) / .5))
def s16(c): s15(c)
def s16d(c, t, T):
    holloway_hat(c, 540, 1900, 520, rim=PINK, smile=1.0)
    sl = VO[K("16")] - .5
    if t > sl:
        k = ease((t - sl) / .25)
        c.rectangle(0, 0, W / 2 * k, H); fl(c, (40, 10, 16)); c.rectangle(W - W / 2 * k, 0, W / 2 * k, H); fl(c, (40, 10, 16))
        if k >= 1: c.rectangle(0, 0, W, H); fl(c, (0, 0, 0), min(1, (t - sl - .3) / .3))
DUR_FIX = None

def K(n): return f"{EPN}_{n}"
def sc(n, bg, d, cy, z, rain): return lambda: mk(bg, d, key=n, cy=cy, z=z, rain=rain)
C = 540
S = {
 K("00"): lambda: mk(lambda c: title_card(c, "PORT SOLACE", "SEASON 3 · EPISODE 6", "FRIDAY"), None, z=(1.0, 1.03, 540, 700), rain=0.3),
 K("01"): sc("01", s01, s01d, 380, (1, 1.04, C, 1300), .3),
 K("02"): sc("02", s02, s02d, 380, (1, 1.04, C, 1300), .3),
 K("03"): sc("03", s03, s03d, 380, (1, 1.04, C, 1300), .3),
 K("04"): sc("04", s04, s04d, 380, (1, 1.03, C, 1100), .3),
 K("05"): sc("05", s05, s05d, 380, (1, 1.04, C, 1300), .3),
 K("06"): sc("06", s06, s06d, 380, (1, 1.04, C, 1400), .3),
 K("07"): sc("07", s07, s07d, 380, (1, 1.04, C, 1400), .3),
 K("08"): sc("08", s08, s08d, 380, (1, 1.03, C, 900), .2),
 K("09"): sc("09", s09, s09d, 1650, (1, 1.03, C, 900), 0),
 K("10"): sc("10", s10, s10d, 380, (1, 1.04, C, 1400), .3),
 K("11"): sc("11", s11, s11d, 1700, (1, 1.03, C, 900), .2),
 K("12"): sc("12", s12, s12d, 380, (1, 1.05, C, 1100), .2),
 K("13"): sc("13", s13, s13d, 960, (1, 1.0, C, 960), 0),
 K("14"): sc("14", s14, s14d, 380, (1, 1.04, C, 1300), 0),
 K("15"): sc("15", s15, s15d, 380, (1, 1.04, C, 1100), 0),
 K("16"): sc("16", s16, s16d, 380, (1, 1.0, C, 1100), 0),
 K("99"): lambda: mk(lambda c: end_card_synth(c, 7, "LOCKED IN"), None, z=(1.0, 1.02, 540, 960), rain=0.3),
}
Z = {K(n): .05 for n in ("08", "09", "11", "12", "13", "14", "15", "16")}
SOUND = {"rain_default": 0.35, "waves_default": 0.0, "drone": 0.75, "rain": Z, "waves": {K("01"): .3, K("02"): .3, K("03"): .4, K("05"): .3},
         "hits": [(K("00"), 0.2, 40, 0.5, 2, "thud"),
                  (K("01"), 0.4, 40, 0.6, 2.5, "thud"), (K("03"), 0.3, 0, 0.3, 0, "whoosh"),
                  (K("04"), DUR[K("04")] * .8, 45, 0.7, 3, "thud"), (K("05"), 0.3, 35, 0.6, 2, "thud"),
                  (K("06"), 0.4, 0, 0.3, 0, "whoosh"), (K("08"), 1.0, 50, 0.4, 4, "thud"), (K("08"), 1.5, 50, 0.4, 4, "thud"), (K("08"), 2.0, 50, 0.4, 4, "thud"),
                  (K("09"), 1.6, 40, 0.6, 2.5, "thud"), (K("10"), 0.2, 0, 0.4, 0, "whoosh"),
                  (K("11"), 0.4, 0, 0.4, 0, "whoosh"), (K("13"), 0.2, 35, 0.6, 2, "thud"),
                  (K("14"), 0.5, 45, 0.6, 3, "thud"), (K("15"), 1.4, 35, 0.8, 2, "thud"),
                  (K("16"), VO[K("16")] - .5, 30, 1.0, 1.5, "thud"), (K("16"), VO[K("16")] - .35, 50, 0.9, 3, "thud"), (K("99"), 0.1, 40, 0.5, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=sys.argv[2:] and [K(n) for n in sys.argv[2:]], name=f"sheet_{EPN}", at=(0.3, 0.85))
    else: print(sum(DUR.values())); render_episode(EPN, S, DUR, "Port Solace S3 Ep6 - Friday.mp4", SOUND)
