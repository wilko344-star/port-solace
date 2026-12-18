import sys, json; sys.path.insert(0, "/home/claude/ep")
import kit
from kit import *
from ep_r2 import harbour_day
from ep_r3 import DEREK, street
from ep_r4 import MAG
from ep_r5 import ferret_sit
from ep_r6 import ron, STEVE
from ep_r8 import stan
import caps as CAP

EPN = "r15"
VO = json.load(open(f"{EP}/vo_{EPN}_durations.json"))
PAD = {"20": 1.8, "02": 0.6, "03": 0.6, "04": 0.6, "05": 0.6, "08": 0.6, "10": 0.7, "12": 0.6, "14": 0.6, "15": 0.8, "16": 0.9, "17": 0.9, "18": 0.7, "19": 0.9}
DUR = {f"{EPN}_{k:02d}": VO[f"{EPN}_{k:02d}"] + PAD.get(f"{k:02d}", 0.35) for k in range(1, 21)}
RED = {"illegal", "tortoise", "gerald", "house", "thursday", "forever", "grudge", "forty", "sleeping", "handbag", "seat", "week", "grandad", "year", "slippers", "slowly", "slowest", "hours", "sandwiches", "enormous", "breath", "lettuce", "hundred", "late", "work"}
CAPS = CAP.build(EPN, "scripts_r15.json", RED)
def at(k, word, n=0):
    """when the nth use of a word is spoken in line k"""
    return [w[1] for w in CAPS[f"r15_{k}"] if w[0] == word.upper()][n]

TAU = 2 * math.pi
SKIN = (128, 142, 92)
SHELL = (86, 124, 76)
BUSRED = (196, 52, 44)
CREAM = (240, 228, 196)
LETT = (120, 196, 80)

def ell(c, x, y, rx, ry):
    c.new_path(); c.save(); c.translate(x, y); c.scale(max(rx, .01), max(ry, .01)); c.arc(0, 0, 1, 0, TAU); c.restore()

def star(c, x, y, r, a=1.0):
    c.save(); c.translate(x, y); c.new_path()
    for j in range(8): (c.move_to if j == 0 else c.line_to)((r if j % 2 == 0 else r * .28) * math.sin(j * math.pi / 4), -(r if j % 2 == 0 else r * .28) * math.cos(j * math.pi / 4))
    c.close_path(); c.set_source_rgba(1, 1, .86, a); c.fill(); c.restore()

def plate_sign(c, text, x, y, size=70, bg=(34, 34, 40), fg=(238, 206, 120)):
    c.new_path(); c.select_font_face("Anton"); c.set_font_size(size); e = c.text_extents(text)
    rrect(c, x - e[2] / 2 - 34, y - size * 1.12, e[2] + 68, size * 1.5, 14); c.set_source_rgb(*col(bg)); c.fill_preserve(); c.set_source_rgb(*col(fg)); c.set_line_width(5); c.stroke(); text_center(c, text, x, y, size, fg)

