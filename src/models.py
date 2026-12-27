RENDER = {}
def pic(f): RENDER[f.__name__] = f; return f

# ---------- Juno the otter: a turned peg doll with jointed arms and legs ----------
def juno(arm=(18, -18), leg=(0, 0), blink=False, mouth=0, lean=0, spin=-14, paddle=False):
    fur, dark, cream = paint('#9a6238', .35), paint('#74472a', .35), paint('#f3d5a4', .3); red, teal, yel = paint('#d43d50'), paint('#12a08d'), paint('#ffc52e')
    for s, a in ((-1, leg[0]), (1, leg[1])):
        m = mark(); cyl(.1, .3, (0, 0, -.15), dark if s < 0 else fur, bevel=.03); ball(.15, (0, -.06, -.3), dark, (1, 1.35, .62)); group((s * .17, 0, .4), (a, 0, 0), since=m)
    b0 = mark()
    turned([(0, 0), (.2, .0), (.33, .06), (.39, .2), (.4, .36), (.36, .55), (.28, .7), (.2, .78), (0, .8)], (0, 0, .28), fur)
    ball(.31, (0, -.2, .58), cream, (.88, .8, 1.02))
    ring(.25, .085, (0, -.01, 1.02), teal, s=(1, 1, .9)); cut([(-.07, 0), (.08, 0), (.13, -.34), (-.05, -.38)], .07, (.16, -.33, .98), teal, .025, (-14, 0, 0))
    box(.42, .2, .46, (0, .4, .72), red, .07); box(.3, .1, .2, (0, .52, .62), paint('#ad2539'), .04)
    for s in (-1, 1): tube([(s * .2, .32, .95), (s * .25, 0, 1.0), (s * .28, -.26, .8), (s * .3, 0, .5)], .028, paint('#ad2539', 0))
    m = mark(); ball(.17, (0, .28, 0), dark, (.95, 2.3, .5)); group((-.06, .3, .42), (28, 0, 28), since=m)
    for s, a in ((-1, arm[0]), (1, arm[1])):
        m = mark(); rod((0, 0, 0), (0, 0, -.36), .085, fur if s > 0 else dark, .075, .03); ball(.105, (0, 0, -.4), dark); group((s * .33, -.02, .9), (-8, a, 0), since=m)
    h0 = mark()  # head
    ball(.42, (0, 0, 0), fur, (1.08, .95, .92))
    for s in (-1, 1): cyl(.13, .09, (s * .4, .02, .2), dark, rot=(90, 0, 0), bevel=.035); cyl(.075, .03, (s * .4, -.035, .2), cream, rot=(90, 0, 0), bevel=.01)
    for s in (-1, 1): ball(.165, (s * .115, -.36, -.12), cream, (1.05, .72, .82))
    ball(.075, (0, -.49, -.03), INK(), (1.25, .8, .85))
    if mouth: ball(.1, (0, -.405, -.245), paint('#8a2230', 0), (1.0, .55, .62 * mouth)); ball(.05, (0, -.44, -.275), paint('#ff8d8d', 0), (1.1, .5, .5 * mouth))
    else: tube([(-.09, -.44, -.2), (0, -.455, -.235), (.09, -.44, -.2)], .013, INK())
    for s in (-1, 1):
        if blink: tube([(s * .2 - .07, -.375, .07), (s * .2, -.392, .045), (s * .2 + .07, -.36, .07)], .016, INK())
        else: ball(.078, (s * .185, -.385, .045), INK(), (.92, .55, 1.12)); ball(.028, (s * .185 - .025, -.43, .085), paint('#ffffff', 0, .2))
        for z in (-.09, -.15): tube([(s * .2, -.44, z), (s * .4, -.42, z + .02), (s * .52, -.36, z - .02)], .007, dark)
    turned([(.62, 0), (.64, .02), (.62, .045), (.4, .07), (.38, .18), (.34, .31), (.22, .4), (0, .43)], (0, .03, .28), yel, (-7, 0, 0)); ring(.385, .04, (0, .03, .375), red, (-7, 0, 0)); 
    group((0, -.02, 1.32), (0, 0, 0), since=h0)
    group((0, 0, 0), (0, lean, 0), since=b0)
    if paddle: pass
    group(rot=(0, 0, spin), s=.86)
JV = (-85, -205, 170, 225)
POSES = dict(idle={}, blink=dict(blink=True), talk=dict(mouth=1), wave1=dict(arm=(18, -150), mouth=1), wave2=dict(arm=(18, -118), mouth=.6), walk1=dict(leg=(32, -32), arm=(24, -24), lean=5, spin=38), walk2=dict(leg=(-32, 32), arm=(24, -24), lean=-5, spin=38), cheer=dict(arm=(150, -150), mouth=1))
def _pose(k): RENDER['juno_' + k] = lambda: (juno(**POSES[k]), shoot('juno_' + k, JV, 2, 12))
for _k in POSES: _pose(_k)

def digits(s, h, loc, col, tip=0):
    m = mark(); w = h * .62; mt = paint(col, .2)
    for i, c in enumerate(s):
        x = (i - (len(s) - 1) / 2) * w; u = h
        if c == '1': cut([(x - .02 * u, -u / 2), (x + .16 * u, -u / 2), (x + .16 * u, u / 2), (x, u / 2), (x - .2 * u, u * .3), (x - .14 * u, u * .17), (x - .02 * u, u * .24)], .05, (0, 0, 0), mt, .008)
        if c == '0': ring(.19 * u, .07 * u, (x, 0, 0), mt, (90, 0, 0), (1, 1.75, .8))
        if c == '+': box(.44 * u, .05, .14 * u, (x, 0, 0), mt, .008); box(.14 * u, .05, .44 * u, (x, 0, 0), mt, .008)
    group(loc, (tip, 0, 0), since=m)
# ---------- small pieces ----------
def sailboat(s=1, loc=(0, 0, 0), rot=(0, 0, 0), hull='#ff7a2f'):
    m = mark(); cut([(-.5, .24), (.56, .24), (.4, .05), (.26, 0), (-.3, 0), (-.42, .06)], .34, (0, 0, 0), paint(hull), .05); box(.98, .26, .05, (0, 0, .25), wood('#e8bf82'), .02)
    rod((0, 0, .2), (0, 0, 1.12), .032, wood('#c08a50')); cut([(.05, 0), (.44, 0), (.05, .72)], .035, (0, 0, .34), paint('#ffffff'), .012); cut([(-.05, 0), (-.34, 0), (-.05, .58)], .035, (0, 0, .34), paint('#ffd76b'), .012); ball(.05, (0, 0, 1.14), paint('#d43d50')); group(loc, rot, s, m)
def palm(h=1.25, lean=8):
    m = mark(); n = 6
    for i in range(n): cyl(.13 - i * .011, h / n + .03, (0, 0, h / n * (i + .5)), wood('#b57a45', 'z') if i % 2 else wood('#cf9a5e', 'z'), .1 - i * .009, .025)
    for i in range(7):
        a = i * 360 / 7 + 12; pts = [(0, -.05), (.2, -.17), (.5, -.16), (.82, 0), (.5, .16), (.2, .17), (0, .05)]
        k = mark(); cut(pts, .05, (0, 0, 0), paint('#3f9f52' if i % 2 else '#5cba58', .3, axis='x'), .018, (0, 0, 0), up=False); group((0, 0, h + .06 + (i % 2) * .03), (0, 22 - (i % 2) * 14, a), 1, k)
    for a in (200, 290, 340): ball(.085, (math.cos(rad(a)) * .13, math.sin(rad(a)) * .13, h - .04), wood('#7a4b2a'))
    group((0, 0, 0), (0, lean, 0), 1, m)

@pic
def harbour():
    deck = wood('#c98f55', 'x')
    for i in range(6): box(.4, 1.0, .1, (-1.1 + i * .42, 0, .34), deck, .02)
    for x in (-1.15, -.1, .95):
        for y in (-.4, .4): cyl(.075, .5, (x, y, .2), wood('#8f5c34', 'z'))
    box(1.15, .8, .95, (-.38, .02, .86), paint('#fff1d6'), .035); cut([(-.78, 0), (.78, 0), (0, .74)], .96, (-.38, .02, 1.32), paint('#e2533f', axis='y'), .035)
    cut([(-.17, 0), (.17, 0), (.17, .42), (.1, .55), (0, .59), (-.1, .55), (-.17, .42)], .06, (-.62, -.4, .4), paint('#1f7fa0'), .015); ball(.03, (-.53, -.45, .64), paint('#ffc52e'))
    box(.34, .06, .32, (-.08, -.4, .9), paint('#ffffff'), .015); box(.26, .06, .24, (-.08, -.42, .9), paint('#8fdcf0', 0, .15), .01)
    rod((-.38, .02, 1.98), (-.38, .02, 2.5), .025, wood('#a86f42')); cut([(0, 0), (.4, -.13), (0, -.26)], .03, (-.36, .02, 2.48), paint('#ffc52e'), .01)
    sailboat(.9, (.82, -.62, .02), (0, 0, -8)); shoot('harbour', (-150, -285, 300, 325))
@pic
def tree(): palm(); shoot('tree', (-110, -190, 220, 215))

@pic
def lantern():
    r1, r2 = paint('#8d7bb5', axis='x'), paint('#a594c9', axis='x')
    arch = lambda W, H, w, h: [(-W, 0), (-W * .97, H * .45), (-W * .72, H * .82), (-W * .25, H), (W * .3, H * .97), (W * .78, H * .76), (W * .98, H * .4), (W, 0), (w, 0), (w, h * .55)] + [(w * math.cos(a * math.pi / 10), h * .55 + h * .45 * math.sin(a * math.pi / 10)) for a in range(1, 10)] + [(-w, h * .55), (-w, 0)]
    box(1.5, .1, 1.5, (0, .75, .7), paint('#2b1838', 0), .02); box(1.4, 1.5, .05, (0, 0, .03), paint('#4a2f63', 0), .02)
    cut(arch(1.3, 1.95, .66, 1.3), .5, (0, .5, 0), r1, .07); cut(arch(1.12, 1.62, .68, 1.24), .42, (0, .05, 0), r2, .07); cut(arch(1.32, 1.2, .74, 1.16), .3, (0, -.3, 0), r1, .07)
    for x, z, p in ((-.36, .72, 0), (.36, .72, 0), (0, .9, -.05)):
        rod((x, -.12, z + .22), (x, -.12, z + .52), .014, INK()); cyl(.13, .05, (x, -.12, z + .2), paint('#7a4b2a')); cyl(.11, .24, (x, -.12, z + .06), paint('#ffd23c', 0, .3, glow=1.5), bevel=.03); cyl(.13, .05, (x, -.12, z - .08), paint('#7a4b2a'))
    for x, y, s, c in ((-1.12, -.55, .2, '#ffb84a'), (1.1, -.55, .26, '#7fd6e8'), (.86, -.68, .16, '#ff8cc0')): m = mark(); cyl(s * .8, s * 2, (0, 0, s), paint(c), s * .1, .02, n=6); group((x, y, 0), (0, 8 if x > 0 else -8, 20), since=m)
    shoot('lantern', (-150, -255, 300, 300))
