import sys, json; sys.path.insert(0, "/home/claude/ep")
from style2 import *
from ep_s23 import fog_band, harbour_bg, harbour_master, time_hack, dock

EPN = "s24"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = {
 "01": "Midnight. The old lighthouse. The Harbour Master never came.",
 "02": "Two other men did.",
 "03": "Nova knew them. The Gems & Gold job. The night it all started.",
 "04": "They never came out of that shop. Only the bag did.",
 "05": "“The alarm was no accident,” one of them said. “Holloway was already inside.”",
 "06": "“No trial. Just three months, locked in a shipping container.”",
 "07": "“The Harbour Master let us out. The next night, they came for him.”",
 "08": "Nova asked the only question that mattered. “Who hired you?”",
 "09": "“We never saw a face. Just an envelope.”",
 "10": "“Leave the jewels. Leave the cash. Bring me the notebook. It was mine first.”",
 "11": "It was written on the back of a pawn ticket. From Dex's own shop.",
 "12": "And signed, with two letters.",
 "13": "D.K.",
 "14": "Dex took the ticket. His hands were shaking. “I know this handwriting.”",
}
PAD = {"02": 1.0, "13": 1.1, "14": 1.2}
DUR = {f"{EPN}_00": 3.0}
for k in sorted(CAPT): DUR[f"{EPN}_{k}"] = VO[f"{EPN}_{k}"] + PAD.get(k, 0.4)
DUR[f"{EPN}_99"] = 4.0
AMBER = (255, 176, 80)

def mk(bg, dyn=None, z=(1.0, 1.06, 540, 960), rain=0.5, key=None, cy=1400):
    s, c = new_surface(); bg(c); base = surf_to_np(s)
    def frame(t, i, T):
        if dyn:
            np_to_surf(base, s); dyn(c, t, T); f = surf_to_np(s)[:, :, :3]
        else: f = base[:, :, :3].copy()
        f = zoom(f, z[0] + (z[1] - z[0]) * ease(t / T), z[2], z[3])
        f = add_rain(f, t, rain, slant=0.12)
        if key:
            np_to_surf(np.dstack([f, np.zeros(f.shape[:2], np.uint8)]), s)
            caption_box(c, CAPT[key], cy, alpha=min(1, t / 0.25))
            f = surf_to_np(s)[:, :, :3]
        return finish(f, i, min(1, t / 0.2) if key is None else 1.0)
    return frame

# ---------- props ----------
def glow(c, x, y, r, rgb, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col(rgb), a); g.add_color_stop_rgba(1, *col(rgb), 0)
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source(g); c.fill()

def old_lighthouse(c, x, y, h):
    w0, w1 = 0.15 * h, 0.095 * h
    def at(f): return w0 + (w1 - w0) * f
    for k in range(6):
        f0, f1 = k / 6, (k + 1) / 6
        c.move_to(x - at(f0), y - f0 * h); c.line_to(x - at(f1), y - f1 * h); c.line_to(x + at(f1), y - f1 * h); c.line_to(x + at(f0), y - f0 * h); c.close_path()
        c.set_source_rgb(*col((70, 24, 62) if k % 2 else (30, 18, 50))); c.fill()
    c.move_to(x - w0, y); c.line_to(x - w1, y - h); c.line_to(x + w1, y - h); c.line_to(x + w0, y); c.close_path(); c.set_source_rgb(*col(TEAL)); c.set_line_width(4); c.stroke()
    c.rectangle(x - w1 * 1.35, y - h - 0.03 * h, w1 * 2.7, 0.03 * h); c.set_source_rgb(*col((16, 10, 28))); c.fill_preserve(); c.set_source_rgb(*col(TEAL)); c.stroke()
    c.rectangle(x - w1 * 0.75, y - h * 1.14, w1 * 1.5, 0.11 * h); c.set_source_rgb(*col((18, 12, 34))); c.fill_preserve(); c.set_source_rgb(*col(TEAL)); c.stroke()
    c.move_to(x - w1 * 0.95, y - h * 1.14); c.line_to(x, y - h * 1.23); c.line_to(x + w1 * 0.95, y - h * 1.14); c.close_path(); c.set_source_rgb(*col((16, 10, 28))); c.fill_preserve(); c.set_source_rgb(*col(TEAL)); c.stroke()
    for f in (0.35, 0.65): rrect(c, x - 14, y - f * h, 28, 50, 14); c.set_source_rgb(*col((8, 5, 16))); c.fill()
    rrect(c, x - 34, y - 110, 68, 112, 30); c.set_source_rgb(*col((8, 5, 16))); c.fill_preserve(); c.set_source_rgba(*col(PINK), .8); c.stroke()

