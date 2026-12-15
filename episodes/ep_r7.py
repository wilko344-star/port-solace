import sys, json; sys.path.insert(0, "/home/claude/ep")
from kit import *
from ep_r2 import harbour_day
from ep_r3 import street

VO = {k[3:]: v for k, v in json.load(open(f"{EP}/vo3_durations.json")).items() if k.startswith("r7_")}
PAD = {"13": 1.8, "06": 0.6, "07": 0.8, "08": 0.7, "09": 0.8, "11": 0.8, "12": 1.4}
DUR = {f"r7_{k}": VO[k] + PAD.get(k, 0.5) for k in sorted(VO)}

GOLD = (206, 152, 78); CREAM = (240, 222, 186); EAR = (150, 96, 46)
TOURIST = dict(coat=(236, 120, 160), pants=(70, 80, 110), hood=False, hair=(60, 40, 30), hat=("bucket", (240, 180, 200)))

def dog(c, x, y, s, eyes="open", glasses=0.0, tongue=False, wag=0.0, ear=0.0, smug=False):
    c.save(); c.translate(x + 0.5 * s, y - 0.4 * s); c.rotate(-0.6 + wag * 0.5)
    rrect(c, -0.1 * s, -0.7 * s, 0.2 * s, 0.7 * s, 0.1 * s); shaded(c, GOLD, -0.1 * s, 0.1 * s); c.restore()
    rrect(c, x - 0.55 * s, y - 1.4 * s, 1.1 * s, 1.4 * s, 0.35 * s); shaded(c, GOLD, x - .55 * s, x + .55 * s)
    rrect(c, x - 0.3 * s, y - 1.25 * s, 0.6 * s, 0.9 * s, 0.25 * s); shaded(c, CREAM, x - .3 * s, x + .3 * s, edge=False)
    for sg in (-1, 1):
        c.rectangle(x + sg * 0.25 * s - 0.11 * s, y - 0.7 * s, 0.22 * s, 0.66 * s); shaded(c, GOLD, x + sg * .25 * s - .11 * s, x + sg * .25 * s + .11 * s)
        rrect(c, x + sg * 0.25 * s - 0.15 * s, y - 0.14 * s, 0.3 * s, 0.14 * s, 0.06 * s); shaded(c, CREAM, x + sg * .25 * s - .15 * s, x + sg * .25 * s + .15 * s)
    c.rectangle(x - 0.45 * s, y - 1.45 * s, 0.9 * s, 0.1 * s); shaded(c, (200, 40, 40), x - .45 * s, x + .45 * s)
    c.arc(x, y - 1.3 * s, 0.07 * s, 0, 2 * math.pi); shaded(c, (230, 190, 60), x - .07 * s, x + .07 * s)
    for sg in (-1, 1):
        c.save(); c.translate(x + sg * 0.55 * s, y - 2.25 * s); c.rotate(sg * (0.15 + ear))
        rrect(c, -0.15 * s, 0, 0.3 * s, 0.75 * s, 0.13 * s); shaded(c, EAR, -0.15 * s, 0.15 * s); c.restore()
    rrect(c, x - 0.6 * s, y - 2.4 * s, 1.2 * s, 1.0 * s, 0.32 * s); shaded(c, GOLD, x - .6 * s, x + .6 * s)
    rrect(c, x - 0.32 * s, y - 1.9 * s, 0.64 * s, 0.44 * s, 0.18 * s); shaded(c, CREAM, x - .32 * s, x + .32 * s, edge=False)
    rrect(c, x - 0.14 * s, y - 1.92 * s, 0.28 * s, 0.16 * s, 0.07 * s); c.set_source_rgb(.06, .06, .07); c.fill()
    if tongue:
        rrect(c, x - 0.09 * s, y - 1.62 * s, 0.18 * s, 0.28 * s, 0.08 * s); c.set_source_rgb(*col((236, 110, 130))); c.fill()
    c.set_source_rgb(.06, .06, .07); c.set_line_width(0.03 * s)
    c.arc(x - 0.08 * s, y - 1.68 * s, 0.08 * s, 0.1 * math.pi, 0.9 * math.pi); c.stroke()
    c.new_path(); c.arc(x + 0.08 * s, y - 1.68 * s, 0.08 * s, 0.1 * math.pi, 0.9 * math.pi); c.stroke()
    for sg in (-1, 1):
        ex, ey = x + sg * 0.26 * s, y - 2.05 * s
        c.new_path()
        if eyes == "smug" or smug:
            c.set_line_width(0.06 * s); c.move_to(ex - 0.08 * s, ey); c.line_to(ex + 0.08 * s, ey); c.stroke()
            c.set_line_width(0.035 * s); c.move_to(ex - 0.1 * s, ey - (0.16 if sg > 0 else 0.11) * s); c.line_to(ex + 0.1 * s, ey - (0.13 if sg > 0 else 0.11) * s); c.stroke()
        else:
            r = {"open": 0.07, "wide": 0.11, "huge": 0.15}[eyes] * s
            c.arc(ex, ey, r, 0, 2 * math.pi); c.set_source_rgb(.06, .06, .07); c.fill()
            c.set_source_rgb(1, 1, 1); c.arc(ex + 0.3 * r, ey - 0.35 * r, 0.32 * r, 0, 2 * math.pi); c.fill()
            if eyes == "huge": c.arc(ex - 0.35 * r, ey + 0.3 * r, 0.15 * r, 0, 2 * math.pi); c.fill()
            c.set_source_rgb(.06, .06, .07)
    if glasses > 0:
        dy = (1 - glasses) * 0.35 * s
        for sg in (-1, 1):
            rrect(c, x + sg * 0.26 * s - 0.2 * s, y - 2.15 * s + dy, 0.4 * s, 0.24 * s, 0.07 * s); c.set_source_rgb(.04, .04, .05); c.fill()
            c.set_source_rgba(1, 1, 1, .25); c.rectangle(x + sg * 0.26 * s - 0.14 * s, y - 2.12 * s + dy, 0.1 * s, 0.04 * s); c.fill()
        c.set_source_rgb(.04, .04, .05); c.set_line_width(0.04 * s); c.move_to(x - 0.08 * s, y - 2.08 * s + dy); c.line_to(x + 0.08 * s, y - 2.08 * s + dy); c.stroke()