# ---------------- Gerald, the number 15 bus (a tortoise the size of a house) ----------------
def gerald(c, x, base, s, t=0.0, facing=1, eyes="narrow", mouth="line", walk=None, head=0.0, look=(0, 0), light=1.0, pax=True, sign="15  HARBOUR", munch=False):
    f = facing; yb = base - .16 * s
    def leg(lx, ph, dark):
        lift = .035 * s * max(0, math.sin(walk + ph)) if walk is not None else 0
        c.rectangle(lx - .065 * s, yb - .06 * s, .13 * s, .2 * s - lift); shaded(c, SKIN, lx - .065 * s, lx + .065 * s, light * (.72 if dark else 1.0))
        ell(c, lx, base - .01 * s - lift, .085 * s, .035 * s); shaded(c, SKIN, lx - .085 * s, lx + .085 * s, light * (.6 if dark else .9))
        c.set_source_rgba(.1, .1, .05, .5); c.set_line_width(.008 * s)
        for k in (-1, 0, 1): c.move_to(lx + k * .035 * s, base - .03 * s - lift); c.line_to(lx + k * .035 * s, base - .005 * s - lift)
        c.stroke()
    leg(x - f * .22 * s, 0, True); leg(x + f * .3 * s, math.pi, True)
    # tail
    c.move_to(x - f * .46 * s, yb - .06 * s); c.line_to(x - f * .6 * s, yb - .01 * s); c.line_to(x - f * .46 * s, yb + .02 * s); c.close_path(); shaded(c, SKIN, x - .6 * s, x + .6 * s, light * .8)
    # neck + head
    hx = x + f * (.64 + .08 * head) * s; hy = yb - (.17 + .03 * head) * s
    c.move_to(x + f * .4 * s, yb - .2 * s); c.curve_to(x + f * .55 * s, yb - .2 * s, hx - f * .1 * s, hy - .07 * s, hx, hy - .07 * s); c.line_to(hx, hy + .07 * s); c.curve_to(hx - f * .1 * s, hy + .07 * s, x + f * .5 * s, yb, x + f * .4 * s, yb); c.close_path(); shaded(c, SKIN, x, hx, light * .92)
    c.set_source_rgba(.2, .24, .1, .45); c.set_line_width(.007 * s)
    for k in range(4):
        q = .2 + .18 * k; px = x + f * (.45 + q * (.64 + .08 * head - .45)) * s; c.new_path(); c.arc(px, hy + .06 * s * (1 - q), .07 * s, -.6, .6) if f > 0 else c.arc(px, hy + .06 * s * (1 - q), .07 * s, math.pi - .6, math.pi + .6); c.stroke()
    ell(c, hx + f * .04 * s, hy, .14 * s, .1 * s); shaded(c, SKIN, hx - .1 * s, hx + .18 * s, light)
    ex, ey, er = hx + f * .07 * s, hy - .03 * s, .04 * s
    if eyes == "happy":
        c.new_path(); c.arc(ex, ey + .012 * s, .03 * s, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(.08, .08, .04); c.set_line_width(.01 * s); c.stroke()
    elif eyes == "closed":
        c.new_path(); c.arc(ex, ey - .005 * s, .03 * s, .1 * math.pi, .9 * math.pi); c.set_source_rgb(.08, .08, .04); c.set_line_width(.01 * s); c.stroke()
    else:
        ell(c, ex, ey, er, er); c.set_source_rgb(*col((250, 246, 226), light)); c.fill()
        q = er * (.42 if eyes == "wide" else .55); ell(c, ex + (look[0] * f + .2 * f) * er * .4, ey + look[1] * er * .4, q, q); c.set_source_rgb(.05, .04, .03); c.fill()
        ell(c, ex + (look[0] * f + .2 * f) * er * .4 + q * .3, ey + look[1] * er * .4 - q * .3, q * .3, q * .3); c.set_source_rgb(1, 1, 1); c.fill()
        if eyes == "narrow":   # heavy, grudging eyelid
            c.new_path(); c.arc(ex, ey, er * 1.06, math.pi * 1.0, math.pi * 2.0); c.line_to(ex + er * 1.06, ey - er * .05); c.line_to(ex - er * 1.06, ey + er * .12) if f > 0 else c.line_to(ex - er * 1.06, ey - er * .05); c.close_path(); c.set_source_rgb(*col((104, 118, 74), light)); c.fill()
            c.move_to(ex - er * 1.1, ey + (er * .14 if f > 0 else -er * .1)); c.line_to(ex + er * 1.1, ey + (-er * .1 if f > 0 else er * .14)); c.set_source_rgb(.1, .1, .05); c.set_line_width(.008 * s); c.stroke()
    c.new_path(); c.set_source_rgb(.1, .1, .05); c.set_line_width(.009 * s)
    mx0, mx1, my = hx - f * .02 * s, hx + f * .17 * s, hy + .045 * s
    if mouth == "smile": c.move_to(mx0, my - .01 * s); c.curve_to(mx0 + f * .06 * s, my + .03 * s, mx1 - f * .04 * s, my + .02 * s, mx1, my - .02 * s); c.stroke()
    elif mouth == "o": ell(c, mx1 - f * .03 * s, my, .025 * s, .02 * s); c.fill()
    else: c.move_to(mx0, my); c.line_to(mx1, my - .005 * s); c.stroke()
    ell(c, hx + f * .16 * s, hy - .03 * s, .006 * s, .006 * s); c.fill()
    if munch:
        lettuce(c, mx1 - f * .01 * s, my + .01 * s, .06 * s, t)
    # front legs over the neck base
    leg(x - f * .3 * s, math.pi, False); leg(x + f * .2 * s, 0, False)
    # the shell: dome, cream window band, red skirt
    def dome():
        c.new_path(); c.move_to(x - .5 * s, yb); c.curve_to(x - .5 * s, yb - .62 * s, x + .5 * s, yb - .62 * s, x + .5 * s, yb); c.close_path()
    dome(); shaded(c, SHELL, x - .5 * s, x + .5 * s, light)
    c.save(); dome(); c.clip(); c.new_path()
    c.set_source_rgba(*col((48, 76, 44), light), .7); c.set_line_width(.012 * s)
    for k in range(-3, 4):   # scutes on the roof
        cx_ = x + k * .15 * s; cy_ = yb - .43 * s + abs(k) * .025 * s; r = .07 * s
        c.new_path()
        for j in range(7): a = j * TAU / 6 + math.pi / 6; (c.move_to if j == 0 else c.line_to)(cx_ + r * math.cos(a), cy_ + r * math.sin(a))
        c.stroke()
    c.rectangle(x - .5 * s, yb - .3 * s, s, .17 * s); shaded(c, CREAM, x - .5 * s, x + .5 * s, light)
    for k in range(6):
        wx = x - .37 * s + k * .128 * s
        rrect(c, wx, yb - .275 * s, .1 * s, .12 * s, .02 * s); c.set_source_rgb(*col((70, 92, 110), light)); c.fill()
        c.set_source_rgba(1, 1, 1, .25); c.move_to(wx + .015 * s, yb - .2 * s); c.line_to(wx + .045 * s, yb - .265 * s); c.set_line_width(.01 * s); c.stroke()
        if pax and k in (1, 3, 4):   # passengers' heads
            ell(c, wx + .05 * s, yb - .19 * s, .026 * s, .03 * s); c.set_source_rgb(*col((214, 172, 132), light)); c.fill()
            c.rectangle(wx + .02 * s, yb - .175 * s, .06 * s, .02 * s); c.set_source_rgb(*col([(150, 70, 60), (60, 112, 128), (122, 66, 142)][k % 3], light)); c.fill()
    c.rectangle(x - .5 * s, yb - .13 * s, s, .13 * s); shaded(c, BUSRED, x - .5 * s, x + .5 * s, light)
    c.rectangle(x - .5 * s, yb - .14 * s, s, .015 * s); c.set_source_rgb(*col((236, 196, 70), light)); c.fill()
    c.restore()
    dome(); c.set_source_rgba(.1, .12, .08, .6); c.set_line_width(.01 * s); c.stroke()
    # number board on the roof
    if sign:
        bx, by = x + f * .06 * s, yb - .5 * s
        c.rectangle(bx - .02 * s, by + .02 * s, .04 * s, .06 * s); c.set_source_rgb(.15, .15, .15); c.fill()
        rrect(c, bx - .2 * s, by - .07 * s, .4 * s, .1 * s, .015 * s); c.set_source_rgb(.08, .08, .08); c.fill()
        text_center(c, sign, bx, by + .005 * s, .065 * s, (250, 190, 60))
    return hx, hy

def gerald_face(c, x, y, s, eyes="narrow", look=(0, 0), mouth="line", tear=0.0, light=1.0, t=0.0):
    """front-on close-up. s = head width"""
    c.move_to(x - .34 * s, y + .2 * s); c.line_to(x + .34 * s, y + .2 * s); c.line_to(x + .5 * s, y + 1.6 * s); c.line_to(x - .5 * s, y + 1.6 * s); c.close_path(); shaded(c, SKIN, x - .5 * s, x + .5 * s, light * .85)
    c.set_source_rgba(.2, .24, .1, .4); c.set_line_width(.012 * s)
    for k in range(5): c.new_path(); c.arc(x, y + .1 * s + k * .17 * s, .42 * s, .25 * math.pi, .75 * math.pi); c.stroke()
    ell(c, x, y, .5 * s, .36 * s); shaded(c, SKIN, x - .5 * s, x + .5 * s, light)
    for sg in (-1, 1):
        ex, ey, er = x + sg * .24 * s, y - .08 * s, .11 * s
        ell(c, ex, ey, er * 1.25, er * 1.2); c.set_source_rgb(*col((104, 118, 74), light)); c.fill()
        if eyes == "happy":
            c.new_path(); c.arc(ex, ey + .03 * s, .07 * s, math.pi * 1.1, math.pi * 1.9); c.set_source_rgb(.08, .08, .04); c.set_line_width(.02 * s); c.stroke(); continue
        ell(c, ex, ey, er, er); c.set_source_rgb(*col((250, 246, 226), light)); c.fill()
        q = er * (.4 if eyes == "wide" else .55); px, py = ex + look[0] * er * .45, ey + look[1] * er * .45
        ell(c, px, py, q, q); c.set_source_rgb(.05, .04, .03); c.fill()
        ell(c, px + q * .3, py - q * .35, q * .32, q * .32); c.set_source_rgb(1, 1, 1); c.fill()
        if eyes == "wide": ell(c, px - q * .35, py + q * .3, q * .15, q * .15); c.fill()
        if eyes == "narrow":
            c.new_path(); c.arc(ex, ey, er * 1.05, math.pi, TAU); c.line_to(ex + er * 1.05, ey + sg * er * .15); c.line_to(ex - er * 1.05, ey - sg * er * .15); c.close_path(); c.set_source_rgb(*col((104, 118, 74), light)); c.fill()
            c.move_to(ex - er * 1.15, ey - sg * er * .2); c.line_to(ex + er * 1.15, ey + sg * er * .2); c.set_source_rgb(.1, .1, .05); c.set_line_width(.014 * s); c.stroke()
        if tear > 0:
            ty = ey + er + tear * .3 * s; ell(c, ex - sg * .02 * s, ty, .03 * s, .04 * s); c.set_source_rgba(.6, .85, 1, .9); c.fill()
    c.set_source_rgb(.1, .1, .05)
    for sg in (-1, 1): ell(c, x + sg * .05 * s, y + .1 * s, .015 * s, .012 * s); c.fill()
    c.new_path(); c.set_line_width(.016 * s)
    if mouth == "smile": c.arc(x, y + .06 * s, .26 * s, .2 * math.pi, .8 * math.pi); c.stroke()
    elif mouth == "o": ell(c, x, y + .24 * s, .07 * s, .06 * s); c.fill()
    elif mouth == "munch":
        ell(c, x, y + .24 * s, .16 * s, .06 + .04 * abs(math.sin(t * 9)) * s); c.fill(); lettuce(c, x, y + .24 * s, .12 * s, t)
    else: c.move_to(x - .26 * s, y + .22 * s); c.curve_to(x - .1 * s, y + .25 * s, x + .1 * s, y + .25 * s, x + .26 * s, y + .22 * s); c.stroke()

def lettuce(c, x, y, r, t=0.0, glow=0.0):
    if glow > 0:
        g = cairo.RadialGradient(x, y, r * .3, x, y, r * 3.2); g.add_color_stop_rgba(0, 1, 1, .7, .7 * glow); g.add_color_stop_rgba(1, 1, 1, .7, 0); c.set_source(g); c.rectangle(x - r * 3.2, y - r * 3.2, r * 6.4, r * 6.4); c.fill()
    for k in range(9):
        a = k * TAU / 9 + .2 * math.sin(t * 2 + k); ell(c, x + .55 * r * math.cos(a), y + .5 * r * math.sin(a), .6 * r, .55 * r); shaded(c, (92, 160, 60), x - r, x + r)
    ell(c, x, y, .7 * r, .65 * r); shaded(c, LETT, x - .7 * r, x + .7 * r)
    c.set_source_rgba(.9, 1, .8, .7); c.set_line_width(max(1.5, .05 * r))
    for k in range(5): c.new_path(); c.arc(x, y + .1 * r, (.2 + .1 * k) * r, 1.1 * math.pi, 1.9 * math.pi); c.stroke()

def bus_stop(c, x, base, s=1.0, sign=True):
    c.rectangle(x - 9 * s, base - 820 * s, 18 * s, 820 * s); shaded(c, (60, 62, 68), x - 9 * s, x + 9 * s)
    c.new_path(); c.arc(x, base - 820 * s, 90 * s, 0, TAU); c.set_source_rgb(*col(BUSRED)); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(10 * s); c.stroke()
    if sign:
        text_center(c, "BUS", x, base - 830 * s, 52 * s, (255, 255, 255)); text_center(c, "STOP", x, base - 778 * s, 40 * s, (255, 255, 255))
    rrect(c, x + 14 * s, base - 640 * s, 120 * s, 170 * s, 6 * s); c.set_source_rgb(*col((236, 232, 214))); c.fill()
    for k in range(5): c.rectangle(x + 26 * s, base - 620 * s + k * 30 * s, 96 * s, 10 * s); c.set_source_rgb(.45, .45, .48); c.fill()

def clock(c, x, y, r, hh, mm, rim=(40, 40, 44)):
    c.new_path(); c.arc(x, y, r, 0, TAU); c.set_source_rgb(*col((248, 244, 232))); c.fill_preserve(); c.set_source_rgb(*col(rim)); c.set_line_width(r * .12); c.stroke()
    for k in range(12):
        a = k * TAU / 12; c.move_to(x + .78 * r * math.sin(a), y - .78 * r * math.cos(a)); c.line_to(x + .9 * r * math.sin(a), y - .9 * r * math.cos(a))
    c.set_line_width(r * .05); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    a = (hh % 12 + mm / 60) * TAU / 12; c.move_to(x, y); c.line_to(x + .5 * r * math.sin(a), y - .5 * r * math.cos(a)); c.set_line_width(r * .09); c.stroke()
    a = mm * TAU / 60; c.move_to(x, y); c.line_to(x + .75 * r * math.sin(a), y - .75 * r * math.cos(a)); c.set_line_width(r * .06); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)

