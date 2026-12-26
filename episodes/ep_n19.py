"""After Dark - The Smart Speaker. Mum's Christmas present, a little smart speaker, wakes at 3am on Boxing Day night. It can hear two people in the room. One in the bed. One in the wardrobe."""
import sys, json; sys.path.insert(0, "/home/claude/ep")
import ep_n9, ep_n13, ep_n17, ep_n18
from ep_n11 import *

EPN = "n19"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = dict(json.load(open(f"{EP}/scripts_{EPN}.json"))[EPN])
CAPT["02"] = "On Boxing Day night, I put it by my bed. And I said, “Goodnight.”"
CAPT["03"] = "At three in the morning, its ring lit up blue. “Sorry... I didn't catch that.”"
CAPT["05"] = "I checked the app. Last request, 2:58... “How long until he's asleep?”"
CAPT["07"] = "So I asked it. “Who else is here?” The ring spun... for a long time."
CAPT["08"] = "“I can hear two people. One in the bed. One in the wardrobe.”"
CAPT["10"] = "I whispered, “Turn on the lights.” It said... “Your guest has asked me not to.”"
CAPT["11"] = "Then my phone buzzed. “New voice added. Name... Guest.”"
CAPT["14"] = "I grabbed the speaker, and said, “Call Mum.”"
CAPT["15"] = "“Calling Mum,” it said. Then, from inside the wardrobe, in Mum's voice... “Hello, love.”"
ep_n9.CAPT.clear(); ep_n9.CAPT.update(CAPT)          # mk() reads its captions from ep_n9
PAD = {"01": .5, "02": .7, "03": .9, "04": .9, "05": .9, "06": .9, "07": .8, "08": 1.0, "09": .9, "10": 1.0, "11": .8, "12": .9, "13": 1.1, "14": .6, "15": 2.8}
DUR = {"n19_00": 2.8}
for k in sorted(CAPT): DUR[f"n19_{k}"] = VO[f"n19_{k}"] + PAD.get(k, .35)
DUR["n19_99"] = 3.6

BLUE = (90, 170, 255); BLUEG = (70, 140, 255); FABRIC = (52, 56, 60); WOODW = (58, 44, 34)
clock = ep_n13.clock; my_hand = ep_n17.my_hand

def beyes(c, x, y, s, a=1.0):
    """Two glowing eyes, the same blue as the speaker's ring."""
    if a <= 0: return
    for sg in (-1, 1):
        glow(c, x + sg * s, y, s * 2.4, .65 * a, BLUEG)
        oval(c, x + sg * s, y, s * .36, s * .22, (200, 228, 255), a)

# ---------- the speaker ----------
def speaker(c, x, y, s, ring=0.0, t=0.0, spin=0.0, L=1.0):
    """A small fabric cylinder; (x, y) is the centre of its top. ring = how lit the light ring is; spin = a bright arc going round."""
    w, h = s, 1.15 * s; ry = .2 * s
    c.new_path(); c.move_to(x - w / 2, y); c.line_to(x - w / 2, y + h); c.curve_to(x - w / 2, y + h + ry * 1.3, x + w / 2, y + h + ry * 1.3, x + w / 2, y + h)
    c.line_to(x + w / 2, y); c.close_path(); shaded(c, FABRIC, x - w / 2, x + w / 2, L)
    rng = np.random.default_rng(2)
    for k in range(int(60 * min(1, s / 120) + 20)):                                    # the fabric dots
        px = x + rng.uniform(-.44, .44) * w; py = y + rng.uniform(.12, 1.0) * h
        dot(c, px, py, max(1, s * .012), (30, 32, 36), .7)
    oval(c, x, y, w / 2, ry, (40, 42, 46))                                             # the top
    oval(c, x, y, w * .36, ry * .72, (26, 28, 30))
    for k in range(4): dot(c, x + (k - 1.5) * s * .09, y, max(1.2, s * .014), (12, 12, 14))   # microphone holes
    if ring > 0:
        glow(c, x, y, s * 1.6, .45 * ring, BLUEG)
        c.save(); c.translate(x, y); c.scale(1, ry / (w / 2)); c.new_path(); c.arc(0, 0, w * .44, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*col(BLUE), .9 * ring); c.set_line_width(max(2, s * .05)); c.stroke()
        if spin:
            a0 = t * 5.0
            c.save(); c.translate(x, y); c.scale(1, ry / (w / 2)); c.new_path(); c.arc(0, 0, w * .44, a0, a0 + 1.1); c.restore()
            c.set_source_rgba(*col((230, 244, 255)), spin * ring); c.set_line_width(max(3, s * .07)); c.stroke()
    c.new_path()

