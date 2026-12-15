import sys, json; sys.path.insert(0, "/home/claude/ep")
from kit import *
from ep_r2 import harbour_day
from ep_r3 import street
from ep_r5 import bunting, pig
import caps as CAP

EPN = "r9"
VO = {k[len(EPN) + 1:]: v for k, v in json.load(open(f"{EP}/vo4_durations.json")).items() if k.startswith(EPN + "_")}
PAD = {"20": 1.8, "13": 0.6, "14": 0.8, "15": 0.6, "17": 0.6}
DUR = {f"{EPN}_{k}": VO[k] + PAD.get(k, 0.35) for k in sorted(VO)}
RED = {"illegal", "prickett", "forty", "bus", "slow", "backwards", "eventually", "nine", "secret", "daisy", "ran", "sticker", "fastest", "bakery", "nine"}

HIVIS = (214, 228, 60)
PRICK = dict(coat=HIVIS, pants=(40, 44, 60), hood=False, hair=(200, 200, 204), bun=True, glasses=True)
DAISY = dict(coat=(214, 50, 64), pants=(240, 220, 200), hood=False, hair=(240, 196, 90))
STEVE = dict(coat=(120, 126, 134), pants=(50, 56, 80), hood=False, hair=(96, 64, 40))

def lolly(c, x, y, r, pole=None):
    if pole:
        c.rectangle(x - r * 0.08, y, r * 0.16, pole); shaded(c, (230, 230, 230), x - r * .08, x + r * .08)
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
    c.arc(x, y, r * 0.9, 0, 2 * math.pi); c.set_source_rgb(*col((200, 40, 34))); c.set_line_width(r * 0.12); c.stroke()
    text_center(c, "SLOW", x, y + r * 0.2, r * 0.6, (20, 20, 24))

def prickett(c, x, foot, h, eyes="open", mouth="line", lolly_ang=20, brows=None, view="front"):
    u = h / 2.85
    figure(c, x, foot, h, **PRICK, eyes=eyes, mouth=mouth, brows=brows, armR=lolly_ang, hat=("peak", (240, 240, 240)), view=view)
    torTop = foot - 2.16 * u
    for k in range(2):
        c.rectangle(x - 0.47 * u, torTop + (0.35 + k * 0.3) * u, 0.94 * u, 0.07 * u); c.set_source_rgb(*col((210, 214, 220))); c.fill()
    a = math.radians(lolly_ang); px, py = x + 0.42 * u, torTop + 0.12 * u
    hx, hy = px + 0.92 * u * math.sin(a), py + 0.92 * u * math.cos(a)
    c.save(); c.translate(hx, hy); c.rotate(-a * 0.0)
    c.rectangle(-0.05 * u, -1.6 * u, 0.1 * u, 1.8 * u); shaded(c, (230, 230, 230), -.05 * u, .05 * u)
    c.restore()
    lolly(c, hx, hy - 1.6 * u - 0.5 * u, 0.55 * u)

def speed_lines(c, x, y, h, t, dirn=-1):
    rng = np.random.default_rng(int(t * 20))
    c.set_source_rgba(1, 1, 1, .8); c.set_line_width(6)
    for k in range(6):
        yy_ = y - rng.uniform(0.1, 0.9) * h; L = rng.uniform(120, 300)
        c.move_to(x + dirn * 60, yy_); c.line_to(x + dirn * (60 + L), yy_); c.stroke()

def s01_bg(c):
    street(c)
    board(c, 90, 400, 900, 780, [("PORT SOLACE - RULE #9", 80, 54, (120, 34, 30)), ("RUNNING", 240, 150, (25, 25, 28)), ("IS ILLEGAL", 390, 130, (196, 38, 34))])
    cx, cy = 540, 1000
    c.new_path(); c.arc(cx, cy, 120, 0, 2 * math.pi); c.set_source_rgb(*col((196, 38, 34))); c.set_line_width(22); c.stroke()
    c.set_source_rgb(.15, .15, .15); c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_path(); c.arc(cx + 10, cy - 60, 18, 0, 2 * math.pi); c.fill()
    for seg in [((cx + 5, cy - 40), (cx - 10, cy + 20)), ((cx - 10, cy + 20), (cx - 50, cy + 60)), ((cx - 10, cy + 20), (cx + 30, cy + 70)), ((cx, cy - 20), (cx - 40, cy)), ((cx, cy - 20), (cx + 45, cy - 30))]:
        c.move_to(*seg[0]); c.line_to(*seg[1]); c.stroke()
    c.set_source_rgb(*col((196, 38, 34))); c.set_line_width(22); c.move_to(cx - 85, cy - 85); c.line_to(cx + 85, cy + 85); c.stroke()

