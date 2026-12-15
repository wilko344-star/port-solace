import sys, json; sys.path.insert(0, "/home/claude/ep")
from kit import *
from ep_r2 import harbour_day
from ep_r3 import street

VO = {k[3:]: v for k, v in json.load(open(f"{EP}/vo3_durations.json")).items() if k.startswith("r5_")}
PAD = {"13": 1.8, "07": 0.8, "09": 0.7, "12": 0.9}
DUR = {f"r5_{k}": VO[k] + PAD.get(k, 0.5) for k in sorted(VO)}

BROWN = (122, 82, 46)
MAYOR = dict(coat=(34, 40, 62), pants=(30, 32, 44), hood=False, hair=(190, 190, 194))
ROSIE = dict(coat=(236, 196, 60), pants=(60, 90, 150), hood=False, hair=(110, 66, 36))

def stache(c, cx, cy, w, eyes="open", shake=0.0):
    cx += shake
    rrect(c, cx - 0.4 * w, cy - 0.1 * w, 0.8 * w, 0.24 * w, 0.11 * w); shaded(c, BROWN, cx - .4 * w, cx + .4 * w)
    for sg in (-1, 1):
        c.arc(cx + sg * 0.45 * w, cy - 0.02 * w, 0.11 * w, 0, 2 * math.pi); shaded(c, BROWN, cx + sg * .45 * w - .11 * w, cx + sg * .45 * w + .11 * w)
    c.set_source_rgb(.05, .05, .05)
    for sg in (-1, 1):
        ex, ey = cx + sg * 0.09 * w, cy - 0.01 * w
        if eyes == "open":
            c.arc(ex, ey, 0.028 * w, 0, 2 * math.pi); c.fill()
            c.set_source_rgb(1, 1, 1); c.arc(ex + 0.008 * w, ey - 0.01 * w, 0.009 * w, 0, 2 * math.pi); c.fill(); c.set_source_rgb(.05, .05, .05)
        elif eyes == "closed":
            c.set_line_width(0.015 * w); c.move_to(ex - 0.03 * w, ey); c.line_to(ex + 0.03 * w, ey); c.stroke()
    c.arc(cx, cy + 0.05 * w, 0.025 * w, 0, 2 * math.pi); c.set_source_rgb(*col((230, 130, 140))); c.fill()

def chain(c, cx, foot, h):
    u = h / 2.85; ty = foot - 2.16 * u
    c.set_source_rgb(*col((226, 186, 64))); c.set_line_width(0.05 * u)
    c.arc(cx, ty - 0.1 * u, 0.42 * u, 0.2 * math.pi, 0.8 * math.pi); c.stroke()
    c.new_path(); c.arc(cx, ty + 0.37 * u, 0.1 * u, 0, 2 * math.pi); shaded(c, (226, 186, 64), cx - .1 * u, cx + .1 * u)

def mayor(c, x, foot, h, st="none", eyes="open", mouth="line", shake=0.0, has_stache=True, armR=8):
    figure(c, x, foot, h, **MAYOR, eyes=eyes, mouth=mouth, armR=armR)
    chain(c, x, foot, h)
    u = h / 2.85; headT = foot - 2.85 * u
    c.rectangle(x - 0.26 * u, headT - 0.5 * u, 0.52 * u, 0.5 * u); shaded(c, (18, 18, 22), x - .26 * u, x + .26 * u)
    rrect(c, x - 0.42 * u, headT - 0.06 * u, 0.84 * u, 0.08 * u, 0.04 * u); shaded(c, (18, 18, 22), x - .42 * u, x + .42 * u)
    if has_stache: stache(c, x, headT + 0.46 * u, 0.72 * u, eyes=st, shake=shake)

