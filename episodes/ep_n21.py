"""After Dark - The Sat Nav. Driving home on the coast road after 2am, the sat nav changes its own destination to 'Pick up: 1 passenger'. Two low lights follow in the mirror. At home: 'You have arrived. Passenger on board.'"""
import sys, json; sys.path.insert(0, "/home/claude/ep")
import ep_n9, ep_n13
from ep_n11 import *

EPN = "n21"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = dict(json.load(open(f"{EP}/scripts_{EPN}.json"))[EPN])
CAPT["02"] = "Then it spoke. “In half a mile... turn left.” There is no left. Left is the sea."
CAPT["03"] = "I kept going. “Recalculating,” it said. And the destination changed, all by itself."
CAPT["04"] = "It wasn't my address any more. It just said... “Pick up. One passenger.”"
CAPT["06"] = "“Please wait,” it said. “Your passenger is on their way.”"
CAPT["10"] = "The sat nav sounded almost pleased. “Passenger arriving... in one minute.”"
CAPT["13"] = "“You have arrived. Passenger on board.”"
ep_n9.CAPT.clear(); ep_n9.CAPT.update(CAPT)          # mk() reads its captions from ep_n9
PAD = {"01": .5, "02": .8, "03": .8, "04": 1.0, "05": .9, "06": .9, "07": .9, "08": .8, "09": .7, "10": .9, "11": .7, "12": .9, "13": 1.1, "14": 1.0, "15": 3.0}
DUR = {"n21_00": 2.8}
for k in sorted(CAPT): DUR[f"n21_{k}"] = VO[f"n21_{k}"] + PAD.get(k, .35)
DUR["n21_99"] = 3.6

NAV = (90, 170, 255); RED2 = (230, 50, 56); GREEN = (120, 255, 190); HEAD = (255, 236, 190); MOONC = (200, 214, 206)
SEA = (22, 36, 40); SIL = (6, 8, 9); WARM = (255, 206, 140)
clock = ep_n13.clock

def fit_text(c, txt, x, y, size, maxw, colr=(236, 242, 240), a=1.0, bold=True):
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size); xb, yb, tw, th, xa, ya = c.text_extents(txt)
    if tw > maxw: size *= maxw / tw; c.set_font_size(size); xb, yb, tw, th, xa, ya = c.text_extents(txt)
    c.set_source_rgba(*col(colr), a); c.move_to(x - tw / 2 - xb, y); c.show_text(txt); c.new_path()

# ---------- outside ----------
def night_sky(c, y1=1150):
    vgrad(c, 0, y1, (8, 14, 18), (26, 40, 44))
    rng = np.random.default_rng(5)
    for k in range(80): dot(c, rng.uniform(0, W), rng.uniform(0, y1 * .7), rng.uniform(1, 2.4), MOONC, rng.uniform(.1, .5))

def car(c, x, base, s, lights=1.0, nav=1.0, L=1.0):
    """Side view of my little car facing right; x = back bumper, s = length."""
    h = .36 * s
    if lights:
        poly(c, [(x + s, base - .32 * h), (x + s, base - .5 * h), (x + s + 700, base - .9 * h), (x + s + 700, base + .35 * h)], HEAD, .09 * lights)
        glow(c, x + s, base - .42 * h, 180, .6 * lights, HEAD)
    c.new_path(); c.move_to(x, base - .25 * h); c.line_to(x + .02 * s, base - .62 * h); c.line_to(x + .22 * s, base - .68 * h)
    c.line_to(x + .34 * s, base - h); c.line_to(x + .7 * s, base - h); c.line_to(x + .84 * s, base - .66 * h)
    c.line_to(x + s, base - .58 * h); c.line_to(x + s, base - .25 * h); c.close_path()
    c.set_source_rgb(*col((14, 18, 20), L)); c.fill()
    poly(c, [(x + .37 * s, base - .93 * h), (x + .52 * s, base - .93 * h), (x + .52 * s, base - .68 * h), (x + .27 * s, base - .68 * h)], (30, 44, 48), L)
    poly(c, [(x + .55 * s, base - .93 * h), (x + .68 * s, base - .93 * h), (x + .79 * s, base - .68 * h), (x + .55 * s, base - .68 * h)], (30, 44, 48), L)
    if nav: glow(c, x + .66 * s, base - .74 * h, .12 * s, .6 * nav, NAV)
    for wx in (.2, .8):
        dot(c, x + wx * s, base - .2 * h, .11 * s, (4, 5, 6)); dot(c, x + wx * s, base - .2 * h, .05 * s, (40, 44, 46))
    dot(c, x + .01 * s, base - .45 * h, .025 * s, RED2, .9 * L); glow(c, x, base - .45 * h, 50, .4 * L, RED2)
    c.new_path()

