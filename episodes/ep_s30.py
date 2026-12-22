import sys, json; sys.path.insert(0, "/home/claude/ep")
from style2 import *
import ep_s24 as E4
from ep_s24 import glow, AMBER, holloway_hat
from ep_s23 import harbour_bg, dock, fog_band
from ep_s25 import delia, serif, stamp, st, fl, fp, GOLD, TWO, padlock
from ep_s26 import boat, photo, wake
from ep_s27 import flames, pawnfront, shutter, smoke, sparks
from ep_s28 import anton, bulb_room, table, net_loft, BULB
from ep_s29 import marsh, tv, q4_page, MARSH, PAPER, INK, door_light

EPN = "s30"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = {
 "01": "Pier Four. On the little TV, Marsh was still smiling.",
 "02": "“The night of the fire, Holloway came for the photo,” said Dex. “Marsh was with him.”",
 "03": "“Marsh padlocked the shutter. Holloway lit the match. I was already out the back.”",
 "04": "“If they thought I was dead, they'd stop looking. So... don't look for me.”",
 "05": "Delia picked up the photo of her boat. The last night.",
 "06": "“Holloway gave me a choice,” she said. “Disappear... or Dexter would.”",
 "07": "“So I disappeared. He signed the report himself. Lost at sea.”",
 "08": "“And they've paid me every month since. To stay dead.”",
 "09": "Nova took out the original page. “Marsh is sworn in at sunrise. Live, on every screen.”",
 "10": "6:00am. The steps of City Hall. Marsh raised his hand for the oath.",
 "11": "Dex was in the TV van. One lock. Twenty seconds.",
 "12": "Every screen in Port Solace changed. A. Marsh. 70k a month.",
 "13": "Then the photo. The boat. The wide-brim hat.",
 "14": "Marsh stopped smiling. And behind him... Holloway was gone.",
 "15": "Nova walked back to her car. A bag on the back seat. Just like the first night.",
 "16": "Inside, a new notebook. Payroll, Q1. And the first name on it... D. Calloway.",
}
PAD = {"02": .5, "03": .6, "04": .8, "06": .7, "07": .6, "08": .9, "09": .6, "11": .6, "12": .9, "13": .7, "14": 1.0, "15": .7, "16": 3.0}
DUR = {f"{EPN}_00": 3.0}
for k in sorted(CAPT): DUR[f"{EPN}_{k}"] = VO[f"{EPN}_{k}"] + PAD.get(k, 0.45)
DUR[f"{EPN}_99"] = 4.5
E4.CAPT = CAPT; mk = E4.mk
RED = (200, 30, 45)

# ---------- props ----------
def screen(c, x, y, w, draw, t=0.0, glow_a=.35, lower=None, rgb=MARSH):
    """A TV whose picture is drawn by draw(c, t) in full-frame coordinates."""
    h = w * .78; x0, y0 = x - w / 2, y - h / 2
    glow(c, x, y, w * .9, rgb, glow_a)
    rrect(c, x0 - w * .06, y0 - w * .06, w * 1.12, h + w * .12, w * .05); fp(c, (16, 12, 22)); st(c, (70, 60, 90), 4)
    c.save(); c.rectangle(x0, y0, w, h); c.clip(); c.translate(x0, y0 + h / 2); c.scale(w / W, w / W); c.translate(0, -H * .48)
    draw(c, t)
    c.restore()
    if lower:
        c.rectangle(x0, y0 + h * .78, w, h * .16); fl(c, (200, 20, 40), .92)
        c.select_font_face("Anton"); c.set_font_size(h * .11); xb, yb, tw, th, xa, ya = c.text_extents(lower)
        c.move_to(x - tw / 2 - xb, y0 + h * .9); c.set_source_rgb(1, 1, 1); c.show_text(lower)
    for k in range(0, int(h), 6): c.rectangle(x0, y0 + k, w, 2); fl(c, (0, 0, 0), .12)