def ferret(c, x, y, s, facing=1, phase=0.0, chain_=False):
    c.save(); c.translate(x, y); c.scale(facing * s, s)
    for k, lx in enumerate((-45, -30, 35, 50)):
        a = math.sin(phase + k * 1.6) * 0.6
        c.save(); c.translate(lx, -12); c.rotate(a); c.rectangle(-4, 0, 8, 14); shaded(c, (90, 60, 34), -4, 4, edge=False); c.restore()
    rrect(c, -100, -38, 46, 12, 6); shaded(c, (70, 46, 26), -100, -54, edge=False)
    rrect(c, -62, -44, 124, 34, 16); shaded(c, BROWN, -62, 62)
    c.arc(72, -36, 21, 0, 2 * math.pi); shaded(c, BROWN, 52, 92)
    for ex in (62, 80): c.arc(ex, -54, 7, 0, 2 * math.pi); shaded(c, (90, 60, 34), ex - 7, ex + 7, edge=False)
    c.arc(80, -38, 3.8, 0, 2 * math.pi); c.set_source_rgb(.05, .05, .05); c.fill()
    c.arc(93, -33, 4.5, 0, 2 * math.pi); c.set_source_rgb(*col((230, 130, 140))); c.fill()
    if chain_:
        c.set_source_rgb(*col((226, 186, 64))); c.set_line_width(3); c.arc(60, -24, 14, 0.1 * math.pi, 0.9 * math.pi); c.stroke()
    c.restore()

def ferret_sit(c, x, y, s, blink=False, chain_=False, glasses=False):
    rrect(c, x - 0.26 * s, y - 1.25 * s, 0.52 * s, 1.25 * s, 0.24 * s); shaded(c, BROWN, x - .26 * s, x + .26 * s)
    rrect(c, x - 0.14 * s, y - 1.05 * s, 0.28 * s, 0.8 * s, 0.12 * s); shaded(c, (214, 190, 150), x - .14 * s, x + .14 * s, edge=False)
    for sg in (-1, 1):
        rrect(c, x + sg * 0.12 * s - 0.06 * s, y - 0.95 * s, 0.12 * s, 0.3 * s, 0.06 * s); shaded(c, (90, 60, 34), x - .3 * s, x + .3 * s, edge=False)
    c.save(); c.translate(x, y - 1.45 * s); c.scale(1.25, 0.95); c.arc(0, 0, 0.27 * s, 0, 2 * math.pi); c.restore(); shaded(c, (226, 206, 170), x - .34 * s, x + .34 * s)
    for sg in (-1, 1): c.arc(x + sg * 0.27 * s, y - 1.66 * s, 0.065 * s, 0, 2 * math.pi); shaded(c, (226, 206, 170), x - .4 * s, x + .4 * s, edge=False)
    c.save(); c.translate(x, y - 1.5 * s); c.scale(1.6, 0.55); c.arc(0, 0, 0.17 * s, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*col((70, 46, 26))); c.fill()
    c.set_source_rgb(.03, .03, .03)
    for sg in (-1, 1):
        ex, ey = x + sg * 0.13 * s, y - 1.5 * s
        if blink:
            c.set_line_width(0.03 * s); c.move_to(ex - 0.05 * s, ey); c.line_to(ex + 0.05 * s, ey); c.stroke()
        else:
            c.arc(ex, ey, 0.05 * s, 0, 2 * math.pi); c.fill(); c.set_source_rgb(1, 1, 1); c.arc(ex + .015 * s, ey - .02 * s, .015 * s, 0, 2 * math.pi); c.fill(); c.set_source_rgb(.03, .03, .03)
    c.arc(x, y - 1.34 * s, 0.045 * s, 0, 2 * math.pi); c.set_source_rgb(*col((230, 130, 140))); c.fill()
    if glasses:
        c.set_source_rgb(.05, .05, .05); c.set_line_width(0.02 * s)
        for sg in (-1, 1): c.arc(x + sg * 0.13 * s, y - 1.5 * s, 0.09 * s, 0, 2 * math.pi); c.stroke()
    if chain_:
        c.set_source_rgb(*col((226, 186, 64))); c.set_line_width(0.04 * s); c.arc(x, y - 1.15 * s, 0.24 * s, 0.15 * math.pi, 0.85 * math.pi); c.stroke()
        c.new_path(); c.arc(x, y - 0.88 * s, 0.08 * s, 0, 2 * math.pi); shaded(c, (226, 186, 64), x - .08 * s, x + .08 * s)