def road(c, y=1500):
    c.rectangle(0, y, W, H - y); shaded(c, (88, 88, 92), 0, W, .9, edge=False)
    c.rectangle(0, y, W, 26); c.set_source_rgb(*col((150, 150, 150))); c.fill()
    for k in range(6): c.rectangle(k * 220 + 30, 1880, 120, 14); c.set_source_rgb(*col((230, 220, 160))); c.fill()

def town_bg(c): street(c); road(c)

def speed_lines(c, x, y, n=5, l=160, a=.6):
    c.set_source_rgba(1, 1, 1, a); c.set_line_width(6)
    for k in range(n): c.move_to(x, y + k * 50); c.line_to(x - l * (.6 + .4 * (k % 2)), y + k * 50)
    c.stroke()

def bride(c, x, foot, h, t):
    figure(c, x, foot, h, coat=(248, 246, 240), pants=(248, 246, 240), hood=False, hair=(120, 80, 40), bun=True, eyes="narrow", mouth="tight", brows="angry", armL=10, armR=10)
    u = h / 2.85; ht = foot - 2.85 * u
    c.move_to(x - .3 * u, ht + .05 * u); c.line_to(x + .3 * u, ht + .05 * u); c.line_to(x + .6 * u, foot - 1.2 * u); c.line_to(x - .6 * u, foot - 1.2 * u); c.close_path(); c.set_source_rgba(1, 1, 1, .45); c.fill()
    for k in range(5): ell(c, x - .2 * u + k * .1 * u, foot - 1.1 * u, .06 * u, .06 * u); c.set_source_rgb(*col([(230, 90, 120), (250, 210, 80)][k % 2])); c.fill()