def oath_scene(c, t, smile=1.0, hat=1.0, hand=0.0):
    synth_sky(c, 1500); sun(c, 540, 1500, 420)
    city_hall(c, 540, 1500, 1.1)
    if hat > 0:
        c.push_group(); holloway_hat(c, 840, 1420, 300, rim=(255, 90, 170), smile=.9); c.pop_group_to_source(); c.paint_with_alpha(hat)
    marsh(c, 470, 1560, 430, eyes=.9, smile=smile)
    if hand > 0:
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(650, 1450); c.line_to(650 + 90 * hand, 1450 - 380 * hand); st(c, (20, 14, 30), 70)
        c.move_to(650, 1450); c.line_to(650 + 90 * hand, 1450 - 380 * hand); st(c, MARSH, 4); c.set_line_cap(cairo.LINE_CAP_BUTT)
    rrect(c, 160, 1500, 760, 600, 24); fp(c, (20, 30, 60)); st(c, MARSH, 6)
    anton(c, "THE OATH", 540, 1680, 150, (255, 255, 255))

def city_hall(c, cx=540, base=1350, s=1.0):
    w = 820 * s
    c.move_to(cx - w / 2 - 30, base - 640 * s); c.line_to(cx, base - 860 * s); c.line_to(cx + w / 2 + 30, base - 640 * s); c.close_path(); fp(c, (22, 14, 40)); st(c, TEAL, 4)
    c.rectangle(cx - w / 2, base - 640 * s, w, 640 * s); fl(c, (18, 10, 32))
    for k in range(6):
        x = cx - w / 2 + 50 * s + k * (w - 100 * s) / 5
        c.rectangle(x - 26 * s, base - 600 * s, 52 * s, 560 * s); fp(c, (40, 28, 66)); st(c, TEAL, 2, .6)
    c.new_path(); c.arc(cx, base - 740 * s, 48 * s, 0, TWO); fp(c, (240, 230, 210)); st(c, TEAL, 3)
    c.move_to(cx, base - 740 * s); c.line_to(cx, base - 776 * s); c.move_to(cx, base - 740 * s); c.line_to(cx + 24 * s, base - 740 * s); st(c, INK, 4)
    text_center(c, "CITY HALL", cx, base - 670 * s, 40 * s, (255, 214, 232))
    for k in range(5):
        c.rectangle(cx - w / 2 - 40 - k * 30, base + k * 34, w + 80 + k * 60, 34); fl(c, (30 + k * 4, 20, 44))

def page_screen(c, t):
    c.rectangle(0, 0, W, H); fl(c, PAPER)
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(84)
    c.move_to(200, 600); c.set_source_rgb(*col(INK)); c.show_text("PAYROLL — Q4")
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); c.set_font_size(112)
    c.move_to(170, 945); c.set_source_rgb(*col(RED)); c.show_text("A. Marsh 70k")
    c.new_path(); c.save(); c.translate(540, 900); c.scale(2.2, .6); c.arc(0, 0, 200, 0, TWO); c.restore(); st(c, PINK, 14)

def photo_screen(c, t):
    vgrad(c, 0, H, (30, 20, 26), (10, 6, 10))
    c.save(); c.translate(540, 940); photo(c, 880, t=t, hat=1.0); c.restore()

def report(c, x, y, w, sig=1.0, rot=.03):
    h = w * 1.3; c.save(); c.translate(x, y); c.rotate(rot)
    c.rectangle(-w / 2, -h / 2, w, h); fl(c, PAPER)
    c.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(w * .07)
    c.set_source_rgb(*col(INK)); xb, yb, tw, th, xa, ya = c.text_extents("INCIDENT REPORT"); c.move_to(-tw / 2, -h / 2 + w * .14); c.show_text("INCIDENT REPORT")
    c.rectangle(-w * .42, -h / 2 + w * .19, w * .84, 3); fl(c, INK)
    c.select_font_face("DejaVu Sans Mono"); c.set_font_size(w * .05)
    rows = [("VESSEL:", "D. KANE"), ("STATUS:", "MISSING"), ("TIME:", "06:10")]
    for k, (a, b) in enumerate(rows):
        yy = -h / 2 + w * .32 + k * w * .11; c.move_to(-w * .4, yy); c.show_text(a); c.move_to(-w * .02, yy); c.show_text(b)
    c.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(w * .1)
    c.set_source_rgb(*col(RED)); xb, yb, tw, th, xa, ya = c.text_extents("LOST AT SEA"); c.move_to(-tw / 2, -h / 2 + w * .78); c.show_text("LOST AT SEA")
    c.select_font_face("DejaVu Sans Mono"); c.set_font_size(w * .045); c.set_source_rgb(*col(INK)); c.move_to(-w * .4, h / 2 - w * .2); c.show_text("SIGNED:")
    if sig > 0:
        c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); c.set_font_size(w * .1)
        c.set_source_rgba(.1, .12, .35, sig); c.move_to(-w * .1, h / 2 - w * .18); c.show_text("R. Holloway")
    c.restore()

