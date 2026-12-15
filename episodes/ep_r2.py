import sys, json; sys.path.insert(0, "/home/claude/ep")
from kit import *

VO = {k[3:]: v for k, v in json.load(open(f"{EP}/vo2_durations.json")).items() if k.startswith("r2_")}
PAD = {"13": 1.8, "12": 0.9, "11": 0.7, "06": 0.7, "04": 0.7}
DUR = {f"r2_{k}": VO[k] + PAD.get(k, 0.5) for k in sorted(VO)}

GARY = dict(coat=(62, 158, 92), pants=(172, 150, 112), hood=False)

def hand_pos(cx, foot, h, ang, side=1):
    u = h / 2.85; torTop = foot - 1.0 * u - 0.16 * u - 1.0 * u
    px, py = cx + side * 0.42 * u, torTop + 0.12 * u
    a = math.radians(ang)
    return px + side * 0.92 * u * math.sin(a), py + 0.92 * u * math.cos(a)

def chips_cone(c, x, y, s):
    c.move_to(x - 0.5 * s, y - 0.6 * s); c.line_to(x + 0.5 * s, y - 0.6 * s); c.line_to(x, y + 0.5 * s); c.close_path()
    shaded(c, (238, 234, 222), x - .5 * s, x + .5 * s)
    for k in range(7):
        xx_ = x - 0.38 * s + k * 0.12 * s
        c.save(); c.translate(xx_, y - 0.6 * s); c.rotate((k - 3) * 0.12)
        c.rectangle(-0.045 * s, -0.4 * s, 0.09 * s, 0.42 * s); shaded(c, (232, 190, 90), -0.05 * s, 0.05 * s, 1, edge=False); c.restore()

def harbour_day(c, wall_y=1500):
    sky(c, 1150, (96, 108, 120), (150, 156, 160))
    sea(c, 1150, wall_y, (92, 106, 118), (56, 66, 76), glint=0.12)
    town(c, -20, 520, 1150, sc=0.6, dim=1.0, windows=0.15)
    lh = lighthouse(c, 900, 1140, 300, dim=0.95); lamp_window(c, lh, False)
    wall(c, wall_y, H, c=(84, 84, 86))

def s01_bg(c):
    harbour_day(c)
    board(c, 190, 600, 700, 560, [("PORT SOLACE", 80, 54, (120, 34, 30)), ("RULE #2", 210, 120, (25, 25, 28)),
                                 ("NEVER FEED THE SEAGULL", 340, 70, (25, 25, 28)), ("IN THE HAT", 470, 110, (25, 25, 28))])
def s01_dyn(c, t, T, st):
    gull(c, 640, 602, 1.7, facing=-1, head_tilt=0.08 * math.sin(t * 2.2))

def s03_bg(c):
    harbour_day(c)
    rrect(c, 380, 1360, 320, 700, 60); shaded(c, (40, 42, 46), 380, 700)
    c.rectangle(350, 1360, 380, 60); shaded(c, (50, 52, 56), 350, 730)
def s03_dyn(c, t, T, st):
    gull(c, 540, 1362, 4.4, facing=1, head_tilt=0.06 * math.sin(t * 1.7))

def s04_bg(c):
    sky(c, H, (120, 128, 136), (156, 160, 164))
def s04_dyn(c, t, T, st):
    e = "narrow" if t > T * 0.62 else "angry"
    gull(c, 230, 2000, 10, facing=1, eye=e)

def s05_bg(c): harbour_day(c)
def s05_dyn(c, t, T, st):
    figure(c, 450, 1760, 1050, **GARY, eyes="happy", mouth="smile", armR=36, hat=("bucket", (232, 200, 70)))
    hx, hy = hand_pos(450, 1760, 1050, 36); chips_cone(c, hx + 20, hy - 60, 150)
def s06_dyn(c, t, T, st):
    s05_dyn(c, t, T, st)
    fu = ease((t - T * 0.45) / (T * 0.3))
    gull(c, 860, 1762, 2.4, facing=-1, foot_up=fu, head_tilt=-0.15)

