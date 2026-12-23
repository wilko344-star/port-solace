import sys, json; sys.path.insert(0, "/home/claude/ep")
from style2 import *
import ep_s24 as E4
from ep_s24 import glow, AMBER, holloway_hat
from ep_s23 import harbour_bg, dock, fog_band, lighthouse_far
from ep_s25 import delia, st, fl, fp, GOLD, TWO
from ep_s28 import anton, bulb_room, table, net_loft, BULB
from ep_s29 import marsh, MARSH, PAPER, INK, door_light
from ep_s30 import screen, oath_scene, city_hall

EPN = "s31"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = {
 "01": "Sunrise. Nova sat in the car with the new notebook on her knees.",
 "02": "Payroll, Q1. One name. D. Calloway. In red ink.",
 "03": "No amount beside it. Just one word. Friday.",
 "04": "The last time a name turned up in red ink... it was hers.",
 "05": "On every screen, the news. Adrian Marsh, arrested on the steps of City Hall.",
 "06": "Detective Ray Holloway. Wanted. Last seen... nowhere.",
 "07": "Pier Four. The net loft door was open. The bulb was still swinging.",
 "08": "Delia was gone. And so was the second Black Book.",
 "09": "Dex was at the end of the pier, watching the water.",
 "10": "“She told me to wait here,” he said. “She said she'd come back.”",
 "11": "Nova showed him the page. “You're not on the payroll, Dex. You're the job.”",
 "12": "Dex's phone buzzed. Unknown number.",
 "13": "A photo. Dex, on the pier. Taken thirty seconds ago.",
 "14": "Underneath it... “Welcome to the payroll, Dexter.”",
 "15": "Across the harbour, a torch flashed. Three times.",
}
PAD = {"02": .6, "03": .8, "04": .8, "05": .5, "06": .8, "08": .7, "10": .6, "11": .9, "12": .6, "13": .7, "14": 1.0, "15": 2.6}
DUR = {f"{EPN}_00": 3.0}
for k in sorted(CAPT): DUR[f"{EPN}_{k}"] = VO[f"{EPN}_{k}"] + PAD.get(k, 0.45)
DUR[f"{EPN}_99"] = 4.0
E4.CAPT = CAPT; mk = E4.mk
RED = (200, 30, 45)

# ---------- props ----------
def lined_page(c, x, y, w, head, rot=-.03, dim=1.0):
    h = w * 1.3; c.translate(x, y); c.rotate(rot)
    c.rectangle(-w / 2 - 20, -h / 2 - 20, w + 40, h + 40); fp(c, (20, 14, 26)); st(c, GOLD, 4)
    c.rectangle(-w / 2, -h / 2, w, h); fl(c, tuple(int(v * dim) for v in (236, 230, 214)))
    for k in range(1, 12): c.move_to(-w / 2 + 20, -h / 2 + k * h / 12); c.line_to(w / 2 - 20, -h / 2 + k * h / 12); st(c, (120, 140, 190), 2, .45)
    c.move_to(-w / 2 + 70, -h / 2); c.line_to(-w / 2 + 70, h / 2); st(c, (220, 90, 110), 2, .6)
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(w * .09)
    c.move_to(-w / 2 + w * .147, -h / 2 + h / 12 * 1.8); c.set_source_rgb(*col(INK)); c.show_text(head)
    return h

def q1_page(c, x, y, w, name=1.0, friday=0.0, circle=0.0, rot=-.03):
    c.save(); h = lined_page(c, x, y, w, "PAYROLL — Q1", rot)
    if name > 0:
        c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); c.set_font_size(w * .11)
        txt = "D. Calloway"; n = int(len(txt) * min(1, name) + .5)
        c.move_to(-w / 2 + w * .147, -h / 2 + h / 12 * 3.8); c.set_source_rgb(*col(RED)); c.show_text(txt[:n])
    if friday > 0:
        c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); c.set_font_size(w * .1)
        txt = "Friday."; n = int(len(txt) * min(1, friday) + .5)
        c.move_to(-w / 2 + w * .235, -h / 2 + h / 12 * 5.8); c.set_source_rgb(*col(INK)); c.show_text(txt[:n])
    if circle > 0:
        c.new_path(); c.save(); c.translate(-w / 2 + w * .44, -h / 2 + h / 12 * 5.5); c.scale(1.9, .7)
        c.arc_negative(0, 0, w * .13, 0, -TWO * min(1, circle)); c.restore(); st(c, PINK, 8)
    c.restore()

