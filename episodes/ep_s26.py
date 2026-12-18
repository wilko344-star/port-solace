import sys, json; sys.path.insert(0, "/home/claude/ep")
from style2 import *
import ep_s24 as E4
import ep_s25 as E5
from ep_s24 import glow, thumb, dark, AMBER, holloway_hat
from ep_s23 import fog_band, harbour_bg
from ep_s25 import delia, shop, counter, street, phone_box, serif, stamp, locket, st, fl, fp, GOLD, TWO, ROWS

EPN = "s26"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = {
 "01": "By morning, the phone box was empty. Dex hadn't slept.",
 "02": "“I'm going to find her,” he said.",
 "03": "“She's on the payroll, Dex,” said Nova. “That makes her one of them.”",
 "04": "Then a police car stopped outside the shop. No lights. No siren.",
 "05": "Sergeant Doyle. The smallest name on the list. 8k a month.",
 "06": "He put his cap on the counter. “I want out. And I can pay my way.”",
 "07": "“Twenty years ago, I was the one who found her boat.”",
 "08": "“No storm. No body. Just the engine, still running.”",
 "09": "“The report said lost at sea. It was signed before I got back to shore.”",
 "10": "Nova didn't blink. “Why tell us now?”",
 "11": "“Because this morning, someone sent me this. My name. Circled in red.”",
 "12": "He slid a photo across the counter. Her boat. The night she vanished.",
 "13": "There was someone on the deck with her.",
 "14": "Someone in a wide-brim hat.",
}
PAD = {"02": .7, "03": .6, "05": .6, "08": .8, "10": .7, "12": .6, "13": .9, "14": 2.6}
DUR = {f"{EPN}_00": 3.0}
for k in sorted(CAPT): DUR[f"{EPN}_{k}"] = VO[f"{EPN}_{k}"] + PAD.get(k, 0.45)
DUR[f"{EPN}_99"] = 4.0
E4.CAPT = CAPT; mk = E4.mk
BLUE = (110, 170, 255)
INK = (30, 20, 80)

# ---------- props ----------
def police_cap(c, x, y, s, rim=BLUE):
    """Peaked police cap, y = bottom of band."""
    c.new_path(); c.move_to(x - .46 * s, y - .16 * s); c.curve_to(x - .5 * s, y - .5 * s, x + .5 * s, y - .5 * s, x + .46 * s, y - .16 * s); c.close_path(); fp(c, (16, 14, 36)); st(c, rim, max(2, s * .02))
    c.rectangle(x - .42 * s, y - .18 * s, .84 * s, .18 * s); fp(c, (20, 18, 44)); st(c, rim, max(2, s * .016))
    for k in range(7):
        if k % 2 == 0: c.rectangle(x - .42 * s + k * .12 * s, y - .18 * s, .12 * s, .09 * s); fl(c, (235, 240, 255), .85)
        else: c.rectangle(x - .42 * s + k * .12 * s, y - .09 * s, .12 * s, .09 * s); fl(c, (235, 240, 255), .85)
    c.new_path(); c.save(); c.translate(x, y); c.scale(1, .22); c.arc(0, 0, .44 * s, 0, math.pi); c.restore(); fl(c, (8, 6, 18))
    c.new_path(); c.arc(x, y - .3 * s, .06 * s, 0, TWO); fl(c, (235, 220, 160))

def doyle(c, x, y, s, rim=BLUE, cap=True, eyes=0.0):
    silhouette(c, x, y, s, "x", rim=rim)
    # collar numbers and a small badge
    c.new_path(); c.arc(x - .45 * s, y - .45 * s, .05 * s, 0, TWO); fl(c, (235, 220, 160))
    for sg in (-1, 1):
        c.move_to(x + sg * .1 * s, y - .76 * s); c.line_to(x + sg * .3 * s, y - .58 * s); st(c, rim, max(2, s * .02))
    # moustache
    c.new_path(); c.save(); c.translate(x, y - 1.13 * s); c.scale(1, .35); c.arc(0, 0, .14 * s, math.pi, TWO); c.restore(); fl(c, (70, 70, 90))
    if cap: police_cap(c, x, y - 1.55 * s, .95 * s, rim)
    else:
        c.new_path(); c.save(); c.translate(x, y - 1.6 * s); c.scale(.85, .3); c.arc(0, 0, .42 * s, math.pi, TWO); c.restore(); fl(c, (90, 90, 110))
    if eyes > 0:
        for sg in (-1, 1): c.new_path(); c.arc(x + sg * .13 * s, y - 1.33 * s, .028 * s, 0, TWO); fl(c, (230, 240, 255), eyes)