@pic
def temple():
    a, b = paint('#f0c878', axis='x'), paint('#fbe0a4', axis='x')
    for i, w in enumerate((2.6, 2.25, 1.95)): box(w, 1.7 - i * .3, .17, (0, 0, .085 + i * .17), a if i % 2 else b, .03)
    box(1.45, .7, 1.0, (0, .1, 1.0), paint('#7f4c25', 0))
    for x in (-.72, -.26, .26, .72): turned([(.14, 0), (.15, .04), (.11, .09), (.1, .5), (.11, .92), (.15, .97), (.14, 1.02)], (x, -.38, .51), paint('#fff0c8'))
    box(1.95, 1.15, .17, (0, 0, 1.61), a, .03); cut([(-1.05, 0), (1.05, 0), (0, .62)], 1.1, (0, 0, 1.7), paint('#f3b04a', axis='y'), .04)
    cut([(-.72, .06), (.72, .06), (0, .48)], .05, (0, -.56, 1.7), b, .015); digits('101', .3, (0, -.6, 1.87), '#a83f16')
    for i in range(3): box(.5, .3, .12, (0, -.95 + i * .13, .06 + i * .17), paint('#fff6dc'), .02)
    for x in (-1.18, 1.18): cyl(.12, .42, (x, -.62, .21), paint('#a8542a'), .15); turned([(0, 0), (.13, .08), (.14, .2), (.07, .36), (0, .48)], (x, -.62, .4), paint('#ff8a2b', .4, glow=.35))
    shoot('temple', (-150, -270, 300, 335))
@pic
def lighthouse():
    for x, y, s in ((-.75, -.2, .34), (.72, -.3, .3), (.4, .3, .4), (-.4, .35, .36), (0, -.45, .26), (-.45, -.42, .2)): ball(s, (x, y, 0), paint('#9fb0b7'), (1.2, 1, .8))
    cyl(.75, .25, (0, 0, .15), paint('#b7c6cc'), .68); H = 5
    for i in range(H): r0, r1 = .5 - i * .035, .5 - (i + 1) * .035; cyl(r0, .35, (0, 0, .45 + i * .35), paint('#e2533f' if i % 2 else '#fff8ea'), r1, .025)
    cyl(.46, .08, (0, 0, 2.08), paint('#1d3f4d'), bevel=.025)
    for i in range(8): a = i * math.pi / 4; rod((math.cos(a) * .4, math.sin(a) * .4, 2.1), (math.cos(a) * .4, math.sin(a) * .4, 2.28), .016, paint('#1d3f4d'))
    cyl(.22, .34, (0, 0, 2.28), paint('#ffe27a', 0, .3, glow=1.1)); cyl(.33, .26, (0, 0, 2.58), paint('#e2533f'), .03); ball(.05, (0, 0, 2.74), paint('#ffc52e'))
    cut([(-.13, 0), (.13, 0), (.13, .28), (0, .4), (-.13, .28)], .05, (0, -.5, .28), paint('#1f7fa0'), .015); cyl(.09, .05, (0, -.42, 1.33), paint('#8fdcf0'), rot=(90, 0, 0), bevel=.015)
    for x, c, y in ((-.95, '#ffc52e', -.45), (.95, '#ff8cc0', -.5)): cut(star5(.2, .09), .07, (x, y, .2), paint(c), .02, (-8, 0, 0))
    shoot('lighthouse', (-150, -290, 300, 330))
@pic
def castle():
    g, d, p = paint('#c9d3de'), paint('#aebccb'), paint('#7d55c7')
    box(1.6, .8, 1.15, (0, .1, .57), g, .035)
    for i in range(5): box(.2, .84, .2, (-.64 + i * .32, .1, 1.22), g, .03)
    for x, h, c in ((-1.0, 1.7, d), (1.0, 1.7, d), (.3, 2.05, g)):
        y = .55 if x == .3 else -.05; cyl(.34, h, (x, y, h / 2), c, bevel=.03); cyl(.39, .14, (x, y, h), g if c is d else d, bevel=.03); cyl(.42, .62, (x, y, h + .37), p if x != .3 else paint('#e35b86'), .02, .03); rod((x, y, h + .62), (x, y, h + .95), .018, wood('#a86f42')); cut([(0, 0), (.26, -.09), (0, -.18)], .025, (x + .02, y, h + .93), paint('#ffc52e'), .008)
        cut([(-.07, 0), (.07, 0), (.07, .18), (0, .27), (-.07, .18)], .04, (x, y - .345, h * .62), paint('#43306b', 0), .01)
    cut([(-.33, 0), (.33, 0), (.33, .42), (.23, .64), (0, .74), (-.23, .64), (-.33, .42)], .1, (0, -.33, 0), paint('#8a5632'), .025); cut([(-.25, 0), (.25, 0), (.25, .4), (.17, .56), (0, .63), (-.17, .56), (-.25, .4)], .06, (0, -.4, 0), paint('#5b3517'), .012)
    for x in (-.1, .1): box(.02, .03, .58, (x, -.44, .3), INK(), .004)
    box(.56, .7, .06, (0, -.72, .03), wood('#b57a45', 'y'), .015); cyl(.13, .05, (0, -.34, .92), paint('#ffc52e'), rot=(90, 0, 0), bevel=.015)
    shoot('castle', (-150, -300, 300, 350))
@pic
def ship():
    h = paint('#8f5630', axis='x'); cut([(-1.3, .72), (-1.1, .62), (-.6, .5), (.6, .5), (1.05, .66), (1.32, .86), (1.2, .3), (.9, 0), (-.85, 0), (-1.2, .3)], .8, (0, 0, .02), h, .06)
    box(1.5, .62, .05, (-.02, 0, .53), wood('#dda866'), .015); box(2.1, .84, .07, (0, 0, .37), paint('#ffc52e', axis='x'), .015); box(.5, .7, .3, (-.92, 0, .74), paint('#a8683c', axis='x'), .03); box(.6, .76, .05, (-.92, 0, .9), wood('#e8bf82'), .015)
    for x in (-.55, -.1, .35, .8): cyl(.1, .05, (x, -.41, .2), paint('#ffc52e'), rot=(90, 0, 0), bevel=.015); cyl(.06, .05, (x, -.425, .2), INK(), rot=(90, 0, 0), bevel=.01)
    rod((-.12, 0, .5), (-.12, 0, 2.5), .05, wood('#b57a45', 'z')); rod((.66, .12, .5), (.66, .12, 1.95), .042, wood('#b57a45', 'z')); rod((1.15, 0, .75), (1.65, 0, 1.05), .035, wood('#b57a45'))
    s = lambda w, t: [(-w, 0), (-w * .86, t / 2), (-w * .92, t), (w * .92, t), (w * .86, t / 2), (w, 0)]
    cut(s(.72, .95), .05, (-.12, -.09, 1.1), paint('#fff6e6'), .015); cut(s(.36, .6), .05, (.66, .05, 1.08), paint('#ffd2cb'), .015)
    cyl(.17, .05, (-.12, -.14, 1.62), paint('#7d1f45'), rot=(90, 0, 0), bevel=.015); cut([(-.08, 0), (.08, 0), (.13, -.3), (-.13, -.3)], .05, (-.12, -.14, 1.56), paint('#7d1f45'), .012); cyl(.055, .05, (-.12, -.17, 1.63), paint('#ffc52e'), rot=(90, 0, 0), bevel=.01)
    cut([(0, 0), (-.46, -.1), (0, -.26)], .03, (-.14, 0, 2.52), paint('#d43d50'), .01); cyl(.17, .1, (-.12, 0, 2.1), wood('#c98f55'))
    shoot('ship', (-150, -265, 330, 300))
def spiral(turns, r, t, w0, w1):
    a = [i * .16 for i in range(int(turns * 2 * math.pi / .16))]; n = len(a) - 1
    q = lambda i, k: (lambda R, W: ((R + k * W) * math.cos(a[i]), (R + k * W) * math.sin(a[i])))(r * i / n, w0 + (w1 - w0) * math.sin(math.pi * i / n))
    return [q(i, 1) for i in range(n + 1)] + [q(i, -1) for i in range(n, -1, -1)]
@pic
def whirl():
    cyl(1.42, .3, (0, .1, .12), paint('#f3d79b')); cyl(1.27, .3, (0, .1, .17), paint('#1b86a8')); cyl(1.12, .3, (0, .1, .22), paint('#2ba9c8'))
    for x, y, c in ((-1.02, -.55, '#e2533f'), (1.12, .3, '#2fa65a'), (.55, -.95, '#ffc52e')): cyl(.17, .2, (x, y, .42), paint(c), .13); cyl(.12, .17, (x, y, .58), paint('#fff6e6'), .1); cyl(.09, .17, (x, y, .73), paint(c), .05); ball(.07, (x, y, .87), paint('#fff6e6'))
    shoot('whirl', (-150, -135, 300, 225))
@pic
def swirl(): cut(spiral(2.6, .98, .1, .02, .085), .1, (0, 0, .05), paint('#ffffff'), .02, up=False); cut([(-x, -y) for x, y in spiral(2.1, .86, .1, .015, .05)], .08, (0, 0, .04), paint('#a7ecf7'), .015, up=False); shoot('swirl', (-105, -105, 210, 210), tilt=90, ground=False)
@pic
def mill():
    cyl(.78, .2, (0, 0, .1), paint('#d9a566')); cyl(.62, 1.55, (0, 0, .95), paint('#fff4dc'), .42, .04); cyl(.5, .1, (0, 0, 1.74), paint('#a8542a')); turned([(.5, 0), (.44, .2), (.28, .4), (0, .5)], (0, 0, 1.78), paint('#d8622a'))
    cut([(-.2, 0), (.2, 0), (.2, .42), (0, .6), (-.2, .42)], .08, (0, -.62, .2), paint('#8a5632'), .02, (-7, 0, 0)); digits('1+1', .34, (0, -.57, 1.12), '#b14a18', -7); cyl(.1, .06, (.0, -.5, 1.48), paint('#8fdcf0'), rot=(83, 0, 0), bevel=.015)
    for x in (-.95, .92): box(.34, .28, .24, (x, -.4, .12), wood('#d9a566'), .03)
    rod((0, -.4, 1.9), (0, -.62, 1.9), .07, paint('#7a4b2a')); shoot('mill', (-150, -245, 300, 290))
@pic
def blades():
    for i in range(4):
        m = mark(); box(.09, .06, 1.12, (0, 0, .56), paint('#7a4b2a', axis='z'), .015); box(.34, .04, .86, (.2, 0, .66), paint('#fff8ea', axis='z'), .015)
        for z in (.4, .66, .92): box(.34, .06, .035, (.2, 0, z), paint('#64b5cf', axis='x'), .008)
        group((0, 0, 0), (0, i * 90, 0), since=m)
    cyl(.14, .16, (0, -.05, 0), paint('#ffc52e'), rot=(90, 0, 0), bevel=.03); shoot('blades', (-125, -125, 250, 250), tilt=0, ground=False)
@pic
def volcano():
    b = [(1.4, 0), (1.18, .28), (.9, .8), (.68, 1.35), (.56, 1.8), (.5, 1.95), (.42, 1.96), (.36, 1.85)]
    turned(b, (0, 0, 0), paint('#8a615c')); cyl(.42, .1, (0, 0, 1.86), paint('#ffb02e', 0, .3, glow=.9))
    lava = smooth([(-.4, 0), (-.36, -.4), (-.24, -.52), (-.16, -.36), (-.1, -.7), (.02, -.98), (.12, -.66), (.18, -.3), (.27, -.5), (.38, -.34), (.4, 0)], 5)
    m = mark(); cut(lava, .1, (0, 0, 0), paint('#ff6a2b', .5, glow=.25), .03); group((0, -.5, 1.93), (-20, 0, 0), since=m)
    cyl(.46, .12, (0, -1.02, .5), paint('#c4d0d6'), rot=(68, 0, 0), bevel=.03); m = mark(); cyl(.36, .1, (0, 0, 0), paint('#8fa3ae'), bevel=.02); box(.62, .07, .08, (0, 0, .07), paint('#f1f5f7'), .02); box(.07, .62, .08, (0, 0, .07), paint('#f1f5f7'), .02); cyl(.12, .16, (0, 0, .08), paint('#ffc52e')); group((0, -1.09, .53), (68, 0, 0), since=m)
    for x, y, s in ((-1.25, -.5, .24), (1.25, -.45, .28), (1.0, -.8, .16)): ball(s, (x, y, .04), paint('#a47c74'), (1.15, 1, .85))
    shoot('volcano', (-155, -220, 310, 300))
