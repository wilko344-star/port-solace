"""After Dark - Motion Detected. A new door camera keeps catching bare footprints getting closer. Then it shows the inside."""
import sys, json; sys.path.insert(0, "/home/claude/ep")
import ep_n9, ep_n10
from ep_n10 import *

EPN = "n11"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = dict(json.load(open(f"{EP}/scripts_{EPN}.json"))[EPN])
CAPT["03"] = "At three in the morning, it buzzed. “Motion detected. Front path.”"
CAPT["05"] = "3:04. Two footprints. Closer."
CAPT["06"] = "3:08. Six footprints. Right up to the step."
CAPT["07"] = "“A fox,” I told myself. But foxes don't walk on two feet."
CAPT["11"] = "3:12. “Motion detected. Front door.”"
CAPT["14"] = "Then it buzzed again. “Motion detected. Living room.”"
ep_n9.CAPT.clear(); ep_n9.CAPT.update(CAPT)          # mk() reads its captions from ep_n9
PAD = {"04": .5, "06": .6, "07": .4, "09": .9, "12": .8, "13": 1.1, "14": .6, "15": .9, "16": 2.6}
DUR = {"n11_00": 2.8}
for k in sorted(CAPT): DUR[f"n11_{k}"] = VO[f"n11_{k}"] + PAD.get(k, .35)
DUR["n11_99"] = 3.6
LED = (90, 230, 214); FROST = (176, 198, 200); WET = (30, 44, 50); TREE = (255, 120, 70)

# ---------- small props ----------
def foot(c, x, y, s, colr=WET, a=.9, rot=0.0, left=True):
    """A bare footprint, heel at the bottom. s = length."""
    c.save(); c.translate(x, y); c.rotate(rot); m = 1 if left else -1
    oval(c, 0, 0, .2 * s, .2 * s, colr, a)                       # heel
    c.new_path(); c.move_to(-.17 * s * m, -.05 * s); c.curve_to(-.24 * s * m, -.35 * s, -.24 * s * m, -.55 * s, -.15 * s * m, -.68 * s)
    c.line_to(.2 * s * m, -.68 * s); c.curve_to(.2 * s * m, -.45 * s, .12 * s * m, -.25 * s, .17 * s * m, -.05 * s); c.close_path(); c.set_source_rgba(*col(colr), a); c.fill()
    for k, (dx, r) in enumerate(((.13, .075), (.02, .055), (-.07, .05), (-.14, .045), (-.2, .04))):
        oval(c, dx * s * m, -.8 * s + abs(k - 0) * .025 * s, r * s, r * s * 1.1, colr, a)
    c.restore()

def path_view(c, w, h, n=0, day=False):
    """Seen from the door camera: frosty front path down to the gate, the street lamp beyond."""
    if day: vgrad(c, 0, .36 * h, (120, 134, 140), (170, 180, 182))
    else: vgrad(c, 0, .36 * h, (6, 10, 12), (20, 30, 32))
    for k in range(4): c.rectangle(-30 + k * w * .3, .1 * h, w * .27, .26 * h); c.set_source_rgb(*col((24, 30, 34) if not day else (96, 104, 108))); c.fill()
    lamp(c, w * .78, .37 * h, .3 * h, 0 if day else 1)
    vgrad(c, .36 * h, h, (118, 140, 144) if not day else (196, 212, 214), (60, 78, 82) if not day else (150, 168, 172))
    rng = np.random.default_rng(2)
    for k in range(500):
        x, y = rng.uniform(0, w), rng.uniform(.36 * h, h); dot(c, x, y, rng.uniform(1, 2.6), (220, 236, 236), rng.uniform(.15, .5))
    poly(c, [(w * .43, .4 * h), (w * .57, .4 * h), (w * .9, h), (w * .1, h)], FROST if not day else (214, 226, 228))     # the path
    for k in range(9):
        y = .4 * h + (h - .4 * h) * (k / 9) ** 1.4; q = (y - .4 * h) / (.6 * h); hw = w * (.07 + .33 * q)
        c.set_source_rgba(*col((90, 110, 114)), .5); c.set_line_width(1 + 3 * q); c.move_to(w * .5 - hw, y); c.line_to(w * .5 + hw, y); c.stroke()
    c.rectangle(0, .36 * h - .07 * h, w * .4, .07 * h); c.rectangle(w * .6, .36 * h - .07 * h, w * .4, .07 * h); c.set_source_rgb(*col((40, 50, 52) if not day else (110, 118, 118))); c.fill()
    for x in (w * .4, w * .6): c.rectangle(x - 8, .36 * h - .1 * h, 16, .1 * h); c.set_source_rgb(*col((30, 36, 38))); c.fill()
    # footprints: from the gate (far) towards the door (near)
    for k in range(n):
        q = .08 + .82 * (k / 5) ** 1.15; y = .4 * h + .6 * h * q; s = 22 + 120 * q
        foot(c, w * .5 + (-1 if k % 2 else 1) * (6 + 34 * q), y, s, a=.85, left=bool(k % 2))
    c.rectangle(0, .95 * h, w, .05 * h); c.set_source_rgb(*col((70, 76, 76) if not day else (140, 140, 136))); c.fill()

