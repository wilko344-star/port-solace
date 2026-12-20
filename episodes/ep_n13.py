"""After Dark - The Carol Singers. Carol singers hum at my door at 3am. Every night there is one more of them, wearing something of a neighbour's."""
import sys, json; sys.path.insert(0, "/home/claude/ep")
import ep_n9, ep_n10, ep_n11
from ep_n11 import *

EPN = "n13"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = dict(json.load(open(f"{EP}/scripts_{EPN}.json"))[EPN])
CAPT["15"] = "A cold hand on my shoulder. A whisper in my ear. “Join in.”"
ep_n9.CAPT.clear(); ep_n9.CAPT.update(CAPT)          # mk() reads its captions from ep_n9
PAD = {"02": .5, "03": .7, "04": .6, "06": .6, "07": .9, "08": .6, "10": .8, "11": .6, "12": .9, "13": .7, "14": 1.0, "15": 1.0, "16": 2.6}
DUR = {"n13_00": 2.8}
for k in sorted(CAPT): DUR[f"n13_{k}"] = VO[f"n13_{k}"] + PAD.get(k, .35)
DUR["n13_99"] = 3.6
GOWN = (112, 60, 64); SCARF = (176, 26, 40); GOLD = (206, 170, 96); COAT = (8, 11, 13)

# ---------- the singers ----------
def body_path(c, x, y0, u):
    c.new_path(); c.move_to(x - .10 * u, y0 - .82 * u)
    c.curve_to(x - .2 * u, y0 - .8 * u, x - .2 * u, y0 - .5 * u, x - .19 * u, y0 - .27 * u); c.line_to(x + .19 * u, y0 - .27 * u)
    c.curve_to(x + .2 * u, y0 - .5 * u, x + .2 * u, y0 - .8 * u, x + .10 * u, y0 - .82 * u); c.close_path()

def singer(c, x, y, h, t, i=0, extra=None, eye=0.0, L=1.0, lan=None):
    """A tall hooded carol singer holding a lantern. y = feet. extra = 'gown' or 'scarf' (a neighbour's)."""
    lan = lan if lan is not None else (1 if i % 2 == 0 else -1)
    sway = .012 * h * math.sin(t * 1.3 + i * 1.7)
    walker(c, x + sway, y, h, 0, lan, t + i, colr=COAT, kind=1, rim=.22 * L)
    if extra == "gown":
        body_path(c, x + sway, y, h); c.save(); c.clip()
        c.rectangle(x - h, y - h, 2 * h, h); c.set_source_rgb(*col(GOWN, L)); c.fill()
        for k in range(-4, 5): c.rectangle(x + sway + k * .045 * h, y - h, .012 * h, h); c.set_source_rgba(*col((150, 96, 92), L), .55); c.fill()
        c.rectangle(x - h, y - .56 * h, 2 * h, .025 * h); c.set_source_rgb(*col((60, 30, 32), L)); c.fill()        # the cord belt
        c.restore()
        c.set_source_rgb(*col((60, 30, 32), L)); c.set_line_width(.014 * h); c.move_to(x + sway + .04 * h, y - .55 * h); c.line_to(x + sway + .06 * h, y - .4 * h); c.stroke()
        c.set_source_rgba(*col((150, 96, 92), L), .9); c.set_line_width(.016 * h); c.move_to(x + sway - .1 * h, y - .82 * h); c.line_to(x + sway + .02 * h, y - .58 * h); c.line_to(x + sway + .1 * h, y - .82 * h); c.stroke()
    if extra == "scarf":
        rrect(c, x + sway - .12 * h, y - .84 * h, .24 * h, .06 * h, .03 * h); c.set_source_rgb(*col(SCARF, L)); c.fill()
        c.save(); c.translate(x + sway + .06 * h, y - .8 * h); c.rotate(-.1); c.rectangle(-.03 * h, 0, .06 * h, .26 * h); c.set_source_rgb(*col(SCARF, .9 * L)); c.fill()
        for k in range(2): c.rectangle(-.03 * h, (.16 + k * .04) * h, .06 * h, .014 * h); c.set_source_rgb(*col((206, 196, 176), .8 * L)); c.fill()
        c.restore()
    oval(c, x + sway, y - .88 * h, .06 * h, .07 * h, (2, 3, 4))          # the face: just dark under the hood
    if eye: eyes(c, x + sway, y - .89 * h, .028 * h, eye)