@pic
def studio():
    box(1.9, 1.0, 1.05, (-.1, .1, .52), paint('#ffe3ee'), .035); cut([(-1.2, 0), (1.2, 0), (0, .72)], 1.25, (-.1, .1, 1.05), paint('#2aa191', axis='y'), .04)
    for i in range(6): box(.35, .42, .07, (-.98 + i * .35, -.62, 1.03), paint('#ff7a2f' if i % 2 else '#fff8ea'), .02, (24, 0, 0))
    cut([(-.2, 0), (.2, 0), (.2, .6), (-.2, .6)], .06, (-.68, -.42, 0), paint('#7446b8'), .015); ball(.035, (-.56, -.47, .3), paint('#ffc52e'))
    pal = [(math.cos(i / 24 * 2 * math.pi) * .46 * (1 - .12 * math.sin(i / 24 * 4 * math.pi)), math.sin(i / 24 * 2 * math.pi) * .34 + .4) for i in range(24)]
    cut(pal, .07, (.32, -.5, .06), wood('#dda866'), .02, (-8, 0, 0))
    for x, z, c in ((.05, .52, '#e2533f'), (.25, .66, '#ffc52e'), (.48, .6, '#4bbd5c'), (.62, .42, '#3f97e8'), (.12, .3, '#9a6ff0')): ball(.085, (x + .02, -.56, z + .02), paint(c, 0), (1, .5, 1))
    m = mark(); rod((0, 0, 0), (0, 0, 1.4), .075, paint('#ffc52e')); cyl(.1, .2, (0, 0, 1.46), paint('#c4d0d6'), .12); turned([(0, 0), (.12, .06), (.15, .2), (.1, .38), (0, .55)], (0, 0, 1.54), paint('#e2533f')); group((1.12, -.35, 0), (0, 7, 0), since=m)
    for x, y, c, s in ((-1.25, -.5, '#3f97e8', .16), (-1.0, -.75, '#ffc52e', .13), (.85, -.85, '#e35b86', .14)): cyl(s, s * 1.9, (x, y, s * .95), paint('#eef3f5')); cyl(s * .86, .03, (x, y, s * 1.92), paint(c, 0), bevel=.008)
    shoot('studio', (-150, -245, 300, 300))
# ---------- sky and sea ----------
def bumps(L, n=14): return [(x + r * math.cos(a), z + r * math.sin(a)) for x, z, r, a0, a1 in L for a in [rad(a0 + (a1 - a0) * i / n) for i in range(n + 1)]]
def _cloud(name, L, W):
    pts = bumps(L); cut(pts, .16, (0, 0, 0), paint('#ffffff', .5, axis='x', grain=.04), .05); m = mark(); cut([(x * .8, z * .72 + .04) for x, z in pts], .1, (0, -.12, 0), paint('#eef7fc', .5, axis='x', grain=.03), .03)
    for x in (-.55, .5): rod((x, 0, .5), (x, 0, 6), .012, wood('#c9a878', 'z')); ball(.035, (x, -.1, .55), paint('#d9a566'))
    shoot(name, (-W, -330, 2 * W, 370), 1.3, 8, ground=False)
@pic
def cloud1(): _cloud('cloud1', [(-.95, .18, .3, 270, 110), (-.45, .5, .42, 190, 70), (.2, .62, .5, 150, 30), (.85, .32, .38, 100, -90)], 135)
@pic
def cloud2(): _cloud('cloud2', [(-.75, .2, .28, 270, 100), (-.2, .5, .4, 180, 40), (.45, .3, .34, 120, -90)], 115)
@pic
def sun():
    for i in range(12): m = mark(); cut([(-.13, .74), (.13, .74), (0, 1.12)], .1, (0, 0, 0), paint('#ff9d2e'), .03); group((0, .05, 0), (0, i * 30, 0), since=m)
    cyl(.72, .2, (0, 0, 0), paint('#ffd042', grain=.06), rot=(90, 0, 0), bevel=.06); shoot('sun', (-120, -120, 240, 240), 1.3, 0, ground=False)
@pic
def hill1():
    cut(smooth([(-2.6, 0), (-1.9, .5), (-1.2, 1.35), (-.5, 1.95), (.1, 2.0), (.8, 1.45), (1.6, .8), (2.6, 0)]), .2, (0, 0, 0), paint('#6fbfae', axis='x', grain=.07), .05); cut(smooth([(-.6, 0), (-.1, .7), (.5, 1.15), (1.2, .85), (2.0, .35), (2.5, 0)]), .14, (0, -.2, 0), paint('#8bd0ba', axis='x', grain=.07), .04); shoot('hill1', (-265, -215, 530, 222), 1.2, 6, ground=False)
@pic
def hill2():
    cut(smooth([(-2.0, 0), (-1.2, .7), (-.6, 1.2), (0, 1.3), (.6, .95), (1.2, .7), (2.0, 0)]), .2, (0, 0, 0), paint('#83cbd0', axis='x', grain=.07), .05); cut(smooth([(-1.8, 0), (-1.2, .45), (-.6, .62), (.1, .3), (.5, 0)]), .14, (0, -.2, 0), paint('#9bdad6', axis='x', grain=.07), .04); shoot('hill2', (-205, -145, 410, 152), 1.2, 6, ground=False)
def _wave(name, col, top):
    k = 48; prof = [(i / k * 4 - 2, .5 + .13 * abs(math.sin(i / k * 4 * math.pi)) ** .8) for i in range(k + 1)]
    for j in range(-1, 3): cut([(-2, -1)] + prof + [(2, -1)], .12, (j * 4, 0, 0), paint(col, .35, axis='x', grain=.06), .02); cut([(x, z) for x, z in prof] + [(x, z - .07) for x, z in prof[::-1]], .06, (j * 4, -.08, 0), paint(top, .3, axis='x', grain=.04), .012)
    shoot(name, (-200, -72, 800, 150), 1.2, 6, ground=False)
@pic
def wave1(): _wave('wave1', '#45bdd3', '#c3f0f6')
@pic
def wave2(): _wave('wave2', '#2ba7c4', '#a4e5f0')
@pic
def wave3(): _wave('wave3', '#1b8fb0', '#8fdcea')
@pic
def fern():
    for i, (a, h) in enumerate(((-62, 1.1), (-38, 1.4), (-14, 1.6), (12, 1.5), (36, 1.35), (60, 1.05))): cut([(-.09, 0), (-.17, h * .4), (-.1, h * .75), (0, h), (.1, h * .75), (.17, h * .4), (.09, 0)], .06, (0, -.05 * (i % 3), 0), paint('#2f8f4c' if i % 2 else '#46ab56', axis='z'), .02, (0, a, 0))
    for x, z, c in ((-.45, .55, '#ff7a2f'), (.4, .7, '#ffc52e'), (.02, .4, '#ff8cc0')): cut(star5(.2, .1), .07, (x, -.25, z), paint(c), .02); ball(.06, (x, -.3, z), paint('#fff6e6'))
    shoot('fern', (-150, -165, 300, 172), 1.3, 6, ground=False)
@pic
def puff(): ball(.32, (0, 0, 0), paint('#ffffff', .2, grain=.04)); ball(.24, (.3, -.05, -.06), paint('#eef3f6', .2, grain=.04)); ball(.2, (-.27, -.05, -.08), paint('#eef3f6', .2, grain=.04)); shoot('puff', (-55, -40, 120, 80), 1.2, 10, ground=False)

# ---------- the island: thin painted boards laid on top of each other, in map coordinates ----------
STOPS = [(360, 800), (800, 640), (1230, 780), (1650, 600), (2080, 770), (2520, 830), (2940, 640), (3350, 780), (3770, 600), (4140, 800), (4930, 800), (5340, 640), (5750, 790), (6170, 620), (6580, 790), (6990, 640), (7390, 770)]
ROAD = [[110,870],[360,800],[590,760],[800,640],[1010,640],[1230,780],[1440,800],[1650,600],[1860,620],[2080,770],[2300,870],[2520,830],[2740,720],[2940,640],[3150,680],[3350,780],[3560,740],[3770,600],[3960,640],[4140,800],[4320,860],[4500,860],[4700,850],[4930,810],[5130,740],[5340,640],[5550,650],[5750,790],[5960,780],[6170,620],[6380,650],[6580,790],[6790,770],[6990,640],[7190,650],[7390,770],[7600,850]]
EDGE = [[-60,590],[300,560],[600,480],[900,450],[1300,490],[1650,440],[2050,480],[2400,560],[2700,540],[2940,570],[3200,490],[3560,450],[3780,430],[4100,490],[4300,560],[4410,690],[4420,860],[4360,1090]]
SNOW = [[4730,1090],[4670,900],[4690,720],[4800,600],[5020,530],[5340,470],[5750,530],[6170,440],[6580,520],[6990,460],[7390,530],[7760,570]]
G = lambda x, y, z=0: (x / 100, -(y / 100 + z * math.cos(rad(30))) / math.sin(rad(30)))   # map point to ground point at height z
def road_at(x):
    R = smooth(ROAD, 24); return min(R, key=lambda p: abs(p[0] - x))