def rays(c, cx, cy, t, colr=(255, 220, 120), a=0.35):
    for k in range(16):
        ang = k * math.pi / 8 + t * 0.3
        c.move_to(cx, cy); c.line_to(cx + 2400 * math.cos(ang - 0.08), cy + 2400 * math.sin(ang - 0.08)); c.line_to(cx + 2400 * math.cos(ang + 0.08), cy + 2400 * math.sin(ang + 0.08)); c.close_path()
        c.set_source_rgba(*col(colr), a); c.fill()

def label(c, text, x=60, y=90):
    c.select_font_face("Anton"); c.set_font_size(80); xb, yb, tw, th, xa, ya = c.text_extents(text)
    c.rectangle(x, y, tw + 60, 120); c.set_source_rgb(*col((20, 20, 24))); c.fill()
    c.move_to(x + 30 - xb, y + 92); c.set_source_rgb(*col((250, 200, 80))); c.show_text(text)

def s01_bg(c):
    harbour_day(c)
    board(c, 90, 480, 900, 720, [("PORT SOLACE", 90, 58, (120, 34, 30)), ("RULE #7", 240, 140, (25, 25, 28)), ("NEVER TELL BISCUIT", 370, 88, (25, 25, 28)),
                                ("HE'S A", 480, 80, (25, 25, 28)), ("GOOD BOY", 640, 150, (196, 38, 34))])
def s01_dyn(c, t, T, st): dog(c, 820, 1820, 230, wag=math.sin(t * 6))

def s03_bg(c): street(c)
def s03_dyn(c, t, T, st):
    for k in range(3):
        x = (-200 + 600 * k + t * 260) % 1500 - 200
        figure(c, x, 1800 - 5 * abs(math.sin(t * 7 + k)), 900, coat=[(90, 60, 110), (60, 100, 120), (150, 120, 60)][k], hood=True, view="back", step=math.sin(t * 7 + k))
    dog(c, 540, 1880, 260, eyes="open", wag=0.3 * math.sin(t * 3))