# ---------- the bedroom ----------
WX0, WX1, WY0, WY1 = 60, 440, 380, 1400        # wardrobe
def room(c, L=1.0, open_=1.0, gap=0.0):
    """My bedroom at night: the wardrobe on the left, the bed, the bedside table on the right."""
    vgrad(c, 0, H, (20, 25, 28), (12, 15, 17))
    for k in range(9): c.rectangle(k * 130 + 40, 0, 3, 1440); c.set_source_rgba(0, 0, 0, .2); c.fill()
    c.rectangle(0, 1440, W, 480); c.set_source_rgb(*col((24, 20, 18), L)); c.fill()
    wardrobe(c, L, open_, gap)
    # curtains, top right
    c.rectangle(620, 180, 360, 500); c.set_source_rgb(*col((6, 8, 9))); c.fill()
    for k in range(7): c.rectangle(620 + k * 52, 180, 48, 520); c.set_source_rgb(*col((38 - 4 * (k % 2), 34, 44), L)); c.fill()
    c.rectangle(600, 160, 400, 24); c.set_source_rgb(*col((60, 54, 48))); c.fill()
    # the bed
    rrect(c, 480, 900, 420, 360, 26); shaded(c, (50, 38, 30), 480, 900, .8 * L)
    rrect(c, 450, 1220, 480, 300, 26); shaded(c, (38, 44, 58), 450, 930, .85 * L)
    rrect(c, 520, 1160, 340, 100, 40); c.set_source_rgb(*col((70, 76, 86), .8 * L)); c.fill()
    # bedside table
    rrect(c, 930, 1160, 150, 300, 6); shaded(c, WOODW, 930, 1080, L)
    c.rectangle(940, 1240, 130, 4); c.set_source_rgba(0, 0, 0, .4); c.fill()

def wardrobe(c, L=1.0, open_=0.0, gap=0.0):
    """open_: the doors wide open (an empty dark inside, hangers). gap: the right door opening a crack."""
    x0, x1, y0, y1 = WX0, WX1, WY0, WY1; mid = (x0 + x1) / 2
    rrect(c, x0 - 16, y0 - 30, x1 - x0 + 32, 40, 6); c.set_source_rgb(*col((50, 38, 30), L)); c.fill()
    c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source_rgb(*col((6, 7, 8))); c.fill()                  # the inside
    if open_:
        c.set_source_rgba(*col((60, 60, 60)), .6); c.set_line_width(5); c.move_to(x0 + 20, y0 + 70); c.line_to(x1 - 20, y0 + 70); c.stroke()
        for k in range(4):
            hx = x0 + 70 + k * 80; c.set_line_width(4); c.move_to(hx, y0 + 70); c.line_to(hx - 40, y0 + 120); c.line_to(hx + 40, y0 + 120); c.close_path(); c.stroke()
        for sg, ex in ((-1, x0), (1, x1)):                                                           # the doors swung right back
            poly(c, [(ex, y0), (ex + sg * 70, y0 + 40), (ex + sg * 70, y1 - 40), (ex, y1)], WOODW, L * .8)
        c.new_path(); return
    # left door
    c.rectangle(x0, y0, mid - x0 - 3, y1 - y0); shaded(c, WOODW, x0, mid, L)
    # right door, opening by `gap` pixels
    g = gap
    c.rectangle(mid + 3 + g, y0, x1 - mid - 3 - g * .6, y1 - y0); shaded(c, WOODW, mid + g, x1, L)
    if g > 1: poly(c, [(mid + 3 + g, y0), (mid + 3 + g + 18, y0 - 6), (mid + 3 + g + 18, y1 + 6), (mid + 3 + g, y1)], (90, 70, 54), L)
    for x in (x0 + 24, mid + 24 + g):
        c.rectangle(x, y0 + 30, (x1 - mid) - 54 - (g * .6 if x > mid else 0), y1 - y0 - 60); c.set_source_rgba(0, 0, 0, .18); c.set_line_width(4); c.stroke()
    for x in (mid - 22, mid + 22 + g): dot(c, x, (y0 + y1) / 2, 9, (150, 130, 90), L)
    c.new_path()