def hall_view(c, w, h):
    """Seen from the hall ceiling: my front door from the inside, the mat, the wet prints."""
    vgrad(c, 0, h, (48, 52, 50), (22, 26, 26))
    c.rectangle(w * .25, .08 * h, w * .5, .7 * h); c.set_source_rgb(*col((70, 74, 70))); c.fill()
    c.rectangle(w * .29, .11 * h, w * .42, .67 * h); shaded(c, (60, 66, 62), w * .29, w * .71, .9)
    c.rectangle(w * .36, .16 * h, w * .28, .18 * h); c.set_source_rgb(*col((120, 132, 130))); c.fill()     # glass panel
    rrect(c, w * .4, .46 * h, w * .2, .03 * h, 6); c.set_source_rgb(*col((30, 32, 30))); c.fill()           # letterbox
    dot(c, w * .66, .5 * h, 10, (140, 140, 120)); c.set_source_rgb(*col((150, 150, 130))); c.set_line_width(3)
    c.move_to(w * .66, .4 * h); c.curve_to(w * .6, .44 * h, w * .56, .44 * h, w * .52, .41 * h); c.stroke()     # chain
    for k in range(3): rrect(c, w * .07, .2 * h + k * 70, 60, 26, 10); c.set_source_rgb(*col((70, 70, 64))); c.fill()
    oval(c, w * .1, .42 * h, 60, 150, (40, 42, 40))                                                               # coat
    vgrad(c, .78 * h, h, (58, 52, 44), (30, 28, 24))
    poly(c, [(w * .22, .8 * h), (w * .78, .8 * h), (w * .84, .97 * h), (w * .16, .97 * h)], (70, 66, 54))         # mat
    for k in range(4):
        foot(c, w * (.46 + .08 * (k % 2)), .9 * h - k * 0.0, 50, (14, 18, 18), .8, rot=math.pi, left=bool(k % 2)) if k < 2 else None
    for k in range(4): foot(c, w * (.46 + .08 * (k % 2)), .99 * h + k * 60, 70, (14, 18, 18), .6, rot=math.pi, left=bool(k % 2))

def sofa_view(c, w, h):
    """Seen from right behind the sofa: the back of my head, my phone glowing, the tree."""
    vgrad(c, 0, h, (30, 32, 32), (14, 16, 16))
    c.rectangle(w * .55, .3 * h, w * .38, .22 * h); c.set_source_rgb(*col((8, 10, 10))); c.fill()                 # tv
    poly(c, [(w * .12, .58 * h), (w * .2, .2 * h), (w * .28, .58 * h)], (40, 44, 40))                             # tree
    for k in range(12): dot(c, w * (.14 + .12 * ((k * 37) % 10) / 10), .26 * h + k * .027 * h, 7, (230, 230, 220), .9)
    rrect(c, -20, .62 * h, w + 40, .4 * h, 50); shaded(c, (64, 66, 64), 0, w, .9, edge=False)                     # sofa back
    glow(c, w * .5, .55 * h, 260, .5, (210, 230, 230))
    oval(c, w * .5, .54 * h, .23 * w, .26 * h, (20, 22, 22)); oval(c, w * .5, .46 * h, .21 * w, .16 * h, (34, 36, 34))   # head + hair
    oval(c, w * .5, .84 * h, .44 * w, .2 * h, (26, 28, 28))                                                        # shoulders
    for sg in (-1, 1): oval(c, w * .5 + sg * .225 * w, .56 * h, .03 * w, .055 * h, (60, 62, 60))                    # ears

