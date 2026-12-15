import sys, json; sys.path.insert(0, "/home/claude/ep")
from kit import *
from ep_r2 import harbour_day
from ep_r3 import street
from ep_r4 import MAG
from ep_r5 import ferret_sit
from ep_r8 import notes
import caps as CAP

EPN = "r10"
VO = {k[len(EPN) + 1:]: v for k, v in json.load(open(f"{EP}/vo4_durations.json")).items() if k.startswith(EPN + "_")}
PAD = {"21": 1.8, "13": 0.8, "14": 0.6, "16": 0.6, "18": 1.0, "20": 0.8}
DUR = {f"{EPN}_{k}": VO[k] + PAD.get(k, 0.35) for k in sorted(VO)}
RED = {"illegal", "duck", "cathedral", "plughole", "plug", "forever", "silence", "clothed", "morse", "mum", "opera", "bagpipes", "big", "shattered", "squeak", "eye", "joined", "harmony", "leisure"}

YEL = (250, 210, 50)
MUM = dict(coat=(150, 60, 120), pants=(60, 50, 70), hood=False, hair=(70, 40, 30))
ME = dict(coat=(60, 90, 140), pants=(40, 44, 60), hood=False, hair=(110, 70, 40))

def duck(c, x, y, s, eyes="open", beak="closed", t=0.0, tear=False):
    c.save(); c.translate(x, y); c.rotate(0.03 * math.sin(t * 1.5))
    c.save(); c.scale(1, 0.55); c.arc(0, -0.3 * s, 0.55 * s, 0, 2 * math.pi); c.restore(); shaded(c, YEL, -.55 * s, .55 * s)
    c.move_to(-0.5 * s, -0.35 * s); c.line_to(-0.75 * s, -0.6 * s); c.line_to(-0.45 * s, -0.5 * s); c.close_path(); shaded(c, YEL, -.75 * s, -.45 * s)
    c.save(); c.translate(-0.05 * s, -0.33 * s); c.scale(1, 0.55); c.arc(0, 0, 0.3 * s, 0, 2 * math.pi); c.restore(); shaded(c, (240, 190, 40), -.35 * s, .25 * s)
    c.new_path(); c.arc(0.25 * s, -0.75 * s, 0.32 * s, 0, 2 * math.pi); shaded(c, YEL, -0.07 * s, .57 * s)
    by = -0.7 * s
    if beak == "open":
        c.move_to(0.5 * s, by - 0.08 * s); c.line_to(0.85 * s, by - 0.2 * s); c.line_to(0.82 * s, by - 0.02 * s); c.close_path(); shaded(c, (240, 120, 30), .5 * s, .85 * s)
        c.move_to(0.5 * s, by + 0.02 * s); c.line_to(0.8 * s, by + 0.2 * s); c.line_to(0.52 * s, by + 0.12 * s); c.close_path(); shaded(c, (230, 100, 20), .5 * s, .8 * s)
    else:
        rrect(c, 0.48 * s, by - 0.07 * s, 0.34 * s, 0.14 * s, 0.07 * s); shaded(c, (240, 120, 30), .48 * s, .82 * s)
    ex, ey = 0.33 * s, -0.86 * s
    c.set_source_rgb(.05, .05, .05)
    if eyes == "narrow":
        c.set_line_width(0.035 * s); c.move_to(ex - 0.06 * s, ey); c.line_to(ex + 0.06 * s, ey); c.stroke()
    elif eyes == "closed":
        c.set_line_width(0.025 * s); c.arc(ex, ey + 0.02 * s, 0.05 * s, math.pi * 1.1, math.pi * 1.9); c.stroke()
    else:
        c.arc(ex, ey, 0.055 * s, 0, 2 * math.pi); c.fill(); c.set_source_rgb(1, 1, 1); c.arc(ex + 0.015 * s, ey - 0.02 * s, 0.018 * s, 0, 2 * math.pi); c.fill()
    if tear:
        c.save(); c.translate(ex, ey + 0.08 * s + (t * 0.1 * s) % (0.25 * s)); c.move_to(0, -0.03 * s); c.curve_to(0.025 * s, 0, 0.025 * s, 0.025 * s, 0, 0.025 * s); c.curve_to(-0.025 * s, 0.025 * s, -0.025 * s, 0, 0, -0.03 * s)
        c.set_source_rgb(*col((150, 210, 250))); c.fill(); c.restore()
    c.restore()