def me_in_bed(c, x=690, y=1060, sit=0.0, wide=0.0, L=1.0):
    k = (6, 7, 8); dy = -80 * sit
    oval(c, x, y + 150 + dy, 170, 170, k)
    oval(c, x, y + dy, 88, 100, k)
    rrect(c, 470, 1200, 440, 170, 60); c.set_source_rgb(*col((46, 52, 66), L)); c.fill()          # duvet pulled up
    for sg in (-1, 1): oval(c, x + sg * 30, y - 6 + dy, 11, 8 + 6 * wide, (230, 236, 232), .9)
    for sg in (-1, 1): dot(c, x + sg * 30, y - 5 + dy, 4.5, (10, 10, 10))

def dark_bg(c): vgrad(c, 0, H, (6, 8, 10), (12, 15, 17))

def table_close(c):
    """Close on the bedside table: the lamp and the speaker."""
    vgrad(c, 0, H, (14, 18, 21), (8, 10, 12))
    for k in range(9): c.rectangle(k * 130 + 40, 0, 3, 1200); c.set_source_rgba(0, 0, 0, .2); c.fill()
    rrect(c, 0, 1180, W, 760, 10); shaded(c, WOODW, 0, W, .9)
    c.rectangle(0, 1180, W, 22); c.set_source_rgb(*col((84, 64, 48))); c.fill()

def lamp(c, x, base, s, on=0.0):
    poly(c, [(x - .45 * s, base - 1.5 * s), (x + .45 * s, base - 1.5 * s), (x + .7 * s, base - .85 * s), (x - .7 * s, base - .85 * s)], (120, 112, 96))
    c.rectangle(x - .05 * s, base - .85 * s, .1 * s, .8 * s); c.set_source_rgb(*col((70, 64, 56))); c.fill()
    oval(c, x, base - .04 * s, .4 * s, .1 * s, (60, 54, 48))
    if on: glow(c, x, base - 1.1 * s, 2 * s, .5 * on, (255, 220, 160))

# ---------- the phone ----------
def app_log(hl=0.0):
    def scr(c, w, h, t):
        vgrad(c, 0, h, (14, 18, 22), (8, 10, 12))
        itext(c, "‹", 30, 120, 60, (200, 210, 210)); itext(c, "Solace Home", w / 2, 112, 38, (236, 242, 240), 1, True, True)
        itext(c, "Bedroom speaker · Activity", w / 2, 162, 26, (140, 170, 210), 1, False, True)
        speaker(c, w / 2, 230, 120, ring=.8, t=t)
        y = 470
        itext(c, "TODAY", 34, y, 26, (130, 146, 148))
        rows = [("02:58", "“How long until he's", "asleep?”", True), ("23:48", "“Goodnight.”", None, False)]
        for j, (ck, l1, l2, hot) in enumerate(rows):
            yy = y + 24 + j * 200
            p = ease(cl((t - hl) / .5)) if hot else 0
            rrect(c, 24, yy, w - 48, 170, 22); c.set_source_rgba(*col((40, 70, 120) if hot else (255, 255, 255)), (.25 + .35 * p) if hot else .07); c.fill()
            itext(c, ck, 50, yy + 62, 32, (236, 242, 240)); itext(c, l1, 170, yy + 62, 30, (236, 242, 240) if hot else (170, 186, 186), 1, hot)
            if l2: itext(c, l2, 170, yy + 110, 30, (236, 242, 240), 1, True)
        itext(c, "CHRISTMAS DAY", 34, y + 470, 26, (130, 146, 148))
        rrect(c, 24, y + 494, w - 48, 110, 22); c.set_source_rgba(1, 1, 1, .07); c.fill()
        itext(c, "10:02", 50, y + 560, 32, (236, 242, 240)); itext(c, "“Play Christmas songs.”", 170, y + 560, 30, (170, 186, 186), 1, False)
    return scr

