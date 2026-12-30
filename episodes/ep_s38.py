import sys, json; sys.path.insert(0, "/home/claude/ep")
from style2 import *
import ep_s24 as E4
from ep_s24 import glow, AMBER, holloway_hat
from ep_s23 import ship, fog_band
from ep_s25 import st, fl, fp, GOLD, TWO
from ep_s26 import police_car, doyle, BLUE
from ep_s31 import RED
from ep_s32 import interior, oil_lamp
from ep_s33 import bounty
from ep_s35 import father
import ep_s37 as E7
from ep_s37 import doors_inside, chain, floor_ring, boot, causeway_far, book_card, STEEL

EPN = "s38"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
CAPT = {
 "01": "The engines stopped. Something hard bumped the hull. We weren't at sea any more.",
 "02": "Footsteps outside. Then the bolts slid back. One... then the other.",
 "03": "The doors opened on the causeway jetty. Daniel Calloway stood there, with his stick. And a key.",
 "04": "Dex didn't move. “He says you're delivering us. To the one who writes the payroll.”",
 "05": "Daniel looked at the chain. “I put that on him, son. Not them.”",
 "06": "“He's the only man who knows the name. I needed him somewhere he couldn't run.”",
 "07": "“And that box was the only way past every crew in Port Solace. 90k says they were looking.”",
 "08": "Down the jetty, blue lights. No siren. A police car, and a man in a peaked cap.",
 "09": "Sergeant Doyle. The smallest name on the list. He touched his cap to me, and waited.",
 "10": "Holloway lifted the chain. “The deal still stands, Nova. Get me off this ship. You get the name.”",
 "11": "Daniel held out the key. Not to Dex. To me. “Your choice,” he said.",
 "12": "Last time we were on this causeway, he smiled and let us go. So I let him go.",
 "13": "The chain dropped. Holloway stood up, leaned in, and whispered the name in my ear.",
 "14": "It was a name I'd seen on every page. Under the ink.",
 "15": "Then he walked down the jetty, got into Doyle's car. And the blue lights went out.",
}
PAD = {"01": .7, "02": .7, "03": .8, "04": .6, "05": .8, "06": .6, "07": .7, "08": .7, "09": .8, "10": .7, "11": .9, "12": .8, "13": .8, "14": 1.2, "15": 3.0}
DUR = {f"{EPN}_00": 3.0}
for k in sorted(CAPT): DUR[f"{EPN}_{k}"] = VO[f"{EPN}_{k}"] + PAD.get(k, 0.45)
DUR[f"{EPN}_99"] = 4.0
E4.CAPT = CAPT; mk = E4.mk
KEYGOLD = (240, 200, 110)

def K(n): return f"{EPN}_{n}"

# ---------- props ----------
def key_prop(c, x, y, s, rot=0.0, a=1.0):
    """An old iron shackle key with a glint. (x, y) = centre of the bow."""
    c.save(); c.translate(x, y); c.rotate(rot)
    c.new_path(); c.arc(0, 0, .5 * s, 0, TWO); c.new_sub_path(); c.arc(0, 0, .26 * s, 0, TWO)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); fl(c, KEYGOLD, a); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    c.new_path(); c.arc(0, 0, .5 * s, 0, TWO); st(c, (120, 90, 40), max(2, s * .04), a)
    c.rectangle(.45 * s, -.1 * s, 1.7 * s, .2 * s); fl(c, KEYGOLD, a)
    c.rectangle(1.75 * s, .1 * s, .16 * s, .42 * s); fl(c, KEYGOLD, a)
    c.rectangle(2.0 * s, .1 * s, .14 * s, .3 * s); fl(c, KEYGOLD, a)
    c.restore()
    glow(c, x, y, 1.4 * s, (255, 230, 160), .25 * a)

def jetty_view(c, t=0.0, flash=0.0, police=0.0, horizon=1050):
    """Outside: the causeway running off across the water, a jetty in the foreground."""
    causeway_far(c, horizon, 540, flash)
    c.rectangle(0, 1560, W, H - 1560); fl(c, (30, 20, 30))
    for k in range(9): c.rectangle(k * 125, 1560, 6, H - 1560); fl(c, (0, 0, 0), .35)
    c.move_to(0, 1560); c.line_to(W, 1560); st(c, TEAL, 3, .5)
    for px in (90, 990):
        c.rectangle(px - 18, 1380, 36, 180); fp(c, (40, 28, 36)); st(c, TEAL, 2, .4)