def headland(c, y):
    c.move_to(0, y + 90); c.curve_to(180, y - 10, 380, y - 20, 620, y + 5); c.curve_to(820, y, 960, y + 60, W, y + 50); c.line_to(W, H); c.line_to(0, H); c.close_path()
    c.set_source_rgb(*col((16, 10, 26))); c.fill_preserve(); c.set_source_rgba(*col(TEAL), .55); c.set_line_width(4); c.stroke()

def robber(c, x, y, s, tall=True, rim=AMBER, eyes=0.9):
    silhouette(c, x, y, s, "x", rim=rim)
    # beanie
    top = y - 1.42 * s
    c.new_path(); c.save(); c.translate(x, top); c.scale(0.88, 1); c.arc(0, 0, 0.43 * s, math.pi, 2 * math.pi); c.restore(); c.close_path()
    c.set_source_rgb(*col((58, 34, 72) if tall else (30, 52, 70))); c.fill_preserve(); c.set_source_rgb(*col(rim)); c.set_line_width(max(2, s * .02)); c.stroke()
    rrect(c, x - 0.4 * s, top - 0.05 * s, 0.8 * s, 0.13 * s, 0.05 * s); c.set_source_rgb(*col((84, 52, 100) if tall else (46, 78, 100))); c.fill()
    for sg in (-1, 1):
        c.new_path(); c.arc(x + sg * 0.14 * s, y - 1.24 * s, 0.028 * s, 0, 2 * math.pi); c.set_source_rgba(1, .93, .85, eyes); c.fill()

def walker(c, x, y, h, ph, tall=True):
    """full-length figure, backlit, walking"""
    c.set_source_rgb(*col((8, 5, 18)))
    sw = math.sin(ph) * 0.09 * h
    for sg in (-1, 1):
        c.move_to(x + sg * 0.05 * h, y - 0.48 * h); c.line_to(x + sg * 0.05 * h + sg * sw, y); c.set_line_width(0.085 * h); c.set_source_rgb(*col((8, 5, 18))); c.stroke()
    c.move_to(x - 0.15 * h, y - 0.42 * h); c.line_to(x - 0.17 * h, y - 0.74 * h); c.curve_to(x - 0.1 * h, y - 0.82 * h, x + 0.1 * h, y - 0.82 * h, x + 0.17 * h, y - 0.74 * h); c.line_to(x + 0.15 * h, y - 0.42 * h); c.close_path()
    c.fill_preserve(); c.set_source_rgb(*col(AMBER)); c.set_line_width(4); c.stroke()
    for sg in (-1, 1):
        c.move_to(x + sg * 0.17 * h, y - 0.73 * h); c.line_to(x + sg * 0.21 * h - sw * 0.4, y - 0.42 * h); c.set_line_width(0.06 * h); c.set_source_rgb(*col((8, 5, 18))); c.stroke()
    c.new_path(); c.arc(x, y - 0.89 * h, 0.085 * h, 0, 2 * math.pi); c.set_source_rgb(*col((8, 5, 18))); c.fill_preserve(); c.set_source_rgb(*col(AMBER)); c.set_line_width(4); c.stroke()
    c.new_path(); c.arc(x, y - 0.905 * h, 0.088 * h, math.pi, 2 * math.pi); c.close_path(); c.set_source_rgb(*col((70, 42, 86) if tall else (40, 68, 90))); c.fill()

