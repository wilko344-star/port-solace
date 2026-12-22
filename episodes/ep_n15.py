"""After Dark - The Last Delivery. Two days before Christmas, a night delivery driver's last parcel is for a house that burned down years ago. It signs his name."""
import sys, json; sys.path.insert(0, "/home/claude/ep")
import ep_n9, ep_n10, ep_n11, ep_n13
from ep_n11 import *
from ep_n13 import hall_door

EPN = "n15"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = dict(json.load(open(f"{EP}/scripts_{EPN}.json"))[EPN])
CAPT["02"] = "One stop left on the scanner. 13 Gull Lane."
CAPT["08"] = "Then my phone buzzed. “Your parcel is on its way.”"
CAPT["11"] = "I locked the door. On the mat, there was a card. “Sorry we missed you.”"
CAPT["12"] = "On the back, in shaky writing... “We'll try again tonight. Please be in.”"
CAPT["13"] = "At 3am, the letterbox opened... and a long grey hand came through."
ep_n9.CAPT.clear(); ep_n9.CAPT.update(CAPT)          # mk() reads its captions from ep_n9
PAD = {"02": .5, "03": .5, "04": .8, "05": .9, "06": .9, "07": .9, "08": .5, "09": .9, "10": .7, "11": .6, "12": .9, "13": 1.1, "14": .8, "15": 2.8}
DUR = {"n15_00": 2.8}
for k in sorted(CAPT): DUR[f"n15_{k}"] = VO[f"n15_{k}"] + PAD.get(k, .35)
DUR["n15_99"] = 3.6
VANC = (150, 40, 44); HEAD = (255, 236, 190); GREY = (148, 156, 158); CARD = (226, 222, 210); RED2 = (230, 50, 56)
SCR = (180, 230, 140)          # scanner screen green

# ---------- the van ----------
def van(c, x, base, s, lights=1.0, L=1.0):
    """Side view of my delivery van, facing right. x = back edge, s = length."""
    h = .48 * s
    if lights:
        poly(c, [(x + s, base - .2 * h), (x + s, base - .34 * h), (x + s + 600, base - .7 * h), (x + s + 600, base + .3 * h)], HEAD, .1 * lights)
        glow(c, x + s, base - .27 * h, 200, .55 * lights, HEAD)
    c.new_path(); c.move_to(x, base - .18 * h); c.line_to(x, base - h); c.line_to(x + .72 * s, base - h)
    c.curve_to(x + .86 * s, base - h, x + .9 * s, base - .62 * h, x + s, base - .5 * h); c.line_to(x + s, base - .18 * h); c.close_path()
    c.set_source_rgb(*col((58, 66, 68), L)); c.fill()
    c.rectangle(x, base - .5 * h, s, .08 * h); c.set_source_rgb(*col(VANC, L)); c.fill()
    itext(c, "SOLACE PARCELS", x + .06 * s, base - .62 * h, .065 * s, (214, 220, 216), .9 * L)
    poly(c, [(x + .74 * s, base - .94 * h), (x + .82 * s, base - .94 * h), (x + .92 * s, base - .58 * h), (x + .74 * s, base - .58 * h)], (16, 22, 26))   # cab window
    c.rectangle(x + .7 * s, base - h, 4, .82 * h); c.set_source_rgba(0, 0, 0, .4); c.fill()
    rrect(c, x + s - 26, base - .34 * h, 26, .12 * h, 4); c.set_source_rgb(*col(HEAD if lights else (80, 80, 70))); c.fill()
    rrect(c, x - 6, base - .36 * h, 18, .12 * h, 4); c.set_source_rgb(*col((200, 30, 40))); c.fill(); glow(c, x, base - .3 * h, 70, .4, (220, 40, 40))
    for wx in (x + .2 * s, x + .8 * s):
        dot(c, wx, base - .12 * h, .1 * s, (10, 12, 13)); dot(c, wx, base - .12 * h, .045 * s, (60, 66, 66))