def coast(c):
    """The coast road at night: sea wall and railings, the sea below, headlands far off."""
    night_sky(c)
    ep_n9.moon(c, 820, 330, 46)
    poly(c, [(0, 1000), (180, 930), (380, 960), (560, 1010), (560, 1060), (0, 1060)], (14, 22, 26))
    poly(c, [(700, 1040), (900, 970), (1080, 1000), (1080, 1060), (700, 1060)], (14, 22, 26))
    vgrad(c, 1050, 1250, (30, 46, 50), (18, 28, 32))
    for k in range(14):                                                                   # moon path on the water
        y = 1060 + k * 14; w = 30 + k * 10
        c.rectangle(820 - w / 2 + (k * 37) % 40 - 20, y, w, 4); c.set_source_rgba(*col(MOONC), .35 - k * .02); c.fill()
    c.rectangle(0, 1250, W, 40); c.set_source_rgb(*col((10, 12, 13))); c.fill()            # the road
    c.rectangle(0, 1290, W, 260); c.set_source_rgb(*col((16, 20, 22))); c.fill()          # the sea wall
    for k in range(12): c.rectangle(k * 96, 1290, 3, 260); c.set_source_rgba(0, 0, 0, .3); c.fill()
    vgrad(c, 1550, H, (14, 24, 28), (6, 10, 12))                                          # the sea below
    c.set_source_rgb(*col((30, 36, 38))); c.set_line_width(5); c.move_to(0, 1236); c.line_to(W, 1236); c.stroke()   # railing
    for k in range(13): c.rectangle(k * 90 + 10, 1236, 6, 20); c.fill()

# ---------- in the car ----------
VX, VY = 520, 560                       # vanishing point through the windscreen
def windscreen(c, t, speed=1.0, lights=1.0, L=1.0):
    vgrad(c, 0, 900, (8, 13, 16), (16, 24, 26))
    poly(c, [(0, VY + 20), (VX - 60, VY), (0, 900)], SEA, L)                                     # the sea on my left
    for k in range(6):
        y = VY + 30 + k * 40; c.rectangle(40 + k * 20, y, 120 + k * 30, 3); c.set_source_rgba(*col(MOONC), .18 * L); c.fill()
    poly(c, [(VX - 20, VY), (VX + 20, VY), (W + 200, 900), (-100, 900)], (14, 16, 17), L)          # the road
    if lights: poly(c, [(VX - 10, VY + 10), (VX + 10, VY + 10), (W + 100, 900), (-60, 900)], HEAD, .07 * lights)
    for k in range(6):                                                                          # centre dashes rushing at me
        p = ((k / 6 + t * .35 * speed) % 1.0) ** 2.2
        y0 = VY + (900 - VY) * p; y1 = VY + (900 - VY) * min(1, p + .05 + .08 * p)
        def xat(y): return VX + 70 + (y - VY) * 1.1
        poly(c, [(xat(y0) - 2 - 10 * p, y0), (xat(y0) + 2 + 10 * p, y0), (xat(y1) + 4 + 14 * p, y1), (xat(y1) - 4 - 14 * p, y1)], (200, 196, 170), .5 * lights * L)
    c.set_source_rgb(*col((60, 66, 64), L)); c.set_line_width(5)                                  # railing on the left edge
    c.move_to(VX - 40, VY); c.line_to(-80, 860); c.stroke()
    for k in range(7):
        p = ((k / 7 + t * .35 * speed) % 1.0) ** 2
        x = VX - 40 + (-80 - (VX - 40)) * p; y = VY + (860 - VY) * p
        c.rectangle(x - 2, y, 4 + 6 * p, 12 + 70 * p); c.set_source_rgba(*col((60, 66, 64)), .9 * L); c.fill()