def hum(c, x, y, t, a=1.0, r0=40, sp=1.0, colr=(150, 220, 205)):
    """Soft rings coming off a humming mouth."""
    for k in range(3):
        r = ((t * .55 * sp + k / 3) % 1)
        c.new_path(); c.arc(x, y, r0 + 220 * r, -.7, .7); c.set_source_rgba(*col(colr), .35 * a * (1 - r)); c.set_line_width(5); c.stroke()
        c.new_path(); c.arc(x, y, r0 + 220 * r, math.pi - .7, math.pi + .7); c.stroke()

def clock(c, x, y, txt, s=1.0):
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(54 * s)
    rrect(c, x, y, 210 * s, 90 * s, 12 * s); c.set_source_rgb(*col((6, 8, 8))); c.fill()
    c.set_source_rgb(*col((220, 60, 60))); c.move_to(x + 30 * s, y + 66 * s); c.show_text(txt); glow(c, x + 105 * s, y + 45 * s, 140 * s, .25, (220, 60, 60))

# ---------- places ----------
def outside_my_house(c, n=7, num=True):
    night(c, 1250); ground(c, 1230, snow=False)
    housef(c, 180, 1250, 720, n, snow=False, num=num); gwall(c, 1420, 110, gate=(560, 900), snow=False)
    lamp(c, 980, 1420, 700)

def doorstep(c, num="7"):
    vgrad(c, 0, H, (34, 44, 46), (14, 20, 22)); rng = np.random.default_rng(5)
    for r in range(48):
        for k in range(8):
            c.rectangle(k * 150 - 70 * (r % 2), r * 40, 142, 33); c.set_source_rgba(*col((70, 84, 84)), rng.uniform(.08, .3)); c.fill()
    c.rectangle(300, 160, 480, 1360); c.set_source_rgb(*col((84, 96, 96))); c.fill(); c.rectangle(330, 190, 420, 1330); shaded(c, (28, 60, 64), 330, 750, .9)
    c.rectangle(380, 240, 320, 160); c.set_source_rgba(*col((10, 16, 18)), .9); c.fill()
    if num: text_center(c, num, 540, 560, 150, (222, 196, 124))
    rrect(c, 430, 760, 220, 46, 8); c.set_source_rgb(*col(GOLD)); c.fill()
    dot(c, 700, 880, 20, GOLD)
    c.rectangle(240, 1500, 600, 60); c.set_source_rgb(*col((70, 74, 72))); c.fill(); c.rectangle(200, 1560, 680, 400); c.set_source_rgb(*col((30, 34, 34))); c.fill()

def hall_door(c, gap=0.0):
    """My front door from inside, in the dark hall."""
    vgrad(c, 0, H, (22, 24, 24), (10, 11, 12))
    c.rectangle(250, 180, 580, 1360); c.set_source_rgb(*col((40, 42, 40))); c.fill()
    c.rectangle(280, 210, 520, 1330); shaded(c, (34, 46, 48), 280, 800, .8)
    c.rectangle(340, 270, 400, 200); c.set_source_rgb(*col((16, 22, 26))); c.fill()                 # frosted glass, dark
    for k in range(8): c.rectangle(340, 270 + k * 25, 400, 3); c.set_source_rgba(1, 1, 1, .04); c.fill()
    rrect(c, 420, 840, 240, 50, 8); c.set_source_rgb(*col((120, 100, 64))); c.fill(); rrect(c, 436, 852, 208, 26, 4); c.set_source_rgb(*col((6, 6, 6))); c.fill()   # letterbox
    dot(c, 540, 620, 12, (120, 100, 64)); dot(c, 540, 620, 6, (8, 8, 8))                         # spyhole
    dot(c, 740, 1000, 18, (120, 100, 64))
    c.rectangle(0, 1540, W, 400); c.set_source_rgb(*col((20, 18, 16))); c.fill()
    rrect(c, 330, 1540, 420, 90, 10); c.set_source_rgb(*col((56, 40, 34))); c.fill()                  # doormat

def stairs_bg(c):
    vgrad(c, 0, H, (16, 18, 19), (8, 9, 10))
    c.rectangle(0, 1500, W, 420); c.set_source_rgb(*col((18, 16, 14))); c.fill()
    for k in range(12):        # stairs climbing up to the left into the dark
        x0 = 40 + k * 0; y = 1500 - k * 95; x1 = 620 - k * 46
        c.rectangle(0, y - 95, x1, 95); c.set_source_rgb(*col((44 - 3 * k, 38 - 3 * k, 32 - 2 * k))); c.fill()
        c.rectangle(0, y - 95, x1, 12); c.set_source_rgb(*col((70 - 4 * k, 62 - 4 * k, 50 - 3 * k))); c.fill()
    c.set_source_rgb(*col((30, 24, 20))); c.set_line_width(22); c.move_to(660, 1440); c.line_to(80, 300); c.stroke()     # banister
    for k in range(10): c.set_line_width(8); x = 640 - k * 58; y = 1420 - k * 113; c.move_to(x, y); c.line_to(x, y + 120); c.stroke()
    c.rectangle(760, 520, 300, 1020); c.set_source_rgb(*col((30, 38, 40))); c.fill()                  # the front door, far right
    rrect(c, 830, 1000, 150, 32, 6); c.set_source_rgb(*col((100, 84, 56))); c.fill()