def wide(P, w):
    o, u = [], []
    for i, p in enumerate(P):
        a, b = P[max(0, i - 1)], P[min(len(P) - 1, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); o.append((p[0] - dy / L * w, p[1] + dx / L * w)); u.append((p[0] + dy / L * w, p[1] - dx / L * w))
    cap = lambda p, q: [((p[0] + q[0]) / 2 + math.cos(a) * w, (p[1] + q[1]) / 2 + math.sin(a) * w) for a in [math.atan2(p[1] - q[1], p[0] - q[0]) - math.pi * j / 10 for j in range(1, 10)]]
    return o + cap(o[-1], u[-1]) + u[::-1] + cap(u[0], o[0])
def snow_island(P):
    """The second island: snow boards, a plank bridge over the strait, snowmen, ice rocks and small firs."""
    def plate(E, z, t, mat): cut([G(*p, z) for p in smooth(E, 10)] + [G(7760, 1090, z)], t, (0, 0, z - t / 2), mat, .04, up=False)
    plate(SNOW, -.1, .5, paint('#8fd3ea', axis='x', grain=.07)); plate([[x + max(0, 60 - (x - 4670) * .12), y + 38] for x, y in SNOW[1:]][:0] + [[4800,1090],[4740,900],[4760,745],[4850,645]] + [[x, y + 40] for x, y in SNOW[4:]], 0, .14, paint('#dfeaf1', axis='x', grain=.05))
    plate([[4900,1090],[4900,800],[5200,740],[5700,700],[6200,770],[6700,700],[7200,740],[7760,720]], .08, .08, paint('#d3e5f0', axis='x', grain=.05)); plate([[5000,1090],[5060,960],[5500,890],[6100,940],[6700,880],[7300,940],[7760,900]], .16, .08, paint('#c2dced', axis='x', grain=.05))
    for x, y, c in ((4560, 640, .5), (4500, 720, .6), (4590, 780, .5), (4520, 960, .7), (4620, 985, .5), (4480, 580, .45)):
        Q = [(G(x, y, 0)[0] + i / 8 * c, G(x, y, 0)[1] + math.sin(i / 8 * math.pi * 2) * .12) for i in range(-8, 9)]; cut(wide(Q, .05), .06, (0, 0, -.3), paint('#7fd3e6', .2), .012, up=False)
    deck = [p for p in smooth(ROAD, 24) if 4350 < p[0] < 4770]  # the bridge
    for i in range(0, 14): x = 4362 + i * 30; y = road_at(x)[1]; box(.26, 1.5, .1, (*G(x, y, .32), .32), wood('#c98f55' if i % 2 else '#dda866', 'y'), .025)
    for s in (-1, 1):
        rail = [(*G(4362 + i * 30, road_at(4362 + i * 30)[1], .32), 0) for i in range(14)]
        for i in range(0, 14, 3): rod((rail[i][0], rail[i][1] + s * .7, .1), (rail[i][0], rail[i][1] + s * .7, .82), .055, paint('#e2533f')); ball(.075, (rail[i][0], rail[i][1] + s * .7, .85), paint('#ffc52e'))
        tube([(p[0], p[1] + s * .7, .72 - .1 * abs(math.sin(i * math.pi / 3))) for i, p in enumerate(rail)], .03, paint('#f0cf9a', 0))
    def at(x, y, s, f): m = mark(); f(); group((*G(x, y, .16), .16), s=s, since=m)
    def man():
        ball(.34, (0, 0, .28), paint('#ffffff', .2, grain=.03)); ball(.24, (0, 0, .74), paint('#ffffff', .2, grain=.03)); cyl(.2, .05, (0, 0, .92), paint('#3b4a63')); cyl(.14, .22, (0, 0, 1.04), paint('#3b4a63')); ring(.2, .05, (0, 0, .56), paint('#e2533f'))
        rod((0, -.22, .75), (.06, -.46, .73), .045, paint('#ff8a2b'), .005); [ball(.03, (x, -.21, .82), INK()) for x in (-.08, .08)]; [ball(.035, (0, -.34, z), INK()) for z in (.24, .38)]; [rod((s * .3, 0, .4), (s * .58, -.05, .66), .025, wood('#8f5c34')) for s in (-1, 1)]
    def ice(): [(lambda m: group((x, y, 0), (0, a, 15), since=m))((cyl(s * .75, s * 2.1, (0, 0, s), paint(c, .4), s * .15, .02, n=6), mark() - 1)[1]) for x, y, s, a, c in ((-.2, 0, .24, -10, '#7fcdea'), (.12, .08, .33, 5, '#a6e0f3'), (.36, -.04, .19, 14, '#6cc0e4'))]
    def drift(): ball(.34, (-.2, 0, 0), paint('#ffffff', .1, grain=.03), (1.3, 1, .75)); ball(.26, (.24, -.05, 0), paint('#eef7fc', .1, grain=.03), (1.3, 1, .75))
    def fir(): cyl(.07, .2, (0, 0, .1), wood('#8f5c34', 'z')); [(cyl(.34 - i * .08, .34, (0, 0, .32 + i * .21), paint('#3d9c7a' if i % 2 else '#4db38c'), .04, .02), cyl(.2 - i * .05, .1, (0, 0, .45 + i * .21), paint('#ffffff', .1, grain=.03), .05, .02)) for i in range(3)]
    def cane():
        for i in range(6): cyl(.05, .13, (0, 0, .07 + i * .12), paint('#e2533f' if i % 2 else '#fff6e6'), bevel=.01, n=20)
        for i in range(6): a = math.pi * (1 - (i + .5) / 6); m = mark(); cyl(.05, .1, (0, 0, 0), paint('#fff6e6' if i % 2 else '#e2533f'), bevel=.01, n=20); group((.15 + math.cos(a) * .15, 0, .74 + math.sin(a) * .15), (0, 90 - math.degrees(a) + 90, 0), since=m)
    for i, (x, y, s, f) in enumerate([(4840,940,1,drift),(4800,690,.85,ice),(5120,930,1.1,man),(5150,590,.75,fir),(5330,900,1,ice),(5520,920,1.1,cane),(5545,560,.75,ice),(5700,950,1,drift),(5960,900,1.1,fir),(5965,590,.7,drift),(6160,900,1,cane),(6370,880,1.1,ice),(6385,520,.7,fir),(6580,960,1,man),(6800,900,1.1,drift),(6790,570,.75,ice),(7000,920,1,fir),(7190,890,1.1,cane),(7185,560,.7,fir),(7360,950,1,ice),(7600,740,1,drift),(7630,960,1.2,man)]): at(x, y, s, f)
    r = random.Random(9)
    for i in range(34):
        x = 4860 + i * 84; y = [970, 860, 915, 985][i % 4] + (i * 37) % 20
        if any(abs(sx - x) < 190 and sy - 300 < y < sy + 90 for sx, sy in STOPS): continue
        m = mark(); [box(.3, .045, .03, (0, 0, 0), paint(['#7fcdea', '#ffffff', '#a6e0f3'][i % 3], 0), .01, (0, 0, a)) for a in (0, 60, 120)]; group((*G(x, y, .18), .19), s=r.uniform(.7, 1.1), since=m)
def island():
    low = [(-60, 1090)]
    def plate(E, z, t, mat): cut([G(*p, z) for p in smooth(E, 10)] + [G(*p, z) for p in low], t, (0, 0, z - t / 2), mat, .04, up=False)
    plate(EDGE, -.1, .5, paint('#f6dc9c', axis='x', grain=.08)); plate([[x, y + 38] for x, y in EDGE], 0, .14, paint('#86c95b', axis='x', grain=.07))
    plate([[-60,770],[500,700],[1000,760],[1500,690],[2000,700],[2600,900],[3100,760],[3600,690],[4000,730],[4250,790],[4300,900],[4290,1090]], .08, .08, paint('#77bd52', axis='x', grain=.07)); plate([[-60,935],[500,890],[1100,930],[1700,880],[2300,950],[2900,880],[3500,930],[4000,890],[4200,935],[4230,1000],[4230,1090]], .16, .08, paint('#63ab48', axis='x', grain=.07))
    def pond(x, y, a, b):
        for k, z, c in ((1.1, .11, '#f6dc9c'), (1, .13, '#1b86a8'), (.93, .15, '#2ba9c8')): cut([(math.cos(i / 48 * 2 * math.pi) * a / 100 * k, math.sin(i / 48 * 2 * math.pi) * b / 50 * k) for i in range(48)], .1, (*G(x, y, z), z), paint(c, axis='x', grain=.06), .03, up=False)
    pond(330, 715, 240, 66); pond(2520, 745, 235, 68)
    P = [G(*p, .2) for p in smooth(ROAD, 12)]; cut(wide(P, .42), .12, (0, 0, .17), paint('#c9985a', axis='x'), .03, up=False); cut(wide(P, .36), .12, (0, 0, .21), paint('#f4d99f', axis='x', grain=.08), .03, up=False)
    snow_island(P)
    d = 0
    for a, b in zip(P, P[1:]):
        d += math.dist(a, b)
        if d > .55: d = 0; cyl(.06, .04, (*b, .275), paint('#fff4d2'), bevel=.015, n=20)
    for x, y in STOPS: g = road_at(x + 112); cyl(.78, .1, (*G(*g, .3), .26), paint('#c9985a' if x < 4500 else '#5d9cc4')); cyl(.7, .1, (*G(*g, .3), .32), paint('#ffeabb' if x < 4500 else '#ffffff'), bevel=.04)
    rnd = random.Random(4)
    def bush(x, y, s):
        m = mark()
        for dx, dy, r, c in ((-.26, 0, .24, '#4fa84c'), (.25, .02, .22, '#3f9443'), (0, .08, .3, '#66bd58')): ball(r, (dx, dy, r * .8), paint(c), (1, 1, .95))
        for dx, dz, c in ((-.16, .32, '#ff8cc0'), (.1, .46, '#ffffff'), (.28, .28, '#ffc52e')): ball(.05, (dx, -.18, dz), paint(c))
        group((*G(x, y, .16), .16), s=s, since=m)
    def rock(x, y, s): m = mark(); ball(.28, (0, 0, .1), paint('#a9b6bb'), (1.2, .9, .9)); ball(.17, (.32, -.08, .06), paint('#8f9fa6')); group((*G(x, y, .16), .16), s=s, since=m)
    def flower(x, y, c):
        m = mark(); rod((0, 0, 0), (0, 0, .22), .02, paint('#3f9443')); 
        for i in range(5): a = i * 72; ball(.065, (math.sin(rad(a)) * .085, 0, .3 + math.cos(rad(a)) * .085), paint(c), (1, .45, 1))
        ball(.045, (0, -.03, .3), paint('#ffc52e')); group((*G(x, y, .16), .16), s=rnd.uniform(.9, 1.25), since=m)
    for i, (x, y, s) in enumerate([(160,960,1),(560,900,1.1),(980,880,.9),(1010,535,.75),(1420,930,1.2),(1450,555,.75),(1880,880,1),(2260,660,.8),(2290,980,1),(2760,870,1.1),(3180,585,.75),(3180,910,1),(3560,890,1.1),(3575,560,.75),(3960,870,1),(3985,555,.65),(4300,970,1.1)]): (rock if i % 4 == 2 else bush)(x, y, s)
    for i in range(52):
        x = 70 + i * 84; y = [905, 560, 945, 985][i % 4] + (i * 37) % 28
        if x > 4300 or y < 650 and (x < 620 or 2280 < x < 3180) or any(abs(sx - x) < 175 and sy - 300 < y < sy + 70 for sx, sy in STOPS): continue
        flower(x, y, ['#ff8cc0', '#fff6e6', '#ff7a2f', '#b79af5'][i % 4])
# drawn in eight slices, so slices outside the screen can be skipped
def _isl(i): RENDER[f'island{i}'] = lambda: (island(), shoot(f'island{i}', (i * 550, 400, 550, 600), 1.4, ground=False, samples=32))
for _i in range(14): _isl(_i)

# ---------- things for the trails and games ----------
def _stone(k, rim, top):
    def f(): cyl(.56, .22, (0, 0, .11), paint(rim), bevel=.05); cyl(.45, .08, (0, 0, .23), paint(top, axis='x', grain=.07), bevel=.03); shoot('stone_' + k, (-70, -66, 150, 132), 1.7, 58)
    RENDER['stone_' + k] = f
_stone('done', '#e09a1c', '#ffd34d'); _stone('open', '#c9531a', '#ff8a3c'); _stone('shut', '#8f9ea5', '#bcc8cd')
def _star(k, c): RENDER['star_' + k] = lambda: (cut(smooth(star5(1, .56), 5, True), .3, (0, 0, 0), paint(c, .5, grain=.07), .1), shoot('star_' + k, (-105, -108, 210, 205), .9, 8, ground=False))
_star('on', '#ffc52e'); _star('off', '#c9d3d6')
@pic
def boat_top():
    hull = smooth([(0, .95), (.3, .5), (.4, 0), (.36, -.6), (.2, -.78), (-.2, -.78), (-.36, -.6), (-.4, 0), (-.3, .5)], 6, True)
    cut(hull, .3, (0, 0, .15), paint('#fff6e6', axis='y'), .07, up=False); cut([(x * .8, y * .82) for x, y in hull], .1, (0, 0, .31), paint('#ff7a2f', axis='y'), .03, up=False)
    box(.42, .5, .26, (0, -.12, .46), paint('#fff6e6', axis='y'), .06); box(.34, .12, .06, (0, .12, .56), paint('#1f7fa0'), .02); cyl(.13, .3, (0, -.2, .66), paint('#1d3f4d'), .11); cyl(.075, .04, (0, -.2, .82), paint('#ffc52e'), bevel=.01); ball(.06, (0, .62, .36), paint('#ffc52e'))
    shoot('boat_top', (-60, -110, 120, 220), 2, 90)
def _board(k, cols, extra):
    def f():
        rnd = random.Random(7); y = 5.4; i = 0; box(20, 14, .1, (0, 0, -.4), paint(cols[1], 0))
        while y > -5.6:
            h = 1.3; off = rnd.uniform(-3, 3)
            for x0, x1 in ((-9, off), (off, 9)): box(x1 - x0 - .03, h - .035, .3, ((x0 + x1) / 2, y - h / 2, -.15 + rnd.uniform(-.012, .012)), paint(cols[(i + (x0 > -9)) % len(cols)], 0, axis='x', grain=.07), .03)
            y -= h; i += 1
        extra(); shoot('board_' + k, (-700, -525, 1400, 1050), 1, 90, ground=False, samples=32)
    RENDER['board_' + k] = f
def _waves():
    for x, y, c in ((-5.2, 3.6, 1.2), (3.4, 4.1, 1), (5.4, .9, 1.1), (-3.3, -.4, 1), (-5.6, -3.2, 1), (1.6, -2.2, 1.2), (4.6, -4.0, 1), (.2, 2.0, .9)):
        P = [(x + i / 8 * c, y + math.sin(i / 8 * math.pi * 2) * .09) for i in range(-10, 11)]; cut(wide(P, .045), .05, (0, 0, .0), paint('#5fc6da', .2), .012, up=False)
def _pegs():
    for i in range(-7, 8):
        for j in range(-5, 6): cyl(.05, .04, (i * 1.0, j * 1.0, .0), paint('#cbb3ea', 0), bevel=.012, n=20)
def _rivets():
    for R in (2.6, 4.9): ring(R, .06, (0, 0, .0), paint('#d99a3a', .3))
    for i in range(24): a = i * math.pi / 12; cyl(.11, .1, (math.cos(a) * 3.75, math.sin(a) * 3.75, .03), paint('#e7b04c'), bevel=.03, n=24)
def _daisies():
    r = random.Random(3)
    for _ in range(26):
        x, y, c = r.uniform(-6.8, 6.8), r.uniform(-5, 5), r.choice(['#ffffff', '#ff8cc0', '#ffc52e'])
        for k in range(5): cyl(.075, .05, (x + math.cos(k * 1.257) * .1, y + math.sin(k * 1.257) * .1, .02), paint(c), bevel=.015, n=18)
        cyl(.06, .08, (x, y, .03), paint('#ff9d2e'), bevel=.015, n=18)
_board('bay', ['#2199b6', '#1f92b0', '#259fbb'], _waves); _board('cave', ['#5a3f7d', '#543a76', '#604585'], _pegs); _board('vault', ['#8c2a50', '#85264b', '#942f57'], _rivets); _board('camp', ['#7cc457', '#76bd52', '#82ca5d'], _daisies)
GP = {'and': [(-.44, -.28), (.04, -.28)] + [(.04 + .28 * math.cos(a), .28 * math.sin(a)) for a in [(-90 + i * 12) * math.pi / 180 for i in range(1, 15)]] + [(.04, .28), (-.44, .28)],
      'or': smooth([(-.44, -.28), (-.1, -.28), (.18, -.2), (.44, 0), (.18, .2), (-.1, .28), (-.44, .28)], 6)[:] + [(-.36, .14), (-.34, 0), (-.36, -.14)], 'not': [(-.4, -.28), (.26, 0), (-.4, .28)]}
GP['xor'] = [(x + .04, y) for x, y in GP['or']]
def _gate(k, c):
    def f():
        cut(GP[k], .2, (0, 0, .1), paint(c, .6, axis='x', grain=.07), .045, up=False)
        if k == 'xor': cut(wide(smooth([(-.44, -.28), (-.36, -.1), (-.36, .1), (-.44, .28)], 6), .035), .2, (-.02, 0, .1), paint(c, .6, axis='x'), .03, up=False)
        if k == 'not': cyl(.085, .2, (.34, 0, .1), paint(c), bevel=.03)
        shoot('gate_' + k, (-56, -40, 116, 84), 2.4, 90)
    RENDER['gate_' + k] = f
for _k, _c in (('and', '#6fc6fa'), ('or', '#93dd80'), ('xor', '#ff97bf'), ('not', '#ffac6c')): _gate(_k, _c)
def _lamp(on):
    def f():
        turned([(0, .84), (.17, .8), (.27, .66), (.28, .5), (.2, .32), (.13, .2), (.12, .12)], (0, 0, 0), paint('#ffdf5c' if on else '#a893bd', 0, .18, grain=.02, glow=.55 if on else 0)); 
        for i in range(3): cyl(.135 - i * .015, .06, (0, 0, .1 - i * .065), paint('#d9a566' if i % 2 else '#b57a45'), bevel=.02)
        shoot('lamp_on' if on else 'lamp_off', (-42, -90, 84, 104), 2.4, 6, ground=False)
    RENDER['lamp_on' if on else 'lamp_off'] = f
_lamp(True); _lamp(False)
def _switch(on):
    def f():
        box(.56, .7, .16, (0, 0, .08), paint('#ffc52e' if on else '#e6dcee'), .06); m = mark(); box(.36, .17, .05, (0, -.13, .17), paint('#3a2a4d', 0), .02); ball(.105, (.09 if on else -.09, -.13, .22), paint('#fff6e6' if not on else '#ff7a2f')); shoot('switch_on' if on else 'switch_off', (-36, -44, 76, 90), 2.4, 90)
    RENDER['switch_on' if on else 'switch_off'] = f
_switch(True); _switch(False)

# ---------- prizes for the camp, one for each place ----------
PV = (-90, -150, 185, 185)
def prize(f): RENDER['prize_' + f.__name__[2:]] = lambda: (f(), shoot('prize_' + f.__name__[2:], PV, 1.5, 24)); return f
@prize
def p_harbour():
    m = mark(); ring(.46, .07, (0, 0, 0), paint('#a8623a'), (90, 0, 0)); cyl(.15, .16, (0, 0, 0), paint('#ffc52e'), rot=(90, 0, 0))
    for i in range(8): a = i * math.pi / 4; rod((0, 0, 0), (math.cos(a) * .72, 0, math.sin(a) * .72), .04, wood('#c98f55', 'z')); ball(.065, (math.cos(a) * .72, 0, math.sin(a) * .72), paint('#d43d50'))
    group((0, 0, .85), since=m); box(.9, .4, .12, (0, 0, .06), paint('#1f7fa0')); box(.14, .14, .8, (0, .14, .45), wood('#b57a45', 'z'))
@prize
def p_lantern():
    cyl(.34, .1, (0, 0, .05), paint('#7d55c7')); cyl(.28, .1, (0, 0, .14), paint('#a594c9')); cyl(.24, .62, (0, 0, .5), paint('#ffdf5c', 0, .2, glow=.9), bevel=.05)
    for i in range(4): a = i * math.pi / 2 + .5; rod((math.cos(a) * .27, math.sin(a) * .27, .16), (math.cos(a) * .27, math.sin(a) * .27, .84), .03, paint('#7d55c7'))
    cyl(.34, .12, (0, 0, .86), paint('#7d55c7')); cyl(.28, .26, (0, 0, 1.04), paint('#a594c9'), .08); ring(.16, .028, (0, 0, 1.28), paint('#ffc52e'), (90, 0, 0))
@prize
def p_temple():
    cyl(.44, .62, (0, 0, .36), paint('#e2533f'), .5, .03); cyl(.53, .1, (0, 0, .7), paint('#ffc52e')); cyl(.46, .06, (0, 0, .75), paint('#fff6e6')); cyl(.48, .1, (0, 0, .06), paint('#ffc52e'))
    for i in range(12): a = i * math.pi / 6; b = a + math.pi / 12; rod((math.cos(a) * .47, math.sin(a) * .47, .1), (math.cos(b) * .52, math.sin(b) * .52, .66), .016, paint('#fff6e6')); rod((math.cos(b) * .52, math.sin(b) * .52, .66), (math.cos(b + math.pi / 12) * .47, math.sin(b + math.pi / 12) * .47, .1), .016, paint('#fff6e6'))
    for s in (-1, 1): rod((s * .35, -.12, .84), (-s * .25, -.05, 1.2), .03, wood('#dda866', 'z')); ball(.08, (-s * .27, -.05, 1.23), paint('#1f7fa0'))
@prize
def p_lighthouse():
    for a in (90, 210, 330): rod((0, 0, .72), (math.cos(rad(a)) * .42, math.sin(rad(a)) * .42, 0), .035, wood('#b57a45', 'z'))
    m = mark(); cyl(.12, .55, (0, 0, -.2), paint('#1f7fa0'), .14); cyl(.16, .5, (0, 0, .28), paint('#2ba9c8'), .18); cyl(.2, .1, (0, 0, .56), paint('#ffc52e')); cyl(.15, .1, (0, 0, .03), paint('#ffc52e')); cyl(.1, .1, (0, 0, -.5), paint('#ffc52e')); group((0, 0, .9), (0, 58, -18), since=m)
@prize
def p_castle():
    rod((-.36, 0, 0), (-.36, 0, 1.5), .045, wood('#c98f55', 'z')); ball(.08, (-.36, 0, 1.53), paint('#ffc52e')); cyl(.28, .1, (-.36, 0, .05), paint('#aebccb'))
    cut([(0, 0), (.78, 0), (.78, -.72), (.39, -.54), (0, -.72)], .06, (-.33, 0, 1.44), paint('#7d55c7', axis='z'), .02); cut(star5(.2, .09), .05, (.06, -.05, 1.12), paint('#ffc52e'), .015)
@prize
def p_ship():
    m = mark(); rod((0, 0, 0), (0, 0, .95), .065, paint('#4f7f95')); ring(.13, .035, (0, 0, 1.06), paint('#ffc52e'), (90, 0, 0)); rod((-.28, 0, .8), (.28, 0, .8), .05, paint('#4f7f95')); a = [(math.cos(rad(t)) * .46, 0, .42 + math.sin(rad(t)) * .42) for t in range(200, 341, 14)]; tube(a, .065, paint('#4f7f95'))
    for s in (-1, 1): cut([(-.13, -.08), (.13, -.08), (0, .17)], .09, (s * .44, 0, .32), paint('#4f7f95'), .02, (0, s * -14, 0))
    group((0, 0, .1), (0, 10, 0), since=m); tube([(.05, -.05, 1.12), (.35, -.1, .95), (.3, -.2, .5), (.5, -.2, .2), (.3, -.35, .05), (-.1, -.3, .05), (-.3, -.35, .04)], .035, paint('#f0cf9a', 0)); box(.8, .5, .1, (0, 0, .05), wood('#c98f55'))
@prize
def p_whirl():
    b = smooth([(0, 1.42), (.2, 1.15), (.29, .7), (.25, .25), (.1, 0), (-.1, 0), (-.25, .25), (-.29, .7), (-.2, 1.15)], 6, True); m = mark(); cut(b, .09, (0, 0, 0), paint('#2ba9c8'), .035); cut([(-.055, .12), (.055, .12), (.055, 1.22), (-.055, 1.22)], .04, (0, -.04, 0), paint('#fff6e6', axis='z'), .01); box(.5, .03, .12, (0, -.04, .55), paint('#ff7a2f', axis='x'), .008); box(.52, .03, .07, (0, -.04, .72), paint('#ffc52e', axis='x'), .008); group((0, .05, .03), (0, 9, 0), since=m); ball(.35, (0, .05, 0), paint('#f6dc9c'), (1.4, 1, .45))
@prize
def p_mill():
    rod((0, .04, 0), (0, .04, 1.0), .035, wood('#c98f55', 'z')); cyl(.3, .12, (0, 0, .06), paint('#d8622a')); m = mark()
    for i, c in enumerate(('#e2533f', '#ffc52e', '#2fa65a', '#3f97e8')): cut([(0, 0), (.05, .5), (.42, .42), (.3, .12)], .06, (0, 0, 0), paint(c), .018, (0, i * 90, 0))
    ball(.09, (0, -.06, 0), paint('#fff6e6')); group((0, 0, 1.0), since=m)
@prize
def p_volcano():
    for i in range(9): a = i * 2 * math.pi / 9; ball(.13, (math.cos(a) * .5, math.sin(a) * .5, .06), paint('#a9b6bb'), (1.1, 1, .85))
    for a in (20, 80, 140): m = mark(); rod((-.42, 0, .12), (.42, 0, .2), .075, wood('#a8683c')); group((0, 0, 0), (0, 0, a), since=m)
    for x, y, h, c in ((0, .08, 1.0, '#ff6a2b'), (-.17, -.02, .74, '#ff8a2b'), (.17, -.04, .8, '#ff8a2b'), (0, -.16, .55, '#ffd23c')): turned([(0, 0), (h * .2, h * .16), (h * .21, h * .36), (h * .1, h * .7), (0, h)], (x, y, .16), paint(c, .3, glow=.35))
@pic
def tent():
    for i in range(6):
        x = -1.05 + i * .42; cut([(-1.05, 0), (1.05, 0), (0, 1.5)] if i else [(-1.05, 0), (-.34, 0), (0, 1.0), (.34, 0), (1.05, 0), (0, 1.5)], .4, (0, x + .4, 0), paint('#12a08d' if i % 2 else '#fff6e6', 0, axis='z'), .03)
    rod((0, -.9, 1.45), (0, -.9, 1.95), .03, wood('#b57a45', 'z')); cut([(0, 0), (.42, -.14), (0, -.28)], .03, (.02, -.9, 1.93), paint('#ff7a2f'), .01)
    for s in (-1, 1): m = mark(); cyl(.15, .9, (0, 0, .15), wood('#c98f55'), rot=(0, 90, 0)); group((s * 1.55, -.7, 0), (0, 0, s * 24), since=m)
    shoot('tent', (-215, -215, 430, 285), 1.4, 28)
@pic
def pad(): cyl(.8, .1, (0, 0, .05), paint('#c9985a')); cyl(.72, .1, (0, 0, .1), paint('#f8e2ac'), bevel=.04); shoot('pad', (-90, -50, 185, 105), 1.4, 28)
@pic
def icon():
    cut([(-3, -3), (3, -3), (3, 3), (-3, 3)], .2, (0, 2, 1.0), paint('#2ba9c8', axis='x', grain=.07), .05); m = mark(); juno(arm=(18, -150), mouth=1); group((0, 0, -.02), since=m); shoot('icon', (-64, -186, 128, 128), 4, 10, ground=False)

# ---------- opening ----------
@pic
def cloud3():
    pts = bumps([(-.95, .18, .3, 270, 110), (-.45, .5, .42, 190, 70), (.2, .62, .5, 150, 30), (.85, .32, .38, 100, -90)]); cut(pts, .16, (0, 0, 0), paint('#ffffff', .5, axis='x', grain=.04), .05); cut([(x * .8, z * .72 + .04) for x, z in pts], .1, (0, -.12, 0), paint('#eef7fc', .5, axis='x', grain=.03), .03); shoot('cloud3', (-135, -125, 270, 140), 1.8, 8, ground=False)
@pic
def play():
    cyl(1, .3, (0, .1, 0), paint('#c9520f'), rot=(90, 0, 0), bevel=.08); cyl(.86, .2, (0, -.08, 0), paint('#ff8a3c', axis='x', grain=.08), rot=(90, 0, 0), bevel=.07); cut(smooth([(-.26, -.44), (.5, 0), (-.26, .44)], 1, True), .16, (.02, -.2, 0), paint('#fff8ea', axis='x'), .05); shoot('play', (-108, -108, 216, 216), 2, 10, ground=False)
@pic
def title():
    from shapely.geometry import LineString; from shapely.ops import unary_union
    arc = lambda x, z, rx, rz, a, b, n=14: [(x + rx * math.cos(rad(a + (b - a) * i / n)), z + rz * math.sin(rad(a + (b - a) * i / n))) for i in range(n + 1)]
    L = {'V': [[(-.34, .5), (0, -.5), (.34, .5)]], 'J': [[(.22, .5), (.22, -.2)] + arc(-.04, -.2, .26, .3, 0, -160)], 'C': [arc(.04, 0, .38, .5, 48, 312, 22)], 'O': [arc(0, 0, .4, .5, 0, 340, 26) + [(.4, 0)]], 'D': [[(-.28, -.5), (-.28, .5)] + arc(-.12, 0, .42, .5, 90, -90, 18) + [(-.28, -.5)]], 'E': [[(.28, .5), (-.26, .5), (-.26, -.5), (.28, -.5)], [(-.26, 0), (.18, 0)]], 'R': [[(-.28, -.5), (-.28, .5)] + arc(.04, .24, .26, .26, 90, -90, 12) + [(-.28, -.02)], [(0, -.02), (.32, -.5)]], 'N': [[(-.3, -.5), (-.3, .5), (.3, -.5), (.3, .5)]]}
    cols = ['#e2533f', '#ffb51f', '#2fa65a', '#2b86d6', '#8a5bd8', '#ff7a2f']; i = 0; rnd = random.Random(5)
    for row, (word, z, s) in enumerate((('VJ CODE', .78, 1.0), ('CORNER', -.62, 1.0))):
        w = 1.05 * s; x = -(len(word) - 1) / 2 * w
        for c in word:
            if c != ' ':
                m = mark()
                g = unary_union([LineString(st).buffer(.15, 6) for st in L[c]]); g = g.simplify(.004); cut(list(g.exterior.coords)[:-1], .3, (0, 0, 0), paint(cols[i % 6], .5, axis='x', grain=.09), .05, holes=[list(q.coords)[:-1] for q in g.interiors])
                group((x, 0, z), (0, rnd.uniform(-7, 7), 0), s, m); i += 1
            x += w
    shoot('title', (-370, -160, 740, 320), 1.6, 8, ground=False)

# ---------- the second island ----------
def penguin(hat='#e2533f', wing=(24, -24), spin=0, scale=1, beak=True):
    """A turned peg penguin that looks to -y, with a bobble hat."""
    navy, white, org = paint('#33415f', .35), paint('#ffffff', .2, grain=.03), paint('#ff9d2e'); m = mark()
    for s in (-1, 1): ball(.17, (s * .17, -.1, .05), org, (1, 1.35, .4))
    turned([(0, 0), (.24, 0), (.4, .1), (.45, .32), (.42, .6), (.36, .82), (.36, 1.0), (.33, 1.18), (.2, 1.31), (0, 1.35)], (0, 0, .06), navy); ball(.35, (0, -.17, .46), white, (.95, .86, 1.16)); 
    for s in (-1, 1): ball(.17, (s * .13, -.25, 1.06), white, (1, .72, 1.05)); ball(.055, (s * .13, -.375, 1.1), INK()); ball(.02, (s * .13 - .02, -.42, 1.13), white)
    m2 = mark(); cyl(.1, .24, (0, 0, .12), org, .015, .01, n=24); group((0, -.34, .98), (96, 0, 0), (1.25, .75, 1), m2)
    for s, a in ((-1, wing[0]), (1, wing[1])): m2 = mark(); ball(.3, (0, 0, -.28), navy, (.28, .62, 1.05)); group((s * .39, 0, .86), (0, a, 0), since=m2)
    ring(.35, .075, (0, 0, 1.27), white, (-6, 0, 0)); turned([(.36, 0), (.35, .1), (.27, .25), (.12, .35), (0, .37)], (0, 0, 1.28), paint(hat), (-6, 0, 0)); ball(.1, (0, .04, 1.7), white)
    group((0, 0, 0), (0, 0, spin), scale, m)
def igloo(s=1, loc=(0, 0, 0), door='#2b4c6b', rot=0):
    m = mark(); turned([(.8, 0), (.8, .12), (.72, .42), (.5, .68), (.24, .8), (0, .83)], (0, 0, 0), paint('#f7fcff', .3, axis='x', grain=.04))
    for z, r in ((.2, .795), (.43, .715), (.63, .55)): ring(r, .018, (0, 0, z), paint('#a9d9ec', 0))
    for i in range(9): a = i * 40; [rod((r1 * math.cos(rad(a + o)), r1 * math.sin(rad(a + o)), z1), (r2 * math.cos(rad(a + o)), r2 * math.sin(rad(a + o)), z2), .014, paint('#a9d9ec', 0)) for r1, z1, r2, z2, o in ((.81, .0, .8, .2, 0), (.795, .2, .72, .43, 20), (.71, .43, .56, .63, 0))]
    arch = lambda w: [(-w, 0), (w, 0)] + [(w * math.cos(i * math.pi / 10), .22 + w * math.sin(i * math.pi / 10)) for i in range(11)]
    cut(arch(.36), .5, (0, -.75, 0), paint('#dff2fa', .3, grain=.04), .04); cut(arch(.25), .06, (0, -1.0, 0), paint(door, 0), .01); group(loc, (0, 0, rot), s, m)
def crate(w=.6, loc=(0, 0, 0), rot=(0, 0, 0), col='#d9a566', rim='#a8683c'):
    m = mark(); box(w * .94, w * .94, w * .94, (0, 0, w / 2), paint(col, .3, axis='x', grain=.18), .02)
    for x in (-1, 1):
        for z in (.09, .91): box(w, w * .13, w * .16, (0, x * w * .45, w * z), paint(rim, axis='x'), .015); box(w * .13, w, w * .16, (x * w * .45, 0, w * z), paint(rim, axis='y'), .015)
        for y in (-1, 1): box(w * .16, w * .16, w, (x * w * .45, y * w * .45, w / 2), paint(rim, axis='z'), .015)
    group(loc, rot, since=m)
def fish(loc, rot=(0, 0, 0), s=1, col='#ff7a5c'):
    m = mark(); cut(smooth([(-.42, 0), (-.2, .19), (.12, .2), (.42, 0), (.12, -.2), (-.2, -.19)], 6, True), .12, (0, 0, 0), paint(col), .04); cut([(-.3, 0), (-.62, .24), (-.55, 0), (-.62, -.24)], .09, (0, 0, 0), paint('#ffc52e'), .03); ball(.045, (.2, -.07, .05), INK()); group(loc, rot, s, m)
@pic
def penguinbay():
    cyl(1.38, .16, (0, .1, .02), paint('#8fd3ea')); cyl(1.28, .16, (0, .1, .1), paint('#f7fcff', .3, grain=.03)); igloo(1.02, (-.42, .45, .17), rot=-14)
    m = mark(); penguin(spin=16); group((.62, -.35, .17), s=.92, since=m); rod((1.05, .25, .15), (1.05, .25, 1.5), .045, wood('#b57a45', 'z')); box(.85, .07, .46, (1.02, .19, 1.45), wood('#dda866'), .03, (0, 4, 0)); fish((1.04, .13, 1.45), s=.62)
    shoot('penguinbay', (-150, -250, 300, 300))
@pic
def crane():
    for i in range(6): box(.42, 1.3, .12, (-1.08 + i * .43, 0, .3), wood('#c98f55' if i % 2 else '#dda866', 'y'), .02)
    for x in (-1.15, 0, 1.15): [cyl(.08, .4, (x, y, .14), wood('#8f5c34', 'z')) for y in (-.5, .5)]
    y1 = paint('#ffc52e'); box(.62, .62, .2, (-.55, .15, .46), paint('#3f86b8'), .04)
    for x in (-.77, -.33): [rod((x, y, .5), (x, y, 2.05), .05, y1) for y in (-.07, .37)]
    for i in range(4): z = .62 + i * .36; [rod((-.77 if i % 2 else -.33, y, z), (-.33 if i % 2 else -.77, y, z + .36), .032, y1) for y in (-.07, .37)]
    box(.62, .6, .5, (-.55, .15, 2.2), paint('#e2533f'), .05); box(.3, .04, .24, (-.5, -.16, 2.25), paint('#a8e4f4', 0, .15), .02); cut([(-1.15, 0), (1.55, 0), (1.5, .12), (-.4, .36), (-1.15, .2)], .16, (-.4, .15, 2.45), y1, .03); box(.36, .3, .4, (-1.35, .15, 2.4), paint('#5b6b7c'), .04)
    rod((.92, .15, 2.5), (.92, .15, 1.62), .018, INK()); ring(.07, .025, (.92, .15, 1.58), paint('#5b6b7c'), (90, 0, 0)); [rod((.92, .15, 1.55), (.92 + s * .24, .15, 1.36), .014, INK()) for s in (-1, 1)]; crate(.56, (.92, .15, .82))
    crate(.5, (.2, -.35, .36), (0, 0, 8)); crate(.5, (.78, -.42, .36), (0, 0, -6), '#8fc7e0', '#3f86b8'); shoot('crane', (-175, -270, 330, 325))
def robot(s=1, loc=(0, 0, 0), rot=(0, 0, 0), wave=True):
    m = mark(); b, d, y = paint('#58b6d6'), paint('#2f6d8c'), paint('#ffc52e')
    for x in (-.2, .2): cyl(.09, .34, (x, 0, .22), d); box(.26, .38, .14, (x, -.05, .07), paint('#e2533f'), .04)
    box(.82, .56, .74, (0, 0, .74), b, .07); box(.5, .05, .36, (0, -.29, .76), paint('#fff6e6'), .03); [ball(.055, (-.14 + i * .14, -.33, .84), paint(c, 0, glow=.3)) for i, c in enumerate(('#e2533f', '#ffc52e', '#4bbd5c'))]; box(.34, .03, .06, (0, -.325, .67), d, .01)
    cyl(.12, .12, (0, 0, 1.16), d); box(.7, .5, .5, (0, 0, 1.44), b, .08); [(cyl(.12, .05, (x, -.26, 1.48), paint('#fff6e6'), rot=(90, 0, 0), bevel=.015), ball(.065, (x, -.29, 1.48), INK())) for x in (-.16, .16)]; box(.3, .04, .05, (0, -.26, 1.28), d, .01)
    rod((0, 0, 1.68), (0, 0, 1.9), .025, d); ball(.075, (0, 0, 1.93), paint('#e2533f', 0, glow=.4)); [cyl(.09, .1, (x * .4, 0, 1.46), y, rot=(0, 90, 0)) for x in (-1, 1)]
    for x, a in ((-1, 14), (1, -140 if wave else -14)): k = mark(); ball(.11, (0, 0, 0), y); rod((0, 0, 0), (0, 0, -.42), .065, d); ring(.11, .045, (0, 0, -.52), y, (90, 0, 0)); group((x * .5, 0, 1.0), (0, a, 0), since=k)
    group(loc, rot, s, m)
@pic
def workshop():
    box(1.7, 1.1, 1.05, (-.4, .3, .52), paint('#b4553f', axis='x'), .035); [box(1.72, 1.12, .03, (-.4, .3, z), paint('#8f3f2e', 0), .01) for z in (.35, .7)]
    for i in range(3): cut([(-.3, 0), (.3, 0), (.3, .42), (-.3, .14)], 1.16, (-.97 + i * .57, .3, 1.04), paint('#ffffff' if i % 2 else '#eef7fc', .2, axis='y', grain=.03), .03)
    cut([(-.34, 0), (.34, 0), (.34, .74), (-.34, .74)], .06, (-.72, -.28, 0), paint('#3a2a4d', 0), .015); box(.4, .05, .34, (.08, -.28, .66), paint('#ffe27a', 0, .3, glow=.8), .02); cyl(.13, .7, (-1.0, .5, 1.6), paint('#8f9ea5')); cyl(.17, .1, (-1.0, .5, 1.97), paint('#5b6b7c'))
    teeth = [(math.cos(i * math.pi / 24) * (.34 if i % 6 < 3 else .26), math.sin(i * math.pi / 24) * (.34 if i % 6 < 3 else .26)) for i in range(48)]; cut(teeth, .08, (-.72, -.32, 1.04), paint('#ffc52e'), .015); cyl(.09, .1, (-.72, -.35, 1.04), paint('#a8683c'), rot=(90, 0, 0))
    robot(1.08, (.82, -.38, 0), (0, 0, -12)); shoot('workshop', (-150, -245, 300, 300))
@pic
def icevillage():
    igloo(.72, (-.85, .5, 0), rot=-10); igloo(.62, (.8, .85, 0), '#7d3f5b', 8); igloo(.78, (.55, -.42, 0), '#2f6d5c', 10)
    for a, b in (((-.45, -.2), (.0, -.45)), ((-.2, .75), (.3, .95)), ((.95, .2), (.9, .0))):
        n = 5; [box(.14, .3, .05, (a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n, .08), wood('#c98f55' if i % 2 else '#dda866', 'y'), .012, (0, 0, math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])))) for i in range(n + 1)]
    rod((-.95, -.65, 0), (-.95, -.65, 1.25), .05, wood('#b57a45', 'z')); [cut([(-.3 * s, -.1), (.22 * s, -.1), (.36 * s, 0), (.22 * s, .1), (-.3 * s, .1)][::s], .06, (-.95 + .1 * s, -.7, z), paint(c), .015) for s, z, c in ((1, 1.1, '#ffc52e'), (-1, .84, '#ff8a3c'))]
    for i, c in enumerate(('#e2533f', '#ffc52e', '#4bbd5c', '#3f97e8', '#ff8cc0')): x = -.6 + i * .3; cut([(-.1, 0), (.1, 0), (0, -.2)], .025, (x, .55, 1.42 - .12 * math.sin((i + .5) / 5 * math.pi)), paint(c), .006)
    tube([(-.8, .55, 1.42), (0, .55, 1.26), (.75, .55, 1.42)], .012, INK()); [rod((x, .6, 0), (x, .6, 1.45), .03, wood('#b57a45', 'z')) for x in (-.8, .75)]; shoot('icevillage', (-150, -230, 300, 300))
