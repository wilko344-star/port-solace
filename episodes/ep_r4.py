import sys, json; sys.path.insert(0, "/home/claude/ep")
from kit import *

VO = {k[3:]: v for k, v in json.load(open(f"{EP}/vo2_durations.json")).items() if k.startswith("r4_")}
PAD = {"13": 1.8, "06": 0.8, "07": 0.8, "09": 1.0, "10": 0.6, "12": 0.9}
DUR = {f"r4_{k}": VO[k] + PAD.get(k, 0.5) for k in sorted(VO)}

MAG = dict(coat=(122, 66, 142), pants=(70, 60, 80), hood=False, hair=(206, 206, 210), bun=True)
DEV = dict(coat=(232, 120, 40), pants=(40, 44, 60), hood=False, hair=(28, 26, 26))
WARM = (120, 205, 255)

def hall(c, banner=True):
    vgrad(c, 0, H, (120, 46, 50), (70, 26, 30))
    c.set_source_rgba(1, 1, 1, 0.05)
    for x in range(0, W, 70): c.rectangle(x, 0, 28, 1300); c.fill()
    c.rectangle(0, 1100, W, 820); shaded(c, (96, 64, 40), 0, W, 0.8, edge=False)
    c.set_source_rgba(0, 0, 0, .3); c.set_line_width(4)
    for x in range(0, W, 180): c.move_to(x, 1100); c.line_to(x, H); c.stroke()
    if banner:
        c.rectangle(90, 120, 900, 150); c.set_source_rgb(*col((236, 200, 70))); c.fill()
        text_center(c, "BINGO THURSDAYS", 540, 235, 110, (120, 30, 30))
    for x in (200, 540, 880):
        c.set_source_rgb(.1, .1, .1); c.set_line_width(4); c.move_to(x, 0); c.line_to(x, 60); c.stroke()
        c.arc(x, 80, 34, math.pi, 2 * math.pi); c.close_path(); c.set_source_rgb(*col((240, 220, 160))); c.fill()

def lamps_glow(f, inten=0.5):
    for x in (200, 540, 880): f = cv2.add(f, glow_layer((x, 90), 260, inten, tint=WARM))
    return f

def table(c, y, x0=-20, x1=W + 20, depth=60):
    c.rectangle(x0, y, x1 - x0, depth); shaded(c, (150, 110, 70), x0, x1)
    c.rectangle(x0, y + depth, x1 - x0, H); shaded(c, (110, 76, 46), x0, x1, 0.8)

def bcard(c, x, y, w, dabs=(), seed=1, ang=0.0):
    h = w * 0.55; r = np.random.default_rng(seed)
    c.save(); c.translate(x, y); c.rotate(ang)
    c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(*col((246, 244, 236))); c.fill_preserve(); c.set_source_rgb(.2, .2, .2); c.set_line_width(2); c.stroke()
    cw, ch = w / 9, h / 3
    for i in range(9):
        for j in range(3):
            cx_, cy_ = -w / 2 + (i + .5) * cw, -h / 2 + (j + .5) * ch
            if (i + j * 2) % 3 == 0: continue
            c.set_source_rgb(.15, .15, .2); c.select_font_face("Anton"); c.set_font_size(ch * 0.45)
            c.move_to(cx_ - ch * 0.2, cy_ + ch * 0.17); c.show_text(str(i * 10 + int(r.integers(1, 9))))
            if (i * 3 + j) in dabs:
                c.arc(cx_, cy_, ch * 0.36, 0, 2 * math.pi); c.set_source_rgba(0.95, 0.2, 0.55, 0.7); c.fill()
    c.restore()

def trophy(c, x, y, s):
    c.move_to(x - .4 * s, y - s); c.line_to(x + .4 * s, y - s); c.line_to(x + .15 * s, y - .35 * s); c.line_to(x - .15 * s, y - .35 * s); c.close_path(); shaded(c, (230, 186, 60), x - .4 * s, x + .4 * s)
    c.rectangle(x - .07 * s, y - .35 * s, .14 * s, .25 * s); shaded(c, (230, 186, 60), x - .1 * s, x + .1 * s)
    c.rectangle(x - .3 * s, y - .12 * s, .6 * s, .12 * s); shaded(c, (60, 40, 30), x - .3 * s, x + .3 * s)