def far_town(c):
    sky(c, 1550, (110, 120, 132), (170, 176, 180))
    town(c, -20, W + 20, 1600, sc=0.9, dim=1.0, windows=0.3)
    c.rectangle(0, 1600, W, 320); shaded(c, (110, 110, 112), 0, W, edge=False)
def s02_dyn(c, t, T, st):
    prickett(c, 540, 1900, 1780, eyes="narrow", brows="angry", lolly_ang=25)
    town(c, -20, W + 20, 1650, sc=1.0, dim=0.9, windows=0.3, seed=9)

def s03_bg(c): far_town(c)
def s03_dyn(c, t, T, st):
    c.rectangle(520, 900, 36, 900); shaded(c, (230, 230, 230), 520, 556)
    lolly(c, 538, 700, 420)
    bx = 120
    rrect(c, bx, 1500, 360, 170, 20); shaded(c, (210, 50, 44), bx, bx + 360)
    for k in range(3): c.rectangle(bx + 20 + k * 110, 1520, 90, 60); c.set_source_rgb(*col((40, 50, 60))); c.fill()
    for k in (70, 290): c.arc(bx + k, 1675, 30, 0, 2 * math.pi); c.set_source_rgb(.08, .08, .08); c.fill()

def s04_dyn(c, t, T, st): lolly(c, 540, 900, 700)

def s05_dyn(c, t, T, st):
    v = VO["05"]; sw = ease((t - v * 0.7) / 0.5)
    prickett(c, 380, 2600, 2400, eyes="wide", mouth="line", lolly_ang=20 + 70 * sw)
    figure(c, 900, 1880, 380, coat=(90, 60, 110), hood=False, hair=(60, 40, 30), eyes="wide" if sw > 0.8 else "open", mouth="o" if sw > 0.8 else "line")

def s06_dyn(c, t, T, st):
    for k in range(3):
        p = (t / T + k * 0.3) % 1.0
        sc = 1 - 0.6 * p
        figure(c, 200 + k * 340, 1900 - 400 * p, 700 * sc, coat=[(90, 60, 110), (60, 100, 120), (150, 120, 60)][k], hood=False,
               hair=(60, 50, 40), eyes="narrow", mouth="line", step=math.sin(t * 6 + k))
    if t > 0.4: bubble(c, 540, 330, "BEEP. BEEP. BEEP.", 90, tail=(-1, 1))

def s07_bg(c):
    street(c)
    for k in range(5):
        x = 420 + k * 40; c.move_to(x - 40, 700); c.line_to(x, 520 - 30 * (k % 2)); c.line_to(x + 40, 700); c.close_path(); c.set_source_rgba(1, 0.5 + 0.1 * k, 0.1, .9); c.fill()
    label_box(c, "DAY 3", 60, 80)
def label_box(c, text, x, y):
    c.select_font_face("Anton"); c.set_font_size(80); xb, yb, tw, th, xa, ya = c.text_extents(text)
    c.rectangle(x, y, tw + 60, 120); c.set_source_rgb(*col((20, 20, 24))); c.fill()
    c.move_to(x + 30 - xb, y + 92); c.set_source_rgb(*col((250, 200, 80))); c.show_text(text)
