import sys, json; sys.path.insert(0, "/home/claude/ep")
from kit import *

VO = {k[3:]: v for k, v in json.load(open(f"{EP}/vo3_durations.json")).items() if k.startswith("r6_")}
PAD = {"13": 1.8, "06": 0.7, "07": 1.0, "09": 0.8, "10": 0.9, "12": 1.0}
DUR = {f"r6_{k}": VO[k] + PAD.get(k, 0.5) for k in sorted(VO)}

RON = dict(coat=(112, 92, 62), pants=(60, 56, 50), hood=False, hair=(220, 220, 222), cap=(80, 74, 66))
STEVE = dict(coat=(120, 126, 134), pants=(50, 56, 80), hood=False, hair=(96, 64, 40))
WARM = (120, 205, 255)
WIN = (110, 470, 430, 560)

def beard(c, x, foot, h):
    u = h / 2.85; headT = foot - 2.85 * u
    c.move_to(x - 0.3 * u, headT + 0.42 * u); c.line_to(x + 0.3 * u, headT + 0.42 * u); c.line_to(x + 0.24 * u, headT + 0.78 * u); c.line_to(x, headT + 0.9 * u); c.line_to(x - 0.24 * u, headT + 0.78 * u); c.close_path()
    shaded(c, (228, 228, 230), x - .3 * u, x + .3 * u)
    c.set_source_rgb(.1, .1, .1); c.set_line_width(0.025 * u); c.move_to(x - 0.06 * u, headT + 0.5 * u); c.line_to(x + 0.06 * u, headT + 0.5 * u); c.stroke()

def ron(c, x, foot, h, eyes="narrow", **kw):
    figure(c, x, foot, h, **RON, eyes=eyes, mouth="line", **kw); beard(c, x, foot, h)

def pub(c):
    vgrad(c, 0, 1100, (46, 66, 52), (36, 52, 42))
    c.rectangle(0, 1100, W, 820); shaded(c, (86, 56, 36), 0, W, 0.85, edge=False)
    c.set_source_rgba(0, 0, 0, .3); c.set_line_width(4)
    for x in range(0, W, 150): c.move_to(x, 1100); c.line_to(x, H); c.stroke()
    c.rectangle(0, 1090, W, 24); shaded(c, (110, 74, 46), 0, W)
    x, y, w, h = WIN
    c.rectangle(x - 20, y - 20, w + 40, h + 40); shaded(c, (70, 46, 30), x - 20, x + w + 20)
    vgrad(c, y, y + h, (16, 22, 34), (26, 34, 48), x, x + w)
    c.set_source_rgb(*col((70, 46, 30))); c.set_line_width(14); c.move_to(x + w / 2, y); c.line_to(x + w / 2, y + h); c.stroke(); c.move_to(x, y + h / 2); c.line_to(x + w, y + h / 2); c.stroke()
    c.rectangle(600, 180, 400, 130); c.set_source_rgb(*col((24, 30, 26))); c.fill()
    text_center(c, "THE ANCHOR", 800, 280, 86, (226, 190, 90))
    c.new_path(); c.arc(820, 620, 120, 0, 2 * math.pi); c.set_source_rgb(*col((30, 30, 30))); c.fill()
    for r_, cc in ((100, (230, 220, 190)), (75, (30, 120, 60)), (50, (230, 220, 190)), (25, (200, 40, 40))):
        c.arc(820, 620, r_, 0, 2 * math.pi); c.set_source_rgb(*col(cc)); c.fill()
    for x_ in (200, 540, 880):
        c.set_source_rgb(.1, .1, .1); c.set_line_width(4); c.move_to(x_, 0); c.line_to(x_, 50); c.stroke()
        c.arc(x_, 70, 30, math.pi, 2 * math.pi); c.close_path(); c.set_source_rgb(*col((240, 220, 160))); c.fill()

def window_rain(c, t):
    x, y, w, h = WIN; c.save(); c.rectangle(x, y, w, h); c.clip()
    c.set_source_rgba(0.7, 0.76, 0.88, 0.4); c.set_line_width(2.5)
    for i in range(80):
        yy_ = (RAIN["y"][i] + t * FPS * RAIN["sp"][i]) % h + y; xx_ = x + (RAIN["x"][i] * 3.1) % w
        c.move_to(xx_, yy_); c.line_to(xx_ + 6, yy_ + RAIN["len"][i] * 0.8)
    c.stroke(); c.restore()

def wr(fn): return lambda c, t, T, st: (window_rain(c, t), fn(c, t, T, st))

def pub_post(f, t, T, st, rain=False):
    for x_ in (200, 540, 880): f = cv2.add(f, glow_layer((x_, 80), 300, 0.32, tint=WARM))
    if rain:
        x, y, w, h = WIN; f = add_rain_region(f, t, x, x + w, y, y + h, 0.8)
    return f

