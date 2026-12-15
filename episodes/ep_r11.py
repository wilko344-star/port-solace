import sys, json; sys.path.insert(0, "/home/claude/ep")
from kit import *
from ep_r2 import harbour_day
from ep_r4 import MAG, hall
from ep_r6 import ron, STEVE
from ep_r10 import mum, lounge
import caps as CAP

EPN = "r11"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
PAD = {"20": 1.8, "04": 0.9, "13": 1.0, "15": 0.8, "16": 0.6}
DUR = {f"{EPN}_{k:02d}": VO[f"{EPN}_{k:02d}"] + PAD.get(f"{k:02d}", 0.35) for k in range(1, 21)}
RED = {"illegal", "pier", "alive", "stand", "fsh", "home", "forever", "sunglasses", "lemon", "heckling", "pat", "funerals", "bagels", "snorted", "garden", "happiest"}
PAT = dict(coat=(120, 60, 150), pants=(60, 50, 70), hood=False, hair=(200, 120, 60))

def pier(c, x, y, s, eyes="open", mouth="closed", lights=1.0, t=0.0, legs=None):
    # deck from the left edge to the pavilion at x
    c.rectangle(-50, y - 0.06 * s, x + 50, 0.08 * s); shaded(c, (120, 86, 56), 0, x)
    for k in range(int((x + 50) / (0.25 * s)) + 1):
        px = -40 + k * 0.25 * s
        c.rectangle(px, y + 0.02 * s, 0.04 * s, (legs or 0.6) * s); shaded(c, (70, 52, 36), px, px + 0.04 * s, edge=False)
        c.rectangle(px - 0.01 * s, y - 0.2 * s, 0.02 * s, 0.14 * s); c.set_source_rgb(*col((60, 60, 66))); c.fill()
        c.new_path(); c.arc(px, y - 0.21 * s, 0.025 * s, 0, 2 * math.pi)
        on = lights >= (k + 1) / (int((x + 50) / (0.25 * s)) + 1)
        c.set_source_rgb(*((1, 0.9, 0.55) if on else (0.3, 0.3, 0.3))); c.fill()
    # pavilion
    pw, ph = 0.9 * s, 0.6 * s
    c.rectangle(x - pw / 2, y - ph, pw, ph); shaded(c, (236, 226, 206), x - pw / 2, x + pw / 2)
    c.new_path(); c.arc(x, y - ph, pw * 0.5, math.pi, 2 * math.pi); c.close_path(); shaded(c, (60, 140, 150), x - pw / 2, x + pw / 2)
    c.rectangle(x - 0.02 * s, y - ph - pw * 0.62, 0.04 * s, 0.14 * s); c.set_source_rgb(*col((60, 60, 66))); c.fill()
    for sg in (-1, 1):
        ex, ey = x + sg * 0.2 * s, y - ph * 0.68
        c.new_path(); c.arc(ex, ey, 0.11 * s, 0, 2 * math.pi); c.set_source_rgb(1, 1, 0.96); c.fill_preserve(); c.set_source_rgb(.2, .2, .2); c.set_line_width(0.015 * s); c.stroke()
        c.set_source_rgb(.05, .05, .05)
        if eyes == "happy":
            c.set_line_width(0.025 * s); c.new_path(); c.arc(ex, ey + 0.03 * s, 0.06 * s, math.pi * 1.1, math.pi * 1.9); c.stroke()
        elif eyes == "closed":
            c.set_line_width(0.025 * s); c.move_to(ex - 0.06 * s, ey); c.line_to(ex + 0.06 * s, ey); c.stroke()
        else:
            dx = 0.03 * s * math.sin(t * 0.7)
            c.new_path(); c.arc(ex + dx, ey + 0.01 * s, 0.05 * s, 0, 2 * math.pi); c.fill()
    mh = 0.26 * s if mouth == "open" else 0.1 * s
    rrect(c, x - 0.12 * s, y - mh - 0.02 * s, 0.24 * s, mh, 0.05 * s); c.set_source_rgb(*col((40, 24, 20))); c.fill()
    # mic stand
    c.set_source_rgb(.15, .15, .17); c.set_line_width(0.015 * s); c.move_to(x - 0.5 * s, y - 0.06 * s); c.line_to(x - 0.5 * s, y - 0.4 * s); c.stroke()
    c.new_path(); c.arc(x - 0.5 * s, y - 0.42 * s, 0.03 * s, 0, 2 * math.pi); c.fill()