def rain_lines(c, t, n=90, a=.25, seed=3):
    rng = np.random.default_rng(seed)
    c.set_line_width(2)
    for k in range(n):
        x = rng.uniform(0, W + 200); y = (rng.uniform(0, H) + t * 1400) % H; L = rng.uniform(30, 60)
        c.set_source_rgba(.7, .8, .82, a * rng.uniform(.4, 1)); c.move_to(x, y); c.line_to(x - .25 * L, y + L); c.stroke()

# ---------- the scanner ----------
SW, SH = 560, 640
def scanner(c, screen, cx=540, cy=780, rot=-.03, t=0.0, s=1.0):
    c.save(); c.translate(cx, cy); c.rotate(rot); c.scale(s, s)
    glow(c, 0, -120, 800, .25, (120, 200, 120))
    rrect(c, -340, -480, 680, 1160, 70); c.set_source_rgb(*col((40, 42, 40))); c.fill_preserve(); c.set_source_rgb(*col((90, 96, 90))); c.set_line_width(6); c.stroke()
    rrect(c, -340, -480, 680, 110, 50); c.set_source_rgb(*col((200, 150, 40))); c.fill()            # yellow top bumper
    c.save(); c.translate(-SW / 2, -380); rrect(c, 0, 0, SW, SH, 20); c.clip(); screen(c, SW, SH, t)
    for y in range(0, SH, 6): c.rectangle(0, y, SW, 2); c.set_source_rgba(0, 0, 0, .12); c.fill()     # scan lines
    c.restore()
    for r in range(3):
        for k in range(4): rrect(c, -250 + k * 130, 310 + r * 100, 110, 70, 16); c.set_source_rgb(*col((70, 72, 70))); c.fill()
    c.restore()

def stxt(c, txt, x, y, size, a=1.0, center=False, colr=SCR):
    c.select_font_face("DejaVu Sans Mono", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    if center: xb, yb, tw, th, xa, ya = c.text_extents(txt); x = x - tw / 2 - xb
    c.set_source_rgba(*col(colr), a); c.move_to(x, y); c.show_text(txt)

def scr_bg(c, w, h): c.rectangle(0, 0, w, h); c.set_source_rgb(*col((8, 20, 10))); c.fill(); glow(c, w / 2, h / 2, w, .1, SCR)

def scr_stops(c, w, h, t):
    scr_bg(c, w, h)
    stxt(c, "SOLACE PARCELS", 30, 60, 28, .7); stxt(c, "23:02", w - 120, 60, 28, .7)
    c.rectangle(30, 80, w - 60, 3); c.set_source_rgba(*col(SCR), .5); c.fill()
    stxt(c, "STOPS LEFT: 1", w / 2, 170, 44, 1, True)
    a = cl((t - 1.4) / .3)
    stxt(c, "NEXT:", 40, 280, 32, .7 * a)
    stxt(c, "13 GULL LANE", w / 2, 380, 58, a, True)
    stxt(c, "PORT SOLACE", w / 2, 440, 30, .8 * a, True)
    stxt(c, "SIGNATURE REQUIRED", w / 2, 560, 30, .9 * a * (1 if int(t * 2) % 2 else .5), True)

SIG = [(0.0, .5), (.04, .2), (.1, .7), (.16, .3), (.2, .55), (.26, .6), (.3, .25), (.34, .75), (.4, .4), (.46, .5), (.5, .3), (.56, .7), (.62, .45),
       (.68, .35), (.72, .65), (.78, .3), (.84, .6), (.9, .4), (.96, .55), (1.0, .35)]
def sig_path(c, x0, y0, w, h, p):
    n = min(len(SIG), max(2, int(len(SIG) * p) + 1)); pts = SIG[:n]
    c.new_path(); c.move_to(x0 + pts[0][0] * w, y0 + pts[0][1] * h)
    for (a, b), (a2, b2) in zip(pts, pts[1:]):
        c.curve_to(x0 + (a + .02) * w, y0 + b * h, x0 + (a2 - .02) * w, y0 + b2 * h, x0 + a2 * w, y0 + b2 * h)
    return x0 + pts[-1][0] * w, y0 + pts[-1][1] * h

def scr_sign(c, w, h, t):
    scr_bg(c, w, h)
    stxt(c, "13 GULL LANE", w / 2, 80, 36, .8, True)
    stxt(c, "SIGN HERE", w / 2, 170, 40, 1, True)
    rrect(c, 30, 220, w - 60, 300, 16); c.set_source_rgba(*col(SCR), .08); c.fill()
    c.set_source_rgba(*col(SCR), .4); c.set_line_width(3); c.move_to(60, 460); c.line_to(w - 60, 460); c.stroke()
    p = cl((t - .5) / 3.8)
    ex, ey = sig_path(c, 70, 260, w - 140, 180, p); c.set_source_rgba(*col((220, 250, 200)), .95); c.set_line_width(7); c.stroke()
    return ex, ey

def scr_signed(c, w, h, t):
    scr_bg(c, w, h)
    stxt(c, "DELIVERED", w / 2, 90, 50, 1, True)
    stxt(c, "SIGNED BY:", 40, 190, 30, .7)
    a = cl((t - .9) / .6)
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); c.set_font_size(66)
    c.set_source_rgba(*col((220, 250, 200)), .95); c.move_to(70, 320); c.show_text("Sam Carter")
    c.set_source_rgba(*col(SCR), .4); c.set_line_width(3); c.move_to(60, 350); c.line_to(w - 60, 350); c.stroke()
    rrect(c, 30, 430, w - 60, 140, 16); c.set_source_rgba(*col(RED2), .25 * a); c.fill()
    stxt(c, "DRIVER:", 50, 485, 30, a, False, (255, 140, 140))
    stxt(c, "SAM CARTER", w / 2, 545, 50, a, True, (255, 120, 120))

