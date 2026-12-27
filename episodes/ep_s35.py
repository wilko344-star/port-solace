import sys, json; sys.path.insert(0, "/home/claude/ep")
from style2 import *
import ep_s24 as E4
from ep_s24 import glow, AMBER, ticket_shape, TW, TH, hand_text, thumb
from ep_s23 import harbour_bg, dock, fog_band
from ep_s25 import st, fl, fp, GOLD, TWO, delia, boy, serif
from ep_s28 import anton, BULB
from ep_s31 import RED, q1_page, phone_frame
from ep_s33 import bank_slip
from ep_s34 import fish_market, lamp_post, crates, torn_page, briefcase

EPN = "s35"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = {
 "01": "The buyer stepped into the lamplight. And it wasn't Holloway.",
 "02": "He was older. Slower. He leaned on a walking stick.",
 "03": "Delia gave him the page. He tipped his hat... and walked back into the dark.",
 "04": "Delia went the other way. She never looked back.",
 "05": "Where he'd stood, something lay on the wet boards. A pawn ticket.",
 "06": "Calloway Pawn & Loan. Ticket No. 0002.",
 "07": "Dex went very still. “I know this hand. My dad wrote the first tickets himself.”",
 "08": "Daniel Calloway. He opened the shop 20 years ago. The year Delia vanished, he left town too.",
 "09": "“D. Calloway,” said Nova. “It was never you, Dex. It was him.”",
 "10": "She turned the ticket over. The ink was still wet.",
 "11": "Paid in full. Monday. Signed... D.C.",
 "12": "Monday. The day the 90k went in.",
 "13": "Then Dex's phone buzzed. Unknown number.",
 "14": "A photo of us, behind the crates. Taken one minute ago.",
 "15": "And one line.",
 "16": "“Hello, son.”",
}
PAD = {"01": .6, "02": .6, "03": .6, "04": .7, "06": .8, "07": .7, "08": .6, "09": .8, "10": .7, "11": 1.0, "12": .7, "13": .5, "14": .6, "15": .5, "16": 3.0}
DUR = {f"{EPN}_00": 3.0}
for k in sorted(CAPT): DUR[f"{EPN}_{k}"] = VO[f"{EPN}_{k}"] + PAD.get(k, 0.45)
DUR[f"{EPN}_99"] = 4.0
E4.CAPT = CAPT; mk = E4.mk
SILVER = (190, 205, 225)

# ---------- props ----------
def father(c, x, y, s, rim=SILVER, lift=0.0, stick=True, a=1.0):
    """Daniel Calloway: older, stooped, wide-brim hat with grey band, scarf, walking stick. y = bottom of shoulders."""
    if a < 1: c.push_group()
    c.save(); c.translate(x, y); c.rotate(-.06); c.translate(-x, -y)  # a slight stoop
    silhouette(c, x, y, s, "x", rim=rim)
    # scarf
    c.move_to(x - .32 * s, y - .74 * s); c.curve_to(x - .1 * s, y - .6 * s, x + .1 * s, y - .6 * s, x + .32 * s, y - .74 * s)
    c.line_to(x + .2 * s, y - .5 * s); c.line_to(x + .26 * s, y - .1 * s); c.line_to(x + .1 * s, y - .1 * s); c.line_to(x + .04 * s, y - .5 * s)
    c.curve_to(x - .1 * s, y - .5 * s, x - .26 * s, y - .56 * s, x - .32 * s, y - .74 * s); c.close_path(); fp(c, (90, 96, 110)); st(c, rim, max(2, s * .014))
    hy = y - 1.5 * s - lift * s * .35
    c.move_to(x - 0.34 * s, hy); c.curve_to(x - 0.34 * s, hy - 0.45 * s, x - 0.1 * s, hy - 0.42 * s, x, hy - 0.36 * s); c.curve_to(x + 0.1 * s, hy - 0.42 * s, x + 0.34 * s, hy - 0.45 * s, x + 0.34 * s, hy); c.close_path()
    fp(c, (24, 20, 30)); st(c, rim, max(2, s * .02))
    c.rectangle(x - 0.335 * s, hy - 0.09 * s, 0.67 * s, 0.08 * s); fl(c, (120, 126, 140))
    c.new_path(); c.save(); c.translate(x, hy); c.scale(1, 0.13); c.arc(0, 0, 0.66 * s, 0, TWO); c.restore(); fp(c, (24, 20, 30)); st(c, rim, max(2, s * .02))
    if lift > 0:  # grey hair under the lifted hat
        c.new_path(); c.save(); c.translate(x, y - 1.5 * s + .05 * s); c.scale(1, .4); c.arc(0, 0, .36 * s, math.pi, TWO); c.restore(); fl(c, (170, 175, 185), min(1, lift * 2))
    c.restore()
    if stick:
        c.move_to(x + .75 * s, y - .2 * s); c.line_to(x + .95 * s, y + 1.1 * s); st(c, (150, 110, 70), max(3, s * .05))
        c.new_path(); c.arc(x + .68 * s, y - .2 * s, .1 * s, math.pi, TWO); st(c, (150, 110, 70), max(3, s * .05))
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)