def s07_bg(c):
    sky(c, 400, (110, 118, 128), (140, 146, 150))
    cols = [(150, 92, 84), (90, 120, 140)]
    for k, x0 in enumerate((0, 540)):
        c.rectangle(x0, 250, 540, 1670); shaded(c, cols[k], x0, x0 + 540, 0.9, edge=False)
        c.move_to(x0 - 10, 250); c.line_to(x0 + 270, 60); c.line_to(x0 + 550, 250); c.close_path(); shaded(c, (60, 58, 62), x0, x0 + 540)
    wins = []
    for x0 in (0, 540):
        for r in range(3):
            for k in range(2):
                wins.append((x0 + 80 + k * 230, 420 + r * 470, 160, 260))
    for (x, y, w, h) in wins:
        c.rectangle(x - 14, y - 14, w + 28, h + 28); shaded(c, (230, 228, 220), x - 14, x + w + 14)
    return {"wins": wins}
def s07_dyn(c, t, T, st):
    rng = np.random.default_rng(3)
    for j, (x, y, w, h) in enumerate(st["wins"]):
        delay = rng.uniform(0.05, 0.55) * T; op = ease((t - delay) / 0.35) * rng.uniform(0.35, 0.6)
        c.rectangle(x, y, w, h); c.set_source_rgb(*col((28, 30, 36))); c.fill()
        c.save(); c.rectangle(x, y, w, h); c.clip()
        if op > 0.02:
            figure(c, x + w * (0.3 if j % 2 else 0.7), y + h + 520, 900, coat=[(120, 60, 120), (60, 90, 70), (140, 120, 60)][j % 3],
                   hood=False, hair=[(70, 50, 40), (200, 200, 200), (30, 30, 30)][j % 3], bun=(j % 3 == 1), eyes="narrow", brows="angry",
                   glasses=(j % 4 == 0))
        cw = w / 2 * (1 - op)
        c.rectangle(x, y, cw + w * 0.02, h); shaded(c, (210, 150, 160), x, x + cw + 1, 1, edge=False)
        c.rectangle(x + w - cw - w * 0.02, y, cw + w * 0.02, h); shaded(c, (210, 150, 160), x + w - cw, x + w, 1, edge=False)
        c.restore()
        c.set_source_rgb(*col((230, 228, 220))); c.set_line_width(8); c.move_to(x + w / 2, y); c.line_to(x + w / 2, y + h); c.stroke()

def s08_bg(c): harbour_day(c)
def s08_dyn(c, t, T, st):
    figure(c, 330, 2250, 1700, **GARY, eyes="happy", mouth="grin", armR=62, hat=("bucket", (232, 200, 70)))
    hx, hy = hand_pos(330, 2250, 1700, 62)
    c.save(); c.translate(hx + 30, hy - 10); c.rotate(-0.2); c.rectangle(0, -14, 120, 28); shaded(c, (236, 196, 96), 0, 120); c.restore()
    gull(c, 930, 1980, 3.0, facing=-1, head_tilt=-0.3)
    if t > 0.25: bubble(c, 560, 250, "AWW, GO ON THEN!", 74, tail=(-1, 1))

def s09_dyn(c, t, T, st):
    p = ease((t - T * 0.5) / (T * 0.5))
    nod = 0.25 * math.sin(min(1, max(0, (t - T * 0.2) / (T * 0.2))) * math.pi)
    gull(c, 540 + 500 * p, 1500 - 1400 * p, 3.6 * (1 - 0.6 * p), facing=1, chip=t < T * 0.3, head_tilt=nod,
         flap=(0.7 * abs(math.sin(t * 14)) if p > 0 else 0))

def s10_bg(c):
    sky(c, 700, (104, 114, 124), (146, 150, 154))
    c.rectangle(0, 1650, W, 270); shaded(c, (110, 110, 112), 0, W, edge=False)
    c.rectangle(60, 420, 960, 1230); shaded(c, (48, 92, 140), 60, 1020)
    c.rectangle(60, 420, 960, 200); c.set_source_rgb(*col((22, 30, 52))); c.fill()
    text_center(c, "SOLACE CHIPPY", 540, 565, 120, (246, 240, 220))
    c.rectangle(110, 720, 520, 520); c.set_source_rgb(*col((250, 214, 140))); c.fill()
    c.rectangle(690, 720, 260, 930); c.set_source_rgb(*col((30, 40, 52))); c.fill()
    text_center(c, "OPEN", 370, 820, 90, (200, 40, 34))
    for k in range(6):
        c.set_source_rgba(1, 1, 1, .5); c.rectangle(110 + k * 90, 1180, 40, 60); c.fill()
def s10_dyn(c, t, T, st):
    figure(c, 300, 1900, 700, **GARY, view="back", hat=("bucket", (232, 200, 70)))

