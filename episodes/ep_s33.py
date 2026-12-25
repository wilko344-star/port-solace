import sys, json; sys.path.insert(0, "/home/claude/ep")
from style2 import *
import ep_s24 as E4
from ep_s24 import glow, AMBER
import ep_s23 as E23
from ep_s23 import harbour_bg, dock, harbour_master
from ep_s25 import st, fl, fp, GOLD, TWO, locket
from ep_s28 import anton
from ep_s29 import PAPER, INK
from ep_s30 import envelope
from ep_s31 import pier_photo, RED
from ep_s32 import aisle, wpt, VX, logbook_closed

EPN = "s33"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = {
 "01": "The door that slammed wasn't ours. Footsteps ran off between the stacks.",
 "02": "Dex went after them. Nobody. Just a torch on the ground, still switched on.",
 "03": "Someone wanted us to find him. And wanted us to know it.",
 "04": "Nova hid the Harbour Master at her garage. The logbook stayed in her coat.",
 "05": "By morning, every crew in Port Solace had a new photo.",
 "06": "Dex, on the pier. Friday. Alive. 90k.",
 "07": "Last time it was 5k each. Now someone wanted him badly.",
 "08": "Only one man would know who was paying. Big Lou.",
 "09": "The back room of his snooker hall. Lou didn't look up from the table.",
 "10": "“You want a name? Names cost.”",
 "11": "Nova put an envelope on the cloth. Lou counted it twice.",
 "12": "“No name. The money comes through the Port Authority. Same account as always.”",
 "13": "Dex went pale. “The D.K. account... My mother's.”",
 "14": "Lou slid a bank slip across the table. The account is still open.",
 "15": "And somebody paid into it... yesterday.",
}
PAD = {"03": .7, "06": 1.0, "07": .6, "08": .8, "10": .8, "12": .6, "13": .9, "14": .7, "15": 2.8}
DUR = {f"{EPN}_00": 3.0}
for k in sorted(CAPT): DUR[f"{EPN}_{k}"] = VO[f"{EPN}_{k}"] + PAD.get(k, 0.45)
DUR[f"{EPN}_99"] = 4.0
E4.CAPT = CAPT; mk = E4.mk
LIME = (170, 255, 110)
HM_RIM = (120, 200, 255)
FELT = (20, 92, 60)

# ---------- props ----------
def lou(c, x, y, s, eyes=0.0, look=0.0, rim=LIME, fill=(12, 8, 26), ring=True):
    """Big Lou: very broad shoulders, thick neck, flat cap, gold ring. y = bottom of shoulders."""
    c.new_path()
    c.move_to(x - 1.35 * s, y); c.curve_to(x - 1.3 * s, y - .75 * s, x - .8 * s, y - .9 * s, x - .36 * s, y - .92 * s)
    c.line_to(x - .34 * s, y - 1.05 * s); c.line_to(x + .34 * s, y - 1.05 * s); c.line_to(x + .36 * s, y - .92 * s)
    c.curve_to(x + .8 * s, y - .9 * s, x + 1.3 * s, y - .75 * s, x + 1.35 * s, y); c.close_path()
    fp(c, fill); st(c, rim, max(2, s * .022))
    # big round head
    c.new_path(); c.save(); c.translate(x, y - 1.38 * s); c.scale(1.0, .92); c.arc(0, 0, .46 * s, 0, TWO); c.restore()
    fp(c, fill); st(c, rim, max(2, s * .022))
    # flat cap
    c.new_path(); c.save(); c.translate(x, y - 1.7 * s); c.scale(1.15, .38); c.arc(0, 0, .44 * s, math.pi, TWO); c.restore(); c.close_path()
    fp(c, (22, 44, 30)); st(c, rim, 3)
    c.new_path(); c.save(); c.translate(x + .18 * s, y - 1.69 * s); c.scale(1.0, .18); c.arc(0, 0, .42 * s, 0, math.pi); c.restore(); fl(c, (22, 44, 30))
    # open collar
    c.move_to(x - .3 * s, y - .9 * s); c.line_to(x, y - .62 * s); c.line_to(x + .3 * s, y - .9 * s); st(c, (240, 240, 230), s * .03)
    if eyes > 0:
        for sg in (-1, 1):
            c.new_path(); c.save(); c.translate(x + sg * .16 * s + look * .06 * s, y - 1.42 * s); c.scale(1.4, .7); c.arc(0, 0, .035 * s, 0, TWO); c.restore(); fl(c, (230, 255, 200), eyes)