def s07_dyn(c, t, T, st):
    bx = -420 + 140 * t / T
    rrect(c, bx, 1450, 560, 260, 20); shaded(c, (210, 40, 36), bx, bx + 560)
    c.set_source_rgb(.85, .85, .85); c.set_line_width(10)
    for k in range(7): c.move_to(bx + 40 + k * 60, 1430); c.line_to(bx + 60 + k * 60, 1400); c.stroke()
    c.move_to(bx + 40, 1420); c.line_to(bx + 460, 1420); c.stroke()
    for k in (100, 430): c.arc(bx + k, 1720, 50, 0, 2 * math.pi); c.set_source_rgb(.08, .08, .08); c.fill()
    figure(c, 640, 1880, 520, coat=(30, 30, 34), hood=False, hat=("peak", (240, 200, 40)), eyes="narrow", mouth="line", step=math.sin(t * 2) * 0.5)

def s08_bg(c):
    street(c)
    c.rectangle(60, 420, 960, 200); c.set_source_rgb(*col((236, 200, 70))); c.fill()
    text_center(c, "PORT SOLACE MARATHON", 540, 510, 74, (120, 30, 30)); text_center(c, "MONTH 9", 540, 590, 64, (120, 30, 30))
def s08_dyn(c, t, T, st):
    figure(c, 540, 1700, 1200, **STEVE, eyes="closed", mouth="line", step=math.sin(t * 2) * 0.6, armL=10, armR=10)
    u = 1200 / 2.85; headT = 1700 - 2.85 * u
    c.move_to(540 - 0.3 * u, headT + 0.42 * u); c.line_to(540 + 0.3 * u, headT + 0.42 * u); c.line_to(540 + 0.2 * u, headT + 0.95 * u); c.line_to(540 - 0.2 * u, headT + 0.95 * u); c.close_path()
    shaded(c, (96, 64, 40), 540 - .3 * u, 540 + .3 * u)
    c.rectangle(540 - 0.28 * u, headT + 1.25 * u, 0.56 * u, 0.4 * u); c.set_source_rgb(1, 1, 1); c.fill()
    text_center(c, "MILE 3", 540, headT + 1.55 * u, 0.24 * u, (20, 20, 20))

def s09_bg(c):
    vgrad(c, 0, H, (200, 180, 150), (150, 130, 100))
    c.rectangle(200, 300, 680, 1500); shaded(c, (110, 70, 40), 200, 880)
    c.rectangle(240, 340, 600, 1420); c.set_source_rgb(*col((30, 22, 18))); c.fill()
    for k in range(5): c.rectangle(260 + k * 110, 380, 80, 400); c.set_source_rgb(*col([(160, 60, 60), (60, 90, 140), (200, 200, 200), (90, 120, 80), (150, 120, 70)][k])); c.fill()
def s09_dyn(c, t, T, st):
    b = abs(math.sin(t * 9)) * 30
    figure(c, 540, 1720 - b, 900, coat=(240, 140, 60), hood=False, hair=(40, 30, 20), eyes="closed", mouth="o", step=math.sin(t * 9), armL=30 + 20 * math.sin(t * 9), armR=30 - 20 * math.sin(t * 9))
    c.move_to(880, 340); c.line_to(1060, 260); c.line_to(1060, 1840); c.line_to(880, 1760); c.close_path(); shaded(c, (120, 80, 46), 880, 1060)
    label_box(c, "WARDROBE", 60, 80)

def home(c):
    vgrad(c, 0, 1350, (230, 210, 190), (200, 180, 160))
    c.rectangle(0, 1350, W, 570); shaded(c, (150, 110, 80), 0, W, 0.8, edge=False)
    for k in range(4):
        x = 100 + k * 260; c.rectangle(x, 300, 180, 200); c.set_source_rgb(*col((250, 250, 245))); c.fill()
        c.set_source_rgb(*col([(220, 60, 60), (60, 120, 220), (240, 200, 60), (60, 180, 90)][k])); c.set_line_width(10)
        c.move_to(x + 30, 460); c.line_to(x + 90, 340); c.line_to(x + 150, 460); c.stroke()
def s10_dyn(c, t, T, st):
    b = abs(math.sin(t * 6)) * 20
    figure(c, 540, 1880 - b, 900, **DAISY, eyes="happy", mouth="grin", armL=40, armR=40); pig(c, 540, 1880 - b, 900)