def dash_frame(c, L=1.0):
    c.rectangle(0, 0, W, 60); c.set_source_rgb(*col(SIL)); c.fill()                                # roof
    poly(c, [(0, 0), (90, 0), (0, 900)], SIL); poly(c, [(W, 0), (W - 90, 0), (W, 900)], SIL)          # pillars
    c.new_path(); c.move_to(0, 880); c.curve_to(300, 840, 780, 840, W, 880); c.line_to(W, H); c.line_to(0, H); c.close_path()
    c.set_source_rgb(*col((12, 14, 15), L)); c.fill()
    c.new_path(); c.arc(330, 1980, 560, math.pi * 1.12, math.pi * 1.88); c.set_source_rgb(*col((22, 24, 25), L)); c.set_line_width(80); c.stroke(); c.new_path()

def mirror_small(c, view, t, x=540, y=120, w=420, h=130):
    rrect(c, x - w / 2 - 12, y - h / 2 - 12, w + 24, h + 24, 30); c.set_source_rgb(*col((20, 22, 23))); c.fill()
    c.rectangle(x - 8, 0, 16, y - h / 2); c.fill()
    c.save(); rrect(c, x - w / 2, y - h / 2, w, h, 22); c.clip(); c.translate(x - w / 2, y - h / 2); c.scale(w / 900, h / 360); view(c, 900, 360, t); c.restore()

def satnav(c, screen, t, cx=540, cy=1080, s=1.0, on=1.0, L=1.0):
    """The sat nav on its little arm. Screen is 600 x 380 at s=1."""
    sw, sh = 600 * s, 380 * s
    c.set_source_rgb(*col((18, 20, 21))); c.set_line_width(30 * s); c.move_to(cx, cy + sh / 2); c.line_to(cx + 30 * s, cy + sh / 2 + 140 * s); c.stroke()
    if on > 0: glow(c, cx, cy, sw * .95, .28 * on, NAV)
    rrect(c, cx - sw / 2 - 24 * s, cy - sh / 2 - 24 * s, sw + 48 * s, sh + 48 * s, 30 * s); c.set_source_rgb(*col((16, 18, 19))); c.fill()
    c.save(); rrect(c, cx - sw / 2, cy - sh / 2, sw, sh, 12 * s); c.clip(); c.translate(cx - sw / 2, cy - sh / 2); c.scale(s, s)
    c.rectangle(0, 0, 600, 380); c.set_source_rgb(*col((2, 3, 4))); c.fill()
    if on > 0:
        c.push_group(); screen(c, 600, 380, t); c.pop_group_to_source(); c.paint_with_alpha(on)
    c.restore(); c.new_path()

def cab(c, L=1.0): pass
def cab_d(c, t, screen, speed=1.0, on=1.0, mview=None, lights=1.0, L=1.0):
    windscreen(c, t, speed, lights, L); dash_frame(c, L)
    mirror_small(c, mview or mirror_view(), t)
    satnav(c, screen, t, on=on, L=L)

# ---------- sat nav screens (600 x 380) ----------
def map_base(c, w, h, sea=True):
    c.rectangle(0, 0, w, h); c.set_source_rgb(*col((24, 30, 34))); c.fill()
    if sea: poly(c, [(0, 0), (190, 0), (150, h), (0, h)], (20, 50, 76))
    c.set_source_rgb(*col((70, 78, 82))); c.set_line_width(22); c.move_to(300, h + 20); c.line_to(300, -20); c.stroke()
    for y in (120, 280): c.set_line_width(12); c.move_to(300, y); c.line_to(w, y - 40); c.stroke()

def car_icon(c, x, y, s=1.0, colr=NAV):
    poly(c, [(x, y - 26 * s), (x + 18 * s, y + 18 * s), (x, y + 8 * s), (x - 18 * s, y + 18 * s)], (255, 255, 255))
    glow(c, x, y, 50 * s, .5, colr)

def top_bar(c, w, txt, sub=None, colr=(30, 90, 160), a=1.0):
    c.rectangle(0, 0, w, 96); c.set_source_rgba(*col(colr), .95 * a); c.fill()
    fit_text(c, txt, w / 2 + (30 if sub else 0), 64, 44, w - 160, (255, 255, 255), a)