def sleeping_bag(c, x, foot, h, t, asleep):
    u = h / 2.85
    figure(c, x, foot, h, **DEREK, eyes="closed" if asleep else "open", mouth="line" if asleep else "smile", armL=0, armR=0)
    rrect(c, x - .62 * u, foot - 2.0 * u, 1.24 * u, 2.0 * u, .4 * u); shaded(c, (52, 130, 120), x - .62 * u, x + .62 * u)
    c.set_source_rgba(0, 0, 0, .25); c.set_line_width(.03 * u)
    for k in range(4): c.move_to(x - .6 * u, foot - (.4 + .4 * k) * u); c.line_to(x + .6 * u, foot - (.4 + .4 * k) * u)
    c.stroke()
    c.move_to(x + .3 * u, foot - 1.95 * u); c.line_to(x + .3 * u, foot - .3 * u); c.set_source_rgb(*col((220, 210, 120))); c.set_line_width(.04 * u); c.stroke()

def handbag(c, x, y, s, label=None):
    c.new_path(); c.arc(x, y - .45 * s, .32 * s, math.pi, TAU); c.set_source_rgb(*col((60, 30, 50))); c.set_line_width(.08 * s); c.stroke()
    rrect(c, x - .55 * s, y - .5 * s, 1.1 * s, .7 * s, .14 * s); shaded(c, (150, 60, 110), x - .55 * s, x + .55 * s)
    c.rectangle(x - .1 * s, y - .38 * s, .2 * s, .12 * s); c.set_source_rgb(*col((236, 196, 70))); c.fill()
    if label:
        rrect(c, x + .3 * s, y - .02 * s, .9 * s, .32 * s, .05 * s); c.set_source_rgb(1, 1, 1); c.fill(); text_center(c, label, x + .75 * s, y + .22 * s, .22 * s, (196, 38, 34))

def zzz(c, x, y, t, size=80):
    for k in range(3):
        ph = (t * .6 + k / 3) % 1; text_center(c, "Z", x + 50 * ph + 20 * k, y - 160 * ph, size * (.6 + .6 * ph), (250, 250, 250), alpha=1 - ph)

def crowd(c, t, y=1980, h=620, puff=0.0, eyes="open", mouth="smile", items=True):
    P = [(60, (150, 70, 60), (120, 70, 40)), (250, (60, 112, 128), (190, 150, 80)), (830, (90, 60, 110), (60, 40, 30)), (1020, (150, 120, 60), (40, 36, 34))]
    for k, (x, cl, hr) in enumerate(P):
        figure(c, x, y + 10 * math.sin(t * 2 + k), h, coat=cl, hood=False, hair=hr, eyes=eyes, mouth=mouth, armL=10, armR=40 if items else 10)
        if puff:
            u = h / 2.85; fy = y - 2.85 * u + .47 * u
            for sg in (-1, 1): ell(c, x + sg * .25 * u, fy, .13 * u * puff, .12 * u * puff); shaded(c, (230, 110, 96), x + sg * .25 * u - .13 * u, x + sg * .25 * u + .13 * u, 1.05)
        if items:
            u = h / 2.85; hx = x + .9 * u; hy = y - 2.3 * u
            if k % 2 == 0:   # sandwich
                c.move_to(hx - 50, hy + 20); c.line_to(hx + 50, hy + 20); c.line_to(hx, hy - 50); c.close_path(); shaded(c, (236, 210, 150), hx - 50, hx + 50)
                c.move_to(hx - 44, hy + 10); c.line_to(hx + 44, hy + 10); c.set_source_rgb(*col(LETT)); c.set_line_width(8); c.stroke()
            else:   # ice cream
                c.move_to(hx - 26, hy - 10); c.line_to(hx + 26, hy - 10); c.line_to(hx, hy + 60); c.close_path(); shaded(c, (210, 160, 90), hx - 26, hx + 26)
                ell(c, hx, hy - 22, 32, 28); shaded(c, (250, 200, 210), hx - 32, hx + 32)

def ice_van(c, x, y, s):
    rrect(c, x, y - .7 * s, 1.3 * s, .7 * s, .08 * s); shaded(c, (250, 236, 240), x, x + 1.3 * s)
    c.rectangle(x, y - .2 * s, 1.3 * s, .08 * s); c.set_source_rgb(*col((236, 120, 160))); c.fill()
    c.rectangle(x + .25 * s, y - .58 * s, .6 * s, .26 * s); c.set_source_rgb(*col((70, 92, 110))); c.fill()
    text_center(c, "ICES", x + .55 * s, y - .76 * s, .2 * s, (236, 90, 140))
    for wx in (x + .28 * s, x + 1.05 * s): ell(c, wx, y, .12 * s, .12 * s); c.set_source_rgb(.12, .12, .14); c.fill()
    ell(c, x + .55 * s, y - .98 * s, .1 * s, .09 * s); shaded(c, (250, 200, 210), x + .45 * s, x + .65 * s)
    c.move_to(x + .47 * s, y - .93 * s); c.line_to(x + .63 * s, y - .93 * s); c.line_to(x + .55 * s, y - .78 * s); c.close_path(); shaded(c, (210, 160, 90), x + .47 * s, x + .63 * s)

def home(c):
    vgrad(c, 0, 1400, (214, 196, 170), (196, 176, 150))
    for k in range(10): c.rectangle(k * 120, 0, 60, 1400); c.set_source_rgba(1, 1, 1, .08); c.fill()
    c.rectangle(0, 1400, W, 520); shaded(c, (120, 84, 58), 0, W, .85, edge=False)

def slipper(c, x, y, s, side, wrong=True):
    c.save(); c.translate(x, y); c.scale(-1 if (side == "L") == wrong else 1, 1)
    ell(c, 0, 0, .55 * s, .22 * s); shaded(c, (110, 70, 140), -.55 * s, .55 * s)
    ell(c, .18 * s, -.04 * s, .3 * s, .17 * s); shaded(c, (140, 96, 170), -.12 * s, .48 * s)
    ell(c, .35 * s, -.14 * s, .13 * s, .1 * s); c.set_source_rgb(1, 1, 1); c.fill()
    c.restore(); text_center(c, side, x, y + .06 * s, .26 * s, (255, 240, 120))

# ---------------- scenes ----------------
def s01_bg(c):
    town_bg(c)
    board(c, 90, 300, 900, 800, [("PORT SOLACE - RULE #15", 90, 54, (120, 34, 30)), ("BEING LATE", 265, 150, (25, 25, 28)), ("FOR THE BUS", 420, 120, (25, 25, 28)), ("IS ILLEGAL", 590, 140, (196, 38, 34)), ("(EVEN BY A SECOND)", 710, 58, (90, 80, 70))], post=False, light=1.0)
    c.set_source_rgb(.2, .15, .1); c.set_line_width(8)
    for x in (200, 880): c.move_to(x, 300); c.line_to(x, 0)
    c.stroke()
def s01_dyn(c, t, T, st):
    bus_stop(c, 900, 1880, .9)
    figure(c, 260, 1900, 560, coat=(60, 112, 128), hood=True, eyes="open" if (t % 2.2) > .12 else "closed", mouth="line", armR=30)
    clock(c, 620, 1640, 110, 7, 59 + min(1, t / T))

