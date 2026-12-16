import sys, json; sys.path.insert(0, "/home/claude/ep")
from kit import *
from ep_r2 import harbour_day
from ep_r4 import MAG
import caps as CAP

EPN = "r12"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
PAD = {"17": 1.8, "11": 0.8, "12": 0.6, "10": 0.8}
DUR = {f"{EPN}_{k:02d}": VO[f"{EPN}_{k:02d}"] + PAD.get(f"{k:02d}", 0.35) for k in range(1, 18)}
RED = {"illegal", "dragon", "kevin", "purrs", "hot", "tuxedo", "museum", "barry", "cake", "silent", "ate", "roared", "eyebrows", "lap", "forty", "salad"}
BARRY = dict(coat=(200, 110, 50), pants=(50, 50, 70), hood=False, hair=None)
GREEN = (90, 170, 80)

def chip(c, x, y, s, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang)
    rrect(c, -0.06 * s, -0.5 * s, 0.12 * s, s, 0.03 * s); shaded(c, (240, 196, 90), -0.06 * s, 0.06 * s)
    c.restore()

def tray(c, x, y, s, n=1, glow=0.0):
    c.move_to(x - s, y - 0.2 * s); c.line_to(x + s, y - 0.2 * s); c.line_to(x + 0.85 * s, y + 0.15 * s); c.line_to(x - 0.85 * s, y + 0.15 * s); c.close_path()
    shaded(c, (236, 236, 230), x - s, x + s)
    for k in range(n):
        chip(c, x - 0.3 * s + k * 0.12 * s, y - 0.3 * s, 0.5 * s, ang=1.3 + 0.1 * k)
    if glow > 0:
        c.new_path(); c.arc(x, y - 0.3 * s, 0.5 * s, 0, 2 * math.pi); c.set_source_rgba(1, .9, .4, 0.25 * glow); c.fill()