@pic
def garage():
    box(1.6, 1.0, 1.0, (-.35, .35, .5), paint('#4f8fb5', axis='x'), .035); cut([(-1.0, 0), (1.0, 0), (0, .66)], 1.2, (-.35, .35, 1.0), paint('#f7fcff', .3, axis='y', grain=.03), .05); cut([(-.72, .04), (.72, .04), (0, .5)], .05, (-.35, -.27, 1.0), paint('#ffc52e'), .015)
    cut([(-.55, 0), (.55, 0), (.55, .82), (-.55, .82)], .06, (-.35, -.18, 0), paint('#26384f', 0), .015); m = mark(); w = paint('#c4d0d6'); cut([(-.045, -.3), (.045, -.3), (.045, .16), (-.045, .16)], .05, (0, 0, 0), w, .012); cut([(-.14, .34), (-.14, .18), (-.07, .11), (.07, .11), (.14, .18), (.14, .34), (.06, .3), (.06, .22), (-.06, .22), (-.06, .3)], .05, (0, 0, 0), w, .012); group((-.35, -.32, 1.22), (0, 38, 0), .72, m)
    [box(.09, .7, .3, (x, -.62, .15), wood('#a8683c', 'z'), .02) for x in (.05, .75)]; sailboat(1.12, (.42, -.62, .28), (0, 0, -5), '#e2533f'); box(.24, .03, .1, (.12, -.86, .46), paint('#f0cf9a', 0), .01, (0, 12, 0)); [cyl(.13, .24, (x, -.75, .12), paint('#eef3f5')) for x in (-1.0,)]; cyl(.11, .03, (-1.0, -.75, .245), paint('#4bbd5c', 0)); shoot('garage', (-150, -245, 300, 300))