def bunting(c, y, sag=60):
    cols = [(200, 50, 50), (240, 200, 60), (60, 110, 190), (240, 240, 240)]
    for row, yy_ in enumerate((y, y + 160)):
        c.set_source_rgb(.15, .15, .15); c.set_line_width(3)
        c.move_to(0, yy_); c.curve_to(360, yy_ + sag, 720, yy_ + sag, W, yy_); c.stroke()
        for k in range(14):
            px = 20 + k * 78; tt_ = px / W; py = yy_ + sag * 0.75 * 4 * tt_ * (1 - tt_)
            c.move_to(px - 26, py); c.line_to(px + 26, py); c.line_to(px, py + 60); c.close_path(); c.set_source_rgb(*col(cols[(k + row) % 4])); c.fill()

def town_hall(c):
    sky(c, 600, (96, 108, 120), (150, 156, 160))
    c.rectangle(40, 360, 1000, 1240); shaded(c, (186, 180, 166), 40, 1040, edge=False)
    c.move_to(20, 380); c.line_to(540, 120); c.line_to(1060, 380); c.close_path(); shaded(c, (170, 164, 150), 20, 1060)
    text_center(c, "TOWN HALL", 540, 330, 80, (60, 56, 50))
    for k in range(5):
        x = 110 + k * 210; c.rectangle(x, 420, 70, 1180); shaded(c, (210, 204, 190), x, x + 70)
    c.rectangle(0, 1600, W, 320); shaded(c, (120, 118, 112), 0, W, edge=False)
    for k in range(4): c.rectangle(0, 1600 + k * 50, W, 4); c.set_source_rgba(0, 0, 0, .25); c.fill()

def s01_bg(c):
    harbour_day(c); bunting(c, 120)
    board(c, 110, 500, 860, 700, [("PORT SOLACE", 90, 58, (120, 34, 30)), ("RULE #5", 240, 140, (25, 25, 28)),
                                 ("NEVER TOUCH", 370, 90, (25, 25, 28)), ("THE MAYOR'S", 490, 100, (25, 25, 28)), ("MOUSTACHE", 630, 130, (196, 38, 34))])

def s03_bg(c):
    town_hall(c)
    c.rectangle(240, 430, 600, 200); c.set_source_rgb(*col((196, 38, 34))); c.fill()
    text_center(c, "VOTE PYM", 540, 530, 96, (255, 255, 255)); text_center(c, "UNOPPOSED SINCE 1985", 540, 605, 48, (255, 230, 200))
def s03_dyn(c, t, T, st): mayor(c, 540, 1800, 950, eyes="open")

def s04_bg(c): town_hall(c)
def s04_dyn(c, t, T, st):
    bl = "none" if t < T * 0.62 else ("closed" if T * 0.8 < t < T * 0.8 + 0.18 else "open")
    mayor(c, 540, 4200, 3700, st=bl, eyes="open")

def fete(c):
    harbour_day(c); bunting(c, 120)
    c.rectangle(60, 900, 360, 400); shaded(c, (240, 240, 236), 60, 420)
    for k in range(6): c.rectangle(60 + k * 60, 900, 30, 400); c.set_source_rgba(0.85, 0.2, 0.2, .8); c.fill()
    c.move_to(30, 900); c.line_to(240, 760); c.line_to(450, 900); c.close_path(); shaded(c, (200, 50, 50), 30, 450)
    text_center(c, "CAKE", 240, 870, 60, (255, 255, 255))
def s05_dyn(c, t, T, st):
    mayor(c, 790, 1820, 1150)
    p = ease(t / T)
    figure(c, 160 + 340 * p, 1830 - 6 * abs(math.sin(t * 7)), 520, **ROSIE, eyes="happy", mouth="smile", step=math.sin(t * 7))
    pig(c, 160 + 340 * p, 1830 - 6 * abs(math.sin(t * 7)), 520)

def pig(c, x, foot, h):
    u = h / 2.85; headT = foot - 2.85 * u
    for sg in (-1, 1):
        c.arc(x + sg * 0.4 * u, headT + 0.2 * u, 0.14 * u, 0, 2 * math.pi); shaded(c, ROSIE["hair"], x + sg * .4 * u - .14 * u, x + sg * .4 * u + .14 * u)