def police_car(c, x, y, s, bar=0.0):
    """Side view, facing left. y = road line."""
    c.new_path(); c.move_to(x - s, y - .12 * s); c.line_to(x - .98 * s, y - .34 * s); c.line_to(x - .55 * s, y - .4 * s); c.line_to(x - .35 * s, y - .66 * s)
    c.line_to(x + .42 * s, y - .66 * s); c.line_to(x + .62 * s, y - .4 * s); c.line_to(x + .98 * s, y - .36 * s); c.line_to(x + s, y - .12 * s); c.close_path(); fp(c, (230, 232, 245)); st(c, BLUE, 4)
    c.rectangle(x - .98 * s, y - .3 * s, 1.96 * s, .1 * s); fl(c, (40, 90, 200))
    for k in range(9): c.rectangle(x - .98 * s + k * .22 * s, y - .2 * s, .11 * s, .06 * s); fl(c, (250, 210, 40))
    c.new_path(); c.move_to(x - .32 * s, y - .62 * s); c.line_to(x - .5 * s, y - .42 * s); c.line_to(x + .02 * s, y - .42 * s); c.line_to(x + .02 * s, y - .62 * s); c.close_path(); fl(c, (20, 24, 50))
    c.new_path(); c.move_to(x + .08 * s, y - .62 * s); c.line_to(x + .08 * s, y - .42 * s); c.line_to(x + .56 * s, y - .42 * s); c.line_to(x + .4 * s, y - .62 * s); c.close_path(); fl(c, (20, 24, 50))
    rrect(c, x - .2 * s, y - .76 * s, .4 * s, .1 * s, .03 * s); fp(c, (40, 40, 70)); st(c, (90, 100, 140), 2)
    if bar > 0: glow(c, x - .1 * s, y - .72 * s, .5 * s, (60, 120, 255), .5 * bar)
    c.select_font_face("Anton"); c.set_font_size(.13 * s); xb, yb, tw, th, xa, ya = c.text_extents("POLICE"); c.move_to(x - tw / 2 + .05 * s, y - .25 * s); c.set_source_rgb(*col((20, 40, 120))); c.show_text("POLICE")
    for wx in (x - .62 * s, x + .62 * s):
        c.new_path(); c.arc(wx, y - .1 * s, .17 * s, 0, TWO); fp(c, (10, 8, 18)); st(c, TEAL, 3); c.new_path(); c.arc(wx, y - .1 * s, .07 * s, 0, TWO); fl(c, (120, 120, 140))
    glow(c, x - s, y - .25 * s, .2 * s, (255, 240, 200), .6)

def window_frame(c):
    for x in (0, W - 46): c.rectangle(x, 0, 46, H); fl(c, (10, 6, 20))
    c.rectangle(46, 0, W - 92, H); st(c, TEAL, 5)
    c.save(); c.translate(W, 0); c.scale(-1, 1); text_center(c, "PAWN & LOAN", 540, 470, 150, (255, 150, 200), alpha=.75); c.restore()

def boat(c, x, y, sc, t, figs=0.0, hat=0.0, lamp=1.0):
    c.save(); c.translate(x, y); c.scale(sc, sc)
    c.move_to(-300, -70); c.curve_to(-250, 80, -180, 95, 0, 95); c.curve_to(180, 95, 250, 80, 320, -95); c.curve_to(160, -45, -160, -45, -300, -70); c.close_path(); fp(c, (20, 11, 34)); st(c, TEAL, 5)
    c.move_to(-280, -25); c.curve_to(-120, 5, 140, 5, 295, -45); st(c, PINK, 4)
    # small wheelhouse
    c.rectangle(-60, -170, 130, 118); fp(c, (26, 14, 40)); st(c, TEAL, 4); c.rectangle(-40, -150, 90, 46); fl(c, (255, 210, 130), .35 * lamp)
    c.move_to(255, -75); c.line_to(255, -190); st(c, (130, 100, 110), 6); rrect(c, 235, -190, 40, 54, 8); fl(c, (255, 210, 120), lamp * (.8 + .2 * math.sin(t * 13))); glow(c, 255, -165, 170, (255, 190, 100), .55 * lamp)
    # outboard at the stern (left)
    c.rectangle(-330, -110, 50, 70); fp(c, (40, 30, 60)); st(c, TEAL, 3); c.move_to(-305, -40); c.line_to(-305, 70); st(c, (60, 50, 80), 10)
    if figs > 0:
        delia(c, -170, -48, 62, rim=GOLD, fill=(14, 8, 24), a=figs)
    if hat > 0:
        c.push_group(); holloway_hat(c, 150, -48, 66, rim=(255, 90, 170)); c.pop_group_to_source(); c.paint_with_alpha(hat)
    c.restore()

