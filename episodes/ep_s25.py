import sys, json; sys.path.insert(0, "/home/claude/ep")
from style2 import *
import ep_s24 as E4
from ep_s24 import glow, ticket_front, thumb, dark, AMBER, TW, TH
from ep_s23 import fog_band, harbour_bg

EPN = "s25"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = {
 "01": "Dex didn't say a word, all the way back to Fifth Street.",
 "02": "He took down the first ledger the shop ever kept.",
 "03": "Ticket number one. Twenty years ago. One gold locket. Never collected.",
 "04": "So whoever wrote that note still had the ticket.",
 "05": "He opened the locket. A woman. And a little boy.",
 "06": "“Delia Kane,” said Dex. “My mother.”",
 "07": "“She taught me every lock I know.”",
 "08": "“Then one night, her boat came back without her.”",
 "09": "Nova checked the payroll. D.K. Port Authority. 18k.",
 "10": "“That was this year, Dex. The dead don't get paid.”",
 "11": "Then the shop phone rang. 3:02 in the morning.",
 "12": "“Hello, Dexter,” said a voice he hadn't heard in twenty years. “You still have something of mine.”",
 "13": "Dex looked up. Across the street, the phone box was lit.",
 "14": "And his mother was standing in it.",
}
PAD = {"04": .7, "06": .9, "08": .9, "10": .8, "13": .8, "14": 2.6}
DUR = {f"{EPN}_00": 3.0}
for k in sorted(CAPT): DUR[f"{EPN}_{k}"] = VO[f"{EPN}_{k}"] + PAD.get(k, 0.45)
DUR[f"{EPN}_99"] = 4.0
E4.CAPT = CAPT; mk = E4.mk            # same frame maker, this episode's captions
GOLD = (255, 214, 120)
TWO = 2 * math.pi

# ---------- props ----------
def st(c, rgb, w, a=1.0): c.set_source_rgba(*col(rgb), a); c.set_line_width(w); c.stroke()
def fl(c, rgb, a=1.0): c.set_source_rgba(*col(rgb), a); c.fill()
def fp(c, rgb, a=1.0): c.set_source_rgba(*col(rgb), a); c.fill_preserve()

def delia(c, x, y, s, rim=GOLD, fill=(14, 9, 26), a=1.0, eyes=0.0):
    """Dex's mother: wavy bob, drop earrings, high coat collar. y = bottom of shoulders."""
    if a < 1: c.push_group()
    silhouette(c, x, y, s, "x", rim=rim, fill=fill)
    # bob hair in one outline
    hy = y - 1.3 * s
    c.new_path(); c.move_to(x - .30 * s, hy + .36 * s)
    c.curve_to(x - .66 * s, hy + .46 * s, x - .60 * s, hy + .10 * s, x - .52 * s, hy - .08 * s)
    c.curve_to(x - .50 * s, hy - .62 * s, x - .05 * s, hy - .66 * s, x + .08 * s, hy - .56 * s)
    c.curve_to(x + .55 * s, hy - .56 * s, x + .54 * s, hy - .10 * s, x + .54 * s, hy + .02 * s)
    c.curve_to(x + .64 * s, hy + .20 * s, x + .60 * s, hy + .46 * s, x + .30 * s, hy + .36 * s)
    c.curve_to(x + .42 * s, hy + .10 * s, x + .36 * s, hy - .16 * s, x + .12 * s, hy - .24 * s)
    c.curve_to(x - .10 * s, hy - .12 * s, x - .34 * s, hy - .10 * s, x - .30 * s, hy + .36 * s); c.close_path()
    fp(c, (70, 34, 66)); st(c, rim, max(2, s * .02))
    for sg in (-1, 1):
        c.new_path(); c.arc(x + sg * .33 * s, hy + .44 * s, .035 * s, 0, TWO); fl(c, (255, 240, 200))
        c.move_to(x + sg * .06 * s, y - .42 * s); c.line_to(x + sg * .34 * s, y - .98 * s); c.line_to(x + sg * .52 * s, y - .68 * s); c.close_path(); fp(c, (52, 26, 60)); st(c, rim, max(2, s * .016))
    if eyes > 0:
        for sg in (-1, 1): c.new_path(); c.arc(x + sg * .13 * s, hy + .02 * s, .028 * s, 0, TWO); fl(c, (255, 244, 220), eyes)
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(a)

def boy(c, x, y, s, rim=TEAL, fill=(14, 9, 26)):
    silhouette(c, x, y, s, "x", rim=rim, fill=fill)
    hy = y - 1.3 * s
    c.new_path(); c.move_to(x - .37 * s, hy - .06 * s); c.curve_to(x - .42 * s, hy - .6 * s, x + .42 * s, hy - .6 * s, x + .37 * s, hy - .06 * s)
    for k in range(5): c.line_to(x + (.28 - k * .15) * s, hy - (.22 if k % 2 == 0 else .08) * s)
    c.close_path(); fp(c, (40, 60, 80)); st(c, rim, max(2, s * .02))