def lou_hand(c, x, y, s, ring=True):
    rrect(c, x - .5 * s, y - .28 * s, s, .56 * s, .22 * s); fp(c, (16, 10, 24)); st(c, LIME, 3)
    for k in range(3): c.move_to(x - .25 * s + k * .22 * s, y - .28 * s); c.line_to(x - .25 * s + k * .22 * s, y - .05 * s); st(c, (0, 0, 0), 3, .6)
    if ring: rrect(c, x - .1 * s, y - .3 * s, .2 * s, .12 * s, .04 * s); fl(c, GOLD)

def snooker_room(c, lamp_x=540, felt_y=1300, felt_h=520):
    vgrad(c, 0, H, (20, 14, 22), (6, 4, 8))
    for k in range(12): c.rectangle(k * 92, 0, 4, felt_y); fl(c, (0, 0, 0), .35)  # panelled wall
    c.rectangle(0, felt_y - 260, W, 6); fl(c, (90, 60, 40), .5)
    # cue rack
    for k in range(5): c.move_to(80 + k * 26, 420); c.line_to(80 + k * 26, 1000); st(c, (150, 110, 70), 6, .55)
    # long lamp over the table
    c.move_to(lamp_x, 0); c.line_to(lamp_x, 300); st(c, (10, 8, 12), 4)
    c.move_to(lamp_x - 420, felt_y - 40); c.line_to(lamp_x - 300, 340); c.line_to(lamp_x + 300, 340); c.line_to(lamp_x + 420, felt_y - 40); c.close_path()
    g = cairo.LinearGradient(0, 340, 0, felt_y); g.add_color_stop_rgba(0, 1, .95, .7, .3); g.add_color_stop_rgba(1, 1, .95, .7, .04); c.set_source(g); c.fill()
    rrect(c, lamp_x - 320, 290, 640, 70, 20); fp(c, (16, 60, 40)); st(c, LIME, 3, .6)
    c.rectangle(lamp_x - 290, 352, 580, 8); fl(c, (255, 246, 214))
    # table: wooden rim, green felt in perspective
    c.move_to(-40, felt_y + felt_h); c.line_to(140, felt_y); c.line_to(W - 140, felt_y); c.line_to(W + 40, felt_y + felt_h); c.close_path(); fp(c, (70, 40, 28)); st(c, (130, 90, 60), 4)
    c.move_to(10, felt_y + felt_h - 30); c.line_to(170, felt_y + 26); c.line_to(W - 170, felt_y + 26); c.line_to(W - 10, felt_y + felt_h - 30); c.close_path()
    g = cairo.RadialGradient(lamp_x, felt_y + 200, 40, lamp_x, felt_y + 200, 700); g.add_color_stop_rgb(0, *col((40, 150, 96))); g.add_color_stop_rgb(1, *col(FELT)); c.set_source(g); c.fill()
    c.rectangle(0, felt_y + felt_h, W, H - felt_y - felt_h); fl(c, (12, 8, 12))

def balls(c, felt_y, seed=3):
    import random; R = random.Random(seed)
    cols = [(220, 30, 40)] * 6 + [(250, 250, 240), (30, 30, 30), (240, 200, 40), (60, 120, 220)]
    for k, rgb in enumerate(cols):
        x = 200 + R.random() * 680; y = felt_y + 80 + R.random() * 340; r = 16 + (y - felt_y) * .03
        c.new_path(); c.arc(x, y, r, 0, TWO); fp(c, rgb); st(c, (0, 0, 0), 2, .5)
        c.new_path(); c.arc(x - r * .35, y - r * .35, r * .25, 0, TWO); fl(c, (255, 255, 255), .5)