CAM_CACHE = {}
def cam(kind, n=0, cw=560, ch=640):
    """Door-camera picture: drawn, bent into a fisheye, made night-vision grey-green. Returns an ARGB surface."""
    key = (kind, n, cw, ch)
    if key in CAM_CACHE: return CAM_CACHE[key]
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, cw, ch); q = cairo.Context(s)
    {"path": lambda: path_view(q, cw, ch, n), "hall": lambda: hall_view(q, cw, ch), "sofa": lambda: sofa_view(q, cw, ch)}[kind]()
    s.flush(); a = np.ndarray((ch, cw, 4), np.uint8, s.get_data()).copy()
    yy_, xx_ = np.mgrid[0:ch, 0:cw].astype(np.float32); nx = (xx_ - cw / 2) / (cw / 2); ny = (yy_ - ch / 2) / (ch / 2)
    r2 = nx * nx + ny * ny; f = (1 + .28 * r2) / 1.28 + .12
    mx = (nx * f * cw / 2 + cw / 2).astype(np.float32); my = (ny * f * ch / 2 + ch / 2).astype(np.float32)
    a = cv2.remap(a, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    g = (.11 * a[:, :, 0] + .59 * a[:, :, 1] + .3 * a[:, :, 2]).astype(np.float32)
    g = np.clip((g - 20) * 1.25, 0, 255)
    v = np.clip(1.15 - .55 * r2, 0, 1)
    out = np.zeros_like(a); out[:, :, 0] = g * .82 * v; out[:, :, 1] = g * 1.0 * v; out[:, :, 2] = g * .78 * v; out[:, :, 3] = 255
    for y in range(0, ch, 4): out[y] = (out[y] * .82).astype(np.uint8)
    im = cairo.ImageSurface.create_for_data(bytearray(out.tobytes()), cairo.FORMAT_ARGB32, cw, ch)
    CAM_CACHE[key] = im; return im

def stamp(c, x, y, txt, t, size=26):
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    c.set_source_rgba(.92, .96, .94, .9); c.move_to(x, y); c.show_text(txt)
    if int(t * 2) % 2 == 0: dot(c, x + 16, y + 26, 9, (220, 40, 50))
    c.set_font_size(size * .85); c.set_source_rgba(.92, .96, .94, .9); c.move_to(x + 34, y + 35); c.show_text("REC")

def itext(c, txt, x, y, size, colr=(236, 242, 240), a=1.0, bold=True, center=False):
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
    if center: xb, yb, tw, th, xa, ya = c.text_extents(txt); x = x - tw / 2 - xb
    c.set_source_rgba(*col(colr), a); c.move_to(x, y); c.show_text(txt)

# ---------- the phone ----------
PW, PH = 620, 1200
def phone(c, screen, cx=540, cy=800, rot=-.03, buzz=0.0, t=0.0, s=1.0):
    c.save(); c.translate(cx + buzz * 7 * math.sin(t * 90), cy); c.rotate(rot + buzz * .006 * math.sin(t * 70)); c.scale(s, s)
    glow(c, 0, 0, 900, .3, (90, 180, 180))
    rrect(c, -PW / 2, -PH / 2, PW, PH, 74); c.set_source_rgb(*col((8, 11, 13))); c.fill_preserve(); c.set_source_rgb(*col((84, 100, 104))); c.set_line_width(7); c.stroke()
    sw, sh = PW - 56, PH - 56
    c.save(); c.translate(-sw / 2, -sh / 2); rrect(c, 0, 0, sw, sh, 50); c.clip(); screen(c, sw, sh, t); c.restore()
    rrect(c, -70, -PH / 2 + 40, 140, 30, 15); c.set_source_rgb(*col((4, 6, 7))); c.fill()
    c.restore()

def lock(time_, banners=()):
    """banners: (start time, title, line, clock) -> a lock screen with notifications sliding in."""
    def scr(c, w, h, t):
        vgrad(c, 0, h, (22, 46, 52), (8, 16, 20))
        for k in range(3): glow(c, w * (.2 + .3 * k), h * (.75 + .05 * k), 300, .12, (60, 120, 120))
        itext(c, "Wednesday 23 December", w / 2, 170, 30, (200, 220, 220), .9, False, True)
        text_center(c, time_, w / 2, 330, 170, (230, 240, 238))
        for j, (t0, ttl, line, clk) in enumerate(banners):
            p = ease(cl((t - t0) / .35))
            if p <= 0: continue
            y = 420 + j * 170 - 60 * (1 - p)
            rrect(c, 26, y, w - 52, 150, 30); c.set_source_rgba(.88, .92, .92, .9 * p); c.fill()
            rrect(c, 50, y + 30, 70, 70, 18); c.set_source_rgba(*col((26, 40, 44)), p); c.fill(); dot(c, 85, y + 65, 18, LED, p); dot(c, 85, y + 65, 8, (20, 30, 34), p)
            itext(c, ttl, 140, y + 60, 30, (16, 22, 24), p); itext(c, clk, w - 150, y + 60, 26, (70, 80, 82), p, False)
            itext(c, line, 140, y + 105, 25, (40, 48, 50), p, False)
    return scr

def app(kind, n, clock, label="FRONT DOOR", t_cut=None):
    def scr(c, w, h, t):
        vgrad(c, 0, h, (14, 18, 20), (8, 10, 12))
        itext(c, "‹", 30, 120, 60, (200, 210, 210)); itext(c, label, w / 2, 112, 38, (236, 242, 240), 1, True, True)
        itext(c, "Motion detected", w / 2, 160, 28, (240, 120, 110), 1, False, True)
        im = cam(kind, n); c.save(); c.translate(0, 200); c.rectangle(0, 0, 564, 640); c.clip(); c.set_source_surface(im, 2, 0); c.paint(); c.restore()
        stamp(c, 24, 240, f"23-12-2026  {clock}", t)
        y = 880
        itext(c, "TODAY", 34, y, 26, (130, 146, 148))
        for j, (ck, ln) in enumerate(((clock[:5], label.title()), ("02:58", "Live view ended"))):
            rrect(c, 24, y + 24 + j * 110, w - 48, 92, 20); c.set_source_rgba(1, 1, 1, .07); c.fill()
            itext(c, ck, 50, y + 82 + j * 110, 30, (236, 242, 240)); itext(c, ln, 170, y + 82 + j * 110, 28, (170, 186, 186), 1, False)
    return scr

# ---------- scenes ----------
def title(c): ad_title(c, "MOTION DETECTED")

def s01(c):
    vgrad(c, 0, H, (34, 42, 44), (16, 22, 24)); rng = np.random.default_rng(4)
    for r in range(48):
        for k in range(8): c.rectangle(k * 150 - 70 * (r % 2), r * 40, 142, 33); c.set_source_rgba(*col((70, 84, 86)), rng.uniform(.1, .35)); c.fill()
    c.rectangle(170, 260, 600, 1300); c.set_source_rgb(*col((84, 96, 96))); c.fill(); c.rectangle(204, 294, 532, 1300); shaded(c, (30, 62, 66), 204, 736, .95)
    for x in (250, 490): c.rectangle(x, 980, 200, 420); c.set_source_rgba(0, 0, 0, .22); c.fill()
    c.rectangle(270, 320, 400, 90); c.set_source_rgba(*col(WARM), .5); c.fill(); c.rectangle(462, 320, 16, 90); c.set_source_rgb(*col((30, 58, 62))); c.fill()
    text_center(c, "14", 470, 470, 90, (222, 196, 124)); dot(c, 690, 960, 22, (200, 168, 96)); rrect(c, 360, 860, 220, 40, 8); c.set_source_rgb(*col((180, 150, 84))); c.fill()
    for k in range(40):        # holly wreath with a red bow: the only colour
        a = k * math.pi / 20; oval(c, 470 + 120 * math.cos(a), 760 + 120 * math.sin(a), 34, 20, (28, 64, 44) if k % 2 else (20, 50, 34), 1, a + 1.2)
    for a in (-.5, .5): oval(c, 470 + 40 * math.sin(a) * 2, 880, 40, 22, RED, 1, a)
    dot(c, 470, 880, 16, (150, 20, 34))
    rrect(c, 830, 760, 110, 230, 30); shaded(c, (40, 46, 48), 830, 940, 1.0)       # the camera
    dot(c, 885, 830, 34, (10, 14, 16)); dot(c, 885, 830, 16, (40, 70, 90))
    rrect(c, 330, 1560, 280, 200, 10); shaded(c, (120, 96, 64), 330, 610, .8); c.rectangle(330, 1620, 280, 30); c.set_source_rgba(*col((200, 190, 150)), .6); c.fill()
    c.rectangle(0, 1560, W, 40); c.set_source_rgb(*col((60, 70, 70))); c.fill()
def s01d(c, t, T):
    p = .6 + .4 * math.sin(t * 3)
    c.new_path(); c.arc(885, 930, 30, 0, 2 * math.pi); c.set_source_rgba(*col(LED), .9 * p); c.set_line_width(8); c.stroke(); glow(c, 885, 930, 120, .5 * p, LED)
    if t > 1.0: glow(c, 885, 830, 70, .35 * cl((t - 1) / .5), LED)

def s02(c): vgrad(c, 0, H, (12, 16, 18), (24, 32, 34))
def s02d(c, t, T):
    def scr(c2, w, h, tt):
        app("path", 0, "22:41:07", "FRONT DOOR")(c2, w, h, tt)
        rrect(c2, 24, 1000, w - 48, 110, 24); c2.set_source_rgb(*col((22, 30, 32))); c2.fill()
        itext(c2, "Tell me about any motion", 50, 1066, 30, (236, 242, 240))
        on = ease(cl((tt - 1.6) / .3)); rrect(c2, w - 150, 1030, 100, 52, 26); c2.set_source_rgb(*col((60, 66, 66) if on < .5 else (40, 170, 150))); c2.fill(); dot(c2, w - 124 + 48 * on, 1056, 22, (240, 244, 244))
    rrect(c, 0, 0, 0, 0, 0); phone(c, scr, 540, 800, -.03, 0, t)
    c.set_source_rgb(*col((18, 24, 26))); c.set_line_width(110); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(980, 1500); c.line_to(860, 1250); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    oval(c, 840, 1220, 60, 46, (30, 38, 40))

def bedroom(c):
    vgrad(c, 0, H, (6, 9, 11), (14, 18, 20))
def s03d(c, t, T):
    phone(c, lock("03:00", [(1.4, "FRONT DOOR", "Motion detected · Front path", "now")]), 540, 800, .02, cl((t - 1.4) / .1) * cl((2.4 - t) / .2), t)

def s04(c): vgrad(c, 0, H, (10, 13, 15), (20, 26, 28))
def s04d(c, t, T): phone(c, app("path", 1, "03:00:42"), 540, 800, -.02, 0, t)
def s05d(c, t, T):
    if t < 1.2: phone(c, lock("03:04", [(.15, "FRONT DOOR", "Motion detected · Front path", "now")]), 540, 800, .02, cl((.6 - t) / .2), t)
    else: phone(c, app("path", 2, "03:04:19"), 540, 800, -.02, 0, t)
def s06d(c, t, T):
    if t < 1.1: phone(c, lock("03:08", [(.1, "FRONT DOOR", "Motion detected · Front path", "now")]), 540, 800, .02, cl((.5 - t) / .2), t)
    else: phone(c, app("path", 6, "03:08:51"), 540, 800, -.02, 0, t)

def fox(c, x, y, s, step=0.0, look=0.0, ey=0.0):
    k = (16, 22, 24)
    oval(c, x, y - .5 * s, .55 * s, .22 * s, k)
    c.new_path(); c.move_to(x - .5 * s, y - .55 * s); c.curve_to(x - .95 * s, y - .65 * s, x - 1.25 * s, y - .35 * s, x - 1.35 * s, y - .5 * s); c.curve_to(x - 1.15 * s, y - .2 * s, x - .8 * s, y - .3 * s, x - .45 * s, y - .42 * s); c.close_path(); c.set_source_rgb(*col(k)); c.fill()
    for j, dx in enumerate((-.38, -.25, .3, .42)):
        a = math.sin(step + j * math.pi / 2) * .12 * s; c.set_source_rgb(*col(k)); c.set_line_width(.07 * s); c.move_to(x + dx * s, y - .4 * s); c.line_to(x + dx * s + a, y); c.stroke()
    hx = x + .62 * s; hy = y - .72 * s
    poly(c, [(hx - .22 * s, hy - .1 * s), (hx + .3 * s + .1 * s * look, hy + .08 * s), (hx - .1 * s, hy + .2 * s)], k)
    poly(c, [(hx - .2 * s, hy - .08 * s), (hx - .14 * s, hy - .34 * s), (hx - .04 * s, hy - .06 * s)], k); poly(c, [(hx - .02 * s, hy - .06 * s), (hx + .06 * s, hy - .32 * s), (hx + .12 * s, hy - .02 * s)], k)
    if ey: eyes(c, hx + .02 * s, hy + .02 * s, .06 * s, ey)
def s07(c):
    night(c, 1150); moon(c, 820, 330, 50); housef(c, -80, 1060, 560, 15, snow=False, L=.45, num=False); housef(c, 600, 1060, 560, 16, snow=False, L=.45, num=False)
    c.rectangle(0, 1060, W, 140); c.set_source_rgb(*col((22, 28, 30))); c.fill(); vgrad(c, 1190, H, (100, 120, 124), (40, 52, 56))
    gwall(c, 1300, 130, gate=(1200, 1300), snow=True, colr=(40, 48, 50))
def s07d(c, t, T):
    x = 160 + 110 * t; glow(c, x, 1050, 420, .25, MOON); fox(c, x, 1172, 320, t * 9, ey=1.0)

def s08(c):
    s_ = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); q = cairo.Context(s_); path_view(q, W, int(H * .82), 0, day=True); s_.flush()
    c.set_source_surface(s_, 0, 0); c.paint(); c.rectangle(0, H * .82, W, H * .18); c.set_source_rgb(*col((110, 104, 92))); c.fill()
    for k in range(6): c.rectangle(0, H * .82 + k * 60, W, 4); c.set_source_rgba(0, 0, 0, .15); c.fill()