def bottom_bar(c, w, h, left, right, rcol=(236, 242, 240)):
    c.rectangle(0, h - 70, w, 70); c.set_source_rgba(*col((10, 12, 14)), .92); c.fill()
    itext(c, left, 24, h - 24, 30, (190, 200, 200)); itext(c, right, w - 24 - 15 * len(right), h - 24, 30, rcol)

def scr_turn(c, w, h, t):
    map_base(c, w, h)
    c.set_source_rgba(*col(NAV), .9); c.set_line_width(14); c.move_to(300, h); c.line_to(300, 190); c.line_to(150, 190); c.line_to(40, 190); c.stroke()
    car_icon(c, 300, 300)
    top_bar(c, w, "0.5 mi  Turn left", True)
    c.set_source_rgb(1, 1, 1); c.set_line_width(10); c.move_to(70, 80); c.line_to(70, 40); c.line_to(40, 40); c.stroke()   # the turn arrow
    poly(c, [(26, 40), (46, 24), (46, 56)], (255, 255, 255))
    bottom_bar(c, w, h, "HOME", "02:24")

def scr_recalc(c, w, h, t):
    map_base(c, w, h); car_icon(c, 300, 300)
    top_bar(c, w, "Recalculating...", None, (60, 66, 70))
    for k in range(8):
        a = (k / 8 + t * 1.3) % 1.0
        dot(c, 300 + 40 * math.cos(k * math.pi / 4), 190 + 40 * math.sin(k * math.pi / 4), 7, (255, 255, 255), .2 + .8 * a)
    sw = cl((t - 3.4) / .3)
    if int(t * 14) % 2 == 0 and 2.8 < t < 3.4: sw = .5
    bottom_bar(c, w, h, "HOME" if sw < .5 else "PICK UP: 1 PASSENGER", "", RED2)
    if sw >= .5: c.rectangle(0, h - 70, w, 70); c.set_source_rgba(*col(RED2), .25); c.fill()

def scr_pickup(c, w, h, t):
    c.rectangle(0, 0, w, h); c.set_source_rgb(*col((14, 16, 18))); c.fill()
    top_bar(c, w, "NEW DESTINATION", None, (120, 24, 30))
    a = ease(cl((t - .6) / .4))
    fit_text(c, "PICK UP", w / 2, 200, 96, 520, RED2, a)
    fit_text(c, "1 PASSENGER", w / 2, 300, 70, 520, (236, 242, 240), ease(cl((t - 2.6) / .4)))
    if a: glow(c, w / 2, 170, 260, .25 * a, RED2)

def scr_logo(c, w, h, t):
    c.rectangle(0, 0, w, h); c.set_source_rgb(*col((10, 12, 14))); c.fill()
    fit_text(c, "STARTING...", w / 2, 210, 40, 400, (150, 170, 176))

def scr_wait(c, w, h, t):
    map_base(c, w, h); car_icon(c, 300, 170)
    p = cl(t / 6.0)
    y = h + 30 - 110 * p
    dot(c, 300, y, 18, RED2); glow(c, 300, y, 70, .6, RED2)
    top_bar(c, w, "Please wait", None, (120, 24, 30))
    bottom_bar(c, w, h, "Your passenger is on their way", "")

def scr_count(c, w, h, t):
    map_base(c, w, h); car_icon(c, 300, 140)
    p = cl(t / 6.5)
    y = 330 - 150 * p
    dot(c, 300, y, 20, RED2); glow(c, 300, y, 80, .7, RED2)
    top_bar(c, w, "Passenger arriving in", None, (120, 24, 30))
    secs = max(0, 60 - int(t * 1.0))
    bottom_bar(c, w, h, "", "")
    fit_text(c, f"0:{secs:02d}", w / 2, h - 18, 56, 300, RED2)

def scr_arrived(c, w, h, t):
    c.rectangle(0, 0, w, h); c.set_source_rgb(*col((14, 16, 18))); c.fill()
    top_bar(c, w, "You have arrived", None, (30, 110, 70))
    a = ease(cl((t - 1.2) / .4))
    fit_text(c, "PASSENGER", w / 2, 210, 80, 520, RED2, a)
    fit_text(c, "ON BOARD", w / 2, 300, 80, 520, RED2, a)
    dot(c, 556, 48, 22, (60, 170, 100), 1)
    c.set_source_rgba(1, 1, 1, 1); c.set_line_width(6); c.move_to(544, 48); c.line_to(553, 58); c.line_to(569, 38); c.stroke()