def cue(c, x0, y0, x1, y1):
    c.move_to(x0, y0); c.line_to(x1, y1); c.set_line_cap(cairo.LINE_CAP_ROUND); st(c, (190, 150, 100), 12); c.set_line_cap(cairo.LINE_CAP_BUTT)
    c.move_to(x0, y0); c.line_to(x0 + (x1 - x0) * .35, y0 + (y1 - y0) * .35); st(c, (40, 24, 18), 16)

def hall_front(c, sign=1.0):
    vgrad(c, 0, H, (16, 8, 30), (30, 12, 44)); skyline(c, 760, 220, dim=.45)
    c.rectangle(90, 760, 900, 1040); fl(c, (24, 14, 30)); st(c, (60, 40, 70), 4)
    for k in range(3):
        c.rectangle(150 + k * 270, 1150, 230, 300); fp(c, (50, 34, 20)); st(c, (0, 0, 0), 6)
        c.rectangle(150 + k * 270, 1150, 230, 300); fl(c, (255, 200, 120), .18)
    c.rectangle(440, 1500, 200, 300); fp(c, (14, 8, 16)); st(c, AMBER, 3, .6)
    c.rectangle(0, 1800, W, H - 1800); fl(c, (14, 8, 18)); c.rectangle(0, 1800, W, 4); fl(c, PINK, .3)
    if sign > 0:
        glow(c, 540, 930, 520, LIME, .25 * sign)
        rrect(c, 140, 840, 800, 190, 30); st(c, LIME, 8, .9 * sign)
        anton(c, "LOU'S", 540, 960, 120, (230, 255, 210), sign)
        anton(c, "SNOOKER · 24 HRS", 540, 1110, 60, PINK, .9 * sign)

def bounty(c, x, y, w, t=0.0, text=1.0, rot=-0.03):
    h = w * 1.22; c.save(); c.translate(x, y); c.rotate(rot)
    c.rectangle(-w / 2 - 16, -h / 2 - 16, w + 32, h + 32); fp(c, (238, 232, 220)); st(c, (0, 0, 0), 3, .4)
    pier_photo(c, -w / 2, -h / 2, w, w * .8, t)
    if text > 0:
        anton(c, "FRIDAY. ALIVE.", 0, h / 2 - w * .2, w * .13, INK, min(1, text))
        anton(c, "90k", 0, h / 2 - w * .03, w * .15, RED, min(1, max(0, text - .5) * 2))
    c.restore()

def old_photo(c, x, y, w, rot=0.0, cross=0.0):
    h = w * 1.1; c.save(); c.translate(x, y); c.rotate(rot)
    c.rectangle(-w / 2, -h / 2, w, h); fp(c, (210, 200, 180)); st(c, (0, 0, 0), 3, .4)
    c.rectangle(-w / 2 + 20, -h / 2 + 20, w - 40, w * .62); fl(c, (40, 30, 50))
    silhouette(c, -w * .18, -h / 2 + w * .6, w * .17, "nova", rim=PINK); silhouette(c, w * .18, -h / 2 + w * .6, w * .16, "dex", rim=TEAL)
    anton(c, "5k EACH", 0, h / 2 - w * .1, w * .16, INK)
    if cross > 0:
        p = min(1, cross)
        c.move_to(-w / 2, -h / 2); c.line_to(-w / 2 + w * p, -h / 2 + h * p); st(c, RED, 10)
    c.restore()