def s02_dyn(c, t, T, st):
    tor = at("02", "TORTOISE"); hs = at("02", "HOUSE")
    p = ease(min(1, t / (tor + .3)))
    x = 1500 - 1000 * p
    if t > hs - .3:   # a house for scale
        q = ease((t - hs + .3) / .4); c.save(); c.translate(150, 1520); c.scale(q, q)
        c.rectangle(-120, -300, 240, 300); shaded(c, (196, 170, 140), -120, 120); c.move_to(-140, -300); c.line_to(0, -420); c.line_to(140, -300); c.close_path(); shaded(c, (90, 60, 54), -140, 140)
        c.rectangle(-40, -120, 80, 120); c.set_source_rgb(*col((70, 44, 30))); c.fill(); c.rectangle(-95, -250, 60, 60); c.rectangle(35, -250, 60, 60); c.set_source_rgb(*col((250, 220, 150))); c.fill(); c.restore()
    gerald(c, x, 1860, 760, t, eyes="narrow" if t < at("02", "HIS") else "open", walk=t * 1.2 if p < 1 else None, look=(.3, 0))
    if t > at("02", "HIS") - .1: plate_sign(c, "GERALD - THE NUMBER 15", 540, 300, 76)

def s03_dyn(c, t, T, st):
    th = at("03", "HARBOUR") - .2
    bus_stop(c, 160, 1880, .9)
    clock(c, 540, 420, 190, 8, 0)
    plate_sign(c, "LEAVES 8:00 EXACTLY", 540, 760, 74)
    gerald(c, 660 + 6 * t, 1880, 700, t, eyes="narrow", walk=t * .8)
    if t > th:
        q = ease((t - th) / .3); c.save(); c.translate(540, 1000); c.scale(q, q); c.translate(-540, -1000); plate_sign(c, "ARRIVES: NEXT THURSDAY", 540, 1020, 70, bg=(246, 236, 210), fg=(196, 38, 34)); c.restore()

def polaroid(c, x, y, s, ang, t):
    c.save(); c.translate(x, y); c.rotate(ang)
    c.rectangle(-.5 * s, -.6 * s, s, 1.2 * s); c.set_source_rgb(.98, .97, .94); c.fill()
    c.rectangle(-.42 * s, -.52 * s, .84 * s, .84 * s); c.set_source_rgb(*col((120, 136, 150))); c.fill()
    figure(c, 0, .5 * s, 1.1 * s, coat=(150, 120, 60), hood=False, hair=(40, 36, 34), eyes="wide", mouth="o", armL=40, armR=40)
    c.rectangle(-.5 * s, .32 * s, s, .28 * s); c.set_source_rgb(.98, .97, .94); c.fill()
    text_center(c, "LATE. 1 SEC.", 0, .52 * s, .13 * s, (40, 40, 44)); c.restore()
def s04_dyn(c, t, T, st):
    fa = at("04", "FACE") - .2; fo = at("04", "FOREVER") - .15
    gerald_face(c, 540, 1200, 820, eyes="narrow", look=(0, .2) if t < fa else (.6, .3), mouth="line")
    if t < fa:
        x = 1150 - 520 * ease(t / fa); figure(c, x, 1900, 520, coat=(150, 120, 60), hood=False, hair=(40, 36, 34), eyes="wide", mouth="o", step=math.sin(t * 14), armL=50, armR=50); speed_lines(c, x + 280, 1500, 4, 180)
    if t > fa:
        q = ease((t - fa) / .3); polaroid(c, 830, 470 - 300 * (1 - q), 300, .12, t)
    if t > fo:
        q = ease((t - fo) / .2); c.save(); c.translate(560, 430); c.rotate(-.2); c.scale(2 - q, 2 - q)
        c.select_font_face("Anton"); c.set_font_size(140); e = c.text_extents("FOREVER"); rrect(c, -e[2] / 2 - 30, -130, e[2] + 60, 170, 14); c.set_source_rgba(.77, .15, .13, q); c.set_line_width(14); c.stroke(); text_center(c, "FOREVER", 0, 0, 140, (196, 38, 34), alpha=q); c.restore()

def s05_bg(c):
    vgrad(c, 0, 1400, (120, 44, 50), (84, 30, 38)); c.rectangle(0, 1400, W, 520); shaded(c, (90, 60, 40), 0, W, .9, edge=False)
def s05_dyn(c, t, T, st):
    gerald_face(c, 790, 820, 560, eyes="narrow", look=(-.8, .3), mouth="line")
    ferret_sit(c, 270, 1880, 560, blink=(t % 1.9) < .12, chain_=True)
    sx = 18 * math.sin(t * 40) if t > at("05", "SINCE") else 0
    if t > at("05", "GRUDGE") - .2: plate_sign(c, "GRUDGE HELD SINCE: 1640", 540 + sx * .2, 300, 74)
    for k in range(3):   # angry steam from Gerald
        ph = (t * 1.2 + k / 3) % 1; ell(c, 790 + (k - 1) * 220, 560 - 180 * ph, 26 + 40 * ph, 26 + 40 * ph); c.set_source_rgba(1, 1, 1, .5 * (1 - ph)); c.fill()

def s06_bg(c):
    sky(c, 1500, (22, 30, 52), (66, 76, 104)); town(c, -20, W + 20, 1500, sc=.8, dim=.6, windows=.4); road(c)
    r = np.random.default_rng(3)
    for k in range(40): ell(c, r.uniform(0, W), r.uniform(0, 500), 3, 3); c.set_source_rgba(1, 1, .9, r.uniform(.4, 1)); c.fill()
    ell(c, 860, 200, 70, 70); c.set_source_rgb(*col((248, 240, 208))); c.fill()
def s06_dyn(c, t, T, st):
    sl = at("06", "SLEEPS") - .2
    bus_stop(c, 860, 1880, .95)
    sleeping_bag(c, 470, 1880, 1080, t, t > sl)
    if t > sl: zzz(c, 640, 1060, t, 100)
    if t > at("06", "BAG") - .2: plate_sign(c, "IN THE QUEUE SINCE MARCH", 540, 300, 70)

def s07_dyn(c, t, T, st):
    hb = at("07", "HANDBAG"); se = at("07", "SEAT")
    gerald(c, 830, 1880, 560, t, eyes="narrow", look=(-1, 0), pax=False, walk=t * .6)
    figure(c, 230, 1880, 820, **MAG, eyes="happy", mouth="smile", glasses=True, armR=60 if t < hb else 120)
    p = ease((t - hb) / 1.4) if t > hb else 0
    bx, by = 370 + (720 - 370) * p, 1430 - (1430 - 1430) * p - 300 * math.sin(math.pi * p)
    if p >= 1: bx, by = 760, 1395 - 560 * .5 + 30
    handbag(c, bx, by, 110, "RESERVED" if t > se - .1 else None)
    if p > 0 and p < 1: speed_lines(c, bx - 60, by - 60, 3, 120, .5)

