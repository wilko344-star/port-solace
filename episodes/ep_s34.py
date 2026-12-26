import sys, json; sys.path.insert(0, "/home/claude/ep")
from style2 import *
import ep_s24 as E4
from ep_s24 import glow, AMBER, holloway_hat
from ep_s23 import harbour_bg, dock, fog_band
from ep_s25 import st, fl, fp, GOLD, TWO, locket, delia
from ep_s28 import anton, bulb_room, table, black_book, open_book, BULB
from ep_s29 import PAPER, INK
from ep_s30 import envelope
from ep_s31 import RED
from ep_s33 import bank_slip, bounty, garage

EPN = "s34"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = {
 "01": "90k. Paid in on Monday. The same price as the bounty on Dex.",
 "02": "“Your mother's selling you, Dex,” said Nova.",
 "03": "Dex shook his head. “She left me on that pier to keep me safe.”",
 "04": "Cash means someone carries it in. So we watched the Port Authority.",
 "05": "All night. In the car. Across the street.",
 "06": "At 3:02, the side door opened. A woman in a high collar, with a briefcase.",
 "07": "Delia Kane.",
 "08": "We followed her to the old fish market on Pier Two. One lamp. Nobody else.",
 "09": "She opened the briefcase. The second Black Book.",
 "10": "She tore out a page... and waited.",
 "11": "A car rolled up, no lights. The buyer handed her a thick envelope.",
 "12": "“She's selling pages,” Nova whispered. “One at a time.”",
 "13": "“Or she's buying me back,” said Dex.",
 "14": "Then the buyer stepped into the lamplight...",
 "15": "...and touched the brim of a wide-brim hat.",
}
PAD = {"01": .6, "02": .6, "03": .7, "05": .7, "06": .7, "07": 1.1, "09": .8, "10": 1.0, "11": .6, "13": .9, "14": .8, "15": 2.8}
DUR = {f"{EPN}_00": 3.0}
for k in sorted(CAPT): DUR[f"{EPN}_{k}"] = VO[f"{EPN}_{k}"] + PAD.get(k, 0.45)
DUR[f"{EPN}_99"] = 4.0
E4.CAPT = CAPT; mk = E4.mk
SHADOW = (90, 40, 70)

# ---------- props ----------
def port_authority(c, door=0.0, base=1560):
    """Port Authority building at night: wide block, clock, sign, a side door that can open."""
    vgrad(c, 0, H, (14, 8, 28), (30, 12, 44)); skyline(c, 700, 200, dim=.4, seed=9)
    c.rectangle(60, 640, 960, base - 640); fp(c, (30, 22, 46)); st(c, TEAL, 4, .6)
    c.move_to(30, 640); c.line_to(540, 470); c.line_to(1050, 640); c.close_path(); fp(c, (24, 16, 38)); st(c, TEAL, 4, .6)
    c.new_path(); c.arc(540, 575, 50, 0, TWO); fp(c, (230, 220, 190)); st(c, (0, 0, 0), 3)
    c.move_to(540, 575); c.line_to(540, 540); c.move_to(540, 575); c.line_to(565, 585); st(c, (20, 20, 20), 4)
    for row in range(3):
        for k in range(6):
            x = 110 + k * 150; y = 860 + row * 200
            c.rectangle(x, y, 90, 120); fp(c, (12, 8, 20) if (row * 6 + k) % 7 else (255, 200, 120)); st(c, TEAL, 2, .4)
    rrect(c, 200, 690, 680, 110, 16); fp(c, (16, 10, 28)); st(c, PINK, 5, .9)
    anton(c, "PORT AUTHORITY", 540, 772, 74, (255, 220, 236))
    # main doors (shut) and the side door on the right
    c.rectangle(440, base - 240, 200, 240); fp(c, (14, 8, 20)); st(c, TEAL, 3, .5)
    dx, dw, dh = 860, 110, 210
    c.rectangle(dx, base - dh, dw, dh); fl(c, (8, 5, 12))
    if door > 0:
        glow(c, dx + dw / 2, base - dh / 2, 260, BULB, .35 * door)
        c.rectangle(dx, base - dh, dw * door, dh); fl(c, BULB, .9)
    c.rectangle(dx, base - dh, dw, dh); st(c, AMBER, 3, .7)
    c.rectangle(0, base, W, H - base); fl(c, (14, 8, 18)); c.rectangle(0, base, W, 4); fl(c, PINK, .3)