# ---------- hands ----------
def finger(c, x, y, ang, L, w, bend, colr=GREY, curl=1.0):
    pts = [(x, y)]; a = ang
    for seg, f in ((.42, 0), (.33, bend), (.25, bend * 1.3)):
        a += f * curl; x += math.cos(a) * L * seg; y += math.sin(a) * L * seg; pts.append((x, y))
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for lw, cc in ((w * 1.18, col_scale(colr, .45)), (w, colr)):
        c.new_path(); c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.set_source_rgb(*col(cc)); c.set_line_width(lw); c.stroke()
    for p in pts[1:3]: dot(c, p[0], p[1], w * .18, col_scale(colr, .7))          # knuckles
    oval(c, x, y, w * .3, w * .22, (110, 112, 104), 1, a)                          # nail
    c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_line_join(cairo.LINE_JOIN_MITER)

def hand(c, x, y, ang, L, w, spread=.16, bend=.35, curl=1.0, colr=GREY, n=4):
    """Long grey fingers fanning out from (x, y) in direction ang."""
    for k in range(n):
        o = (k - (n - 1) / 2)
        px = x + math.cos(ang + math.pi / 2) * o * w * 1.1; py = y + math.sin(ang + math.pi / 2) * o * w * 1.1
        finger(c, px, py, ang + o * spread, L * (1 - .12 * abs(o)), w, bend, colr, curl)

