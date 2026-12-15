import sys, json; sys.path.insert(0, "/home/claude/ep")
from kit import *
from ep_r2 import harbour_day
import caps as CAP

EPN = "r8"
VO = {k[len(EPN) + 1:]: v for k, v in json.load(open(f"{EP}/vo4_durations.json")).items() if k.startswith(EPN + "_")}
PAD = {"21": 1.8, "14": 0.9, "16": 0.8, "18": 1.0, "05": 0.6}
DUR = {f"{EPN}_{k}": VO[k] + PAD.get(k, 0.35) for k in sorted(VO)}
RED = {"illegal", "crab", "forever", "oi", "muzzles", "grandad", "whistles", "sausages", "bubble", "whistled", "duets", "eight", "lighthouse"}

CRAB = (214, 64, 42)
STAN = dict(coat=(70, 110, 70), pants=(80, 70, 60), hood=False, hair=(226, 226, 228), cap=(90, 80, 70))

def notes(c, x, y, t, n=4, s=60, colr=(30, 30, 40), spread=200):
    for k in range(n):
        ph = (t * 0.6 + k / n) % 1.0
        nx = x + math.sin(k * 2.3 + t * 2) * spread * 0.5 + (k - n / 2) * spread / n
        ny = y - ph * 500; a = 1 - ph
        c.save(); c.translate(nx, ny); c.rotate(0.2 * math.sin(t * 3 + k))
        c.set_source_rgba(*col(colr), a)
        c.save(); c.scale(1.25, 1); c.arc(0, 0, s * 0.22, 0, 2 * math.pi); c.restore(); c.fill()
        c.rectangle(s * 0.22, -s * 0.9, s * 0.08, s * 0.9); c.fill()
        c.move_to(s * 0.3, -s * 0.9); c.curve_to(s * 0.6, -s * 0.7, s * 0.6, -s * 0.5, s * 0.45, -s * 0.35); c.set_line_width(s * 0.08); c.stroke()
        c.restore()