def s06_bg(c):
    fete(c)
    for k, (x, cc) in enumerate([(130, (90, 60, 110)), (300, (60, 100, 120))]):
        figure(c, x, 1500, 420, coat=cc, hood=False, hair=[(200, 200, 200), (40, 40, 40)][k], bun=k == 0, eyes="wide", mouth="o")
def s06_dyn(c, t, T, st):
    mayor(c, 760, 1900, 1300, eyes="wide" if t > T * 0.6 else "open", st="open" if t > T * 0.7 else "none")
    c.rectangle(380, 1700, 260, 200); shaded(c, (150, 110, 70), 380, 640)
    reach = ease((t - T * 0.35) / (T * 0.4))
    figure(c, 510, 1702, 600, **ROSIE, eyes="happy", mouth="smile", armR=20 + 125 * reach)
    pig(c, 510, 1702, 600)

def s07_dyn(c, t, T, st):
    sn = t > T * 0.35
    sh = (math.sin(t * 60) * 18 * max(0, 1 - (t - T * 0.35) * 2)) if sn else 0
    mayor(c, 540, 4200, 3700, st="closed" if not sn else "open", eyes="wide" if sn else "open", shake=sh)
    if sn and t < T * 0.35 + 0.7:
        bubble(c, 540, 1550, "ACHOO!", 120, tail=(-1, -1))

def s08_bg(c):
    street(c)
def s08_dyn(c, t, T, st):
    mayor(c, 760, 1500, 900, eyes="wide", mouth="o", has_stache=False)
    p = t / T
    ferret(c, -250 + 1600 * p, 1860, 3.6, facing=1, phase=t * 22)

def s09_dyn(c, t, T, st):
    ferret_sit(c, 540, 1700, 620, blink=(T * 0.55 < t < T * 0.55 + 0.18))

def s10_bg(c):
    town_hall(c)
    c.rectangle(120, 500, 840, 240); c.set_source_rgb(*col((236, 200, 70))); c.fill()
    text_center(c, "EMERGENCY", 540, 610, 100, (120, 30, 30)); text_center(c, "ELECTION TODAY", 540, 710, 80, (120, 30, 30))
    c.rectangle(380, 1250, 320, 360); shaded(c, (40, 40, 46), 380, 700)
    c.rectangle(470, 1260, 140, 16); c.set_source_rgb(0, 0, 0); c.fill()
    text_center(c, "BALLOT", 540, 1450, 64, (230, 230, 230))
    rng = np.random.default_rng(5)
    for k in range(5):
        figure(c, 120 + k * 210, 1900, 520, coat=tuple(int(v) for v in rng.integers(50, 180, 3)), hood=True, view="back")

def s11_bg(c):
    town_hall(c)
    c.rectangle(90, 440, 900, 560); c.set_source_rgb(*col((20, 20, 24))); c.fill()
    text_center(c, "RESULTS", 540, 540, 80, (220, 220, 220))
    for k, (n, v, cc) in enumerate([("FERRET", "1,204", (250, 200, 80)), ("MAYOR PYM", "3", (200, 200, 200)), ("ROSIE", "2", (200, 200, 200))]):
        text_center(c, n, 380, 680 + k * 120, 84, cc); text_center(c, v, 820, 680 + k * 120, 84, cc)
def s11_dyn(c, t, T, st):
    c.rectangle(380, 1500, 320, 160); shaded(c, (230, 230, 226), 380, 700); text_center(c, "1", 540, 1620, 110, (200, 160, 40))
    ferret_sit(c, 540, 1502, 300, chain_=True)
    mayor(c, 190, 1880, 780, has_stache=False, eyes="closed", mouth="frown")
    figure(c, 880, 1880, 480, **ROSIE, eyes="happy", mouth="grin", armR=150 + 15 * math.sin(t * 6)); pig(c, 880, 1880, 480)

