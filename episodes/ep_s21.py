import sys, json; sys.path.insert(0, "/home/claude/ep")
from style2 import *

EPN = "s21"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = {
 "01": "Three months. No city. No notebook. No Holloway.",
 "02": "Nova and Dex had a caravan by the sea, two hundred miles from Port Solace.",
 "03": "Dex fixed old radios. Nova was learning to sleep.",
 "04": "Then, one Tuesday, the post came.",
 "05": "One postcard. No stamp. No name.",
 "06": "On the front, a photo of their car. Taken yesterday. Outside the caravan.",
 "07": "On the back, six words.",
 "08": "“You still have something of mine.”",
 "09": "Nova had read those words before. 3:02am, the night it all started.",
 "10": "Dex stared at her. “We gave everything to the Herald.”",
 "11": "Nova was already reaching for the car keys.",
 "12": "“Not everything.”",
 "13": "That night, they drove back to Port Solace.",
}
DUR = {f"{EPN}_00": 3.4}
for k in sorted(CAPT): DUR[f"{EPN}_{k}"] = VO[f"{EPN}_{k}"] + (0.9 if k in ("08", "12") else 0.45)
DUR[f"{EPN}_99"] = 4.0

def caravan(c, x, y, s, lit=True):
    rrect(c, x - s, y - 0.8 * s, 2 * s, 0.8 * s, 0.2 * s); c.set_source_rgb(*col((16, 10, 28))); c.fill_preserve(); c.set_source_rgb(*col(TEAL)); c.set_line_width(4); c.stroke()
    for k in range(2):
        rrect(c, x - 0.7 * s + k * 0.8 * s, y - 0.62 * s, 0.45 * s, 0.25 * s, 0.05 * s); c.set_source_rgb(*col((255, 200, 110) if lit else (30, 30, 50))); c.fill()
    c.rectangle(x + 0.55 * s, y - 0.65 * s, 0.25 * s, 0.6 * s); c.set_source_rgb(*col((30, 18, 50))); c.fill_preserve(); c.set_source_rgba(*col(PINK), .8); c.set_line_width(3); c.stroke()
    for sg in (-0.5, 0.2): c.new_path(); c.arc(x + sg * s, y, 0.14 * s, 0, 2 * math.pi); c.set_source_rgb(.05, .03, .08); c.fill()

def sea_night(c):
    synth_sky(c, 1200); c.new_path(); c.arc(820, 380, 70, 0, 2 * math.pi); c.set_source_rgb(*col((250, 236, 220))); c.fill()
    neon_sea(c, 1200, 1500); vgrad(c, 1500, H, (30, 20, 30), (12, 8, 16))

def postcard(c, x, y, w, ang=0.0, side="back", text_alpha=1.0):
    h = w * 0.66
    c.save(); c.translate(x, y); c.rotate(ang)
    c.rectangle(-w / 2, -h / 2, w, h); c.set_source_rgb(*col((236, 226, 200))); c.fill()
    if side == "front":
        c.rectangle(-w / 2 + 20, -h / 2 + 20, w - 40, h - 40); c.set_source_rgb(*col((30, 18, 46))); c.fill()
        c.save(); c.rectangle(-w / 2 + 20, -h / 2 + 20, w - 40, h - 40); c.clip()
        vgrad(c, -h / 2, h / 2 - 60, (20, 12, 40), (60, 26, 80), -w / 2, w / 2)
        caravan(c, -w * 0.18, h * 0.22, w * 0.17)
        car_back(c, w * 0.18, h * 0.36, w * 0.34)
        c.restore()
    else:
        c.set_source_rgba(0.3, 0.25, 0.2, .4); c.set_line_width(2); c.move_to(0, -h / 2 + 30); c.line_to(0, h / 2 - 30); c.stroke()
        for k in range(4): c.move_to(30, -h * 0.1 + k * 60); c.line_to(w / 2 - 30, -h * 0.1 + k * 60); c.stroke()
        c.rectangle(w / 2 - 130, -h / 2 + 25, 100, 120); c.set_source_rgba(0.4, 0.3, 0.25, .5); c.set_line_width(3); c.stroke()
        c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(w * 0.05)
        for k, l in enumerate(["You still have", "something of mine."]):
            c.move_to(-w / 2 + 40, -h * 0.05 + k * w * 0.07); c.set_source_rgba(0.12, 0.08, 0.2, text_alpha); c.show_text(l)
    c.restore()

def radio(c, x, y, s):
    rrect(c, x - s, y - 0.6 * s, 2 * s, 0.6 * s, 0.06 * s); c.set_source_rgb(*col((60, 36, 30))); c.fill()
    c.rectangle(x - 0.85 * s, y - 0.5 * s, 1.0 * s, 0.4 * s); c.set_source_rgb(*col((30, 20, 20))); c.fill()
    for k in range(2): c.new_path(); c.arc(x + 0.4 * s + k * 0.35 * s, y - 0.3 * s, 0.12 * s, 0, 2 * math.pi); c.set_source_rgb(*col((200, 170, 120))); c.fill()