def guitar(c, x, y, s, rgb):
    c.save(); c.translate(x, y); c.rotate(.12)
    c.rectangle(-.05 * s, -1.1 * s, .1 * s, .9 * s); fp(c, (30, 18, 40)); st(c, rgb, 3)
    for yy, r in ((-.18, .2), (.16, .28)): c.new_path(); c.arc(0, yy * s, r * s, 0, TWO); fp(c, tuple(int(v * .35) for v in rgb)); st(c, rgb, 4)
    c.new_path(); c.arc(0, 0, .08 * s, 0, TWO); fl(c, (8, 5, 14)); c.restore()

def counter(c, y):
    c.rectangle(0, y, W, H - y); fl(c, (40, 24, 46)); c.rectangle(0, y, W, 10); fl(c, AMBER, .7)
    for k in range(4): rrect(c, 40 + k * 260, y + 70, 220, 330, 10); st(c, (90, 56, 90), 4)

def shop(c, y=1300):
    lamp_room(c, 540)
    for x, yy, g in ((130, 620, (236, 72, 153)), (960, 640, (45, 226, 214))): guitar(c, x, yy, 260, g)
    for x0 in (30, 790):
        c.rectangle(x0, 1010, 260, 12); fl(c, (90, 56, 90))
        for k in range(4): rrect(c, x0 + 14 + k * 60, 1010 - 60 - (k % 2) * 30, 44, 60 + (k % 2) * 30, 6); fp(c, (44, 26, 62)); st(c, (130, 90, 140), 2)
    counter(c, y)

def serif(c, s, x, y, size, rgb, a=1.0, it=True, bold=False):
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC if it else cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size); c.move_to(x, y); c.set_source_rgba(*col(rgb), a); c.show_text(s)

def stamp(c, s, x, y, size, a, rot=-.12, rgb=(200, 30, 50)):
    if a <= 0: return
    a = min(1, a); k = 1 + 1.2 * (1 - a); c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    c.select_font_face("Anton", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size); xb, yb, tw, th, xa, ya = c.text_extents(s)
    rrect(c, -tw / 2 - 24, -th / 2 - 22, tw + 48, th + 44, 12); st(c, rgb, 9, a)
    c.move_to(-tw / 2 - xb, -th / 2 - yb); c.set_source_rgba(*col(rgb), a); c.show_text(s); c.restore()

def locket(c, x, y, s, o):
    """o 0..1 opening. Left half swings out to show the portraits."""
    c.save(); c.translate(x, y)
    for sg in (-1, 1): c.move_to(.95 * s * o, -1.08 * s); c.curve_to(.95 * s * o + sg * .2 * s, -2.0 * s, sg * .8 * s, -3 * s, sg * 1.1 * s, -4.5 * s); st(c, GOLD, 7)
    off = .95 * s * o
    def oval(cx, w, rgb):
        c.save(); c.translate(cx, 0); c.scale(max(.02, w), 1.22); c.new_path(); c.arc(0, 0, .9 * s, 0, TWO); c.restore(); c.set_source_rgb(*col(rgb)); c.fill_preserve(); st(c, (150, 96, 40), 8)
    def port(cx, w, who):
        c.save(); c.translate(cx, 0); c.scale(max(.02, w), 1.0); c.save(); c.scale(1, 1.22); c.new_path(); c.arc(0, 0, .74 * s, 0, TWO); c.restore(); fp(c, (252, 226, 176)); c.clip()
        glow(c, 0, 0, .9 * s, (255, 170, 120), .5); who(c, 0, .95 * s, .68 * s, rim=(120, 60, 60), fill=(60, 28, 48)) ; c.restore()
    oval(off, 1, (244, 196, 96)); port(off, 1, boy) if o > .02 else None
    k = math.cos(math.pi * o)
    if k > 0:
        c.save(); c.translate(off - .9 * s * (1 - k), 0); oval(0, k, (250, 206, 110))
        if k > .2: serif(c, "D.K.", -.42 * s * k, .14 * s, .42 * s * k, (130, 76, 30), bold=True)
        c.restore()
    else: oval(off - .95 * s + .95 * s * k, -k, (244, 196, 96)); port(off - .95 * s + .95 * s * k, -k, delia)
    c.restore()

