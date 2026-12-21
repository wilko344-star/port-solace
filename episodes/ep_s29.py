import sys, json; sys.path.insert(0, "/home/claude/ep")
from style2 import *
import ep_s24 as E4
from ep_s24 import glow, AMBER, holloway_hat
from ep_s23 import harbour_bg, dock, fog_band
from ep_s25 import delia, serif, stamp, st, fl, fp, GOLD, TWO
from ep_s28 import anton, bulb_room, table, net_loft, BULB

EPN = "s29"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = {
 "01": "Election night. Every screen in Port Solace showed the same smile.",
 "02": "Adrian Marsh. The man who promised to wash the city clean.",
 "03": "In the car, Nova unfolded the page Delia wanted. Q4.",
 "04": "Okafor. The Harbour Master. D.K. And one line, folded under. She'd never read it.",
 "05": "A. Marsh. 70k a month.",
 "06": "The man about to run the city was already on its payroll.",
 "07": "Pier Four. 11:50. Delia was waiting under the bare bulb.",
 "08": "Nova put the page on the table. “Now give me Dex.”",
 "09": "“It's a copy,” said Delia. “Of course it is,” said Nova.",
 "10": "A door creaked. Dex stepped out of the dark. No ropes. No bruises.",
 "11": "“I sent that text, Nova. Don't look for me. I meant it.”",
 "12": "“Why?” said Nova.",
 "13": "Dex pointed at the little TV. “Because of him.”",
 "14": "On the screen, the result came in. Marsh had won.",
 "15": "And just behind him, in a wide-brim hat, stood Ray Holloway.",
}
PAD = {"02": .6, "04": .6, "05": 1.0, "06": .8, "08": .6, "09": .8, "10": .8, "11": .8, "12": .7, "13": .7, "14": .8, "15": 3.0}
DUR = {f"{EPN}_00": 3.0}
for k in sorted(CAPT): DUR[f"{EPN}_{k}"] = VO[f"{EPN}_{k}"] + PAD.get(k, 0.45)
DUR[f"{EPN}_99"] = 4.0
E4.CAPT = CAPT; mk = E4.mk
MARSH = (150, 230, 255)
PAPER = (232, 214, 170)
INK = (52, 40, 36)

# ---------- props ----------
def marsh(c, x, y, s, rim=MARSH, smile=1.0, eyes=0.0, rosette=True):
    """The candidate: neat side-parted hair, white shirt, teal tie, gold rosette. y = bottom of shoulders."""
    silhouette(c, x, y, s, "x", rim=rim)
    c.move_to(x - .26 * s, y - .74 * s); c.line_to(x, y - .3 * s); c.line_to(x + .26 * s, y - .74 * s); c.close_path(); fl(c, (240, 240, 250))
    c.move_to(x - .06 * s, y - .74 * s); c.line_to(x, y - .2 * s); c.line_to(x + .06 * s, y - .74 * s); c.close_path(); fl(c, TEAL)
    hy = y - 1.3 * s
    c.new_path(); c.move_to(x - .37 * s, hy - .06 * s)
    c.curve_to(x - .38 * s, hy - .46 * s, x + .1 * s, hy - .56 * s, x + .37 * s, hy - .2 * s)
    c.curve_to(x + .2 * s, hy - .34 * s, x - .05 * s, hy - .34 * s, x - .14 * s, hy - .3 * s)
    c.curve_to(x - .25 * s, hy - .22 * s, x - .32 * s, hy - .12 * s, x - .37 * s, hy - .06 * s); c.close_path()
    fp(c, (60, 50, 70)); st(c, rim, max(2, s * .016))
    c.move_to(x - .14 * s, hy - .3 * s); c.line_to(x - .2 * s, hy - .44 * s); st(c, rim, max(2, s * .012), .7)
    if eyes > 0:
        for sg in (-1, 1): c.new_path(); c.arc(x + sg * .13 * s, hy + .02 * s, .03 * s, 0, TWO); fl(c, (230, 250, 255), eyes)
    if smile > 0:
        c.new_path(); c.arc(x, hy + .1 * s, .17 * s, .2 * math.pi, .8 * math.pi); st(c, (255, 255, 255), s * .025, smile)
    if rosette:
        rx, ry = x - .5 * s, y - .5 * s
        for k in range(12):
            a = k * TWO / 12; c.new_path(); c.arc(rx + .07 * s * math.cos(a), ry + .07 * s * math.sin(a), .05 * s, 0, TWO); fl(c, GOLD)
        c.new_path(); c.arc(rx, ry, .055 * s, 0, TWO); fl(c, (240, 240, 250))

