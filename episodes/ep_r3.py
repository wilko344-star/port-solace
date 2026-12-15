import sys, json; sys.path.insert(0, "/home/claude/ep")
from kit import *

VO = {k[3:]: v for k, v in json.load(open(f"{EP}/vo2_durations.json")).items() if k.startswith("r3_")}
PAD = {"13": 1.8, "07": 0.8, "08": 0.7, "11": 0.7, "12": 0.8}
DUR = {f"r3_{k}": VO[k] + PAD.get(k, 0.5) for k in sorted(VO)}

DEREK = dict(coat=(40, 54, 96), pants=(34, 40, 66), hood=False, hat=("peak", (40, 54, 96)))
WARM = (120, 205, 255)

def street(c, sunny=False):
    if sunny: sky(c, 700, (110, 165, 215), (196, 214, 226))
    else: sky(c, 700, (70, 78, 88), (120, 126, 134))
    m = 1.15 if sunny else 0.8
    shops = [(0, (150, 70, 62), "POST OFFICE"), (370, (70, 110, 92), "BAKERY"), (720, (120, 96, 150), "NEWS")]
    for x0, cc, name in shops:
        c.rectangle(x0, 180, 360, 1320); shaded(c, cc, x0, x0 + 360, m)
        c.rectangle(x0 + 20, 560, 320, 90); c.set_source_rgb(*col((24, 26, 32))); c.fill()
        text_center(c, name, x0 + 180, 630, 64, (240, 234, 210))
        c.rectangle(x0 + 30, 700, 200, 360); c.set_source_rgb(*col((250, 220, 150) if not sunny else (180, 200, 210), 0.9)); c.fill()
        c.rectangle(x0 + 250, 700, 80, 800); c.set_source_rgb(*col((30, 30, 36))); c.fill()
        for r in range(2):
            for k in range(2):
                c.rectangle(x0 + 50 + k * 160, 250 + r * 150, 100, 110); c.set_source_rgb(*col((30, 34, 42))); c.fill()
        c.move_to(x0 - 10, 180); c.line_to(x0 + 180, 70); c.line_to(x0 + 370, 180); c.close_path(); shaded(c, (54, 50, 54), x0, x0 + 360, m)
    c.rectangle(0, 1500, W, 420); shaded(c, (110, 110, 112), 0, W, m, edge=False)
    c.set_source_rgba(0, 0, 0, .3); c.set_line_width(3)
    for x in range(0, W, 180): c.move_to(x, 1500); c.line_to(x - 60, H); c.stroke()
    if not sunny:
        c.rectangle(0, 1500, W, 420); c.set_source_rgba(0.6, 0.65, 0.75, 0.08); c.fill()

def locals_(c, sunny, faces="normal", umb=True):
    people = [(90, 1640, 560, (150, 120, 60)), (330, 1600, 500, (90, 60, 110)), (980, 1630, 540, (60, 100, 120))]
    for k, (x, f, h, cc) in enumerate(people):
        e, m = ("wide", "o") if faces == "shock" else (("wide", "tight") if faces == "tight" else ("open", "line"))
        figure(c, x, f, h, coat=cc, hood=not sunny, hair=[(60, 40, 30), (200, 200, 200), (30, 30, 30)][k], bun=k == 1, eyes=e, mouth=m, armR=20)
        if umb and not sunny: umbrella(c, x + 0.42 * h / 2.85 + 50, f - h * 1.05, h * 0.36, [(40, 40, 46), (170, 40, 40), (40, 80, 150)][k])

def sun_post(amount_fn):
    def post(f, t, T, st):
        a = amount_fn(t, T)
        if a > 0: f = cv2.add(f, beam_layer((640, -400), 100, length=3200, spread=11, inten=a * 0.45, glow=0, tint=WARM))
        return f
    return post

def cloud_rain(get):  # get(t,T) -> (x, y, s, amt)
    def fn(f, t, T, st):
        x, y, s, a = get(t, T)
        return add_rain_region(f, t, int(x - 0.45 * s), int(x + 0.45 * s), int(y + 0.2 * s), int(y + s * 3.6), a)
    return fn

def s01_bg(c):
    street(c)
    board(c, 90, 400, 900, 660, [("PORT SOLACE", 95, 64, (120, 34, 30)), ("RULE #3", 250, 150, (25, 25, 28)),
                                 ("NEVER SAY", 400, 100, (25, 25, 28)), ("“NICE WEATHER”", 560, 124, (25, 25, 28))])
    c.rectangle(250, 1080, 580, 190); shaded(c, (30, 34, 40), 250, 830)
    text_center(c, "DAYS OF RAIN", 540, 1150, 54, (200, 200, 200))
    text_center(c, "113,964", 540, 1245, 90, (250, 200, 80))

def s02_bg(c): street(c); locals_(c, False)

