"""After Dark - The Answerphone. House-sitting Gran's house over New Year. At 3:03 every night her old answerphone takes a call: "Is she in bed yet?" Unplugged and shut in a drawer, it still rings. "I'm not ringing from outside." Then the same voice, from the top of the stairs."""
import sys, json; sys.path.insert(0, "/home/claude/ep")
import ep_n9, ep_n13
from ep_n11 import *

EPN = "n22"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = dict(json.load(open(f"{EP}/scripts_{EPN}.json"))[EPN])
CAPT["04"] = "Nobody spoke. Just breathing... and rain. Then a voice, very quiet. “Is she in bed yet?”"
CAPT["05"] = "In the morning I rang Gran. She laughed. “Wrong number, love. Nobody rings me.”"
CAPT["06"] = "The second night. 3:03. “Is that the landing light? Is that you?”"
CAPT["03"] = "The first night, at 3:03, the phone rang. I let it go to the machine."
CAPT["09"] = "At 3:03... the drawer started to ring."
CAPT["11"] = "“Don't keep looking at the window, love.”"
CAPT["12"] = "“I'm not ringing from outside.”"
CAPT["14"] = "And from the top of the stairs, very quietly... someone said, “Is she in bed yet?”"
ep_n9.CAPT.clear(); ep_n9.CAPT.update(CAPT)          # mk() reads its captions from ep_n9
PAD = {"01": .5, "02": .7, "03": .9, "04": 1.1, "05": .8, "06": 1.0, "07": 1.0, "08": .7, "09": 1.0, "10": .9, "11": .9, "12": 1.2, "13": 1.1, "14": 3.0}
DUR = {"n22_00": 2.8}
for k in sorted(CAPT): DUR[f"n22_{k}"] = VO[f"n22_{k}"] + PAD.get(k, .35)
DUR["n22_99"] = 3.6

LEDR = (240, 40, 44); PLAST = (40, 42, 44); CREAM = (150, 142, 124); WARM = (255, 206, 140); WOODK = (56, 44, 34)
TAPE = (70, 46, 34); MOONC = (200, 214, 206); SIL = (6, 8, 9); PALE = (214, 255, 236)
clock = ep_n13.clock

def fit_text(c, txt, x, y, size, maxw, colr=(236, 242, 240), a=1.0, bold=True):
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size); xb, yb, tw, th, xa, ya = c.text_extents(txt)
    if tw > maxw: size *= maxw / tw; c.set_font_size(size); xb, yb, tw, th, xa, ya = c.text_extents(txt)
    c.set_source_rgba(*col(colr), a); c.move_to(x - tw / 2 - xb, y); c.show_text(txt); c.new_path()