def chair_back(c, x, y, w):
    rrect(c, x - w / 2, y - w * 1.05, w, w * 1.2, w * 0.12); shaded(c, (40, 90, 66), x - w / 2, x + w / 2)
    c.set_source_rgba(0, 0, 0, .25)
    for k in range(3):
        for j in range(3): c.arc(x - w * 0.25 + k * w * 0.25, y - w * 0.85 + j * w * 0.25, w * 0.02, 0, 2 * math.pi); c.fill()
def chair_front(c, x, y, w):
    rrect(c, x - w / 2 - w * 0.08, y - w * 0.12, w * 1.16, w * 0.5, w * 0.08); shaded(c, (36, 82, 60), x - w / 2, x + w / 2)
    for sg in (-1, 1):
        rrect(c, x + sg * w * 0.52 - w * 0.13, y - w * 0.45, w * 0.26, w * 0.6, w * 0.1); shaded(c, (44, 98, 72), x + sg * w * .52 - w * .13, x + sg * w * .52 + w * .13)
    for sg in (-1, 1): c.rectangle(x + sg * w * 0.45 - 10, y + w * 0.38, 20, w * 0.18); c.set_source_rgb(*col((50, 34, 22))); c.fill()

def sit(c, who, x, seat_y, h, lift=0.0, **kw):
    u = h / 2.85; foot = seat_y + 1.0 * u + 0.16 * u - lift
    (ron if who == "ron" else lambda c_, x_, f_, h_, **k: figure(c_, x_, f_, h_, **STEVE, **k))(c, x, foot, h, **kw)

def table_small(c, x, y, w, pint=True, paper=False):
    c.save(); c.translate(x, y); c.scale(1, 0.32); c.arc(0, 0, w / 2, 0, 2 * math.pi); c.restore(); shaded(c, (110, 74, 46), x - w / 2, x + w / 2)
    c.rectangle(x - 14, y, 28, H - y); c.set_source_rgb(*col((50, 34, 22))); c.fill()
    if pint:
        c.rectangle(x - w * 0.25, y - 170, 80, 160); c.set_source_rgba(0.55, 0.32, 0.12, 0.9); c.fill()
        c.rectangle(x - w * 0.25, y - 190, 80, 30); c.set_source_rgb(*col((240, 236, 220))); c.fill()
    if paper:
        c.save(); c.translate(x + w * 0.15, y - 10); c.rotate(-0.1); c.rectangle(-60, -20, 150, 30); c.set_source_rgb(*col((230, 226, 214))); c.fill(); c.restore()

# ---- scenes ----
def s01_bg(c):
    sky(c, H, (8, 10, 16), (24, 28, 36))
    c.rectangle(0, 250, W, 1400); shaded(c, (36, 52, 44), 0, W, 0.8, edge=False)
    c.rectangle(560, 700, 420, 500); c.set_source_rgb(*col((250, 210, 140))); c.fill()
    c.set_source_rgb(*col((36, 52, 44))); c.set_line_width(16); c.move_to(770, 700); c.line_to(770, 1200); c.stroke(); c.move_to(560, 950); c.line_to(980, 950); c.stroke()
    c.rectangle(600, 300, 400, 150); c.set_source_rgb(*col((20, 24, 22))); c.fill(); text_center(c, "THE ANCHOR", 800, 410, 90, (226, 190, 90))
    c.rectangle(0, 1650, W, 270); shaded(c, (70, 70, 72), 0, W, 0.8, edge=False)
    # chalkboard A-frame
    c.move_to(100, 1820); c.line_to(170, 640); c.line_to(560, 640); c.line_to(630, 1820); c.close_path(); shaded(c, (90, 62, 40), 100, 630)
    c.move_to(140, 1720); c.line_to(190, 700); c.line_to(540, 700); c.line_to(590, 1720); c.close_path(); c.set_source_rgb(*col((30, 40, 34))); c.fill()
    for (tx, yy_, sz, cc) in [("THE ANCHOR", 800, 46, (226, 190, 90)), ("RULE #6", 960, 110, (240, 240, 236)), ("NEVER SIT", 1110, 80, (240, 240, 236)),
                              ("IN RON'S", 1230, 80, (240, 240, 236)), ("CHAIR", 1390, 130, (240, 120, 110))]:
        text_center(c, tx, 365, yy_, sz, cc)
def s01_post(f, t, T, st): return cv2.add(f, glow_layer((770, 950), 420, 0.35, tint=WARM))

def s03_bg(c):
    pub(c); chair_back(c, 330, 1450, 420)