def s04_dyn(c, t, T, st, sunny=False, arms=6, eyes="happy", mouth="smile", x=540, foot=1760, h=1050):
    figure(c, x, foot, h, **DEREK, eyes=eyes, mouth=mouth, armL=arms, armR=arms)
    u = h / 2.85
    c.set_source_rgb(*col((110, 74, 44))); c.set_line_width(0.12 * u)
    c.move_to(x - 0.4 * u, foot - 2.1 * u); c.line_to(x + 0.45 * u, foot - 1.25 * u); c.stroke()
    rrect(c, x + 0.25 * u, foot - 1.35 * u, 0.6 * u, 0.5 * u, 0.08 * u); shaded(c, (130, 88, 52), x + .25 * u, x + .85 * u)

def s04_bg(c): street(c); locals_(c, False)
def s06_bg(c): street(c, True); locals_(c, True, faces="shock")

def s07_bg(c): street(c, True)

def s08_dyn(c, t, T, st):
    for k, (x, y, s) in enumerate([(200, 500, 320), (860, 380, 260), (300, 1450, 280)]):
        cloud(c, x + 20 * math.sin(t * 0.5 + k), y, s, base=(150, 156, 166))
    face = "angry" if t > T * 0.45 else None
    cloud(c, 560, 940, 520 + 30 * ease((t - T * 0.45) / 0.3), face=face, base=(120, 126, 138))

def s09_get(t, T): return (520 + 120 * t / T, 330, 300, 1.0)
def s09_dyn(c, t, T, st):
    x, y, s, a = s09_get(t, T)
    s04_dyn(c, t, T, st, eyes="closed", mouth="frown", x=x + 10, foot=1760)
    cloud(c, x, y, s, face="angry")

def s10_parts(T):
    v = VO["10"]; return [0, v * 0.31, v * 0.64]
def s10_bgs():
    out = []
    s, c = new_surface()
    vgrad(c, 0, H, (190, 214, 220), (150, 172, 180))
    c.set_source_rgba(0, 0, 0, .15); c.set_line_width(3)
    for x in range(0, W, 100): c.move_to(x, 0); c.line_to(x, H); c.stroke()
    for y in range(0, H, 100): c.move_to(0, y); c.line_to(W, y); c.stroke()
    c.set_source_rgb(*col((200, 200, 205))); c.rectangle(500, 250, 40, 160); c.fill(); c.arc(520, 420, 70, 0, math.pi); c.fill()
    out.append(surf_to_np(s))
    s, c = new_surface()
    vgrad(c, 0, H, (226, 232, 236), (186, 196, 204))
    c.rectangle(600, 150, 400, 200); c.set_source_rgb(*col((60, 140, 170))); c.fill(); text_center(c, "SMILE!", 800, 285, 90, (255, 255, 255))
    rrect(c, 120, 1350, 840, 200, 60); shaded(c, (70, 150, 170), 120, 960)
    figure(c, 850, 1700, 1000, coat=(236, 238, 240), pants=(80, 140, 160), hood=False, hair=(40, 40, 40), eyes="open", mouth="line", glasses=True, armL=40)
    out.append(surf_to_np(s))
    s, c = new_surface()
    vgrad(c, 0, H, (200, 170, 130), (150, 120, 90))
    c.rectangle(860, 200, 160, 220); c.set_source_rgb(*col((250, 250, 245))); c.fill(); text_center(c, "MON", 940, 300, 60, (200, 40, 34))
    out.append(surf_to_np(s))
    return out
def s10():
    bgs = s10_bgs(); s, c = new_surface(); parts = s10_parts(0)
    def frame(t, i, T):
        k = 2 if t >= parts[2] else (1 if t >= parts[1] else 0)
        np_to_surf(bgs[k], s)
        if k == 0:
            figure(c, 540, 1900, 1150, coat=(220, 190, 170), pants=(220, 190, 170), hood=False, eyes="closed", mouth="frown", hat=("bucket", (240, 240, 245)))
            cl = (540, 480, 360)
        elif k == 1:
            figure(c, 380, 1500, 900, **DEREK, eyes="wide", mouth="o")
            cl = (380, 430, 330)
        else:
            figure(c, 540, 1900, 1150, **DEREK, eyes="closed", mouth="frown", armR=55)
            c.rectangle(0, 1500, W, 420); shaded(c, (120, 84, 54), 0, W)
            c.save(); c.translate(560, 1470); c.scale(1, 0.35); c.arc(0, 0, 220, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*col((240, 240, 236))); c.fill()
            rrect(c, 460, 1400, 200, 90, 20); shaded(c, (214, 160, 90), 460, 660)
            cl = (560, 600, 360)
        cloud(c, cl[0], cl[1], cl[2], face="angry")
        f = surf_to_np(s)[:, :, :3]
        f = add_rain_region(f, t, int(cl[0] - .45 * cl[2]), int(cl[0] + .45 * cl[2]), int(cl[1] + .2 * cl[2]), 1900, 1.0)
        return finish(f, i)
    return frame