# ---------- props ----------
def machine(c, cx, cy, s, t, led=1, disp="0", reels=0.0, label=None, L=1.0):
    """Gran's old answerphone: tape window with two reels, a red display, a red light and buttons. 640 x 300 at s=1."""
    w, h = 640 * s, 300 * s; x0, y0 = cx - w / 2, cy - h / 2
    oval(c, cx, y0 + h + 6 * s, w * .52, 22 * s, (0, 0, 0), .5)
    rrect(c, x0, y0, w, h, 26 * s); c.set_source_rgb(*col(PLAST, L)); c.fill()
    rrect(c, x0, y0, w, 40 * s, 20 * s); c.set_source_rgb(*col((58, 60, 62), L)); c.fill()
    # tape window
    wx, wy, ww, wh = x0 + 40 * s, y0 + 70 * s, 300 * s, 140 * s
    rrect(c, wx, wy, ww, wh, 14 * s); c.set_source_rgb(*col((14, 16, 17))); c.fill()
    c.rectangle(wx + 30 * s, wy + 50 * s, ww - 60 * s, 46 * s); c.set_source_rgb(*col(TAPE, L * .8)); c.fill()
    for k, rx in enumerate((wx + 85 * s, wx + 215 * s)):
        dot(c, rx, wy + 72 * s, 44 * s, (196, 190, 176), L); dot(c, rx, wy + 72 * s, 16 * s, (20, 20, 20))
        a0 = t * reels * 4 + k
        c.set_source_rgb(*col((196, 190, 176), L)); c.set_line_width(7 * s)
        for j in range(3):
            a = a0 + j * 2 * math.pi / 3
            c.move_to(rx + 6 * s * math.cos(a), wy + 72 * s + 6 * s * math.sin(a)); c.line_to(rx + 17 * s * math.cos(a), wy + 72 * s + 17 * s * math.sin(a)); c.stroke()
    g = cairo.LinearGradient(wx, wy, wx + ww, wy + wh); g.add_color_stop_rgba(0, 1, 1, 1, .1); g.add_color_stop_rgba(.5, 1, 1, 1, 0); c.set_source(g)
    rrect(c, wx, wy, ww, wh, 14 * s); c.fill()
    # display
    dx, dy = x0 + 380 * s, y0 + 70 * s
    rrect(c, dx, dy, 210 * s, 96 * s, 10 * s); c.set_source_rgb(*col((10, 4, 4))); c.fill()
    fit_text(c, disp, dx + 105 * s, dy + 72 * s, 64 * s, 180 * s, LEDR, .95)
    glow(c, dx + 105 * s, dy + 48 * s, 140 * s, .2, LEDR)
    # the red light
    on = 1.0 if led == 1 else ((1.0 if int(t * 2.4) % 2 == 0 else .12) if led == 2 else 0.0)
    lx, ly = x0 + 485 * s, y0 + 200 * s
    dot(c, lx, ly, 13 * s, (60, 10, 10));
    if on: dot(c, lx, ly, 11 * s, LEDR, on); glow(c, lx, ly, 120 * s, .7 * on, LEDR)
    # buttons
    for k, b in enumerate(("PLAY", "STOP", "ERASE")):
        bx = x0 + 60 * s + k * 100 * s
        rrect(c, bx, y0 + 232 * s, 84 * s, 40 * s, 8 * s); c.set_source_rgb(*col((70, 72, 74), L)); c.fill()
        fit_text(c, b, bx + 42 * s, y0 + 259 * s, 18 * s, 74 * s, (200, 204, 204), .9)
    if label:
        fit_text(c, label, cx, y0 - 30 * s, 36 * s, w, LEDR, .9)