def kevin(c, x, y, s, eyes="open", mouth="smile", fire=0.0, t=0.0, wings=0.0, look=0.0):
    """Cute chubby dragon. (x, y) = bottom centre of body."""
    # tail
    c.move_to(x + 0.4 * s, y - 0.2 * s); c.curve_to(x + 1.0 * s, y - 0.1 * s, x + 1.1 * s, y - 0.6 * s, x + 0.9 * s, y - 0.7 * s)
    c.set_source_rgb(*col(GREEN, .8)); c.set_line_width(0.14 * s); c.stroke()
    c.move_to(x + 0.85 * s, y - 0.7 * s); c.line_to(x + 1.05 * s, y - 0.85 * s); c.line_to(x + 0.98 * s, y - 0.62 * s); c.close_path(); c.set_source_rgb(*col((230, 90, 60))); c.fill()
    # wings
    for sg in (-1, 1):
        fl = 0.15 * math.sin(t * 10) * wings
        c.save(); c.translate(x + sg * 0.35 * s, y - 0.8 * s); c.rotate(sg * (0.5 + fl))
        c.move_to(0, 0); c.line_to(sg * 0.55 * s, -0.45 * s); c.line_to(sg * 0.5 * s, 0.05 * s); c.line_to(sg * 0.25 * s, -0.05 * s); c.close_path()
        c.set_source_rgb(*col((60, 130, 60))); c.fill(); c.restore()
    # body
    c.new_path(); c.save(); c.translate(x, y - 0.5 * s); c.scale(0.55, 0.55); c.arc(0, 0, s, 0, 2 * math.pi); c.restore(); shaded(c, GREEN, x - 0.55 * s, x + 0.55 * s)
    c.new_path(); c.save(); c.translate(x, y - 0.42 * s); c.scale(0.33, 0.4); c.arc(0, 0, s, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*col((240, 220, 150))); c.fill()
    # head
    hx, hy = x, y - 1.25 * s
    for sg in (-1, 1):
        c.move_to(hx + sg * 0.2 * s, hy - 0.3 * s); c.line_to(hx + sg * 0.32 * s, hy - 0.6 * s); c.line_to(hx + sg * 0.08 * s, hy - 0.36 * s); c.close_path(); c.set_source_rgb(*col((250, 240, 210))); c.fill()
    c.new_path(); c.save(); c.translate(hx, hy); c.scale(0.5, 0.42); c.arc(0, 0, s, 0, 2 * math.pi); c.restore(); shaded(c, GREEN, hx - 0.5 * s, hx + 0.5 * s)
    # snout
    c.new_path(); c.save(); c.translate(hx, hy + 0.14 * s); c.scale(0.3, 0.18); c.arc(0, 0, s, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*col((120, 200, 100))); c.fill()
    for sg in (-1, 1): c.new_path(); c.arc(hx + sg * 0.09 * s, hy + 0.1 * s, 0.025 * s, 0, 2 * math.pi); c.set_source_rgb(.15, .2, .1); c.fill()
    # eyes
    for sg in (-1, 1):
        ex, ey = hx + sg * 0.2 * s, hy - 0.1 * s
        c.set_source_rgb(.05, .05, .05)
        if eyes == "happy":
            c.set_line_width(0.03 * s); c.new_path(); c.arc(ex, ey + 0.03 * s, 0.07 * s, math.pi * 1.1, math.pi * 1.9); c.stroke()
        elif eyes == "closed":
            c.set_line_width(0.03 * s); c.move_to(ex - 0.07 * s, ey); c.line_to(ex + 0.07 * s, ey); c.stroke()
        else:
            r = 0.11 * s if eyes == "big" else 0.09 * s
            c.new_path(); c.arc(ex, ey, r, 0, 2 * math.pi); c.set_source_rgb(1, 1, .95); c.fill()
            c.new_path(); c.arc(ex + look * 0.03 * s, ey + 0.01 * s, r * 0.6, 0, 2 * math.pi); c.set_source_rgb(.05, .05, .05); c.fill()
            c.new_path(); c.arc(ex + look * 0.03 * s - r * .2, ey - r * .2, r * 0.18, 0, 2 * math.pi); c.set_source_rgb(1, 1, 1); c.fill()
            if eyes == "angry":
                c.move_to(ex - sg * 0.12 * s, ey - 0.14 * s); c.line_to(ex + sg * 0.08 * s, ey - 0.06 * s); c.set_source_rgb(.1, .15, .1); c.set_line_width(0.04 * s); c.stroke()
    my = hy + 0.26 * s
    c.set_source_rgb(.1, .15, .1); c.set_line_width(0.025 * s)
    if mouth == "smile": c.new_path(); c.arc(hx, my - 0.06 * s, 0.08 * s, 0.2 * math.pi, 0.8 * math.pi); c.stroke()
    elif mouth == "open":
        c.new_path(); c.save(); c.translate(hx, my); c.scale(1.4, 1); c.arc(0, 0, 0.07 * s, 0, 2 * math.pi); c.restore(); c.set_source_rgb(.3, .05, .05); c.fill()
    else: c.move_to(hx - 0.07 * s, my - 0.02 * s); c.line_to(hx + 0.07 * s, my - 0.02 * s); c.stroke()
    if fire > 0:
        for k in range(10):
            ph = (t * 3 + k * 0.1) % 1
            fx, fy = hx + (k - 5) * 0.08 * s * ph * 3, my + ph * 1.2 * s * fire
            c.new_path(); c.arc(fx, fy, (0.08 + 0.18 * ph) * s * fire, 0, 2 * math.pi)
            c.set_source_rgba(1, 0.4 + 0.5 * (1 - ph), 0.1, (1 - ph) * 0.9); c.fill()

def puff(c, x, y, t, a=0.5):
    for k in range(4):
        ph = (t * 0.6 + k * 0.25) % 1
        c.new_path(); c.arc(x + 20 * math.sin(k + t), y - 200 * ph, 20 + 40 * ph, 0, 2 * math.pi); c.set_source_rgba(.85, .85, .88, a * (1 - ph)); c.fill()