def lock27(time_, banner_at=None):
    def scr(c, w, h, t):
        vgrad(c, 0, h, (20, 36, 58), (8, 12, 20))
        for k in range(3): glow(c, w * (.2 + .3 * k), h * (.75 + .05 * k), 300, .12, (60, 100, 160))
        itext(c, "Sunday 27 December", w / 2, 170, 30, (200, 215, 230), .9, False, True)
        text_center(c, time_, w / 2, 330, 170, (230, 238, 244))
        if banner_at is not None:
            p = ease(cl((t - banner_at) / .35))
            if p > 0:
                y = 430 - 60 * (1 - p)
                rrect(c, 26, y, w - 52, 200, 30); c.set_source_rgba(.88, .92, .95, .92 * p); c.fill()
                rrect(c, 50, y + 30, 70, 70, 18); c.set_source_rgba(*col((22, 30, 44)), p); c.fill()
                c.save(); c.translate(85, y + 65); c.scale(1, .5); c.new_path(); c.arc(0, 0, 22, 0, 2 * math.pi); c.restore()
                c.set_source_rgba(*col(BLUE), p); c.set_line_width(6); c.stroke()
                itext(c, "SOLACE HOME", 140, y + 60, 28, (16, 22, 28), p); itext(c, "now", w - 100, y + 60, 26, (70, 80, 90), p, False)
                itext(c, "New voice added.", 140, y + 112, 32, (30, 38, 46), p, True)
                itext(c, "Name: Guest", 140, y + 162, 32, (30, 38, 46), p, False)
    return scr

# ---------- scenes ----------
def title(c): ad_title(c, "THE SMART SPEAKER")

def s01(c):
    vgrad(c, 0, H, (16, 18, 22), (10, 12, 14))
    for k in range(40):                                                            # fairy lights in the dark
        rng = np.random.default_rng(k); x = rng.uniform(0, W); y = 200 + rng.uniform(0, 500)
        glow(c, x, y, 40, .25, ((255, 200, 120), (120, 200, 255), (255, 120, 120))[k % 3])
    rrect(c, 0, 1200, W, 760, 10); shaded(c, WOODW, 0, W, .9)
    poly(c, [(120, 1230), (460, 1180), (520, 1420), (90, 1460)], (150, 30, 44), .9)            # ripped wrapping paper
    poly(c, [(640, 1210), (980, 1250), (960, 1450), (700, 1420)], (150, 30, 44), .9)
    for k in range(8): c.set_source_rgba(1, 1, 1, .15); c.set_line_width(3); c.move_to(140 + k * 45, 1225 - k * 6); c.line_to(120 + k * 50, 1450); c.stroke()
    rrect(c, 330, 1060, 420, 330, 10); shaded(c, (210, 210, 206), 330, 750, .85)                   # the box
    c.rectangle(350, 1080, 380, 290); c.set_source_rgb(*col((20, 22, 26))); c.fill()
    # the gift tag
    poly(c, [(700, 960), (920, 920), (950, 1040), (730, 1080)], (220, 210, 186))
    c.save(); c.translate(825, 1000); c.rotate(-.18)
    c.select_font_face("Inter", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); c.set_font_size(30)
    c.set_source_rgb(*col((150, 30, 44))); c.move_to(-95, 8); c.show_text("Love, Mum x"); c.restore(); c.new_path()
def s01d(c, t, T):
    a = ease(cl((t - 3.2) / .5))
    speaker(c, 540, 1010 - 60 * ease(cl(t / 2.5)), 260, ring=a, t=t, spin=a)

def s02(c): room(c, open_=1.0)
def s02d(c, t, T):
    me_in_bed(c)
    f = cl((t - 3.4) / .2) * cl((4.8 - t) / .6)
    speaker(c, 1005, 1060, 90, ring=f, t=t); clock(c, 180, 200, "23:48", .85)

def s03(c): table_close(c)
def s03d(c, t, T):
    a = ease(cl((t - .6) / .4))
    lamp(c, 230, 1190, 300); speaker(c, 640, 820, 330, ring=a, t=t, spin=a); clock(c, 180, 200, "03:00", .85)

def s04(c): room(c, open_=0.0)
def s04d(c, t, T):
    me_in_bed(c, sit=ease(cl(t / 1.5)), wide=.6); speaker(c, 1005, 1060, 90, ring=.8, t=t); clock(c, 180, 200, "03:00", .85)