def tub(c, x, y, w, front_only=False):
    h = w * 0.42
    if not front_only:
        c.save(); c.translate(x, y - h); c.scale(1, 0.18); c.arc(0, 0, w / 2, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*col((200, 214, 226))); c.fill()
    rrect(c, x - w / 2, y - h, w, h, w * 0.12); shaded(c, (246, 246, 248), x - w / 2, x + w / 2)
    for sg in (-1, 1):
        c.new_path(); c.arc(x + sg * w * 0.38, y + w * 0.02, w * 0.04, 0, 2 * math.pi); shaded(c, (210, 180, 90), x - w, x + w, edge=False)
def foam(c, x, y, w, t):
    rng = np.random.default_rng(4)
    for k in range(22):
        bx = x - w / 2 + rng.uniform(0.05, 0.95) * w; r = rng.uniform(0.04, 0.08) * w
        c.new_path(); c.arc(bx, y - w * 0.42 + 0.01 * w * math.sin(t * 3 + k), r, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()

def mum(c, x, foot, h, eyes="happy", mouth="shout", cap=True, **kw):
    figure(c, x, foot, h, **MUM, eyes=eyes, mouth=mouth, **kw)
    u = h / 2.85; headT = foot - 2.85 * u
    if cap:
        c.new_path(); c.save(); c.translate(x, headT + 0.05 * u); c.scale(1, 0.55); c.arc(0, 0, 0.42 * u, math.pi, 2 * math.pi); c.restore(); c.close_path()
        shaded(c, (250, 170, 200), x - .42 * u, x + .42 * u)
        c.set_source_rgb(1, 1, 1)
        for k in range(5): c.new_path(); c.arc(x - 0.3 * u + k * 0.15 * u, headT - 0.05 * u, 0.025 * u, 0, 2 * math.pi); c.fill()
    else:
        for k in range(6):
            c.new_path(); c.arc(x - 0.3 * u + k * 0.12 * u, headT - 0.02 * u, 0.09 * u, 0, 2 * math.pi); shaded(c, MUM["hair"], x - .4 * u, x + .4 * u)

def bathroom(c):
    vgrad(c, 0, H, (190, 222, 226), (150, 186, 192))
    c.set_source_rgba(0, 0, 0, .12); c.set_line_width(3)
    for x in range(0, W, 110): c.move_to(x, 0); c.line_to(x, H); c.stroke()
    for y in range(0, H, 110): c.move_to(0, y); c.line_to(W, y); c.stroke()
    c.rectangle(0, 1500, W, 420); shaded(c, (120, 150, 160), 0, W, edge=False)
def bath_win(c, x=620, y=220, w=380, h=440):
    c.rectangle(x - 20, y - 20, w + 40, h + 40); shaded(c, (240, 240, 240), x - 20, x + w + 20)
    vgrad(c, y, y + h, (14, 18, 34), (28, 34, 56), x, x + w)
    c.set_source_rgb(.95, .95, .95); c.set_line_width(14); c.move_to(x + w / 2, y); c.line_to(x + w / 2, y + h); c.stroke()

def s01_bg(c):
    street(c)
    board(c, 70, 380, 940, 820, [("PORT SOLACE - RULE #10", 80, 54, (120, 34, 30)), ("SINGING IN", 220, 120, (25, 25, 28)), ("THE BATH", 350, 120, (25, 25, 28)), ("IS ILLEGAL", 480, 110, (196, 38, 34))])
    cx, cy = 540, 1060
    tub(c, cx, cy + 60, 220)
    c.new_path(); c.arc(cx, cy, 120, 0, 2 * math.pi); c.set_source_rgb(*col((196, 38, 34))); c.set_line_width(20); c.stroke()
    c.move_to(cx - 85, cy - 85); c.line_to(cx + 85, cy + 85); c.stroke()

def bay(c): harbour_day(c)
def s02_dyn(c, t, T, st):
    duck(c, 360, 1290 + 10 * math.sin(t * 1.5), 900, t=t)
    sea(c, 1260, 1500, (92, 106, 118), (56, 66, 76), glint=0.12)
    wall(c, 1500, H, c=(84, 84, 86))

def s03_bg(c):
    sky(c, 1300, (110, 120, 132), (170, 176, 180)); sea(c, 1300, H, (92, 106, 118), (56, 66, 76))
    c.rectangle(800, 900, 220, 420); shaded(c, (150, 146, 140), 800, 1020)
    c.move_to(800, 900); c.line_to(910, 520); c.line_to(1020, 900); c.close_path(); shaded(c, (110, 106, 100), 800, 1020)
    c.rectangle(905, 440, 10, 90); c.fill(); c.rectangle(880, 465, 60, 10); c.fill()
    c.new_path(); c.arc(910, 1000, 40, 0, 2 * math.pi); c.set_source_rgb(*col((240, 200, 120))); c.fill()
def s03_dyn(c, t, T, st):
    duck(c, 360, 1330 + 10 * math.sin(t * 1.5), 950, t=t, eyes="narrow")
    sea(c, 1300, 1330, (92, 106, 118), (80, 94, 106))

def s04_bg(c):
    sky(c, 500, (110, 120, 132), (170, 176, 180))
    town(c, -20, W + 20, 520, sc=0.8, windows=0.3)
    vgrad(c, 520, H, (90, 70, 50), (50, 40, 30))
    c.set_source_rgb(*col((140, 140, 150))); c.set_line_width(26)
    for k, x in enumerate((100, 300, 500, 700, 900)):
        c.move_to(x, 520); c.line_to(x, 900 + 80 * k); c.line_to(980, 900 + 80 * k); c.stroke()
    sea(c, 1500, H, (60, 90, 110), (30, 50, 70))
def s04_dyn(c, t, T, st):
    duck(c, 560, 1830, 700, t=t)
    c.save(); c.translate(780, 1300); c.rotate(-0.4)
    c.move_to(0, 0); c.line_to(220, -90); c.line_to(220, 90); c.close_path(); shaded(c, (200, 170, 90), 0, 220)
    c.restore()
    for k in range(3):
        r = 40 + ((t * 120 + k * 60) % 180); c.new_path(); c.arc(980, 1000, r, math.pi * 0.6, math.pi * 1.4); c.set_source_rgba(1, 1, 1, 1 - r / 220); c.set_line_width(6); c.stroke()

def s05_dyn(c, t, T, st):
    p = ease((t - T * 0.45) / 0.8)
    tub(c, 540, 1600, 900)
    c.new_path(); c.save(); c.translate(540, 1240); c.scale(1, 0.18); c.arc(0, 0, 380, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*col((180, 210, 230))); c.fill()
    c.new_path(); c.arc(540, 1250, 26, 0, 2 * math.pi); c.set_source_rgb(.15, .15, .15); c.fill()
    px, py = 380 + 160 * p, 1200 + 50 * p
    c.set_source_rgb(.7, .7, .72); c.set_line_width(6); c.move_to(250, 1180); c.curve_to(300, 1250 - 60 * p, 340, 1250 - 40 * p, px, py); c.stroke()
    if p < 0.98:
        c.new_path(); c.save(); c.translate(px, py); c.scale(1, 0.5); c.arc(0, 0, 40 * (1 - p * 0.6), 0, 2 * math.pi); c.restore(); c.set_source_rgb(.1, .1, .1); c.fill()
    if p > 0.2:
        c.save(); c.translate(540, 1250); c.scale(0.15, 0.15); duck(c, 0, 0, 0, beak="open"); c.restore()

def s06_dyn(c, t, T, st):
    tub(c, 540, 1700, 820)
    ferret_sit(c, 540, 1650, 420, chain_=True, blink=(T * 0.6 < t < T * 0.6 + 0.2))
    tub(c, 540, 1700, 820, front_only=True); foam(c, 540, 1700, 820, t)

def s07_dyn(c, t, T, st):
    for k, x in enumerate((190, 540, 890)):
        tub(c, x, 1700, 330)
        figure(c, x, 1760, 640, coat=(236, 236, 236), pants=(170, 40, 40), hood=False, hair=[(60, 40, 30), (200, 200, 200), (30, 30, 30)][k], eyes="closed", mouth="o", bun=k == 1)
        tub(c, x, 1700, 330, front_only=True)
    c.rectangle(240, 380, 600, 160); c.set_source_rgb(*col((60, 40, 90))); c.fill(); text_center(c, "CHOIR PRACTICE", 540, 490, 80, (240, 220, 140))

def s08_bg(c):
    bathroom(c)
    c.rectangle(240, 150, 600, 1500); c.set_source_rgb(*col((210, 230, 240))); c.fill()
def s08_dyn(c, t, T, st):
    figure(c, 540, 2000, 1300, **{k: v for k, v in MAG.items()}, eyes="closed", mouth="o", glasses=False)
    c.set_source_rgba(0.8, 0.9, 1, .6); c.set_line_width(4)
    for k in range(20):
        x = 380 + k * 17; y0 = 300 + ((t * 600 + k * 77) % 300); c.move_to(x, y0); c.line_to(x - 10, y0 + 60); c.stroke()
    c.rectangle(240, 150, 260, 1500); shaded(c, (250, 180, 200), 240, 500)
    c.set_source_rgba(0, 0, 0, .15)
    for k in range(6): c.rectangle(260 + k * 40, 150, 6, 1500); c.fill()
    msg = ".-- .... --- ...-" [: int(t * 6)]
    bubble(c, 650, 330, msg if msg.strip() else ".", 80, tail=(-1, 1))

def lounge(c):
    vgrad(c, 0, 1350, (220, 200, 180), (190, 170, 150)); c.rectangle(0, 1350, W, 570); shaded(c, (130, 90, 60), 0, W, 0.8, edge=False)
    c.rectangle(640, 300, 300, 360); c.set_source_rgb(*col((90, 60, 40))); c.fill(); c.rectangle(660, 320, 260, 320); c.set_source_rgb(*col((240, 200, 220))); c.fill()
    text_center(c, "MUM", 790, 510, 80, (120, 40, 80))
def s09_dyn(c, t, T, st): mum(c, 420, 1880 - 4 * abs(math.sin(t * 3)), 1100, eyes="happy", mouth="smile", cap=False)

def s10_dyn(c, t, T, st):
    tub(c, 540, 1750, 900)
    mum(c, 520, 2050, 1300, eyes="closed", mouth="shout", armL=110 + 15 * math.sin(t * 3), armR=140 + 10 * math.sin(t * 2.5))
    tub(c, 540, 1750, 900, front_only=True); foam(c, 540, 1750, 900, t)
    notes(c, 540, 700, t, n=5, s=100, spread=700, colr=(120, 40, 80))

def s11_bg(c):
    vgrad(c, 0, H, (200, 180, 160), (160, 140, 120))
    c.rectangle(300, 200, 480, 1300); shaded(c, (180, 140, 100), 300, 780)
    text_center(c, "BATHROOM", 540, 380, 64, (60, 40, 30))
    for k in range(5): rrect(c, 300 + k * 96, 1450, 110, 70, 30); shaded(c, [(240, 120, 150), (120, 180, 220), (250, 220, 120)][k % 3], 300 + k * 96, 410 + k * 96)
    c.rectangle(0, 1500, W, 420); shaded(c, (110, 80, 60), 0, W, edge=False)
def s11_dyn(c, t, T, st):
    x = 680
    figure(c, x, 1900, 1050, **ME, eyes="closed", mouth="o", armL=50, armR=40)
    u = 1050 / 2.85
    c.save(); c.translate(x + 0.1 * u, 1900 - 1.7 * u); c.scale(1, 0.8); c.arc(0, 0, 0.45 * u, 0, 2 * math.pi); c.restore()
    shaded(c, (30, 110, 70), x - .35 * u, x + .55 * u)
    c.set_source_rgba(0.8, 0.1, 0.1, .5); c.set_line_width(10)
    for k in range(4): c.move_to(x - 0.3 * u + k * 0.2 * u, 1900 - 2.1 * u); c.line_to(x - 0.3 * u + k * 0.2 * u, 1900 - 1.35 * u); c.stroke()
    for k, a in enumerate((-0.4, -0.15, 0.1)):
        c.save(); c.translate(x + 0.2 * u, 1900 - 1.9 * u); c.rotate(a + 0.03 * math.sin(t * 4))
        c.rectangle(-8, -0.9 * u, 16, 0.9 * u); c.set_source_rgb(.15, .1, .05); c.fill(); c.restore()
    notes(c, x, 700, t, n=4, s=80, spread=500, colr=(40, 40, 40))

def s12_dyn(c, t, T, st):
    puff = 1 + 0.08 * ease(t / T)
    c.save(); c.translate(540, 2400); c.scale(puff, puff); c.translate(-540, -2400)
    mum(c, 540, 3800, 3100, eyes="closed", mouth="o", brows="raised"); c.restore()

def s13_dyn(c, t, T, st):
    sh = 10 * math.sin(t * 50)
    mum(c, 540 + sh, 3800, 3100, eyes="closed", mouth="shout", brows="angry")
    notes(c, 540, 1300, t, n=9, s=160, spread=1100, colr=(200, 40, 60))

def s14_dyn(c, t, T, st):
    if t > 0.3:
        rng = np.random.default_rng(1)
        c.set_source_rgb(1, 1, 1); c.set_line_width(4)
        for k in range(14):
            cx_, cy_ = rng.uniform(60, 1020), rng.uniform(250, 1050)
            for j in range(6):
                a = j * math.pi / 3 + rng.uniform(0, .5); L = rng.uniform(40, 110)
                c.move_to(cx_, cy_); c.line_to(cx_ + L * math.cos(a), cy_ + L * math.sin(a)); c.stroke()
        for k in range(40):
            x_, y_ = rng.uniform(0, W), rng.uniform(300, 1100) + (t - 0.3) * 900
            c.move_to(x_, y_); c.line_to(x_ + 20, y_ + 30); c.line_to(x_ - 10, y_ + 25); c.close_path(); c.set_source_rgba(.85, .95, 1, .8); c.fill()

def garden(c):
    vgrad(c, 0, 1300, (10, 14, 30), (30, 36, 60))
    c.new_path(); c.arc(860, 260, 90, 0, 2 * math.pi); c.set_source_rgb(*col((240, 236, 210))); c.fill()
    vgrad(c, 1300, H, (30, 60, 40), (16, 34, 24))
    for x in range(0, W, 70): c.rectangle(x, 1150, 50, 300); shaded(c, (100, 80, 60), x, x + 50, 0.6)
def s15_dyn(c, t, T, st):
    p = ease(t / T)
    c.save(); c.push_group(); duck(c, 540, 1320 + 30 * abs(math.sin(t * 2.5)), 500 + 700 * p, t=t); c.pop_group_to_source(); c.paint_with_alpha(0.35 + 0.4 * p); c.restore()
    for x in range(0, W, 70): c.rectangle(x, 1150, 50, 300); shaded(c, (100, 80, 60), x, x + 50, 0.6)
    if t > 0.5: bubble(c, 540, 300, "SQUEAK. SQUEAK.", 90, tail=(1, 1))

def s16_bg(c): bathroom(c)
def s16_dyn(c, t, T, st):
    x, y, w, h = 120, 300, 840, 1000
    c.rectangle(x - 30, y - 30, w + 60, h + 60); shaded(c, (240, 240, 240), x - 30, x + w + 30)
    c.save(); c.rectangle(x, y, w, h); c.clip()
    c.rectangle(x, y, w, h); c.set_source_rgb(*col(YEL)); c.fill()
    ex = 540 + 120 * math.sin(t * 1.3); ey = 800 + 60 * math.sin(t * 0.9)
    c.new_path(); c.arc(ex, ey, 300, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
    c.new_path(); c.arc(ex + 30, ey, 190, 0, 2 * math.pi); c.set_source_rgb(.04, .04, .05); c.fill()
    c.new_path(); c.arc(ex + 80, ey - 60, 50, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
    c.restore()
    c.set_source_rgb(.95, .95, .95); c.set_line_width(24); c.move_to(540, 300); c.line_to(540, 1300); c.stroke()

def s17_dyn(c, t, T, st):
    bath_win(c)
    tub(c, 460, 1750, 860)
    mum(c, 440, 2050, 1300, eyes="closed", mouth="shout", brows="angry", armL=130, armR=140 + 15 * math.sin(t * 3))
    tub(c, 460, 1750, 860, front_only=True); foam(c, 460, 1750, 860, t)
    notes(c, 440, 700, t, n=6, s=100, spread=700, colr=(200, 40, 60))
    c.save(); c.rectangle(620, 220, 380, 440); c.clip(); c.new_path(); c.arc(810, 440, 150, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
    c.new_path(); c.arc(820, 440, 90, 0, 2 * math.pi); c.set_source_rgb(0, 0, 0); c.fill(); c.restore()

def s18_dyn(c, t, T, st):
    tub(c, 830, 1750, 480)
    mum(c, 820, 1960, 860, eyes="closed", mouth="shout", armL=120, armR=150)
    tub(c, 830, 1750, 480, front_only=True); foam(c, 830, 1750, 480, t)
    duck(c, 330, 1450, 760, beak="open" if t > VO["18"] * 0.6 else "closed", eyes="closed", t=t)
    notes(c, 540, 900, t, n=10, s=110, spread=1000, colr=(200, 40, 60))

def s19_dyn(c, t, T, st):
    tub(c, 540, 1800, 1000)
    duck(c, 440, 1650, 900, eyes="closed", t=t, tear=True)
    tub(c, 540, 1800, 1000, front_only=True); foam(c, 540, 1800, 1000, t)
    c.set_source_rgba(0.6, 0.8, 1, 0.8)
    for k in range(8):
        x = 60 + k * 125; y0 = 1520 + ((t * 300 + k * 50) % 300); c.new_path(); c.arc(x, y0, 14, 0, 2 * math.pi); c.fill()
    notes(c, 540, 700, t, n=4, s=90, spread=700, colr=(60, 60, 80))

def s20_bg(c):
    sky(c, 700, (120, 170, 215), (200, 215, 226))
    c.rectangle(60, 300, 960, 1300); shaded(c, (230, 230, 226), 60, 1020)
    c.rectangle(60, 300, 960, 200); c.set_source_rgb(*col((40, 120, 190))); c.fill()
    text_center(c, "LEISURE CENTRE", 540, 440, 100, (255, 255, 255))
    c.rectangle(0, 1600, W, 320); shaded(c, (120, 120, 122), 0, W, edge=False)
def s20_dyn(c, t, T, st):
    mum(c, 540, 1900, 1100, eyes="happy", mouth="smile", cap=True, armR=10, armL=10)
    u = 1100 / 2.85; c.rectangle(540 - 0.6 * u, 1900 - 1.9 * u, 1.2 * u, 0.25 * u); shaded(c, (240, 160, 190), 540 - .6 * u, 540 + .6 * u)

S = {
 "r10_01": lambda: scene(s01_bg, None, z=(1.0, 1.06, 540, 900), rain=0.5, fog=0.1),
 "r10_02": lambda: scene(bay, s02_dyn, z=(1.0, 1.06, 600, 1100), rain=0.3, fog=0.2),
 "r10_03": lambda: scene(s03_bg, s03_dyn, z=(1.0, 1.04, 540, 1000), rain=0.3, fog=0.2),
 "r10_04": lambda: scene(s04_bg, s04_dyn, z=(1.0, 1.04, 540, 1200), rain=0, fog=0),
 "r10_05": lambda: scene(bathroom, s05_dyn, z=(1.0, 1.1, 540, 1250), rain=0, fog=0),
 "r10_06": lambda: scene(bathroom, s06_dyn, z=(1.0, 1.06, 540, 1100), rain=0, fog=0),
 "r10_07": lambda: scene(lambda c: vgrad(c, 0, H, (90, 70, 60), (50, 40, 34)), s07_dyn, z=(1.0, 1.05, 540, 1200), rain=0, fog=0),
 "r10_08": lambda: scene(s08_bg, s08_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r10_09": lambda: scene(lounge, s09_dyn, z=(1.0, 1.06, 420, 1000), rain=0, fog=0),
 "r10_10": lambda: scene(bathroom, s10_dyn, z=(1.0, 1.05, 540, 1200), rain=0, fog=0),
 "r10_11": lambda: scene(s11_bg, s11_dyn, z=(1.0, 1.04, 600, 1100), rain=0, fog=0),
 "r10_12": lambda: scene(bathroom, s12_dyn, z=(1.0, 1.04, 540, 900), rain=0, fog=0),
 "r10_13": lambda: scene(bathroom, s13_dyn, z=(1.0, 1.1, 540, 900), rain=0, fog=0),
 "r10_14": lambda: scene(lambda c: street(c), s14_dyn, z=(1.0, 1.0, 540, 960), rain=0.3, fog=0, bright=lambda t, T: 0.85),
 "r10_15": lambda: scene(garden, s15_dyn, z=(1.0, 1.05, 540, 1100), rain=0, fog=0.4, bright=lambda t, T: 0.9),
 "r10_16": lambda: scene(s16_bg, s16_dyn, z=(1.0, 1.06, 540, 800), rain=0, fog=0),
 "r10_17": lambda: scene(bathroom, s17_dyn, z=(1.0, 1.05, 540, 1100), rain=0, fog=0),
 "r10_18": lambda: scene(bathroom, s18_dyn, z=(1.0, 1.05, 540, 1100), rain=0, fog=0),
 "r10_19": lambda: scene(bathroom, s19_dyn, z=(1.0, 1.05, 540, 1100), rain=0, fog=0),
 "r10_20": lambda: scene(s20_bg, s20_dyn, z=(1.0, 1.06, 540, 1000), rain=0.3, fog=0),
 "r10_21": lambda: endcard("RULE #10", ["NEVER SING IN THE BATH"]),
}
SOUND = {"rain_default": 0.0, "waves_default": 0.0, "drone": 0.25,
         "rain": {"r10_01": 0.6, "r10_02": 0.3, "r10_03": 0.3, "r10_14": 0.4, "r10_20": 0.4, "r10_21": 0.5}, "waves": {"r10_02": 0.7, "r10_03": 0.7, "r10_04": 0.5},
         "hits": [("r10_02", 0.4, 600, 0.3, 3, "boing"), ("r10_05", DUR["r10_05"] * 0.5, 0, 0.3, 0, "whoosh"), ("r10_05", DUR["r10_05"] * 0.6, 900, 0.2, 5, "bell"),
                  ("r10_10", 0.2, 523, 0.2, 0.6, "bell"), ("r10_10", 0.9, 659, 0.2, 0.6, "bell"), ("r10_10", 1.6, 784, 0.2, 0.6, "bell"),
                  ("r10_13", 0.1, 1047, 0.35, 0.3, "bell"), ("r10_14", 0.3, 2400, 0.3, 4, "bell"), ("r10_14", 0.35, 0, 0.5, 0, "whoosh"),
                  ("r10_15", 0.4, 700, 0.3, 6, "boing"), ("r10_15", 1.1, 700, 0.3, 6, "boing"), ("r10_15", 1.8, 700, 0.3, 6, "boing"),
                  ("r10_16", 0.2, 35, 0.6, 1.5, "thud"), ("r10_17", 0.3, 1047, 0.3, 0.4, "bell"),
                  ("r10_18", VO["18"] * 0.6, 523, 0.3, 0.3, "bell"), ("r10_18", VO["18"] * 0.6, 659, 0.3, 0.3, "bell"), ("r10_18", VO["18"] * 0.6, 784, 0.3, 0.3, "bell"),
                  ("r10_19", 0.2, 523, 0.2, 0.5, "bell"), ("r10_19", 0.2, 659, 0.2, 0.5, "bell"), ("r10_21", 0.0, 40, 0.4, 2.5, "thud")]}
CAPS = CAP.build(EPN, "scripts4.json", RED); CAPS.pop(max(CAPS, key=lambda k: int(k.split("_")[1])))

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, name=f"sheet_{EPN}", caps=CAPS, at=(0.6,))
    else: render_episode(EPN, S, DUR, "Port Solace - Rule 10 - The Duck.mp4", SOUND, caps=CAPS)