@pic
def observatory():
    cyl(.95, .16, (0, 0, .08), paint('#a9c7da')); cyl(.8, .95, (0, 0, .6), paint('#f3ead8'), .76, .04); ring(.79, .05, (0, 0, 1.08), paint('#7d55c7'))
    ball(.78, (0, 0, 1.08), paint('#5b62c4', .4), (1, 1, .92)); m = mark(); box(.34, .1, .85, (0, -.7, .45), paint('#231f45', 0), .03, (-28, 0, 0)); group((0, 0, 1.08), (0, 0, 16), since=m)
    m = mark(); cyl(.15, .7, (0, 0, .1), paint('#fff6e6'), .15); cyl(.19, .5, (0, 0, .6), paint('#ffc52e'), .21); cyl(.23, .1, (0, 0, .88), paint('#e2533f')); cyl(.17, .03, (0, 0, .945), paint('#8fdcf0', 0, .1), bevel=.01); group((.1, -.45, 1.5), (42, 0, 16), since=m)
    cut([(-.2, 0), (.2, 0), (.2, .42), (0, .58), (-.2, .42)], .08, (0, -.8, .16), paint('#7d55c7'), .02); [cut(star5(s, s * .45), .05, (x, y, z), paint('#ffc52e'), .014) for x, y, z, s in ((-.5, -.66, .82, .13), (.5, -.66, .78, .13))]; [box(.5, .22, .1, (0, -1.0 + i * .12, .05 + i * .08), paint('#d5e6f0'), .02) for i in range(2)]
    [ball(.3, (x, y, .02), paint('#ffffff', .1, grain=.03), (1.4, 1, .6)) for x, y in ((-1.0, -.4), (1.0, -.3))]; shoot('observatory', (-150, -270, 300, 325))