def pizza_stack(c, x, y, n, s=220):
    for k in range(n):
        c.rectangle(x - s / 2 + (k % 2) * 8, y - (k + 1) * s * 0.14, s, s * 0.13); shaded(c, (210, 180, 130), x - s / 2, x + s / 2)
        c.set_source_rgb(*col((190, 40, 34))); c.rectangle(x - s * 0.15 + (k % 2) * 8, y - (k + 1) * s * 0.14 + s * 0.04, s * 0.3, s * 0.05); c.fill()

# ---- scenes ----
def s01_bg(c):
    sky(c, H, (8, 10, 16), (28, 30, 38))
    c.rectangle(0, 300, W, 1350); shaded(c, (110, 60, 48), 0, W, 0.7, edge=False)
    c.set_source_rgba(0, 0, 0, .25); c.set_line_width(3)
    for y in range(300, 1650, 44):
        c.move_to(0, y); c.line_to(W, y); c.stroke()
    c.rectangle(80, 340, 920, 150); c.set_source_rgb(*col((20, 20, 24))); c.fill()
    text_center(c, "SOCIAL CLUB", 540, 455, 110, (255, 120, 150))
    c.rectangle(640, 1000, 300, 650); c.set_source_rgb(*col((250, 210, 140))); c.fill()
    c.rectangle(0, 1650, W, 270); shaded(c, (70, 70, 72), 0, W, 0.8, edge=False)
    board(c, 70, 620, 520, 640, [("PORT SOLACE", 80, 44, (120, 34, 30)), ("RULE #4", 220, 110, (25, 25, 28)),
                                ("NEVER BEAT", 340, 72, (25, 25, 28)), ("MAGGIE", 450, 96, (196, 38, 34)), ("AT BINGO", 560, 76, (25, 25, 28))], post=False)
def s01_post(f, t, T, st):
    f = cv2.add(f, glow_layer((540, 420), 520, 0.35 * (0.85 + 0.15 * math.sin(t * 17)), tint=(150, 110, 255)))
    return cv2.add(f, glow_layer((790, 1300), 380, 0.3, tint=WARM))