def page(c, x, y, w, circle=0.0):
    h = w * 1.25
    c.save(); c.translate(x, y); c.rotate(-0.05)
    c.move_to(-w / 2, -h / 2); c.line_to(w / 2, -h / 2)
    for k in range(12): c.line_to(w / 2 - (k % 2) * 20, -h / 2 + (k + 1) * h / 12)
    c.line_to(-w / 2, h / 2); c.close_path(); c.set_source_rgb(*col((232, 214, 170))); c.fill()
    c.set_source_rgba(0.5, 0.6, 0.8, .4); c.set_line_width(2)
    for k in range(1, 9): c.move_to(-w / 2 + 20, -h / 2 + 90 + k * 70); c.line_to(w / 2 - 30, -h / 2 + 90 + k * 70); c.stroke()
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(w * 0.075)
    c.move_to(-w * 0.32, -h / 2 + 80); c.set_source_rgb(.2, .16, .14); c.show_text("PAYROLL — Q4")
    c.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(w * 0.06)
    for k, (n, v) in enumerate([("??????", "50k"), ("??????", "30k"), ("??????", "12k")]):
        c.move_to(-w / 2 + 40, -h / 2 + 210 + k * 140); c.set_source_rgba(.2, .16, .14, .25); c.show_text(n)
        c.move_to(w / 2 - 140, -h / 2 + 210 + k * 140); c.show_text(v)
    if circle > 0:
        c.new_path(); c.save(); c.translate(w * 0.15, -h / 2 + 62); c.scale(1.9, 0.7); c.arc(0, 0, 70, 0, 2 * math.pi * circle); c.restore()
        c.set_source_rgb(*col(PINK)); c.set_line_width(6); c.stroke()
    c.restore()

def mk(bg, dyn=None, z=(1.0, 1.06, 540, 960), rain=0.5, key=None, cy=1160):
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

def s01(c): synth_sky(c, 1150); sun(c, 540, 1150, 300); skyline(c, 1150, 120, dim=.7); palm(c, 80, 1220, 500); palm(c, 1000, 1220, 460, -1); neon_sea(c, 1150, H)
def s02(c): sea_night(c); caravan(c, 540, 1700, 330); palm(c, 140, 1720, 560)
def s03(c): lamp_room(c, 540)
def s03d(c, t, T):
    radio(c, 540, 1500, 260); silhouette(c, 540, 1500, 420, "dex")
    c.new_path(); c.arc(440, 1210, 16, 0, 2 * math.pi); c.set_source_rgba(1, .8, .4, .5 + .5 * abs(math.sin(t * 3))); c.fill()
def s04(c):
    vgrad(c, 0, H, (26, 14, 44), (10, 6, 18))
    rrect(c, 290, 200, 500, 1500, 20); c.set_source_rgb(*col((34, 20, 56))); c.fill_preserve(); c.set_source_rgb(*col(TEAL)); c.set_line_width(5); c.stroke()
    c.rectangle(420, 820, 240, 40); c.set_source_rgb(*col((14, 8, 24))); c.fill_preserve(); c.set_source_rgb(*col(PINK)); c.stroke()
def s04d(c, t, T):
    p = ease((t - 0.6) / 1.2); postcard(c, 540 + 30 * p, 860 + 800 * p, 300, ang=0.4 * p, side="back", text_alpha=0)
def s05(c):
    vgrad(c, 0, H, (40, 24, 40), (16, 10, 20))
    rrect(c, 120, 1100, 840, 600, 30); c.set_source_rgb(*col((70, 40, 50))); c.fill()
    postcard(c, 540, 1380, 560, ang=0.12, side="back", text_alpha=0)
def s06(c): vgrad(c, 0, H, (20, 12, 34), (8, 4, 14)); postcard(c, 540, 900, 900, ang=-0.04, side="front")
def s07(c): vgrad(c, 0, H, (20, 12, 34), (8, 4, 14)); postcard(c, 540, 900, 900, ang=0.03, side="back")
def s09(c):
    vgrad(c, 0, H, (40, 8, 40), (12, 4, 20))
    phone(c, 540, 900, 420, "3:02", "Saturday", [("Unknown number", "You have something\nof mine.")], glow=PINK)
def s10(c): lamp_room(c, 540)
def s10d(c, t, T): silhouette(c, 540, 1700, 520, "dex")
def s11(c):
    lamp_room(c, 700)
    c.rectangle(0, 1400, W, 520); c.set_source_rgb(*col((30, 18, 40))); c.fill()