def s08_dyn(c, t, T, st):
    ne = at("08", "NEARLY") - .2; tp = at("08", "TOP") - .1
    gerald(c, 830, 1880, 560, t, eyes="narrow", look=(-1, 0), walk=t * .7)
    for k, (x, who) in enumerate(((150, "ron"), (360, "steve"))):
        jump = 120 * abs(math.sin(t * 5 + k)) if t > ne else 0; f = 1880 - jump; st_ = math.sin(t * 16 + k * 2)
        if who == "ron": ron(c, x + 20 * math.sin(t * 2), f, 640, eyes="wide", step=st_, armL=50 * st_, armR=-50 * st_)
        else: figure(c, x + 20 * math.sin(t * 2 + 1), f, 640, **STEVE, eyes="wide", mouth="shout", step=st_, armL=-50 * st_, armR=50 * st_)
        speed_lines(c, x - 120, f - 520, 4, 160, .5)
    if t > tp: plate_sign(c, "TOP SPEED: 1 MILE A WEEK", 540, 300, 74, bg=(246, 236, 210), fg=(196, 38, 34))

def s09_bg(c):
    home(c)
    c.rectangle(700, 330, 280, 340); shaded(c, (150, 110, 60), 700, 980); c.rectangle(725, 355, 230, 290); c.set_source_rgb(*col((168, 190, 200))); c.fill()
    clock(c, 260, 480, 140, 3, 10)
    text_center(c, "STOPPED IN 1971", 260, 700, 46, (90, 60, 40))
def s09_dyn(c, t, T, st):
    rrect(c, 150, 1000, 780, 820, 120); shaded(c, (150, 90, 70), 150, 930)
    stan(c, 540, 2060, 1250 + 6 * math.sin(t * 3), eyes="happy" if (t % 2) > .12 else "closed", mouth="grin", armL=20, armR=20)
    for x in (130, 790): rrect(c, x, 1420, 160, 480, 60); shaded(c, (130, 76, 60), x, x + 160)

def s10_dyn(c, t, T, st):
    yr = at("10", "YEAR") - .2
    c.rectangle(120, 200, 840, 1000); shaded(c, (180, 140, 70), 120, 960); c.rectangle(160, 240, 760, 920); c.set_source_rgb(*col((200, 196, 184))); c.fill()
    c.save(); c.rectangle(160, 240, 760, 920); c.clip()
    c.rectangle(160, 240, 760, 920); g = cairo.LinearGradient(0, 240, 0, 1160); g.add_color_stop_rgb(0, *col((196, 186, 160))); g.add_color_stop_rgb(1, *col((150, 140, 120))); c.set_source(g); c.fill()
    c.new_path(); c.rectangle(380, 520, 320, 640); c.arc(540, 520, 160, math.pi, TAU); c.close_path(); c.set_source_rgb(*col((90, 70, 60))); c.fill()
    tap = 20 * abs(math.sin(t * 6)); bride(c, 540, 1140, 600, t)
    if t > at("10", "WEDDING"):
        for k in range(int(min(6, (t - at("10", "WEDDING")) * 3))): text_center(c, "tap", 700 + 30 * (k % 2), 1100 - k * 60, 44, (60, 40, 30))
    c.restore()
    cal = "1961" if t < yr else "1962"
    c.rectangle(380, 1460, 320, 340); c.set_source_rgb(.98, .97, .94); c.fill(); c.rectangle(380, 1460, 320, 80); c.set_source_rgb(*col((196, 38, 34))); c.fill()
    text_center(c, "HE ARRIVED", 540, 1522, 54, (255, 250, 240)); text_center(c, cal, 540, 1720, 150, (30, 30, 36))
    if t > yr:
        stan(c, 900, 1900, 560, eyes="happy", mouth="grin", armR=120)

def bedroom(c):
    vgrad(c, 0, 1500, (70, 80, 110), (100, 110, 140)); c.rectangle(0, 1500, W, 420); shaded(c, (96, 70, 56), 0, W, .8, edge=False)
    c.rectangle(640, 240, 340, 420); shaded(c, (150, 110, 60), 640, 980); c.rectangle(665, 265, 290, 370); c.set_source_rgb(*col((236, 214, 140))); c.fill()
    ell(c, 900, 360, 60, 60); c.set_source_rgb(*col((255, 240, 160))); c.fill()
def s11_dyn(c, t, T, st):
    th = at("11", "THEN") - .1
    if t < th:
        bedroom(c)
        rrect(c, 60, 1000, 220, 640, 30); shaded(c, (120, 80, 50), 60, 280)
        rrect(c, 60, 1200, 960, 300, 40); shaded(c, (232, 226, 214), 60, 1020)
        ell(c, 250, 1200, 120, 80); shaded(c, (250, 250, 250), 130, 370)
        ell(c, 260, 1150, 90, 80); shaded(c, (214, 172, 132), 170, 350)
        c.set_source_rgb(.1, .1, .1); c.set_line_width(6)
        for sg in (-1, 1): c.new_path(); c.arc(260 + sg * 32, 1140, 18, .1 * math.pi, .9 * math.pi); c.stroke()
        ell(c, 260, 1185, 14, 18); c.fill()
        rrect(c, 230, 1220, 800, 300, 60); shaded(c, (90, 120, 170), 230, 1030)
        zzz(c, 360, 1040, t, 90)
        sh = 10 * math.sin(t * 70)
        clock(c, 830 + sh, 900, 90, 11, 15, rim=(196, 38, 34))
        for sg in (-1, 1): ell(c, 830 + sg * 70 + sh, 800, 34, 34); shaded(c, (196, 38, 34), 790 + sg * 70, 870 + sg * 70)
        text_center(c, "RING", 830, 700 - 20 * abs(math.sin(t * 10)), 80, (255, 250, 230))
        c.rectangle(700, 990, 260, 30); shaded(c, (120, 80, 50), 700, 960)
    else:
        home(c)
        for sg in (-1, 1):
            c.rectangle(540 + sg * 170 - 70, 300, 140, 1000); shaded(c, (80, 70, 60), 540 + sg * 170 - 70, 540 + sg * 170 + 70)
            c.rectangle(540 + sg * 170 - 60, 1300, 120, 120); shaded(c, (214, 172, 132), 540 + sg * 170 - 60, 540 + sg * 170 + 60)
        slipper(c, 370, 1600, 440, "R"); slipper(c, 710, 1600, 440, "L")
        if t > at("11", "WRONG") - .2:
            for x in (370, 710):
                c.set_source_rgb(*col((196, 38, 34))); c.set_line_width(26); c.new_path(); c.arc(x, 1600, 230, 0, TAU); c.stroke()
            plate_sign(c, "WRONG FEET", 540, 1830, 80, bg=(246, 236, 210), fg=(196, 38, 34))