def padlock(c, x, y, s, o):
    c.save(); c.translate(x, y)
    c.save(); c.translate(0, -.35 * s * o); c.move_to(-.42 * s, -.2 * s if o < .1 else -.42 * s); c.line_to(-.42 * s, -.8 * s); c.arc(0, -.8 * s, .42 * s, math.pi, TWO); c.line_to(.42 * s, -.2 * s)
    st(c, (200, 210, 230), .17 * s); c.restore()
    rrect(c, -.75 * s, -.4 * s, 1.5 * s, 1.25 * s, .14 * s); fp(c, (150, 96, 40)); st(c, GOLD, 7)
    c.new_path(); c.arc(0, .12 * s, .15 * s, 0, TWO); fl(c, (16, 8, 14)); c.move_to(-.06 * s, .14 * s); c.line_to(.06 * s, .14 * s); c.line_to(.1 * s, .5 * s); c.line_to(-.1 * s, .5 * s); c.close_path(); fl(c, (16, 8, 14)); c.restore()

def old_phone(c, x, y, s, lift=0.0, ring=0.0, t=0.0):
    c.save(); c.translate(x + ring * math.sin(t * 90) * 5, y)
    c.move_to(-.75 * s, 0); c.curve_to(-.7 * s, -.5 * s, -.4 * s, -.55 * s, -.32 * s, -.8 * s); c.line_to(.32 * s, -.8 * s); c.curve_to(.4 * s, -.55 * s, .7 * s, -.5 * s, .75 * s, 0); c.close_path(); fp(c, (24, 14, 40)); st(c, PINK, 7)
    c.new_path(); c.arc(0, -.34 * s, .27 * s, 0, TWO); fp(c, (232, 214, 170)); st(c, PINK, 5)
    for k in range(10): a = .5 + k * .53; c.new_path(); c.arc(.19 * s * math.cos(a), -.34 * s + .19 * s * math.sin(a), .035 * s, 0, TWO); fl(c, (24, 14, 40))
    c.save(); c.translate(0, -.9 * s - ring * abs(math.sin(t * 45)) * .08 * s); c.rotate(ring * math.sin(t * 70) * .05)
    handset(c, s); c.restore(); c.restore()

def handset(c, s):
    c.move_to(-.82 * s, .16 * s); c.curve_to(-.86 * s, -.3 * s, .86 * s, -.3 * s, .82 * s, .16 * s); c.line_to(.48 * s, .16 * s); c.curve_to(.46 * s, -.04 * s, -.46 * s, -.04 * s, -.48 * s, .16 * s); c.close_path(); fp(c, (36, 20, 56)); st(c, PINK, 7)

def phone_box(c, x, y, h, on, who=0.0, hand=0.0, eyes=0.0):
    w = .42 * h; x0, y0 = x - w / 2, y - h
    if on > 0: glow(c, x, y - .5 * h, .95 * h, (255, 200, 120), .42 * on)
    c.rectangle(x0, y0, w, h); fl(c, (22, 12, 34))
    g = cairo.LinearGradient(0, y0, 0, y); g.add_color_stop_rgba(0, 1, .9, .62, .95 * on); g.add_color_stop_rgba(1, .85, .45, .4, .75 * on)
    c.rectangle(x0 + .08 * w, y0 + .16 * h, .84 * w, .78 * h); c.set_source(g); c.fill()
    if who > 0:
        c.save(); c.rectangle(x0 + .08 * w, y0 + .16 * h, .84 * w, .78 * h); c.clip()
        s = .27 * h; delia(c, x, y - .12 * h, s * .62, rim=(255, 236, 190), fill=(20, 8, 24), a=who, eyes=eyes)
        c.rectangle(x - .58 * s, y - .125 * h, 1.16 * s, .2 * h); fl(c, (20, 8, 24), who)
        # receiver at the ear
        c.save(); c.translate(x - .34 * s, y - .12 * h - .80 * s); c.rotate(-1.35); c.scale(.28 * s / 100, .28 * s / 100); c.set_tolerance(.3); handset(c, 100); c.restore()
        if hand > 0:
            hx, hy = x + .46 * s, y - .12 * h + .35 * s - hand * .95 * s
            c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(x + .5 * s, y); c.line_to(hx, hy + .12 * s); st(c, (20, 8, 24), .17 * s)
            c.new_path(); c.arc(hx, hy, .11 * s, 0, TWO); fl(c, (20, 8, 24))
            for k in range(5): a = -2.5 + k * .42; c.move_to(hx, hy); c.line_to(hx + .24 * s * math.cos(a), hy + .24 * s * math.sin(a)); st(c, (20, 8, 24), .06 * s)
            c.set_line_cap(cairo.LINE_CAP_BUTT)
        c.restore()
    for k in range(1, 3): c.rectangle(x0 + .08 * w + k * .28 * w - 3, y0 + .16 * h, 6 if h > 900 else 3, .78 * h); fl(c, (60, 20, 44), .9)
    for k in range(1, 5): c.rectangle(x0 + .08 * w, y0 + .16 * h + k * .156 * h - 3, .84 * w, 6 if h > 900 else 3); fl(c, (60, 20, 44), .9)
    c.rectangle(x0, y0, w, h); st(c, PINK, max(3, h * .006))
    c.move_to(x0 - .03 * w, y0); c.curve_to(x0 + .1 * w, y0 - .1 * h, x0 + .9 * w, y0 - .1 * h, x0 + 1.03 * w, y0); c.close_path(); fp(c, (52, 18, 48)); st(c, PINK, max(3, h * .006))
    c.rectangle(x0 + .08 * w, y0 + .035 * h, .84 * w, .085 * h); fl(c, (255, 236, 200), .25 + .75 * on); text_center(c, "TELEPHONE", x, y0 + .1 * h, .062 * h, (40, 14, 34))