def ink_card(c, t):
    """The three payroll pages, the inked-over line circled on each, pulsing."""
    cards = [("PAYROLL — Q3", ["Cllr. M. Vance", "Det. R. Holloway"], [1, 1], -.12, 330, 720),
             ("PAYROLL — Q4", ["Judge T. Okafor", "A. Marsh"], [0, 1], .06, 560, 860),
             ("PAYROLL — Q1", ["D. Calloway", "? ? ?"], [0, 0], -.03, 760, 1000)]
    for hd, rows, gone, rot, x, y in cards: book_card(c, x, y, 440, hd, rows, gone, rot)
    q = .6 + .4 * math.sin(t * 4)
    for (x, y, rot) in ((330, 720, -.12), (560, 860, .06), (760, 1000, -.03)):
        c.save(); c.translate(x, y); c.rotate(rot); c.new_path(); c.save(); c.translate(-440 / 2 + 440 * .425, -440 * 1.3 / 2 + 440 * 1.3 / 12 * 6.0 - 440 * .03); c.scale(2.6, .6)
        c.arc(0, 0, 70, 0, TWO); c.restore(); st(c, PINK, 6, q); c.restore()

# ---------- scenes ----------
def s01(c): interior(c)
def s01d(c, t, T):
    k = max(0, 1 - t / 2.4)
    sh = 5 * k * math.sin(t * 50)
    bump = 1.6
    if t > bump: sh += 22 * max(0, 1 - (t - bump) / .5) * math.sin(t * 70)
    c.save(); c.translate(sh, 0)
    oil_lamp(c, 260, 1420, 120)
    holloway_hat(c, 720, 1380, 200, rim=PINK)
    chain(c, 780, 1500, 640, 1640, sag=40, n=8, s=18)
    c.restore()
    silhouette(c, 300, 1990, 300, "nova", rim=PINK)
def s02(c): vgrad(c, 0, H, (10, 6, 12), (2, 1, 4))
def s02d(c, t, T):
    doors_inside(c, crack=1.0)
    for k2, ty in enumerate((1.6, 2.6)):  # bolts sliding back
        p = 1 - ease((t - ty) / .3); yb = 700 + k2 * 520
        if p > 0:
            c.rectangle(540 - 260 * p, yb - 14, 520 * p, 28); fl(c, (80, 84, 94)); st(c, (200, 204, 214), 2, .6)
def s03(c): vgrad(c, 0, H, (10, 6, 12), (2, 1, 4))
def s03d(c, t, T):
    g = 400 * ease((t - .2) / 1.4)
    c.save(); c.rectangle(540 - g, 300, 2 * g, 1240); c.clip()
    jetty_view(c, t, t)
    father(c, 540, 1560, 230, lift=0)
    if t > 2.0: key_prop(c, 760, 1420, 40, rot=.4, a=ease((t - 2.0) / .4))
    c.restore()
    for side in (-1, 1):  # door leaves swinging open
        x = 540 + side * g
        w = 400 * (1 - .65 * ease((t - .2) / 1.4))
        c.rectangle(x if side > 0 else x - w, 300, w, 1240); fl(c, (45, 12, 15)); st(c, TEAL, 3, .3)
def s04(c): jetty_view(c)
def s04d(c, t, T):
    father(c, 760, 1700, 260)
    silhouette(c, 300, 1990, 360, "dex", rim=TEAL)
def s05(c): vgrad(c, 0, H, (26, 20, 40), (6, 4, 12)); glow(c, 540, 900, 760, (190, 205, 225), .12)
def s05d(c, t, T):
    father(c, 540, 1500, 440)
    chain(c, 160, 1700, 920, 1760, sag=40, n=18, s=30)
def s06(c): interior(c); oil_lamp(c, 260, 1420, 120)
def s06d(c, t, T):
    holloway_hat(c, 680, 1380, 220, rim=PINK)
    chain(c, 740, 1500, 940, 1650, sag=40, n=10, s=20); floor_ring(c, 940, 1660, 40)
def s07(c): vgrad(c, 0, H, (30, 16, 40), (6, 4, 14)); glow(c, 540, 900, 700, TEAL, .12)
def s07d(c, t, T):
    bounty(c, 540, 880 + 30 * (1 - ease(t / .6)), 560, t=t)