def q3_page(c, x, y, w, red=1.0):
    """Season 1 flashback: the old payroll page with N. Reyes added in red ink."""
    c.save(); h = lined_page(c, x, y, w, "PAYROLL — Q3", .04, dim=.8)
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(w * .065)
    for k, s in enumerate(["Cllr. M. Vance  40k", "Judge T. Okafor  25k", "Det. R. Holloway  60k", "Sgt. P. Doyle  8k"]):
        c.move_to(-w / 2 + 100, -h / 2 + h / 12 * (3 + k * 1.2)); c.set_source_rgba(*col(INK), .7); c.show_text(s)
    if red > 0:
        c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); c.set_font_size(w * .11)
        c.move_to(-w / 2 + 100, -h / 2 + h / 12 * 9); c.set_source_rgba(*col(RED), red); c.show_text("N. Reyes")
    c.restore()

def wanted(c, t):
    vgrad(c, 0, H, (40, 30, 34), (16, 12, 16))
    c.rectangle(230, 520, 620, 640); fl(c, PAPER)
    text_center(c, "WANTED", 540, 650, 130, (200, 30, 45))
    c.rectangle(310, 680, 460, 360); fl(c, (30, 22, 40))
    c.save(); c.rectangle(310, 680, 460, 360); c.clip(); holloway_hat(c, 540, 1040, 190, rim=(255, 90, 170)); c.restore()
    text_center(c, "DET. R. HOLLOWAY", 540, 1120, 62, INK)

def news_arrest(c, t):
    oath_scene(c, t, smile=0.0, hat=0.0)

def phone_frame(c, x, y, s, rot=0.0):
    c.translate(x, y); c.rotate(rot)
    rrect(c, -0.5 * s, -1.0 * s, s, 2.0 * s, 0.12 * s); fp(c, (12, 30, 36)); st(c, TEAL, 6, .9)
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(0.06 * s)
    xb, yb, tw, th, xa, ya = c.text_extents("UNKNOWN NUMBER"); c.move_to(-tw / 2, -0.82 * s); c.set_source_rgb(*col(TEAL)); c.show_text("UNKNOWN NUMBER")
    c.rectangle(-0.44 * s, -0.76 * s, 0.88 * s, 3); fl(c, TEAL, .4)

def pier_photo(c, x0, y0, w, h, t=0.0):
    c.save(); c.rectangle(x0, y0, w, h); c.clip(); c.translate(x0, y0); c.scale(w / W, h / (W * 1.0))
    harbour_bg(c, 600); c.rectangle(0, 720, W, 400); fl(c, (22, 16, 24))
    silhouette(c, 540, 760, 150, "x", rim=TEAL)
    c.restore()
    c.rectangle(x0, y0, w, h); st(c, (255, 255, 255), 3, .6)

def photo_phone(c, x, y, s, msg=0.0, t=0.0):
    c.save(); phone_frame(c, x, y, s)
    pier_photo(c, -0.42 * s, -0.68 * s, 0.84 * s, 0.84 * s, t)
    c.select_font_face("Inter"); c.set_font_size(0.042 * s); c.move_to(-0.42 * s, 0.24 * s); c.set_source_rgb(.7, .8, .8); c.show_text("Sent 6:41  ·  Pier Four")
    if msg > 0:
        c.push_group()
        rrect(c, -0.44 * s, 0.32 * s, 0.88 * s, 0.38 * s, 0.05 * s); fl(c, (40, 70, 80))
        c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(0.07 * s); c.set_source_rgb(1, 1, 1)
        c.move_to(-0.38 * s, 0.46 * s); c.show_text("Welcome to the")
        c.move_to(-0.38 * s, 0.58 * s); c.show_text("payroll, Dexter.")
        c.pop_group_to_source(); c.paint_with_alpha(min(1, msg))
    c.restore()

# ---------- scenes ----------
def s01(c):
    road(c, 1100); sun(c, 540, 1100, 300); skyline(c, 1100, 140)
    car_back(c, 540, 1560, 760)
def s01d(c, t, T):
    silhouette(c, 380, 1270, 70, "nova", rim=PINK)  # Nova in the driver's seat, seen through the rear window