def telephone(c, x, y, s, ring=0.0, t=0.0, L=1.0):
    """Gran's cream phone with the handset on top; ring > 0 makes it jump and ring."""
    j = ring * 6 * s * math.sin(t * 60) if int(t * 2.5) % 2 == 0 else 0
    oval(c, x, y + 10 * s, 200 * s, 20 * s, (0, 0, 0), .5)
    poly(c, [(x - 180 * s, y), (x + 180 * s, y), (x + 130 * s, y - 170 * s), (x - 130 * s, y - 170 * s)], CREAM, L)
    for r in range(4):
        for k in range(3): dot(c, x - 50 * s + k * 50 * s, y - 120 * s + r * 30 * s, 9 * s, (90, 84, 74), L)
    hy = y - 190 * s + j
    c.set_source_rgb(*col((170, 162, 142), L)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(40 * s)
    c.move_to(x - 150 * s, hy + 10 * s); c.curve_to(x - 80 * s, hy - 30 * s, x + 80 * s, hy - 30 * s, x + 150 * s, hy + 10 * s); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    for sg in (-1, 1): oval(c, x + sg * 150 * s, hy + 16 * s, 46 * s, 28 * s, (170, 162, 142), L)
    if ring and int(t * 2.5) % 2 == 0:
        for k in range(3):
            r = (60 + k * 40) * s
            c.new_path(); c.set_source_rgba(*col((230, 230, 220)), .5 - k * .12); c.set_line_width(6 * s)
            c.arc(x, hy - 20 * s, r, math.pi * 1.15, math.pi * 1.85); c.stroke(); c.new_path()

def cat(c, x, y, s, up=0.0, eye=0.0):
    """The cat sitting, side view facing left; up tilts its head to the ceiling."""
    k = SIL
    oval(c, x, y - 90 * s, 70 * s, 100 * s, k)
    oval(c, x + 30 * s, y - 20 * s, 80 * s, 40 * s, k)
    c.set_source_rgb(*col(k)); c.set_line_width(18 * s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x + 90 * s, y - 20 * s); c.curve_to(x + 170 * s, y - 20 * s, x + 170 * s, y - 120 * s, x + 130 * s, y - 150 * s); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    hx, hy = x - 30 * s - 10 * s * up, y - 200 * s - 20 * s * up
    c.save(); c.translate(hx, hy); c.rotate(-.5 * up)
    oval(c, 0, 0, 52 * s, 46 * s, k)
    poly(c, [(-44 * s, -20 * s), (-34 * s, -78 * s), (-10 * s, -38 * s)], k); poly(c, [(10 * s, -40 * s), (34 * s, -80 * s), (44 * s, -20 * s)], k)
    if eye: oval(c, -24 * s, -4 * s, 9 * s, 6 * s, (200, 220, 120), eye); glow(c, -24 * s, -4 * s, 40 * s, .4 * eye, (200, 220, 120))
    c.restore()

# ---------- places ----------
def night_sky(c, y1=1150):
    vgrad(c, 0, y1, (8, 14, 18), (26, 40, 44))
    rng = np.random.default_rng(5)
    for k in range(70): dot(c, rng.uniform(0, W), rng.uniform(0, y1 * .6), rng.uniform(1, 2.4), MOONC, rng.uniform(.1, .5))

def gran_house(c, lit=1.0):
    night_sky(c, 1350)
    ep_n9.moon(c, 830, 300, 50)
    for x, w, h in ((-80, 280, 520), (860, 300, 560)):
        poly(c, [(x, 1350), (x, 1350 - h), (x + w / 2, 1350 - h - 150), (x + w, 1350 - h), (x + w, 1350)], (10, 13, 15))
    poly(c, [(200, 1350), (200, 720), (540, 500), (880, 720), (880, 1350)], (16, 20, 22))          # Gran's house
    c.rectangle(700, 520, 60, 140); c.set_source_rgb(*col((14, 18, 20))); c.fill()                    # chimney
    for wx, wy in ((280, 800), (600, 800)): c.rectangle(wx, wy, 200, 170); c.set_source_rgb(*col((6, 8, 9))); c.fill()
    c.rectangle(280, 1060, 200, 170); c.set_source_rgb(*col(WARM, .7 * lit)); c.fill()                 # front room, lit
    glow(c, 380, 1140, 300, .35 * lit, WARM)
    c.rectangle(376, 1060, 8, 170); c.rectangle(280, 1140, 200, 8); c.set_source_rgb(*col((16, 20, 22))); c.fill()
    cat(c, 330, 1232, .45)                                                                            # the cat in the window
    c.rectangle(600, 1080, 130, 270); c.set_source_rgb(*col((10, 12, 13))); c.fill()                   # front door
    c.rectangle(0, 1350, W, H); c.set_source_rgb(*col((12, 14, 15))); c.fill()
    poly(c, [(600, 1350), (730, 1350), (820, 1520), (520, 1520)], (20, 22, 23))

def hall_table(c, L=1.0):
    """Close on the hall table, flowery wallpaper behind."""
    vgrad(c, 0, H, (22, 26, 26), (10, 12, 13))
    rng = np.random.default_rng(3)
    for r in range(9):
        for k in range(6):
            x = 90 + k * 180 + (90 if r % 2 else 0); y = 80 + r * 130
            for p in range(5): dot(c, x + 16 * math.cos(p * 1.26), y + 16 * math.sin(p * 1.26), 10, (60, 70, 66), .25 * L)
    rrect(c, 0, 1150, W, 800, 6); shaded(c, WOODK, 0, W, .9 * L)
    c.rectangle(0, 1150, W, 22); c.set_source_rgb(*col((84, 64, 48), L)); c.fill()

def kitchen(c, L=1.0, drawer=0.0):
    """Gran's kitchen at night: the window over the sink, the cooker clock, the drawer."""
    vgrad(c, 0, H, (16, 20, 21), (8, 10, 11))
    for k in range(10): c.rectangle(0, 300 + k * 64, W, 2); c.set_source_rgba(1, 1, 1, .03); c.fill()        # tiles
    c.rectangle(560, 220, 440, 520); c.set_source_rgb(*col((46, 50, 50), L)); c.fill()                       # window frame
    c.rectangle(584, 244, 392, 472); c.set_source_rgb(*col((4, 6, 8))); c.fill()                               # black glass
    c.rectangle(776, 244, 8, 472); c.rectangle(584, 476, 392, 8); c.set_source_rgb(*col((46, 50, 50), L)); c.fill()
    rng = np.random.default_rng(8)
    for k in range(26):
        x = rng.uniform(590, 970); y = rng.uniform(250, 690); c.rectangle(x, y, 2, rng.uniform(20, 60)); c.set_source_rgba(*col(MOONC), .12); c.fill()
    c.rectangle(0, 860, W, 50); c.set_source_rgb(*col((60, 62, 60), L)); c.fill()                              # worktop
    c.rectangle(0, 910, W, 640); c.set_source_rgb(*col((28, 34, 34), L)); c.fill()                              # cupboards
    for x in (0, 360, 720): c.rectangle(x + 8, 1080, 344, 460); c.set_source_rgb(*col((34, 40, 40), L)); c.fill()
    for x in (180, 540, 900): rrect(c, x - 40, 1110, 80, 14, 6); c.set_source_rgb(*col((110, 110, 104), L)); c.fill()
    for x in (0, 360, 720): c.rectangle(x + 8, 920, 344, 150); c.set_source_rgb(*col((38, 44, 44), L)); c.fill()   # drawers
    for x in (180, 900): rrect(c, x - 50, 980, 100, 14, 6); c.set_source_rgb(*col((110, 110, 104), L)); c.fill()
    c.rectangle(0, 1550, W, 400); c.set_source_rgb(*col((20, 22, 22))); c.fill()                              # floor
    for k in range(9): c.rectangle(k * 130, 1550, 2, 400); c.set_source_rgba(0, 0, 0, .3); c.fill()
    # the plug, pulled out, lying on the worktop under the socket
    rrect(c, 120, 720, 120, 120, 10); c.set_source_rgb(*col((150, 150, 144), L * .8)); c.fill()
    for dx in (-22, 22): c.rectangle(180 + dx - 5, 760, 10, 26); c.set_source_rgb(*col((30, 30, 30))); c.fill()
    rrect(c, 300, 820, 70, 40, 8); c.set_source_rgb(*col((36, 36, 36), L)); c.fill()
    c.set_source_rgb(*col((36, 36, 36), L)); c.set_line_width(8); c.move_to(370, 846); c.curve_to(440, 850, 470, 880, 540, 880); c.stroke()

def middle_drawer(c, op, t, ring=0.0, led=0, gapdark=True):
    """The middle drawer: open by op (0..1). Inside, the answerphone."""
    rattle = ring * 5 * math.sin(t * 70) if int(t * 2.5) % 2 == 0 else 0
    dx = 540 + rattle; oy = 920 + 110 * op
    if op > 0.01:
        c.rectangle(368, 910, 344, oy - 910 + 6); c.set_source_rgb(*col((6, 7, 8))); c.fill()                # the dark inside
        c.save(); c.rectangle(368, 910, 344, oy - 910); c.clip()
        machine(c, dx, 880 + 140 * op, .48, t, led=led, disp="1" if led == 2 else "0", L=.8)
        c.restore()
    c.rectangle(dx - 172, oy, 344, 150); c.set_source_rgb(*col((38, 44, 44))); c.fill()
    rrect(c, dx - 50, oy + 60, 100, 14, 6); c.set_source_rgb(*col((110, 110, 104))); c.fill()
    if ring and int(t * 2.5) % 2 == 0:
        for k in range(3):
            r = 120 + k * 50
            c.new_path(); c.set_source_rgba(*col((230, 230, 220)), .45 - k * .12); c.set_line_width(6)
            c.arc(dx, oy + 60, r, math.pi * 1.2, math.pi * 1.8); c.stroke(); c.new_path()

def landing_light(c, a):
    poly(c, [(0, 160), (300, 160), (300, 420), (0, 420)], WARM, .35 * a)
    glow(c, 160, 230, 360, .55 * a, WARM)
    c.rectangle(150, 0, 4, 200); c.set_source_rgb(*col((30, 30, 30))); c.fill(); dot(c, 152, 210, 18, (255, 236, 200), a)

def stairs_lit(c, a=1.0):
    ep_n13.stairs_bg(c)
    c.rectangle(0, 0, 330, 320); c.set_source_rgb(*col((10, 11, 12))); c.fill()                          # the landing at the top
    if a: landing_light(c, a)

def figure_top(c, a, t, eye=0.0):
    """A tall thin shape at the top of the stairs, holding an old phone receiver to its ear."""
    x, y = 190, 300
    c.push_group()
    oval(c, x, y - 40, 60, 74, SIL)
    poly(c, [(x - 60, y + 20), (x + 60, y + 20), (x + 80, y + 460), (x - 80, y + 460)], SIL)
    c.set_source_rgb(*col(SIL)); c.set_line_width(26); c.move_to(x + 56, y + 40); c.line_to(x + 90, y - 30); c.stroke()
    oval(c, x + 70, y - 70, 18, 46, (40, 38, 34), 1, .4)                                                 # the receiver
    c.set_source_rgb(*col((40, 38, 34))); c.set_line_width(4)
    c.move_to(x + 90, y - 30)
    for k in range(10): c.line_to(x + 96 + (8 if k % 2 else -8), y + k * 26)
    c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(a)
    if eye:
        for sg in (-1, 1):
            oval(c, x + sg * 22, y - 46, 11, 7, PALE, eye); glow(c, x + sg * 22, y - 46, 70, .8 * eye, (120, 230, 200))

# ---------- the mobile (call to Gran) ----------
def call_screen(c, w, h, t):
    vgrad(c, 0, h, (30, 40, 46), (12, 18, 22))
    itext(c, "Gran", w / 2, 360, 80, (236, 242, 240), 1, True, True)
    secs = 38 + int(t)
    itext(c, f"00:{secs:02d}", w / 2, 430, 36, (170, 190, 190), 1, False, True)
    dot(c, w / 2, 210, 90, (70, 90, 96)); itext(c, "G", w / 2, 240, 90, (220, 230, 230), 1, True, True)
    for k, lab in enumerate(("mute", "keypad", "speaker")):
        dot(c, 110 + k * 170, 760, 56, (60, 70, 74)); itext(c, lab, 110 + k * 170, 860, 24, (190, 200, 200), 1, False, True)
    dot(c, w / 2, 1000, 64, (220, 50, 50))
    c.set_source_rgb(1, 1, 1); c.set_line_width(12); c.move_to(w / 2 - 30, 1004); c.line_to(w / 2 + 30, 1004); c.stroke()

def morning_bg(c):
    vgrad(c, 0, H, (54, 64, 66), (24, 30, 32))
    c.rectangle(560, 150, 440, 600); c.set_source_rgb(*col((120, 132, 132))); c.fill()
    glow(c, 780, 450, 600, .2, (200, 210, 210))

# ---------- scenes ----------
def title(c): ad_title(c, "THE ANSWERPHONE")
def dark_bg(c): vgrad(c, 0, H, (8, 11, 13), (14, 18, 20))

def s01(c): gran_house(c)
def s01d(c, t, T): clock(c, 80, 140, "22:40", .9)

def s02(c): hall_table(c)
def s02d(c, t, T):
    telephone(c, 280, 1150, 1.0)
    machine(c, 700, 1000, .72, t, led=1, disp="0")

def s03(c): hall_table(c, .7)
def s03d(c, t, T):
    ring = 1.0 if t < 4.4 else 0.0
    telephone(c, 280, 1150, 1.0, ring=ring, t=t, L=.7)
    machine(c, 700, 1000, .72, t, led=1, disp="0", L=.7)
    clock(c, 760, 300, "03:03", .9)

def s04(c): dark_bg(c)
def s04d(c, t, T):
    machine(c, 540, 820, 1.4, t, led=1, disp="0", reels=1.0, label="RECORDING")
    for k in range(26):                                                                          # the breathing, as a wave
        v = .3 + .7 * abs(math.sin(t * 1.4 + k * .3)) * (1.0 if t > 4.6 else .5)
        c.rectangle(160 + k * 30, 1290 - 90 * v, 16, 180 * v); c.set_source_rgba(*col(LEDR), .55); c.fill()

def s05(c): morning_bg(c)
def s05d(c, t, T): phone(c, call_screen, 540, 800, -.03, 0, t, s=.95)

def s06(c): dark_bg(c)
def s06d(c, t, T):
    machine(c, 540, 820, 1.4, t, led=1, disp="03:03", reels=1.0, label="RECORDING")

def s07(c): stairs_lit(c, 1.0)
def s07d(c, t, T): pass

def s08(c): kitchen(c)
def s08d(c, t, T):
    op = 1.0 - ease(cl((t - 3.6) / 1.2))
    middle_drawer(c, op, t, led=1 if t < 3.6 else 0)

def s09(c): kitchen(c, .7)
def s09d(c, t, T):
    middle_drawer(c, 0.0, t, ring=1.0 if t > .6 else 0.0)
    clock(c, 780, 1180, "03:03", .9)

def s10(c): kitchen(c, .6)
def s10d(c, t, T):
    middle_drawer(c, .14, t, led=2)
    on = 1.0 if int(t * 2.4) % 2 == 0 else .12
    glow(c, 540, 1036, 220, .5 * on, LEDR)

def s11(c): kitchen(c, .55)
def s11d(c, t, T):
    middle_drawer(c, .14, t, led=2)
    oval(c, 780, 480, 120, 150, (30, 40, 44), .25)                                              # my own reflection in the black glass
    oval(c, 780, 340, 60, 70, (30, 40, 44), .25)

def s12(c): dark_bg(c)
def s12d(c, t, T):
    machine(c, 540, 820, 1.4, t, led=2, disp="1", reels=1.0, label="1 NEW MESSAGE")

def s13(c): kitchen(c, .6)
def s13d(c, t, T):
    cat(c, 380, 862, 1.0, up=ease(cl((t - .3) / .8)), eye=1.0)
    if t > 3.2:
        for k in range(8):                                                                       # dust from the ceiling
            p = (t - 3.2) * .9 - k * .08
            if p > 0: dot(c, 400 + k * 50, 30 + p * 700, 3, (200, 200, 190), .5 * cl(1 - p))

def s14(c):
    stairs_lit(c, 0.0); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .35); c.fill()
    glow(c, 190, 380, 420, .35, (110, 150, 150))                                                  # faint moonlight on the landing