def briefcase(c, x, y, s, a=1.0):
    rrect(c, x - .5 * s, y - .34 * s, s, .68 * s, .06 * s); fp(c, (40, 22, 30), a); st(c, GOLD, max(2, s * .03), a)
    c.new_path(); c.arc(x, y - .34 * s, .14 * s, math.pi, TWO); st(c, GOLD, max(2, s * .04), a)
    c.rectangle(x - .06 * s, y - .3 * s, .12 * s, .08 * s); fl(c, GOLD, a)

def open_case(c, x, y, w):
    """Briefcase from above, lid up behind, gold clasps."""
    h = w * .62
    c.move_to(x - w / 2, y - h / 2); c.line_to(x - w / 2 + 30, y - h / 2 - h * .7); c.line_to(x + w / 2 - 30, y - h / 2 - h * .7); c.line_to(x + w / 2, y - h / 2); c.close_path()
    fp(c, (52, 28, 36)); st(c, GOLD, 3, .8)
    c.rectangle(x - w / 2, y - h / 2, w, h); fp(c, (40, 22, 30)); st(c, GOLD, 4)
    c.rectangle(x - w / 2 + 20, y - h / 2 + 20, w - 40, h - 40); fl(c, (90, 20, 40), .8)
    for sg in (-1, 1): c.rectangle(x + sg * w * .3 - 14, y - h / 2 - 8, 28, 20); fl(c, GOLD)

def car_inside(c):
    """Front seats from behind: windscreen onto the Port Authority, dashboard clock."""
    vgrad(c, 0, H, (8, 6, 16), (4, 2, 8))
    c.save(); rrect(c, 60, 260, 960, 900, 60); c.clip()
    c.translate(60, 260); c.scale(960 / W, 900 / H * 1.35); c.translate(0, -420)
    port_authority(c)
    c.restore()
    c.set_source_rgb(*col((8, 6, 16))); c.set_line_width(46); rrect(c, 60, 260, 960, 900, 60); c.stroke()
    c.rectangle(0, 1160, W, H - 1160); fl(c, (12, 8, 20)); c.rectangle(0, 1160, W, 6); fl(c, TEAL, .4)
    # rear-view mirror
    rrect(c, 440, 300, 200, 60, 20); fp(c, (20, 14, 30)); st(c, TEAL, 2, .6)

def dash_clock(c, x, y, txt):
    rrect(c, x - 150, y - 60, 300, 120, 20); fp(c, (6, 14, 18)); st(c, TEAL, 3, .8)
    anton(c, txt, x, y + 36, 96, (120, 255, 230))

def fish_market(c, lamp=1.0):
    harbour_bg(c, 1150); dock(c, 1640)
    x0, w, top = 140, 800, 860
    c.move_to(x0 - 30, top); c.line_to(x0 + w / 2, top - 180); c.line_to(x0 + w + 30, top); c.close_path(); fp(c, (24, 14, 34)); st(c, TEAL, 4, .6)
    c.rectangle(x0, top, w, 1640 - top); fp(c, (36, 22, 48)); st(c, TEAL, 4, .6)
    for k in range(1, 8): c.move_to(x0 + k * w / 8, top); c.line_to(x0 + k * w / 8, 1640); st(c, (20, 12, 28), 3)
    c.rectangle(x0 + 260, 1290, 280, 350); fl(c, (8, 5, 12))
    rrect(c, x0 + 140, top + 40, 520, 90, 10); fp(c, (16, 8, 28)); st(c, PINK, 4)
    anton(c, "FISH MARKET · PIER 2", x0 + w / 2, top + 108, 56, (255, 200, 225))
    lamp_post(c, 860, 1640, lamp)

def lamp_post(c, x, base, on=1.0, h=760):
    c.rectangle(x - 8, base - h, 16, h); fl(c, (20, 16, 28))
    c.move_to(x, base - h); c.line_to(x - 70, base - h); st(c, (20, 16, 28), 12)
    if on > 0:
        c.move_to(x - 90, base - h + 20); c.line_to(x - 50, base - h + 20); c.line_to(x + 200, base); c.line_to(x - 340, base); c.close_path()
        g = cairo.LinearGradient(0, base - h, 0, base); g.add_color_stop_rgba(0, 1, .88, .6, .3 * on); g.add_color_stop_rgba(1, 1, .88, .6, .03); c.set_source(g); c.fill()
        glow(c, x - 70, base - h + 14, 120, BULB, .6 * on)
    c.new_path(); c.arc(x - 70, base - h + 14, 18, 0, TWO); fl(c, (255, 246, 214) if on > 0 else (60, 50, 60))