def screen_scene(c, kind, t=0.0, hat=0.0, banner="MARSH", sub="A CLEAN CITY"):
    """What the TVs show, drawn in full-frame coordinates (to be scaled into a TV)."""
    vgrad(c, 0, H, (18, 40, 70), (8, 14, 34))
    for k in range(7):  # stage lights
        x = 80 + k * 155; c.move_to(x, 0); c.line_to(x - 140, 1300); c.line_to(x + 140, 1300); c.close_path(); fl(c, (180, 230, 255), .05)
    if hat > 0:
        c.push_group(); holloway_hat(c, 840, 1350, 300, rim=(255, 90, 170), smile=.9 * hat); c.pop_group_to_source(); c.paint_with_alpha(hat)
    marsh(c, 470, 1500, 430, eyes=.9, smile=1.0)
    rrect(c, 160, 1300, 760, 700, 24); fp(c, (20, 30, 60)); st(c, MARSH, 6)  # podium
    anton(c, banner, 540, 1520, 170, (255, 255, 255)); anton(c, sub, 540, 1640, 80, GOLD)
    if kind == "win":
        r = np.random.default_rng(3)
        for k in range(60):
            x = r.uniform(0, W); y = (r.uniform(0, H) + t * 300 * r.uniform(.5, 1.2)) % H
            c.rectangle(x, y, 16, 26); fl(c, [PINK, GOLD, TEAL, (255, 255, 255)][k % 4], .9)

def tv(c, x, y, w, kind="live", t=0.0, hat=0.0, lower=None, glow_a=.35):
    h = w * .78; x0, y0 = x - w / 2, y - h / 2
    glow(c, x, y, w * .9, MARSH, glow_a)
    rrect(c, x0 - w * .06, y0 - w * .06, w * 1.12, h + w * .12, w * .05); fp(c, (16, 12, 22)); st(c, (70, 60, 90), 4)
    c.save(); c.rectangle(x0, y0, w, h); c.clip(); c.translate(x0, y0 + h / 2); c.scale(w / W, w / W); c.translate(0, -H * .48)
    screen_scene(c, kind, t, hat)
    c.restore()
    if lower:
        c.rectangle(x0, y0 + h * .78, w, h * .16); fl(c, (200, 20, 40), .92)
        c.select_font_face("Anton"); c.set_font_size(h * .11); xb, yb, tw, th, xa, ya = c.text_extents(lower)
        c.move_to(x - tw / 2 - xb, y0 + h * .9); c.set_source_rgb(1, 1, 1); c.show_text(lower)
    for k in range(0, int(h), 6): c.rectangle(x0, y0 + k, w, 2); fl(c, (0, 0, 0), .12)  # scanlines

NAMES = [("Judge T. Okafor", "50k"), ("Harbour Master", "30k"), ("D.K.", "12k")]

def q4_page(c, x, y, w, lit=(1, 1, 1), fold=0.0, circle=0.0, rot=-.04, copy=False):
    """The kept page with names; bottom strip folded under (fold 0 = folded, 1 = open)."""
    h = w * 1.25; c.save(); c.translate(x, y); c.rotate(rot)
    body = h * .78
    c.move_to(-w / 2, -h / 2); c.line_to(w / 2, -h / 2)
    for k in range(10): c.line_to(w / 2 - (k % 2) * 16, -h / 2 + (k + 1) * body / 10)
    c.line_to(-w / 2, -h / 2 + body); c.close_path(); fl(c, PAPER)
    for k in range(1, 7): c.move_to(-w / 2 + 20, -h / 2 + w * .12 + k * w * .13); c.line_to(w / 2 - 30, -h / 2 + w * .12 + k * w * .13); st(c, (120, 140, 190), 2, .4)
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(w * .075)
    c.move_to(-w * .34, -h / 2 + w * .12); c.set_source_rgb(*[v / 255 for v in INK]); c.show_text("PAYROLL — Q4")
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(w * .066)
    for k, (n, v) in enumerate(NAMES):
        yy = -h / 2 + w * .36 + k * w * .19
        c.move_to(-w / 2 + w * .08, yy); c.set_source_rgba(*[q / 255 for q in INK], .2 + .8 * lit[k]); c.show_text(n)
        c.move_to(w / 2 - w * .22, yy); c.show_text(v)
    # the fold strip
    fy = -h / 2 + body; fh = h - body
    if fold < .02:
        c.rectangle(-w / 2, fy - 6, w, 12); fl(c, (180, 160, 120))  # crease
    else:
        c.save(); c.translate(0, fy); c.scale(1, fold)
        c.rectangle(-w / 2, 0, w, fh); fl(c, PAPER); c.rectangle(-w / 2, 0, w, 6); fl(c, (180, 160, 120))
        c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); c.set_font_size(w * .085)
        c.move_to(-w / 2 + w * .08, fh * .62); c.set_source_rgb(.55, .08, .12); c.show_text("A. Marsh")
        c.move_to(w / 2 - w * .26, fh * .62); c.show_text("70k")
        if circle > 0:
            c.new_path(); c.save(); c.translate(-w * .02, fh * .5); c.scale(2.5, .62); c.arc(0, 0, w * .2, 0, TWO * circle); c.restore(); st(c, PINK, 7)
        c.restore()
    if copy:
        c.rectangle(-w / 2, -h / 2, w, h * (.78 + .22 * fold)); st(c, (90, 90, 100), 3, .5)
    c.restore()