def crew_phone(c, x, y, s, a, rot):
    c.save(); c.translate(x, y); c.rotate(rot); c.push_group()
    rrect(c, -.5 * s, -s, s, 2 * s, .12 * s); fp(c, (12, 30, 36)); st(c, TEAL, 4, .9)
    pier_photo(c, -.42 * s, -.8 * s, .84 * s, .84 * s)
    c.select_font_face("Anton"); c.set_font_size(.2 * s); c.move_to(-.36 * s, .4 * s); c.set_source_rgb(*col(RED)); c.show_text("90k")
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def torch_ground(c, x, y, s, on=1.0):
    c.move_to(x + .3 * s, y - .06 * s); c.line_to(x + 3.8 * s, y - .9 * s); c.line_to(x + 3.8 * s, y + .7 * s); c.close_path(); fl(c, (255, 245, 200), .22 * on)
    rrect(c, x - .6 * s, y - .12 * s, .9 * s, .24 * s, .08 * s); fp(c, (40, 40, 48)); st(c, (150, 150, 160), 3)
    c.rectangle(x + .2 * s, y - .17 * s, .14 * s, .34 * s); fl(c, (90, 90, 100))
    glow(c, x + .4 * s, y, .9 * s, (255, 250, 210), .6 * on)

def bank_slip(c, x, y, w, rot=0.0, rows=4.0, paid=0.0, circle=0.0):
    h = w * .72; c.save(); c.translate(x, y); c.rotate(rot)
    c.rectangle(-w / 2 + 10, -h / 2 + 12, w, h); fl(c, (0, 0, 0), .4)
    c.rectangle(-w / 2, -h / 2, w, h); fp(c, (236, 240, 226)); st(c, (120, 130, 110), 3)
    c.rectangle(-w / 2, -h / 2, w, h * .17); fl(c, (30, 70, 90))
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(w * .05)
    xb, yb, tw, th, xa, ya = c.text_extents("SOLACE SAVINGS BANK"); c.move_to(-tw / 2 - xb, -h / 2 + h * .115); c.set_source_rgb(1, 1, 1); c.show_text("SOLACE SAVINGS BANK")
    lines = [("ACCOUNT", "D.K."), ("HELD AT", "PORT AUTHORITY"), ("OPENED", "20 YEARS AGO"), ("STATUS", "OPEN")]
    for k, (a, b) in enumerate(lines):
        if rows <= k: break
        al = min(1, rows - k); yy = -h / 2 + h * (.3 + k * .13)
        c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(w * .042)
        c.move_to(-w / 2 + w * .07, yy); c.set_source_rgba(.3, .35, .3, al); c.show_text(a)
        c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(w * .052)
        c.move_to(-w / 2 + w * .36, yy); c.set_source_rgba(*col(INK if b != "OPEN" else (20, 120, 60)), al); c.show_text(b)
    if paid > 0:
        yy = -h / 2 + h * .86
        c.move_to(-w / 2 + w * .06, yy - h * .08); c.line_to(w / 2 - w * .06, yy - h * .08); st(c, (120, 130, 110), 2, min(1, paid))
        c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(w * .06)
        c.move_to(-w / 2 + w * .07, yy); c.set_source_rgba(*col(RED), min(1, paid)); c.show_text("PAID IN:  MONDAY   90,000")
    if circle > 0:
        c.new_path(); c.save(); c.translate(w * .02, -h / 2 + h * .84); c.scale(2.6, .55)
        c.arc_negative(0, 0, w * .18, 0, -TWO * min(1, circle)); c.restore(); st(c, PINK, 7)
    c.restore()

def garage(c):
    lamp_room(c, 540); c.rectangle(0, 1500, W, H); fl(c, (30, 20, 40))
    c.rectangle(0, 1500, W, 4); fl(c, PINK, .3)
    for k in range(6): c.rectangle(60 + k * 30, 560, 14, 300); fl(c, (60, 50, 70), .6)  # tools on the wall

# ---------- scenes ----------
def s01(c): aisle(c, dim=.8)
def s01d(c, t, T):
    # running footsteps: a shadow crossing the far end
    p = (t - .6) / 1.4
    if 0 < p < 1:
        x = VX - 60 + 140 * p; y = wpt(-1, 1, 0)[1]
        silhouette(c, x, y + 4 * math.sin(t * 30), 34, "x", rim=(60, 40, 70))
    for k in range(4):
        tt = .5 + k * .45
        if t > tt:
            a = max(0, 1 - (t - tt) / 1.8); c.new_path(); c.save(); c.translate(VX - 30 + k * 26, 1250 - k * 10); c.scale(1, .4); c.arc(0, 0, 40 + 60 * (t - tt), 0, TWO); c.restore(); st(c, TEAL, 3, .4 * a)
    silhouette(c, 300, 1990, 220, "nova", rim=PINK); silhouette(c, 800, 1990, 210, "dex", rim=TEAL)