def s03_dyn(c, t, T, st):
    sit(c, "ron", 330, 1400, 900)
    chair_front(c, 330, 1450, 420)
    table_small(c, 700, 1450, 300, pint=True, paper=True)

def s04_dyn(c, t, T, st):
    ron(c, 540, 4000, 3300)
    c.rectangle(560, 1500, 300, 420); c.set_source_rgba(0.55, 0.32, 0.12, 0.92); c.fill()
    c.rectangle(560, 1440, 300, 80); c.set_source_rgb(*col((240, 236, 220))); c.fill()

def s05_bg(c):
    pub(c); chair_back(c, 330, 1450, 420); chair_front(c, 330, 1450, 420)
    c.rectangle(700, 900, 330, 900); c.set_source_rgb(*col((16, 20, 30))); c.fill()
    c.rectangle(680, 880, 370, 920); c.set_source_rgba(0, 0, 0, .6); c.set_line_width(16); c.stroke()
def s05_dyn(c, t, T, st):
    p = ease((t - T * 0.1) / (T * 0.6))
    figure(c, 865 - 120 * p, 1800, 860, **STEVE, eyes="open", mouth="smile" if t > T * 0.6 else "line", step=math.sin(t * 7) * (p < 1), armL=10)
def s05_post(f, t, T, st):
    f = pub_post(f, t, T, st); return add_rain_region(f, t, 700, 1030, 900, 1800, 0.7)

def s06_bg(c):
    pub(c)
    c.rectangle(0, 1300, W, 620); shaded(c, (100, 66, 40), 0, W)
def s06_dyn(c, t, T, st):
    turned = t > T * 0.2
    rng = np.random.default_rng(3)
    for k in range(4):
        cc = tuple(int(v) for v in rng.integers(50, 180, 3)); hr = tuple([int(rng.integers(30, 210))] * 3)
        figure(c, 140 + k * 265, 1620, 820, coat=cc, hood=False, hair=hr, view="front" if turned else "back", eyes="wide", mouth="o", glasses=k == 2)
    c.rectangle(0, 1450, W, 470); shaded(c, (110, 74, 46), 0, W)
    dy = min(1, max(0, (t - T * 0.55) / 0.4)) ** 2 * 800
    c.save(); c.translate(820, 640 + dy); c.rotate(0.6 + dy / 300); c.rectangle(-4, -40, 8, 80); c.set_source_rgb(.8, .8, .8); c.fill()
    c.move_to(-14, 40); c.line_to(14, 40); c.line_to(0, 70); c.close_path(); c.set_source_rgb(*col((200, 40, 40))); c.fill(); c.restore()

def s07_dyn(c, t, T, st):
    p = ease(t / (T * 0.5))
    if p < 1:
        figure(c, 600 - 270 * p, 1800 - 220 * p, 860, **STEVE, eyes="open", mouth="smile")
    else:
        sit(c, "steve", 330, 1400, 860, eyes="happy", mouth="smile")
    chair_front(c, 330, 1450, 420)

def s08_bg(c):
    pub(c)
    c.rectangle(300, 500, 480, 1300); c.set_source_rgb(*col((14, 18, 28))); c.fill()
    c.rectangle(280, 480, 520, 1340); c.set_source_rgba(0, 0, 0, .6); c.set_line_width(18); c.stroke()
    c.new_path(); c.arc(900, 400, 110, 0, 2 * math.pi); c.set_source_rgb(*col((240, 240, 236))); c.fill_preserve(); c.set_source_rgb(.1, .1, .1); c.set_line_width(8); c.stroke()
    c.set_line_width(10); c.move_to(900, 400); c.line_to(900, 310); c.stroke(); c.move_to(900, 400); c.line_to(840, 400); c.stroke()
def s08_dyn(c, t, T, st):
    if t > VO["08"] * 0.55:
        ron(c, 540, 1800 - 4 * abs(math.sin(t * 5)), 1000, eyes="narrow", silhouette=False)
def s08_post(f, t, T, st):
    f = add_rain_region(f, t, 300, 780, 500, 1800, 1.0)
    if t > VO["08"] * 0.55: f = cv2.add(f, glow_layer((540, 1100), 500, 0.18, tint=(255, 220, 200)))
    return f

def s09_bg(c): pub(c); chair_back(c, 300, 1450, 420)
def s09_dyn(c, t, T, st):
    sit(c, "steve", 300, 1400, 860, eyes="wide", mouth="tight", brows="worried")
    chair_front(c, 300, 1450, 420)
    look = "narrow"
    ron(c, 780, 1820, 1000, eyes=look, brows="angry")