def small_tv_room(c):
    bulb_room(c, x=540, floor=1560)

def door_light(c, x, y, w, h, o):
    if o <= 0: return
    c.move_to(x, y); c.line_to(x + w * o, y); c.line_to(x + w * o + 260 * o, y + h + 360); c.line_to(x - 60, y + h + 360); c.close_path(); fl(c, (255, 210, 150), .16 * o)
    c.rectangle(x, y, w * o, h); fl(c, (255, 226, 170), .85)

# ---------- scenes ----------
def s01(c):
    vgrad(c, 0, H, (16, 8, 30), (6, 3, 12)); skyline(c, 700, 160, dim=.5)
    c.rectangle(60, 430, 960, 1260); fp(c, (24, 14, 36)); st(c, PINK, 5)  # shop window
    anton(c, "SOLACE TV & RADIO", 540, 400, 64, (255, 200, 225))
def s01d(c, t, T):
    for i in range(3):
        for j in range(2):
            tv(c, 220 + i * 320, 640 + j * 400, 250, t=t, glow_a=.2)
    c.rectangle(0, 1700, W, H); fl(c, (12, 6, 22)); c.rectangle(0, 1700, W, 6); fl(c, TEAL, .5)
    silhouette(c, 860, 1960, 260, "nova", rim=PINK)
def s02(c): vgrad(c, 0, H, (10, 8, 20), (4, 3, 10))
def s02d(c, t, T):
    p = ease(t / T)
    tv(c, 540, 880, 900 + 60 * p, t=t, lower="ADRIAN MARSH · FOR MAYOR")
def s03(c):
    vgrad(c, 0, H, (8, 6, 16), (4, 2, 8))
    rrect(c, 80, 140, 920, 560, 60); fp(c, (24, 18, 44))
    c.save(); rrect(c, 80, 140, 920, 560, 60); c.clip(); harbour_bg(c, 600); c.restore()
    c.set_source_rgb(*col((8, 6, 16))); c.set_line_width(36); rrect(c, 80, 140, 920, 560, 60); c.stroke()
    c.rectangle(0, 1500, W, H); fl(c, (20, 12, 30)); c.rectangle(0, 1500, W, 6); fl(c, TEAL, .5)
def s03d(c, t, T):
    o = ease(t / 1.4)
    c.save(); c.translate(540, 1130); c.scale(.25 + .75 * o, 1); q4_page(c, 0, 0, 560, lit=(0, 0, 0)); c.restore()
    for sg in (-1, 1):  # her hands
        c.new_path(); c.arc(540 + sg * (330 * (.25 + .75 * o)), 1300, 70, 0, TWO); fp(c, (14, 9, 26)); st(c, PINK, 4)
def s04(c): vgrad(c, 0, H, (26, 16, 30), (8, 5, 12)); glow(c, 540, 900, 700, BULB, .2)
def s04d(c, t, T):
    lit = tuple(ease((t - .2 - k * 1.0) / .4) for k in range(3))
    q4_page(c, 540, 880, 720, lit=lit, fold=0.0)
    if t > 4.0:
        a = ease((t - 4.0) / .4); anton(c, "?", 540, 1480, 160, PINK, a)