def crab(c, x, y, s, mouth="line", eyes="open", claw=0.0, tear=False, t=0.0, submerged=None, light=1.0):
    def sh(cc, x0, x1, edge=True): shaded(c, cc, x0, x1, light, edge)
    for sg in (-1, 1):
        for k in range(3):
            bx = x + sg * (0.35 + 0.12 * k) * s; by = y - 0.15 * s
            c.set_source_rgb(*col(CRAB, 0.75 * light)); c.set_line_width(0.07 * s); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(bx, by); c.line_to(bx + sg * 0.3 * s, by - 0.12 * s + 0.03 * s * math.sin(t * 4 + k)); c.line_to(bx + sg * 0.42 * s, by + 0.3 * s); c.stroke()
    for sg in (-1, 1):
        c.save(); c.translate(x + sg * 0.48 * s, y - 0.35 * s); c.rotate(sg * (1.0 - 0.6 * claw))
        rrect(c, -0.07 * s, -0.45 * s, 0.14 * s, 0.45 * s, 0.06 * s); sh(CRAB, -0.07 * s, 0.07 * s)
        c.translate(0, -0.55 * s); c.rotate(-sg * 0.5)
        c.save(); c.scale(0.85, 1.25); c.arc(0, 0, 0.2 * s, 0, 2 * math.pi); c.restore(); sh(CRAB, -0.18 * s, 0.18 * s)
        c.set_source_rgb(*col(CRAB, 0.45)); c.set_line_width(0.035 * s)
        c.move_to(-0.02 * s, -0.27 * s); c.line_to(0.02 * s, -0.05 * s); c.line_to(0.1 * s, -0.22 * s); c.stroke()
        c.restore()
    c.save(); c.translate(x, y - 0.4 * s); c.scale(1, 0.62); c.arc(0, 0, 0.55 * s, 0, 2 * math.pi); c.restore(); sh(CRAB, x - .55 * s, x + .55 * s)
    for sg in (-1, 1):
        c.set_source_rgb(*col(CRAB, 0.9 * light)); c.set_line_width(0.05 * s); c.move_to(x + sg * 0.18 * s, y - 0.65 * s); c.line_to(x + sg * 0.22 * s, y - 0.95 * s); c.stroke()
        ex, ey = x + sg * 0.22 * s, y - 1.02 * s
        c.arc(ex, ey, 0.1 * s, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
        if eyes == "narrow":
            c.set_source_rgb(*col(CRAB)); c.rectangle(ex - 0.11 * s, ey - 0.11 * s, 0.22 * s, 0.09 * s); c.fill()
            c.set_source_rgb(0, 0, 0); c.arc(ex, ey + 0.03 * s, 0.045 * s, 0, 2 * math.pi); c.fill()
        else:
            r = 0.055 * s if eyes != "wide" else 0.04 * s
            c.set_source_rgb(0, 0, 0); c.arc(ex, ey, r, 0, 2 * math.pi); c.fill()
            c.set_source_rgb(1, 1, 1); c.arc(ex + 0.015 * s, ey - 0.02 * s, 0.015 * s, 0, 2 * math.pi); c.fill()
    my = y - 0.38 * s
    c.set_source_rgb(.15, .03, .03)
    if mouth == "line":
        c.set_line_width(0.025 * s); c.move_to(x - 0.12 * s, my); c.line_to(x + 0.12 * s, my); c.stroke()
    elif mouth in ("whistle", "open"):
        r = 0.06 * s if mouth == "whistle" else 0.13 * s
        c.save(); c.translate(x, my); c.scale(1, 1.2 if mouth == "whistle" else 0.8); c.arc(0, 0, r, 0, 2 * math.pi); c.restore(); c.fill()
        c.set_source_rgb(1, 1, 1)
        tw = r * 0.7
        c.rectangle(x - tw - r * 0.12, my - r * (1.15 if mouth == "whistle" else 0.8), tw, r * 0.55); c.fill()
        c.rectangle(x + r * 0.12, my - r * (1.15 if mouth == "whistle" else 0.8), tw, r * 0.55); c.fill()
    if tear:
        c.save(); c.translate(x + 0.22 * s, y - 0.85 * s + (t * 0.15 * s) % (0.3 * s)); c.move_to(0, -0.04 * s); c.curve_to(0.03 * s, 0, 0.03 * s, 0.03 * s, 0, 0.03 * s); c.curve_to(-0.03 * s, 0.03 * s, -0.03 * s, 0, 0, -0.04 * s)
        c.set_source_rgb(*col((150, 210, 250))); c.fill(); c.restore()

def stan(c, x, foot, h, eyes="happy", mouth="grin", gap=True, **kw):
    figure(c, x, foot, h, **STAN, eyes=eyes, mouth=mouth, **kw)
    if gap and mouth in ("grin", "shout", "o"):
        u = h / 2.85; headT = foot - 2.85 * u; my = headT + 0.31 * u + 0.15 * u
        if mouth == "grin":
            c.rectangle(x - 0.075 * u, my - 0.03 * u, 0.06 * u, 0.04 * u); c.set_source_rgb(1, 1, 1); c.fill()
            c.rectangle(x + 0.015 * u, my - 0.03 * u, 0.06 * u, 0.04 * u); c.fill()

def sunset(c, y1=1150): vgrad(c, 0, y1, (250, 150, 90), (255, 214, 150))

def s01_bg(c):
    harbour_day(c)
    board(c, 90, 430, 900, 760, [("PORT SOLACE - RULE #8", 80, 54, (120, 34, 30)), ("WHISTLING", 250, 150, (25, 25, 28)), ("IS ILLEGAL", 400, 130, (196, 38, 34))])
    cx, cy = 540, 600 + 430
    c.new_path(); c.arc(cx, cy, 110, 0, 2 * math.pi); c.set_source_rgb(*col((196, 38, 34))); c.set_line_width(22); c.stroke()
    rrect(c, cx - 70, cy - 25, 110, 50, 20); c.set_source_rgb(*col((60, 60, 66))); c.fill(); c.rectangle(cx + 30, cy - 12, 50, 24); c.fill()
    c.set_line_width(22); c.set_source_rgb(*col((196, 38, 34))); c.move_to(cx - 78, cy - 78); c.line_to(cx + 78, cy + 78); c.stroke()

def s02_dyn(c, t, T, st):
    c.save(); c.push_group(); crab(c, 540, 1860, 900, eyes="narrow", t=t); c.pop_group_to_source(); c.paint_with_alpha(0.25); c.restore()
    for k in range(10):
        bx = 300 + k * 50 + 30 * math.sin(k * 3); by = 1800 - ((t * 120 + k * 90) % 500)
        c.new_path(); c.arc(bx, by, 10 + k % 3 * 4, 0, 2 * math.pi); c.set_source_rgba(.8, .9, 1, .5); c.set_line_width(3); c.stroke()

def s03_bg(c): sky(c, 1250, (96, 108, 120), (150, 156, 160))
def s03_dyn(c, t, T, st):
    rise = ease(t / (T * 0.5))
    crab(c, 560, 1700 + 500 * (1 - rise), 1150, eyes="open", t=t, claw=0.2 * math.sin(t))
    sea(c, 1250, H, (92, 106, 118), (56, 66, 76), glint=0.12)
    lh = lighthouse(c, 260, 1300, 420, dim=0.95); lamp_window(c, lh, False)
    rocks(c, 100, 1300, 300, 60, seed=2)

def s04_bg(c):
    vgrad(c, 0, H, (30, 90, 120), (10, 30, 50))
    c.rectangle(0, 1650, W, 270); shaded(c, (160, 140, 100), 0, W, 0.6, edge=False)
    board(c, 640, 1250, 360, 200, [("QUIET", 120, 90, (25, 25, 28))], base=(170, 160, 140), post=False)
    c.rectangle(805, 1450, 30, 220); shaded(c, (70, 52, 38), 805, 835)
def s04_dyn(c, t, T, st):
    crab(c, 380, 1720, 700, eyes="narrow", t=t * 0.3)
    for k in range(6):
        c.new_path(); c.arc(380 + 30 * math.sin(k + t), 1100 - ((t * 80 + k * 80) % 480), 12, 0, 2 * math.pi); c.set_source_rgba(.8, .9, 1, .5); c.set_line_width(3); c.stroke()

def s05_bg(c): harbour_day(c)
def s05_dyn(c, t, T, st):
    p = ease(t / (T * 0.4)); q = ease((t - T * 0.55) / (T * 0.35))
    fy = 1500 - 260 * p + 900 * q
    c.save(); c.rectangle(0, 0, W, 1500); c.clip()
    figure(c, 540, fy, 420, coat=(200, 120, 60), hood=False, hair=(60, 40, 30), eyes="wide", mouth="o", armL=150, armR=150)
    c.restore()
    c.save(); c.translate(540, 1500 - 520 * p + 900 * q); c.rotate(math.pi)
    c.translate(-540, -1500); crab_claw_only(c, 540, 1500, 900); c.restore()

def crab_claw_only(c, x, y, s):
    c.save(); c.translate(x, y)
    rrect(c, -0.07 * s, 0, 0.14 * s, 0.5 * s, 0.06 * s); shaded(c, CRAB, -0.07 * s, 0.07 * s)
    c.save(); c.scale(1, 1.25); c.arc(0, -0.05 * s, 0.2 * s, 0, 2 * math.pi); c.restore(); shaded(c, CRAB, -0.2 * s, 0.2 * s)
    c.restore()

def pitch(c):
    sky(c, 700, (110, 160, 210), (190, 210, 225))
    vgrad(c, 700, H, (90, 170, 80), (60, 130, 60))
    c.set_source_rgba(1, 1, 1, .7); c.set_line_width(8); c.move_to(0, 1200); c.line_to(W, 1200); c.stroke()
    c.new_path(); c.save(); c.translate(540, 1200); c.scale(1, 0.3); c.arc(0, 0, 300, 0, 2 * math.pi); c.restore(); c.stroke()
def s06_dyn(c, t, T, st):
    for k, x in enumerate((140, 940)):
        figure(c, x, 1500, 500, coat=[(200, 40, 40), (40, 90, 200)][k], pants=(240, 240, 240), hood=False, hair=(40, 30, 20), eyes="open", mouth="line", step=math.sin(t * 8 + k))
    figure(c, 540, 1850, 1000, coat=(20, 20, 24), pants=(20, 20, 24), hood=False, hair=(30, 30, 30), eyes="narrow", brows="angry", mouth="shout", armR=100)
    if t > VO["06"] * 0.6: bubble(c, 540, 330, "OI!", 170, tail=(-1, 1))

def s07_bg(c):
    harbour_day(c)
    for k in range(18):
        x = 140 + (k % 6) * 140 + (k // 6) * 30; y = 1400 - (k // 6) * 110
        rrect(c, x - 55, y - 100, 110, 100, 30); shaded(c, [(220, 220, 225), (200, 60, 50), (60, 120, 190)][k % 3], x - 55, x + 55)
        c.rectangle(x + 50, y - 80, 30, 14); c.set_source_rgb(.2, .2, .2); c.fill()
    c.set_source_rgb(.2, .2, .22); c.set_line_width(5)
    for x in range(60, W, 40): c.move_to(x, 1050); c.line_to(x, 1520); c.stroke()
    c.move_to(40, 1050); c.line_to(W, 1050); c.stroke()
    c.rectangle(200, 780, 680, 200); c.set_source_rgb(*col((236, 200, 70))); c.fill()
    text_center(c, "CONFISCATED", 540, 870, 90, (120, 30, 30)); text_center(c, "KETTLES", 540, 955, 80, (120, 30, 30))
    for k in range(4):
        x = 160 + k * 240; rrect(c, x - 50, 1560, 100, 110, 14); shaded(c, [(240, 240, 236), (200, 80, 80), (80, 140, 200), (240, 200, 80)][k], x - 50, x + 50)
def s07_post(f, t, T, st): return cv2.add(f, glow_layer((900, 120), 600, 0.35, tint=(150, 220, 255)))

def muzzle(c, x, y, sc, facing=1):
    hx = x + facing * 58 * sc; hy = y - 92 * sc
    c.set_source_rgb(.1, .1, .1); c.set_line_width(3 * sc)
    for k in range(4):
        c.new_path(); c.save(); c.translate(hx + facing * k * 6 * sc, hy); c.scale(1, 1.3); c.arc(0, 0, 14 * sc, 0, 2 * math.pi); c.restore(); c.stroke()
    c.move_to(hx - facing * 30 * sc, hy - 18 * sc); c.line_to(hx + facing * 22 * sc, hy - 14 * sc); c.stroke()
def s08_bg(c):
    harbour_day(c)
    c.set_source_rgb(.2, .2, .22); c.set_line_width(14); c.move_to(0, 1450); c.line_to(W, 1450); c.stroke()
def s08_dyn(c, t, T, st):
    for k, (x, f, hat) in enumerate([(250, 1, False), (560, -1, True), (850, 1, False)]):
        gull(c, x, 1445, 2.6 if hat else 2.2, facing=f, hat=hat, eye="angry", head_tilt=0.08 * math.sin(t * 2 + k))
        muzzle(c, x, 1445, 2.6 if hat else 2.2, facing=f)

def home(c):
    vgrad(c, 0, 1300, (200, 170, 130), (170, 140, 104))
    c.rectangle(0, 1300, W, 620); shaded(c, (120, 80, 50), 0, W, 0.8, edge=False)
    c.rectangle(640, 300, 300, 360); c.set_source_rgb(*col((90, 60, 40))); c.fill(); c.rectangle(660, 320, 260, 320); c.set_source_rgb(*col((150, 190, 210))); c.fill()
    text_center(c, "GRANDAD", 790, 480, 50, (40, 40, 40)); text_center(c, "1946", 790, 550, 50, (40, 40, 40))
    rrect(c, 160, 900, 520, 700, 80); shaded(c, (150, 60, 50), 160, 680)
def s09_dyn(c, t, T, st):
    stan(c, 420, 1750 - 4 * abs(math.sin(t * 3)), 1000, eyes="happy", mouth="grin")
    rrect(c, 130, 1400, 580, 300, 60); shaded(c, (160, 66, 54), 130, 710)

def s10_dyn(c, t, T, st):
    stan(c, 540, 4100, 3400, eyes="happy", mouth="grin")
    if t > VO["10"] * 0.7: notes(c, 540, 1400, t, n=3, s=110, spread=300)

def s11_bg(c):
    vgrad(c, 0, H, (226, 220, 206), (190, 182, 166))
    c.rectangle(120, 260, 840, 320); c.set_source_rgb(*col((250, 250, 246))); c.fill_preserve(); c.set_source_rgb(.2, .2, .2); c.set_line_width(6); c.stroke()
    text_center(c, "SAUSAGES", 540, 450, 130, (40, 40, 44))
    c.set_source_rgb(*col((200, 40, 34))); c.set_line_width(18); c.move_to(160, 420); c.line_to(920, 380); c.stroke()
    text_center(c, "LONG MEAT", 560, 690, 120, (200, 40, 34))
    for k in range(5):
        rrect(c, 160 + k * 160, 1500, 140, 50, 25); shaded(c, (190, 110, 90), 160 + k * 160, 300 + k * 160)
def s11_dyn(c, t, T, st):
    stan(c, 540, 2300, 1450, eyes="open", mouth="line", gap=False, armR=60)

def stall(c):
    harbour_day(c)
    c.rectangle(0, 1250, W, 670); shaded(c, (230, 236, 240), 0, W, 0.8)
    for k in range(10):
        x = 60 + k * 100; c.save(); c.translate(x, 1330); c.rotate(0.3 * math.sin(k)); c.save(); c.scale(1, 0.4); c.arc(0, 0, 45, 0, 2 * math.pi); c.restore()
        shaded(c, (150, 170, 190), -45, 45); c.move_to(40, 0); c.line_to(70, -20); c.line_to(70, 20); c.close_path(); shaded(c, (130, 150, 170), 40, 70); c.restore()
    c.rectangle(0, 300, W, 120); c.set_source_rgb(*col((40, 90, 160))); c.fill()
    for k in range(9): c.rectangle(k * 130, 300, 65, 120); c.set_source_rgb(1, 1, 1); c.fill()
def s12_dyn(c, t, T, st):
    figure(c, 780, 1500, 900, coat=(236, 236, 236), pants=(40, 60, 100), hood=False, hair=(150, 80, 40), eyes="open", mouth="smile", armL=30)
    stan(c, 260, 1900, 900, eyes="open", mouth="line", gap=False, view="front")
    if t > VO["12"] * 0.55: bubble(c, 600, 300, "WHAT CAN I GET YOU?", 74, tail=(1, 1))
def s12_front(c):
    stall(c)

def s13_dyn(c, t, T, st):
    stan(c, 540 + 3 * math.sin(t * 40), 4100, 3400, eyes="wide", mouth="tight", gap=False, brows="worried")
    u = 3400 / 2.85; hy = 4100 - 2.85 * u
    c.save(); c.translate(540 + 0.34 * u, hy + 0.2 * u + (t * 120) % (0.3 * u)); c.move_to(0, -30); c.curve_to(22, 0, 22, 26, 0, 26); c.curve_to(-22, 26, -22, 0, 0, -30)
    c.set_source_rgb(*col((150, 210, 250))); c.fill(); c.restore()

def s14_dyn(c, t, T, st):
    stan(c, 540, 4100, 3400, eyes="closed", mouth="grin", brows="worried")
    notes(c, 540, 1500, t, n=6, s=130, spread=700, colr=(196, 38, 34))
    if t > 0.25: bubble(c, 540, 300, "SIX SAUSAGES", 110, tail=(1, 1))

def s15_bg(c):
    harbour_day(c)
    for k, x in enumerate((150, 380, 720, 930)):
        figure(c, x, 1900, 520, coat=[(90, 60, 110), (60, 100, 120), (150, 120, 60), (120, 60, 60)][k], hood=False, hair=(60, 60, 60), eyes="wide", mouth="o")
def s15_dyn(c, t, T, st):
    if t > VO["15"] * 0.5:
        rng = np.random.default_rng(int(t * 10))
        for k in range(25):
            bx = rng.uniform(100, 980); by = rng.uniform(1170, 1480); r = rng.uniform(8, 30)
            c.new_path(); c.arc(bx, by, r, 0, 2 * math.pi); c.set_source_rgba(.9, .95, 1, .55); c.set_line_width(4); c.stroke()

def s16_bg(c): sky(c, 1300, (80, 90, 104), (140, 146, 152))
def s16_dyn(c, t, T, st):
    rise = ease(t / (T * 0.55))
    crab(c, 540, 1900 + 900 * (1 - rise), 1500, eyes="open", t=t, claw=0.7 * rise)
    sea(c, 1300, H, (90, 104, 116), (50, 60, 70), glint=0.15)
    if 0.05 < rise < 0.95:
        for k in range(30):
            a = k / 30 * math.pi; r = 600 * rise
            c.new_path(); c.arc(540 + math.cos(a) * r * 1.2, 1300 - math.sin(a) * r * 0.6, 20, 0, 2 * math.pi); c.set_source_rgba(.9, .95, 1, .7); c.fill()
def s16_post(f, t, T, st):
    return f

def s17_bg(c): sky(c, 1500, (80, 90, 104), (140, 146, 152)); sea(c, 1500, H, (90, 104, 116), (50, 60, 70))
def s17_dyn(c, t, T, st):
    op = ease((t - VO["17"] * 0.75) / 0.4)
    crab(c, 540, 1950, 1250, eyes="open", mouth="open" if op > 0.5 else "line", t=t)
    stan(c, 880, 1900, 560, eyes="wide", mouth="o", gap=False)

def s18_dyn(c, t, T, st):
    crab(c, 540, 1950, 1250, eyes="narrow", mouth="whistle", t=t, claw=0.5 + 0.2 * math.sin(t * 3))
    stan(c, 880, 1900, 560, eyes="wide", mouth="o", gap=False)
    notes(c, 540, 1300, t, n=7, s=120, spread=800, colr=(30, 30, 40))

def s19_dyn(c, t, T, st):
    crab(c, 540, 2500, 1750, eyes="open", mouth="whistle", t=t, tear=True)

def s20_bg(c):
    sunset(c); sea(c, 1150, 1500, (200, 140, 110), (120, 80, 80), glint=0.25)
    wall(c, 1500, H, c=(110, 90, 80))
    board(c, 60, 300, 420, 170, [("SATURDAYS: DUETS", 110, 52, (120, 34, 30))], post=False)
def s20_dyn(c, t, T, st):
    crab(c, 760, 1560, 820, eyes="narrow", mouth="whistle", t=t, claw=0.15 * math.sin(t * 2))
    stan(c, 250, 1820, 680, eyes="closed", mouth="grin", armR=20 + 10 * math.sin(t * 3))
    notes(c, 520, 1200, t, n=8, s=90, spread=800, colr=(120, 40, 40))

S = {
 "r8_01": lambda: scene(s01_bg, None, z=(1.0, 1.06, 540, 900), rain=0.25, fog=0.1),
 "r8_02": lambda: scene(lambda c: (harbour_day(c)), s02_dyn, z=(1.0, 1.1, 540, 1500), rain=0.25, fog=0.1),
 "r8_03": lambda: scene(s03_bg, s03_dyn, z=(1.0, 1.0, 540, 960), rain=0.25, fog=0.2),
 "r8_04": lambda: scene(s04_bg, s04_dyn, z=(1.0, 1.06, 400, 1300), rain=0, fog=0),
 "r8_05": lambda: scene(s05_bg, s05_dyn, z=(1.0, 1.0, 540, 960), rain=0.25, fog=0.1),
 "r8_06": lambda: scene(pitch, s06_dyn, z=(1.0, 1.05, 540, 1100), rain=0, fog=0),
 "r8_07": lambda: scene(s07_bg, None, z=(1.0, 1.06, 540, 1200), rain=0, fog=0, post=s07_post),
 "r8_08": lambda: scene(s08_bg, s08_dyn, z=(1.0, 1.06, 540, 1300), rain=0.2, fog=0.1),
 "r8_09": lambda: scene(home, s09_dyn, z=(1.0, 1.06, 420, 1000), rain=0, fog=0),
 "r8_10": lambda: scene(home, s10_dyn, z=(1.0, 1.06, 540, 900), rain=0, fog=0),
 "r8_11": lambda: scene(s11_bg, s11_dyn, z=(1.0, 1.04, 540, 900), rain=0, fog=0),
 "r8_12": lambda: scene(stall, s12_dyn, z=(1.0, 1.04, 540, 1100), rain=0.2, fog=0),
 "r8_13": lambda: scene(stall, s13_dyn, z=(1.0, 1.08, 540, 900), rain=0, fog=0),
 "r8_14": lambda: scene(stall, s14_dyn, z=(1.0, 1.04, 540, 900), rain=0, fog=0),
 "r8_15": lambda: scene(s15_bg, s15_dyn, z=(1.0, 1.05, 540, 1300), rain=0.2, fog=0.2),
 "r8_16": lambda: scene(s16_bg, s16_dyn, z=(1.0, 1.0, 540, 960), rain=0.5, fog=0.3, bright=lambda t, T: 1 - 0.15 * ease(t / T)),
 "r8_17": lambda: scene(s17_bg, s17_dyn, z=(1.0, 1.05, 540, 900), rain=0.4, fog=0.1),
 "r8_18": lambda: scene(s17_bg, s18_dyn, z=(1.0, 1.05, 540, 900), rain=0.3, fog=0.1),
 "r8_19": lambda: scene(s17_bg, s19_dyn, z=(1.0, 1.08, 540, 900), rain=0.2, fog=0),
 "r8_20": lambda: scene(s20_bg, s20_dyn, z=(1.0, 1.05, 540, 1100), rain=0, fog=0, post=lambda f, t, T, st: cv2.add(f, glow_layer((540, 900), 700, 0.25, tint=(150, 200, 255)))),
 "r8_21": lambda: endcard("RULE #8", ["NEVER WHISTLE"]),
}
def whistle_hits(at, n=3):
    return [("r8_14", at + k * 0.18, f, 0.25, 3, "bell") for k, f in enumerate([1568, 1760, 2093][:n])]
SOUND = {"rain_default": 0.25, "waves_default": 0.7, "drone": 0.3,
         "rain": {"r8_04": 0, "r8_06": 0, "r8_07": 0, "r8_09": 0, "r8_10": 0, "r8_11": 0, "r8_20": 0, "r8_16": 0.6, "r8_21": 0.5},
         "waves": {"r8_04": 0.2, "r8_06": 0, "r8_09": 0, "r8_10": 0, "r8_11": 0, "r8_16": 1.0},
         "hits": [("r8_02", 0.3, 40, 0.5, 2, "thud"), ("r8_03", DUR["r8_03"] * 0.3, 35, 0.6, 1.5, "thud"), ("r8_05", DUR["r8_05"] * 0.55, 0, 0.35, 0, "whoosh"),
                  ("r8_06", VO["06"] * 0.6, 220, 0.3, 3, "boing"), ("r8_10", VO["10"] * 0.75, 1760, 0.2, 4, "bell"),
                  ("r8_14", 0.3, 1760, 0.3, 2, "bell"), ("r8_14", 0.7, 2093, 0.3, 2, "bell"), ("r8_16", 0.2, 35, 0.7, 1, "thud"), ("r8_16", 0.3, 0, 0.4, 0, "whoosh"),
                  ("r8_18", 0.2, 1568, 0.3, 1.5, "bell"), ("r8_18", 0.5, 1760, 0.3, 1.5, "bell"), ("r8_18", 0.8, 2093, 0.3, 1.5, "bell"),
                  ("r8_20", 0.3, 1047, 0.2, 1.5, "bell"), ("r8_20", 0.8, 1319, 0.2, 1.5, "bell"), ("r8_20", 1.3, 1568, 0.2, 1.5, "bell"),
                  ("r8_21", 0.0, 40, 0.4, 2.5, "thud")]}
CAPS = CAP.build(EPN, "scripts4.json", RED); CAPS.pop(max(CAPS))

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, name=f"sheet_{EPN}", caps=CAPS, at=(0.5,))
    else: render_episode(EPN, S, DUR, "Port Solace - Rule 8 - The Crab.mp4", SOUND, caps=CAPS)