def s10_dyn(c, t, T, st):
    p = ease((t - VO["10"] * 0.45) / 0.9)
    sit(c, "steve", 300, 1400, 860, eyes="wide" if p > 0.3 else "wide", mouth="o" if p > 0.5 else "tight", brows="worried")
    if p < 1:
        ron(c, 780 - 300 * p, 1820 - 320 * p, 1000 - 200 * p, eyes="narrow")
    else:
        sit(c, "ron", 480, 1400, 800, lift=200, eyes="narrow")
    chair_front(c, 300, 1450, 420)

def s11_dyn(c, t, T, st):
    sit(c, "steve", 420, 1400, 900, eyes="happy", mouth="smile")
    sit(c, "ron", 610, 1400, 820, lift=220, eyes="happy", armR=60, armL=5)
    c.save(); c.translate(560, 1290); c.rectangle(-260, -10, 520, 280); c.set_source_rgb(*col((236, 232, 220))); c.fill()
    c.set_source_rgba(0, 0, 0, .5); c.set_line_width(3)
    for k in range(6):
        c.move_to(-230 + k * 90, 20); c.line_to(-230 + k * 90, 240); c.stroke(); c.move_to(-240, 20 + k * 44); c.line_to(240, 20 + k * 44); c.stroke()
    c.restore()
    chair_front(c, 420, 1450, 440)
def s11_bg(c): pub(c); chair_back(c, 420, 1450, 440)

def s12_dyn(c, t, T, st):
    sit(c, "steve", 400, 1700, 1900, eyes="wide", mouth="tight", brows="worried")
    sit(c, "ron", 820, 1700, 1750, lift=430, eyes="closed", brows=None)
def s12_bg(c): pub(c)

S = {
 "r6_01": lambda: scene(s01_bg, None, z=(1.0, 1.05, 365, 1100), rain=1.0, fog=0.2, post=s01_post),
 "r6_02": lambda: scene(s01_bg, None, z=(1.35, 1.55, 365, 1100), rain=1.0, fog=0.1, post=s01_post),
 "r6_03": lambda: scene(s03_bg, wr(s03_dyn), z=(1.0, 1.07, 400, 1100), rain=0, fog=0, post=pub_post),
 "r6_04": lambda: scene(pub, wr(s04_dyn), z=(1.0, 1.06, 540, 900), rain=0, fog=0, post=pub_post),
 "r6_05": lambda: scene(s05_bg, wr(s05_dyn), z=(1.0, 1.04, 600, 1100), rain=0, fog=0, post=s05_post),
 "r6_06": lambda: scene(s06_bg, wr(s06_dyn), z=(1.0, 1.05, 540, 1100), rain=0, fog=0, post=lambda f, t, T, st: pub_post(f, t, T, st)),
 "r6_07": lambda: scene(s03_bg, wr(s07_dyn), z=(1.0, 1.08, 400, 1100), rain=0, fog=0, post=pub_post),
 "r6_08": lambda: scene(s08_bg, s08_dyn, z=(1.0, 1.06, 540, 1100), rain=0, fog=0, post=s08_post, bright=lambda t, T: 0.85),
 "r6_09": lambda: scene(s09_bg, wr(s09_dyn), z=(1.0, 1.06, 540, 1100), rain=0, fog=0, post=pub_post),
 "r6_10": lambda: scene(s09_bg, wr(s10_dyn), z=(1.0, 1.1, 320, 1050), rain=0, fog=0, post=pub_post),
 "r6_11": lambda: scene(s11_bg, wr(s11_dyn), z=(1.0, 1.05, 420, 1100), rain=0, fog=0, post=pub_post),
 "r6_12": lambda: scene(s12_bg, wr(s12_dyn), z=(1.0, 1.08, 400, 700), rain=0, fog=0, post=pub_post),
 "r6_13": lambda: endcard("RULE #6", ["NEVER SIT", "IN RON'S CHAIR"]),
}
SOUND = {"rain_default": 0.25, "waves_default": 0.0, "drone": 0.25, "rain": {"r6_01": 1.0, "r6_02": 1.0, "r6_05": 0.6, "r6_08": 0.8, "r6_13": 0.5}, "waves": {},
         "hits": [("r6_06", DUR["r6_06"] * 0.2, 45, 0.4, 3, "thud"), ("r6_06", DUR["r6_06"] * 0.55 + 0.4, 900, 0.2, 6, "bell"),
                  ("r6_08", 0.2, 523, 0.25, 0.8, "bell"), ("r6_08", VO["08"] * 0.55, 40, 0.5, 2.5, "thud"),
                  ("r6_10", VO["10"] * 0.45 + 0.9, 200, 0.35, 2, "boing"), ("r6_13", 0.0, 40, 0.4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, name="sheet_r6")
    else: render_episode("r6", S, DUR, "Port Solace - Rule 6 - Rons Chair.mp4", SOUND)