def maggie_table(c, t, T, st, eyes="open", mouth="smile", brows="raised", glasses=True, foot=2050, h=1500, x=540):
    figure(c, x, foot, h, **MAG, eyes=eyes, mouth=mouth, brows=brows, glasses=glasses, armL=20, armR=20)
    table(c, 1450)
    for k in range(6): bcard(c, 260 + (k % 3) * 280, 1560 + (k // 3) * 170, 250, dabs=range(0, 27, 2), seed=k, ang=(k - 2.5) * 0.05)
    for k, x_ in enumerate((140, 940)): trophy(c, x_, 1460, 200)

def s02_bg(c):
    hall(c, banner=False)
    c.rectangle(110, 160, 860, 200); c.set_source_rgb(*col((236, 200, 70))); c.fill()
    text_center(c, "CHAMPION SINCE 1974", 540, 300, 96, (120, 30, 30))

def s03_bg(c):
    hall(c)
    rng = np.random.default_rng(4)
    for row, (y, h, n) in enumerate([(1180, 380, 6), (1400, 520, 5)]):
        for k in range(n):
            x = (k + 0.5) * W / n
            if row == 1 and k == 2: continue
            figure(c, x, y + h * 0.55, h, coat=tuple(int(v) for v in rng.integers(50, 170, 3)), hood=False, hair=tuple([int(rng.integers(30, 210))] * 3),
                   bun=rng.random() < .3, glasses=rng.random() < .4, eyes="closed" if rng.random() < .5 else "open", mouth="frown")
        table(c, y + h * 0.3, depth=30) if row == 0 else None
    figure(c, 540, 2050, 900, **MAG, eyes="open", mouth="smile", brows="raised", glasses=True)
    table(c, 1700)
    trophy(c, 760, 1710, 150)
def s03_post(f, t, T, st): return cv2.add(lamps_glow(f, 0.3), glow_layer((540, 1500), 420, 0.35, tint=WARM))

def s04_bg(c):
    hall(c)
    c.rectangle(560, 520, 420, 800); c.set_source_rgb(*col((250, 220, 160))); c.fill()
    c.rectangle(540, 500, 460, 820); c.set_source_rgba(0, 0, 0, .5); c.set_line_width(14); c.stroke()
def s04_dyn(c, t, T, st):
    figure(c, 770, 1330, 760, **DEV, eyes="open", mouth="smile", armR=40 + 30 * abs(math.sin(t * 4)))

def s05_bg(c):
    hall(c, banner=False)
    c.rectangle(0, 1300, W, 620); shaded(c, (60, 40, 36), 0, W, edge=False)
    c.arc(810, 1050, 230, 0, 2 * math.pi); c.set_source_rgba(0.85, 0.9, 0.95, 0.35); c.fill_preserve(); c.set_source_rgb(.3, .3, .32); c.set_line_width(8); c.stroke()
    rng = np.random.default_rng(2)
    for k in range(16):
        a, r = rng.uniform(0, 2 * math.pi), rng.uniform(0, 180)
        c.arc(810 + r * math.cos(a), 1100 + r * 0.6 * math.sin(a), 30, 0, 2 * math.pi); c.set_source_rgb(*col([(230, 60, 60), (60, 120, 230), (240, 200, 60)][k % 3])); c.fill()
    c.rectangle(760, 1280, 100, 120); shaded(c, (40, 40, 44), 760, 860)
def s05_dyn(c, t, T, st):
    figure(c, 330, 2000, 1500, coat=(30, 30, 36), pants=(30, 30, 36), hood=False, hair=(90, 60, 40), eyes="open", mouth="shout" if t < T * 0.7 else "smile", armR=58)
    u = 1500 / 2.85; ty = 2000 - 2.16 * u
    c.move_to(330, ty + 0.05 * u); c.line_to(330 - 0.16 * u, ty - 0.03 * u); c.line_to(330 - 0.16 * u, ty + 0.13 * u); c.close_path()
    c.move_to(330, ty + 0.05 * u); c.line_to(330 + 0.16 * u, ty - 0.03 * u); c.line_to(330 + 0.16 * u, ty + 0.13 * u); c.close_path()
    c.set_source_rgb(*col((196, 38, 34))); c.fill()
    bx, by = 650, 1340
    c.arc(bx, by, 110, 0, 2 * math.pi); shaded(c, (240, 200, 60), bx - 110, bx + 110)
    c.arc(bx, by, 70, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
    text_center(c, "22", bx, by + 34, 96, (20, 20, 24))
    if t > 0.2: bubble(c, 540, 330, "TWO LITTLE DUCKS...", 76, tail=(-1, 1))

def s06_dyn(c, t, T, st):
    figure(c, 540, 2000, 1450, **DEV, eyes="happy" if t < T * 0.4 else "wide", mouth="shout", armL=150 + 12 * math.sin(t * 9), armR=150 + 12 * math.sin(t * 9 + 1))
    table(c, 1500)
    bcard(c, 540, 1680, 600, dabs=range(27), seed=9)
    if t > VO["06"] * 0.55: bubble(c, 540, 300, "BINGO!", 150, tail=(1, 1))

def s07_bg(c):
    hall(c)
    rng = np.random.default_rng(7)
    for row, (y, h, n) in enumerate([(1150, 380, 6), (1400, 560, 4)]):
        for k in range(n):
            figure(c, (k + 0.5) * W / n, y + h * 0.55, h, coat=tuple(int(v) for v in rng.integers(50, 170, 3)), hood=False,
                   hair=tuple([int(rng.integers(30, 210))] * 3), bun=rng.random() < .3, glasses=rng.random() < .4, eyes="wide", mouth="o")
        table(c, y + h * 0.3, depth=30)
def s07_bright(t, T):
    k = int(t * 14)
    return 0.45 if (T * 0.3 < t < T * 0.65 and k % 3 == 0) or (T * 0.42 < t < T * 0.47) else 1.0

def s08_dyn(c, t, T, st):
    rise = ease(t / (T * 0.45))
    g = t < VO["08"] * 0.55
    figure(c, 540, 2300 - 320 * rise, 1700, **MAG, eyes="narrow" if not g else "open", mouth="line", brows="angry", glasses=g,
           armR=(30 + 120 * ease((t - VO["08"] * 0.4) / 0.5)) if t < VO["08"] * 0.6 else 10)
    table(c, 1600)

def s09_dyn(c, t, T, st):
    figure(c, 540, 3900, 3400, **MAG, eyes="narrow", mouth="line", brows="angry", glasses=False)
    if t > 0.15: bubble(c, 540, 1600, "BEST OF THREE.", 110, tail=(1, -1))

def s10_bg(c):
    vgrad(c, 0, H, (10, 10, 14), (4, 4, 6))
    text_center(c, "11 DAYS LATER", 540, 1000, 140, (235, 235, 230))

def s11_bg(c):
    hall(c, banner=False)
    c.rectangle(90, 150, 360, 280); c.set_source_rgb(*col((250, 250, 245))); c.fill()
    text_center(c, "DAY", 270, 250, 70, (60, 60, 60)); text_center(c, "11", 270, 390, 130, (196, 38, 34))
    c.new_path(); c.arc(800, 300, 140, 0, 2 * math.pi); c.set_source_rgb(*col((240, 240, 236))); c.fill_preserve(); c.set_source_rgb(.1, .1, .1); c.set_line_width(10); c.stroke()
    c.set_line_width(12); c.move_to(800, 300); c.line_to(800, 200); c.stroke(); c.move_to(800, 300); c.line_to(870, 330); c.stroke()
    rng = np.random.default_rng(11)
    for k in range(4):
        figure(c, 130 + k * 273, 1380, 460, coat=tuple(int(v) for v in rng.integers(50, 170, 3)), hood=False, hair=tuple([int(rng.integers(30, 210))] * 3),
               eyes="closed", mouth="o", head_down=1)
    table(c, 1150, depth=30)
    pizza_stack(c, 160, 1160, 9); pizza_stack(c, 920, 1160, 12)
    figure(c, 290, 2000, 1100, **MAG, eyes="narrow", brows="angry", mouth="line", glasses=True)
    figure(c, 790, 2000, 1100, **DEV, eyes="narrow", brows="angry", mouth="line")
    table(c, 1640)
    pizza_stack(c, 540, 1650, 6, 260)
    bcard(c, 290, 1780, 380, dabs=range(0, 27, 2), seed=3); bcard(c, 790, 1780, 380, dabs=range(1, 27, 2), seed=4)

def s12_bg(c):
    hall(c, banner=False)
    c.rectangle(90, 140, 900, 360); c.set_source_rgb(*col((20, 20, 24))); c.fill()
    text_center(c, "SCORE", 540, 230, 70, (200, 200, 200))
    text_center(c, "DEV 47", 300, 420, 120, (250, 170, 60)); text_center(c, "MAGGIE 46", 760, 420, 110, (200, 150, 230))
def s12_dyn(c, t, T, st):
    figure(c, 290, 2050, 1250, **MAG, eyes="narrow", brows="angry", mouth="line", glasses=True)
    figure(c, 790, 2050, 1250, **DEV, eyes="wide", brows="worried", mouth="tight")
    u = 1250 / 2.85; hy = 2050 - 2.85 * u
    drop_y = hy + 0.15 * u + (t * 80) % (0.5 * u)
    c.save(); c.translate(790 + 0.36 * u, drop_y); c.move_to(0, -26); c.curve_to(18, 0, 18, 22, 0, 22); c.curve_to(-18, 22, -18, 0, 0, -26)
    c.set_source_rgb(*col((150, 210, 250))); c.fill(); c.restore()
    table(c, 1700)

S = {
 "r4_01": lambda: scene(s01_bg, None, z=(1.0, 1.06, 330, 900), rain=1.0, fog=0.2, post=s01_post),
 "r4_02": lambda: scene(s02_bg, maggie_table, z=(1.0, 1.1, 540, 900), rain=0, fog=0, post=lambda f, t, T, st: lamps_glow(f, 0.35)),
 "r4_03": lambda: scene(s03_bg, None, z=(1.0, 1.06, 540, 1300), rain=0, fog=0, post=s03_post),
 "r4_04": lambda: scene(s04_bg, s04_dyn, z=(1.0, 1.08, 770, 900), rain=0, fog=0, post=lambda f, t, T, st: cv2.add(lamps_glow(f, .3), glow_layer((770, 900), 450, .3, WARM))),
 "r4_05": lambda: scene(s05_bg, s05_dyn, z=(1.0, 1.05, 540, 1000), rain=0, fog=0, post=lambda f, t, T, st: lamps_glow(f, .3)),
 "r4_06": lambda: scene(lambda c: hall(c), s06_dyn, z=(1.0, 1.06, 540, 900), rain=0, fog=0, post=lambda f, t, T, st: lamps_glow(f, .35)),
 "r4_07": lambda: scene(s07_bg, None, z=(1.0, 1.04, 540, 1100), rain=0, fog=0, post=lambda f, t, T, st: lamps_glow(f, .3), bright=s07_bright),
 "r4_08": lambda: scene(lambda c: hall(c, banner=False), s08_dyn, z=(1.0, 1.12, 540, 700), rain=0, fog=0, bright=lambda t, T: 1 - 0.3 * ease(t / T)),
 "r4_09": lambda: scene(lambda c: hall(c, banner=False), s09_dyn, z=(1.0, 1.05, 540, 900), rain=0, fog=0, bright=lambda t, T: 0.75),
 "r4_10": lambda: scene(s10_bg, None, z=(1.0, 1.04, 540, 960), rain=0, fog=0, bright=lambda t, T: min(1, t / 0.3)),
 "r4_11": lambda: scene(s11_bg, None, z=(1.0, 1.07, 540, 1300), rain=0, fog=0, post=lambda f, t, T, st: lamps_glow(f, .25)),
 "r4_12": lambda: scene(s12_bg, s12_dyn, z=(1.0, 1.1, 540, 700), rain=0, fog=0, post=lambda f, t, T, st: lamps_glow(f, .25)),
 "r4_13": lambda: endcard("RULE #4", ["NEVER BEAT MAGGIE", "AT BINGO"]),
}
SOUND = {"rain_default": 0.0, "waves_default": 0.0, "drone": 0.3, "rain": {"r4_01": 1.0, "r4_13": 0.5}, "waves": {},
         "hits": [("r4_02", 0.2, 784, 0.2, 2, "bell"), ("r4_05", DUR["r4_05"] * 0.7, 300, 0.25, 2, "boing"),
                  ("r4_06", VO["06"] * 0.55, 880, 0.3, 1.5, "bell"), ("r4_06", VO["06"] * 0.55 + .12, 1175, 0.3, 1.5, "bell"),
                  ("r4_07", 0.1, 45, 0.5, 2.5, "thud"), ("r4_09", 0.15, 40, 0.7, 2, "thud"), ("r4_12", 0.3, 300, 0.2, 2, "boing"),
                  ("r4_13", 0.0, 40, 0.4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, name="sheet_r4")
    else: render_episode("r4", S, DUR, "Port Solace - Rule 4 - Bingo.mp4", SOUND)