def s05(c): dark_bg(c)
def s05d(c, t, T): phone(c, app_log(hl=3.0), 540, 800, -.03, 0, t, s=1.1)

def s06(c): table_close(c)
def s06d(c, t, T):
    a = ease(cl((t - .8) / 2.4))
    # a dark head and shoulder leaning in from the left, its mouth right by the microphone
    hx = -60 + 300 * a
    k = (4, 5, 6)
    oval(c, hx - 60, 1150, 320, 330, k, .96)                                   # shoulder
    oval(c, hx, 640, 220, 260, k, .96)                                         # head
    poly(c, [(hx + 190, 560), (hx + 280, 690), (hx + 200, 720)], k, .96)        # nose
    poly(c, [(hx + 200, 720), (hx + 250, 760), (hx + 200, 800), (hx + 230, 830), (hx + 150, 900)], k, .96)   # lips and chin
    c.new_path(); c.arc(hx, 640, 222, -1.2, .9); c.set_source_rgba(*col(BLUE), .25 * a); c.set_line_width(5); c.stroke(); c.new_path()
    speaker(c, 640, 820, 330, ring=.85, t=t)
    glow(c, hx + 200, 720, 200, .15 * a, BLUEG)

def s07(c): table_close(c)
def s07d(c, t, T): lamp(c, 230, 1190, 300); speaker(c, 640, 820, 330, ring=1.0, t=t, spin=1.0); clock(c, 180, 200, "03:04", .85)

def s08(c): room(c, open_=0.0)
def s08d(c, t, T):
    p = .7 + .3 * math.sin(t * 6)
    me_in_bed(c, sit=1.0, wide=1.0); speaker(c, 1005, 1060, 90, ring=p, t=t, spin=1.0)
    hl = ease(cl((t - 3.0) / .8))
    c.rectangle(WX0, WY0, WX1 - WX0, WY1 - WY0); c.set_source_rgba(*col(BLUE), .07 * hl); c.fill()

def s09(c):
    vgrad(c, 0, H, (16, 20, 23), (10, 12, 14))
    c.save(); c.translate(540 - 2.2 * 250, 1600 - 2.2 * WY1); c.scale(2.2, 2.2); wardrobe(c, 1.0, 0.0, 0.0); c.restore()
def s09d(c, t, T): pass

def s10(c): table_close(c)
def s10d(c, t, T):
    press = ease(cl((t - 2.2) / .3)) * cl((3.4 - t) / .3)
    lamp(c, 230, 1190, 300, on=0.0)
    my_hand(c, 300, 1380, 110, up=.6 + .3 * press)
    speaker(c, 720, 820, 300, ring=.75 + .25 * math.sin(t * 7), t=t); clock(c, 180, 200, "03:06", .85)

def s11(c): dark_bg(c)
def s11d(c, t, T): phone(c, lock27("03:07", banner_at=.3), 540, 800, .02, cl((t - .3) / .1) * cl((1.3 - t) / .2), t, s=1.1)

def s12d(c, t, T):
    s09(c)
    g = 26 * ease(cl((t - .5) / 1.8))
    vgrad(c, 0, H, (16, 20, 23), (10, 12, 14))
    c.save(); c.translate(540 - 2.2 * 250, 1600 - 2.2 * WY1); c.scale(2.2, 2.2); wardrobe(c, 1.0, 0.0, g); c.restore()

def s13d(c, t, T):
    vgrad(c, 0, H, (16, 20, 23), (10, 12, 14))
    c.save(); c.translate(540 - 2.2 * 250, 1600 - 2.2 * WY1); c.scale(2.2, 2.2); wardrobe(c, .9, 0.0, 26); c.restore()
    gx = 540 + 2.2 * 16
    e = ease(cl((t - 1.2) / .7))
    beyes(c, gx, 640, 30, e)

def s14(c): table_close(c)
def s14d(c, t, T):
    g = ease(cl((t - .3) / .8))
    speaker(c, 600, 820 - 120 * g, 330, ring=.9, t=t, spin=.6)
    my_hand(c, 600 + 130, 1500 - 140 * g, 150, up=.4)