# ---------- the mirror view (900 x 360): the back seat and the rear window ----------
def mirror_view(lights=0.0, near=0.0, eyes_=0.0, blink=0.0, bob=0.0, road=True, dark=1.0):
    def v(c, w, h, t):
        c.rectangle(0, 0, w, h); c.set_source_rgb(*col((10, 12, 13))); c.fill()
        rx0, rx1, ry0, ry1 = 150, 750, 30, 220                                  # rear window
        c.save(); rrect(c, rx0, ry0, rx1 - rx0, ry1 - ry0, 30); c.clip()
        vgrad(c, ry0, ry1, (14, 20, 24), (22, 30, 32))
        if road:
            poly(c, [(440, 110), (460, 110), (720, ry1), (180, ry1)], (16, 18, 19))
            for k in range(3): c.rectangle(447, 120 + k * 30, 6, 12 + k * 4); c.set_source_rgba(*col((200, 196, 170)), .2); c.fill()
        else:
            c.rectangle(rx0, 150, rx1 - rx0, 80); c.set_source_rgb(*col((14, 16, 16))); c.fill()       # the drive and the gate
            for k in range(9): c.rectangle(190 + k * 64, 110, 8, 60); c.set_source_rgb(*col((26, 30, 30))); c.fill()
            c.rectangle(180, 118, 560, 8); c.fill()
        if lights:
            gap = 10 + 120 * near; y = 116 + 70 * near + bob * 6 * math.sin(t * 5); r = 3 + 16 * near
            for sg in (-1, 1):
                dot(c, 450 + sg * gap / 2, y, r, (214, 255, 236), lights); glow(c, 450 + sg * gap / 2, y, r * 5 + 10, .7 * lights, (120, 230, 200))
        c.restore()
        rrect(c, rx0, ry0, rx1 - rx0, ry1 - ry0, 30); c.set_source_rgb(*col((24, 28, 29))); c.set_line_width(14); c.stroke()
        c.rectangle(0, 230, w, h); c.set_source_rgb(*col((18, 21, 22))); c.fill()                       # back seat
        for x in (230, 670):                                                                            # headrests
            rrect(c, x - 80, 190, 160, 110, 30); c.set_source_rgb(*col((24, 28, 29))); c.fill()
        if eyes_:
            e = eyes_ * (1 - blink)
            for sg in (-1, 1):
                glow(c, 450 + sg * 46, 270, 110, .8 * eyes_, (120, 230, 200))
                if e > .05: oval(c, 450 + sg * 46, 270, 22, 14 * e, (220, 255, 236), eyes_)
        if dark < 1: c.rectangle(0, 0, w, h); c.set_source_rgba(0, 0, 0, 1 - dark); c.fill()
    return v

def mirror_big(c, view, t, cx=540, cy=820, s=1.0):
    w, h = 900 * s, 360 * s
    glow(c, cx, cy, w * .7, .08, (120, 160, 160))
    c.set_source_rgb(*col((16, 18, 19))); c.rectangle(cx - 20, 0, 40, cy - h / 2); c.fill()
    rrect(c, cx - w / 2 - 22, cy - h / 2 - 22, w + 44, h + 44, 60); c.set_source_rgb(*col((22, 24, 25))); c.fill()
    c.save(); rrect(c, cx - w / 2, cy - h / 2, w, h, 44); c.clip(); c.translate(cx - w / 2, cy - h / 2); c.scale(s, s); view(c, 900, 360, t)
    g = cairo.LinearGradient(0, 0, 900, 360); g.add_color_stop_rgba(0, 1, 1, 1, .06); g.add_color_stop_rgba(.5, 1, 1, 1, 0); c.set_source(g); c.paint()
    c.restore(); c.new_path()

def mirror_scene_bg(c):
    windscreen(c, 0, 0, 1.0, .6); c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .55); c.fill()
    c.rectangle(0, 0, W, 300); c.set_source_rgb(*col(SIL)); c.fill()