def ticket_front2(c, num="0002"):
    ticket_shape(c); fl(c, (244, 196, 120))
    ink = (70, 24, 40)
    for sg, x in ((0, -40), (1, 0), (2, 40)): c.new_path(); c.arc(x, -340 + (26 if sg == 1 else 0), 22, 0, TWO); fl(c, ink)
    text_center(c, "CALLOWAY", 0, -160, 130, ink); text_center(c, "PAWN & LOAN", 0, -50, 92, ink)
    text_center(c, "FIFTH STREET · PORT SOLACE", 0, 20, 44, ink)
    c.rectangle(-320, 55, 640, 5); fl(c, ink)
    text_center(c, f"TICKET No. {num}", 0, 170, 84, (190, 30, 50))
    r = np.random.default_rng(5); x = -260
    while x < 250:
        w = r.choice([5, 8, 14]); c.rectangle(x, 230, w, 130); fl(c, ink); x += w + r.choice([6, 9, 13])

BACK = ["Paid in full.", "Monday."]
def ticket_back2(c, shown=(99, 99), sig=0.0, wet=0.0, t=0.0):
    ticket_shape(c); fl(c, (236, 220, 178))
    for k, l in enumerate(BACK): hand_text(c, l, -300, -200 + k * 150, 86, shown[k])
    if sig > 0:
        c.save(); c.rectangle(-100, 120, 460 * sig, 220); c.clip(); hand_text(c, "D.C.", 0, 290, 150, 9); c.restore()
    if wet > 0:  # wet ink glints
        for k, (gx, gy) in enumerate([(-220, -230), (40, -230), (-160, -70), (120, 250), (-40, 250)]):
            a = wet * (.5 + .5 * math.sin(t * 5 + k * 1.7))
            c.new_path(); c.arc(gx, gy, 9, 0, TWO); fl(c, (255, 255, 255), .8 * a)

def boards(c, y0=0):
    vgrad(c, 0, H, (20, 14, 26), (8, 5, 12))
    for k in range(9):
        y = y0 + 120 + k * 230
        c.rectangle(0, y, W, 214); fp(c, (40, 28, 36)); st(c, (14, 8, 16), 8)
        for nx in (180, 900): c.new_path(); c.arc(nx, y + 107, 8, 0, TWO); fl(c, (80, 70, 80))
    # lamp reflection in the wet
    glow(c, 640, 760, 520, BULB, .22)

def old_photo2(c, x, y, w, rot=-.03):
    """Sepia photo: a man in a wide-brim hat and a small boy outside the new shop."""
    h = w * 1.05; c.save(); c.translate(x, y); c.rotate(rot)
    c.rectangle(-w / 2 - 22, -h / 2 - 22, w + 44, h + 100); fp(c, (236, 228, 210)); st(c, (0, 0, 0), 3, .4)
    c.save(); c.rectangle(-w / 2, -h / 2, w, h); c.clip()
    c.rectangle(-w / 2, -h / 2, w, h); fl(c, (150, 118, 86))
    c.rectangle(-w / 2, -h / 2 + h * .12, w, h * .2); fl(c, (96, 70, 52))
    text_center(c, "CALLOWAY PAWN & LOAN", 0, -h / 2 + h * .25, w * .075, (236, 214, 170))
    c.rectangle(-w * .1, -h / 2 + h * .4, w * .2, h * .6); fl(c, (80, 58, 44))
    c.restore()
    c.save(); c.rectangle(-w / 2, -h / 2, w, h); c.clip()
    father(c, -w * .18, h / 2 - 10, w * .2, rim=(236, 214, 170), stick=False)
    boy(c, w * .22, h / 2 - 10, w * .11, rim=(236, 214, 170), fill=(70, 50, 40))
    c.restore()
    serif(c, "Opening day", -w / 2 + 30, h / 2 + 62, w * .07, (60, 40, 60))
    c.restore()