def s11_dyn(c, t, T, st):
    x = ((t * 1500) % 1800) - 300
    figure(c, x, 1880, 700, **DAISY, eyes="happy", mouth="grin", step=math.sin(t * 20), armL=50, armR=50); pig(c, x, 1880, 700)
    speed_lines(c, x, 1880, 700, t)

def field(c):
    sky(c, 900, (120, 170, 215), (200, 215, 226))
    vgrad(c, 900, H, (100, 180, 80), (70, 140, 60)); bunting(c, 120)
    c.rectangle(240, 380, 600, 160); c.set_source_rgb(*col((236, 200, 70))); c.fill()
    text_center(c, "SPORTS DAY", 540, 500, 110, (120, 30, 30))
    c.set_source_rgba(1, 1, 1, .8); c.set_line_width(10)
    for x in (60, 330, 600, 870): c.move_to(x, 1300); c.line_to(x - 200, H); c.stroke()
def spoon(c, hx, hy, s, egg=True):
    c.set_source_rgb(.75, .75, .78); c.set_line_width(s * 0.08); c.move_to(hx, hy); c.line_to(hx + s * 0.5, hy - s * 0.25); c.stroke()
    c.new_path(); c.save(); c.translate(hx + s * 0.58, hy - s * 0.3); c.scale(1, 0.5); c.arc(0, 0, s * 0.14, 0, 2 * math.pi); c.restore(); c.fill()
    if egg: c.save(); c.translate(hx + s * 0.58, hy - s * 0.42); c.scale(0.8, 1); c.arc(0, 0, s * 0.12, 0, 2 * math.pi); c.restore(); c.set_source_rgb(1, 1, 0.96); c.fill()
def s12_dyn(c, t, T, st):
    for k in range(4):
        x = 160 + k * 250; h = 600
        if k == 2: figure(c, x, 1800, h, **DAISY, eyes="happy", mouth="grin", armR=60); pig(c, x, 1800, h)
        else: figure(c, x, 1800, h, coat=[(60, 120, 200), (90, 160, 80), (0, 0, 0), (240, 150, 50)][k], hood=False, hair=(60, 40, 30), eyes="open", mouth="line", armR=60)
        u = h / 2.85; hx = x + 0.42 * u + 0.92 * u * math.sin(math.radians(60)); hy = 1800 - 2.04 * u + 0.92 * u * math.cos(math.radians(60))
        spoon(c, hx, hy, 260)

def s13_dyn(c, t, T, st):
    go = t > VO["13"] * 0.55
    x = 660 + (1400 * (t - VO["13"] * 0.55) if go else 0)
    figure(c, 260, 1700, 700, coat=(20, 20, 24), pants=(20, 20, 24), hood=False, hair=(30, 30, 30), eyes="narrow", brows="angry", mouth="shout", armR=100)
    figure(c, x, 1850, 620, **DAISY, eyes="happy", mouth="grin", step=math.sin(t * 20) if go else 0, armL=50, armR=60); pig(c, x, 1850, 620)
    if go:
        speed_lines(c, x, 1850, 620, t)
        ex, ey = 700 + 200 * (t - VO["13"] * 0.55), 1300 - 600 * (t - VO["13"] * 0.55) + 900 * (t - VO["13"] * 0.55) ** 2
        c.save(); c.translate(ex, ey); c.rotate(t * 8); c.scale(0.8, 1); c.arc(0, 0, 32, 0, 2 * math.pi); c.restore(); c.set_source_rgb(1, 1, .96); c.fill()
    if t < VO["13"] * 0.6: bubble(c, 420, 330, "OI!", 150, tail=(-1, 1))

def s14_dyn(c, t, T, st):
    d = ease(t / (T * 0.8))
    figure(c, 540, 1850, 500, **DAISY, eyes="up", mouth="o"); pig(c, 540, 1850, 500)
    c.rectangle(512, -2000 + 2400 * d - 2000, 56, 2000); shaded(c, (230, 230, 230), 512, 568)
    lolly(c, 540, -400 + 1700 * d, 520)

def s15_dyn(c, t, T, st):
    figure(c, 540, 2300, 1700, coat=(60, 70, 110), pants=(40, 44, 60), hood=False, hair=(40, 30, 20), eyes="closed", mouth="frown", armL=168, armR=168)