# ---------- home ----------
def home(c):
    night_sky(c, 1300)
    for x, w, h in ((-40, 260, 360), (760, 360, 420)):
        poly(c, [(x, 1300), (x, 1300 - h), (x + w / 2, 1300 - h - 140), (x + w, 1300 - h), (x + w, 1300)], (10, 13, 15))
    poly(c, [(230, 1300), (230, 780), (480, 600), (730, 780), (730, 1300)], (14, 18, 20))          # my house
    for wx, wy in ((300, 860), (560, 860), (300, 1060)): c.rectangle(wx, wy, 100, 110); c.set_source_rgb(*col((6, 8, 9))); c.fill()
    c.rectangle(560, 1080, 110, 220); c.set_source_rgb(*col((8, 10, 11))); c.fill()                 # front door
    c.rectangle(0, 1300, W, H); c.set_source_rgb(*col((12, 14, 15))); c.fill()
    poly(c, [(520, 1300), (760, 1300), (1080, 1560), (380, 1560)], (18, 20, 21))                    # the drive
    for k in range(6): c.rectangle(k * 70, 1290, 10, 70); c.set_source_rgb(*col((22, 26, 26))); c.fill()

# ---------- scenes ----------
def title(c): ad_title(c, "THE SAT NAV")
def dark_bg(c): vgrad(c, 0, H, (8, 11, 13), (14, 18, 20))

def s01(c): coast(c)
def s01d(c, t, T):
    x = -60 + t * 60
    car(c, x, 1252, 360)
    clock(c, 760, 1380, "02:07", .9)

def s02d(c, t, T): cab_d(c, t, scr_turn)
def s03d(c, t, T): cab_d(c, t, scr_recalc)
def s04d(c, t, T): satnav(c, scr_pickup, t, 540, 820, 1.6)
def s04(c): dark_bg(c)
def s05d(c, t, T):
    on = 1.0 if t < .9 else (0.0 if t < 2.9 else (.6 if int(t * 10) % 3 else .2) if t < 3.4 else 1.0)
    scr = scr_turn if t < 1.0 else scr_logo
    satnav(c, scr, t, 540, 820, 1.6, on=on)
    up = ease(cl((t - .2) / .4)) * cl((1.4 - t) / .4)
    if up: my_hand_(c, 640, 1400 - 300 * up)
def my_hand_(c, x, y):
    c.set_source_rgb(*col((8, 10, 11))); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_width(130); c.move_to(x + 120, y + 500); c.line_to(x + 30, y + 120); c.stroke()
    c.set_line_width(46); c.move_to(x + 10, y + 100); c.line_to(x - 30, y - 40); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
def s06d(c, t, T): satnav(c, scr_wait, t, 540, 820, 1.6)

def s07(c): mirror_scene_bg(c)
def s07d(c, t, T): mirror_big(c, mirror_view(lights=ease(cl((t - 1.2) / .6)), near=.08), t)
def s08d(c, t, T): mirror_big(c, mirror_view(lights=1.0, near=.25 + .1 * cl(t / T), bob=1.0), t)
def s09d(c, t, T):
    near = .3 + .55 * cl(t / T)
    cab_d(c, t, scr_wait, speed=2.6, mview=mirror_view(lights=1.0, near=near, bob=1.0))
    for k in range(10):                                                                         # speed streaks
        p = (k / 10 + t * 1.4) % 1.0
        ang = k * .63
        r0 = 80 + 500 * p
        c.set_source_rgba(*col((200, 210, 210)), .12 * p); c.set_line_width(3)
        c.move_to(VX + math.cos(ang) * r0, VY + math.sin(ang) * r0 * .5); c.line_to(VX + math.cos(ang) * (r0 + 120), VY + math.sin(ang) * (r0 + 120) * .5); c.stroke()
def s10d(c, t, T): satnav(c, scr_count, t, 540, 820, 1.6)

def s11(c): home(c)
def s11d(c, t, T):
    p = ease(cl(t / 2.4))
    lights = 1.0 if t < 3.4 else cl(1 - (t - 3.4) / .3)
    car(c, -500 + 760 * p, 1420, 420, lights=lights, nav=lights)