def s05(c): vgrad(c, 0, H, (26, 16, 30), (8, 5, 12)); glow(c, 540, 900, 700, BULB, .2)
def s05d(c, t, T):
    q4_page(c, 540, 780, 720, fold=ease(t / .8), circle=ease((t - 1.2) / .8))
def s06(c): vgrad(c, 0, H, (10, 8, 20), (4, 3, 10))
def s06d(c, t, T):
    tv(c, 540, 820, 900, t=t, lower="VOTE MARSH · CLEAN HANDS")
    stamp(c, "ON THE PAYROLL", 540, 1400, 110, (t - 1.6) / .25, rot=-.08, rgb=(230, 40, 60))
def s07(c): harbour_bg(c, 1150); dock(c, 1560)
def s07d(c, t, T):
    net_loft(c, 540, 1560, 1.15, lit=1.0)
    fog_band(c, t, 1500, .3)
    silhouette(c, 880, 1840, 150, "nova", rim=PINK)
    rrect(c, 330, 140, 420, 180, 26); fp(c, (8, 6, 12)); st(c, TEAL, 5); anton(c, "11:50", 540, 280, 130, (200, 250, 255))
def s08(c): bulb_room(c); table(c, 1420)
def s08d(c, t, T):
    delia(c, 760, 1420, 300, eyes=.9)
    silhouette(c, 250, 1420, 300, "nova", rim=PINK)
    c.rectangle(0, 1420, W, 40); fl(c, (70, 44, 50))
    p = ease(t / 1.2)
    c.save(); c.translate(400 + 140 * p, 1400); c.scale(1, .32); q4_page(c, 0, -280, 300, rot=0); c.restore()
def s09(c): bulb_room(c, x=540, y=330)
def s09d(c, t, T):
    p = ease(t / 1.0)
    glow(c, 540, 330, 380, BULB, .4)
    c.push_group(); q4_page(c, 540, 820 - 120 * p, 520, fold=1.0, copy=True); c.pop_group_to_source(); c.paint_with_alpha(.9)
    delia(c, 540, H + 60, 520, eyes=.9)
    stamp(c, "COPY", 540, 760, 160, (t - 1.2) / .25, rot=-.12, rgb=(230, 40, 60))
def s10(c):
    vgrad(c, 0, H, (14, 8, 20), (4, 3, 8))
    for k in range(9): c.rectangle(k * 124, 0, 6, 1560); fl(c, (24, 16, 30), .8)
    c.rectangle(0, 1560, W, H); fl(c, (26, 18, 26))
def s10d(c, t, T):
    o = ease(t / 1.2)
    door_light(c, 360, 620, 360, 940, o)
    a = ease((t - 1.4) / 1.0)
    c.push_group(); silhouette(c, 540, 1560 + 60 * (1 - a), 320, "dex", rim=TEAL); c.pop_group_to_source(); c.paint_with_alpha(a)
    if t > 3.2:
        anton(c, "NO ROPES", 260, 300, 70, (255, 214, 232), ease((t - 3.2) / .3))
        anton(c, "NO BRUISES", 820, 300, 70, (255, 214, 232), ease((t - 3.8) / .3))
def s11(c): vgrad(c, 0, H, (22, 12, 36), (6, 4, 14)); glow(c, 540, 1000, 700, TEAL, .14)
def s11d(c, t, T):
    silhouette(c, 380, H + 100, 640, "dex", rim=TEAL)
    phone(c, 820, 560, 260, "6:02", "Sent", [("TO: NOVA", "Don't look for me.")], rot=.08, glow=TEAL)
    a = ease((t - .3) / .4)
    rrect(c, 150, 900, 780, 150, 40); fp(c, (16, 40, 50), .92 * a); st(c, TEAL, 5, a)
    anton(c, "DON'T LOOK FOR ME.", 540, 1005, 76, (230, 255, 255), a)
def s12(c): lamp_room(c, 540)
def s12d(c, t, T):
    silhouette(c, 540, H + 120, 860, "nova", rim=PINK)
def s13(c): small_tv_room(c)
def s13d(c, t, T):
    c.rectangle(560, 1260, 420, 300); fl(c, (46, 28, 34))  # crate
    tv(c, 770, 1080, 330, t=t, glow_a=.45)
    silhouette(c, 260, 1560, 300, "dex", rim=TEAL)
    p = ease((t - .4) / .8)  # pointing arm
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(400, 1340); c.line_to(400 + 180 * p, 1340 - 160 * p); st(c, (12, 8, 26), 60)
    c.move_to(400, 1340); c.line_to(400 + 180 * p, 1340 - 160 * p); c.set_line_cap(cairo.LINE_CAP_BUTT)