def hand(c, x, y, s, rim, flip=1, a=1.0):
    c.save(); c.translate(x, y); c.scale(flip, 1)
    c.move_to(-1.4 * s, -.2 * s); c.line_to(-.4 * s, -.24 * s); c.line_to(-.4 * s, .24 * s); c.line_to(-1.4 * s, .2 * s); c.close_path(); fp(c, (16, 10, 26), a); st(c, rim, 3, a)  # sleeve
    rrect(c, -.42 * s, -.22 * s, .62 * s, .44 * s, .16 * s); fp(c, (22, 14, 30), a); st(c, rim, 3, a)
    rrect(c, -.1 * s, -.34 * s, .42 * s, .16 * s, .08 * s); fp(c, (22, 14, 30), a); st(c, rim, 3, a)  # thumb
    c.restore()

def crates(c, y):
    for k, (x, w, h) in enumerate([(-20, 360, 300), (300, 300, 220), (700, 400, 330)]):
        c.rectangle(x, y - h, w, h); fp(c, (50, 32, 30)); st(c, (110, 80, 60), 4)
        c.move_to(x, y - h); c.line_to(x + w, y); c.move_to(x + w, y - h); c.line_to(x, y); st(c, (30, 18, 18), 6, .7)

def torn_page(c, x, y, w, rot=0.0, a=1.0):
    h = w * 1.3; c.save(); c.translate(x, y); c.rotate(rot); c.push_group()
    c.move_to(-w / 2, -h / 2)
    for k in range(17): c.line_to(-w / 2 + (k % 2) * 18, -h / 2 + k * h / 16)
    c.line_to(w / 2, h / 2); c.line_to(w / 2, -h / 2); c.close_path()
    c.new_path(); c.move_to(-w / 2, -h / 2)
    for k in range(17): c.line_to(-w / 2 + (k % 2) * 18, -h / 2 + k * h / 16)
    c.line_to(w / 2, h / 2); c.line_to(w / 2, -h / 2); c.close_path(); fp(c, (232, 214, 170)); st(c, (120, 90, 60), 2)
    for k in range(7):
        yy = -h / 2 + 60 + k * (h - 90) / 7
        c.rectangle(-w / 2 + 40, yy - 14, w * .5, 14); fl(c, (60, 44, 40), .4)
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

# ---------- scenes ----------
def s01(c): vgrad(c, 0, H, (22, 12, 36), (6, 4, 14)); glow(c, 540, 800, 760, TEAL, .12)
def s01d(c, t, T):
    bank_slip(c, 540, 600, 820, rot=-.04, rows=4, paid=1.0, circle=(t - .6) / .7)
    p = ease((t - 2.4) / .6)
    if p > 0: bounty(c, 540 + 500 * (1 - p), 1180, 380, t=t, text=1.0, rot=.05)
def s02(c): garage(c)
def s02d(c, t, T):
    silhouette(c, 300, 2000, 360, "nova", rim=PINK)
    silhouette(c, 820, 2000, 300, "dex", rim=TEAL)
def s03(c): vgrad(c, 0, H, (26, 12, 40), (6, 4, 14)); glow(c, 540, 1300, 800, TEAL, .12)
def s03d(c, t, T):
    silhouette(c, 540, 2000, 520, "dex", rim=TEAL)
    c.save(); c.translate(850, 1580); c.rotate(.15 * math.sin(t * 1.6)); c.scale(.42, .42); locket(c, 0, 0, 245, .3 + .2 * math.sin(t * 1.6)); c.restore()
def s04(c): port_authority(c)
def s04d(c, t, T):
    p = ease(t / 1.5)
    car_back(c, 300 + 40 * (1 - p), 1880, 460)
def s05(c): car_inside(c)
def s05d(c, t, T):
    times = ["11:58", "12:40", "1:15", "2:07", "2:51", "3:01"]
    k = min(len(times) - 1, int(t / (T / len(times))))
    dash_clock(c, 540, 1300, times[k])
    silhouette(c, 250, 2000, 330, "nova", rim=PINK); silhouette(c, 830, 2000, 300, "dex", rim=TEAL)
def s06(c): port_authority(c)
def s06d(c, t, T):
    o = ease((t - .4) / .6)
    port_authority_door(c, o)
    p = ease((t - 1.6) / 2.4)
    if p > 0:
        x = 915 - 260 * p
        delia(c, x, 1560, 70, a=min(1, p * 3))
        briefcase(c, x + 70, 1540, 46, a=min(1, p * 3))
    phone_time(c, 540, 300)