def chippy(c, fryer=True, salad=False):
    vgrad(c, 0, H, (230, 236, 232), (200, 210, 205))
    for k in range(0, W, 90):
        for j in range(0, 1100, 90): c.rectangle(k + 3, j + 3, 84, 84); c.set_source_rgba(1, 1, 1, .5); c.fill()
    c.rectangle(0, 120, W, 170); c.set_source_rgb(*col((30, 60, 120))); c.fill()
    text_center(c, "SALAD BAR" if salad else "THE GOLDEN CHIP", 540, 250, 110, (255, 214, 80))
    c.rectangle(0, 1300, W, 620); shaded(c, (170, 175, 180), 0, W, 0.9, edge=False)
    c.rectangle(0, 1300, W, 40); c.set_source_rgb(*col((120, 125, 130))); c.fill()
    if fryer:
        c.rectangle(560, 920, 440, 380); shaded(c, (190, 196, 200), 560, 1000)
        c.rectangle(590, 900, 380, 40); c.set_source_rgb(*col((90, 70, 30))); c.fill()

def town_bg(c):
    harbour_day(c)
    c.rectangle(0, 1500, W, 420); shaded(c, (150, 150, 156), 0, W, 0.8, edge=False)

def barry(c, x, foot, h, **kw):
    figure(c, x, foot, h, **{**BARRY, **kw})
    u = h / 2.85; headT = foot - 2.85 * u
    # moustache
    c.new_path(); c.save(); c.translate(x, headT + 0.42 * u); c.scale(1.6, 0.5); c.arc(0, 0, 0.1 * u, math.pi, 2 * math.pi); c.restore(); c.set_source_rgb(*col((90, 60, 40))); c.fill()

def brows_gone(c, x, foot, h):
    u = h / 2.85; headT = foot - 2.85 * u
    c.rectangle(x - 0.3 * u, headT + 0.12 * u, 0.6 * u, 0.1 * u); c.set_source_rgb(*col((214, 172, 132))); c.fill()

# ---- scenes ----
def s01_bg(c):
    harbour_day(c)
    board(c, 90, 430, 900, 760, [("PORT SOLACE - RULE #12", 80, 54, (120, 34, 30)), ("FINISHING", 240, 120, (25, 25, 28)), ("THE LAST CHIP", 390, 120, (25, 25, 28)), ("IS ILLEGAL", 560, 130, (196, 38, 34))])
def s02_dyn(c, t, T, st):
    up = ease((t - 1.2) / 1.0)
    kevin(c, 780, 1000 - 250 * up, 360, eyes="big", mouth="smile", t=t)
    c.rectangle(560, 920, 440, 380); shaded(c, (190, 196, 200), 560, 1000)
    text_center(c, "KEVIN", 780, 1150, 90, (196, 38, 34))
    puff(c, 780, 700, t, .3)
def s03_dyn(c, t, T, st):
    kevin(c, 780, 760, 360, eyes="open", mouth="flat", look=-1, t=t)
    c.rectangle(560, 920, 440, 380); shaded(c, (190, 196, 200), 560, 1000)
    tray(c, 300, 1300, 200, n=1, glow=0.5 + 0.5 * math.sin(t * 4))
def s04_dyn(c, t, T, st):
    half = t > T * 0.5
    kevin(c, 540 + (8 * math.sin(t * 50) if half else 0), 1250, 560, eyes="angry" if half else "happy", mouth="open" if half else "smile", fire=0.8 if half else 0, t=t)
    if not half: bubble(c, 540, 300, "PRRRRR...", 110, tail=(1, 1))
    else:
        c.rectangle(0, 0, W, H); c.set_source_rgba(1, .3, 0, .12); c.fill()