def holloway_hat(c, x, y, s, rim=PINK, smile=0.0):
    silhouette(c, x, y, s, "x", rim=rim)
    c.move_to(x - 0.07 * s, y - 0.75 * s); c.line_to(x, y - 0.15 * s); c.line_to(x + 0.07 * s, y - 0.75 * s); c.close_path(); c.set_source_rgb(*col((220, 30, 50))); c.fill()
    c.move_to(x - 0.3 * s, y - 0.74 * s); c.line_to(x - 0.05 * s, y - 0.35 * s); c.move_to(x + 0.3 * s, y - 0.74 * s); c.line_to(x + 0.05 * s, y - 0.35 * s); c.set_source_rgb(1, 1, 1); c.set_line_width(s * .025); c.stroke()
    hy = y - 1.5 * s
    c.move_to(x - 0.34 * s, hy); c.curve_to(x - 0.34 * s, hy - 0.45 * s, x - 0.1 * s, hy - 0.42 * s, x, hy - 0.36 * s); c.curve_to(x + 0.1 * s, hy - 0.42 * s, x + 0.34 * s, hy - 0.45 * s, x + 0.34 * s, hy); c.close_path()
    c.set_source_rgb(*col((20, 12, 34))); c.fill_preserve(); c.set_source_rgb(*col(rim)); c.set_line_width(max(2, s * .02)); c.stroke()
    c.rectangle(x - 0.335 * s, hy - 0.09 * s, 0.67 * s, 0.08 * s); c.set_source_rgb(*col((220, 30, 50))); c.fill()
    c.new_path(); c.save(); c.translate(x, hy); c.scale(1, 0.13); c.arc(0, 0, 0.66 * s, 0, 2 * math.pi); c.restore(); c.set_source_rgb(*col((20, 12, 34))); c.fill_preserve(); c.set_source_rgb(*col(rim)); c.stroke()
    if smile > 0:
        c.new_path(); c.arc(x, y - 1.2 * s, 0.14 * s, 0.22 * math.pi, 0.78 * math.pi); c.set_source_rgba(1, 1, 1, smile); c.set_line_width(s * 0.022); c.stroke()

def shopfront(c, alarm=0.0):
    synth_sky(c, 1250); skyline(c, 700, 260, dim=.7)
    c.rectangle(90, 520, 900, 740); c.set_source_rgb(*col((24, 14, 44))); c.fill_preserve(); c.set_source_rgb(*col(TEAL)); c.set_line_width(5); c.stroke()
    rrect(c, 150, 560, 780, 170, 24); c.set_source_rgb(*col((14, 8, 28))); c.fill_preserve(); c.set_source_rgb(*col(PINK)); c.set_line_width(6); c.stroke()
    glow(c, 540, 645, 480, PINK, .25); text_center(c, "GEMS & GOLD", 540, 692, 118, (255, 206, 228))
    for x in (150, 690):
        c.rectangle(x, 790, 240, 330); c.set_source_rgb(*col((66, 40, 92))); c.fill_preserve(); c.set_source_rgb(*col(TEAL)); c.set_line_width(4); c.stroke()
        for k in range(3):
            gx, gy = x + 50 + k * 70, 1030 - (k % 2) * 50
            c.move_to(gx, gy + 34); c.line_to(gx - 26, gy); c.line_to(gx - 14, gy - 18); c.line_to(gx + 14, gy - 18); c.line_to(gx + 26, gy); c.close_path(); c.set_source_rgb(*col([(120, 240, 235), (255, 210, 110), (255, 130, 190)][k])); c.fill()
    c.rectangle(440, 790, 200, 470); c.set_source_rgb(*col((8, 5, 16))); c.fill_preserve(); c.set_source_rgb(*col(TEAL)); c.stroke()
    vgrad(c, 1260, H, (30, 16, 48), (8, 4, 16))
    c.rectangle(0, 1260, W, 14); c.set_source_rgb(*col((70, 50, 100))); c.fill()