def s02(c): lamp_room(c, 540)
def s02d(c, t, T): q1_page(c, 540, 820, 680, name=(t - 1.6) / 1.2)
def s03(c): lamp_room(c, 540)
def s03d(c, t, T): q1_page(c, 540, 820, 680, name=1, friday=(t - 1.3) / .8, circle=(t - 2.3) / .8)
def s04(c): vgrad(c, 0, H, (20, 18, 24), (6, 5, 8)); glow(c, 540, 820, 700, (200, 30, 45), .14)
def s04d(c, t, T):
    q3_page(c, 540, 820, 680, red=ease((t - 1.4) / .8))
    c.rectangle(0, 0, W, H); fl(c, (40, 30, 30), .12)
def s05(c): vgrad(c, 0, H, (10, 8, 20), (4, 3, 10))
def s05d(c, t, T): screen(c, 540, 860, 940, news_arrest, t=t, lower="MARSH ARRESTED")
def s06(c): vgrad(c, 0, H, (10, 8, 20), (4, 3, 10))
def s06d(c, t, T): screen(c, 540, 860, 940, wanted, t=t, rgb=PINK, lower="LAST SEEN: NOWHERE")
def s07(c): harbour_bg(c, 1150); dock(c, 1560); net_loft(c, 540, 1560, 1.0, lit=0.0)
def s07d(c, t, T):
    sw = .5 + .5 * math.sin(t * 3.0)
    c.rectangle(560, 1260, 160, 300); fl(c, (8, 5, 10))
    door_light(c, 560, 1260, 160, 300, 0.55 + .35 * sw)
    c.save(); c.rectangle(560, 1260, 160, 300); c.clip()
    bx = 640 + 50 * math.sin(t * 3.0); c.move_to(640, 1260); c.line_to(bx, 1340); st(c, (20, 14, 20), 3)
    c.new_path(); c.arc(bx, 1350, 12, 0, TWO); fl(c, (255, 246, 214)); c.restore()
def s08(c): bulb_room(c); table(c, 1420)
def s08d(c, t, T):
    a = ease((t - .8) / .8)
    c.set_dash([18, 12]); c.move_to(370, 1410); c.line_to(710, 1410); c.line_to(660, 1380); c.line_to(420, 1380); c.close_path(); st(c, GOLD, 4, a); c.set_dash([])
    anton(c, "GONE", 540, 1300, 90, (255, 214, 120), a)
def s09(c): harbour_bg(c, 1150); dock(c, 1560); lighthouse_far(c, 180, 1150, 330)
def s09d(c, t, T):
    silhouette(c, 600, 1560, 170, "x", rim=TEAL); fog_band(c, t, 1200, .25)
def s10(c): vgrad(c, 0, H, (22, 12, 36), (6, 4, 14)); glow(c, 540, 1100, 700, TEAL, .14)
def s10d(c, t, T):
    silhouette(c, 540, H + 150, 600, "dex", rim=TEAL)
    c.push_group(); delia(c, 860, 1000, 180, eyes=0.0); c.pop_group_to_source(); c.paint_with_alpha(.25 + .1 * math.sin(t * 2))
def s11(c): harbour_bg(c, 1150); dock(c, 1700)
def s11d(c, t, T):
    silhouette(c, 230, 2000, 360, "nova", rim=PINK)
    silhouette(c, 860, 2020, 330, "dex", rim=TEAL)
    q1_page(c, 540, 1000, 440, name=1, friday=1, rot=.04)
def s12(c): vgrad(c, 0, H, (22, 12, 36), (6, 4, 14)); glow(c, 540, 900, 700, TEAL, .16)
def s12d(c, t, T):
    rot = .05 * math.sin(t * 60) * (1 if (t % .8) < .4 else 0)
    phone(c, 540, 860, 560, "6:41", "Monday", [("UNKNOWN NUMBER", "1 new photo")], rot=rot, glow=TEAL)
def s13(c): vgrad(c, 0, H, (22, 12, 36), (6, 4, 14)); glow(c, 540, 900, 700, TEAL, .16)
def s13d(c, t, T): photo_phone(c, 540, 840, 560, msg=0.0, t=t)
def s14(c): s13(c)
def s14d(c, t, T): photo_phone(c, 540, 840, 560, msg=ease((t - 1.0) / .5), t=t)
def s15(c): harbour_bg(c, 1150); lighthouse_far(c, 820, 1150, 360); dock(c, 1640)
def s15d(c, t, T):
    for k in range(3):
        f = max(0, 1 - abs(t - (1.0 + k * .7)) / .18)
        if f > 0:
            glow(c, 300, 1120, 160, (255, 250, 210), .8 * f); c.new_path(); c.arc(300, 1120, 10, 0, TWO); fl(c, (255, 255, 230), f)
    silhouette(c, 420, 1900, 170, "x", rim=PINK); silhouette(c, 680, 1900, 160, "x", rim=TEAL)
    end = T - 1.0
    if t > end:
        k = min(1, (t - end) / .3); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .85 * k); c.fill()