def s08d(c, t, T):
    for k in range(40): dot(c, (k * 211) % W, (k * 97 + t * 30) % (H * .8), 2, (250, 252, 252), .25)

def s09(c):
    vgrad(c, 0, H, (30, 30, 28), (14, 14, 14))
    c.rectangle(140, 0, 800, 760); shaded(c, (44, 62, 64), 140, 940, .7)                # bottom of the door, from inside
    rrect(c, 380, 380, 320, 60, 10); c.set_source_rgb(*col((150, 130, 80))); c.fill(); rrect(c, 395, 395, 290, 30, 6); c.set_source_rgb(*col((12, 12, 12))); c.fill()
    c.rectangle(0, 760, W, 30); c.set_source_rgb(*col((70, 66, 58))); c.fill()
    for k in range(10): c.rectangle(0, 790 + k * 120, W, 116); shaded(c, (64, 54, 42), 0, W, .55 + .04 * k, edge=False)
    poly(c, [(170, 830), (910, 830), (990, 1470), (90, 1470)], (82, 74, 58))
    for k in range(70): c.set_source_rgba(0, 0, 0, .18); c.set_line_width(3); x = 120 + k * 12; c.move_to(x, 840); c.line_to(x + (x - 540) * .1, 1460); c.stroke()
    text_center(c, "WELCOME", 540, 1180, 120, (60, 54, 42))