TW, TH = 760, 900
def ticket_shape(c, w=TW, h=TH):
    c.new_path(); c.move_to(-w / 2, -h / 2)
    n = 14
    for k in range(n): x = -w / 2 + (k + .5) * w / n; c.line_to(x, -h / 2 + 18); c.line_to(-w / 2 + (k + 1) * w / n, -h / 2)
    c.line_to(w / 2, h / 2)
    for k in range(n): x = w / 2 - (k + .5) * w / n; c.line_to(x, h / 2 - 18); c.line_to(w / 2 - (k + 1) * w / n, h / 2)
    c.close_path()

def hand_text(c, s, x, y, size, n, a=1.0):
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); c.move_to(x, y); c.set_source_rgba(.12, .08, .3, a); c.show_text(s[:max(0, int(n))])

NOTE = ["Leave the jewels.", "Leave the cash.", "Bring me", "the notebook.", "It was mine first."]
def ticket_back(c, shown=(99,) * 5, sig=0.0):
    ticket_shape(c); c.set_source_rgb(*col((236, 220, 178))); c.fill()
    for k, l in enumerate(NOTE): hand_text(c, l, -320, -300 + k * 112 + (20 if k == 4 else 0), 62, shown[k])
    if sig > 0:
        c.save(); c.rectangle(0, 240, 360 * sig, 170); c.clip(); hand_text(c, "D.K.", 50, 385, 120, 9)
        c.restore()

def ticket_front(c):
    ticket_shape(c); c.set_source_rgb(*col((244, 196, 120))); c.fill()
    ink = (70, 24, 40)
    for sg, x in ((0, -40), (1, 0), (2, 40)): c.new_path(); c.arc(x, -340 + (26 if sg == 1 else 0), 22, 0, 2 * math.pi); c.set_source_rgb(*col(ink)); c.fill()
    text_center(c, "CALLOWAY", 0, -160, 130, ink); text_center(c, "PAWN & LOAN", 0, -50, 92, ink)
    text_center(c, "FIFTH STREET · PORT SOLACE", 0, 20, 44, ink)
    c.rectangle(-320, 55, 640, 5); c.set_source_rgb(*col(ink)); c.fill()
    text_center(c, "TICKET No. 0001", 0, 170, 84, (190, 30, 50))
    r = np.random.default_rng(4); x = -260
    while x < 250:
        w = r.choice([5, 8, 14]); c.rectangle(x, 230, w, 130); c.set_source_rgb(*col(ink)); c.fill(); x += w + r.choice([6, 9, 13])

def thumb(c, x, y, s, rot=-0.5):
    c.save(); c.translate(x, y); c.rotate(rot)
    rrect(c, -0.5 * s, 0, s, 4 * s, 0.5 * s); c.set_source_rgb(*col((14, 9, 28))); c.fill_preserve(); c.set_source_rgb(*col(AMBER)); c.set_line_width(5); c.stroke()
    rrect(c, -0.27 * s, 0.14 * s, 0.54 * s, 0.6 * s, 0.22 * s); c.set_source_rgba(*col(AMBER), .35); c.fill(); c.restore()

# ---------- scenes ----------
def s01(c):
    harbour_bg(c, 1150); vgrad(c, 0, 1150, (10, 8, 26), (44, 22, 66)); old_lighthouse(c, 700, 1290, 700); headland(c, 1280)
def s01d(c, t, T):
    c.move_to(330, 1640); c.line_to(440, 1150); c.line_to(1080, 1050); c.line_to(520, 1640); c.close_path()
    g = cairo.LinearGradient(400, 1640, 720, 1150); g.add_color_stop_rgba(0, 1, .95, .7, .3); g.add_color_stop_rgba(1, 1, .95, .7, 0.02); c.set_source(g); c.fill()
    fog_band(c, t, 1200, .3); car_back(c, 400, 1800, 470)