def s02(c): aisle(c, dim=.7)
def s02d(c, t, T):
    torch_ground(c, 400, 1560, 90, on=.85 + .15 * math.sin(t * 13))
    silhouette(c, 790, 1950, 300, "dex", rim=TEAL)
def s03(c): aisle(c, dim=.6)
def s03d(c, t, T):
    torch_ground(c, 400, 1560, 90, on=.85 + .15 * math.sin(t * 13))
    silhouette(c, 260, 2010, 260, "nova", rim=PINK); silhouette(c, 820, 2010, 250, "dex", rim=TEAL)
    # far end: a pair of eyes? no; a faint light watching from the top of the stacks
    a = ease((t - 1.0) / .8) * (.6 + .4 * math.sin(t * 4))
    glow(c, 860, 560, 60, (255, 250, 210), .4 * a); c.new_path(); c.arc(860, 560, 6, 0, TWO); fl(c, (255, 255, 230), a)
def s04(c): garage(c)
def s04d(c, t, T):
    car_back(c, 540, 1560, 640)
    E23.time_hack[0] = t
    c.rectangle(700, 1500, 140, 30); fl(c, (60, 44, 34)); c.rectangle(712, 1530, 14, 140); fl(c, (40, 30, 24)); c.rectangle(814, 1530, 14, 140); fl(c, (40, 30, 24))  # chair
    harbour_master(c, 770, 1520, 170, rim=HM_RIM, lamp=0.0)
    silhouette(c, 250, 1990, 300, "nova", rim=PINK)
    p = ease((t - 2.4) / .6)
    if p < 1: logbook_closed(c, 330, 1700 + 140 * p, 150, rot=.2)
def s05(c): vgrad(c, 0, H, (10, 8, 20), (4, 3, 10))
def s05d(c, t, T):
    pos = [(260, 560, -.15, .2), (800, 640, .12, .6), (360, 1100, .08, 1.0), (760, 1240, -.1, 1.4), (520, 860, 0, 1.8)]
    for x, y, r, st_ in pos:
        a = ease((t - st_) / .3)
        if a > 0:
            glow(c, x, y, 300, TEAL, .12 * a); crew_phone(c, x, y, 200, a, r)
def s06(c): vgrad(c, 0, H, (22, 12, 36), (6, 4, 14)); glow(c, 540, 900, 700, TEAL, .14)
def s06d(c, t, T):
    bounty(c, 540, 860, 640, t=t, text=(t - 1.4) / .6)
def s07(c): vgrad(c, 0, H, (22, 12, 36), (6, 4, 14)); glow(c, 540, 900, 700, TEAL, .12)
def s07d(c, t, T):
    old_photo(c, 330, 760, 430, rot=-.12, cross=(t - 1.4) / .5)
    p = ease((t - 2.4) / .6)
    if p > 0: bounty(c, 680 + 300 * (1 - p), 980, 480, t=t, text=1.0, rot=.06)
def s08(c): hall_front(c, sign=0.0)
def s08d(c, t, T):
    f = 1.0 if t > 1.6 else (1.0 if int(t * 10) % 3 else .3) * ease(t / .5)
    hall_front_sign(c, f)
    silhouette(c, 300, 1990, 200, "nova", rim=PINK); silhouette(c, 760, 1990, 190, "dex", rim=TEAL)
def hall_front_sign(c, f):
    glow(c, 540, 930, 520, LIME, .25 * f)
    rrect(c, 140, 840, 800, 190, 30); st(c, LIME, 8, .9 * f)
    anton(c, "LOU'S", 540, 960, 120, (230, 255, 210), f)
    anton(c, "SNOOKER · 24 HRS", 540, 1110, 60, PINK, .9 * f)