def s11d(c, t, T):
    p = ease(t / T)
    kx, ky = 700, 1420
    c.new_path(); c.arc(kx, ky, 34, 0, 2 * math.pi); c.set_source_rgb(*col((200, 200, 210))); c.set_line_width(8); c.stroke()
    rrect(c, kx + 20, ky - 14, 130, 28, 8); c.set_source_rgb(*col((40, 30, 50))); c.fill_preserve(); c.set_source_rgb(*col(PINK)); c.set_line_width(3); c.stroke()
    hx = -200 + 760 * p
    c.move_to(-50, 1480); c.line_to(hx, 1440); c.line_to(hx + 60, 1470); c.line_to(hx, 1500); c.line_to(-50, 1560); c.close_path()
    c.set_source_rgb(*col((12, 8, 26))); c.fill_preserve(); c.set_source_rgb(*col(TEAL)); c.set_line_width(3); c.stroke()
def s12(c): vgrad(c, 0, H, (20, 10, 34), (6, 4, 12))
def s12d(c, t, T):
    silhouette(c, 540, H + 80, 480, "nova")
    page(c, 540, 900, 560, circle=ease((t - 0.5) / 0.8))
def s13(c): road(c)
def s13d(c, t, T):
    c.rectangle(760, 760, 260, 120); c.set_source_rgb(*col((20, 90, 60))); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(4); c.stroke()
    c.rectangle(880, 880, 14, 200); c.set_source_rgb(.3, .3, .35); c.fill()
    text_center(c, "PORT SOLACE 12", 890, 840, 40, (255, 255, 255))
    car_back(c, 540, 1600 - 60 * ease(t / T), 600 - 120 * ease(t / T))

S = {
 "s21_00": lambda: mk(lambda c: title_card(c, "PORT SOLACE", "SEASON 2 · EPISODE 1", "HOMECOMING"), None, z=(1.0, 1.03, 540, 700), rain=0.3),
 "s21_01": lambda: mk(s01, lambda c, t, T: car_back(c, 540, 1500, 260), key="01", rain=0.2),
 "s21_02": lambda: mk(s02, key="02", z=(1.0, 1.08, 540, 1500)),
 "s21_03": lambda: mk(s03, s03d, key="03", z=(1.0, 1.05, 540, 1200)),
 "s21_04": lambda: mk(s04, s04d, key="04", z=(1.0, 1.04, 540, 900), rain=0),
 "s21_05": lambda: mk(s05, key="05", cy=1560, z=(1.0, 1.1, 540, 1380), rain=0),
 "s21_06": lambda: mk(s06, key="06", cy=1560, z=(1.0, 1.08, 640, 960), rain=0),
 "s21_07": lambda: mk(s07, key="07", cy=1560, z=(1.0, 1.05, 540, 900), rain=0),
 "s21_08": lambda: mk(s07, key="08", cy=1560, z=(1.25, 1.45, 380, 920), rain=0),
 "s21_09": lambda: mk(s09, key="09", z=(1.0, 1.06, 540, 900), rain=0),
 "s21_10": lambda: mk(s10, s10d, key="10", z=(1.0, 1.06, 540, 900), rain=0),
 "s21_11": lambda: mk(s11, s11d, key="11", z=(1.0, 1.04, 640, 1400), rain=0),
 "s21_12": lambda: mk(s12, s12d, key="12", z=(1.0, 1.08, 540, 900), rain=0),
 "s21_13": lambda: mk(s13, s13d, key="13", z=(1.0, 1.04, 540, 1100), rain=0.6),
 "s21_99": lambda: mk(lambda c: end_card_synth(c, 2, "ACQUITTED"), None, z=(1.0, 1.02, 540, 960), rain=0.3),
}
SOUND = {"rain_default": 0.5, "waves_default": 0.3, "drone": 0.7, "rain": {"s21_04": 0.1, "s21_05": 0.1, "s21_06": 0, "s21_07": 0, "s21_08": 0, "s21_09": 0, "s21_10": 0, "s21_11": 0, "s21_12": 0},
         "waves": {"s21_02": 0.8, "s21_01": 0.7}, "hits": [("s21_00", 0.2, 40, 0.5, 2, "thud"), ("s21_08", 0.1, 45, 0.6, 2, "thud"), ("s21_09", 0.2, 880, 0.15, 4, "bell"),
                  ("s21_12", 0.3, 40, 0.6, 2, "thud"), ("s21_13", 0.1, 0, 0.3, 0, "whoosh"), ("s21_99", 0.1, 40, 0.5, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, name=f"sheet_{EPN}", at=(0.7,))
    else: render_episode(EPN, S, DUR, "Port Solace S2 Ep1 - Homecoming.mp4", SOUND)