def s02(c):
    vgrad(c, 0, H, (30, 20, 52), (12, 8, 24)); old_lighthouse(c, 540, 1180, 760); c.rectangle(0, 1160, W, H); c.set_source_rgb(*col((18, 11, 30))); c.fill()
def s02d(c, t, T):
    glow(c, 540, 1050, 640, (255, 236, 180), .55); p = ease(t / T)
    for x, hh, tall, ph in ((400, 560, True, 0), (690, 490, False, 1.6)):
        k = 0.82 + 0.28 * p; walker(c, 540 + (x - 540) * k, 1280 + 90 * p, hh * k, t * 6 + ph, tall)
    fog_band(c, t, 1180 + 60 * p, .4)
def s03(c): shopfront(c)
def s03d(c, t, T):
    text_center(c, "2:14 AM", 540, 330, 120, TEAL)
    p = ease(t / 1.4)
    if t < 2.0:
        for x, tall in ((470, True), (600, False)): walker(c, x + 10, 1290 + 30 * (1 - p), 400 - 60 * p, t * 7 + x, tall)
    car_back(c, 540, 1800, 560, glow=.7 + .3 * math.sin(t * 5))
def s04(c):
    vgrad(c, 0, H, (18, 10, 34), (8, 4, 16))
    rrect(c, 150, 300, 780, 460, 90); c.set_source_rgb(*col((60, 24, 90))); c.fill_preserve(); c.set_source_rgb(*col(TEAL)); c.set_line_width(6); c.stroke()
    c.save(); rrect(c, 150, 300, 780, 460, 90); c.clip(); skyline(c, 760, 260, seed=8); c.restore()
    for k in range(2):
        rrect(c, 110 + k * 440, 840, 420, 380, 70); c.set_source_rgb(*col((36, 20, 58))); c.fill_preserve(); c.set_source_rgba(*col(PINK), .8); c.set_line_width(4); c.stroke()
    rrect(c, 80, 1180, 920, 330, 70); c.set_source_rgb(*col((44, 26, 70))); c.fill_preserve(); c.set_source_rgb(*col(PINK)); c.stroke()
def s04d(c, t, T):
    c.save(); rrect(c, 150, 300, 780, 460, 90); c.clip(); a = .35 * (0.5 + 0.5 * math.sin(t * 9)); c.rectangle(150, 300, 780, 460); c.set_source_rgba(1, .1, .2, a); c.fill(); c.restore()
    q = min(1, max(0, (t - 0.7) / 0.45)); b = max(0, 1 - abs(t - 1.28) / 0.13) * 18
    x = 1150 - 610 * q; y = 1190 - 420 * math.sin(math.pi * min(1, q * .5 + .5)) - b
    c.save(); c.translate(x, y); c.rotate(.5 * (1 - q))
    for sg in (-1, 1): c.new_path(); c.arc(sg * 70, -170, 70, math.pi, 2 * math.pi); c.set_source_rgb(*col(AMBER)); c.set_line_width(14); c.stroke()
    rrect(c, -250, -190, 500, 230, 80); c.set_source_rgb(*col((20, 14, 30))); c.fill_preserve(); c.set_source_rgb(*col(AMBER)); c.set_line_width(7); c.stroke()
    c.move_to(-190, -130); c.line_to(190, -130); c.set_line_width(5); c.stroke(); c.restore()
def s05(c):
    vgrad(c, 0, H, (26, 14, 46), (8, 4, 16))
    for x in (40, 800):
        for k in range(3): c.rectangle(x, 560 + k * 200, 240, 120); c.set_source_rgb(*col((50, 30, 76))); c.fill_preserve(); c.set_source_rgba(*col(TEAL), .6); c.set_line_width(3); c.stroke()
    c.rectangle(320, 420, 440, 1000); c.set_source_rgb(*col((96, 50, 120))); c.fill_preserve(); c.set_source_rgb(*col(TEAL)); c.set_line_width(5); c.stroke()