def s11_bg(c):
    vgrad(c, 0, H, (200, 214, 222), (160, 172, 180))
    c.set_source_rgba(0, 0, 0, .12); c.set_line_width(3)
    for x in range(0, W, 90): c.move_to(x, 0); c.line_to(x, 1400); c.stroke()
    for y in range(0, 1400, 90): c.move_to(0, y); c.line_to(W, y); c.stroke()
    c.rectangle(80, 140, 920, 400); c.set_source_rgb(*col((26, 28, 32))); c.fill()
    for k, ln in enumerate(["COD & CHIPS ..... 4.50", "SAUSAGE ......... 2.10", "CURRY SAUCE ..... 1.20", "CHIPS FOR GULLS .. NO"]):
        text_center(c, ln, 540, 225 + k * 92, 64, (240, 236, 220) if k < 3 else (240, 90, 80))
    c.rectangle(170, 600, 740, 150); c.set_source_rgb(*col((196, 38, 34))); c.fill()
    text_center(c, "UNDER NEW MANAGEMENT", 540, 705, 78, (255, 255, 255))
    c.rectangle(0, 1380, W, 540); shaded(c, (170, 176, 184), 0, W)
    c.rectangle(0, 1380, W, 30); shaded(c, (210, 214, 220), 0, W)
def s11_dyn(c, t, T, st):
    gull(c, 540, 1395, 4.6, facing=-1, apron=True, head_tilt=0.08 * math.sin(t * 2))

def s12_dyn(c, t, T, st):
    figure(c, 540, 1760, 1050, **GARY, eyes="narrow", brows="angry", hat=("captain", None), armR=6, armL=6)

S = {
 "r2_01": lambda: scene(s01_bg, s01_dyn, z=(1.0, 1.06, 540, 880), rain=0.35, fog=0.2),
 "r2_02": lambda: scene(s01_bg, s01_dyn, z=(1.45, 1.65, 540, 430), rain=0.35, fog=0.2),
 "r2_03": lambda: scene(s03_bg, s03_dyn, z=(1.0, 1.05, 540, 1000), rain=0.35, fog=0.2),
 "r2_04": lambda: scene(s04_bg, s04_dyn, z=(1.0, 1.12, 640, 1000), rain=0.3, fog=0.1),
 "r2_05": lambda: scene(s05_bg, s05_dyn, z=(1.0, 1.05, 540, 1100), rain=0.35, fog=0.2),
 "r2_06": lambda: scene(s05_bg, s06_dyn, z=(1.0, 1.07, 700, 1400), rain=0.35, fog=0.2),
 "r2_07": lambda: scene(s07_bg, s07_dyn, z=(1.0, 1.04, 540, 960), rain=0.4, fog=0.0),
 "r2_08": lambda: scene(s08_bg, s08_dyn, z=(1.0, 1.03, 540, 960), rain=0.35, fog=0.1),
 "r2_09": lambda: scene(harbour_day, s09_dyn, z=(1.0, 1.0, 540, 960), rain=0.35, fog=0.2),
 "r2_10": lambda: scene(s10_bg, s10_dyn, z=(1.0, 1.08, 540, 900), rain=0.3, fog=0.1),
 "r2_11": lambda: scene(s11_bg, s11_dyn, z=(1.0, 1.08, 540, 1000), rain=0.0, fog=0.0),
 "r2_12": lambda: scene(s05_bg, s12_dyn, z=(1.0, 1.45, 540, 900), rain=0.35, fog=0.2),
 "r2_13": lambda: endcard("RULE #2", ["NEVER FEED THE SEAGULL", "IN THE HAT"]),
}
SOUND = {"rain_default": 0.35, "waves_default": 0.8, "drone": 0.3, "rain": {"r2_11": 0.0, "r2_13": 0.6}, "waves": {"r2_11": 0.0, "r2_07": 0.3},
         "hits": [("r2_03", 0.2, 900, 0.25, 0, "gull"), ("r2_04", DUR["r2_04"] * 0.62, 220, 0.25, 3, "bell"),
                  ("r2_06", DUR["r2_06"] * 0.5, 180, 0.3, 2, "boing"), ("r2_09", DUR["r2_09"] * 0.5, 1000, 0.25, 0, "gull"),
                  ("r2_09", DUR["r2_09"] * 0.48, 0, 0.3, 0, "whoosh"), ("r2_11", 0.15, 660, 0.3, 2.5, "bell"),
                  ("r2_12", 0.2, 50, 0.5, 3, "thud"), ("r2_13", 0.0, 40, 0.4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, name="sheet_r2")
    else: render_episode("r2", S, DUR, "Port Solace - Rule 2 - The Captain.mp4", SOUND)