def s16_dyn(c, t, T, st):
    lean = ease(t / (T * 0.4))
    prickett(c, 540, -300 + 900 * lean + 2400, 2600, eyes="open", mouth="line", lolly_ang=10)
    figure(c, 760, 1880, 420, **DAISY, eyes="up", mouth="o"); pig(c, 760, 1880, 420)
    if t > VO["16"] * 0.8:
        c.new_path(); star(c, 760, 1880 - 0.55 * 420, 40)

def star(c, x, y, r, fill=(240, 196, 50)):
    c.new_path()
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5; rr = r if k % 2 == 0 else r * 0.45
        (c.move_to if k == 0 else c.line_to)(x + rr * math.cos(a), y + rr * math.sin(a))
    c.close_path(); shaded(c, fill, x - r, x + r)

def s17_dyn(c, t, T, st):
    star(c, 540, 900, 420)
    text_center(c, "FASTEST GIRL", 540, 880, 74, (120, 30, 30)); text_center(c, "IN PORT SOLACE", 540, 960, 56, (120, 30, 30))

def s18_bg(c):
    street(c)
def s18_dyn(c, t, T, st):
    p = t / T; x = -800 + 2600 * p
    prickett(c, x, 2800, 3000, eyes="happy", mouth="grin", lolly_ang=60)
    if p > 0.45:
        rng = np.random.default_rng(int(t * 12))
        for k in range(30):
            bx = 540 + rng.normal(0, 260); by = 900 + rng.normal(0, 260)
            c.new_path(); c.arc(bx, by, rng.uniform(20, 60), 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, .7); c.fill()
        for k in range(10):
            c.save(); c.translate(540 + rng.normal(0, 300), 900 + rng.normal(0, 300)); c.rotate(rng.uniform(0, 3)); c.rectangle(-40, -20, 80, 40); shaded(c, (170, 90, 60), -40, 40); c.restore()
    if t > 0.3: bubble(c, 540, 300, "TEE HEE HEE!", 100, tail=(-1, 1))

def s19_bg(c): far_town(c)
def s19_dyn(c, t, T, st):
    p = t / T
    prickett(c, 760, 1700 - 300 * p, 1500 * (1 - 0.3 * p), eyes="narrow", mouth="line", lolly_ang=5, view="front")
    figure(c, 300, 1880, 520, **DAISY, eyes="happy", mouth="grin", armR=150); pig(c, 300, 1880, 520)
    u = 520 / 2.85; hx = 300 + 0.42 * u + 0.92 * u * math.sin(math.radians(150)); hy = 1880 - 2.04 * u + 0.92 * u * math.cos(math.radians(150))
    c.rectangle(hx - 8, hy - 700, 16, 720); shaded(c, (230, 230, 230), hx - 8, hx + 8); lolly(c, hx, hy - 900, 230)
    if t > 0.4: bubble(c, 760, 300, "BEEP. BEEP.", 90, tail=(1, 1))