def puffs(c, x, y, t, a=1.0):
    for k in range(6):
        q = (t * .7 + k / 6) % 1; c.new_path(); c.arc(x - 40 * q - 10 * math.sin(k), y - 160 * q, 18 + 50 * q, 0, TWO); fl(c, (190, 190, 210), a * .35 * (1 - q))

def wake(c, x, y, t):
    for k in range(5): yy = y + 120 + k * 34; c.move_to(x - 360 + k * 30, yy); c.curve_to(x - 100, yy + 14 * math.sin(t * 2 + k), x + 100, yy - 14 * math.sin(t * 2 + k), x + 360 - k * 30, yy); st(c, TEAL, 4, .5 - .08 * k)

# ---------- scenes ----------
def s01(c): street(c)
def s01d(c, t, T):
    phone_box(c, 560, 1270, 520, 0.0)
    c.rectangle(0, 0, W, 700); c.set_source_rgba(.95, .55, .65, .06 + .04 * ease(t / T)); c.fill()
    window_frame(c)
    silhouette(c, 190, H + 60 + 4 * math.sin(t * 1.3), 420, "dex")
def s02d(c, t, T):
    silhouette(c, 540, 1610, 480, "dex"); c.save(); c.rectangle(0, 1560, W, H); c.clip(); counter(c, 1560); c.restore()
    sw = .12 * math.sin(t * 2.2); c.save(); c.translate(780, 1395); c.rotate(sw); c.translate(0, 190); locket(c, 0, 0, 84, ease((t - .3) / .8)); c.restore()
    thumb(c, 748, 1388, 80, -1.3)
def s03(c): lamp_room(c, 540)
def s03d(c, t, T):
    silhouette(c, 300, 1720, 470, "nova", rim=PINK); silhouette(c, 820, 1760, 430, "dex", rim=TEAL)
    c.rectangle(0, 1560, W, H); fl(c, (40, 24, 46)); c.rectangle(0, 1560, W, 10); fl(c, AMBER, .7)
    c.save(); c.translate(540, 1610); c.rotate(-.06); c.rectangle(-140, -40, 280, 90); fl(c, (236, 220, 178)); serif(c, "D.K. · 18k", -110, 20, 44, (190, 30, 50), bold=True); c.restore()
def s04(c): street(c)
def s04d(c, t, T):
    p = ease((t - .2) / 2.6); x = 1500 - 960 * p
    police_car(c, x, 1250, 300, bar=0.0)
    window_frame(c)
    silhouette(c, 190, H + 60, 420, "x", rim=TEAL)
def s05(c): E5.s09(c)
def s05d(c, t, T):
    c.save(); c.translate(540, 830); c.rotate(-.04); rrect(c, -370, -560, 740, 1120, 80); fp(c, (12, 22, 34)); st(c, TEAL, 8)
    c.save(); rrect(c, -340, -530, 680, 1060, 56); c.clip(); c.rectangle(-340, -530, 680, 1060); fl(c, (236, 220, 178))
    serif(c, "PAYROLL", -300, -410, 62, (60, 30, 40), it=False, bold=True); serif(c, "Q3", 190, -410, 62, (200, 30, 50), bold=True)
    for k, (a, b) in enumerate(ROWS):
        y = -290 + k * 130; hot = k == 5; d = .95 if hot else .95 - .6 * ease((t - 1.0) / .5)
        c.rectangle(-320, y + 24, 640, 3); fl(c, (120, 140, 190), .6)
        if hot: c.rectangle(-325, y - 56, 650 * ease((t - 1.1) / .6), 78); fl(c, (120, 180, 255), .5)
        serif(c, a, -305, y, 46, INK, d, bold=hot); serif(c, b, 205, y, 46, INK, d, bold=hot)
    c.restore(); c.restore()
    stamp(c, "SMALLEST NAME", 560, 1360, 74, (t - 2.6) / .18, rot=-.1, rgb=(60, 120, 255))