def envelope(c, x, y, w, rot=0.0, label="D.K."):
    h = w * .6; c.save(); c.translate(x, y); c.rotate(rot)
    c.rectangle(-w / 2, -h / 2, w, h); fp(c, (214, 190, 140)); st(c, (120, 90, 60), 3)
    c.move_to(-w / 2, -h / 2); c.line_to(0, h * .08); c.line_to(w / 2, -h / 2); st(c, (150, 120, 80), 3)
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); c.set_font_size(w * .16)
    xb, yb, tw, th, xa, ya = c.text_extents(label); c.move_to(-tw / 2, h * .36); c.set_source_rgb(*col(INK)); c.show_text(label)
    c.restore()

def van(c, x, base, s, door=0.0):
    w, h = 820 * s, 420 * s; x0 = x - w / 2
    rrect(c, x0, base - h, w, h, 40 * s); fp(c, (40, 30, 60)); st(c, TEAL, 4)
    c.rectangle(x0 + w * .72, base - h + 30 * s, w * .22, h * .38); fp(c, (20, 40, 60)); st(c, TEAL, 3)
    anton(c, "SOLACE TV", x0 + w * .36, base - h * .55, 80 * s, (255, 214, 232))
    anton(c, "LIVE", x0 + w * .36, base - h * .3, 56 * s, (255, 90, 110))
    for wx in (x0 + w * .2, x0 + w * .8):
        c.new_path(); c.arc(wx, base, 70 * s, 0, TWO); fp(c, (14, 10, 20)); st(c, (90, 80, 110), 4)
    # dish
    c.move_to(x0 + w * .3, base - h); c.line_to(x0 + w * .3, base - h - 120 * s); st(c, (130, 120, 150), 8)
    c.save(); c.translate(x0 + w * .3, base - h - 150 * s); c.rotate(-.5); c.scale(1, .45); c.new_path(); c.arc(0, 0, 110 * s, 0, math.pi); c.restore(); fp(c, (200, 200, 220)); st(c, TEAL, 3)

def back_seat(c):
    vgrad(c, 0, H, (40, 20, 50), (10, 6, 16))
    # rear window with sunrise
    c.save(); rrect(c, 120, 220, 840, 520, 80); c.clip()
    synth_sky(c, 700); sun(c, 540, 720, 260); skyline(c, 720, 90, dim=.6)
    c.restore(); rrect(c, 120, 220, 840, 520, 80); st(c, (10, 6, 14), 40)
    rrect(c, 40, 900, 1000, 700, 60); fp(c, (34, 22, 44)); st(c, PINK, 4, .5)  # seat back
    rrect(c, 0, 1500, W, 600, 40); fl(c, (26, 16, 34))  # seat base
    for k in range(4): c.rectangle(120 + k * 240, 960, 6, 560); fl(c, (20, 12, 28))

def bag(c, x, y, s, a=1.0):
    c.push_group()
    c.move_to(x - .6 * s, y); c.curve_to(x - .65 * s, y - .5 * s, x - .5 * s, y - .62 * s, x, y - .64 * s); c.curve_to(x + .5 * s, y - .62 * s, x + .65 * s, y - .5 * s, x + .6 * s, y); c.close_path()
    fp(c, (22, 16, 26)); st(c, AMBER, 5)
    c.new_path(); c.arc(x, y - .64 * s, .22 * s, math.pi, TWO); st(c, (60, 50, 70), 14)
    c.move_to(x - .5 * s, y - .5 * s); c.line_to(x + .5 * s, y - .5 * s); st(c, (90, 80, 100), 4)
    c.pop_group_to_source(); c.paint_with_alpha(a)