def K(n): return f"{EPN}_{n}"
def sc(n, bg, d, cy, z, rain): return lambda: mk(bg, d, key=n, cy=cy, z=z, rain=rain)
C = 540
S = {
 K("00"): lambda: mk(lambda c: title_card(c, "PORT SOLACE", "SEASON 3 · EPISODE 1", "PAYROLL Q1"), None, z=(1.0, 1.03, 540, 700), rain=0.3),
 K("01"): sc("01", s01, s01d, 380, (1, 1.04, C, 1300), .2),
 K("02"): sc("02", s02, s02d, 1650, (1, 1.04, C, 900), 0),
 K("03"): sc("03", s03, s03d, 1650, (1, 1.05, C, 900), 0),
 K("04"): sc("04", s04, s04d, 1650, (1, 1.04, C, 900), 0),
 K("05"): sc("05", s05, s05d, 1600, (1, 1.03, C, 900), 0),
 K("06"): sc("06", s06, s06d, 1600, (1, 1.03, C, 900), 0),
 K("07"): sc("07", s07, s07d, 380, (1, 1.05, C, 1300), .3),
 K("08"): sc("08", s08, s08d, 380, (1, 1.04, C, 1300), 0),
 K("09"): sc("09", s09, s09d, 1780, (1, 1.04, C, 1300), .3),
 K("10"): sc("10", s10, s10d, 400, (1, 1.04, C, 1100), .2),
 K("11"): sc("11", s11, s11d, 380, (1, 1.04, C, 1100), .3),
 K("12"): sc("12", s12, s12d, 1650, (1, 1.03, C, 900), 0),
 K("13"): sc("13", s13, s13d, 1680, (1, 1.03, C, 900), 0),
 K("14"): sc("14", s14, s14d, 1680, (1, 1.04, C, 900), 0),
 K("15"): sc("15", s15, s15d, 380, (1, 1.04, C, 1300), .3),
 K("99"): lambda: mk(lambda c: end_card_synth(c, 2, "THREE FLASHES"), None, z=(1.0, 1.02, 540, 960), rain=0.3),
}
Z = {K(n): .05 for n in ("02", "03", "04", "05", "06", "10", "12", "13", "14")}
SOUND = {"rain_default": 0.35, "waves_default": 0.0, "drone": 0.75, "rain": Z, "waves": {K("07"): .4, K("09"): .6, K("11"): .5, K("15"): .6},
         "hits": [(K("00"), 0.2, 40, 0.5, 2, "thud"), (K("02"), 1.6, 45, 0.5, 3, "thud"),
                  (K("03"), 2.3, 0, 0.3, 0, "whoosh"), (K("04"), 1.4, 50, 0.5, 3, "thud"),
                  (K("05"), 0.1, 0, 0.3, 0, "whoosh"), (K("06"), 0.2, 50, 0.5, 3, "thud"),
                  (K("08"), 0.8, 45, 0.4, 3, "thud"), (K("11"), 2.6, 50, 0.5, 3, "thud"),
                  (K("12"), 0.1, 60, 0.3, 4, "thud"), (K("13"), 0.2, 0, 0.3, 0, "whoosh"),
                  (K("14"), 1.0, 45, 0.7, 3, "thud"),
                  (K("15"), 1.0, 60, 0.25, 4, "thud"), (K("15"), 1.7, 60, 0.25, 4, "thud"), (K("15"), 2.4, 60, 0.25, 4, "thud"),
                  (K("15"), DUR[K("15")] - 1.0, 50, 0.8, 3, "thud"), (K("99"), 0.1, 40, 0.5, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=sys.argv[2:] and [K(n) for n in sys.argv[2:]], name=f"sheet_{EPN}", at=(0.3, 0.85))
    else: print(sum(DUR.values())); render_episode(EPN, S, DUR, "Port Solace S3 Ep1 - Payroll Q1.mp4", SOUND)