def phone_time(c, x, y):
    rrect(c, x - 200, y - 90, 400, 180, 30); fp(c, (8, 18, 24), .9); st(c, TEAL, 4, .9)
    anton(c, "3:02", x, y + 56, 150, (220, 245, 245))
def port_authority_door(c, o, base=1560):
    dx, dw, dh = 860, 110, 210
    glow(c, dx + dw / 2, base - dh / 2, 300, BULB, .4 * o)
    c.rectangle(dx, base - dh, dw * o, dh); fl(c, BULB, .9 * o)
def s07(c): vgrad(c, 0, H, (30, 14, 46), (6, 4, 14)); glow(c, 540, 1400, 800, GOLD, .16)
def s07d(c, t, T):
    delia(c, 540, 2010, 500, eyes=ease((t - .6) / .5) * .8)
def s08(c): fish_market(c)
def s08d(c, t, T):
    p = ease(t / T)
    x = 300 + 380 * p
    delia(c, x, 1640 + 4 * math.sin(t * 6), 90)
    briefcase(c, x + 90, 1610, 56)
    fog_band(c, t, 1600, .2)
def s09(c): bulb_room(c, x=540, floor=1500); table(c, 1420)
def s09d(c, t, T):
    open_case(c, 540, 1320, 600)
    p = ease((t - .8) / .9)
    black_book(c, 540, 1250 - 120 * p, 260, label="B", glow_a=p, rot=-.03)
def s10(c): vgrad(c, 0, H, (26, 16, 30), (8, 5, 12)); glow(c, 540, 900, 700, BULB, .2)
def s10d(c, t, T):
    k = ease((t - .5) / 1.2)
    open_book(c, 540, 900, 860, torn=0.0 if k < 1 else 1.0, names=True)
    if k > 0:
        torn_page(c, 760 + 120 * k, 900 - 260 * k, 360, rot=.25 * k)
def s11(c): vgrad(c, 0, H, (16, 10, 24), (4, 2, 8)); glow(c, 540, 760, 640, BULB, .22)
def s11d(c, t, T):
    # headlights off: a car shape gliding to a stop in the dark at the back
    p = ease(t / 1.4)
    c.move_to(1100 - 500 * p, 620); c.line_to(1160 - 500 * p, 520); c.line_to(1420 - 500 * p, 520); c.line_to(1480 - 500 * p, 620); c.close_path(); fl(c, (30, 20, 40), .9)
    q = ease((t - 1.6) / 1.2)
    hand(c, 300, 1060, 240, GOLD, flip=1)
    hand(c, 860 - 200 * q, 1060, 240, (200, 90, 150), flip=-1)
    envelope(c, 760 - 220 * q, 1000, 300, rot=-.06, label="")
    for k in range(4): c.rectangle(760 - 220 * q - 140, 1000 + 92 + k * 6, 280, 4); fl(c, (180, 150, 100), .8)
def s12(c): fish_market(c); crates(c, H)
def s12d(c, t, T):
    silhouette(c, 300, 1960, 280, "nova", rim=PINK)
    delia(c, 680, 1640, 80)
def s13(c): vgrad(c, 0, H, (26, 12, 40), (6, 4, 14)); glow(c, 540, 1300, 800, TEAL, .14)
def s13d(c, t, T):
    silhouette(c, 540, 2000, 520, "dex", rim=TEAL)
def s14(c): harbour_bg(c, 1150); dock(c, 1700)
def s14d(c, t, T):
    lamp_post(c, 760, 1700, 1.0, h=900)
    p = ease((t - .3) / 2.0)
    x = 1200 - 520 * p
    c.push_group(); holloway_hat(c, x, 2000, 360, rim=PINK); c.pop_group_to_source(); c.paint_with_alpha(.25 + .75 * p)
    # darkness on the right he steps out of
    g = cairo.LinearGradient(700, 0, W, 0); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, .75 * (1 - p)); c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