def new_book(c, x, y, w, reveal=0.0, t=0.0):
    h = w * 1.3; c.save(); c.translate(x, y); c.rotate(-.03)
    c.rectangle(-w / 2 - 20, -h / 2 - 20, w + 40, h + 40); fp(c, (20, 14, 26)); st(c, GOLD, 4)
    c.rectangle(-w / 2, -h / 2, w, h); fl(c, (236, 230, 214))
    for k in range(1, 12): c.move_to(-w / 2 + 20, -h / 2 + k * h / 12); c.line_to(w / 2 - 20, -h / 2 + k * h / 12); st(c, (120, 140, 190), 2, .45)
    c.move_to(-w / 2 + 70, -h / 2); c.line_to(-w / 2 + 70, h / 2); st(c, (220, 90, 110), 2, .6)
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(w * .09)
    c.move_to(-w / 2 + 100, -h / 2 + h / 12 * 1.8); c.set_source_rgb(*col(INK)); c.show_text("PAYROLL — Q1")
    if reveal > 0:
        c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); c.set_font_size(w * .11)
        txt = "D. Calloway"; n = int(len(txt) * min(1, reveal) + .5)
        c.move_to(-w / 2 + 100, -h / 2 + h / 12 * 3.8); c.set_source_rgb(*col(RED)); c.show_text(txt[:n])
    c.restore()

def end_card_finale(c):
    vgrad(c, 0, H, (12, 8, 30), (30, 10, 50))
    sun(c, 540, 1150, 260); skyline(c, 1150, 120, dim=0.6); neon_sea(c, 1150, H)
    c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, 0.45); c.fill()
    text_center(c, "END OF SEASON TWO", 540, 880, 104, (255, 214, 232))
    text_center(c, "NEXT", 540, 980, 44, TEAL)
    text_center(c, "SEASON THREE", 540, 1090, 110, (255, 255, 255))
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(34)
    t = "Subscribe so you don't miss it"; xb, yb, tw, th, xa, ya = c.text_extents(t); c.move_to(540 - tw / 2, 1160); c.set_source_rgb(.85, .85, .9); c.show_text(t)

def live_screen(c, t): oath_scene(c, t)

# ---------- scenes ----------
def s01(c): bulb_room(c, x=540, floor=1560); c.rectangle(560, 1260, 420, 300); fl(c, (46, 28, 34))
def s01d(c, t, T):
    screen(c, 770, 1080, 330, live_screen, t=t, glow_a=.45)
    delia(c, 230, 1560, 210, eyes=.9)
    silhouette(c, 560, 1820, 190, "nova", rim=PINK)
    silhouette(c, 860, 1900, 170, "dex", rim=TEAL)
def s02(c):
    vgrad(c, 0, H, (40, 14, 30), (10, 4, 10)); street_glow = None
    pawnfront(c, 540, 1350, .95, burnt=.3)
def s02d(c, t, T):
    a = ease(t / 1.2)
    c.push_group(); holloway_hat(c, 380, 1600, 250, rim=(255, 90, 170)); marsh(c, 720, 1600, 230, smile=0, eyes=.7, rosette=False); c.pop_group_to_source(); c.paint_with_alpha(a)
    c.rectangle(0, 1600, W, H); fl(c, (20, 10, 18))
def s03(c): vgrad(c, 0, H, (50, 16, 30), (12, 4, 10))
def s03d(c, t, T):
    shutter(c, 140, 560, 800, 900, burnt=.2)
    lk = ease(t / .8)
    padlock(c, 540, 1180 - 40 * (1 - lk), 110, 1 - lk)
    f = ease((t - 1.8) / .8)
    if f > 0: flames(c, 140, 940, 1460, 420 * f, t, a=f); smoke(c, 540, 600, t, a=.5 * f)
    a = ease((t - 3.4) / .6)
    if a > 0:
        c.push_group(); silhouette(c, 900, 1900, 220, "dex", rim=TEAL); c.pop_group_to_source(); c.paint_with_alpha(a)
        anton(c, "OUT THE BACK", 380, 1760, 70, (150, 255, 245), a)
    c.rectangle(0, 1900, W, H); fl(c, (16, 8, 14))