def s12_dyn(c, t, T, st):
    gerald(c, 760 + 4 * t, 1880, 620, t, eyes="narrow", look=(-1, 0), walk=t * .5)
    bus_stop(c, 380, 1880, .85)
    st_ = math.sin(t * 15); x = min(200, -200 + 260 * t)
    stan(c, x, 1880, 600, eyes="wide", mouth="o", step=st_, armL=50 * st_, armR=-50 * st_)
    if t > at("12", "PULLING") - .2: plate_sign(c, "SPEED: 0.0001 MPH", 540, 300, 80)

def s13_dyn(c, t, T, st):
    cr = at("13", "GERALD")
    gerald(c, 760 + 3 * t, 1880, 600, t, eyes="narrow", look=(-1, 0), walk=t * .4)
    st_ = math.sin(t * 2.2); x = 210 + 3 * t
    stan(c, x, 1880 - 10 * abs(st_), 620, eyes="narrow", mouth="tight", step=st_, armL=40 * st_, armR=-40 * st_)
    for k in range(3): ell(c, x - 140 - k * 60, 1860 - 10 * k, 30 + 10 * k, 24 + 8 * k); c.set_source_rgba(.8, .78, .72, .5); c.fill()
    if t > at("13", "SLOWEST") - .2: plate_sign(c, "THE SLOWEST CHASE EVER", 540, 300, 76, bg=(246, 236, 210), fg=(196, 38, 34))
    else: plate_sign(c, "LIVE: THE CHASE", 540, 300, 76)

def s14_bg(c):
    town_bg(c)
def s14_dyn(c, t, T, st):
    hrs = at("14", "HOURS"); iv = at("14", "ICE") - .3
    hh = 8 + min(4, max(0, t - hrs + .3) * 4)
    clock(c, 540, 420, 160, int(hh), int((hh % 1) * 60))
    gerald(c, 760, 1700, 420, t, eyes="narrow", look=(-1, 0), walk=t * .3)
    stan(c, 380, 1700, 400, eyes="narrow", mouth="tight", step=math.sin(t * 2), armL=30, armR=-30)
    if t > iv:
        q = ease((t - iv) / .4); ice_van(c, -500 + 560 * q, 1500, 380)
    crowd(c, t, items=t > at("14", "SANDWICHES") - .2)

def s15_dyn(c, t, T, st):
    tu = at("15", "TURNED") - .1; lk = at("15", "LOOKED") - .1
    if t < tu:
        gerald(c, 640, 1880, 700, t, eyes="narrow", look=(.3, 0), walk=None, sign="15  HARBOUR")
        stan(c, 130, 1880, 480, eyes="wide", mouth="o", armL=20, armR=20)
        text_center(c, "SCREEECH", 640, 700, 120, (250, 246, 230))
    else:
        p = ease((t - tu) / .8)
        gerald_face(c, 540, 1050 - 120 * (1 - p), 900 * (.7 + .3 * p), eyes="narrow" if t < lk else "wide", look=(0, .9) if t > lk else (0, 0), mouth="line")
        stan(c, 540, 1920, 360, eyes="wide", mouth="o", armL=10, armR=10)

def s16_bg(c): town_bg(c)
def s16_dyn(c, t, T, st):
    rc = at("16", "GRANDAD") - .1
    if t < rc:
        crowd(c, t, y=1900, h=900, puff=1.05 + .06 * math.sin(t * 3), eyes="wide", mouth="tight", items=False)
        gerald_face(c, 540, 600, 520, eyes="narrow", look=(0, .9))
    else:
        stan(c, 540, 2500, 2000, eyes="narrow", mouth="tight", armR=70 + 10 * math.sin(t * 3), armL=10)
        u = 2000 / 2.85; c.rectangle(540 - .3 * u, 2500 - 1.9 * u, .1 * u, .8 * u); c.set_source_rgba(0, 0, 0, .25); c.fill()
        for k in range(10):
            ph = (t * .8 + k / 10) % 1; c.set_source_rgba(1, 1, 1, .25 * (1 - ph)); c.set_line_width(5); c.new_path(); c.arc(540, 900, 300 + 500 * ph, 0, TAU); c.stroke()

def s17_dyn(c, t, T, st):
    lt = at("17", "LETTUCE") - .2
    c.rectangle(0, 0, W, H); c.set_source_rgb(*col((250, 226, 120))); c.fill()
    for k in range(22):
        a = k * TAU / 22 + t * .3; c.move_to(540, 700); c.line_to(540 + 2400 * math.cos(a), 700 + 2400 * math.sin(a)); c.line_to(540 + 2400 * math.cos(a + .14), 700 + 2400 * math.sin(a + .14)); c.close_path(); c.set_source_rgb(*col((240, 160, 70))); c.fill()
    stan(c, 540, 2050, 1150, eyes="happy" if t > lt else "narrow", mouth="grin" if t > lt else "tight", armL=170, armR=170)
    q = ease((t - .1) / .4)
    lettuce(c, 540, 560 + 300 * (1 - q), 170, t, glow=1.0 if t > lt else .4)
    for k in range(8): star(c, 130 + 820 * ((k * .37) % 1), 250 + 560 * ((k * .61) % 1), 40 * (.6 + .4 * math.sin(t * 5 + k)))

def s18_bg(c):
    sky(c, 1500, (104, 122, 138), (172, 180, 184)); town(c, -20, W + 20, 1500, sc=.8, dim=.95, windows=.2); road(c)
def s18_dyn(c, t, T, st):
    th = at("18", "THREE") - .2
    gerald_face(c, 540, 900, 760, eyes="wide", look=(0, .8), mouth="o" if t < th + .8 else "munch", tear=min(1, max(0, (t - .6) * .6)), t=t)
    stan(c, 540, 1950, 420, eyes="happy", mouth="grin", armL=150, armR=150)
    if t < th + .8: lettuce(c, 540, 1360, 80, t)
    if t > th: plate_sign(c, "LAST LETTUCE: 1726", 540, 240, 100, bg=(246, 236, 210), fg=(60, 46, 60))
    for k in range(6): star(c, 200 + 680 * ((k * .37) % 1), 450 + 500 * ((k * .61) % 1), 34 * (.5 + .5 * math.sin(t * 6 + k)), .8)