def me_on_stairs(c, t, torch=1.0):
    k = (6, 7, 8)
    oval(c, 520, 1330, 110, 150, k); oval(c, 520, 1140, 64, 74, k)                                    # me, sitting on the bottom steps
    c.set_source_rgb(*col(k)); c.set_line_width(40); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(560, 1280); c.line_to(660, 1250); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    if torch:
        f = .95 + .05 * math.sin(t * 7)
        poly(c, [(680, 1240), (680, 1260), (1080, 1180), (1080, 900)], (255, 230, 170), .16 * torch * f)
        glow(c, 680, 1250, 120, .6 * torch * f); glow(c, 920, 1020, 300, .2 * torch * f)

# ---------- scenes ----------
def title(c): ad_title(c, "THE CAROL SINGERS")

def s01(c): outside_my_house(c)
def s01d(c, t, T):
    for i, x in enumerate((420, 560, 700, 840)): singer(c, x, 1470, 430, t, i)
    a = cl((t - 2.2) / .3); window(c, 252, 460, 202, 228, a)
    clock(c, 120, 300, "3:00")

def s02(c): doorstep(c)
def s02d(c, t, T):
    for i, x in enumerate((170, 410, 670, 910)): singer(c, x, 1800, 1050 - 40 * (i % 2), t, i)

def s03(c): doorstep(c)
def s03d(c, t, T):
    xs = (170, 410, 670, 910)
    for i, x in enumerate(xs): singer(c, x, 1800, 1050 - 40 * (i % 2), t, i)
    for i, x in enumerate(xs): hum(c, x, 1800 - .88 * (1050 - 40 * (i % 2)), t + i * .3, .8)
    n = int((t - .6) / 1.1) % 4 if t > .6 else -1
    for k in range(4):
        on = k == n; dot(c, 360 + k * 120, 120, 20, (150, 220, 205), .9 if on else .25)
        if on: glow(c, 360 + k * 120, 120, 110, .5, (120, 230, 200))

def s04(c): vgrad(c, 0, H, (6, 7, 8), (10, 11, 12))
def s04d(c, t, T):
    g = 1 - ease(cl((t - .5) / 1.6))
    hall_door(c)
    if g > 0:
        w = 300 * g
        c.rectangle(280, 210, w, 1330); c.set_source_rgb(*col((30, 40, 44))); c.fill()                 # the open gap
        glow(c, 280 + w * .6, 700, 300 * g + 40, .5 * g)
        c.save(); c.rectangle(280, 210, w, 1330); c.clip(); singer(c, 300 + w * .5, 1700, 1300, t, 1, L=.8); c.restore()
        c.rectangle(280 + w, 210, 520, 1330); shaded(c, (34, 46, 48), 280 + w, 800 + w, .8)
        dot(c, 740 + w, 1000, 18, (120, 100, 64))

def s05(c): outside_my_house(c)
def s05d(c, t, T):
    for i, x in enumerate((360, 490, 620, 750, 880)): singer(c, x, 1470 + (i % 2) * 14, 430, t, i, extra="gown" if i == 4 else None)
    clock(c, 120, 300, "3:00")

def s06(c): doorstep(c)
def s06d(c, t, T):
    for i, x in ((0, 130), (2, 950)): singer(c, x, 1760, 980, t, i, L=.6)
    singer(c, 560, 1860, 1240, t, 4, extra="gown")

def s07(c):
    night(c, 1250); ground(c, 1230, snow=False)
    housef(c, 180, 1250, 720, 12, snow=False, door_open=True); gwall(c, 1420, 110, gate=(560, 900), snow=False)
    for k in range(3): rrect(c, 520 + k * 34, 1196, 24, 60, 8); c.set_source_rgb(*col((200, 206, 200))); c.fill(); c.rectangle(522 + k * 34, 1196, 20, 10); c.set_source_rgb(*col((40, 120, 160))); c.fill()   # milk left on the step
    for k in range(4): c.save(); c.translate(560, 1258 - k * 9); c.rotate(.08 * (k % 2) - .04); c.rectangle(-80, -8, 160, 10); c.set_source_rgb(*col((150, 150, 140))); c.fill(); c.restore()