def s12_bg(c):
    vgrad(c, 0, H, (120, 100, 80), (80, 64, 50))
    c.rectangle(160, 200, 760, 180); c.set_source_rgb(*col((30, 30, 34))); c.fill()
    text_center(c, "MAYOR'S OFFICE", 540, 325, 96, (236, 200, 70))
    c.rectangle(100, 480, 300, 380); c.set_source_rgb(*col((60, 40, 30))); c.fill(); c.rectangle(120, 500, 260, 340); c.set_source_rgb(*col((200, 190, 170))); c.fill()
    text_center(c, "BINS: DONE", 250, 610, 42, (30, 30, 30)); text_center(c, "ROADS: DONE", 250, 690, 42, (30, 30, 30)); text_center(c, "RAIN: NO", 250, 770, 42, (196, 38, 34))
def s12_dyn(c, t, T, st):
    ferret_sit(c, 600, 1400, 430, chain_=True, glasses=True, blink=(T * .6 < t < T * .6 + .18))
    c.rectangle(0, 1350, W, 570); shaded(c, (110, 70, 40), 0, W)
    c.rectangle(0, 1350, W, 40); shaded(c, (140, 96, 56), 0, W)
    c.rectangle(160, 1250, 220, 100); shaded(c, (200, 60, 50), 160, 380); text_center(c, "IN", 270, 1325, 54, (255, 255, 255))
    c.save(); c.translate(860, 1350); c.rectangle(-20, -140, 40, 140); shaded(c, (230, 230, 230), -20, 20); c.restore()

S = {
 "r5_01": lambda: scene(s01_bg, None, z=(1.0, 1.06, 540, 850), rain=0.3, fog=0.1),
 "r5_02": lambda: scene(s01_bg, None, z=(1.3, 1.5, 540, 950), rain=0.3, fog=0.1),
 "r5_03": lambda: scene(s03_bg, s03_dyn, z=(1.0, 1.08, 540, 900), rain=0.3, fog=0.1),
 "r5_04": lambda: scene(s04_bg, s04_dyn, z=(1.0, 1.1, 540, 1250), rain=0.3, fog=0.0),
 "r5_05": lambda: scene(fete, s05_dyn, z=(1.0, 1.03, 540, 1200), rain=0.25, fog=0.1),
 "r5_06": lambda: scene(s06_bg, s06_dyn, z=(1.0, 1.1, 640, 1100), rain=0.25, fog=0.0),
 "r5_07": lambda: scene(s04_bg, s07_dyn, z=(1.05, 1.05, 540, 1250), rain=0.25, fog=0.0),
 "r5_08": lambda: scene(s08_bg, s08_dyn, z=(1.0, 1.0, 540, 960), rain=0.8, fog=0.2),
 "r5_09": lambda: scene(lambda c: vgrad(c, 0, H, (120, 128, 136), (90, 96, 104)), s09_dyn, z=(1.0, 1.1, 540, 900), rain=0.3, fog=0.0),
 "r5_10": lambda: scene(s10_bg, None, z=(1.0, 1.06, 540, 900), rain=0.6, fog=0.1),
 "r5_11": lambda: scene(s11_bg, s11_dyn, z=(1.0, 1.05, 540, 1000), rain=0.4, fog=0.0),
 "r5_12": lambda: scene(s12_bg, s12_dyn, z=(1.0, 1.08, 600, 1000), rain=0, fog=0),
 "r5_13": lambda: endcard("RULE #5", ["NEVER TOUCH", "THE MAYOR'S MOUSTACHE"]),
}
SOUND = {"rain_default": 0.35, "waves_default": 0.4, "drone": 0.3, "rain": {"r5_08": 0.9, "r5_12": 0, "r5_13": 0.5}, "waves": {"r5_12": 0, "r5_08": 0.1},
         "hits": [("r5_04", DUR["r5_04"] * 0.72, 600, 0.2, 4, "bell"), ("r5_07", DUR["r5_07"] * 0.35, 220, 0.35, 2, "boing"),
                  ("r5_08", 0.05, 0, 0.35, 0, "whoosh"), ("r5_11", 0.2, 784, 0.25, 1.5, "bell"), ("r5_11", 0.4, 988, 0.25, 1.5, "bell"),
                  ("r5_13", 0.0, 40, 0.4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, name="sheet_r5")
    else: render_episode("r5", S, DUR, "Port Solace - Rule 5 - The Moustache.mp4", SOUND)