def s06(c): shop(c, 1430)
def s06d(c, t, T):
    doyle(c, 540, 1480, 400, cap=t < 1.0, eyes=.8)
    c.save(); c.rectangle(0, 1430, W, H); c.clip(); counter(c, 1430); c.restore()
    if t >= 1.0:
        p = ease((t - 1.0) / .6); police_cap(c, 540 + 180 * p, 940 + (1440 - 940) * p, 300)
def s07(c): E5.s08(c)
def s07d(c, t, T):
    x = 330 + 170 * ease(t / T); y = 1330 + 14 * math.sin(t * 1.6)
    boat(c, x, y, 1.25, t, lamp=.8); wake(c, x, y, t); fog_band(c, t, 1090, .3)
    for k in range(2):
        a = .5 + .5 * math.sin(t * 1.2 + k)
        c.move_to(-40, 1500 + k * 120); c.line_to(x - 40, y - 60); c.line_to(x + 80, y + 40); c.line_to(-40, 1620 + k * 120); c.close_path(); fl(c, (255, 250, 220), .06 * a)
    c.select_font_face("Anton"); c.set_font_size(70); c.move_to(80, 300); c.set_source_rgba(*col((255, 214, 232)), .8); c.show_text("20 YEARS AGO")
def s08(c): E5.s08(c)
def s08d(c, t, T):
    y = 1250 + 10 * math.sin(t * 1.6)
    bx = 760; boat(c, bx, y, 1.7, t, lamp=1.0); sx = bx - 305 * 1.7
    for k in range(8): c.new_path(); c.arc(sx - 30 * k + 12 * math.sin(t * 20 + k), y + 110 + 4 * math.sin(t * 30 + k), 12 + 5 * k, 0, TWO); st(c, (200, 255, 245), 3, .55 - .06 * k)
    puffs(c, sx, y - 190, t)
    c.save(); c.translate(640 - 610 + 3 * math.sin(t * 60), y - 220); c.restore()
    fog_band(c, t, 1100, .25)