def s05_bg(c): town_bg(c)
def s05_dyn(c, t, T, st):
    k = min(2, int(t / (T / 3)))
    if k == 0:
        for i, x in enumerate((260, 760)):
            figure(c, x, 1880, 900, coat=(240, 200, 40), pants=(40, 50, 70), hood=False, hat=("bucket", (240, 200, 40)), eyes="narrow", mouth="tight")
            tray(c, x + 150, 1500, 90, n=1)
    elif k == 1:
        for i, x in enumerate((260, 760)):
            figure(c, x, 1880, 900, coat=(240, 240, 245), pants=(240, 240, 245), hood=False, hair=(160, 160, 170), bun=True, eyes="narrow", mouth="tight")
            tray(c, x + 150, 1500, 90, n=1)
    else:
        figure(c, 540, 1880, 1200, coat=(20, 20, 24), pants=(20, 20, 24), hood=False, hair=(220, 220, 220), eyes="narrow", mouth="tight")
        u = 1200 / 2.85; ty = 1880 - 2.1 * u
        for sg in (-1, 1): c.move_to(540, ty); c.line_to(540 + sg * 0.12 * u, ty - 0.07 * u); c.line_to(540 + sg * 0.12 * u, ty + 0.07 * u); c.close_path(); c.set_source_rgb(.05, .05, .05); c.fill()
        c.new_path(); c.arc(540, ty + 0.1 * u, 0.32 * u, 0.15 * math.pi, 0.85 * math.pi); c.set_source_rgb(*col((230, 190, 60))); c.set_line_width(0.05 * u); c.stroke()
        c.new_path(); c.arc(540, ty + 0.45 * u, 0.09 * u, 0, 2 * math.pi); c.set_source_rgb(*col((240, 200, 70))); c.fill()
        tray(c, 780, 1400, 120, n=1)
def s06_bg(c):
    vgrad(c, 0, H, (60, 40, 50), (20, 14, 18))
    c.rectangle(0, 1400, W, 520); shaded(c, (110, 30, 40), 0, W, 0.8, edge=False)
    text_center(c, "THE CHIP MUSEUM", 540, 260, 100, (255, 214, 80))
def s06_dyn(c, t, T, st):
    c.rectangle(390, 1000, 300, 400); shaded(c, (60, 50, 50), 390, 690)
    c.rectangle(420, 600, 240, 400); c.set_source_rgba(.7, .9, 1, .25); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .6); c.set_line_width(4); c.stroke()
    chip(c, 540, 820, 220, ang=0.2)
    c.new_path(); c.arc(540, 820, 180, 0, 2 * math.pi); c.set_source_rgba(1, .9, .5, .15 + .1 * math.sin(t * 3)); c.fill()
    for i, x in enumerate((80, 220, 860, 1000)):
        figure(c, x, 1900, 560, coat=[(90, 60, 110), (60, 100, 120), (150, 120, 60), (120, 60, 60)][i], hood=False, hair=(60, 60, 60), eyes="wide", mouth="o", view="front")
def barry_room(c):
    vgrad(c, 0, 1350, (230, 210, 180), (200, 180, 150)); c.rectangle(0, 1350, W, 570); shaded(c, (130, 90, 60), 0, W, 0.8, edge=False)
    c.rectangle(640, 300, 300, 360); c.set_source_rgb(*col((90, 60, 40))); c.fill(); c.rectangle(660, 320, 260, 320); c.set_source_rgb(*col((250, 220, 180))); c.fill()
    text_center(c, "BARRY", 790, 510, 80, (170, 80, 30))
def s07_dyn(c, t, T, st): barry(c, 420, 1880 - 4 * abs(math.sin(t * 3)), 1150, eyes="happy", mouth="grin")
def s08_dyn(c, t, T, st):
    k = min(3, int(t / (T / 4)))
    barry(c, 380, 1880, 1150, eyes="happy", mouth="shout" if int(t * 6) % 2 else "grin", armR=110)
    x, y = 720, 1050
    if k == 0: chip(c, x, y, 220, 0.4)
    elif k == 1:
        c.new_path(); c.save(); c.translate(x, y); c.scale(1, .7); c.arc(0, 0, 90, 0, 2 * math.pi); c.restore(); shaded(c, (230, 180, 80), x - 90, x + 90)
    elif k == 2: rrect(c, x - 130, y - 50, 260, 100, 40); shaded(c, (220, 160, 80), x - 130, x + 130)
    else:
        for j in range(3): c.rectangle(x - 150 + j * 30, y - 80 - j * 110, 300 - j * 60, 110); shaded(c, (250, 246, 240), x - 150, x + 150)
        c.new_path(); c.arc(x, y - 340, 20, 0, 2 * math.pi); c.set_source_rgb(.9, .2, .3); c.fill()