def s04(c): vgrad(c, 0, H, (22, 12, 36), (6, 4, 14)); glow(c, 540, 1000, 700, TEAL, .14)
def s04d(c, t, T):
    silhouette(c, 380, H + 100, 640, "dex", rim=TEAL)
    phone(c, 820, 560, 260, "6:02", "Sent", [("TO: NOVA", "Don't look for me.")], rot=.08, glow=TEAL)
def s05(c): vgrad(c, 0, H, (30, 14, 46), (6, 4, 14)); glow(c, 540, 900, 760, GOLD, .18)
def s05d(c, t, T):
    p = ease(t / 1.2)
    c.save(); c.translate(540, 820 + 200 * (1 - p)); c.rotate(-.05 * (1 - p)); photo(c, 760, t=t, hat=1.0); c.restore()
def s06(c): vgrad(c, 0, H, (16, 10, 32), (40, 20, 56)); c.new_path(); c.arc(800, 300, 70, 0, TWO); fl(c, (250, 236, 220), .85); neon_sea(c, 1000, H)
def s06d(c, t, T):
    boat(c, 540, 1050, 1.6, t, figs=1.0, hat=1.0, lamp=1.0)
    wake(c, 540, 1050, t)
def s07(c): vgrad(c, 0, H, (26, 16, 30), (8, 5, 12)); glow(c, 540, 900, 700, BULB, .2)
def s07d(c, t, T):
    report(c, 540, 820, 680, sig=ease((t - 1.8) / 1.0))
def s08(c): bulb_room(c); table(c, 1420)
def s08d(c, t, T):
    for k in range(7):
        a = ease((t - .2 - k * .35) / .3)
        if a > 0: envelope(c, 300 + k * 80, 1380 - k * 14 - 200 * (1 - a), 260, rot=-.2 + k * .07)
    delia(c, 540, 1000, 300, eyes=.9)
def s09(c): lamp_room(c, 540)
def s09d(c, t, T):
    silhouette(c, 540, H + 520, 700, "nova", rim=PINK)
    q4_page(c, 540, 760, 640, fold=ease(t / .8), circle=ease((t - 1.0) / .8), rot=-.03)
def s10(c): pass
def s10d(c, t, T):
    oath_scene(c, t, hand=ease((t - 2.6) / .8))
def s11(c): road(c, 1100)
def s11d(c, t, T):
    van(c, 540, 1500, 1.0)
    o = ease((t - 1.6) / .5)
    padlock(c, 760, 1260, 50, o)
    silhouette(c, 860, 1850, 200, "dex", rim=TEAL)
    rrect(c, 120, 1640, 380, 150, 26); fp(c, (8, 6, 12)); st(c, TEAL, 5)
    anton(c, f"0:{max(0, 20 - int(t * 4.6)):02d}", 310, 1760, 110, (200, 250, 255))
def s12(c): vgrad(c, 0, H, (16, 8, 30), (6, 3, 12)); skyline(c, 700, 160, dim=.5)
def s12d(c, t, T):
    sw = t > .5
    for i in range(3):
        for j in range(2):
            if sw: screen(c, 220 + i * 320, 640 + j * 400, 250, page_screen, t=t, glow_a=.25, rgb=PINK)
            else: tv(c, 220 + i * 320, 640 + j * 400, 250, t=t, glow_a=.2)
    if sw:
        a = ease((t - .9) / .5); c.push_group(); screen(c, 540, 1000, 760, page_screen, t=t, glow_a=.4, rgb=PINK, lower="LIVE · CITY HALL"); c.pop_group_to_source(); c.paint_with_alpha(a)
    c.rectangle(0, 1100, W, 40); fl(c, (12, 6, 22))
def s13(c): vgrad(c, 0, H, (10, 8, 20), (4, 3, 10))
def s13d(c, t, T):
    screen(c, 540, 860, 940, photo_screen, t=t, glow_a=.35, rgb=PINK, lower="LIVE · CITY HALL")
def s14(c): vgrad(c, 0, H, (10, 8, 20), (4, 3, 10))
def s14d(c, t, T):
    hat = 1 - ease((t - 1.8) / 1.0)
    screen(c, 540, 860, 940, lambda cc, tt: oath_scene(cc, tt, smile=max(0, 1 - t / .8) * 1.0 if t < .8 else 0, hat=hat), t=t, lower="LIVE · CITY HALL")