@pic
def icepalace():
    a, b, p = paint('#9adcf2', .5), paint('#c4ecf8', .5), paint('#5b8fe0'); box(1.5, .8, 1.0, (0, .15, .5), b, .04); [box(.2, .84, .18, (-.6 + i * .3, .15, 1.06), a, .03) for i in range(5)]
    for x, y, h, r, c in ((-.95, 0, 1.35, .33, a), (.95, 0, 1.35, .33, a), (-.42, .5, 1.85, .28, b), (.42, .5, 1.85, .28, b), (0, .6, 2.15, .32, a)):
        cyl(r, h, (x, y, h / 2), c, r * .9, .03); cyl(r * 1.15, .1, (x, y, h), paint('#ffffff', .2, grain=.03)); cyl(r * 1.1, .72, (x, y, h + .38), p, .015, .02, n=8); ball(.055, (x, y, h + .77), paint('#ffffff', .1, .2)); cut([(-.07, 0), (.07, 0), (.07, .16), (0, .26), (-.07, .16)], .04, (x, y - r * .97, h * .62), paint('#2b4c6b', 0), .01)
    arch = lambda w, h: [(-w, 0), (w, 0), (w, h), (0, h + w * 1.3), (-w, h)]; cut(arch(.34, .42), .1, (0, -.28, 0), paint('#ffffff', .2, grain=.03), .025); cut(arch(.23, .36), .06, (0, -.36, 0), paint('#2b4c6b', 0), .012)
    for i in range(3): m = mark(); [box(.36, .05, .045, (0, 0, 0), paint('#ffffff', 0), .012, (0, t, 0)) for t in (0, 60, 120)]; group(((-.5, .5, 0)[i], -.3, (.6, .6, 1.02)[i]), s=(.75, .75, .8)[i], since=m)
    m = mark(); penguin('#7d55c7', (150, -20), 20); group((.92, -.72, 0), s=.48, since=m); [ball(.28, (x, -.55, 0), paint('#ffffff', .1, grain=.03), (1.4, 1, .6)) for x in (-1.0,)]; shoot('icepalace', (-150, -290, 300, 345))
@pic
def pine():
    cyl(.12, .4, (0, 0, .2), wood('#8f5c34', 'z'))
    for i in range(4):
        r = .8 - i * .16; z = .45 + i * .36; cyl(r, .55, (0, 0, z + .05), paint('#2f8f74' if i % 2 else '#3da586'), r * .28, .03, n=10); cyl(r * .62, .16, (0, 0, z + .24), paint('#ffffff', .1, grain=.03), r * .34, .02, n=10)
        for k in range(5): a = k * 1.257 + i * .6; ball(.05, (math.cos(a) * r * .78, math.sin(a) * r * .78, z - .06), paint(['#e2533f', '#ffc52e', '#ff8cc0'][(k + i) % 3], 0))
    cut(star5(.2, .09), .06, (0, 0, 2.02), paint('#ffc52e', glow=.2), .015); shoot('pine', (-110, -205, 220, 230))