def night_sea(c):
    sky(c, 1150, (10, 14, 26), (40, 46, 70)); sea(c, 1150, H, (24, 30, 46), (8, 10, 18))
    town(c, -20, 400, 1150, sc=0.6, dim=0.6, windows=0.5)

def promenade(c, night=True):
    night_sea(c) if night else harbour_day(c)
    c.rectangle(0, 1500, W, 420); shaded(c, (90, 90, 96), 0, W, 0.7, edge=False)
    railing(c, 1500, h=110)

def sunglasses(c, x, foot, h):
    u = h / 2.85; fy = foot - 2.85 * u + 0.31 * u
    for sg in (-1, 1): rrect(c, x + sg * 0.13 * u - 0.1 * u, fy - 0.06 * u, 0.2 * u, 0.12 * u, 0.04 * u); c.set_source_rgb(.04, .04, .05); c.fill()
    c.set_line_width(0.03 * u); c.move_to(x - 0.05 * u, fy - 0.03 * u); c.line_to(x + 0.05 * u, fy - 0.03 * u); c.stroke()

def cheeks(c, x, foot, h, a=0.5):
    u = h / 2.85; fy = foot - 2.85 * u + 0.31 * u
    for sg in (-1, 1): c.new_path(); c.arc(x + sg * 0.2 * u, fy + 0.1 * u, 0.06 * u, 0, 2 * math.pi); c.set_source_rgba(0.9, 0.2, 0.2, a); c.fill()

def pat(c, x, foot, h, **kw):
    mum(c, x, foot, h, cap=False, **kw) if False else None
    figure(c, x, foot, h, **PAT, **kw)
    u = h / 2.85; headT = foot - 2.85 * u
    for k in range(6):
        c.new_path(); c.arc(x - 0.3 * u + k * 0.12 * u, headT - 0.02 * u, 0.09 * u, 0, 2 * math.pi); shaded(c, PAT["hair"], x - .4 * u, x + .4 * u)

def two_bubbles(c, t, split, a, b, size=70):
    bubble(c, 540, 300, a if t < split else b, size, tail=(1, 1))

# ---- scenes ----
def s01_bg(c):
    harbour_day(c)
    board(c, 90, 430, 900, 760, [("PORT SOLACE - RULE #11", 80, 54, (120, 34, 30)), ("LAUGHING AT", 240, 120, (25, 25, 28)), ("THE PIER", 390, 150, (25, 25, 28)), ("IS ILLEGAL", 560, 130, (196, 38, 34))])
def s02_dyn(c, t, T, st): pier(c, 760, 1250, 620, t=t, lights=1.0)
def s03_dyn(c, t, T, st): pier(c, 760, 1250, 620, t=t, lights=ease(t / (T * 0.7)), eyes="closed" if t < T * 0.5 else "open")
def s04_dyn(c, t, T, st):
    pier(c, 760, 1250, 620, t=t, mouth="open" if int(t * 6) % 2 else "closed")
    bubble(c, 540, 300, "WHAT DO YOU CALL A FISH WITH NO EYES?" if t < VO["r11_04"] * 0.62 else "A FSH.", 52 if t < VO["r11_04"] * 0.62 else 130, tail=(1, 1))
def s05_bg(c):
    promenade(c)
    for k, x in enumerate((140, 400, 680, 940)):
        figure(c, x, 1880, 640, coat=[(90, 60, 110), (60, 100, 120), (150, 120, 60), (120, 60, 60)][k], hood=False, hair=(60, 60, 60), eyes="wide", mouth="tight", view="front")
def s05_post(f, t, T, st): return f
def s06_bg(c):
    sky(c, H, (14, 18, 30), (40, 46, 70))
    c.rectangle(80, 900, 560, 1020); shaded(c, (150, 90, 80), 80, 640, 0.7)
    c.move_to(60, 900); c.line_to(360, 620); c.line_to(660, 900); c.close_path(); shaded(c, (60, 50, 54), 60, 660)
    for k in range(2): c.rectangle(140 + k * 270, 1050, 160, 200); c.set_source_rgb(*col((250, 214, 140))); c.fill()