def s04_bg(c):
    vgrad(c, 0, H, (120, 128, 136), (90, 96, 104))
    c.rectangle(180, 220, 720, 300); c.set_source_rgb(*col((246, 244, 236))); c.fill_preserve(); c.set_source_rgb(.2, .2, .2); c.set_line_width(6); c.stroke()
    text_center(c, "OFFICIAL RATING", 540, 320, 64, (60, 60, 60)); text_center(c, "6/10", 540, 480, 150, (196, 38, 34))
def s04_dyn(c, t, T, st): dog(c, 540, 1900, 520, eyes="open", wag=0.2 * math.sin(t * 2))

def s05_bg(c): harbour_day(c)
def s05_dyn(c, t, T, st):
    reach = ease(t / (T * 0.5))
    figure(c, 300, 1900, 1100, **TOURIST, eyes="happy", mouth="smile", armR=20 + 50 * reach)
    dog(c, 760, 1900, 330, eyes="open", wag=reach * math.sin(t * 9), ear=0.1 * reach * math.sin(t * 11))

def s06_dyn(c, t, T, st):
    figure(c, 300, 1900, 1100, **TOURIST, eyes="happy", mouth="grin", armR=70)
    v = VO["06"]; e = "open" if t < v * 0.35 else ("wide" if t < v * 0.7 else "huge")
    dog(c, 760, 1900, 330, eyes=e, wag=math.sin(t * 12), tongue=t > v * 0.7)
    if t < v * 0.45: bubble(c, 540, 330, "WHO'S A GOOD BOY?", 80, tail=(-1, 1))
    else: bubble(c, 540, 330, "YOU ARE!", 110, tail=(-1, 1))

def s07_dyn(c, t, T, st):
    rays(c, 540, 900, t, a=0.25 * ease(t / 0.8))
    dog(c, 540, 2300, 820, eyes="huge", ear=-0.25 * ease(t / 0.8))

def s08_bg(c): street(c)
def s08_dyn(c, t, T, st):
    g = ease((t - VO["08"] * 0.45) / 0.4)
    dog(c, 540, 1880, 420, eyes="open" if g < 0.5 else "smug", glasses=g, wag=0.4 * math.sin(t * 5))
    label(c, "TUESDAY", 60, 700)

def s09_bg(c):
    vgrad(c, 0, H, (240, 190, 200), (200, 150, 120))
    text_center(c, "BISCUIT", 540, 300, 190, (60, 30, 30))
    text_center(c, "GOOD BOY.", 540, 430, 96, (140, 40, 50)); text_center(c, "THE FRAGRANCE", 540, 520, 64, (90, 50, 50))
def s09_dyn(c, t, T, st):
    rays(c, 540, 1100, t, colr=(255, 240, 220), a=0.25)
    dog(c, 380, 1900, 360, eyes="smug", glasses=1.0)
    bx, by = 800, 1750
    rrect(c, bx - 140, by - 400, 280, 400, 50); shaded(c, (240, 200, 120), bx - 140, bx + 140)
    c.rectangle(bx - 50, by - 500, 100, 110); shaded(c, (40, 30, 30), bx - 50, bx + 50)
    c.rectangle(bx - 110, by - 280, 220, 120); c.set_source_rgb(1, 1, 1); c.fill(); text_center(c, "BISCUIT", bx, by - 195, 56, (60, 30, 30))
    label(c, "FRIDAY", 60, 600)

def s10_bg(c): street(c)
def s10_dyn(c, t, T, st):
    bx = -750 + 520 * ease(t / T)
    rrect(c, bx, 900, 1500, 760, 50); shaded(c, (210, 50, 44), bx, bx + 1500)
    for k in range(6): c.rectangle(bx + 60 + k * 230, 960, 180, 200); c.set_source_rgb(*col((40, 50, 60))); c.fill()
    for k in (250, 1200): c.arc(bx + k, 1670, 110, 0, 2 * math.pi); c.set_source_rgb(.08, .08, .08); c.fill()
    c.rectangle(bx + 300, 1220, 900, 380); c.set_source_rgb(*col((240, 200, 210))); c.fill()
    c.save(); c.rectangle(bx + 300, 1220, 900, 380); c.clip()
    dog(c, bx + 470, 1700, 180, eyes="smug", glasses=1.0); c.restore()
    c.select_font_face("Anton"); c.set_font_size(110); c.move_to(bx + 640, 1420); c.set_source_rgb(*col((60, 30, 30))); c.show_text("GOOD BOY.")
    c.set_font_size(56); c.move_to(bx + 650, 1520); c.show_text("THE FRAGRANCE")