def street(c):
    synth_sky(c, 1100); skyline(c, 900, 240, dim=.7, seed=6)
    r = np.random.default_rng(12); cols = [(60, 26, 84), (34, 26, 78), (74, 28, 70)]
    for k in range(4):
        x = k * 280 - 20; hh = 420 + (k * 97) % 190; c.rectangle(x, 1180 - hh, 270, hh); fp(c, cols[k % 3]); st(c, TEAL, 3, .7)
        for j in range(6):
            c.rectangle(x + 40 + (j % 2) * 120, 1180 - hh + 50 + (j // 2) * 120, 66, 78); fp(c, (14, 8, 28) if r.random() < .8 else (255, 200, 110)); st(c, TEAL, 2, .5)
    vgrad(c, 1180, H, (34, 18, 54), (8, 4, 16)); c.rectangle(0, 1180, W, 12); fl(c, (90, 60, 120))

# ---------- scenes ----------
def s01(c): vgrad(c, 0, H, (8, 5, 16), (4, 2, 8))
def s01d(c, t, T):
    c.save(); c.move_to(150, 520); c.line_to(930, 520); c.line_to(1060, 1290); c.line_to(20, 1290); c.close_path(); c.clip()
    synth_sky(c, 900); skyline(c, 900, 260, seed=4); vgrad(c, 900, 1400, (30, 14, 46), (10, 5, 20))
    for k in range(7):
        f = ((k / 7 + t * .55) % 1) ** 2.2
        c.rectangle(540 - 3 - 12 * f, 900 + 480 * f, 6 + 24 * f, 8 + 60 * f); fl(c, (255, 255, 255), .8)
        for sg in (-1, 1):
            x, y = 540 + sg * (50 + 780 * f), 895 - 420 * f; c.move_to(x, 900 + 300 * f); c.line_to(x, y); st(c, (60, 40, 80), 2 + 8 * f); glow(c, x, y, 20 + 130 * f, (255, 210, 130), .9)
    # wipers
    a = .5 + .5 * math.sin(t * 3.4)
    c.restore()
    c.save(); c.move_to(150, 520); c.line_to(930, 520); c.line_to(1060, 1290); c.line_to(20, 1290); c.close_path(); c.clip()
    for x in (260, 700): an = -2.9 + 1.5 * a; c.move_to(x, 1300); c.line_to(x + 520 * math.cos(an), 1300 + 520 * math.sin(an)); st(c, (6, 4, 12), 14)
    c.restore()
    c.move_to(150, 520); c.line_to(930, 520); c.line_to(1060, 1290); c.line_to(20, 1290); c.close_path(); st(c, TEAL, 6)
    rrect(c, 420, 545, 240, 80, 24); fp(c, (16, 10, 28)); st(c, PINK, 4)
    c.rectangle(0, 1290, W, H); fl(c, (12, 7, 22)); 
    silhouette(c, 270, H + 70, 400, "nova", rim=PINK); silhouette(c, 810, H + 110, 400, "x", rim=TEAL)
def s02(c): shop(c)
def ledger_shut(c, x, y, s):
    rrect(c, x - s, y - .34 * s, 2 * s, .34 * s, 14); fp(c, (110, 34, 50)); st(c, GOLD, 5); c.rectangle(x - .94 * s, y - .25 * s, 1.94 * s, .16 * s); fl(c, (232, 214, 170))
    for k in range(4): c.rectangle(x - .94 * s, y - .225 * s + k * .036 * s, 1.9 * s, 2); fl(c, (150, 120, 90))
def s02d(c, t, T):
    silhouette(c, 540, 1310, 400, "dex"); c.save(); c.rectangle(0, 1300, W, H); c.clip(); counter(c, 1300); c.restore()
    p = min(1, max(0, (t - .5) / .55)); y = 1330 - 520 * (1 - p ** 2)
    ledger_shut(c, 540, y, 270)
    for sg in (-1, 1): thumb(c, 540 + sg * 285, y - 70, 70, -sg * 1.0)
    if p >= 1:
        q = t - 1.05
        for k in range(16):
            a = math.pi * (1 + k / 15); r = 220 + 330 * (1 - math.exp(-2 * q)); c.new_path(); c.arc(540 + 1.1 * r * math.cos(a), 1310 + .5 * r * math.sin(a), 34 + 26 * q, 0, TWO); fl(c, (220, 200, 190), max(0, .22 - .11 * q))
def ledger(c, t, T):
    c.save(); c.translate(540, 820); c.rotate(-.02)
    rrect(c, -480, -520, 960, 1080, 16); fl(c, (110, 34, 50)); c.rectangle(-455, -500, 910, 1040); fl(c, (238, 222, 182))
    text_center(c, "CALLOWAY PAWN & LOAN", 0, -400, 66, (70, 24, 40)); serif(c, "Ledger No. 1", -130, -340, 40, (90, 50, 50))
    for k in range(8): c.rectangle(-420, -280 + k * 100, 840, 3); fl(c, (120, 140, 190), .55)
    for x in (-215, 175): c.rectangle(x, -290, 3, 800); fl(c, (200, 90, 100), .5)
    ink = (30, 20, 80); n = lambda a: int(max(0, (t - a) * 24))
    c.select_font_face("DejaVu Serif")
    serif(c, "0001"[:n(.2)], -400, -205, 62, (190, 30, 50), it=False, bold=True)
    serif(c, "20 years ago"[:n(1.5)], -195, -205, 48, ink); serif(c, "Gold locket"[:n(2.7)], -195, -105, 54, ink, bold=True)
    for k, s in enumerate(["0002", "0003", "0004", "0005"]): serif(c, s, -400, 95 + k * 100, 46, ink, .3, it=False); serif(c, ["Wrist watch", "Violin", "Camera", "Wedding ring"][k], -195, 95 + k * 100, 46, ink, .3); serif(c, "Paid", 215, 95 + k * 100, 46, ink, .3)
    stamp(c, "NEVER COLLECTED", 90, 10, 92, (t - 4.4) / .18, rot=-.1); c.restore()
def s04d(c, t, T):
    p = ease((t - .2) / .8); s = .62
    # stub (from the ledger) below, ticket slides down to meet it
    def stub():
        c.rectangle(-TW / 2, 0, TW, 330); fl(c, (244, 196, 120)); text_center(c, "SHOP COPY", 0, 120, 70, (70, 24, 40)); text_center(c, "No. 0001", 0, 260, 120, (190, 30, 50))
    c.save(); c.translate(540, 1105); c.rotate(-.03); c.scale(s, s); stub(); c.restore()
    c.save(); c.translate(540 + 420 * (1 - p), 1100 - 285 - 240 * (1 - p)); c.rotate(-.03 + .35 * (1 - p)); c.scale(s, s); ticket_front(c); c.restore()
    if p >= 1:
        q = t - 1.0; a = max(0, 1 - q / .9); c.save(); c.translate(540, 1103); c.rotate(-.03); c.rectangle(-270, -5, 540, 10); fl(c, (255, 255, 230), a); c.restore(); glow(c, 540, 1103, 520, (255, 240, 190), .5 * a)
    thumb(c, 840 + 420 * (1 - p), 900 - 240 * (1 - p), 120, -.9)
def s05d(c, t, T): glow(c, 540, 800, 600, GOLD, .22); locket(c, 540, 850, 245, ease((t - .55) / .9))
def s06(c): shop(c, 1560)
def s06d(c, t, T):
    a = ease((t - .5) / 1.2); glow(c, 760, 760, 480, GOLD, .25 * a); delia(c, 770, 1330, 430, a=.75 * a, fill=(34, 18, 44))
    silhouette(c, 370, 1600, 480, "dex"); c.save(); c.rectangle(0, 1560, W, H); c.clip(); counter(c, 1560); c.restore()
    sw = .12 * math.sin(t * 2.2); c.save(); c.translate(700, 1395); c.rotate(sw); c.translate(0, 190); locket(c, 0, 0, 84, 0.0); c.restore()
    thumb(c, 668, 1388, 80, -1.3)
def s07(c):
    vgrad(c, 0, H, (110, 48, 70), (40, 16, 44)); glow(c, 540, 700, 900, (255, 180, 90), .5)
    for k in range(5): c.rectangle(90 + k * 190, 330, 130, 12); fl(c, (90, 40, 60))
    for k in range(5): padlock(c, 155 + k * 190, 420, 46, 0)
def s07d(c, t, T):
    o = ease((t - 1.35) / .3); delia(c, 330, 1270, 420, rim=GOLD, fill=(46, 18, 44)); boy(c, 800, 1270, 300, rim=(255, 190, 130), fill=(46, 18, 44))
    c.rectangle(0, 1240, W, H); fl(c, (60, 26, 48)); c.rectangle(0, 1240, W, 8); fl(c, GOLD, .7)
    padlock(c, 560, 1370, 190, o)
    w = 0 if o > 0 else math.sin(t * 16) * .06
    for sg in (-1, 1):
        c.save(); c.translate(560, 1400); c.rotate(sg * .95 + w); c.rectangle(-5, 20, 10, 250); fl(c, (225, 232, 245)); rrect(c, -16, 220, 32, 130, 12); fp(c, (150, 40, 70)); st(c, GOLD, 4); c.restore()
    if o > 0: glow(c, 560, 1180, 380, (255, 240, 190), .5 * max(0, 1 - (t - 1.4) / .7))
def s08(c):
    harbour_bg(c, 1000)
    glow(c, 860, 300, 300, (255, 240, 220), .25)
    for k in range(26):
        y = 1010 + k * 22; c.rectangle(860 - (12 + k * 5) + 14 * math.sin(k * 2.1), y, 24 + k * 9, 5); fl(c, (255, 240, 220), .28)
def s08d(c, t, T):
    x = 330 + 170 * ease(t / T); y = 1330 + 14 * math.sin(t * 1.6); c.save(); c.translate(x, y); c.rotate(.03 * math.sin(t * 1.3)); c.scale(1.25, 1.25)
    c.move_to(-300, -70); c.curve_to(-250, 80, -180, 95, 0, 95); c.curve_to(180, 95, 250, 80, 320, -95); c.curve_to(160, -45, -160, -45, -300, -70); c.close_path(); fp(c, (20, 11, 34)); st(c, TEAL, 5)
    c.move_to(-280, -25); c.curve_to(-120, 5, 140, 5, 295, -45); st(c, PINK, 4)
    for xx in (-110, 90): c.move_to(xx, -50); c.line_to(xx + 16, 80); st(c, TEAL, 3, .4)
    c.move_to(60, -55); c.line_to(-230, 130); st(c, (170, 120, 80), 12); c.save(); c.translate(-230, 130); c.rotate(1.0); rrect(c, -16, 0, 32, 80, 12); fl(c, (170, 120, 80)); c.restore()
    c.move_to(255, -75); c.line_to(255, -190); st(c, (130, 100, 110), 6); rrect(c, 235, -190, 40, 54, 8); fl(c, (255, 210, 120), .8 + .2 * math.sin(t * 13)); glow(c, 255, -165, 170, (255, 190, 100), .55)
    c.restore()
    for k in range(5): yy = y + 120 + k * 34; c.move_to(x - 360 + k * 30, yy); c.curve_to(x - 100, yy + 14 * math.sin(t * 2 + k), x + 100, yy - 14 * math.sin(t * 2 + k), x + 360 - k * 30, yy); st(c, TEAL, 4, .5 - .08 * k)
    fog_band(c, t, 1090, .3)
def s09(c): vgrad(c, 0, H, (26, 12, 44), (6, 4, 14)); glow(c, 540, 800, 800, TEAL, .14)
ROWS = [("Cllr. M. Vance", "40k"), ("Judge T. Okafor", "25k"), ("Harbour Master", "12k"), ("D.K. Port Authority", "18k"), ("Det. R. Holloway", "60k"), ("Sgt. P. Doyle", "8k")]
def s09d(c, t, T):
    c.save(); c.translate(540, 830); c.rotate(-.04); rrect(c, -370, -560, 740, 1120, 80); fp(c, (12, 22, 34)); st(c, TEAL, 8)
    c.save(); rrect(c, -340, -530, 680, 1060, 56); c.clip(); c.rectangle(-340, -530, 680, 1060); fl(c, (236, 220, 178))
    serif(c, "PAYROLL", -300, -410, 62, (60, 30, 40), it=False, bold=True); serif(c, "Q3", 190, -410, 62, (200, 30, 50), bold=True)
    for k, (a, b) in enumerate(ROWS):
        y = -290 + k * 130; hot = k == 3; d = .95 if hot else .95 - .6 * ease((t - 1.0) / .5)
        c.rectangle(-320, y + 24, 640, 3); fl(c, (120, 140, 190), .6)
        if hot: c.rectangle(-325, y - 56, 650 * ease((t - 1.1) / .6), 78); fl(c, (255, 120, 180), .45)
        serif(c, a, -305, y, 46, (30, 20, 80), d, bold=hot); serif(c, b, 205, y, 46, (30, 20, 80), d, bold=hot)
    c.restore(); c.restore()
    thumb(c, 905, 1120, 130, -.6)
def s10(c):
    vgrad(c, 0, H, (14, 9, 32), (50, 24, 70)); c.new_path(); c.arc(800, 470, 80, 0, TWO); fl(c, (250, 236, 220), .9); glow(c, 800, 470, 320, (250, 236, 220), .25)
    neon_sea(c, 1060, 1300); c.move_to(0, 1280); c.curve_to(300, 1170, 780, 1170, W, 1290); c.line_to(W, H); c.line_to(0, H); c.close_path(); fp(c, (18, 11, 30)); st(c, TEAL, 5)
    c.move_to(300, 1330); c.line_to(300, 780); c.curve_to(300, 560, 780, 560, 780, 780); c.line_to(780, 1330); c.close_path(); fp(c, (50, 40, 76)); st(c, TEAL, 6)
    text_center(c, "DELIA KANE", 540, 800, 96, (225, 220, 240)); text_center(c, "LOST AT SEA", 540, 880, 46, (170, 160, 200))
    for k in range(40): x = k * 29; c.move_to(x, 1345); c.line_to(x + 8 * math.sin(k * 3), 1300 - (k * 37) % 26); st(c, TEAL, 3, .5)
def s10d(c, t, T):
    for k in range(9):
        u = t - 2.2 - k * .05
        if u > 0:
            x = 540 + (k - 4) * 120 * (1 - math.exp(-2 * u)); y = 900 - 420 * u + 420 * u * u + (k % 3) * 60; y = min(y, 1380 + (k % 3) * 25)
            c.save(); c.translate(x, y); c.rotate(math.sin(u * 5 + k) * .6); c.rectangle(-58, -30, 116, 60); fp(c, (60, 150, 120)); st(c, (170, 255, 220), 4); c.new_path(); c.arc(0, 0, 16, 0, TWO); st(c, (170, 255, 220), 3); c.restore()
    stamp(c, "PAID 18K", 540, 1050, 170, (t - 2.1) / .18, rot=-.14, rgb=(255, 60, 100))
def s11(c):
    shop(c, 1240); rrect(c, 330, 520, 420, 190, 24); fp(c, (10, 6, 20)); st(c, PINK, 6)
def s11d(c, t, T):
    on = t > 1.7
    glow(c, 540, 615, 330, TEAL, .28 if on else .1); text_center(c, "3:02" if on else "3:01", 540, 685, 160, TEAL)
    r = 1.0 if (t % 1.6) < 1.0 else 0.0
    if r:
        for k in range(3): q = (t * 1.8 + k / 3) % 1; c.new_path(); c.arc(540, 1080, 240 + 220 * q, math.pi * 1.1, math.pi * 1.9); st(c, PINK, 7, .8 * (1 - q))
    old_phone(c, 540, 1275, 250, ring=r, t=t)
def s12(c): vgrad(c, 0, H, (30, 14, 50), (6, 4, 14)); glow(c, 540, 1050, 700, PINK, .16)
def s12d(c, t, T):
    for k in range(54):
        x = 20 + k * 19.6; talk = (.35 < t < 1.5) or (T - 2.9 < t < T - .45)
        a = (30 + 120 * abs(math.sin(k * .7 + t * 9) * math.sin(k * .23 - t * 5))) if talk else 6
        c.rectangle(x, 760 - a, 9, 2 * a); fl(c, GOLD, .9 if talk else .5)
    silhouette(c, 500, H + 40, 620, "dex")
    c.save(); c.translate(785, 1170); c.rotate(1.42); handset(c, 250); c.restore()
    c.move_to(760, 1390); c.curve_to(900, 1560, 700, 1660, 860, 1960); st(c, PINK, 9)
    c.save(); c.translate(870, 1230); c.rotate(-1.35)
    for k in range(4): rrect(c, -100 + k * 46, -20, 40, 110, 18); fp(c, (14, 9, 28)); st(c, TEAL, 5)
    c.restore()
    c.move_to(890, 1290); c.line_to(1120, 1700); c.set_line_cap(cairo.LINE_CAP_BUTT); st(c, (14, 9, 28), 120); c.move_to(950, 1275); c.line_to(1180, 1680); st(c, TEAL, 5); c.move_to(835, 1340); c.line_to(1060, 1740); st(c, TEAL, 5)
def s13(c): street(c)
def s13d(c, t, T):
    on = 0 if t < 1.9 else (1 if (t > 2.35 or int(t * 18) % 2) else .15)
    phone_box(c, 560, 1270, 520, on, who=on)
    if on: 
        for k in range(8): c.rectangle(470 + 8 * math.sin(k * 2 + t), 1285 + k * 22, 180 - k * 6, 8); fl(c, (255, 200, 120), .3 - .03 * k)
    # shop window frame + name in reverse, Dex in front
    for x in (0, W - 46): c.rectangle(x, 0, 46, H); fl(c, (10, 6, 20))
    c.rectangle(46, 0, W - 92, H); st(c, TEAL, 5)
    c.save(); c.translate(W, 0); c.scale(-1, 1); text_center(c, "PAWN & LOAN", 540, 470, 150, (255, 150, 200), alpha=.75); c.restore()
    silhouette(c, 190, H + 60, 420, "x", rim=TEAL)
def s14(c): vgrad(c, 0, H, (22, 10, 40), (8, 4, 16)); c.rectangle(0, 1640, W, H); fl(c, (26, 14, 40)); c.rectangle(0, 1640, W, 8); fl(c, (90, 60, 120))
def s14d(c, t, T):
    end = T - 1.0; on = 1.0
    if t > end: on = 0.0 if t > end + .25 or int(t * 24) % 2 else .5
    phone_box(c, 540, 1680, 1330, on, who=1.0 if on else 0, hand=ease((t - 1.7) / .9), eyes=ease((t - .6) / .6))
    if on == 0:
        c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, .82); c.fill()

def K(n): return f"{EPN}_{n}"
def sc(n, bg, d, cy, z, rain): return lambda: mk(bg, d, key=n, cy=cy, z=z, rain=rain)
C = 540
S = {
 K("00"): lambda: mk(lambda c: title_card(c, "PORT SOLACE", "SEASON 2 · EPISODE 5", "D.K."), None, z=(1.0, 1.03, 540, 700), rain=0.3),
 K("01"): sc("01", s01, s01d, 380, (1, 1.05, C, 1000), .6),
 K("02"): sc("02", s02, s02d, 380, (1, 1.06, C, 1150), 0),
 K("03"): sc("03", dark, ledger, 1610, (1, 1.07, 440, 760), 0),
 K("04"): sc("04", dark, s04d, 1500, (1, 1.06, C, 1000), 0),
 K("05"): sc("05", dark, s05d, 1400, (1, 1.08, C, 850), 0),
 K("06"): sc("06", s06, s06d, 380, (1, 1.05, 600, 1100), 0),
 K("07"): sc("07", s07, s07d, 1690, (1, 1.05, C, 1200), 0),
 K("08"): sc("08", s08, s08d, 1660, (1, 1.07, C, 1200), .25),
 K("09"): sc("09", s09, s09d, 1530, (1, 1.12, 500, 930), 0),
 K("10"): sc("10", s10, s10d, 1560, (1, 1.05, C, 950), .4),
 K("11"): sc("11", s11, s11d, 1500, (1, 1.07, C, 950), 0),
 K("12"): sc("12", s12, s12d, 430, (1, 1.08, C, 1150), 0),
 K("13"): sc("13", s13, s13d, 1620, (1, 1.14, 560, 1050), .6),
 K("14"): sc("14", s14, s14d, 1690, (1, 1.12, C, 900), .5),
 K("99"): lambda: mk(lambda c: end_card_synth(c, 6, "DOYLE"), None, z=(1.0, 1.02, 540, 960), rain=0.3),
}
Z = {K(n): .08 for n in ("02", "03", "04", "05", "06", "07", "09", "11", "12")}
SOUND = {"rain_default": 0.35, "waves_default": 0.0, "drone": 0.75, "rain": Z | {K("07"): 0}, "waves": {K("08"): .7, K("10"): .5},
         "hits": [(K("00"), 0.2, 40, 0.5, 2, "thud"), (K("02"), 1.05, 60, 0.6, 4, "thud"), (K("03"), 4.45, 70, 0.5, 5, "thud"), (K("04"), 0.2, 0, 0.25, 0, "whoosh"), (K("04"), 1.0, 880, 0.1, 5, "bell"),
                  (K("05"), 0.6, 1320, 0.08, 5, "bell"), (K("06"), 0.5, 45, 0.5, 2, "thud"), (K("07"), 1.4, 300, 0.3, 8, "thud"), (K("08"), 0.1, 45, 0.5, 2, "thud"),
                  (K("10"), 2.15, 70, 0.6, 5, "thud"), (K("13"), 1.95, 60, 0.5, 4, "thud"), (K("14"), 0.05, 40, 0.8, 2, "thud"), (K("14"), DUR[K("14")] - 1.0, 50, 0.8, 3, "thud"), (K("99"), 0.1, 40, 0.5, 2.5, "thud")]
                 + [(K("11"), a + j * .12, 1180 if j % 2 else 1480, 0.07, 9, "bell") for a in (0.0, 1.6, 3.2) for j in range(8) if a + j * .12 < DUR[K("11")] - .1]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=sys.argv[2:] and [K(n) for n in sys.argv[2:]], name=f"sheet_{EPN}", at=(0.3, 0.8))
    else: print(sum(DUR.values())); render_episode(EPN, S, DUR, "Port Solace S2 Ep5 - DK.mp4", SOUND)