def s06_dyn(c, t, T, st):
    c.save(); c.translate(0, 0); pier(c, 820, 900, 540, t=t, legs=1.9, mouth="open" if int(t * 5) % 2 else "closed"); c.restore()
    bubble(c, 540, 300, "KNOCK KNOCK.", 90, tail=(1, 1))
def s07_bg(c):
    promenade(c, night=False)
def s07_dyn(c, t, T, st):
    for k, x in enumerate((200, 500)):
        figure(c, x, 1880, 800, coat=(240, 200, 40), pants=(40, 50, 70), hood=False, hat=("bucket", (240, 200, 40)), eyes="narrow", mouth="tight")
        sunglasses(c, x, 1880, 800)
    figure(c, 830, 1880, 900, coat=(20, 20, 24), pants=(20, 20, 24), hood=False, hair=(200, 200, 200), eyes="closed", mouth="tight", armR=150)
    u = 900 / 2.85; c.rectangle(830 - 0.08 * u, 1880 - 2.16 * u, 0.16 * u, 0.06 * u); c.set_source_rgb(1, 1, 1); c.fill()
    my = 1880 - 2.85 * u + 0.46 * u
    c.save(); c.translate(830 + 0.06 * u, my); c.scale(1.3, 0.9); c.arc(0, 0, 0.12 * u, 0, 2 * math.pi); c.restore(); shaded(c, (250, 230, 60), 830 - .1 * u, 830 + .2 * u)
def s08_dyn(c, t, T, st):
    figure(c, 540, 2100, 1500, **MAG, eyes="narrow", brows="angry", mouth="frown", glasses=True)
def s09_bg(c):
    harbour_day(c)
    c.rectangle(0, 1450, W, 470); shaded(c, (220, 200, 150), 0, W, 0.8, edge=False)
def s09_dyn(c, t, T, st):
    for x in (300, 760):
        c.move_to(x - 200, 1880); c.line_to(x - 160, 1500); c.line_to(x + 160, 1500); c.line_to(x + 200, 1880); c.set_source_rgb(*col((70, 52, 36))); c.set_line_width(14); c.stroke()
        c.rectangle(x - 160, 1500, 320, 260); c.set_source_rgb(*col((60, 140, 200))); c.fill()
        for k in range(4): c.rectangle(x - 160 + k * 80, 1500, 40, 260); c.set_source_rgb(1, 1, 1); c.fill()
    ron(c, 300, 1880, 820, eyes="narrow", brows="angry", armR=150 + 15 * math.sin(t * 6))
    figure(c, 760, 1880, 860, **STEVE, eyes="narrow", brows="angry", mouth="shout", armL=150 + 15 * math.sin(t * 6 + 1))
    bubble(c, 540, 330, "BOOOO!", 120, tail=(-1, 1))
def pat_lounge(c):
    vgrad(c, 0, 1350, (220, 200, 180), (190, 170, 150)); c.rectangle(0, 1350, W, 570); shaded(c, (130, 90, 60), 0, W, 0.8, edge=False)
    c.rectangle(640, 300, 300, 360); c.set_source_rgb(*col((90, 60, 40))); c.fill(); c.rectangle(660, 320, 260, 320); c.set_source_rgb(*col((250, 220, 180))); c.fill()
    text_center(c, "PAT", 790, 510, 90, (150, 70, 40))
def s10_dyn(c, t, T, st): pat(c, 420, 1880 - 4 * abs(math.sin(t * 3)), 1100, eyes="happy", mouth="grin")
def s11_dyn(c, t, T, st):
    c.rectangle(560, 340, 440, 300); c.set_source_rgb(.1, .1, .12); c.fill(); c.rectangle(580, 360, 400, 260); c.set_source_rgb(*col((120, 170, 210))); c.fill()
    cloud(c, 780, 460, 200)
    b = abs(math.sin(t * 8)) * 18
    pat(c, 380, 1880 - b, 1150, eyes="happy", mouth="grin", armL=40, armR=40)
    bubble(c, 540, 220, "HA HA HA HA!", 90, tail=(-1, 1))