def s09_bg(c): chippy(c)
def s09_dyn(c, t, T, st):
    kevin(c, 780, 760, 360, eyes="open", mouth="flat", look=-1, t=t)
    c.rectangle(560, 920, 440, 380); shaded(c, (190, 196, 200), 560, 1000)
    barry(c, 260, 1900, 1000, eyes="happy", mouth="grin" if int(t * 4) % 2 else "o", armR=120)
    tray(c, 300, 1350, 200, n=max(1, 8 - int(t / T * 8)))
def s10_dyn(c, t, T, st):
    tray(c, 540, 1400, 420, n=1, glow=1.0)
    kevin(c, 540, 1000, 280, eyes="open", mouth="flat", look=0, t=t) if False else None
    for sg in (-1, 1):
        c.new_path(); c.arc(780 + sg * 110, 840, 80, 0, 2 * math.pi); c.set_source_rgb(1, 1, .95); c.fill()
        c.new_path(); c.arc(780 + sg * 110, 860, 42, 0, 2 * math.pi); c.set_source_rgb(.05, .05, .05); c.fill()
def s11_dyn(c, t, T, st):
    p = ease(t / (T * 0.8))
    barry(c, 540, 2700, 2400, eyes="closed" if p > 0.7 else "open", mouth="o" if p < 0.7 else "grin", brows="raised")
    u = 2400 / 2.85; my = 2700 - 2.85 * u + 0.46 * u
    if p < 0.95: chip(c, 540, 1500 - (1500 - my) * p, 220 * (1 - 0.3 * p), ang=1.4)
def s12_dyn(c, t, T, st):
    sh = 10 * math.sin(t * 50)
    kevin(c, 760 + sh, 1150, 480, eyes="angry", mouth="open", fire=1.0, t=t, wings=1.0)
    c.rectangle(0, 0, W, H); c.set_source_rgba(1, .35, 0, .18); c.fill()
    barry(c, 250, 1900, 900, eyes="wide", mouth="o", brows=None if t < T * 0.5 else None)
    if t > T * 0.5:
        brows_gone(c, 250, 1900, 900)
        p = (t - T * 0.5) / (T * 0.5)
        for sg in (-1, 1):
            bx, by = 250 + sg * 40 + 300 * p * sg, 1100 - 600 * p
            rrect(c, bx - 30, by - 8, 60, 16, 8); c.set_source_rgb(.2, .15, .1); c.fill()
def s13_dyn(c, t, T, st):
    p = ease(t / T)
    barry(c, 380, 1900, 1100, eyes="wide", mouth="o", armL=40, armR=40)
    brows_gone(c, 380, 1900, 1100)
    kx = 800 - 420 * p; ky = 1000 + 580 * p - 250 * math.sin(p * math.pi)
    kevin(c, kx, ky, 300 - 60 * p, eyes="happy" if p > 0.8 else "big", mouth="smile", t=t, wings=1 - p)
def s14_dyn(c, t, T, st):
    barry(c, 380, 1900, 1100, eyes="happy", mouth="smile", armL=30, armR=30)
    brows_gone(c, 380, 1900, 1100)
    kevin(c, 380, 1580, 240, eyes="happy", mouth="smile", t=t)
    for k in range(3):
        ph = (t * 0.5 + k / 3) % 1
        c.new_path(); c.arc(600 + 60 * k, 900 - 300 * ph, 22, 0, 2 * math.pi); c.set_source_rgba(.95, .3, .45, 1 - ph); c.fill()
def s15_bg(c): barry_room(c)
def s15_dyn(c, t, T, st):
    c.rectangle(200, 1450, 680, 50); shaded(c, (120, 80, 50), 200, 880)
    barry(c, 280, 1900, 900, eyes="happy", mouth="smile", armR=70)
    brows_gone(c, 280, 1900, 900)
    kevin(c, 780, 1450, 280, eyes="narrow" if False else "open", mouth="smile", look=-1, t=t)
    tray(c, 540, 1430, 130, n=1, glow=0.6)