def s12(c): dark_bg(c)
def s12d(c, t, T):
    windscreen(c, 0, 0, 0.0, .35); dash_frame(c, .6)
    mirror_small(c, mirror_view(road=False, dark=.4), t)
    on = ease(cl((t - 2.2) / .3))
    satnav(c, scr_logo if on < 1 else scr_logo, t, on=on, L=.6)
def s13d(c, t, T): satnav(c, scr_arrived, t, 540, 820, 1.6)
def s14d(c, t, T): mirror_big(c, mirror_view(road=False), t)
def s15d(c, t, T):
    e = ease(cl((t - .5) / .5))
    b = cl(1 - abs(t - 2.2) / .12)
    mirror_big(c, mirror_view(road=False, eyes_=e, blink=b), t)

B = "n21_"
S = {
 B + "00": lambda: mk(title, None, z=(1.0, 1.04, 540, 800), fog=.15, bright=1.1),
 B + "01": lambda: mk(s01, s01d, z=(1.0, 1.05, 540, 1100), key="01", fog=.2),
 B + "02": lambda: mk(dark_bg, s02d, z=(1.0, 1.05, 540, 900), key="02", fog=.1),
 B + "03": lambda: mk(dark_bg, s03d, z=(1.0, 1.1, 540, 1080), key="03", fog=.1),
 B + "04": lambda: mk(s04, s04d, z=(1.0, 1.06, 540, 820), key="04", fog=.1),
 B + "05": lambda: mk(s04, s05d, z=(1.0, 1.04, 540, 820), key="05", fog=.1),
 B + "06": lambda: mk(s04, s06d, z=(1.0, 1.06, 540, 820), key="06", fog=.1),
 B + "07": lambda: mk(s07, s07d, z=(1.0, 1.1, 540, 800), key="07", fog=.12),
 B + "08": lambda: mk(s07, s08d, z=(1.0, 1.08, 540, 800), key="08", fog=.12),
 B + "09": lambda: mk(dark_bg, s09d, z=(1.0, 1.04, 540, 600), key="09", fog=.1, shake=3),
 B + "10": lambda: mk(s04, s10d, z=(1.0, 1.06, 540, 820), key="10", fog=.1),
 B + "11": lambda: mk(s11, s11d, z=(1.0, 1.05, 540, 1200), key="11", fog=.2),
 B + "12": lambda: mk(s12, s12d, z=(1.0, 1.06, 540, 1000), key="12", fog=.1),
 B + "13": lambda: mk(s04, s13d, z=(1.0, 1.06, 540, 820), key="13", fog=.1),
 B + "14": lambda: mk(s07, s14d, z=(1.0, 1.06, 540, 800), key="14", fog=.12),
 B + "15": lambda: mk(s07, s15d, z=(1.0, 1.14, 540, 860), key="15", fog=.15, fin=.3),
 B + "99": lambda: mk(ad_end, None, z=(1.0, 1.02, 540, 960), fog=.15),
}
SOUND = {"rain_default": 0.08, "waves_default": .14, "drone": 0.95,
         "rain": {}, "waves": {},
         "hits": [(B + "00", .2, 40, .5, 2, "thud"), (B + "02", .3, 880, .05, 6, "bell"), (B + "03", 3.4, 30, .5, 1.5, "thud"),
                  (B + "04", .6, 34, .6, 2, "thud"), (B + "05", .9, 200, .08, 30, "thud"), (B + "05", 3.4, 30, .5, 1.5, "thud"),
                  (B + "07", 1.2, 28, .5, 1.5, "thud"), (B + "09", .2, 40, .4, 2, "thud"), (B + "10", .3, 880, .05, 6, "bell"),
                  (B + "11", 3.4, 200, .1, 30, "thud"), (B + "12", 2.2, 880, .05, 6, "bell"), (B + "13", 1.2, 30, .6, 1.5, "thud"),
                  (B + "15", .5, 26, .8, 1.4, "thud"), (B + "15", 2.2, 26, .9, 1.4, "thud"),
                  (B + "99", .1, 40, .4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=[f"n21_{a}" for a in sys.argv[2:]] or None, name="sheet_n21", at=(0.35, 0.93))
    else: render_episode(EPN, S, DUR, "After Dark - The Sat Nav.mp4", SOUND)