def s07d(c, t, T):
    glow(c, 680, 1060, 160, .15 + .05 * math.sin(t * 2), (120, 160, 160))

def s08(c): doorstep(c)
def s08d(c, t, T):
    for i, x in enumerate((110, 290, 470, 650, 830, 1000)):
        if i == 5: continue
        singer(c, x, 1720, 900, t, i, extra="gown" if i == 4 else None, L=.75)
    singer(c, 760, 1880, 1250, t, 5, extra="scarf")

def s09(c): stairs_bg(c)
def s09d(c, t, T):
    a = ease(cl(t / 1.2)); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .25 * a); c.fill()
    me_on_stairs(c, t, cl((t - 1.4) / .3))

def s10(c): hall_door(c)
def s10d(c, t, T):
    clock(c, 760, 1380, "3:00", .9)
    a = cl((t - .6) / .4); hum(c, 540, 560, t, a, 60, .8)
    for k in range(6): glow(c, 380 + k * 64, 380, 50, .3 * a * (.8 + .2 * math.sin(t * 6 + k)))           # lantern glows through the glass

def s11(c):
    c.rectangle(0, 0, W, H); c.set_source_rgb(*col((10, 12, 13))); c.fill()
def s11d(c, t, T):
    sx0, sy0, sw, sh = 110, 560, 860, 360
    c.save(); rrect(c, sx0, sy0, sw, sh, 20); c.clip()
    night(c, sy0 + 120); vgrad(c, sy0 + 110, sy0 + sh, (40, 50, 50), (60, 70, 66))
    poly(c, [(500, sy0 + 110), (580, sy0 + 110), (800, sy0 + sh), (280, sy0 + sh)], (90, 100, 96))
    gwall(c, sy0 + 150, 60, gate=(470, 610), snow=False)
    a = cl((t - .3) / .4); glow(c, 540, sy0 + 260, 420, .5 * a)
    c.restore()
    c.set_source_rgb(*col((120, 100, 64))); c.set_line_width(26); rrect(c, sx0 - 13, sy0 - 13, sw + 26, sh + 26, 26); c.stroke()
    for k in range(60):        # brush bristles of the letterbox
        x = sx0 + k * sw / 60; c.set_source_rgba(*col((20, 18, 16)), .9); c.set_line_width(4); c.move_to(x, sy0); c.line_to(x + 6, sy0 + 40); c.move_to(x, sy0 + sh); c.line_to(x + 6, sy0 + sh - 40); c.stroke()

def s12(c): doorstep(c)
def s12d(c, t, T):
    c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .35); c.fill()
    for k in range(6): lantern(c, 300 + k * 96, 1450, 46, t + k, .7)

def s13(c): stairs_bg(c)
def s13d(c, t, T):
    c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .25); c.fill()
    me_on_stairs(c, t)
    a = cl((t - 1.8) / .6); hum(c, 260, 520, t, a, 40, 1.2, (170, 230, 215))

def s14(c): stairs_bg(c)
def s14d(c, t, T):
    c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .25); c.fill()
    a = ease(cl((t - .3) / 1.4))
    c.save(); c.translate(0, 0)
    walker(c, 300, 1220, 1050, 0, 0, t, colr=(3, 4, 5), kind=1, rim=.12 * a)
    c.restore()
    me_on_stairs(c, t)
    e = cl((t - 1.6) / .3) * (0 if 2.6 < t < 2.68 else 1)
    if e: eyes(c, 300, 1220 - .89 * 1050, 26, e)

def s15(c): vgrad(c, 0, H, (6, 8, 9), (12, 14, 15))
def s15d(c, t, T):
    k = (24, 27, 30)
    oval(c, 360, 1500, 520, 380, k); oval(c, 330, 860, 230, 270, k)                                 # me, very close, from behind
    a = ease(cl((t - .3) / 1.0)); hx, hy = 700 - 60 * a, 1060 + 60 * a
    c.set_line_cap(cairo.LINE_CAP_ROUND); g = (58, 66, 68)
    c.set_source_rgb(*col(g)); c.set_line_width(70); c.move_to(1150, 600); c.curve_to(1000, 700, hx + 120, hy - 120, hx, hy); c.stroke()
    oval(c, hx - 20, hy + 10, 80, 54, g)
    for j in range(4):                      # very long fingers over my shoulder
        c.set_line_width(20); c.move_to(hx - 40, hy + 10 + j * 18); c.curve_to(hx - 160, hy + 30 + j * 30, hx - 260, hy + 90 + j * 26, hx - 330 - j * 10, hy + 180 + j * 24); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    oval(c, 820, 640, 140, 160, (3, 4, 5))
    e = cl((t - 1.4) / .3)
    if e: eyes(c, 800, 640, 34, e)
    if t > 2.6: hum(c, 640, 760, t, cl((t - 2.6) / .4), 30, 1.4, (170, 230, 215))