def s05d(c, t, T):
    r = math.sin(t * 8) > 0
    c.rectangle(0, 0, W, H); c.set_source_rgba(*((1, .1, .2, .16) if r else (.2, .3, 1, .16))); c.fill()
    glow(c, 540, 820, 420, (255, 190, 220), .35)
    holloway_hat(c, 540, 1420, 400, smile=ease((t - 3.4) / 0.6))
    c.rectangle(0, 1390, W, H); c.set_source_rgb(*col((30, 16, 46))); c.fill(); c.rectangle(0, 1385, W, 8); c.set_source_rgb(*col(TEAL)); c.fill()
    for x, s, tall in ((250, 250, True), (830, 235, False)):
        for sg in (-1, 1):
            c.move_to(x + sg * .85 * s, H - 40); c.line_to(x + sg * .8 * s, H - 1.45 * s); c.set_line_width(.2 * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*col(AMBER)); c.stroke_preserve(); c.set_line_width(.2 * s - 8); c.set_source_rgb(*col((12, 8, 26))); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
        robber(c, x, H + 60, s, tall, eyes=0)
def s06(c):
    vgrad(c, 0, H, (14, 18, 34), (4, 4, 10))
    for k in range(14): c.rectangle(k * 80 + 10, 0, 34, H); c.set_source_rgba(*col((90, 130, 160)), .10); c.fill()
def s06d(c, t, T):
    # tally marks scratched on the wall, more and more
    n = int(90 * ease(t / (T * .8)))
    for k in range(n):
        g, j = divmod(k, 5); x = 130 + (g % 6) * 145; y = 480 + (g // 6) * 130
        c.set_source_rgba(.85, .95, 1, .75); c.set_line_width(6)
        if j < 4: c.move_to(x + j * 22, y); c.line_to(x + j * 22 + 4, y + 80)
        else: c.move_to(x - 16, y + 66); c.line_to(x + 86, y + 12)
        c.stroke()
    c.move_to(1000, 0); c.line_to(1016, 0); c.line_to(1016, H); c.line_to(1000, H); c.close_path(); c.set_source_rgba(1, .85, .6, .9); c.fill(); glow(c, 1008, 1000, 500, AMBER, .18)
    robber(c, 310, H + 30, 330, True, rim=(120, 170, 200), eyes=.8 * (math.sin(t * 1.9) < .95)); robber(c, 760, H + 40, 310, False, rim=(120, 170, 200), eyes=.8)
def s07(c): vgrad(c, 0, H, (6, 6, 14), (2, 2, 6))
def s07d(c, t, T):
    time_hack[0] = t; o = ease(t / 1.1); w = 60 + 330 * o
    out = t > 3.1
    c.save(); c.rectangle(540 - w, 330, 2 * w, 1190); c.clip(); harbour_bg(c, 1150); dock(c, 1420)
    if 2.0 < t:
        a = ease((t - 2.0) / .8)
        for x in (270, 810): glow(c, x, 800, 120, (255, 255, 230), .0); silhouette(c, x, 1330, 210, "x", rim=tuple(int(v * a) for v in (230, 40, 70)), fill=(6, 4, 12))
    harbour_master(c, 540, 1480, 340, lamp=0.0 if out else 1.0, shake=.4)
    if out: c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, min(.8, (t - 3.1) * 2)); c.fill()
    c.restore()
    for sg in (-1, 1):
        x0 = 540 + sg * w
        c.move_to(x0, 330); c.line_to(x0 + sg * 130, 260); c.line_to(x0 + sg * 130, 1600); c.line_to(x0, 1520); c.close_path(); c.set_source_rgb(*col((96, 36, 44))); c.fill_preserve(); c.set_source_rgba(*col(TEAL), .6); c.set_line_width(4); c.stroke()
def s08(c):
    vgrad(c, 0, H, (34, 20, 58), (10, 6, 20)); old_lighthouse(c, 880, 1300, 800)