def s09(c): snooker_room(c); balls(c, 1300)
def s09d(c, t, T):
    lou(c, 600, 1420, 330, eyes=0.0)
    cue(c, 150, 1700, 560 + 10 * math.sin(t * 2), 1380)
    silhouette(c, 160, 2010, 200, "nova", rim=PINK)
def s10(c): snooker_room(c, felt_y=1480, felt_h=440); balls(c, 1480, seed=5)
def s10d(c, t, T):
    lou(c, 540, 1560, 470, eyes=ease((t - .4) / .4), look=-.4)
def s11(c):
    vgrad(c, 0, H, (30, 120, 80), (12, 60, 40)); glow(c, 540, 800, 800, (255, 246, 200), .2)
    for k in range(40): c.move_to(0, k * 50); c.line_to(W, k * 50 + 20); st(c, (0, 0, 0), 1, .05)
def s11d(c, t, T):
    p = ease(t / 1.0)
    envelope(c, 540 - 400 * (1 - p), 620, 460, rot=-.08 * p, label="")
    n = int(max(0, (t - 1.6)) * 6)
    for k in range(min(n, 12)):
        c.save(); c.translate(380 + (k % 6) * 6, 1060 - k * 7); c.rotate(-.05 + (k % 3) * .04)
        rrect(c, -150, -60, 300, 120, 10); fp(c, (180, 210, 170)); st(c, (60, 90, 60), 3)
        c.new_path(); c.arc(0, 0, 34, 0, TWO); st(c, (60, 90, 60), 3); c.restore()
    if t > 1.6: lou_hand(c, 780, 1040 + 10 * math.sin(t * 12), 180)
    if t > 1.6:
        anton(c, "x2", 820, 860, 110, LIME, min(1, (t - 2.6) / .3) if t > 2.6 else 0)
def s12(c): snooker_room(c, felt_y=1480, felt_h=440); balls(c, 1480, seed=5)
def s12d(c, t, T):
    lou(c, 540, 1560, 470, eyes=1.0, look=.2)
    a = ease((t - 2.0) / .5)
    if a > 0:
        rrect(c, 180, 300, 720, 170, 24); fp(c, (16, 12, 28), .9 * a); st(c, TEAL, 4, a)
        anton(c, "PORT AUTHORITY", 540, 415, 80, (255, 214, 232), a)
def s13(c): vgrad(c, 0, H, (26, 12, 40), (6, 4, 14)); glow(c, 540, 1300, 800, TEAL, .12)
def s13d(c, t, T):
    k = ease((t - .3) / 1.2)
    rim = tuple(int(TEAL[i] * (1 - k) + 245 * k) for i in range(3))
    silhouette(c, 540, 2000, 520, "dex", rim=rim)
    if t > 1.6:
        c.save(); c.translate(700, 800); c.scale(.5, .5); locket(c, 0, 0, 245, ease((t - 1.9) / .8)); c.restore()
def s14(c): s11(c)
def s14d(c, t, T):
    p = ease((t - .2) / 1.2)
    bank_slip(c, 540 + 520 * (1 - p), 700, 820, rot=-.04 * p, rows=(t - 1.4) * 2.2)
    if p < 1: lou_hand(c, 540 + 520 * (1 - p) + 300, 900, 170)
def s15(c): s11(c)
def s15d(c, t, T):
    bank_slip(c, 540, 720, 900, rot=-.04, rows=4, paid=(t - .6) / .4, circle=(t - 2.0) / .7)
    end = T - 1.0
    if t > end:
        k = min(1, (t - end) / .3); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .85 * k); c.fill()