def s08(c): pass
def s08d(c, t, T):
    jetty_view(c, t, t)
    bar = .6 + .4 * math.sin(t * 9)
    police_car(c, 380, 1560, 220, bar=bar)
    doyle(c, 800, 1560, 120, rim=BLUE)
    glow(c, 360, 1400, 260, (60, 120, 255), .35 * bar)
def s09(c): vgrad(c, 0, H, (14, 18, 40), (4, 4, 12)); glow(c, 540, 900, 760, BLUE, .14)
def s09d(c, t, T):
    lift = ease((t - 2.8) / .4) * (1 - ease((t - 3.6) / .4))
    doyle(c, 540, 1850, 440, rim=BLUE, cap=False)
    from ep_s26 import police_cap
    police_cap(c, 540, 1850 - 1.55 * 440 - 60 * lift, .95 * 440, BLUE)
    glow(c, 100, 700, 400, (60, 120, 255), .2 * (.5 + .5 * math.sin(t * 9)))
def s10(c): interior(c); oil_lamp(c, 260, 1420, 120)
def s10d(c, t, T):
    p = ease((t - .3) / 1.0)
    holloway_hat(c, 680, 1380, 210, rim=PINK, smile=1.0)
    hx, hy = 940, 1420 - 300 * p
    c.move_to(790, 1220); c.line_to(hx, hy); st(c, PINK, 18); c.move_to(790, 1220); c.line_to(hx, hy); st(c, (16, 10, 28), 12)
    c.new_path(); c.arc(hx, hy, 24, 0, TWO); fp(c, (16, 10, 28)); st(c, PINK, 3)
    chain(c, hx, hy + 20, 960, 1650, sag=10, n=14, s=26)
    floor_ring(c, 960, 1660, 40)
def s11(c): vgrad(c, 0, H, (26, 20, 40), (6, 4, 12)); glow(c, 540, 1000, 700, KEYGOLD, .12)
def s11d(c, t, T):
    p = ease(t / 1.2)
    c.move_to(1080, 1300); c.line_to(1080 - 380 * p, 1180); st(c, (190, 205, 225), 80); c.move_to(1080, 1300); c.line_to(1080 - 380 * p, 1180); st(c, (24, 20, 30), 70)
    c.new_path(); c.arc(1080 - 380 * p - 30, 1180, 60, 0, TWO); fp(c, (24, 20, 30)); st(c, (190, 205, 225), 4)
    key_prop(c, 1080 - 380 * p - 250, 1150, 70, rot=.1)
def s12(c): road(c, 1050)
def s12d(c, t, T):
    car_back(c, 540, 1750, 520)
    on = .5 + .5 * math.sin(t * 9)
    glow(c, 470, 1180, 260, (60, 120, 255), .35 * on); glow(c, 610, 1180, 260, (255, 60, 80), .35 * (1 - on))
    c.rectangle(0, 0, W, H); fl(c, (120, 80, 160), .12)  # memory tint
def s13(c):
    vgrad(c, 0, H, (26, 16, 24), (8, 5, 10)); c.rectangle(0, 1450, W, H - 1450); fl(c, (20, 12, 16))
    c.move_to(0, 1450); c.line_to(W, 1450); st(c, TEAL, 3, .3); glow(c, 200, 1300, 800, AMBER, .22)
def s13d(c, t, T):
    up = ease((t - 1.4) / .8)
    floor_ring(c, 860, 1680, 60)
    drop = ease((t - .6) / .4)
    c.save(); c.translate(0, -260 * up); boot(c, 220, 1640, 260); c.restore()
    # the open shackle, left behind on the floor
    rrect(c, 180, 1610 + 40 * drop, 200, 60, 20); fp(c, (90, 94, 104)); st(c, (210, 214, 224), 3)
    chain(c, 380, 1640, 830, 1665, sag=20 * drop, n=14, s=34)
    if .55 < t < 1.2: glow(c, 280, 1630, 180, (255, 255, 255), .3)