def s08d(c, t, T):
    glow(c, 420, 900, 700, (255, 230, 190), .22); fog_band(c, t, 1150, .25)
    silhouette(c, 880, 1960, 400, "dex"); silhouette(c, 400, 1960, 620, "nova", rim=PINK)
def s09(c):
    lamp_room(c, 540); c.rectangle(0, 1180, W, H); c.set_source_rgb(*col((40, 24, 46))); c.fill(); c.rectangle(0, 1180, W, 8); c.set_source_rgba(*col(AMBER), .6); c.fill()
    glow(c, 540, 1200, 560, AMBER, .18)
def s09d(c, t, T):
    p = ease(t / .9); x = 540 + 700 * (1 - p); y = 1000
    c.save(); c.translate(x, y); c.rotate(-.06 - .5 * (1 - p))
    c.rectangle(-330, -210, 660, 420); c.set_source_rgb(*col((222, 206, 170))); c.fill_preserve(); c.set_source_rgb(*col((120, 90, 70))); c.set_line_width(5); c.stroke()
    c.move_to(-330, -210); c.line_to(0, 50); c.line_to(330, -210); c.stroke()
    c.new_path(); c.arc(0, 30, 52, 0, 2 * math.pi); c.set_source_rgb(*col((190, 26, 56))); c.fill(); text_center(c, "?", 0, 56, 70, (255, 220, 225)); c.restore()
    if p < 1 or t < 1.6:
        q = ease((t - 1.0) / .5); hx = x + 300 + 600 * q
        c.move_to(hx, y - 60); c.line_to(W + 900, y - 160); c.line_to(W + 900, y + 170); c.line_to(hx, y + 70); c.close_path(); c.set_source_rgb(*col((8, 5, 18))); c.fill_preserve(); c.set_source_rgb(*col(PINK)); c.set_line_width(5); c.stroke()
def dark(c): vgrad(c, 0, H, (34, 16, 50), (8, 4, 16)); glow(c, 540, 800, 760, AMBER, .16)
ENV10 = [0.1, 1.45, 2.8, 3.2, 4.6]
def s10d(c, t, T):
    c.save(); c.translate(540, 820); c.rotate(-.03)
    ticket_back(c, [max(0, (t - a) * 22) for a in ENV10]); c.restore(); thumb(c, 800, 1090, 150)
def s11d(c, t, T):
    p = ease((t - .5) / .7); k = math.cos(math.pi * p)
    c.save(); c.translate(540, 820); c.rotate(-.03 + .06 * p); c.scale(max(.02, abs(k)), 1)
    ticket_back(c) if k > 0 else ticket_front(c); c.restore()
def s12d(c, t, T):
    p = ease(t / .6); k = math.cos(math.pi * (1 - p))
    c.save(); c.translate(540, 820); c.rotate(-.03); c.scale(max(.02, abs(k)), 1)
    ticket_back(c, sig=1.0) if k > 0 else ticket_front(c); c.restore()
    m = ease((t - 1.5) / .9); thumb(c, 790 + 330 * m, 1090 + 330 * m, 150)
def s13(c): dark(c)
def s13d(c, t, T):
    c.save(); c.translate(540 - 190 * 2.3, 820 - 340 * 2.3); c.scale(2.3, 2.3); ticket_back(c, sig=1.0); c.restore()
def s14(c): lamp_room(c, 540)
def s14d(c, t, T):
    sh = math.sin(t * 38) * 4 + math.sin(t * 23) * 3
    silhouette(c, 540, H + 60, 700, "dex")
    c.save(); c.translate(540 + sh, 1580 + sh * .5); c.rotate(.05 + sh * .003); c.scale(.42, .42); ticket_front(c); c.restore()
    for x, r in ((350, .5), (730, -.5)): c.save(); c.translate(sh, 0); thumb(c, x, 1640, 95, r); c.restore()
    if t > T - .5: c.rectangle(0, 0, W, H); c.set_source_rgba(0, 0, 0, min(1, (t - T + .5) / .45)); c.fill()