def s09(c): dark(c)
def s09d(c, t, T):
    c.save(); c.translate(540, 860); c.rotate(.03)
    c.rectangle(-430, -600, 860, 1200); fl(c, (238, 232, 214)); c.rectangle(-430, -600, 860, 120); fl(c, (40, 60, 120))
    text_center(c, "PORT SOLACE POLICE", 0, -525, 58, (235, 240, 255)); text_center(c, "INCIDENT REPORT", 0, -380, 60, INK)
    rows = [("NAME", "Delia Kane"), ("VESSEL", "found drifting"), ("FINDING", "LOST AT SEA"), ("BOAT TOWED IN", "09:40")]
    c.select_font_face("DejaVu Sans Mono", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    for k, (a, b) in enumerate(rows):
        y = -250 + k * 115; c.set_font_size(36); c.move_to(-380, y); c.set_source_rgb(*col((90, 90, 110))); c.show_text(a)
        c.set_font_size(44); c.move_to(-380, y + 52); c.set_source_rgb(*col(INK)); n = int(max(0, (t - .2 - k * .45) * 30)); c.show_text(b[:n])
    c.set_font_size(36); c.move_to(-380, 290); c.set_source_rgb(*col((90, 90, 110))); c.show_text("REPORT SIGNED")
    c.set_font_size(64); c.move_to(-380, 370); c.set_source_rgb(*col((190, 30, 50))); c.show_text("06:10" if t > 2.4 else "")
    if t > 2.6:
        c.new_path(); c.save(); c.translate(-280, 350); c.scale(1.8, .8); c.arc(0, 0, 90, 0, TWO * min(1, (t - 2.6) / .5)); c.restore(); st(c, (220, 30, 60), 7)
    c.move_to(80, 450); c.curve_to(150, 380, 200, 500, 260, 420); c.curve_to(300, 380, 330, 470, 380, 430); st(c, INK, 4)
    c.restore()
    stamp(c, "CASE CLOSED", 600, 1405, 100, (t - 3.6) / .18, rot=-.12)
def s10(c): lamp_room(c, 540)
def s10d(c, t, T):
    silhouette(c, 540, H + 80, 760, "nova", rim=PINK)
    glow(c, 540, 300, 300, (255, 200, 120), .12)
HEADS = ["Cllr. M. Vance", "Judge T. Okafor", "Harbour Master", "D.K. Port Authority", "Det. R. Holloway", "Sgt. P. Doyle"]
def s11(c): dark(c)
def s11d(c, t, T):
    c.save(); c.translate(540, 850); c.rotate(-.03)
    c.rectangle(-450, -620, 900, 1240); fl(c, (226, 220, 204))
    text_center(c, "PORT SOLACE HERALD", 0, -530, 64, (30, 26, 30)); c.rectangle(-410, -505, 820, 6); fl(c, (30, 26, 30))
    text_center(c, "CITY ON THE", 0, -370, 130, (20, 16, 20)); text_center(c, "PAYROLL", 0, -230, 150, (20, 16, 20))
    for k, n in enumerate(HEADS):
        y = -100 + k * 92; c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(46); c.move_to(-330, y); c.set_source_rgb(*col((40, 36, 40))); c.show_text(n)
    for k in range(4): c.rectangle(-410, 470 + k * 34, 820 if k < 3 else 500, 14); fl(c, (150, 146, 140))
    p = (t - 1.6) / .7
    if p > 0:
        c.new_path(); c.save(); c.translate(-70, -100 + 5 * 92 - 16); c.scale(2.9, .62); c.arc(0, 0, 120, -1.2, -1.2 + TWO * min(1, p) * 1.05); c.restore(); c.set_line_cap(cairo.LINE_CAP_ROUND); st(c, (220, 20, 50), 10); c.set_line_cap(cairo.LINE_CAP_BUTT)
    c.restore()
    thumb(c, 980, 1120, 120, -.7)
def s12(c):
    vgrad(c, 0, H, (40, 24, 46), (20, 12, 26))
    for k in range(9): c.rectangle(0, 140 + k * 210, W, 4); fl(c, (70, 44, 70))
    glow(c, 540, 700, 700, AMBER, .14)
def photo(c, w, reveal=0.0, t=0.0, hat=0.0):
    h = w * 1.15
    c.rectangle(-w / 2, -h / 2, w, h); fl(c, (240, 236, 226))
    pw, ph = w * .88, w * .88; x0, y0 = -pw / 2, -h / 2 + w * .06
    c.save(); c.rectangle(x0, y0, pw, ph); c.clip()
    c.translate(x0, y0); c.scale(pw / 1080, ph / 1080)
    vgrad(c, 0, 1080, (16, 10, 32), (40, 20, 56)); c.new_path(); c.arc(800, 220, 60, 0, TWO); fl(c, (250, 236, 220), .85)
    neon_sea(c, 640, 1080)
    boat(c, 520, 700, 1.25, t, figs=1.0, hat=max(.35, hat), lamp=1.0)
    c.restore()
    c.rectangle(x0, y0, pw, ph); st(c, (60, 50, 60), 3)
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); c.set_font_size(w * .06); c.move_to(x0 + 20, h / 2 - w * .07); c.set_source_rgb(*col(INK)); c.show_text("the last night")
def s12d(c, t, T):
    p = ease((t - .2) / 1.0)
    c.save(); c.translate(540 + 700 * (1 - p), 880); c.rotate(-.06 + .3 * (1 - p)); photo(c, 640, t=t); c.restore()
    thumb(c, 880 + 700 * (1 - p), 1260, 120, -1.0)
def s13d(c, t, T):
    c.save(); c.translate(540, 860); s = 1.0 + .22 * ease(t / T); c.scale(s, s); photo(c, 900, t=t, hat=.35); c.restore()
    glow(c, 340, 760, 200, GOLD, .2 * ease(t / 1.0))