def s12_bg(c): promenade(c, night=False)
def s12_dyn(c, t, T, st):
    pier(c, 900, 1150, 360, t=t, mouth="open" if t > T * 0.6 else "closed")
    p = t / T; pat(c, 150 + 300 * p, 1880, 900, eyes="happy", mouth="smile", step=math.sin(t * 6))
    if t > T * 0.6: bubble(c, 760, 300, "AHEM.", 100, tail=(1, 1))
def s13_dyn(c, t, T, st):
    pier(c, 760, 1150, 560, t=t, mouth="open" if int(t * 6) % 2 else "closed")
    v = VO["r11_13"]
    txt = "WHY DO SEAGULLS FLY OVER THE SEA?" if t < v * 0.45 else ("IF THEY FLEW OVER THE BAY..." if t < v * 0.75 else "...THEY'D BE BAGELS!")
    bubble(c, 540, 300, txt, 60 if t < v * 0.45 else 76, tail=(1, 1))
def s14_dyn(c, t, T, st):
    sh = 8 * math.sin(t * 40) * min(1, t / T * 2)
    pat(c, 540 + sh, 4000, 3300, eyes="closed", mouth="tight", brows="worried")
    cheeks(c, 540 + sh, 4000, 3300, a=min(0.8, t / T))
def s15_dyn(c, t, T, st):
    pat(c, 540, 4000, 3300, eyes="closed", mouth="shout" if t > 0.5 else "tight", brows="raised")
    cheeks(c, 540, 4000, 3300, a=0.8)
    if t > 0.5: bubble(c, 540, 300, "SNRRRK!", 130, tail=(1, 1))
def s16_dyn(c, t, T, st):
    p = ease(t / T)
    pier(c, 640 + 80 * math.sin(t * 3) * p, 1300 - 500 * p, 560, t=t, legs=0.6 + 0.9 * p, eyes="happy", mouth="open")
    sea(c, 1300, H, (24, 30, 46), (8, 10, 18), glint=0.05)
    if 0.05 < p < 0.9:
        for k in range(24):
            a = k / 24 * math.pi; r = 500 * p
            c.new_path(); c.arc(640 + math.cos(a) * r, 1300 - math.sin(a) * r * 0.5, 16, 0, 2 * math.pi); c.set_source_rgba(.9, .95, 1, .7); c.fill()
def s17_bg(c):
    sky(c, 1100, (120, 170, 215), (200, 215, 226))
    c.rectangle(0, 1100, W, 820); shaded(c, (90, 160, 80), 0, W, edge=False)
    c.rectangle(-20, 500, 360, 700); shaded(c, (170, 110, 90), -20, 340)
    for x in range(0, W, 60): c.rectangle(x, 1000, 40, 180); shaded(c, (150, 110, 70), x, x + 40, edge=False)
def s17_dyn(c, t, T, st): pier(c, 830, 1450, 520, t=t, legs=0.3, eyes="happy")
def s18_dyn(c, t, T, st):
    pier(c, 830, 1450, 520, t=t, legs=0.3, eyes="happy", mouth="open" if int(t * 5) % 2 else "closed")
    b = abs(math.sin(t * 8)) * 14
    pat(c, 330, 1880 - b, 760, eyes="happy", mouth="grin", armR=60)
    bubble(c, 540, 300, "KNOCK KNOCK!", 100, tail=(1, 1))
def s19_bg(c):
    harbour_day(c)
    c.rectangle(0, 1450, W, 470); shaded(c, (220, 200, 150), 0, W, 0.8, edge=False)
    board(c, 230, 600, 620, 300, [("BEACH CLOSED", 130, 90, (196, 38, 34)), ("(PIER MOVED)", 240, 70, (25, 25, 28))])
def s19_dyn(c, t, T, st):
    for k, x in enumerate((160, 420, 920)):
        figure(c, x, 1880, 620, coat=[(90, 60, 110), (60, 100, 120), (150, 120, 60)][k], hood=False, hair=(60, 50, 40), eyes="closed", mouth="frown")