def s19_dyn(c, t, T, st):
    rs = at("19", "REST") - .2
    if t < rs:
        x = 600 - 4 * t
        gerald(c, x - 60, 1920, 820, t, eyes="happy", mouth="smile", walk=t * 1.0, look=(0, 0), sign=None)
        stan(c, x + 60, 1920 - .16 * 820 - .46 * 820 + 25, 480, eyes="happy", mouth="grin", armR=140 + 20 * math.sin(t * 6))
        bus_stop(c, 130, 1880, .8)
        for k in range(4): star(c, 200 + 220 * k, 520 + 80 * math.sin(k * 2.2), 30 * (.5 + .5 * math.sin(t * 4 + k)))
    else:
        bus_stop(c, 900, 1880, .9)
        for k, (x, cl, hr) in enumerate(((150, (150, 70, 60), (120, 70, 40)), (380, (60, 112, 128), (190, 150, 80)), (610, (90, 60, 110), (60, 40, 30)))):
            figure(c, x, 1900, 760, coat=cl, hood=False, hair=hr, eyes="narrow", mouth="frown", armL=10, armR=60)
            u = 760 / 2.85; clock(c, x + .75 * u, 1900 - 1.9 * u, 40, 9, 45)
        plate_sign(c, "LATE FOR WORK: ALWAYS", 540, 300, 80, bg=(246, 236, 210), fg=(196, 38, 34))

S = {
 "r15_01": lambda: scene(s01_bg, s01_dyn, z=(1.0, 1.05, 540, 800), rain=0.5, fog=0.1),
 "r15_02": lambda: scene(town_bg, s02_dyn, z=(1.0, 1.04, 540, 1300), rain=0.5, fog=0.1),
 "r15_03": lambda: scene(town_bg, s03_dyn, z=(1.0, 1.04, 540, 1100), rain=0.4, fog=0.1),
 "r15_04": lambda: scene(town_bg, s04_dyn, z=(1.0, 1.05, 540, 900), rain=0.4, fog=0.1),
 "r15_05": lambda: scene(s05_bg, s05_dyn, z=(1.0, 1.05, 540, 1000), rain=0, fog=0),
 "r15_06": lambda: scene(s06_bg, s06_dyn, z=(1.0, 1.05, 540, 1100), rain=0.3, fog=0.1),
 "r15_07": lambda: scene(town_bg, s07_dyn, z=(1.0, 1.04, 540, 1300), rain=0.4, fog=0.1),
 "r15_08": lambda: scene(town_bg, s08_dyn, z=(1.0, 1.04, 540, 1300), rain=0.5, fog=0.1),
 "r15_09": lambda: scene(s09_bg, s09_dyn, z=(1.0, 1.05, 540, 1000), rain=0, fog=0),
 "r15_10": lambda: scene(home, s10_dyn, z=(1.0, 1.04, 540, 900), rain=0, fog=0),
 "r15_11": lambda: scene(home, s11_dyn, z=(1.0, 1.03, 540, 1000), rain=0, fog=0),
 "r15_12": lambda: scene(town_bg, s12_dyn, z=(1.0, 1.04, 540, 1300), rain=0.5, fog=0.1),
 "r15_13": lambda: scene(town_bg, s13_dyn, z=(1.0, 1.03, 540, 1300), rain=0.3, fog=0.1),
 "r15_14": lambda: scene(s14_bg, s14_dyn, z=(1.0, 1.03, 540, 1200), rain=0.2, fog=0),
 "r15_15": lambda: scene(town_bg, s15_dyn, z=(1.0, 1.04, 540, 1100), rain=0.3, fog=0.1),
 "r15_16": lambda: scene(s16_bg, s16_dyn, z=(1.0, 1.05, 540, 1000), rain=0.2, fog=0),
 "r15_17": lambda: scene(lambda c: None, s17_dyn, z=(1.0, 1.04, 540, 800), rain=0, fog=0),
 "r15_18": lambda: scene(s18_bg, s18_dyn, z=(1.0, 1.04, 540, 1000), rain=0, fog=0),
 "r15_19": lambda: scene(town_bg, s19_dyn, z=(1.0, 1.04, 540, 1200), rain=0.3, fog=0.1),
 "r15_20": lambda: endcard("RULE #15", ["NEVER BE LATE", "FOR THE BUS"]),
}
LAST = CAPS.pop("r15_20")
SOUND = {"rain_default": 0.3, "waves_default": 0.0, "drone": 0.2, "rain": {**{f"r15_{k}": 0 for k in ("05", "09", "10", "11", "17", "18")}, "r15_20": 0.5}, "waves": {},
         "hits": [("r15_02", at("02", "TORTOISE"), 60, .5, 2, "thud"), ("r15_02", at("02", "HOUSE"), 0, .3, 0, "whoosh"),
                  ("r15_03", 0.2, 784, .22, 2, "bell"), ("r15_03", 0.5, 784, .2, 2, "bell"), ("r15_03", at("03", "HARBOUR") - .2, 0, .3, 0, "whoosh"),
                  ("r15_04", at("04", "FACE") - .2, 0, .3, 0, "whoosh"), ("r15_04", at("04", "FOREVER") - .15, 55, .6, 4, "thud"),
                  ("r15_05", at("05", "GRUDGE"), 300, .25, 3, "boing"),
                  ("r15_07", at("07", "HANDBAG"), 0, .3, 0, "whoosh"), ("r15_07", at("07", "HANDBAG") + 1.4, 80, .4, 4, "thud"),
                  ("r15_08", at("08", "TOP"), 300, .2, 3, "boing"), ("r15_11", .2, 1500, .18, 6, "bell"), ("r15_11", .45, 1500, .18, 6, "bell"), ("r15_11", .7, 1500, .18, 6, "bell"),
                  ("r15_11", at("11", "WRONG"), 220, .3, 2, "boing"), ("r15_10", at("10", "YEAR") - .2, 300, .25, 3, "boing"),
                  ("r15_14", at("14", "ICE") - .3, 1046, .15, 3, "bell"), ("r15_14", at("14", "ICE"), 1318, .15, 3, "bell"), ("r15_14", at("14", "ICE") + .3, 1568, .15, 3, "bell"),
                  ("r15_15", .1, 0, .3, 0, "whoosh"), ("r15_15", at("15", "TURNED") - .1, 50, .5, 2, "thud"), ("r15_15", at("15", "LOOKED"), 50, .5, 2, "thud"),
                  ("r15_17", at("17", "LETTUCE") - .2, 988, .25, 1.5, "bell"), ("r15_17", at("17", "LETTUCE"), 1318, .2, 1.5, "bell"),
                  ("r15_18", at("18", "THREE"), 300, .25, 2, "boing"), ("r15_20", 0.0, 40, .4, 2.5, "thud")]}

if __name__ == "__main__":
    if sys.argv[1] == "preview":
        ids = [f"r15_{a}" for a in sys.argv[2].split(",")] if len(sys.argv) > 2 else None
        at_ = tuple(float(a) for a in sys.argv[3].split(",")) if len(sys.argv) > 3 else (0.3, 0.85)
        preview(S, DUR, ids=ids, name=f"sheet_{EPN}", caps=CAPS, at=at_)
    else: render_episode(EPN, S, DUR, "Port Solace - Rule 15 - The Bus.mp4", SOUND, caps=CAPS)