def s09d(c, t, T):
    a = cl((t - .4) / 1.2)
    for k, (x, y) in enumerate(((470, 980), (610, 1110), (470, 1290))):
        foot(c, x, y, 160, (24, 32, 34), .85 * cl(a * 3 - k), rot=math.pi, left=bool(k % 2))
    for k in range(3): u_ = ((t + k * .6) % 1.8) / 1.8; dot(c, 530 + k * 30, 1300 + 200 * u_ ** 2, 8, (140, 170, 172), .7 * (1 - u_))

def lounge(c):
    vgrad(c, 0, H, (12, 14, 16), (6, 8, 9))
    c.rectangle(0, 1240, W, 680); c.set_source_rgb(*col((18, 18, 18))); c.fill()
    poly(c, [(80, 1060), (200, 560), (320, 1060)], (16, 28, 22)); c.rectangle(185, 1060, 30, 80); c.set_source_rgb(*col((40, 30, 24))); c.fill()
    dot(c, 760, 400, 90, (60, 66, 64)); dot(c, 760, 400, 78, (150, 160, 156))
    rrect(c, 300, 1000, 760, 200, 40); shaded(c, (40, 42, 44), 300, 1060, .7); rrect(c, 260, 1130, 840, 220, 40); shaded(c, (48, 50, 52), 260, 1100, .75)