def K(n): return f"{EPN}_{n}"
def sc(n, bg, d, cy, z, rain): return lambda: mk(bg, d, key=n, cy=cy, z=z, rain=rain)
C = 540
S = {
 K("00"): lambda: mk(lambda c: title_card(c, "PORT SOLACE", "SEASON 3 · EPISODE 3", "BIG LOU"), None, z=(1.0, 1.03, 540, 700), rain=0.3),
 K("01"): sc("01", s01, s01d, 380, (1, 1.05, C, 1100), .3),
 K("02"): sc("02", s02, s02d, 380, (1, 1.05, C, 1300), .3),
 K("03"): sc("03", s03, s03d, 380, (1, 1.04, C, 1300), .3),
 K("04"): sc("04", s04, s04d, 300, (1, 1.04, C, 1300), 0),
 K("05"): sc("05", s05, s05d, 1650, (1, 1.04, C, 900), 0),
 K("06"): sc("06", s06, s06d, 1650, (1, 1.04, C, 900), 0),
 K("07"): sc("07", s07, s07d, 1650, (1, 1.03, C, 900), 0),
 K("08"): sc("08", s08, s08d, 380, (1, 1.04, C, 1100), .4),
 K("09"): sc("09", s09, s09d, 1840, (1, 1.04, C, 1200), 0),
 K("10"): sc("10", s10, s10d, 380, (1, 1.05, C, 1100), 0),
 K("11"): sc("11", s11, s11d, 1650, (1, 1.03, C, 900), 0),
 K("12"): sc("12", s12, s12d, 1720, (1, 1.04, C, 1100), 0),
 K("13"): sc("13", s13, s13d, 380, (1, 1.05, C, 1100), 0),
 K("14"): sc("14", s14, s14d, 1500, (1, 1.03, C, 800), 0),
 K("15"): sc("15", s15, s15d, 1500, (1, 1.05, C, 800), 0),
 K("99"): lambda: mk(lambda c: end_card_synth(c, 4, "DELIA'S BOOK"), None, z=(1.0, 1.02, 540, 960), rain=0.3),
}
Z = {K(n): .05 for n in ("04", "05", "06", "07", "09", "10", "11", "12", "13", "14", "15")}
SOUND = {"rain_default": 0.35, "waves_default": 0.0, "drone": 0.75, "rain": Z, "waves": {},
         "hits": [(K("00"), 0.2, 40, 0.5, 2, "thud"),
                  (K("01"), 0.5, 70, 0.15, 5, "thud"), (K("01"), 0.95, 70, 0.15, 5, "thud"), (K("01"), 1.4, 70, 0.15, 5, "thud"), (K("01"), 1.85, 70, 0.15, 5, "thud"),
                  (K("03"), 1.0, 0, 0.3, 0, "whoosh"), (K("04"), 2.4, 50, 0.4, 3, "thud"),
                  (K("05"), 0.2, 0, 0.2, 0, "whoosh"), (K("05"), 1.0, 0, 0.2, 0, "whoosh"), (K("05"), 1.8, 0, 0.2, 0, "whoosh"),
                  (K("06"), 1.9, 45, 0.6, 3, "thud"), (K("07"), 1.4, 50, 0.4, 3, "thud"), (K("07"), 2.4, 0, 0.3, 0, "whoosh"),
                  (K("08"), 1.6, 45, 0.5, 3, "thud"), (K("10"), 0.4, 40, 0.6, 2.5, "thud"),
                  (K("11"), 0.1, 0, 0.3, 0, "whoosh"), (K("12"), 2.0, 45, 0.5, 3, "thud"), (K("13"), 0.3, 40, 0.6, 2.5, "thud"),
                  (K("14"), 0.2, 0, 0.4, 0, "whoosh"),
                  (K("15"), 0.6, 35, 1.0, 2, "thud"), (K("15"), DUR[K("15")] - 1.0, 50, 0.8, 3, "thud"), (K("99"), 0.1, 40, 0.5, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=sys.argv[2:] and [K(n) for n in sys.argv[2:]], name=f"sheet_{EPN}", at=(0.3, 0.85))
    else: print(sum(DUR.values())); render_episode(EPN, S, DUR, "Port Solace S3 Ep3 - Big Lou.mp4", SOUND)