# ---------- places ----------
def gull_lane(c, plot_house=0.0, upstairs=0.0):
    night(c, 1250); stars(c, 700, 40); ground(c, 1230, snow=False)
    housef(c, -230, 1250, 420, 11, snow=False); housef(c, 200, 1250, 420, 12, snow=False, lit=(0, 0, .5))
    gwall(c, 1420, 90, gate=(1200, 1300), snow=False)
    # the plot where 13 was
    for k in range(9): c.rectangle(660 + k * 48, 1250 - 60 - 20 * (k % 3), 14, 60 + 20 * (k % 3)); c.set_source_rgb(*col((22, 20, 18))); c.fill()
    for k in range(5): weed(c, 690 + k * 80, 1250, 70, 0, (30, 44, 36), 6, 3)
    c.rectangle(650, 1100, 34, 180); c.set_source_rgb(*col((60, 64, 62))); c.fill()        # gatepost
    itext(c, "13", 667, 1160, 30, (190, 170, 120), .8, True, True)
    # street sign
    rrect(c, 40, 360, 330, 110, 12); c.set_source_rgb(*col((206, 210, 204))); c.fill()
    itext(c, "GULL LANE", 205, 432, 52, (24, 28, 30), 1, True, True)
    itext(c, "1 - 12", 205, 512, 34, (180, 190, 186), .8, True, True)
    lamp(c, 980, 1420, 640, on=.6)

def house13(c, a=1.0, up=1.0):
    """The house that isn't there: tall, narrow, darker than the night."""
    if a <= 0: return
    x0, x1, top = 660, 1060, 420
    poly(c, [(x0, 1250), (x0, top + 120), ((x0 + x1) / 2, top - 60), (x1, top + 120), (x1, 1250)], (6, 8, 9), a)
    c.rectangle(x1 - 120, top - 40, 50, 120); c.set_source_rgba(*col((6, 8, 9)), a); c.fill()
    for (wx, wy, lit) in ((720, 560, 0), (900, 560, up), (720, 830, 0)):
        c.rectangle(wx, wy, 110, 150); c.set_source_rgba(*col((14, 18, 20)), a); c.fill()
        if lit:
            c.rectangle(wx, wy, 110, 150); c.set_source_rgba(*col((230, 200, 140)), .85 * lit * a); c.fill(); glow(c, wx + 55, wy + 75, 220, .4 * lit * a)
    c.rectangle(890, 1000, 120, 250); c.set_source_rgba(*col((12, 14, 15)), a); c.fill()
    itext(c, "13", 950, 980, 34, (190, 170, 120), .7 * a, True, True)

def door13(c):
    vgrad(c, 0, H, (16, 20, 22), (8, 10, 11))
    rng = np.random.default_rng(13)
    for r in range(40):
        for k in range(8): c.rectangle(k * 150 - 70 * (r % 2), r * 40, 142, 33); c.set_source_rgba(*col((40, 44, 44)), rng.uniform(.1, .3)); c.fill()
    c.rectangle(250, 160, 520, 1260); c.set_source_rgb(*col((30, 32, 30))); c.fill()
    c.rectangle(280, 190, 460, 1230); shaded(c, (34, 30, 28), 280, 740, .7)
    for k in range(3): c.rectangle(320, 260 + k * 380, 380, 300); c.set_source_rgba(0, 0, 0, .18); c.fill()
    itext(c, "13", 510, 230 + 120, 110, (150, 130, 90), .7, True, True)
    c.rectangle(200, 1420, 640, 60); c.set_source_rgb(*col((44, 46, 44))); c.fill()
    c.rectangle(0, 1480, W, 440); c.set_source_rgb(*col((14, 16, 16))); c.fill()

def parcel(c, x, y, w, h, L=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.rectangle(-w / 2, -h / 2, w, h); shaded(c, (150, 116, 76), -w / 2, w / 2, L)
    c.rectangle(-w / 2, -.08 * h, w, .16 * h); c.set_source_rgba(*col((190, 160, 110)), .7); c.fill()
    rrect(c, .05 * w, -.4 * h, .38 * w, .26 * h, 6); c.set_source_rgb(*col((226, 226, 216), L)); c.fill()
    for k in range(3): c.rectangle(.09 * w, (-.35 + k * .06) * h, .3 * w, .025 * h); c.set_source_rgba(0, 0, 0, .5); c.fill()
    c.restore()

def my_arms(c, t, L=.8):
    k = col_scale((40, 50, 60), L)
    for sx in (-1, 1):
        c.set_source_rgb(*col(k)); c.set_line_width(110); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(540 + sx * 420, 1700); c.line_to(540 + sx * 230, 1360); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)