def tree_lights(c, t, a=1.0):
    for k in range(14):
        y = 620 + k * 30; x = 200 + (k % 4 - 1.5) * (14 + k * 6)
        f = .5 + .5 * math.sin(t * 2 + k * 1.3); dot(c, x, y, 7, TREE, a * (.4 + .6 * f)); glow(c, x, y, 40, .25 * a * f, TREE)
def me_sitting(c, t, glowa=1.0):
    k = (8, 10, 11)
    oval(c, 640, 1030, 130, 170, k); oval(c, 640, 800, 78, 90, k)
    c.set_source_rgb(*col(k)); c.set_line_width(56); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(640, 960); c.line_to(560, 1040); c.line_to(560, 940); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT)
    rrect(c, 528, 870, 36, 64, 6); c.set_source_rgb(*col((170, 220, 220))); c.fill(); glow(c, 560, 880, 260, .5 * glowa, (120, 210, 210))
    oval(c, 604, 806, 30, 50, (70, 110, 112), .5 * glowa)
def s10(c): lounge(c)
def s10d(c, t, T):
    tree_lights(c, t); me_sitting(c, t)
    m = 10 + int(t / T * 1.5); c.save(); c.translate(760, 400); c.set_source_rgb(*col((20, 24, 24))); c.set_line_width(8); c.move_to(0, 0); c.line_to(0, -60); c.stroke()
    c.set_line_width(6); a = m / 60 * 2 * math.pi; c.move_to(0, 0); c.line_to(66 * math.sin(a), -66 * math.cos(a)); c.stroke(); c.restore()