def us_photo(c, x0, y0, w, h):
    """Photo taken from behind: two silhouettes crouched behind crates, lamp beyond."""
    c.save(); c.rectangle(x0, y0, w, h); c.clip(); c.translate(x0, y0); c.scale(w / W, h / W)
    vgrad(c, 0, W, (20, 14, 30), (6, 4, 10)); glow(c, 700, 300, 360, BULB, .3)
    c.rectangle(640, 60, 10, 420); fl(c, (20, 16, 28))
    crates(c, W)
    silhouette(c, 330, 760, 170, "nova", rim=PINK); silhouette(c, 640, 760, 150, "dex", rim=TEAL)
    c.restore()
    c.rectangle(x0, y0, w, h); st(c, (255, 255, 255), 3, .6)

def son_phone(c, x, y, s, photo=1.0, msg=0.0, buzz=0.0, t=0.0):
    c.save(); c.translate(buzz * 8 * math.sin(t * 60), 0)
    phone_frame(c, x, y, s)
    if photo > 0:
        c.push_group(); us_photo(c, -0.42 * s, -0.68 * s, 0.84 * s, 0.84 * s)
        c.select_font_face("Inter"); c.set_font_size(0.042 * s); c.move_to(-0.42 * s, 0.24 * s); c.set_source_rgb(.7, .8, .8); c.show_text("Sent 3:31  ·  Pier Two")
        c.pop_group_to_source(); c.paint_with_alpha(min(1, photo))
    if msg > 0:
        c.push_group()
        rrect(c, -0.44 * s, 0.34 * s, 0.88 * s, 0.24 * s, 0.05 * s); fl(c, (40, 70, 80))
        c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(0.1 * s); c.set_source_rgb(1, 1, 1)
        c.move_to(-0.38 * s, 0.5 * s); c.show_text("Hello, son.")
        c.pop_group_to_source(); c.paint_with_alpha(min(1, msg))
    c.restore()

def buzz_phone(c, x, y, s, t):
    c.save(); c.translate(6 * math.sin(t * 55), 0); phone_frame(c, x, y, s)
    rrect(c, -0.44 * s, -0.3 * s, 0.88 * s, 0.3 * s, 0.05 * s); fl(c, (40, 70, 80))
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(0.07 * s); c.set_source_rgb(1, 1, 1)
    c.move_to(-0.38 * s, -0.17 * s); c.show_text("1 new photo")
    c.select_font_face("Inter"); c.set_font_size(0.05 * s); c.set_source_rgb(.7, .85, .85); c.move_to(-0.38 * s, -0.07 * s); c.show_text("3:31  ·  now")
    c.restore()
    for k in range(3):
        a = .5 * (1 - ((t * 2 + k / 3) % 1))
        c.new_path(); c.arc(x, y, s * (1.1 + ((t * 2 + k / 3) % 1) * .4), -.5, .5); st(c, TEAL, 5, a)
        c.new_path(); c.arc(x, y, s * (1.1 + ((t * 2 + k / 3) % 1) * .4), math.pi - .5, math.pi + .5); st(c, TEAL, 5, a)

# ---------- scenes ----------
def s01(c): fish_market(c)
def s01d(c, t, T):
    p = ease(t / 2.4)
    father(c, 1150 - 420 * p, 1640, 95, a=.3 + .7 * p)
    delia(c, 470, 1640, 90); briefcase(c, 560, 1610, 56)
    fog_band(c, t, 1600, .2)
def s02(c): vgrad(c, 0, H, (26, 20, 40), (6, 4, 12)); glow(c, 560, 700, 760, BULB, .14)
def s02d(c, t, T):
    father(c, 500, 1900 + 6 * math.sin(t * 1.2), 420)
def s03(c): fish_market(c)
def s03d(c, t, T):
    p = ease((t - .2) / 1.4)
    delia(c, 470, 1640, 90)
    q = ease((t - 3.0) / 2.2)
    fx = 700 + 480 * q
    lift = ease((t - 1.8) / .5) * (1 - ease((t - 2.6) / .5))
    father(c, fx, 1640, 95, lift=lift, a=1 - .85 * q)
    if p < 1: torn_page(c, 560 + 100 * p, 1460 - 20 * p, 70, rot=.2, a=1)
    fog_band(c, t, 1600, .2)
def s04(c): fish_market(c)
def s04d(c, t, T):
    p = ease(t / T)
    x = 470 - 520 * p
    delia(c, x, 1640 + 4 * math.sin(t * 6), 90, a=1 - .5 * p); briefcase(c, x - 90, 1610, 56, a=1 - .5 * p)
    fog_band(c, t, 1600, .2)