def K(n): return f"{EPN}_{n}"
S = {
 K("00"): lambda: mk(lambda c: title_card(c, "PORT SOLACE", "SEASON 2 · EPISODE 4", "OWNER OF THE BAG"), None, z=(1.0, 1.03, 540, 700), rain=0.3),
 K("01"): lambda: mk(s01, s01d, key="01", cy=300, z=(1.0, 1.06, 640, 1100), rain=0.5),
 K("02"): lambda: mk(s02, s02d, key="02", cy=1520, z=(1.0, 1.05, 540, 1100), rain=0.5),
 K("03"): lambda: mk(s03, s03d, key="03", cy=1385, z=(1.0, 1.05, 540, 900), rain=0.6),
 K("04"): lambda: mk(s04, s04d, key="04", cy=1440, z=(1.0, 1.05, 540, 1000), rain=0.15),
 K("05"): lambda: mk(s05, s05d, key="05", cy=270, z=(1.0, 1.1, 540, 900), rain=0),
 K("06"): lambda: mk(s06, s06d, key="06", cy=270, z=(1.0, 1.05, 540, 1100), rain=0),
 K("07"): lambda: mk(s07, s07d, key="07", cy=1630, z=(1.0, 1.06, 540, 950), rain=0.1),
 K("08"): lambda: mk(s08, s08d, key="08", cy=340, z=(1.0, 1.08, 420, 1150), rain=0.5),
 K("09"): lambda: mk(s09, s09d, key="09", cy=1430, z=(1.0, 1.08, 540, 1000), rain=0),
 K("10"): lambda: mk(dark, s10d, key="10", cy=1450, z=(1.0, 1.04, 540, 820), rain=0),
 K("11"): lambda: mk(dark, s11d, key="11", cy=1450, z=(1.0, 1.06, 540, 820), rain=0),
 K("12"): lambda: mk(dark, s12d, key="12", cy=1450, z=(1.0, 1.08, 700, 1050), rain=0),
 K("13"): lambda: mk(s13, s13d, key="13", cy=1450, z=(1.0, 1.1, 540, 820), rain=0),
 K("14"): lambda: mk(s14, s14d, key="14", cy=460, z=(1.0, 1.08, 540, 1100), rain=0),
 K("99"): lambda: mk(lambda c: end_card_synth(c, 5, "D.K."), None, z=(1.0, 1.02, 540, 960), rain=0.3),
}
Z = {K(n): 0 for n in ("05", "06", "09", "10", "11", "12", "13", "14")}
SOUND = {"rain_default": 0.35, "waves_default": 0.0, "drone": 0.75, "rain": Z | {K("04"): .15, K("06"): .08, K("07"): .15}, "waves": {K("01"): .7, K("02"): .5, K("07"): .4, K("08"): .5},
         "hits": [(K("00"), 0.2, 40, 0.5, 2, "thud"), (K("02"), 0.1, 45, 0.5, 2, "thud"), (K("03"), 0.1, 0, 0.25, 0, "whoosh"), (K("04"), 1.15, 60, 0.7, 4, "thud"),
                  (K("05"), 0.1, 50, 0.5, 2, "thud"), (K("07"), 0.1, 90, 0.35, 3, "thud"), (K("07"), 3.1, 40, 0.8, 3, "thud"), (K("09"), 0.1, 0, 0.3, 0, "whoosh"),
                  (K("11"), 0.5, 0, 0.3, 0, "whoosh"), (K("12"), 0.05, 0, 0.25, 0, "whoosh"), (K("13"), 0.05, 40, 0.9, 1.8, "thud"), (K("13"), 0.05, 880, 0.1, 4, "bell"),
                  (K("99"), 0.1, 40, 0.5, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=sys.argv[2:] and [K(n) for n in sys.argv[2:]], name=f"sheet_{EPN}", at=(0.3, 0.92))
    else: print(sum(DUR.values())); render_episode(EPN, S, DUR, "Port Solace S2 Ep4 - Owner of the Bag.mp4", SOUND)