def cab(c):
    vgrad(c, 0, H, (8, 10, 12), (16, 20, 22))
    c.rectangle(0, 0, W, 620); c.set_source_rgb(*col((6, 8, 9))); c.fill()          # windscreen, the dark lane
    for k in range(5): glow(c, 160 + k * 200, 520, 60, .15, (230, 200, 140))
    c.rectangle(0, 600, W, 50); c.set_source_rgb(*col((24, 26, 26))); c.fill()
    c.new_path(); c.arc(540, 1900, 520, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(*col((20, 22, 22))); c.set_line_width(70); c.stroke()   # wheel

# ---------- the phone ----------
def orders(c, w, h, t):
    vgrad(c, 0, h, (240, 240, 236), (226, 228, 224))
    c.rectangle(0, 0, w, 220); c.set_source_rgb(*col(VANC)); c.fill()
    itext(c, "23:44", 40, 70, 30, (250, 240, 240)); itext(c, "SOLACE PARCELS", w / 2, 170, 44, (255, 255, 255), 1, True, True)
    itext(c, "My orders", 40, 320, 46, (30, 34, 36))
    itext(c, "You have no orders.", w / 2, 520, 34, (120, 124, 124), 1, False, True)
    rrect(c, 40, 620, w - 80, 200, 26); c.set_source_rgba(*col(RED2), .12 * cl((t - .6) / .3)); c.fill()
    itext(c, "1 parcel on its way to you", w / 2, 700, 32, RED2, cl((t - .6) / .3), True, True)
    itext(c, "Sender: 13 Gull Lane", w / 2, 760, 28, (90, 60, 60), cl((t - .6) / .3), False, True)

def mapscr(c, w, h, t):
    vgrad(c, 0, h, (40, 46, 50), (34, 40, 44))
    c.set_source_rgb(*col((70, 78, 82))); c.set_line_width(26)
    for x in (110, 300, 470): c.move_to(x, 140); c.line_to(x, h); c.stroke()
    for y in (300, 560, 820, 1040): c.move_to(0, y); c.line_to(w, y); c.stroke()
    # my route: up the middle street then right to home
    route = [(300, 1100), (300, 820), (300, 560), (470, 560), (470, 300)]
    c.set_source_rgba(*col((90, 170, 255)), .6); c.set_line_width(10); c.move_to(*route[0])
    for p in route[1:]: c.line_to(*p)
    c.stroke()
    def at(p):
        segs = list(zip(route, route[1:])); L = [math.dist(a, b) for a, b in segs]; d = p * sum(L)
        for (a, b), l in zip(segs, L):
            if d <= l: return a[0] + (b[0] - a[0]) * d / l, a[1] + (b[1] - a[1]) * d / l
            d -= l
        return route[-1]
    p = cl(t / 5.2) * .92
    hx, hy = 470, 300
    rrect(c, hx - 34, hy - 70, 68, 56, 8); c.set_source_rgb(*col((240, 240, 236))); c.fill(); itext(c, "HOME", hx, hy - 84, 24, (240, 240, 236), 1, True, True)
    mx, my = at(p); dot(c, mx, my, 26, (90, 170, 255)); dot(c, mx, my, 12, (255, 255, 255))
    vx, vy = at(max(0, p - .14))
    rrect(c, vx - 34, vy - 22, 68, 44, 10); c.set_source_rgb(*col(RED2)); c.fill(); glow(c, vx, vy, 90, .4, RED2)
    rrect(c, 0, 0, w, 130, 0); c.set_source_rgba(*col((20, 24, 26)), .9); c.fill()
    itext(c, "Your driver is nearby", w / 2, 85, 34, (240, 240, 236), 1, True, True)

def outfor(shadow=0.0):
    def scr(c, w, h, t):
        vgrad(c, 0, h, (240, 240, 236), (226, 228, 224))
        c.rectangle(0, 0, w, 220); c.set_source_rgb(*col(VANC)); c.fill()
        itext(c, "03:01", 40, 70, 30, (250, 240, 240)); itext(c, "SOLACE PARCELS", w / 2, 170, 44, (255, 255, 255), 1, True, True)
        steps = (("Collected", "13 Gull Lane"), ("Followed you home", "23:51"), ("At your door", "03:00"))
        for k, (a, b) in enumerate(steps):
            y = 320 + k * 130
            dot(c, 70, y, 18, (60, 140, 90)); itext(c, a, 110, y + 10, 32, (30, 34, 36)); itext(c, b, 110, y + 50, 24, (120, 124, 124), 1, False)
            if k < 2: c.rectangle(67, y + 18, 6, 94); c.set_source_rgb(*col((60, 140, 90))); c.fill()
        a = cl((t - .3) / .3)
        itext(c, "OUT FOR DELIVERY", w / 2, 800, 46, (30, 34, 36), a, True, True)
        b = cl((t - .9) / .25)
        itext(c, "YOU", w / 2, 980, 170, RED2, b, True, True)
        if shadow:
            c.rectangle(0, 0, w, h); c.set_source_rgba(0, 0, 0, .55 * shadow); c.fill()
    return scr

def dark_bg(c): vgrad(c, 0, H, (6, 8, 10), (12, 15, 17))

# ---------- scenes ----------
def title(c): ad_title(c, "THE LAST DELIVERY")

def s01(c): street(c, snow=False); lamp(c, 160, 1300, 560, .8)
def s01d(c, t, T):
    van(c, 140 - 40 * ease(cl(t / 5)), 1480, 700)
    rain_lines(c, t)

def s02(c): dark_bg(c)
def s02d(c, t, T): scanner(c, scr_stops, 540, 780, -.03, t)

def s03(c): gull_lane(c)
def s03d(c, t, T): rain_lines(c, t, 70, .18)

def s04(c): gull_lane(c)
def s04d(c, t, T):
    house13(c, ease(cl((t - .4) / 1.6)), cl((t - 2.6) / .4))
    rain_lines(c, t, 70, .18)

def s05(c): door13(c)
def s05d(c, t, T):
    g = ease(cl((t - 2.0) / .5))
    c.rectangle(740 - 40 * g, 190, 40 * g, 1230); c.set_source_rgb(*col((0, 0, 0))); c.fill()     # the door opens an inch
    a = ease(cl((t - 3.0) / 2.0))
    if a: hand(c, 735, 820, .35, 360 * a, 34, .14, .32)
    parcel(c, 540, 1300, 360, 240, .9, .03)
    my_arms(c, t)

def s06(c): dark_bg(c)
def s06d(c, t, T):
    scanner(c, scr_sign, 540, 780, .02, t)
    # the grey finger doing the signing, on the screen
    p = cl((t - .5) / 3.8); n = min(len(SIG), max(2, int(len(SIG) * p) + 1)); ex, ey = SIG[n - 1]
    sx = 540 - SW / 2 + 70 + ex * (SW - 140); sy = 780 - 380 + 260 + ey * 180
    if t > .3: finger(c, sx + 520, sy - 620, math.atan2(620, -520), 820, 40, .05)

def s07(c): cab(c)
def s07d(c, t, T): scanner(c, scr_signed, 540, 860, -.04, t, .92)

def s08(c): cab(c)
def s08d(c, t, T): phone(c, lock("23:41", [(.6, "SOLACE PARCELS", "Your parcel is on its way.", "now")]), 540, 820, -.03, cl((t - .6) / .1) * cl((1.4 - t) / .3), t)

def s09(c): cab(c)
def s09d(c, t, T): phone(c, orders, 540, 820, .02, 0, t)

def s10(c): cab(c)
def s10d(c, t, T): phone(c, mapscr, 540, 820, -.02, 0, t)

def card_small(c, x, y, rot):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.rectangle(-150, -95, 300, 190); c.set_source_rgb(*col(CARD)); c.fill()
    c.rectangle(-150, -95, 300, 50); c.set_source_rgb(*col(VANC)); c.fill()
    itext(c, "SORRY WE", 0, 20, 34, (60, 30, 30), 1, True, True); itext(c, "MISSED YOU", 0, 62, 34, (60, 30, 30), 1, True, True)
    c.restore()

def s11(c):
    vgrad(c, 0, H, (22, 24, 24), (10, 11, 12))
    c.save(); c.translate(0, -180); hall_door(c); c.restore()
    c.rectangle(0, 1360, W, 560); c.set_source_rgb(*col((20, 18, 16))); c.fill()
    rrect(c, 300, 1360, 480, 110, 10); c.set_source_rgb(*col((56, 40, 34))); c.fill()
    # the lock: a bolt drawn across
    c.rectangle(720, 700, 70, 30); c.set_source_rgb(*col((150, 130, 80))); c.fill()
    card_small(c, 560, 1410, -.12)
def s11d(c, t, T): glow(c, 560, 1410, 260, .12 + .04 * math.sin(t * 2), (200, 200, 190))

def s12(c):
    vgrad(c, 0, H, (14, 14, 14), (8, 8, 8))
def s12d(c, t, T):
    c.save(); c.translate(540, 820); c.rotate(-.05)
    glow(c, 0, 0, 700, .2, (220, 220, 210))
    c.rectangle(-420, -280, 840, 560); c.set_source_rgb(*col(CARD)); c.fill()
    itext(c, "From: 13 Gull Lane", -370, -200, 34, (90, 70, 60), 1, False)
    c.set_source_rgba(0, 0, 0, .15); c.set_line_width(3)
    for k in range(4): c.move_to(-370, -100 + k * 100); c.line_to(370, -100 + k * 100); c.stroke()
    rng = np.random.default_rng(7)
    lines = ["We'll try again", "tonight.", "Please be in."]
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(70)
    nch = int(cl((t - .4) / 3.6) * sum(len(l) for l in lines))
    for j, ln in enumerate(lines):
        x = -360; y = -120 + j * 100
        for ch in ln:
            if nch <= 0: break
            nch -= 1
            c.save(); c.translate(x, y + rng.uniform(-6, 6)); c.rotate(rng.uniform(-.08, .08))
            c.set_source_rgb(*col((40, 46, 54))); c.move_to(0, 0); c.show_text(ch); c.restore()
            x += c.text_extents(ch)[4]
    c.restore()

def s13(c): hall_door(c)
def s13d(c, t, T):
    o = ease(cl((t - .8) / .4))
    rrect(c, 436, 852, 208, 26, 4); c.set_source_rgb(*col((2, 2, 2))); c.fill()
    if o: rrect(c, 430, 852 - 40 * o, 220, 30, 6); c.set_source_rgb(*col((130, 110, 70))); c.fill()     # flap pushed up
    a = ease(cl((t - 3.0) / 2.4))
    if a:
        c.save(); c.rectangle(0, 860, W, H); c.clip(); hand(c, 540, 862, math.pi / 2, 520 * a, 30, .1, .18, colr=GREY); c.restore()
    glow(c, 540, 865, 200, .1 * o, (150, 170, 170))

def s14(c): dark_bg(c)
def s14d(c, t, T): phone(c, lock("03:00", [(.5, "SOLACE PARCELS", "Update on your delivery", "now")]), 540, 820, .02, cl((t - .5) / .1) * cl((1.3 - t) / .3), t)

def s15(c): dark_bg(c)
def s15d(c, t, T):
    phone(c, outfor(cl((t - 2.0) / .6) * .6), 540, 860, -.02, 0, t)
    a = ease(cl((t - 2.2) / 1.4))
    if a: hand(c, 560, -40, math.pi / 2 + .05, 340 * a, 40, .12, .3, colr=GREY)

B = "n15_"
S = {
 B + "00": lambda: mk(title, None, z=(1.0, 1.04, 540, 800), fog=.15, bright=1.1),
 B + "01": lambda: mk(s01, s01d, z=(1.0, 1.08, 540, 1100), key="01", fog=.3),
 B + "02": lambda: mk(s02, s02d, z=(1.0, 1.05, 540, 800), key="02", fog=.1),
 B + "03": lambda: mk(s03, s03d, z=(1.0, 1.06, 600, 900), key="03", fog=.3),
 B + "04": lambda: mk(s04, s04d, z=(1.0, 1.1, 800, 800), key="04", fog=.3),
 B + "05": lambda: mk(s05, s05d, z=(1.0, 1.06, 620, 900), key="05", fog=.15),
 B + "06": lambda: mk(s06, s06d, z=(1.0, 1.05, 540, 800), key="06", fog=.1),
 B + "07": lambda: mk(s07, s07d, z=(1.0, 1.06, 540, 800), key="07", fog=.1),
 B + "08": lambda: mk(s08, s08d, z=(1.0, 1.05, 540, 800), key="08", fog=.1),
 B + "09": lambda: mk(s09, s09d, z=(1.0, 1.06, 540, 800), key="09", fog=.1),
 B + "10": lambda: mk(s10, s10d, z=(1.0, 1.05, 540, 800), key="10", fog=.1),
 B + "11": lambda: mk(s11, s11d, z=(1.0, 1.08, 560, 1200), key="11", fog=.15),
 B + "12": lambda: mk(s12, s12d, z=(1.0, 1.05, 540, 820), key="12", fog=.1),
 B + "13": lambda: mk(s13, s13d, z=(1.0, 1.12, 540, 900), key="13", fog=.15),
 B + "14": lambda: mk(s14, s14d, z=(1.0, 1.05, 540, 800), key="14", fog=.1),
 B + "15": lambda: mk(s15, s15d, z=(1.0, 1.10, 540, 760), key="15", fog=.1, fin=.3),
 B + "99": lambda: mk(ad_end, None, z=(1.0, 1.02, 540, 960), fog=.15),
}
SOUND = {"rain_default": 0.55, "waves_default": .1, "drone": 0.95,
         "rain": {B + "00": .2, B + "02": .3, B + "06": .25, B + "07": .5, B + "08": .5, B + "09": .5, B + "10": .5,
                  B + "11": .15, B + "12": .1, B + "13": .1, B + "14": .1, B + "15": .1, B + "99": .2}, "waves": {},
         "hits": [(B + "00", .2, 40, .5, 2, "thud")]
                 + [(B + "02", .3, 1400, .04, 9, "bell"), (B + "02", .45, 1400, .04, 9, "bell")]                   # scanner beeps
                 + [(B + "05", .6, 70, .5, 7, "thud"), (B + "05", .95, 70, .5, 7, "thud"), (B + "05", 1.3, 70, .5, 7, "thud"),
                    (B + "05", 3.0, 34, .5, 1.4, "thud")]
                 + [(B + "07", 1.0, 30, .6, 1.2, "thud"), (B + "08", .6, 180, .08, 14, "thud"), (B + "08", .75, 180, .08, 14, "thud"),
                    (B + "11", .3, 300, .2, 10, "thud"), (B + "13", .8, 220, .3, 8, "thud"), (B + "13", 3.0, 30, .7, 1.2, "thud"),
                    (B + "14", .5, 180, .08, 14, "thud"), (B + "14", .65, 180, .08, 14, "thud"),
                    (B + "15", 1.0, 30, .9, 1.1, "thud"), (B + "15", 2.3, 28, .9, 1.1, "thud"), (B + "99", .1, 40, .4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=[f"n15_{a}" for a in sys.argv[2:]] or None, name="sheet_n15", at=(0.35, 0.93))
    else: render_episode(EPN, S, DUR, "After Dark - The Last Delivery.mp4", SOUND)