def s05(c): boards(c)
def s05d(c, t, T):
    p = ease((t - 1.2) / 1.4)
    c.save(); c.translate(560, 900); c.rotate(.18); c.scale(.3 + .08 * p, .3 + .08 * p); ticket_front2(c); c.restore()
    glow(c, 560, 900, 300, BULB, .15 * p)
def s06(c): vgrad(c, 0, H, (30, 16, 40), (6, 4, 14)); glow(c, 540, 820, 700, GOLD, .16)
def s06d(c, t, T):
    s = .82 + .04 * ease(t / T)
    c.save(); c.translate(540, 860); c.rotate(-.03); c.scale(s, s); ticket_front2(c); c.restore()
    thumb(c, 900, 1150, 120, -.9)
    k = ease((t - .9) / .6)
    if k > 0:
        c.new_path(); c.save(); c.translate(540, 860 + 170 * s - 30); c.scale(2.6, .55); c.arc_negative(0, 0, 130, 0, -TWO * k); c.restore(); st(c, PINK, 8)
def s07(c): vgrad(c, 0, H, (26, 12, 40), (6, 4, 14)); glow(c, 540, 1300, 800, TEAL, .14)
def s07d(c, t, T):
    silhouette(c, 540, 2000, 520, "dex", rim=TEAL)
    c.save(); c.translate(820, 1560); c.rotate(-.25 + .03 * math.sin(t * 9)); c.scale(.24, .24); ticket_front2(c); c.restore()
def s08(c): vgrad(c, 0, H, (40, 26, 30), (12, 8, 12)); glow(c, 540, 800, 700, (255, 200, 140), .14)
def s08d(c, t, T):
    old_photo2(c, 540, 820 + 20 * (1 - ease(t / 1.2)), 760)
    k = ease((t - 4.2) / .8)
    if k > 0:
        c.new_path(); c.arc(540 - 760 * .18 - 20, 1010, 150, 0, TWO * k); st(c, PINK, 7)
def s09(c): vgrad(c, 0, H, (20, 18, 24), (6, 5, 8)); glow(c, 540, 820, 700, (200, 30, 45), .14)
def s09d(c, t, T):
    q1_page(c, 540, 760, 680, name=1, friday=1, circle=(t - .3) / .8)
    silhouette(c, 230, 2000, 300, "nova", rim=PINK)
def s10(c): vgrad(c, 0, H, (30, 16, 40), (6, 4, 14)); glow(c, 540, 820, 700, GOLD, .16)
def s10d(c, t, T):
    flip = ease((t - .2) / .7)
    sx = abs(math.cos(flip * math.pi)) * .82 + .02
    c.save(); c.translate(540, 860); c.rotate(-.03); c.scale(sx, .82)
    if flip < .5: ticket_front2(c)
    else: ticket_back2(c, wet=ease((t - 1.4) / .5), t=t)
    c.restore()
def s11(c): s10(c)
def s11d(c, t, T):
    n = lambda a: max(0, (t - a) * 18)
    c.save(); c.translate(540, 860); c.rotate(-.03); c.scale(.82, .82)
    ticket_back2(c, shown=(n(.2), n(1.0)), sig=ease((t - 2.1) / .6), wet=1.0, t=t); c.restore()
def s12(c): vgrad(c, 0, H, (22, 12, 36), (6, 4, 14)); glow(c, 540, 800, 760, TEAL, .12)
def s12d(c, t, T):
    bank_slip(c, 540, 720, 820, rot=-.04, rows=4, paid=1.0, circle=(t - .4) / .7)
    c.save(); c.translate(760, 1300); c.rotate(.14); c.scale(.3, .3); ticket_back2(c, sig=1.0); c.restore()
def s13(c): fish_market(c); crates(c, H)
def s13d(c, t, T):
    silhouette(c, 300, 1960, 280, "nova", rim=PINK)
    silhouette(c, 760, 1960, 260, "dex", rim=TEAL)
    buzz_phone(c, 760, 1330, 150, t)
def s14(c): vgrad(c, 0, H, (14, 10, 22), (4, 2, 8)); glow(c, 540, 800, 700, TEAL, .12)
def s14d(c, t, T):
    son_phone(c, 540, 820, 580, photo=ease((t - .2) / .5))
def s15(c): s14(c)
def s15d(c, t, T):
    son_phone(c, 540, 820, 580, photo=1, msg=ease((t - .3) / .4))