def s14(c): vgrad(c, 0, H, (16, 10, 32), (40, 20, 56)); neon_sea(c, 1250, H)
def s14d(c, t, T):
    # inside the photo, close on the second figure
    end = T - 1.0
    c.new_path(); c.arc(860, 380, 60, 0, TWO); fl(c, (250, 236, 220), .85)
    a = ease((t - .3) / 1.2)
    c.push_group(); holloway_hat(c, 560, 1500, 560, rim=(255, 90, 170), smile=ease((t - 1.6) / .6) * .9); c.pop_group_to_source(); c.paint_with_alpha(.35 + .65 * a)
    glow(c, 560, 700, 500, PINK, .25 * a)
    c.rectangle(0, 1480, W, H); fl(c, (18, 10, 30)); c.rectangle(0, 1480, W, 8); fl(c, PINK, .8)
    if t > end:
        k = min(1, (t - end) / .3); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .85 * k); c.fill()

def K(n): return f"{EPN}_{n}"
def sc(n, bg, d, cy, z, rain): return lambda: mk(bg, d, key=n, cy=cy, z=z, rain=rain)
C = 540
S = {
 K("00"): lambda: mk(lambda c: title_card(c, "PORT SOLACE", "SEASON 2 · EPISODE 6", "DOYLE"), None, z=(1.0, 1.03, 540, 700), rain=0.3),
 K("01"): sc("01", s01, s01d, 1620, (1, 1.08, 560, 1050), .5),
 K("02"): sc("02", lambda c: shop(c, 1560), s02d, 380, (1, 1.05, 600, 1100), 0),
 K("03"): sc("03", s03, s03d, 380, (1, 1.05, C, 1200), 0),
 K("04"): sc("04", s04, s04d, 1620, (1, 1.06, 560, 1100), .6),
 K("05"): sc("05", s05, s05d, 1560, (1, 1.10, 500, 1000), 0),
 K("06"): sc("06", s06, s06d, 380, (1, 1.05, C, 1100), 0),
 K("07"): sc("07", s07, s07d, 1660, (1, 1.06, C, 1200), .3),
 K("08"): sc("08", s08, s08d, 1660, (1, 1.07, C, 1200), .3),
 K("09"): sc("09", s09, s09d, 1620, (1, 1.06, C, 900), 0),
 K("10"): sc("10", s10, s10d, 380, (1, 1.06, C, 1300), .2),
 K("11"): sc("11", s11, s11d, 1620, (1, 1.08, 470, 1150), 0),
 K("12"): sc("12", s12, s12d, 1620, (1, 1.05, C, 900), 0),
 K("13"): sc("13", s12, s13d, 1620, (1, 1.05, C, 900), 0),
 K("14"): sc("14", s14, s14d, 1690, (1, 1.12, 560, 800), .4),
 K("99"): lambda: mk(lambda c: end_card_synth(c, 7, "FIFTH STREET"), None, z=(1.0, 1.02, 540, 960), rain=0.3),
}
Z = {K(n): .08 for n in ("02", "03", "05", "06", "09", "10", "11", "12", "13")}
SOUND = {"rain_default": 0.35, "waves_default": 0.0, "drone": 0.75, "rain": Z, "waves": {K("07"): .7, K("08"): .7, K("14"): .4},
         "hits": [(K("00"), 0.2, 40, 0.5, 2, "thud"), (K("04"), 2.8, 55, 0.5, 3, "thud"), (K("05"), 2.6, 70, 0.5, 5, "thud"), (K("06"), 1.55, 60, 0.5, 4, "thud"),
                  (K("07"), 0.1, 45, 0.5, 2, "thud"), (K("09"), 2.6, 880, 0.1, 5, "bell"), (K("09"), 3.6, 70, 0.6, 5, "thud"), (K("11"), 1.6, 0, 0.25, 0, "whoosh"),
                  (K("12"), 0.2, 0, 0.25, 0, "whoosh"), (K("13"), 0.1, 1320, 0.08, 5, "bell"), (K("14"), 0.3, 40, 0.8, 2, "thud"), (K("14"), DUR[K("14")] - 1.0, 50, 0.8, 3, "thud"), (K("99"), 0.1, 40, 0.5, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=sys.argv[2:] and [K(n) for n in sys.argv[2:]], name=f"sheet_{EPN}", at=(0.3, 0.8))
    else: print(sum(DUR.values())); render_episode(EPN, S, DUR, "Port Solace S2 Ep6 - Doyle.mp4", SOUND)