def s11d(c, t, T): phone(c, lock("03:12", [(.9, "FRONT DOOR", "Motion detected · Front door", "now")]), 540, 800, .02, cl((t - .9) / .1) * cl((1.9 - t) / .2), t)
def s12d(c, t, T): phone(c, app("hall", 0, "03:12:06"), 540, 800, -.02, 0, t)

def s13(c):
    vgrad(c, 0, H, (10, 12, 13), (18, 20, 20))
    poly(c, [(0, 0), (380, 420), (380, 1150), (0, H)], (20, 24, 24)); poly(c, [(W, 0), (700, 420), (700, 1150), (W, H)], (16, 20, 20))
    c.rectangle(380, 420, 320, 730); c.set_source_rgb(*col((26, 34, 34))); c.fill(); c.rectangle(410, 450, 260, 700); shaded(c, (30, 48, 50), 410, 670, .6)
    c.rectangle(470, 500, 140, 100); c.set_source_rgba(*col((120, 140, 150)), .35); c.fill()
    poly(c, [(380, 1150), (700, 1150), (W, H), (0, H)], (36, 30, 24))
    for k in range(8): c.set_source_rgba(0, 0, 0, .3); c.set_line_width(3); x = 380 + k * 45; c.move_to(x, 1150); c.line_to(540 + (x - 540) * 3.4, H); c.stroke()
    c.set_source_rgba(*col((90, 100, 100)), .4); c.set_line_width(3); c.rectangle(170, 150, 120, 70); c.stroke()      # where a camera would be: nothing
    dot(c, 230, 185, 5, (90, 100, 100), .5)
def s13d(c, t, T):
    for k in range(8):
        a = cl((t - .3 - k * .2) / .2); q = k / 7; y = 1180 + 700 * q ** 1.3; s = 26 + 150 * q
        foot(c, 540 + (-1 if k % 2 else 1) * (8 + 70 * q), y, s, (8, 12, 14), .85 * a, rot=math.pi, left=bool(k % 2))

def s14(c): lounge(c)
def s14d(c, t, T):
    tree_lights(c, t, .4); me_sitting(c, t, .5)
    phone(c, lock("03:13", [(.0, "FRONT DOOR", "Motion detected · Front door", "1m ago"), (1.8, "FRONT DOOR", "Motion detected · Living room", "now")]), 540, 760, .02, cl((t - 1.8) / .1) * cl((2.8 - t) / .2), t, s=.82)

def s15d(c, t, T): phone(c, app("sofa", 0, "03:13:02", "LIVING ROOM"), 540, 800, -.02, 0, t)

def s16(c):
    vgrad(c, 0, H, (6, 8, 9), (12, 14, 15))
    tl = [(150 + (k % 4) * 40, 500 + k * 40) for k in range(10)]
    for x, y in tl: dot(c, x, y, 6, TREE, .5)
    c.new_path(); c.move_to(-40, H); c.line_to(-40, 1180); c.curve_to(200, 1040, 500, 1000, 640, 1090); c.curve_to(760, 1170, 820, 1300, 900, H); c.close_path(); shaded(c, (40, 46, 50), 0, 900, .8, edge=False)
    for k in range(10): c.set_source_rgba(0, 0, 0, .25); c.set_line_width(5); c.move_to(40 + k * 70, 1120 - 20 * math.sin(k)); c.line_to(80 + k * 70, H); c.stroke()
    oval(c, 960, 760, 200, 280, (10, 12, 13))   # the edge of my head, right