def s15(c): back_seat(c)
def s15d(c, t, T):
    bag(c, 560, 1500, 520, a=ease((t - 2.8) / .8))
def s16(c): lamp_room(c, 540)
def s16d(c, t, T):
    end = T - 1.0
    new_book(c, 540, 820, 680, reveal=(t - 3.6) / 1.2, t=t)
    if t > end:
        k = min(1, (t - end) / .3); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .85 * k); c.fill()

def K(n): return f"{EPN}_{n}"
def sc(n, bg, d, cy, z, rain): return lambda: mk(bg, d, key=n, cy=cy, z=z, rain=rain)
C = 540
S = {
 K("00"): lambda: mk(lambda c: title_card(c, "PORT SOLACE", "SEASON 2 · EPISODE 10", "SUNRISE"), None, z=(1.0, 1.03, 540, 700), rain=0.3),
 K("01"): sc("01", s01, s01d, 380, (1, 1.04, C, 1100), 0),
 K("02"): sc("02", s02, s02d, 1780, (1, 1.04, C, 1100), .2),
 K("03"): sc("03", s03, s03d, 330, (1, 1.04, C, 1000), 0),
 K("04"): sc("04", s04, s04d, 1150, (1, 1.04, C, 900), 0),
 K("05"): sc("05", s05, s05d, 1640, (1, 1.04, C, 900), 0),
 K("06"): sc("06", s06, s06d, 1620, (1, 1.05, C, 1000), .3),
 K("07"): sc("07", s07, s07d, 1600, (1, 1.04, C, 900), 0),
 K("08"): sc("08", s08, s08d, 300, (1, 1.04, C, 1100), 0),
 K("09"): sc("09", s09, s09d, 1420, (1, 1.04, C, 900), 0),
 K("10"): sc("10", s10, s10d, 380, (1, 1.04, C, 1100), 0),
 K("11"): sc("11", s11, s11d, 380, (1, 1.04, C, 1300), .2),
 K("12"): sc("12", s12, s12d, 1620, (1, 1.04, C, 900), .3),
 K("13"): sc("13", s13, s13d, 1600, (1, 1.03, C, 900), 0),
 K("14"): sc("14", s14, s14d, 1600, (1, 1.04, C, 900), 0),
 K("15"): sc("15", s15, s15d, 1660, (1, 1.04, C, 1200), 0),
 K("16"): sc("16", s16, s16d, 1650, (1, 1.05, C, 900), 0),
 K("99"): lambda: mk(end_card_finale, None, z=(1.0, 1.02, 540, 960), rain=0.3),
}
Z = {K(n): .05 for n in ("03", "04", "05", "07", "09", "12", "13", "14", "15", "16")}
SOUND = {"rain_default": 0.35, "waves_default": 0.0, "drone": 0.75, "rain": Z, "waves": {K("06"): .7, K("01"): .3},
         "hits": [(K("00"), 0.2, 40, 0.5, 2, "thud"), (K("03"), 0.8, 60, 0.5, 4, "thud"),
                  (K("03"), 1.8, 0, 0.3, 0, "whoosh"), (K("07"), 1.8, 50, 0.4, 3, "thud"),
                  (K("09"), 0.1, 0, 0.3, 0, "whoosh"), (K("11"), 1.6, 60, 0.4, 4, "thud"),
                  (K("12"), 0.5, 0, 0.3, 0, "whoosh"), (K("12"), 0.6, 60, 0.6, 4, "thud"),
                  (K("13"), 0.2, 50, 0.5, 3, "thud"), (K("14"), 1.8, 0, 0.3, 0, "whoosh"),
                  (K("15"), 2.8, 45, 0.6, 3, "thud"), (K("16"), 3.6, 40, 0.8, 2, "thud"),
                  (K("16"), DUR[K("16")] - 1.0, 50, 0.8, 3, "thud"), (K("99"), 0.1, 40, 0.5, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=sys.argv[2:] and [K(n) for n in sys.argv[2:]], name=f"sheet_{EPN}", at=(0.3, 0.85))
    else: print(sum(DUR.values())); render_episode(EPN, S, DUR, "Port Solace S2 Ep10 - Sunrise.mp4", SOUND)