S = {
 "r9_01": lambda: scene(s01_bg, None, z=(1.0, 1.06, 540, 900), rain=0.5, fog=0.1),
 "r9_02": lambda: scene(far_town, s02_dyn, z=(1.0, 1.06, 540, 800), rain=0.3, fog=0.2),
 "r9_03": lambda: scene(s03_bg, s03_dyn, z=(1.0, 1.05, 540, 1000), rain=0.3, fog=0.1),
 "r9_04": lambda: scene(lambda c: sky(c, H, (110, 120, 132), (170, 176, 180)), s04_dyn, z=(1.0, 1.12, 540, 900), rain=0.3, fog=0),
 "r9_05": lambda: scene(far_town, s05_dyn, z=(1.0, 1.04, 540, 900), rain=0.3, fog=0.1),
 "r9_06": lambda: scene(lambda c: street(c), s06_dyn, z=(1.0, 1.0, 540, 960), rain=0.5, fog=0.1),
 "r9_07": lambda: scene(s07_bg, s07_dyn, z=(1.0, 1.03, 540, 1200), rain=0.4, fog=0.1),
 "r9_08": lambda: scene(s08_bg, s08_dyn, z=(1.0, 1.06, 540, 1000), rain=0.6, fog=0.1),
 "r9_09": lambda: scene(s09_bg, s09_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r9_10": lambda: scene(home, s10_dyn, z=(1.0, 1.08, 540, 1000), rain=0, fog=0),
 "r9_11": lambda: scene(home, s11_dyn, z=(1.0, 1.0, 540, 960), rain=0, fog=0),
 "r9_12": lambda: scene(field, s12_dyn, z=(1.0, 1.05, 540, 1200), rain=0, fog=0),
 "r9_13": lambda: scene(field, s13_dyn, z=(1.0, 1.0, 540, 960), rain=0, fog=0),
 "r9_14": lambda: scene(field, s14_dyn, z=(1.0, 1.0, 540, 960), rain=0.3, fog=0.3, bright=lambda t, T: 1 - 0.5 * ease(t / T)),
 "r9_15": lambda: scene(field, s15_dyn, z=(1.0, 1.05, 540, 900), rain=0.3, fog=0.2, bright=lambda t, T: 0.55),
 "r9_16": lambda: scene(field, s16_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0.1, bright=lambda t, T: 0.7 + 0.3 * ease(t / T)),
 "r9_17": lambda: scene(lambda c: vgrad(c, 0, H, (90, 160, 210), (40, 90, 150)), s17_dyn, z=(1.0, 1.1, 540, 900), rain=0, fog=0,
                        post=lambda f, t, T, st: cv2.add(f, glow_layer((540, 900), 700, 0.3, tint=(120, 220, 255)))),
 "r9_18": lambda: scene(s18_bg, s18_dyn, z=(1.0, 1.0, 540, 960), rain=0.3, fog=0),
 "r9_19": lambda: scene(s19_bg, s19_dyn, z=(1.0, 1.04, 540, 1000), rain=0.2, fog=0.1),
 "r9_20": lambda: endcard("RULE #9", ["NEVER RUN"]),
}
SOUND = {"rain_default": 0.3, "waves_default": 0.0, "drone": 0.3,
         "rain": {"r9_09": 0, "r9_10": 0, "r9_11": 0, "r9_12": 0, "r9_13": 0, "r9_17": 0, "r9_20": 0.5}, "waves": {},
         "hits": [("r9_02", 0.3, 35, 0.6, 1.5, "thud"), ("r9_02", 1.3, 35, 0.6, 1.5, "thud"), ("r9_05", VO["05"] * 0.7 + 0.5, 300, 0.4, 2, "boing"),
                  ("r9_06", 0.4, 1000, 0.2, 6, "bell"), ("r9_06", 1.0, 1000, 0.2, 6, "bell"), ("r9_06", 1.6, 1000, 0.2, 6, "bell"),
                  ("r9_11", 0.1, 0, 0.3, 0, "whoosh"), ("r9_11", 1.3, 0, 0.3, 0, "whoosh"), ("r9_13", VO["13"] * 0.55, 0, 0.4, 0, "whoosh"),
                  ("r9_14", 0.3, 35, 0.6, 1.2, "thud"), ("r9_14", DUR["r9_14"] * 0.8, 30, 0.8, 1.5, "thud"), ("r9_17", 0.1, 784, 0.3, 1.2, "bell"), ("r9_17", 0.3, 1047, 0.3, 1.2, "bell"),
                  ("r9_18", DUR["r9_18"] * 0.45, 40, 0.8, 1.5, "thud"), ("r9_19", 0.4, 1000, 0.2, 6, "bell"), ("r9_19", 1.0, 1000, 0.2, 6, "bell"),
                  ("r9_20", 0.0, 40, 0.4, 2.5, "thud")]}
CAPS = CAP.build(EPN, "scripts4.json", RED); CAPS.pop(max(CAPS))

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, name=f"sheet_{EPN}", caps=CAPS, at=(0.6,))
    else: render_episode(EPN, S, DUR, "Port Solace - Rule 9 - The Lollipop Lady.mp4", SOUND, caps=CAPS)