def s11_dyn(c, t, T, st):
    p = ease(t / (T * 0.6))
    dog(c, 540, 1900 + 300 * p, 380 + 260 * p, eyes="smug", glasses=1.0, wag=0.3 * math.sin(t * 4))
    if t > T * 0.45: bubble(c, 540, 300, "SAY IT AGAIN.", 110, tail=(1, 1))

def s12_dyn(c, t, T, st):
    g = 1 - ease((t - 0.2) / 0.5)
    dog(c, 540, 2500, 900, eyes="huge", glasses=g)
    if t > 1.0: bubble(c, 540, 300, "...PLEASE?", 110, tail=(1, 1))

S = {
 "r7_01": lambda: scene(s01_bg, s01_dyn, z=(1.0, 1.06, 540, 850), rain=0.3, fog=0.1),
 "r7_02": lambda: scene(s01_bg, s01_dyn, z=(1.3, 1.5, 540, 950), rain=0.3, fog=0.1),
 "r7_03": lambda: scene(s03_bg, s03_dyn, z=(1.0, 1.04, 540, 1200), rain=0.9, fog=0.2),
 "r7_04": lambda: scene(s04_bg, s04_dyn, z=(1.0, 1.06, 540, 900), rain=0.3, fog=0.0),
 "r7_05": lambda: scene(s05_bg, s05_dyn, z=(1.0, 1.05, 600, 1200), rain=0.3, fog=0.1),
 "r7_06": lambda: scene(s05_bg, s06_dyn, z=(1.0, 1.08, 700, 1200), rain=0.3, fog=0.0),
 "r7_07": lambda: scene(lambda c: vgrad(c, 0, H, (90, 70, 110), (40, 30, 60)), s07_dyn, z=(1.0, 1.15, 540, 900), rain=0, fog=0),
 "r7_08": lambda: scene(s08_bg, s08_dyn, z=(1.0, 1.06, 540, 1200), rain=0.6, fog=0.1),
 "r7_09": lambda: scene(s09_bg, s09_dyn, z=(1.0, 1.05, 540, 1000), rain=0, fog=0),
 "r7_10": lambda: scene(s10_bg, s10_dyn, z=(1.0, 1.0, 540, 960), rain=0.7, fog=0.1),
 "r7_11": lambda: scene(lambda c: street(c), s11_dyn, z=(1.0, 1.0, 540, 960), rain=0.6, fog=0.1),
 "r7_12": lambda: scene(lambda c: vgrad(c, 0, H, (110, 118, 128), (70, 76, 86)), s12_dyn, z=(1.0, 1.06, 540, 900), rain=0.4, fog=0),
 "r7_13": lambda: endcard("RULE #7", ["NEVER TELL BISCUIT", "HE'S A GOOD BOY"]),
}
SOUND = {"rain_default": 0.4, "waves_default": 0.4, "drone": 0.25, "rain": {"r7_03": 0.9, "r7_07": 0, "r7_09": 0, "r7_13": 0.5},
         "waves": {"r7_03": 0, "r7_07": 0, "r7_08": 0, "r7_09": 0, "r7_10": 0, "r7_11": 0, "r7_12": 0},
         "hits": [("r7_04", 0.3, 300, 0.2, 2, "boing"), ("r7_07", 0.05, 523, 0.25, 0.8, "bell"), ("r7_07", 0.35, 659, 0.25, 0.8, "bell"),
                  ("r7_07", 0.65, 784, 0.25, 0.8, "bell"), ("r7_08", VO["08"] * 0.45, 1047, 0.25, 2, "bell"), ("r7_09", 0.1, 880, 0.2, 1, "bell"),
                  ("r7_10", 0.1, 0, 0.35, 0, "whoosh"), ("r7_12", 1.0, 200, 0.25, 2, "boing"), ("r7_13", 0.0, 40, 0.4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, name="sheet_r7")
    else: render_episode("r7", S, DUR, "Port Solace - Rule 7 - Good Boy.mp4", SOUND)