def s16d(c, t, T):
    for k in range(2):
        t0 = .8 + k * 1.6; u_ = cl((t - t0) / .45)
        if 0 < u_ < 1: dot(c, 430, 300 + 760 * u_ ** 2, 11, (170, 200, 204), .9); c.move_to(430, 300 + 760 * u_ ** 2 - 30); c.line_to(430, 300 + 760 * u_ ** 2); c.set_source_rgba(*col((170, 200, 204)), .4); c.set_line_width(5); c.stroke()
        if u_ >= 1:
            r = cl((t - t0 - .45) / .6); oval(c, 430, 1062, 30 + 50 * r + 40 * k, 14 + 18 * r + 12 * k, (20, 26, 30), .8)
            for j in range(5): sp = cl((t - t0 - .45) / .25); dot(c, 430 + (j - 2) * 30 * sp, 1062 - 40 * math.sin(math.pi * sp), 4, (180, 210, 214), .8 * (1 - sp))
    a = ease(cl((t - (T - 2.3)) / .4))
    if a: eyes(c, 470, 330, 60, a * (0 if T - 1.4 < t < T - 1.32 else 1))

B = "n11_"
S = {
 B + "00": lambda: mk(title, None, z=(1.0, 1.04, 540, 800), fog=.15, bright=1.1),
 B + "01": lambda: mk(s01, s01d, z=(1.0, 1.10, 700, 900), key="01", fog=.2),
 B + "02": lambda: mk(s02, s02d, z=(1.0, 1.05, 540, 800), key="02", fog=.1),
 B + "03": lambda: mk(bedroom, s03d, z=(1.0, 1.06, 540, 700), key="03", fog=.1),
 B + "04": lambda: mk(s04, s04d, z=(1.0, 1.22, 540, 760), key="04", fog=.1),
 B + "05": lambda: mk(s04, s05d, z=(1.0, 1.08, 540, 760), key="05", fog=.1),
 B + "06": lambda: mk(s04, s06d, z=(1.0, 1.12, 540, 880), key="06", fog=.1),
 B + "07": lambda: mk(s07, s07d, z=(1.0, 1.06, 400, 1100), key="07", fog=.3),
 B + "08": lambda: mk(s08, s08d, z=(1.0, 1.06, 540, 1100), key="08", fog=.2, bright=1.0),
 B + "09": lambda: mk(s09, s09d, z=(1.0, 1.10, 540, 1100), key="09", fog=.15),
 B + "10": lambda: mk(s10, s10d, z=(1.0, 1.07, 600, 900), key="10", fog=.15),
 B + "11": lambda: mk(bedroom, s11d, z=(1.0, 1.06, 540, 700), key="11", fog=.1),
 B + "12": lambda: mk(s04, s12d, z=(1.0, 1.14, 540, 720), key="12", fog=.1),
 B + "13": lambda: mk(s13, s13d, z=(1.0, 1.08, 540, 1000), key="13", fog=.25),
 B + "14": lambda: mk(s14, s14d, z=(1.0, 1.05, 540, 800), key="14", fog=.1),
 B + "15": lambda: mk(s04, s15d, z=(1.0, 1.16, 540, 760), key="15", fog=.1),
 B + "16": lambda: mk(s16, s16d, z=(1.0, 1.10, 430, 700), key="16", fog=.15, fin=.3),
 B + "99": lambda: mk(ad_end, None, z=(1.0, 1.02, 540, 960), fog=.15),
}
SOUND = {"rain_default": 0.0, "waves_default": .1, "drone": 0.95,
         "rain": {}, "waves": {B + "01": .3, B + "07": .3, B + "08": .3},
         "hits": [(B + "00", .2, 40, .5, 2, "thud"), (B + "03", 1.4, 150, .06, 7, "boing"), (B + "05", .15, 150, .06, 7, "boing"), (B + "06", .1, 150, .06, 7, "boing"),
                  (B + "04", 1.5, 35, .4, 1.5, "thud"), (B + "06", 1.2, 34, .45, 1.4, "thud"), (B + "09", .5, 33, .4, 1.4, "thud"),
                  (B + "11", .9, 150, .06, 7, "boing"), (B + "12", .4, 32, .6, 1.3, "thud"), (B + "13", DUR[B + "13"] - 1.0, 34, .5, 1.4, "thud"),
                  (B + "14", 1.8, 150, .07, 7, "boing"), (B + "15", .3, 32, .7, 1.2, "thud"), (B + "16", .8 + .45, 1500, .06, 30, "bell"), (B + "16", 2.4 + .45, 1500, .06, 30, "bell"),
                  (B + "16", DUR[B + "16"] - 2.3, 32, .9, 1.1, "thud"), (B + "99", .1, 40, .4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=[f"n11_{a}" for a in sys.argv[2:]] or None, name="sheet_n11", at=(0.35, 0.93))
    else: render_episode(EPN, S, DUR, "After Dark - Motion Detected.mp4", SOUND)