def s14d(c, t, T):
    a = ease(cl((t - 1.0) / 1.6))
    figure_top(c, a, t, eye=ease(cl((t - 4.4) / .4)))

B = "n22_"
S = {
 B + "00": lambda: mk(title, None, z=(1.0, 1.04, 540, 800), fog=.15, bright=1.1),
 B + "01": lambda: mk(s01, s01d, z=(1.0, 1.06, 540, 1000), key="01", fog=.2),
 B + "02": lambda: mk(s02, s02d, z=(1.0, 1.06, 540, 1000), key="02", fog=.1),
 B + "03": lambda: mk(s03, s03d, z=(1.0, 1.05, 540, 900), key="03", fog=.1),
 B + "04": lambda: mk(s04, s04d, z=(1.0, 1.08, 540, 820), key="04", fog=.1),
 B + "05": lambda: mk(s05, s05d, z=(1.0, 1.04, 540, 800), key="05", fog=.08),
 B + "06": lambda: mk(s06, s06d, z=(1.0, 1.08, 540, 820), key="06", fog=.1),
 B + "07": lambda: mk(s07, s07d, z=(1.0, 1.12, 200, 300), key="07", fog=.12),
 B + "08": lambda: mk(s08, s08d, z=(1.0, 1.05, 540, 900), key="08", fog=.1),
 B + "09": lambda: mk(s09, s09d, z=(1.0, 1.08, 540, 1000), key="09", fog=.1, shake=2),
 B + "10": lambda: mk(s10, s10d, z=(1.0, 1.18, 540, 1020), key="10", fog=.1),
 B + "11": lambda: mk(s11, s11d, z=(1.0, 1.1, 780, 480), key="11", fog=.1),
 B + "12": lambda: mk(s12, s12d, z=(1.0, 1.1, 540, 820), key="12", fog=.1),
 B + "13": lambda: mk(s13, s13d, z=(1.0, 1.06, 600, 1100), key="13", fog=.12),
 B + "14": lambda: mk(s14, s14d, z=(1.0, 1.25, 200, 320), key="14", fog=.15, fin=.3),
 B + "99": lambda: mk(ad_end, None, z=(1.0, 1.02, 540, 960), fog=.15),
}
RINGS = lambda sid, t0, n: [(B + sid, t0 + k * .8, 1250, .05, 14, "bell") for k in range(n)]
SOUND = {"rain_default": 0.12, "waves_default": .04, "drone": 0.95,
         "rain": {}, "waves": {},
         "hits": [(B + "00", .2, 40, .5, 2, "thud")] + RINGS("03", .0, 6) + RINGS("09", .6, 5) +
                 [(B + "04", 4.6, 30, .5, 1.5, "thud"), (B + "07", .4, 30, .5, 1.5, "thud"), (B + "08", 4.6, 60, .4, 6, "thud"),
                  (B + "10", .3, 880, .05, 6, "bell"), (B + "12", .2, 30, .5, 1.5, "thud"), (B + "13", 3.2, 50, .6, 5, "thud"),
                  (B + "14", 4.4, 26, .8, 1.4, "thud"), (B + "99", .1, 40, .4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=[f"n22_{a}" for a in sys.argv[2:]] or None, name="sheet_n22", at=(0.35, 0.93))
    else: render_episode(EPN, S, DUR, "After Dark - The Answerphone.mp4", SOUND)