def s16(c): outside_my_house(c, n=3, num=False)
def s16d(c, t, T):
    xs = (300, 410, 520, 630, 740, 850, 960)
    e = cl((t - (T - 2.2)) / .3)
    for i, x in enumerate(xs):
        singer(c, x, 1470 + (i % 2) * 14, 420 + (i == 6) * 30, t, i, extra={4: "gown", 5: "scarf"}.get(i), eye=e * (0 if T - 1.3 < t < T - 1.22 else 1))
    clock(c, 120, 300, "3:00")

B = "n13_"
S = {
 B + "00": lambda: mk(title, None, z=(1.0, 1.04, 540, 800), fog=.15, bright=1.1),
 B + "01": lambda: mk(s01, s01d, z=(1.0, 1.08, 600, 1000), key="01", fog=.3),
 B + "02": lambda: mk(s02, s02d, z=(1.0, 1.06, 540, 900), key="02", fog=.2),
 B + "03": lambda: mk(s03, s03d, z=(1.0, 1.05, 540, 800), key="03", fog=.2),
 B + "04": lambda: mk(s04, s04d, z=(1.0, 1.06, 540, 900), key="04", fog=.1),
 B + "05": lambda: mk(s05, s05d, z=(1.0, 1.10, 640, 1100), key="05", fog=.3),
 B + "06": lambda: mk(s06, s06d, z=(1.0, 1.08, 560, 800), key="06", fog=.2),
 B + "07": lambda: mk(s07, s07d, z=(1.0, 1.10, 650, 1050), key="07", fog=.35),
 B + "08": lambda: mk(s08, s08d, z=(1.0, 1.06, 700, 800), key="08", fog=.2),
 B + "09": lambda: mk(s09, s09d, z=(1.0, 1.06, 560, 1100), key="09", fog=.15),
 B + "10": lambda: mk(s10, s10d, z=(1.0, 1.08, 540, 700), key="10", fog=.15),
 B + "11": lambda: mk(s11, s11d, z=(1.0, 1.10, 540, 740), key="11", fog=.15),
 B + "12": lambda: mk(s12, s12d, z=(1.0, 1.12, 540, 1400), key="12", fog=.2),
 B + "13": lambda: mk(s13, s13d, z=(1.0, 1.06, 440, 900), key="13", fog=.15),
 B + "14": lambda: mk(s14, s14d, z=(1.0, 1.10, 400, 700), key="14", fog=.15),
 B + "15": lambda: mk(s15, s15d, z=(1.0, 1.08, 640, 900), key="15", fog=.15),
 B + "16": lambda: mk(s16, s16d, z=(1.0, 1.10, 640, 1050), key="16", fog=.3, fin=.3),
 B + "99": lambda: mk(ad_end, None, z=(1.0, 1.02, 540, 960), fog=.15),
}
HUM = [(.8, 147), (1.9, 165), (3.0, 175), (4.1, 131)]          # the same four low notes
SOUND = {"rain_default": 0.0, "waves_default": .1, "drone": 0.95,
         "rain": {}, "waves": {},
         "hits": [(B + "00", .2, 40, .5, 2, "thud")]
                 + [(B + "01", .1 + .45 * k, 60, .45, 3, "thud") for k in range(3)]                       # knock knock knock
                 + [(B + "03", o, f, .05, 1.6, "bell") for o, f in HUM]
                 + [(B + "04", 2.0, 34, .5, 1.4, "thud"), (B + "05", .1, 60, .4, 3, "thud"), (B + "07", .2, 33, .5, 1.4, "thud")]
                 + [(B + "10", .6 + o * .9, f, .05, 1.6, "bell") for o, f in HUM]
                 + [(B + "13", 1.8 + o * .7, f, .06, 1.6, "bell") for o, f in HUM]
                 + [(B + "14", 1.6, 32, .7, 1.2, "thud"), (B + "15", 1.4, 30, .8, 1.1, "thud"),
                    (B + "16", DUR[B + "16"] - 2.2, 32, .9, 1.1, "thud"), (B + "99", .1, 40, .4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=[f"n13_{a}" for a in sys.argv[2:]] or None, name="sheet_n13", at=(0.35, 0.93))
    else: render_episode(EPN, S, DUR, "After Dark - The Carol Singers.mp4", SOUND)