def s15(c): room(c, L=.8, open_=0.0, gap=26)
def s15d(c, t, T):
    me_in_bed(c, sit=1.0, wide=1.0)
    speaker(c, 760, 1150, 90, ring=1.0, t=t, spin=1.0)
    e = cl((t - 1.0) / .5)
    beyes(c, (WX0 + WX1) / 2 + 16, 620, 12, e)
    w = ease(cl((t - 4.6) / 1.0))
    for k in range(3):                                                         # the voice from the gap
        r = 40 + ((t * 120 + k * 60) % 180)
        c.new_path(); c.arc((WX0 + WX1) / 2 + 16, 900, r, -.6, .6); c.set_source_rgba(*col(BLUE), .5 * w * (1 - r / 220)); c.set_line_width(4); c.stroke()
    c.new_path(); clock(c, 180, 200, "03:09", .85)

B = "n19_"
S = {
 B + "00": lambda: mk(title, None, z=(1.0, 1.04, 540, 800), fog=.15, bright=1.1),
 B + "01": lambda: mk(s01, s01d, z=(1.0, 1.06, 540, 1100), key="01", fog=.15),
 B + "02": lambda: mk(s02, s02d, z=(1.0, 1.05, 600, 1000), key="02", fog=.15),
 B + "03": lambda: mk(s03, s03d, z=(1.0, 1.08, 600, 850), key="03", fog=.1),
 B + "04": lambda: mk(s04, s04d, z=(1.0, 1.06, 600, 1000), key="04", fog=.15),
 B + "05": lambda: mk(s05, s05d, z=(1.0, 1.06, 540, 800), key="05", fog=.05),
 B + "06": lambda: mk(s06, s06d, z=(1.0, 1.1, 560, 820), key="06", fog=.15),
 B + "07": lambda: mk(s07, s07d, z=(1.0, 1.1, 640, 850), key="07", fog=.1),
 B + "08": lambda: mk(s08, s08d, z=(1.0, 1.18, 300, 900), key="08", fog=.15),
 B + "09": lambda: mk(s09, s09d, z=(1.0, 1.06, 540, 900), key="09", fog=.15),
 B + "10": lambda: mk(s10, s10d, z=(1.0, 1.05, 540, 900), key="10", fog=.1),
 B + "11": lambda: mk(s11, s11d, z=(1.0, 1.04, 540, 800), key="11", fog=.05),
 B + "12": lambda: mk(s09, s12d, z=(1.0, 1.08, 560, 800), key="12", fog=.15, shake=2),
 B + "13": lambda: mk(s09, s13d, z=(1.05, 1.25, 580, 640), key="13", fog=.12),
 B + "14": lambda: mk(s14, s14d, z=(1.0, 1.05, 600, 800), key="14", fog=.1, shake=3),
 B + "15": lambda: mk(s15, s15d, z=(1.0, 1.12, 400, 900), key="15", fog=.15, fin=.3),
 B + "99": lambda: mk(ad_end, None, z=(1.0, 1.02, 540, 960), fog=.15),
}
SOUND = {"rain_default": 0.1, "waves_default": .05, "drone": 0.95,
         "rain": {}, "waves": {},
         "hits": [(B + "00", .2, 40, .5, 2, "thud"), (B + "01", 3.2, 1300, .03, 10, "bell"), (B + "02", 3.4, 1500, .02, 12, "bell"),
                  (B + "03", .6, 1500, .04, 10, "bell"), (B + "05", 3.0, 30, .5, 1.5, "thud"), (B + "06", .8, 34, .5, 2, "thud"),
                  (B + "08", .1, 1400, .03, 12, "bell"), (B + "09", .1, 30, .6, 1.5, "thud"), (B + "10", 2.3, 300, .1, 30, "thud"),
                  (B + "11", .3, 1800, .03, 14, "bell"), (B + "12", .5, 60, .5, 3, "thud"), (B + "13", 1.2, 26, .8, 1.5, "thud"),
                  (B + "14", .3, 200, .1, 30, "thud"), (B + "15", 4.6, 26, .9, 1.4, "thud"), (B + "99", .1, 40, .4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=[f"n19_{a}" for a in sys.argv[2:]] or None, name="sheet_n19", at=(0.35, 0.93))
    else: render_episode(EPN, S, DUR, "After Dark - The Smart Speaker.mp4", SOUND)