def s15(c): vgrad(c, 0, H, (40, 12, 40), (8, 4, 14)); glow(c, 540, 1200, 800, PINK, .14)
def s15d(c, t, T):
    holloway_hat(c, 540, 2600, 900, rim=PINK, smile=ease((t - 1.4) / .6) * .7)
    q = ease((t - .3) / .9)
    hy = 2600 - 1.5 * 900
    # gloved fingers touch the brim
    c.save(); c.translate(820, hy + 120 - 140 * q)
    rrect(c, -70, -40, 140, 80, 30); fp(c, (16, 10, 26)); st(c, PINK, 4)
    for k in range(3): c.move_to(-40 + k * 34, -40); c.line_to(-40 + k * 34, 0); st(c, (0, 0, 0), 3, .6)
    c.move_to(0, 40); c.line_to(80, 400); c.line_to(220, 400); c.line_to(70, 30); c.close_path(); fp(c, (16, 10, 26)); st(c, PINK, 4)
    c.restore()
    end = T - 1.0
    if t > end:
        k = min(1, (t - end) / .3); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .85 * k); c.fill()

def K(n): return f"{EPN}_{n}"
def sc(n, bg, d, cy, z, rain): return lambda: mk(bg, d, key=n, cy=cy, z=z, rain=rain)
C = 540
S = {
 K("00"): lambda: mk(lambda c: title_card(c, "PORT SOLACE", "SEASON 3 · EPISODE 4", "DELIA'S BOOK"), None, z=(1.0, 1.03, 540, 700), rain=0.3),
 K("01"): sc("01", s01, s01d, 1650, (1, 1.04, C, 900), 0),
 K("02"): sc("02", s02, s02d, 380, (1, 1.04, C, 1300), 0),
 K("03"): sc("03", s03, s03d, 380, (1, 1.05, C, 1300), 0),
 K("04"): sc("04", s04, s04d, 380, (1, 1.04, C, 1100), .4),
 K("05"): sc("05", s05, s05d, 1580, (1, 1.03, C, 1000), .4),
 K("06"): sc("06", s06, s06d, 1760, (1, 1.05, 800, 1300), .4),
 K("07"): sc("07", s07, s07d, 380, (1, 1.05, C, 1200), .2),
 K("08"): sc("08", s08, s08d, 380, (1, 1.04, C, 1300), .3),
 K("09"): sc("09", s09, s09d, 1750, (1, 1.05, C, 1200), 0),
 K("10"): sc("10", s10, s10d, 1650, (1, 1.04, C, 900), 0),
 K("11"): sc("11", s11, s11d, 1650, (1, 1.04, C, 1000), .2),
 K("12"): sc("12", s12, s12d, 380, (1, 1.04, C, 1400), .3),
 K("13"): sc("13", s13, s13d, 380, (1, 1.05, C, 1200), 0),
 K("14"): sc("14", s14, s14d, 380, (1, 1.04, C, 1400), .3),
 K("15"): sc("15", s15, s15d, 380, (1, 1.05, C, 1300), .2),
 K("99"): lambda: mk(lambda c: end_card_synth(c, 5, "THE OTHER CALLOWAY"), None, z=(1.0, 1.02, 540, 960), rain=0.3),
}
Z = {K(n): .05 for n in ("01", "02", "03", "07", "09", "10", "13")}
SOUND = {"rain_default": 0.35, "waves_default": 0.0, "drone": 0.75, "rain": Z, "waves": {K("08"): .3, K("12"): .3, K("14"): .3},
         "hits": [(K("00"), 0.2, 40, 0.5, 2, "thud"),
                  (K("01"), 0.6, 45, 0.5, 3, "thud"), (K("01"), 2.4, 0, 0.3, 0, "whoosh"),
                  (K("02"), 0.3, 40, 0.5, 2.5, "thud"), (K("06"), 0.4, 0, 0.3, 0, "whoosh"),
                  (K("07"), 0.2, 35, 0.9, 2, "thud"), (K("09"), 0.8, 45, 0.6, 3, "thud"),
                  (K("10"), 0.5, 0, 0.4, 0, "whoosh"), (K("11"), 1.6, 0, 0.3, 0, "whoosh"),
                  (K("13"), 0.3, 40, 0.6, 2.5, "thud"), (K("14"), 0.4, 0, 0.4, 0, "whoosh"),
                  (K("15"), 0.4, 35, 1.0, 2, "thud"), (K("15"), DUR[K("15")] - 1.0, 50, 0.8, 3, "thud"), (K("99"), 0.1, 40, 0.5, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=sys.argv[2:] and [K(n) for n in sys.argv[2:]], name=f"sheet_{EPN}", at=(0.3, 0.85))
    else: print(sum(DUR.values())); render_episode(EPN, S, DUR, "Port Solace S3 Ep4 - Delia's Book.mp4", SOUND)