S = {
 "r11_01": lambda: scene(s01_bg, None, z=(1.0, 1.06, 540, 900), rain=0.25, fog=0.1),
 "r11_02": lambda: scene(night_sea, s02_dyn, z=(1.0, 1.06, 760, 900), rain=0.2, fog=0.2),
 "r11_03": lambda: scene(night_sea, s03_dyn, z=(1.0, 1.04, 600, 1000), rain=0.2, fog=0.2),
 "r11_04": lambda: scene(night_sea, s04_dyn, z=(1.0, 1.04, 700, 1000), rain=0.1, fog=0.1),
 "r11_05": lambda: scene(s05_bg, None, z=(1.0, 1.06, 540, 1200), rain=0.2, fog=0.1),
 "r11_06": lambda: scene(s06_bg, s06_dyn, z=(1.0, 1.03, 540, 1000), rain=0.2, fog=0.1),
 "r11_07": lambda: scene(s07_bg, s07_dyn, z=(1.0, 1.04, 540, 1100), rain=0.2, fog=0.0),
 "r11_08": lambda: scene(lambda c: hall(c, banner=False), s08_dyn, z=(1.0, 1.06, 540, 800), rain=0, fog=0),
 "r11_09": lambda: scene(s09_bg, s09_dyn, z=(1.0, 1.04, 540, 1200), rain=0.2, fog=0),
 "r11_10": lambda: scene(pat_lounge, s10_dyn, z=(1.0, 1.06, 420, 1000), rain=0, fog=0),
 "r11_11": lambda: scene(pat_lounge, s11_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r11_12": lambda: scene(s12_bg, s12_dyn, z=(1.0, 1.0, 540, 960), rain=0.2, fog=0),
 "r11_13": lambda: scene(lambda c: harbour_day(c), s13_dyn, z=(1.0, 1.03, 600, 900), rain=0.2, fog=0),
 "r11_14": lambda: scene(lambda c: harbour_day(c), s14_dyn, z=(1.0, 1.08, 540, 800), rain=0, fog=0),
 "r11_15": lambda: scene(lambda c: harbour_day(c), s15_dyn, z=(1.0, 1.0, 540, 800), rain=0, fog=0),
 "r11_16": lambda: scene(lambda c: sky(c, 1300, (10, 14, 26), (40, 46, 70)), s16_dyn, z=(1.0, 1.0, 540, 960), rain=0.3, fog=0.2),
 "r11_17": lambda: scene(s17_bg, s17_dyn, z=(1.0, 1.05, 540, 1100), rain=0, fog=0),
 "r11_18": lambda: scene(s17_bg, s18_dyn, z=(1.0, 1.04, 540, 1100), rain=0, fog=0),
 "r11_19": lambda: scene(s19_bg, s19_dyn, z=(1.0, 1.05, 540, 1000), rain=0.2, fog=0),
 "r11_20": lambda: endcard("RULE #11", ["NEVER LAUGH AT THE PIER"]),
}
SOUND = {"rain_default": 0.25, "waves_default": 0.6, "drone": 0.25, "rain": {"r11_08": 0, "r11_10": 0, "r11_11": 0, "r11_17": 0, "r11_18": 0, "r11_20": 0.5},
         "waves": {"r11_08": 0, "r11_10": 0, "r11_11": 0, "r11_17": 0, "r11_18": 0},
         "hits": [("r11_03", 0.3, 523, 0.2, 2, "bell"), ("r11_04", VO["r11_04"] * 0.62, 220, 0.35, 2, "boing"), ("r11_05", 0.4, 900, 0.15, 8, "bell"),
                  ("r11_13", VO["r11_13"] * 0.9, 220, 0.35, 2, "boing"), ("r11_15", 0.5, 120, 0.5, 2, "boing"), ("r11_16", 0.2, 35, 0.6, 1.5, "thud"),
                  ("r11_16", 1.0, 35, 0.6, 1.5, "thud"), ("r11_16", 0.3, 0, 0.4, 0, "whoosh"), ("r11_20", 0.0, 40, 0.4, 2.5, "thud")]}
SCR = {"r11": json.load(open(f"{EP}/scripts_r11.json"))["r11"]}
json.dump(SCR, open(f"{EP}/scripts_r11_caps.json", "w"))
CAPS = CAP.build(EPN, "scripts_r11_caps.json", RED); CAPS.pop("r11_20")

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, name=f"sheet_{EPN}", caps=CAPS, at=(0.7,))
    else: render_episode(EPN, S, DUR, "Port Solace - Rule 11 - The Pier.mp4", SOUND, caps=CAPS)