def s14(c): vgrad(c, 0, H, (10, 8, 20), (4, 3, 10))
def s14d(c, t, T):
    tv(c, 540, 860, 940, kind="win", t=t, lower="MARSH WINS" if t > .9 else "RESULT: PORT SOLACE")
def s15(c): vgrad(c, 0, H, (10, 8, 20), (4, 3, 10))
def s15d(c, t, T):
    end = T - 1.0
    p = ease(t / T)
    tv(c, 540, 860, 940 + 160 * p, kind="win", t=t, hat=ease((t - .8) / 1.6), lower="MAYOR MARSH")
    if t > end:
        k = min(1, (t - end) / .3); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .85 * k); c.fill()

def K(n): return f"{EPN}_{n}"
def sc(n, bg, d, cy, z, rain): return lambda: mk(bg, d, key=n, cy=cy, z=z, rain=rain)
C = 540
S = {
 K("00"): lambda: mk(lambda c: title_card(c, "PORT SOLACE", "SEASON 2 · EPISODE 9", "ELECTION NIGHT"), None, z=(1.0, 1.03, 540, 700), rain=0.3),
 K("01"): sc("01", s01, s01d, 1820, (1, 1.04, C, 1000), .6),
 K("02"): sc("02", s02, s02d, 1600, (1, 1.03, C, 900), 0),
 K("03"): sc("03", s03, s03d, 1720, (1, 1.04, C, 1100), 0),
 K("04"): sc("04", s04, s04d, 1720, (1, 1.04, C, 900), 0),
 K("05"): sc("05", s05, s05d, 1600, (1, 1.05, C, 900), 0),
 K("06"): sc("06", s06, s06d, 1700, (1, 1.03, C, 900), 0),
 K("07"): sc("07", s07, s07d, 1700, (1, 1.05, C, 1300), .6),
 K("08"): sc("08", s08, s08d, 1720, (1, 1.04, C, 1100), 0),
 K("09"): sc("09", s09, s09d, 380, (1, 1.04, C, 900), 0),
 K("10"): sc("10", s10, s10d, 1760, (1, 1.05, C, 1200), 0),
 K("11"): sc("11", s11, s11d, 1360, (1, 1.04, C, 900), 0),
 K("12"): sc("12", s12, s12d, 420, (1, 1.05, C, 1100), .1),
 K("13"): sc("13", s13, s13d, 1760, (1, 1.04, C, 1200), 0),
 K("14"): sc("14", s14, s14d, 1600, (1, 1.03, C, 900), 0),
 K("15"): sc("15", s15, s15d, 1700, (1, 1.04, C, 900), 0),
 K("99"): lambda: mk(lambda c: end_card_synth(c, 10, "SUNRISE"), None, z=(1.0, 1.02, 540, 960), rain=0.3),
}
Z = {K(n): .05 for n in ("02", "03", "04", "05", "06", "08", "09", "10", "11", "12", "13", "14", "15")}
SOUND = {"rain_default": 0.35, "waves_default": 0.0, "drone": 0.75, "rain": Z, "waves": {K("07"): .7},
         "hits": [(K("00"), 0.2, 40, 0.5, 2, "thud"), (K("04"), 4.0, 0, 0.3, 0, "whoosh"),
                  (K("05"), 0.1, 0, 0.3, 0, "whoosh"), (K("05"), 1.2, 60, 0.5, 4, "thud"),
                  (K("06"), 1.6, 60, 0.5, 4, "thud"), (K("09"), 1.2, 60, 0.5, 4, "thud"),
                  (K("10"), 0.1, 45, 0.4, 3, "thud"), (K("12"), 0.2, 45, 0.4, 3, "thud"),
                  (K("14"), 0.9, 0, 0.3, 0, "whoosh"),
                  (K("15"), 1.2, 40, 0.8, 2, "thud"), (K("15"), DUR[K("15")] - 1.0, 50, 0.8, 3, "thud"), (K("99"), 0.1, 40, 0.5, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=sys.argv[2:] and [K(n) for n in sys.argv[2:]], name=f"sheet_{EPN}", at=(0.3, 0.8))
    else: print(sum(DUR.values())); render_episode(EPN, S, DUR, "Port Solace S2 Ep9 - Election Night.mp4", SOUND)