def s14(c): vgrad(c, 0, H, (30, 16, 30), (6, 4, 10)); glow(c, 540, 900, 700, PINK, .1)
def s14d(c, t, T): ink_card(c, t)
def s15(c): pass
def s15d(c, t, T):
    out = t > T - 2.6
    jetty_view(c, t, t if not out else 0.0)
    p = ease((t - 1.0) / (T - 3.0))
    bar = 0.0 if out else .6 + .4 * math.sin(t * 9)
    s = 200 - 150 * p
    police_car(c, 540 - 40 * p, 1560 - 480 * p, s, bar=bar)
    if not out: glow(c, 540 - 40 * p, 1560 - 480 * p - .7 * s, 2.0 * s, (60, 120, 255), .35 * bar)
    if out: c.rectangle(0, 0, W, H); fl(c, (0, 0, 0), .25 * ease((t - (T - 2.6)) / .6))
    silhouette(c, 300, 1990, 300, "nova", rim=PINK); silhouette(c, 780, 1995, 280, "dex", rim=TEAL)

def sc(n, bg, d, cy, z, rain): return lambda: mk(bg, d, key=n, cy=cy, z=z, rain=rain)
C = 540
S = {
 K("00"): lambda: mk(lambda c: title_card(c, "PORT SOLACE", "SEASON 3 · EPISODE 8", "THE CAUSEWAY"), None, z=(1.0, 1.03, 540, 700), rain=0.3),
 K("01"): sc("01", s01, s01d, 380, (1, 1.03, C, 1300), 0),
 K("02"): sc("02", s02, s02d, 1700, (1, 1.03, C, 900), 0),
 K("03"): sc("03", s03, s03d, 1700, (1, 1.02, C, 960), .25),
 K("04"): sc("04", s04, s04d, 380, (1, 1.04, C, 1300), .3),
 K("05"): sc("05", s05, s05d, 380, (1, 1.04, C, 1200), .3),
 K("06"): sc("06", s06, s06d, 380, (1, 1.04, C, 1300), 0),
 K("07"): sc("07", s07, s07d, 1640, (1, 1.03, C, 900), 0),
 K("08"): sc("08", s08, s08d, 380, (1, 1.03, C, 1300), .35),
 K("09"): sc("09", s09, s09d, 380, (1, 1.04, C, 1200), .3),
 K("10"): sc("10", s10, s10d, 380, (1, 1.04, C, 1300), 0),
 K("11"): sc("11", s11, s11d, 1600, (1, 1.04, C, 1100), 0),
 K("12"): sc("12", s12, s12d, 380, (1, 1.03, C, 1300), .4),
 K("13"): sc("13", s13, s13d, 380, (1, 1.04, C, 1500), 0),
 K("14"): sc("14", s14, s14d, 1600, (1, 1.03, C, 900), 0),
 K("15"): sc("15", s15, s15d, 380, (1, 1.03, C, 1200), .35),
 K("99"): lambda: mk(lambda c: end_card_synth(c, 9, "WHO PAYS"), None, z=(1.0, 1.02, 540, 960), rain=0.3),
}
Z = {K(n): .05 for n in ("01", "02", "06", "07", "10", "11", "13", "14")}
SOUND = {"rain_default": 0.35, "waves_default": 0.0, "drone": 0.75, "rain": Z,
         "waves": {K("01"): .3, K("03"): .4, K("04"): .4, K("08"): .4, K("15"): .4},
         "hits": [(K("00"), 0.2, 40, 0.5, 2, "thud"),
                  (K("01"), 1.6, 35, 0.9, 2, "thud"),
                  (K("02"), 1.6, 60, 0.5, 4, "thud"), (K("02"), 2.6, 60, 0.5, 4, "thud"),
                  (K("03"), 0.2, 0, 0.3, 0, "whoosh"), (K("05"), 0.5, 35, 0.6, 2, "thud"),
                  (K("07"), 0.2, 40, 0.6, 2.5, "thud"), (K("08"), 0.3, 0, 0.3, 0, "whoosh"),
                  (K("10"), 0.4, 0, 0.3, 0, "whoosh"), (K("11"), 0.6, 40, 0.5, 3, "thud"),
                  (K("13"), 0.6, 50, 0.8, 3, "thud"), (K("14"), 0.3, 35, 0.8, 1.5, "thud"),
                  (K("15"), DUR[K("15")] - 2.6, 30, 0.9, 1.5, "thud"), (K("99"), 0.1, 40, 0.5, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview": preview(S, DUR, ids=sys.argv[2:] and [K(n) for n in sys.argv[2:]], name=f"sheet_{EPN}", at=(0.3, 0.85))
    else: print(sum(DUR.values())); render_episode(EPN, S, DUR, "Port Solace S3 Ep8 - The Causeway.mp4", SOUND)