def s16_bg(c): chippy(c, fryer=False, salad=True)
def s16_dyn(c, t, T, st):
    for k in range(4):
        c.new_path(); c.arc(300 + k * 160, 1260, 60, math.pi, 2 * math.pi); c.set_source_rgb(*col((90, 170, 70))); c.fill()
    gull(c, 820, 1700, 1.0, facing=-1, hat=False, eye="angry")
    for k in range(3):
        x = 80 + ((t * 30 + k * 400) % 1200)
        c.new_path(); c.arc(x, 1700, 30, 0, 2 * math.pi); c.set_source_rgba(.6, .55, .4, .4); c.fill()

S = {
 "r12_01": lambda: scene(s01_bg, None, z=(1.0, 1.06, 540, 900), rain=0.2, fog=0.1),
 "r12_02": lambda: scene(chippy, s02_dyn, z=(1.0, 1.05, 760, 900), rain=0, fog=0),
 "r12_03": lambda: scene(chippy, s03_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r12_04": lambda: scene(chippy, s04_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r12_05": lambda: scene(s05_bg, s05_dyn, z=(1.0, 1.04, 540, 1200), rain=0.2, fog=0),
 "r12_06": lambda: scene(s06_bg, s06_dyn, z=(1.0, 1.05, 540, 900), rain=0, fog=0),
 "r12_07": lambda: scene(barry_room, s07_dyn, z=(1.0, 1.06, 420, 1000), rain=0, fog=0),
 "r12_08": lambda: scene(barry_room, s08_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r12_09": lambda: scene(s09_bg, s09_dyn, z=(1.0, 1.04, 540, 1100), rain=0, fog=0),
 "r12_10": lambda: scene(chippy, s10_dyn, z=(1.0, 1.1, 540, 1300), rain=0, fog=0),
 "r12_11": lambda: scene(chippy, s11_dyn, z=(1.0, 1.0, 540, 960), rain=0, fog=0),
 "r12_12": lambda: scene(chippy, s12_dyn, z=(1.0, 1.0, 540, 960), rain=0, fog=0),
 "r12_13": lambda: scene(chippy, s13_dyn, z=(1.0, 1.0, 540, 960), rain=0, fog=0),
 "r12_14": lambda: scene(chippy, s14_dyn, z=(1.0, 1.05, 380, 1300), rain=0, fog=0),
 "r12_15": lambda: scene(s15_bg, s15_dyn, z=(1.0, 1.04, 540, 1300), rain=0, fog=0),
 "r12_16": lambda: scene(s16_bg, s16_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r12_17": lambda: endcard("RULE #12", ["NEVER FINISH THE LAST CHIP"]),
}
SOUND = {"rain_default": 0.0, "waves_default": 0.0, "drone": 0.2, "rain": {"r12_01": 0.25, "r12_05": 0.2, "r12_17": 0.5}, "waves": {"r12_01": 0.6, "r12_05": 0.5},
         "hits": [("r12_02", 1.2, 220, 0.35, 2, "boing"), ("r12_04", DUR["r12_04"] * 0.5, 35, 0.6, 1.5, "thud"), ("r12_05", 0.3, 0, 0.3, 0, "whoosh"),
                  ("r12_10", 0.2, 900, 0.15, 6, "bell"), ("r12_11", DUR["r12_11"] * 0.75, 120, 0.4, 2, "boing"), ("r12_12", 0.1, 35, 0.8, 1.5, "thud"),
                  ("r12_12", 0.2, 0, 0.5, 0, "whoosh"), ("r12_13", 0.2, 220, 0.3, 2, "boing"), ("r12_16", 0.4, 0, 0.0, 0, "gull"), ("r12_17", 0.0, 40, 0.4, 2.5, "thud")]}
SCR = {"r12": json.load(open(f"{EP}/scripts_r12.json"))["r12"]}
json.dump(SCR, open(f"{EP}/scripts_r12_caps.json", "w"))
CAPS = CAP.build(EPN, "scripts_r12_caps.json", RED); CAPS.pop("r12_17")

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, name=f"sheet_{EPN}", caps=CAPS, at=(0.3, 0.85))
    else: render_episode(EPN, S, DUR, "Port Solace - Rule 12 - The Last Chip.mp4", SOUND, caps=CAPS)