@pic
def drift():
    pts = smooth([(-1.6, 0), (-1.3, .5), (-.8, .75), (-.3, .6), (.2, .95), (.8, .8), (1.3, .4), (1.6, 0)], 8); cut(pts, .12, (0, 0, 0), paint('#ffffff', .2, axis='x', grain=.03), .04); cut([(x * .8 + .1, z * .62) for x, z in pts], .1, (0, -.14, 0), paint('#dff0f8', .2, axis='x', grain=.03), .03)
    for x, a, h in ((-.75, -20, 1.2), (-.5, 5, 1.35), (.65, -8, 1.3), (.9, 16, 1.15)): m = mark(); rod((0, 0, 0), (0, 0, h), .025, wood('#8f5c34')); [cut([(0, 0), (s * .22, .16), (s * .05, .1)][::s], .03, (0, 0, z), paint('#3da586'), .008) for z in [.45 + k * .13 for k in range(int((h - .45) / .13))] for s in (-1, 1)]; group((x, .15, 0), (0, a, 0), since=m)
    shoot('drift', (-170, -150, 340, 157), 1.3, 6, ground=False)
@pic
def hill3():
    H = [(-2.6, 0), (-1.7, .9), (-1.2, 1.35), (-.6, 2.0), (-.1, 1.5), (.5, 1.85), (1.3, 1.0), (2.6, 0)]; cut(H, .2, (0, 0, 0), paint('#7fb4d6', axis='x', grain=.06), .04); cut([(-1.2, 1.35), (-.6, 2.0), (-.1, 1.5), (-.28, 1.38), (-.5, 1.55), (-.72, 1.32), (-.95, 1.5)], .1, (0, -.13, 0), paint('#ffffff', .2, axis='x', grain=.03), .03); cut([(.1, 1.63), (.5, 1.85), (.95, 1.4), (.72, 1.45), (.5, 1.3), (.3, 1.5)], .1, (0, -.13, 0), paint('#ffffff', .2, axis='x', grain=.03), .03)
    cut(smooth([(-2.3, 0), (-1.4, .5), (-.6, .85), (.3, .45), (1.2, .7), (2.3, 0)]), .14, (0, -.24, 0), paint('#a9d3e8', axis='x', grain=.05), .04); shoot('hill3', (-265, -215, 530, 222), 1.2, 6, ground=False)
@prize
def p_penguinbay():
    r = paint('#e2533f')
    for s in (-1, 1): tube([(-.6, s * .26, .06), (0, s * .26, .06), (.5, s * .26, .06), (.78, s * .26, .2), (.72, s * .26, .46), (.52, s * .26, .4)], .04, r); [rod((x, s * .26, .06), (x, s * .26, .34), .03, r) for x in (-.4, .25)]
    [box(1.05, .16, .06, (-.08, -.22 + i * .22, .37), wood('#dda866'), .02) for i in range(3)]; crate(.36, (-.25, 0, .4), (0, 0, 10), '#8fc7e0', '#3f86b8'); fish((.2, -.05, .52), (-60, 0, 20), .6)
@prize
def p_crane():
    b, y = paint('#a8623a', axis='x'), paint('#ffc52e'); box(1.1, .7, .5, (0, 0, .28), b, .04); m = mark(); cut([(-.35, 0), (.35, 0), (.3, .2), (.16, .32), (-.16, .32), (-.3, .2)], 1.1, (0, 0, 0), b, .03); group((0, .28, .56), (-58, 0, 90), since=m)
    box(1.0, .6, .06, (0, 0, .53), y, .02); r = random.Random(2); [cyl(.1, .035, (r.uniform(-.42, .42), r.uniform(-.24, .2), .58 + r.uniform(0, .12)), paint('#ffd84a'), rot=(r.uniform(-30, 30), r.uniform(-30, 30), 0), bevel=.01) for _ in range(22)]; [box(.1, .74, .54, (x, 0, .28), y, .02) for x in (-.36, .36)]; box(.2, .08, .24, (0, -.36, .42), y, .02); ball(.035, (0, -.41, .42), INK())
@prize
def p_workshop(): robot(.78, (0, 0, 0), (0, 0, -10))
@prize
def p_icevillage():
    m = mark(); cyl(.6, .16, (0, 0, 0), paint('#ffc52e'), bevel=.04); cyl(.5, .05, (0, 0, .09), paint('#fff6e6'), bevel=.015); [box(.05, .13, .03, (math.sin(rad(a)) * .4, math.cos(rad(a)) * .4, .12), INK(), .008, (0, 0, -a)) for a in (0, 90, 180, 270)]
    k = mark(); cut([(-.09, 0), (.09, 0), (0, .38)], .05, (0, 0, .15), paint('#e2533f'), .012, up=False); cut([(.09, 0), (-.09, 0), (0, -.38)], .05, (0, 0, .15), paint('#3f86b8'), .012, up=False); cyl(.06, .06, (0, 0, .17), paint('#ffc52e'), bevel=.01); group((0, 0, 0), (0, 0, -32), since=k); ring(.12, .035, (0, .7, 0), paint('#ffc52e')); group((0, 0, .68), (62, 0, 0), since=m); box(.7, .3, .1, (0, .1, .05), wood('#c98f55'), .03); box(.12, .1, .6, (0, .22, .35), wood('#b57a45', 'z'))
@prize
def p_garage():
    r = paint('#e2533f', axis='x'); box(1.1, .5, .42, (0, 0, .24), r, .04); box(1.14, .54, .07, (0, 0, .47), paint('#b63a2a'), .02); [rod((s * .3, 0, .45), (s * .3, 0, .82), .035, paint('#5b6b7c')) for s in (-1, 1)]; rod((-.34, 0, .84), (.34, 0, .84), .055, wood('#c98f55')); box(.18, .05, .16, (0, -.27, .42), paint('#ffc52e'), .015)
    m = mark(); rod((0, 0, 0), (0, 0, .7), .045, wood('#dda866', 'z')); box(.42, .15, .16, (0, 0, .74), paint('#8f9ea5'), .03); group((.42, .16, .45), (0, 16, 0), since=m); m = mark(); rod((0, 0, 0), (0, 0, .4), .025, paint('#c4d0d6')); cyl(.07, .3, (0, 0, .52), paint('#ffc52e')); group((-.42, .16, .4), (0, -14, 0), since=m)
@prize
def p_observatory():
    cyl(.4, .1, (0, 0, .05), wood('#a8683c')); cyl(.05, .25, (0, 0, .2), paint('#ffc52e')); m = mark(); ball(.42, (0, 0, 0), paint('#ff9d5c', .3)); ring(.424, .035, (0, 0, .12), paint('#ffc98f', 0), s=(.97, .97, 1)); ring(.41, .035, (0, 0, -.14), paint('#e8743c', 0), s=(.97, .97, 1)); ring(.68, .07, (0, 0, 0), paint('#7d55c7'), s=(1, 1, .25)); group((0, 0, .84), (24, 18, 0), since=m); ball(.09, (.62, -.2, 1.25), paint('#c4d0d6')); rod((.4, -.05, .3), (.62, -.2, 1.2), .012, INK())
@prize
def p_icepalace():
    y = paint('#ffc52e'); cyl(.52, .18, (0, 0, .5), y, .54, .03); ring(.53, .045, (0, 0, .42), paint('#fff6e6')); ring(.55, .035, (0, 0, .6), paint('#ffde7a'))
    for i in range(8): a = i * math.pi / 4 + .39; m = mark(); cut([(-.2, 0), (.2, 0), (0, .5)], .07, (0, 0, 0), y, .02); ball(.07, (0, 0, .52), paint(['#e2533f', '#7fcdea'][i % 2], 0, .15)); ball(.06, (0, -.05, .1), paint(['#7d55c7', '#4bbd5c'][i % 2], 0, .15)); group((math.sin(a) * .5, -math.cos(a) * .5, .58), (12 * math.cos(a), 0, math.degrees(a)), since=m)
    ball(.5, (0, 0, .22), paint('#7d55c7', .1), (1.25, 1.1, .5)); [ball(.06, (x, y1, .16), y) for x, y1 in ((-.55, -.28), (.55, -.28))]

# ---------- pieces of the new games ----------
for _d, _a in (('s', 0), ('e', 90), ('n', 180), ('w', -90)):
    for _h, _c in (('a', '#e2533f'), ('b', '#3f97e8')): RENDER[f'penguin_{_h}{_d}'] = (lambda d, a, h, c: lambda: (penguin(c, spin=a), shoot(f'penguin_{h}{d}', (-66, -165, 132, 190), 1.7, 32)))(_d, _a, _h, _c)
def _tile(k, rim, top, extra=None):
    def f():
        box(.98, .98, .16, (0, 0, .08), paint(rim, .4), .05); box(.8, .8, .05, (0, 0, .17), paint(top, .4, axis='x', grain=.05), .025); extra and extra(); shoot('tile_' + k, (-50, -50, 100, 100), 1.8, 90, ground=False)
    RENDER['tile_' + k] = f
def _cr(): cut([(-.3, -.05), (-.05, .06), (.0, -.02), (.22, .1), (.24, .07), (.0, -.06), (-.05, .01), (-.3, -.08)], .02, (0, 0, .195), paint('#bfe3f1', 0), .004, up=False)
_tile('ice', '#a9d9ec', '#eaf7fd', _cr); _tile('red', '#a83426', '#f0705c'); _tile('yellow', '#c48500', '#ffd23c'); _tile('blue', '#2a5fa8', '#5aa2f0'); _tile('green', '#2c7a3c', '#6fcf6a')
@pic
def tile_block():
    box(.98, .98, .5, (0, 0, .25), paint('#2f5f8c', .5), .1); [box(.42, .42, .12, (x, y, .5), paint('#5d95bd', .5, grain=.08), .06) for x in (-.23, .23) for y in (-.23, .23)]; shoot('tile_block', (-50, -50, 100, 100), 1.8, 90, ground=False)
@pic
def fishy(): fish((0, 0, .4), s=1.1); shoot('fishy', (-75, -70, 140, 80), 1.6, 10)
@pic
def goal(): cyl(.3, .1, (0, 0, .05), paint('#8f9ea5')); rod((0, 0, 0), (0, 0, 1.4), .045, wood('#c98f55', 'z')); ball(.07, (0, 0, 1.42), paint('#ffc52e')); cut([(0, 0), (.72, -.24), (0, -.48)], .05, (.03, 0, 1.36), paint('#e2533f'), .015); shoot('goal', (-45, -145, 130, 165), 1.6, 24)
def _crate(k, c, r): RENDER['crate_' + k] = lambda: (crate(1, (0, 0, 0), (0, 0, 0), c, r), shoot('crate_' + k, (-56, -128, 112, 134), 1.8, 24, ground=False))
_crate('wood', '#dda866', '#a8683c'); _crate('blue', '#8fc7e0', '#3f86b8'); _crate('red', '#f0a08c', '#b6483a')
@pic
def hut(): igloo(1, (0, .1, 0)); shoot('hut', (-95, -100, 190, 175), 1.5, 34)
@pic
def gate_nand():
    cut(GP['and'], .2, (0, 0, .1), paint('#b7a2f2', .6, axis='x', grain=.07), .045, up=False); cyl(.075, .2, (.37, 0, .1), paint('#b7a2f2'), bevel=.03); shoot('gate_nand', (-56, -40, 116, 84), 2.4, 90)
def _flakes():
    r = random.Random(5)
    for _ in range(24):
        x, y, s = r.uniform(-6.6, 6.6), r.uniform(-4.9, 4.9), r.uniform(.5, 1); m = mark(); [box(.4, .05, .04, (0, 0, 0), paint('#ffffff', 0), .012, (0, 0, a)) for a in (0, 60, 120)]; group((x, y, .01), (0, 0, r.uniform(0, 60)), s, m)
def _nails():
    for i in range(-7, 8):
        for j in range(-4, 5): cyl(.05, .04, (i * 1.0 + .3, j * 1.3 - .1, 0), paint('#c48a55', 0), bevel=.012, n=18)
_board('ice', ['#6fb9da', '#69b3d5', '#76bfdf'], _flakes); _board('dock', ['#9a6a42', '#93643d', '#a27148'], _nails); _board('village', ['#4f9fb0', '#4a99aa', '#55a5b6'], _flakes)