def s16(c): s14(c)
def s16d(c, t, T):
    z = 1 + .25 * ease(t / 1.5)
    c.save(); c.translate(540, 820); c.scale(z, z); c.translate(-540, -820); son_phone(c, 540, 820, 580, photo=1, msg=1); c.restore()
    end = T - 1.0
    if t > end:
        k = min(1, (t - end) / .3); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .85 * k); c.fill()

def K(n): return f"{EPN}_{n}"
def sc(n, bg, d, cy, z, rain): return lambda: mk(bg, d, key=n, cy=cy, z=z, rain=rain)
C = 540
S = {
 K("00"): lambda: mk(lambda c: title_card(c, "PORT SOLACE", "SEASON 3 · EPISODE 5", "THE OTHER CALLOWAY"), None, z=(1.0, 1.03, 540, 700), rain=0.3),
 K("01"): sc("01", s01, s01d, 380, (1, 1.04, C, 1300), .3),
 K("02"): sc("02", s02, s02d, 380, (1, 1.05, C, 1200), .2),
 K("03"): sc("03", s03, s03d, 380, (1, 1.04, C, 1300), .3),
 K("04"): sc("04", s04, s04d, 380, (1, 1.04, C, 1300), .3),
 K("05"): sc("05", s05, s05d, 1650, (1, 1.05, 560, 900), .2),
 K("06"): sc("06", s06, s06d, 1650, (1, 1.03, C, 900), 0),
 K("07"): sc("07", s07, s07d, 380, (1, 1.05, C, 1200), 0),
 K("08"): sc("08", s08, s08d, 1650, (1, 1.04, C, 900), 0),
 K("09"): sc("09", s09, s09d, 1650, (1, 1.04, C, 800), 0),
 K("10"): sc("10", s10, s10d, 1650, (1, 1.03, C, 900), 0),
 K("11"): sc("11", s11, s11d, 1650, (1, 1.04, C, 900), 0),
 K("12"): sc("12", s12, s12d, 1700, (1, 1.04, C, 900), 0),
 K("13"): sc("13", s13, s13d, 380, (1, 1.04, C, 1400), .3),
 K("14"): sc("14", s14, s14d, 1650, (1, 1.03, C, 900), 0),
 K("15"): sc("15", s15, s15d, 1650, (1, 1.03, C, 900), 0),
 K("16"): sc("16", s16, s16d, 1700, (1, 1.0, C, 900), 0),
 K("99"): lambda: mk(lambda c: end_card_synth(c, 6, "FRIDAY"), None, z=(1.0, 1.02, 540, 960), rain=0.3),
}
Z = {K(n): .05 for n in ("02", "06", "07", "08", "09", "10", "11", "12", "14", "15", "16")}
SOUND = {"rain_default": 0.35, "waves_default": 0.0, "drone": 0.75, "rain": Z, "waves": {K("01"): .3, K("03"): .3, K("04"): .3, K("13"): .3},
         "hits": [(K("00"), 0.2, 40, 0.5, 2, "thud"),
                  (K("01"), 0.5, 40, 0.6, 2.5, "thud"), (K("02"), 0.3, 0, 0.3, 0, "whoosh"),
                  (K("05"), 1.2, 45, 0.5, 3, "thud"), (K("06"), 0.9, 0, 0.3, 0, "whoosh"),
                  (K("07"), 0.3, 35, 0.8, 2, "thud"), (K("08"), 0.2, 0, 0.3, 0, "whoosh"),
                  (K("09"), 0.3, 40, 0.6, 2.5, "thud"), (K("10"), 0.3, 0, 0.4, 0, "whoosh"),
                  (K("11"), 2.1, 45, 0.6, 3, "thud"), (K("12"), 0.4, 40, 0.5, 2.5, "thud"),
                  (K("13"), 0.1, 0, 0.4, 0, "whoosh"), (K("14"), 0.2, 45, 0.6, 3, "thud"),
                  (K("16"), 0.2, 35, 1.0, 2, "thud"), (K("16"), DUR[K("16")] - 1.0, 50, 0.8, 3, "thud"), (K("99"), 0.1, 40, 0.5, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=sys.argv[2:] and [K(n) for n in sys.argv[2:]], name=f"sheet_{EPN}", at=(0.3, 0.85))
    else: print(sum(DUR.values())); render_episode(EPN, S, DUR, "Port Solace S3 Ep5 - The Other Calloway.mp4", SOUND)