def s11_dyn(c, t, T, st):
    figure(c, 540, 1800, 1100, coat=(234, 196, 40), pants=(34, 40, 66), hood=True, eyes="happy", mouth="smile", armR=130 + 8 * math.sin(t * 3))
    cloud(c, 540, 300, 360, face="angry")

def s12_bg(c):
    street(c, True)
    for k, (x, cc, hr) in enumerate([(190, (150, 120, 60), (60, 40, 30)), (540, (90, 60, 110), (200, 200, 200)), (890, (60, 100, 120), (30, 30, 30))]):
        figure(c, x, 1880, 950, coat=cc, hood=False, hair=hr, bun=k == 1, eyes="wide", mouth="tight", glasses=k == 1)

def endc(): return endcard("RULE #3", ["NEVER SAY", "“NICE WEATHER”"])

sunramp = lambda t, T: ease(t / (T * 0.5))
S = {
 "r3_01": lambda: scene(s01_bg, None, z=(1.0, 1.06, 540, 800), rain=1.0, fog=0.3),
 "r3_02": lambda: scene(s02_bg, None, z=(1.0, 1.06, 540, 1200), rain=1.0, fog=0.3),
 "r3_03": lambda: scene(s01_bg, None, z=(1.5, 1.75, 540, 760), rain=1.0, fog=0.2),
 "r3_04": lambda: scene(s04_bg, lambda c, t, T, st: s04_dyn(c, t, T, st), z=(1.0, 1.05, 540, 1100), rain=0.9, fog=0.2),
 "r3_05": lambda: scene(s04_bg, lambda c, t, T, st: s04_dyn(c, t, T, st, eyes="up", mouth="o"), z=(1.0, 1.04, 540, 1100),
                        rain=lambda t, T: 0.9 * (1 - sunramp(t, T)), fog=lambda t, T: 0.2 * (1 - sunramp(t, T)),
                        post=sun_post(sunramp), bright=lambda t, T: 1 + 0.25 * sunramp(t, T)),
 "r3_06": lambda: scene(s06_bg, lambda c, t, T, st: s04_dyn(c, t, T, st, arms=150 + 10 * math.sin(t * 4), eyes="happy", mouth="grin"),
                        z=(1.0, 1.05, 540, 1100), rain=0, fog=0, post=sun_post(lambda t, T: 1), bright=lambda t, T: 1.25),
 "r3_07": lambda: scene(s07_bg, lambda c, t, T, st: (s04_dyn(c, t, T, st, arms=150, eyes="happy", mouth="grin", foot=2500, h=2000),
                                                     bubble(c, 540, 260, "OOH. NICE WEATHER.", 84, tail=(1, 1)) if t > 0.2 else None),
                        z=(1.0, 1.04, 540, 800), rain=0, fog=0, post=sun_post(lambda t, T: 1), bright=lambda t, T: 1.25),
 "r3_08": lambda: scene(lambda c: sky(c, H, (110, 165, 215), (190, 210, 226)), s08_dyn, z=(1.0, 1.15, 560, 940), rain=0, fog=0, bright=lambda t, T: 1.1),
 "r3_09": lambda: scene(s07_bg, s09_dyn, z=(1.0, 1.0, 540, 960), rain=0, fog=0, post=sun_post(lambda t, T: 0.7),
                        bright=lambda t, T: 1.2, rain_fn=cloud_rain(s09_get)),
 "r3_10": s10,
 "r3_11": lambda: scene(s07_bg, s11_dyn, z=(1.0, 1.05, 540, 900), rain=0, fog=0, bright=lambda t, T: 1.2,
                        rain_fn=cloud_rain(lambda t, T: (540, 300, 360, 1.0))),
 "r3_12": lambda: scene(s12_bg, None, z=(1.0, 1.12, 540, 1150), rain=0, fog=0, post=sun_post(lambda t, T: 1), bright=lambda t, T: 1.2),
 "r3_13": endc,
}
SOUND = {"rain_default": 1.0, "waves_default": 0.2, "drone": 0.25,
         "rain": {"r3_05": 0.4, "r3_06": 0, "r3_07": 0, "r3_08": 0, "r3_09": 0.35, "r3_10": 0.45, "r3_11": 0.35, "r3_12": 0, "r3_13": 0.5},
         "waves": {}, "hits": [("r3_05", 0.3, 523, 0.25, 1.2, "bell"), ("r3_05", 0.6, 659, 0.2, 1.2, "bell"), ("r3_05", 0.9, 784, 0.2, 1.0, "bell"),
                               ("r3_08", DUR["r3_08"] * 0.45, 45, 0.6, 2.5, "thud"), ("r3_09", 0.1, 0, 0.25, 0, "whoosh"),
                               ("r3_11", 0.3, 300, 0.25, 2, "boing"), ("r3_13", 0.0, 40, 0.4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, name="sheet_r3")
    else: render_episode("r3", S, DUR, "Port Solace - Rule 3 - Nice Weather.mp4", SOUND)
