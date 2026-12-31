RENDER = {}
def pic(f): RENDER[f.__name__] = f; return f

# ---------- Juno the otter: a soft body with real fur, straw hat, scarf and backpack ----------
FURC = dict(back=(.08, .034, .014), mid=(.125, .052, .02), pale=(.6, .42, .26), dark=(.045, .022, .012))
def sstep(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def straw(col='#d9b56b'):
    m = bpy.data.materials.new('straw'); q = Nodes(m); w = q.n.new('ShaderNodeTexWave'); w.wave_type = 'RINGS'; w.rings_direction = 'Z'; w.inputs['Scale'].default_value = 9; w.inputs['Distortion'].default_value = .6; q.l.new(q.tc.outputs['Object'], w.inputs[0])
    d, r, h = q.scan('thatch_roof_angled', .5); q.set(q.b.inputs['Base Color'], q.mix(.55, q.mix(q.noise(14, 6), lin(col), lin('#a87a35')), d, 'OVERLAY')); q.b.inputs['Roughness'].default_value = .75; q.l.new(q.bump(w.outputs[0], .02, 1, q.bump(h, .01)), q.b.inputs['Normal']); return m
def glossy_eye():
    if 'eye' in MATS: return MATS['eye']
    m = bpy.data.materials.new('eye'); q = Nodes(m); q.b.inputs['Base Color'].default_value = (.012, .005, .002, 1); q.b.inputs['Roughness'].default_value = .08; q.b.inputs['Specular IOR Level'].default_value = .35; MATS['eye'] = m; return m
def juno(arm=(18, -18), leg=(0, 0), blink=False, mouth=0, lean=0, spin=-14):
    a0 = mark(); skin = plain('#3a2417', .6)
    # body and legs
    for s, a in ((-1, leg[0]), (1, leg[1])):
        m = mark(); ball(.17, (0, 0, -.12), skin, (1, 1.05, 1.2)); ball(.15, (0, -.1, -.33), skin, (1.0, 1.5, .5)); group((s * .18, 0, .4), (a, 0, 0), since=m)
    b0 = mark(); turned([(0, 0), (.24, .0), (.37, .08), (.42, .24), (.41, .42), (.35, .6), (.29, .76), (.24, .9), (0, .96)], (0, 0, .26), skin); ball(.33, (0, -.12, .56), skin, (1, .92, 1.05))
    m = mark(); [ball(.17 - i * .013, (0, .3 + i * .13, .28 - .16 * math.sin(i / 7 * 2.4)), skin, (1.1, 1, .75)) for i in range(8)]; group((0, 0, .02), (0, 0, 24), since=m)
    for s, a in ((-1, arm[0]), (1, arm[1])):
        m = mark(); [ball(.115 - i * .005, (0, 0, -.06 * i), skin) for i in range(6)]; ball(.1, (0, -.02, -.38), skin, (.95, .8, 1.15)); [ball(.035, (f * .045, -.05, -.47), skin, (1, 1, 1.4)) for f in (-1, 0, 1)]; group((s * .3, -.02, .92), (-8, a, 0), since=m)
    group((0, 0, 0), (0, lean, 0), since=b0)
    body = melt(a0, .022, skin, 8)
    def col(P):
        x, y, z = P.T; t = sstep(-.12, -.34, y) * sstep(.42, .3, np.abs(x)) * sstep(.22, .4, z) * sstep(1.25, .95, z); far = np.maximum(sstep(.2, .1, z), sstep(.45, .55, np.abs(x)) * .55)
        c = np.array(FURC['mid']) * (1 - t[:, None]) + np.array(FURC['pale']) * t[:, None]; return c * (1 - far[:, None]) + np.array(FURC['dark']) * 2.2 * far[:, None]
    fur(body, int(190000 * min(1, QUICK * 1.2)), lambda P: .075 * (.4 + .6 * sstep(.06, .3, P[:, 2])), col, lambda P: np.stack([P[:, 0] * .15, np.where(P[:, 1] > .25, .8, 0), np.full(len(P), -1.)], 1))
    # clothes
    red = cloth('#a3262c', 'denim_fabric', .3); strap = pbr('brown_leather', .3, bump=.004)
    c0 = mark(); g = mark(); box(.46, .24, .5, (0, .46, .74), red, .1); box(.34, .1, .22, (0, .6, .62), red, .05); box(.47, .25, .07, (0, .46, .9), strap, .03); [box(.045, .02, .2, (s * .12, .595, .84), strap, .008) for s in (-1, 1)]; [box(.06, .02, .05, (s * .12, .61, .8), plain('#c9a45a', .25, 1), .01) for s in (-1, 1)]
    for s in (-1, 1): tube([(s * .2, .36, 1.0), (s * .26, .05, 1.12), (s * .31, -.24, .95), (s * .37, -.2, .7), (s * .36, .1, .52), (s * .22, .38, .5)], .032, strap)
    teal = cloth('#0e7f78', 'jersey_melange', .25); r = ring(.27, .09, (0, -.02, 1.1), teal, s=(1, 1, .95)); rough_up(r, .035, 5, 1); r = ring(.25, .075, (0, -.05, 1.17), teal, (8, 0, 20)); rough_up(r, .03, 5, 1, 3); t = cut([(-.075, 0), (.08, 0), (.12, -.36), (-.05, -.4)], .05, (.17, -.36, 1.08), teal, .02, (-16, 4, 0)); rough_up(t, .02, 6, 2)
    group((0, 0, 0), (0, lean, 0), since=c0)
    # head
    h0 = mark(); ball(.4, (0, .02, .02), skin, (1.1, 1.0, .88)); ball(.3, (0, -.12, -.08), skin, (1.15, .95, .78))
    for s in (-1, 1): ball(.15, (s * .1, -.33, -.1), skin, (1.05, .85, .85)); ball(.12, (s * .24, -.2, -.14), skin); ball(.085, (s * .41, .06, .12), skin, (.9, .6, 1))
    ball(.11, (0, -.25, -.22), skin, (1.2, 1, .7)); ball(.1, (0, -.3, .06), skin, (1, 1, .9))
    if mouth: pass
    head = melt(h0, .014, skin, 5)
    def hc(P):
        x, y, z = P.T; t = sstep(-.05, -.3, y) * sstep(.05, -.08, z + np.abs(x) * .1); t = np.maximum(t, sstep(.02, -.18, z) * sstep(.25, -.05, y)); c = np.array(FURC['mid']) * (1 - t[:, None]) + np.array(FURC['pale']) * t[:, None]; return c
    def hl(P):
        x, y, z = P.T; L = np.full(len(P), .06); L *= .35 + .65 * sstep(-.42, -.1, y)
        for s in (-1, 1): L *= sstep(.055, .09, np.sqrt((x - s * .175) ** 2 + (y + .335) ** 2 + (z - .06) ** 2))
        return L * sstep(.06, .1, np.sqrt(x ** 2 + (y + .46) ** 2 + (z + .01) ** 2))
    fur(head, int(130000 * min(1, QUICK * 1.2)), hl, hc, lambda P: np.stack([P[:, 0] * 1.2, P[:, 1] + .5, -.35 - np.abs(P[:, 0])], 1), .0018, 2, .25)
    for s in (-1, 1):
        ball(.066, (s * .172, -.338, .062), glossy_eye(), (1, .75, 1.04)); ball(.011, (s * .172 - .02, -.392, .088), plain('#ffffff', .3, glow=2.5))
        if blink: ball(.08, (s * .175, -.335, .062), skin, (1.02, .84, 1.02))
        ball(.07, (s * .172, -.325, .06), plain('#120a06', .6), (1.12, .72, 1.14))
    ball(.068, (0, -.455, -.01), plain('#17100d', .28, coat=.6, bump=.004, scale=60), (1.35, .75, .85)); [ball(.017, (s * .045, -.5, -.022), plain('#050303', .5), (1.2, .7, .8)) for s in (-1, 1)]
    if mouth: ball(.1, (0, -.375, -.23), plain('#35100f', .35), (.95, .62, .6 * mouth)); ball(.065, (0, -.4, -.262), plain('#c1605e', .3, coat=.5, sss=.3), (1.05, .7, .42 * mouth)); [box(.03, .015, .03, (s * .018, -.43, -.19), plain('#efe6d2', .2, coat=.5), .006) for s in (-1, 1)]
    else: tube([(-.1, -.425, -.17), (-.04, -.455, -.2), (0, -.462, -.165), (.04, -.455, -.2), (.1, -.425, -.17)], .008, plain('#1d110b', .5))
    r = random.Random(3)
    for s in (-1, 1):
        for i in range(13): z = -.06 - r.random() * .1; x = .1 + r.random() * .08; L = r.uniform(.22, .42); tube([(s * x, -.44, z), (s * (x + L * .5), -.47, z - .02 + r.uniform(-.02, .03)), (s * (x + L), -.4 + r.uniform(-.05, .05), z - .1 + r.uniform(-.04, .05))], .0026, plain('#e9dfcd', .3))
    st = straw(); hat = turned([(.66, -.02), (.67, 0), (.6, .03), (.42, .06), (.385, .16), (.36, .29), (.25, .37), (0, .39)], (0, .04, .27), st, (-9, 0, 0)); rough_up(hat, .02, 2.2); ring(.395, .035, (0, .028, .365), cloth('#a3262c'), (-9, 0, 0), (1, 1, 1.3))
    group((0, -.02, 1.36), (0, 0, 0), since=h0); group(rot=(0, 0, spin), s=.86)
JV = (-85, -205, 170, 225)
POSES = dict(idle={}, blink=dict(blink=True), talk=dict(mouth=1), wave1=dict(arm=(18, -150), mouth=1), wave2=dict(arm=(18, -118), mouth=.6), walk1=dict(leg=(32, -32), arm=(24, -24), lean=5, spin=38), walk2=dict(leg=(-32, 32), arm=(24, -24), lean=-5, spin=38), cheer=dict(arm=(150, -150), mouth=1))
def _pose(k): RENDER['juno_' + k] = lambda: (juno(**POSES[k]), shoot('juno_' + k, JV, 3.2, 12, fade=.3))
for _k in POSES: _pose(_k)

# ---------- things that several places share ----------
M = lambda name, size=1, tint=None, **k: pbr(name, size, tint, **k)
iron = lambda: M('metal_plate', .8, '#3a3d40', metal=.8, rough=.9, bump=.004)
brass = lambda: plain('#b98a3c', .24, 1, bump=.004)
gold = lambda: plain('#e0a93a', .18, 1, bump=.003)
steel = lambda: plain('#c3cad0', .3, 1, bump=.003)
darkhole = lambda: plain('#0b0907', .9)
oak = lambda s=1, **k: M('oak_wood_planks', s, **k)
def window(x, y, z, w, h, warm=True, frame=None, depth=.05):
    """A window with frame, bars and glass; warm light behind it."""
    fr = frame or M('blue_painted_planks', .5, '#e9e4d6', bump=.004); box(w, .02, h, (x, y + .015, z), plain('#ffb45a', .5, glow=2.2) if warm else plain('#16222b', .1, coat=1), .002)
    for s in (-1, 1): box(.03, depth, h + .06, (x + s * w / 2, y, z), fr, .006); box(w + .06, depth, .03, (x, y, z + s * h / 2), fr, .006)
    box(.018, depth * .7, h, (x, y, z), fr, .004); box(w, depth * .7, .018, (x, y, z), fr, .004); box(w + .12, depth * 1.8, .03, (x, y - .01, z - h / 2 - .03), fr, .006)
def door(x, y, z, w, h, mat, arched=False):
    k = max(3, round(w / .09)); m = mark()
    for i in range(k):
        q = (i + .5) / k * 2 - 1; hh = h - (1 - math.sqrt(max(0, 1 - q * q))) * w * .5 if arched else h; box(w / k - .006, .045, hh, (q * w / 2, 0, hh / 2), mat, .006)
    for t in (.2, .72): box(w * .94, .055, .035, (0, -.004, h * t), iron(), .006)
    ring(.03, .008, (w * .3, -.045, h * .45), brass(), (90, 0, 0)); group((x, y, z), since=m)
def roof(w, d, h, loc, mat, over=.1, t=.05, rot=0, ridge=None):
    """A gable roof of two real slabs; the ridge runs from front to back."""
    a = math.atan2(h, w / 2); L = math.hypot(h, w / 2) + over; m = mark()
    for s in (-1, 1): k = mark(); box(L, d + over * 2, t, (s * L / 2, 0, t / 2), mat, .008); group((0, 0, h), (0, s * math.degrees(a), 0), since=k)
    rod((0, -d / 2 - over, h + t * .7), (0, d / 2 + over, h + t * .7), t * .8, ridge or mat); group(loc, (0, 0, rot), since=m)
def gable(w, h, t, loc, mat): cut([(-w / 2, 0), (w / 2, 0), (0, h)], t, loc, mat, .004)
def rocks(L, name='namaqualand_boulder_02', snow=0):
    P = stock(name, snow=snow)
    for i, (x, y, z, s, t) in enumerate(L):
        p = P[i % len(P)]; o = bpy.data.objects.new('i', p.data); b = p['c']; o.matrix_world = Matrix.Translation((x, y, z)) @ Matrix.Rotation(rad(t), 4, 'Z') @ Matrix.Scale(s, 4) @ Matrix.Translation((-b[0], -b[1], -b[2])); bpy.context.collection.objects.link(o); GROUP.append(o)
def tufts(L, name='grass_medium_01', k=(1.7, 2.1, 1.0), snow=0):
    P = brighter(stock(name, snow=snow), k)
    for i, (x, y, s) in enumerate(L): p = P[(i * 5) % len(P)]; o = bpy.data.objects.new('i', p.data); b = p['c']; o.matrix_world = Matrix.Translation((x, y, -.01)) @ Matrix.Rotation(i * 2.4, 4, 'Z') @ Matrix.Scale(s, 4) @ Matrix.Translation((-b[0], -b[1], -b[2])); bpy.context.collection.objects.link(o); GROUP.append(o)
def around(n, rx, ry, seed, s0=.2, s1=.38, front=True): r = random.Random(seed); return [(math.cos(a) * rx * r.uniform(.93, 1.1), math.sin(a) * ry * r.uniform(.93, 1.1), r.uniform(s0, s1)) for a in [(r.uniform(math.pi, 2 * math.pi) if front else r.uniform(0, 2 * math.pi)) for _ in range(n)]]
def flag(loc, w, h, col, rot=0):
    """Cloth in the wind."""
    X, Z, F = grid(0, w, -h, 0, .02); Y = np.sin(X / w * 7 + Z * 2) * .09 * w * (X / w) ** .7; o = sheet(X, Y, Z - X * .12, F, cloth(col, 'cotton_jersey', .25), {}); group(loc, (0, 0, rot), since=mark() - 1); return o
def flame(loc, s=1):
    if 'flame' not in MATS:
        m = bpy.data.materials.new('flame'); q = Nodes(m); sep = q.n.new('ShaderNodeSeparateXYZ'); q.l.new(q.tc.outputs['Generated'], sep.inputs[0]); lw = q.n.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35; z = q.math('ADD', sep.outputs[2], q.math('MULTIPLY', q.math('SUBTRACT', q.noise(5, 3), .5), .4)); q.set(q.b.inputs['Base Color'], (0, 0, 0, 1)); q.b.inputs['Roughness'].default_value = 1; q.b.inputs['Specular IOR Level'].default_value = 0
        q.set(q.b.inputs['Emission Color'], q.ramp(z, (.05, '#ffd060'), (.35, '#ff8a12'), (.7, '#f04206'), (1, '#a01c02'))); q.b.inputs['Emission Strength'].default_value = 2.4; q.set(q.b.inputs['Alpha'], q.math('MULTIPLY', q.math('SUBTRACT', 1, q.math('POWER', lw.outputs[1], 1.4)), q.ramp(z, (.55, 1), (1, .1)))); MATS['flame'] = m
    for i, (x, y, h, w) in enumerate(((0, 0, .5, .13), (-.07, .02, .32, .08), (.08, -.02, .36, .08), (.01, -.05, .24, .07))): o = turned([(0, 0), (w, h * .18), (w * .95, h * .36), (w * .42, h * .7), (0, h)], (loc[0] + x * s, loc[1] + y * s, loc[2]), MATS['flame'], (0, (i - 1) * 6, 0), 24); o.scale = (s, s, s); rough_up(o, .05, 5, 0, i)
def carved(s, h, loc, mat, tip=0): text(s, h * 1.35, loc, mat, (90 + tip, 0, 0), .02)
def skiff(L=1.3, loc=(0, 0, 0), rot=(0, 0, 0), col='#d4582a', sail=True, cloths=('#f2ead8', '#e8c26a')):
    """A small wooden sailing boat, lofted from ribs, with rigging and cloth sails that hold wind."""
    m = mark(); n, k = 26, 13; V, F = [], []
    def rib(t, j, off=0): w = .21 * (math.sin(math.pi * min(1, .16 + t * .84)) ** .62) + .012; w *= 1 if t < .99 else .2; d = .2 + .1 * abs(t - .42) ** 2 * 4; a = j / (k - 1) * math.pi; return ((t - .5) * L, math.cos(a) * (w - off), .27 + .12 * (t - .4) ** 2 * 3 - math.sin(a) ** .75 * (d - off))
    for off in (0, .022): V += [rib(i / (n - 1), j, off) for i in range(n) for j in range(k)]
    b = n * k; F += [(i * k + j, i * k + j + 1, (i + 1) * k + j + 1, (i + 1) * k + j) for i in range(n - 1) for j in range(k - 1)]; F += [tuple(b + v for v in f[::-1]) for f in F]
    F += [(i * k, (i + 1) * k, b + (i + 1) * k, b + i * k) for i in range(n - 1)] + [(i * k + k - 1, b + i * k + k - 1, b + (i + 1) * k + k - 1, (i + 1) * k + k - 1) for i in range(n - 1)] + [(j, b + j, b + j + 1, j + 1) for j in range(k - 1)]
    me = bpy.data.meshes.new('hull'); me.from_pydata(V, [], F); o = bpy.data.objects.new('hull', me); bpy.context.collection.objects.link(o); done(o, M('blue_painted_planks', .55, col, worn=.7, bump=.012, coat=.15))
    w = oak(.6); [tube([(*rib(i / (n - 1), j)[:1], rib(i / (n - 1), j)[1] * 1.03, rib(i / (n - 1), j)[2]) for i in range(n)], .014, w) for j in (0, k - 1)]; [box(.11, .36, .02, (x * L, 0, .21), w, .006) for x in (-.22, .16)]
    if sail:
        rod((L * .06, 0, .08), (L * .06, 0, L * .98), .019, w, .012); rod((L * .05, 0, .36), (-L * .4, 0, .38), .012, w)
        def cloth_tri(A, B, C, col, belly):
            N = 16; P, Q = [], []; idx = {}
            for i in range(N + 1):
                for j in range(N + 1 - i): u, v = i / N, j / N; p = Vector(A) * (1 - u - v) + Vector(B) * u + Vector(C) * v; p.y -= belly * 27 * u * v * (1 - u - v) * .5 + belly * .4 * u * v; idx[i, j] = len(P); P.append(p)
            for i in range(N):
                for j in range(N - i): Q.append((idx[i, j], idx[i + 1, j], idx[i, j + 1])); i + j < N - 1 and Q.append((idx[i + 1, j], idx[i + 1, j + 1], idx[i, j + 1]))
            me = bpy.data.meshes.new('sail'); me.from_pydata(P, [], Q); o = bpy.data.objects.new('sail', me); bpy.context.collection.objects.link(o); done(o, cloth(col, 'rough_linen', .3))
        cloth_tri((L * .04, 0, .4), (-L * .38, 0, .4), (L * .05, 0, L * .95), cloths[0], .16); cloth_tri((L * .09, 0, .36), (L * .47, 0, .36), (L * .07, 0, L * .86), cloths[1], .13)
        rope = M('rough_linen', .1, '#b89a6a'); [rod(a, b2, .004, rope) for a, b2 in (((L * .06, 0, L * .97), (L * .49, 0, .34)), ((L * .06, 0, L * .97), (-L * .48, 0, .33)), ((L * .06, 0, L * .9), (L * .02, .2, .28)), ((L * .06, 0, L * .9), (L * .02, -.2, .28)))]; flag((L * .06, 0, L * 1.0), .16, .08, '#b8202a', 170)
    group(loc, rot, since=m)
def pool(rx, ry, loc=(0, 0, 0)):
    n = 60; w = plain('#0d7f9c', .06); q = Nodes.__new__(Nodes)
    X, Y, F = grid(-rx, rx, -ry, ry, .05); R = np.hypot(X / rx, Y / ry); F = F[(R.ravel()[F] < 1).all(1)]; sheet(X, Y, X * 0 + .03 + fractal2(X, Y, 1.5, 3, 5) * .012, F, watermat(), dict(deep=np.clip((1 - R) * .5, 0, 1), far=X * 0 + 1, cold=X * 0)); group(loc, since=mark() - 1)

# ---------- the sunny island ----------
@pic
def harbour():
    dk = M('weathered_planks', 1.1, light=2.3, bump=.02, grime=.2); pl = M('pine_bark', .5, light=1.3, bump=.02); r = random.Random(1)
    for i in range(17): box(.145, 1.12 + r.uniform(-.03, .05), .05, (-1.16 + i * .152, 0, .37 + r.uniform(-.006, .006)), dk, .008, (0, 0, r.uniform(-1, 1)))
    for x in (-1.18, -.05, 1.24):
        for y in (-.5, .5): rod((x, y, -.15), (x, y, .62 if y < 0 or x > 1 else .36), .05, pl, .044, .012); y < 0 and ring(.055, .012, (x, y, .54), M('rough_linen', .1, '#c9a873'))
    wall = M('white_plaster_02', 1.2, '#f1e6cf', bump=.012, grime=.5); box(1.12, .74, .82, (-.42, .1, .8), wall, .02); [box(.05, .78, .84, (-.42 + s * .56, .1, .8), oak(.6), .01) for s in (-1, 1)]
    gable(1.14, .5, .72, (-.42, .1, 1.2), M('raw_plank_wall', .9, light=1.2, bump=.01)); roof(1.14, .78, .56, (-.42, .1, 1.17), M('clay_roof_tiles_02', 1.15, light=1.35, bump=.05), .13, .045)
    door(-.66, -.29, .4, .3, .56, M('blue_painted_planks', .4, '#1c6f8c', worn=.6)); window(-.12, -.28, .84, .27, .27); box(.4, .2, .03, (-.12, -.36, .655), oak(.5), .008); tufts([(-.25 + i * .06, -.36, .13) for i in range(5)], 'celandine_01'); [setattr(o, 'location', o.location) for o in ()]
    rod((-.42, .1, 1.7), (-.42, .1, 2.42), .016, oak(.4)); flag((-.41, .1, 2.4), .42, .22, '#e0a01e')
    m = mark(); ring(.13, .035, (0, 0, 0), plain('#d6401f', .35, coat=.5), (90, 0, 0)); [box(.05, .08, .075, (math.cos(a) * .13, 0, math.sin(a) * .13), plain('#f2efe8', .5), .015, (0, -math.degrees(a), 0)) for a in (0, 1.571, 3.142, 4.712)]; group((-.36, -.32, 1.02), since=m)
    scanned('wine_barrel_01', (.38, .22, .39), h=.36); scanned('wooden_crate_02', (.72, .3, .39), (0, 0, 20), h=.26); scanned('wooden_crate_01', (1.02, -.28, .39), (0, 0, -12), h=.2); scanned('Lantern_01', (.72, .28, .65), h=.2)
    skiff(1.1, (.62, -.76, -.02), (0, 0, -7)); shoot('harbour', (-150, -285, 300, 325))
@pic
def tree():
    """A coconut palm with every leaflet."""
    bark = M('palm_tree_bark', .55, light=1.4, bump=.03); r = random.Random(7); P = [(-.2 + .3 * (i / 12) ** 1.6, 0, i / 12 * 1.28) for i in range(13)]
    for i in range(24): t = i / 24 * 12; a = Vector(P[int(t)]).lerp(Vector(P[min(12, int(t) + 1)]), t % 1); w = .082 - .038 * i / 24 + (.05 * (1 - i / 3) if i < 3 else 0); cyl(w, .062, a, bark, w * .9, .008, (0, 6 + i * .8, i * 40), 20)
    top = Vector(P[-1]); V, F, U = [], [], []
    leaf = bpy.data.materials.new('palm'); q = Nodes(leaf); tn = attr(q, 'tone'); q.set(q.b.inputs['Base Color'], q.mix(q.math('ADD', q.math('MULTIPLY', q.noise(4), .4), q.math('MULTIPLY', tn, .7)), lin('#23501a'), lin('#8fb03a'))); q.b.inputs['Roughness'].default_value = .38; q.b.inputs['Subsurface Weight'].default_value = .15; q.b.inputs['Subsurface Radius'].default_value = (.02, .04, .01); T = []
    for f in range(23):
        a = f * 2.39996; up = 1 - f / 23; el = -.5 + 1.75 * up; L = r.uniform(.72, .9); pts = [Vector((math.cos(a) * L * t * math.cos(el * (1 - t * .3)), math.sin(a) * L * t * math.cos(el * (1 - t * .3)), L * (math.sin(el) * t * .8 - .75 * t * t))) + top for t in [i / 30 for i in range(31)]]; tone = r.random() * .5 + (.5 if up < .12 else 0)
        tube([tuple(p) for p in pts[::5]], .008, M('oak_wood_planks', .2, '#8a9a3c'))
        for i in range(3, 31):
            d = (pts[i] - pts[i - 1]).normalized(); sd = d.cross(Vector((0, 0, 1))).normalized(); l = .3 * math.sin(math.pi * min(1, .14 + i / 31 * .84)) ** .7 * r.uniform(.85, 1.1)
            for s in (-1, 1): b = pts[i]; tip = b + (sd * s * .8 + d * .55 + Vector((0, 0, -.38 - r.random() * .25))) * l; mid = b.lerp(tip, .5) + Vector((0, 0, .03)); w = d * .013; n = len(V); V += [b - w * .6, b + w * .6, mid + w, mid - w, tip]; F += [(n, n + 1, n + 2, n + 3), (n + 3, n + 2, n + 4)]; T += [tone] * 5
    me = bpy.data.meshes.new('fronds'); me.from_pydata(V, [], F); me.attributes.new('tone', 'FLOAT', 'POINT').data.foreach_set('value', np.array(T, 'f')); o = bpy.data.objects.new('fronds', me); bpy.context.collection.objects.link(o); done(o, leaf)
    for a in range(5): ball(.062, top + Vector((math.cos(a * 1.3) * .085, math.sin(a * 1.3) * .085, -.07)), M('pine_bark', .3, '#7a5a2a' if a % 2 else '#5f7d2c', bump=.01), (1, 1, 1.2))
    tufts(around(16, .16, .12, 3, .14, .26, False)); shoot('tree', (-110, -190, 220, 215), px=1.8)
@pic
def lantern():
    """A sea cave in dark rock, lit by lanterns and crystals."""
    rk = M('rock_face', 1.8, light=1.0, bump=.09, moss=.45); m = mark(); r = random.Random(5)
    for i in range(15): a = math.pi * i / 14; R = 1.0 + .05 * math.sin(i * 7); ball(.42 + r.uniform(-.06, .08), (math.cos(a) * R, .15 + r.uniform(-.1, .1), max(.1, math.sin(a) * 1.42)), rk, (1, 1.5, 1))
    for i in range(9): a = math.pi * i / 8; ball(.5, (math.cos(a) * .75, .75, max(.1, math.sin(a) * 1.25)), rk, (1, 1.1, 1.1))
    ball(.7, (0, 1.0, .8), rk, (1.4, .6, 1.2)); o = melt(m, .045, rk, 3); rough_up(o, .13, 1.7, 1); rough_up(o, .035, 6, 0, 5); box(1.2, .1, 1.2, (0, .5, .5), darkhole(), .01); box(1.7, 1.5, .06, (0, 0, .0), M('brown_mud_rocks_01', 1, light=.7, bump=.04), .02)
    for x, z, s in ((-.42, .5, .34), (.4, .56, .36), (0, .74, .32)): scanned('Lantern_01', (x, -.52, z), (0, 0, 30 * x), h=s); ball(s * .13, (x, -.52, z + s * .42), plain('#ff9a2e', .5, glow=22)); rod((x, -.52, z + s), (x, -.4, 1.35), .006, iron())
    for x, y, s, c in ((-1.0, -.62, .3, '#ffc36b'), (1.02, -.6, .34, '#58c4ec'), (.78, -.85, .2, '#c77be8'), (-.72, -.85, .16, '#58c4ec')):
        for i in range(5): k = mark(); h = s * r.uniform(1.0, 2.2); cyl(s * .22, h, (0, 0, h / 2 - .03), gem(c), s * .13, .006, n=6); group((x + r.uniform(-.1, .1), y + r.uniform(-.08, .08), 0), (r.uniform(-18, 18), r.uniform(-24, 24), r.uniform(0, 60)), since=k)
    rocks([(-1.15, -.2, -.03, .45, 0), (1.2, -.25, -.03, .5, 80), (.45, -.8, -.03, .2, 30), (-.4, -.85, -.02, .16, 200)], 'boulder_01'); tufts(around(26, 1.35, .95, 8)); tufts([(-1.2, -.5, .5), (1.25, -.45, .45)], 'fern_02', (1.5, 1.8, 1.1)); shoot('lantern', (-150, -255, 300, 300))
def gem(c):
    key = ('gem', c)
    if key in MATS: return MATS[key]
    m = bpy.data.materials.new('gem'); q = Nodes(m); b = q.b; b.inputs['Base Color'].default_value = lin(c); b.inputs['Roughness'].default_value = .08; b.inputs['Transmission Weight'].default_value = .6; b.inputs['IOR'].default_value = 1.54; b.inputs['Emission Color'].default_value = lin(c); b.inputs['Emission Strength'].default_value = .35; q.l.new(q.bump(q.noise(6, 6, 1), .02), b.inputs['Normal']); MATS[key] = m; return m
@pic
def temple():
    st = M('sandstone_blocks_05', 1.5, light=1.25, bump=.03); sm = M('white_plaster_02', .9, '#ead2a2', bump=.012, grime=.6)
    for i, w in enumerate((2.6, 2.35, 2.1, 1.88)): o = box(w, 1.75 - i * .22, .13, (0, 0, .065 + i * .13), st, .02)
    box(1.4, .6, 1.0, (0, .22, 1.0), M('sandstone_blocks_05', 1.2, light=.55), .01); box(.42, .1, .72, (0, -.06, .88), plain('#ff9d3c', .5, glow=.9), .01)
    for x in (-.74, -.26, .26, .74):
        cyl(.15, .05, (x, -.36, .545), sm, bevel=.012); o = turned([(.125, 0), (.128, .3), (.12, .6), (.105, .88)], (x, -.36, .57), sm, n=64); fl = o.data; [setattr(v, 'co', Vector((v.co.x * (1 - .07 * (math.cos(math.atan2(v.co.y, v.co.x) * 16) > .2)), v.co.y * (1 - .07 * (math.cos(math.atan2(v.co.y, v.co.x) * 16) > .2)), v.co.z))) for v in fl.vertices]; turned([(.105, 0), (.13, .04), (.155, .07)], (x, -.36, 1.44), sm); box(.32, .32, .045, (x, -.36, 1.53), sm, .008)
    box(1.95, 1.1, .16, (0, .02, 1.63), sm, .015); [box(.05, .02, .1, (-.9 + i * .1, -.545, 1.63), st, .004) for i in range(19)]; box(2.06, 1.2, .05, (0, .02, 1.735), sm, .01)
    gable(1.98, .52, 1.06, (0, .02, 1.75), sm); roof(2.0, 1.12, .54, (0, .02, 1.75), M('clay_roof_tiles_02', 1.1, '#d99a5a', bump=.05), .07, .05); carved('101', .3, (0, -.52, 1.95), brass())
    for i in range(4): box(.62, .2, .13, (0, -1.0 + i * .085, .065 + i * .1), st, .012)
    for x in (-1.12, 1.12): turned([(.12, 0), (.07, .1), (.06, .3), (.15, .42), (.16, .46), (.12, .44)], (x, -.66, .1), M('metal_plate', .5, '#7a4a22', metal=.9)); flame((x, -.66, .52), .85)
    tufts(around(22, 1.4, .95, 4)); rocks([(-1.36, -.35, -.02, .24, 0), (1.38, -.3, -.02, .2, 80)], 'boulder_01'); shoot('temple', (-150, -270, 300, 335))
@pic
def lighthouse():
    rocks([(-.6, .1, -.12, 1.15, 10), (.62, .1, -.12, 1.1, 130), (.05, -.42, -.1, .8, 60), (0, .5, -.1, 1.2, 220), (-.95, -.35, -.05, .5, 40), (.98, -.38, -.05, .5, 200)], 'boulder_01'); rocks([(-.42, -.62, -.04, .3, 0), (.52, -.66, -.04, .26, 99)], 'namaqualand_boulder_04')
    cyl(.6, .34, (0, .05, .22), M('castle_brick_01', .9, light=1.2, bump=.03), .54, .02, n=64); W, Rr = M('white_plaster_02', .9, '#f4f0e6', bump=.012, grime=.75), M('white_plaster_02', .9, '#b8261c', bump=.012, grime=.6); H = 5
    prof = lambda z: .46 - .15 * (z / 1.72) ** .8
    for i in range(H): z0, z1 = i * .344, (i + 1) * .344; cyl(prof(z0), .345, (0, .05, .39 + (z0 + z1) / 2), Rr if i % 2 else W, prof(z1), .002, n=72)
    cyl(.4, .05, (0, .05, 2.13), iron(), bevel=.01); cyl(.35, .05, (0, .05, 2.09), W, .39, .01)
    for i in range(16): a = i * math.pi / 8; rod((math.cos(a) * .38, .05 + math.sin(a) * .38, 2.15), (math.cos(a) * .38, .05 + math.sin(a) * .38, 2.3), .007, iron())
    ring(.38, .009, (0, .05, 2.3), iron()); ring(.38, .006, (0, .05, 2.23), iron()); cyl(.2, .32, (0, .05, 2.31), glass('#eaf6ff'), bevel=.002, n=24); cyl(.075, .2, (0, .05, 2.3), plain('#ffd98a', .3, glow=26)); [rod((math.cos(a) * .2, .05 + math.sin(a) * .2, 2.15), (math.cos(a) * .2, .05 + math.sin(a) * .2, 2.47), .008, iron()) for a in [i * math.pi / 4 for i in range(8)]]
    turned([(.27, 0), (.25, .03), (.17, .14), (.05, .22), (0, .23)], (0, .05, 2.47), M('metal_plate', .5, '#a32018', metal=.4)); ball(.035, (0, .05, 2.72), gold()); rod((0, .05, 2.72), (0, .05, 2.86), .005, iron())
    door(0, -.42, .4, .24, .42, M('blue_painted_planks', .35, '#1c6f8c', worn=.6), True); window(0, -.345, 1.24, .13, .19, depth=.04); window(0, -.31, 1.74, .11, .15, depth=.04)
    for i in range(5): box(.4, .14, .09, (0, -.98 + i * .11, .04 + i * .075), M('castle_brick_01', .7, light=1.3), .01)
    tufts(around(16, 1.2, .8, 6)); shoot('lighthouse', (-150, -290, 300, 330))
@pic
def castle():
    g, d = M('castle_brick_01', 1.15, light=1.35, bump=.035, moss=.35), M('medieval_blocks_02', 1.3, light=1.2, bump=.035, moss=.3); sl = M('roof_slates_02', .8, '#4a5a86', bump=.03); r = random.Random(3)
    box(1.7, .8, 1.12, (0, .15, .56), g, .012); [box(.13, .1, .13, (-.72 + i * .206, -.21, 1.18), g, .01) for i in range(8)]; box(1.74, .06, .05, (0, -.24, 1.08), d, .008)
    for x, y, h, R in ((-.98, -.02, 1.62, .33), (.98, -.02, 1.62, .33), (.3, .6, 2.05, .31)):
        cyl(R * 1.08, .2, (x, y, .1), d, R, .01, n=64); cyl(R, h, (x, y, h / 2), g, R * .95, .004, n=64); cyl(R * 1.02, .1, (x, y, h - .1), d, R * 1.17, .006, n=64); cyl(R * 1.17, .1, (x, y, h), g, bevel=.006, n=64)
        [box(.1, .08, .11, (x + math.cos(a) * R * 1.09, y + math.sin(a) * R * 1.09, h + .1), g, .01, (0, 0, math.degrees(a) + 90)) for a in [i * math.pi / 5 for i in range(10)]]
        turned([(R * 1.02, 0), (R * .7, .24), (R * .32, .52), (0, .74)], (x, y, h + .06), sl, n=48, smooth=False); rod((x, y, h + .76), (x, y, h + 1.0), .009, iron()); flag((x, y, h + .99), .27, .14, '#5b2d91' if x != .3 else '#b8202a')
        for z in (.42, .78): window(x, y - R * .985, h * z, .08, .18, depth=.03, frame=d)
    door(0, -.27, 0, .5, .74, M('dark_wooden_planks', .6, light=1.5), True); arch = [(math.cos(a) * .3, .5 + math.sin(a) * .3) for a in [math.pi * i / 12 for i in range(13)]]
    for i in range(12): a = math.pi * (i + .5) / 12; box(.1, .1, .085, (math.cos(a) * .315, -.27, .47 + math.sin(a) * .315), d, .012, (0, 90 - math.degrees(a) + 90, 0))
    [box(.1, .1, .115, (s * .315, -.27, .06 + i * .12), d, .012) for s in (-1, 1) for i in range(4)]; [window(s * .56, -.255, .62, .12, .24, depth=.03, frame=d) for s in (-1, 1)]
    [box(.05, .62, .035, (-.28 + i * .056, -.6, .05), M('dark_wooden_planks', .6, light=1.7), .006) for i in range(11)]; [tube([(s * .3, -.88, .08), (s * .29, -.55, .34), (s * .26, -.27, .7)], .009, iron()) for s in (-1, 1)]
    tufts(around(24, 1.38, .72, 9)); tufts([(-.62, -.36, .4), (.66, -.36, .36), (-1.2, -.4, .36)], 'shrub_02', (1.4, 1.7, 1)); shoot('castle', (-150, -300, 300, 350))
@pic
def ship():
    parts = scanned('dutch_ship_medium', (.12, .15, -.22), (0, 0, 180), h=3.0)
    shoot('ship', (-150, -265, 330, 300), floor_z=-.02)
@pic
def whirl():
    """A whirlpool: water turning down into a funnel, ringed by rocks."""
    X, Y, F = grid(-1.5, 1.5, -1.4, 1.5, .02); y = Y - .08; R = np.hypot(X, y); a = np.arctan2(y, X); s = np.sin(a * 3 + 7.5 * np.log(R + .08)); Z = .16 - .62 * np.exp(-(R / .36) ** 1.2) + s * .035 * sstep(1.25, .5, R) * sstep(.02, .3, R) + fractal2(X, Y, 1.6, 4, 3) * .03
    m = bpy.data.materials.new('whirl'); q = Nodes(m); d, f = attr(q, 'deep'), attr(q, 'foam'); q.set(q.b.inputs['Base Color'], q.mix(q.math('MULTIPLY', f, q.ramp(q.noise(15, 7, 2), (.36, 0), (.56, 1))), q.ramp(d, (0, '#39b8bb'), (.45, '#0d7796'), (1, '#04283f')), (.93, .97, .98, 1))); q.b.inputs['Roughness'].default_value = .08; q.b.inputs['IOR'].default_value = 1.33; q.l.new(q.bump(q.noise(7, 6, 1.5), .04), q.b.inputs['Normal'])
    k = F[(R.ravel()[F] < 1.27).all(1)]; sheet(X, Y, Z, k, m, dict(deep=sstep(1.2, .05, R), foam=np.maximum(sstep(.35, .95, s) * sstep(1.2, .8, R) * sstep(.05, .25, R), sstep(1.08, 1.22, R)))); r = random.Random(8)
    L = [(math.cos(t) * r.uniform(1.24, 1.36), .08 + math.sin(t) * r.uniform(1.22, 1.32), -.1, r.uniform(.34, .62), r.uniform(0, 360)) for t in [i / 26 * 2 * math.pi + r.uniform(-.05, .05) for i in range(26)]]; rocks([l for l in L if l[1] > -5][::2], 'boulder_01'); rocks(L[1::2], 'namaqualand_boulder_04')
    for x, y0, c in ((-1.0, -.62, '#c8281c'), (1.08, .3, '#1f8a4c')): buoy(x, y0, .14, c)
    shoot('whirl', (-150, -135, 300, 225), ground=False)
def buoy(x, y, z, c, s=1): m = mark(); p = M('metal_plate', .5, c, metal=.2, rough=.8); cyl(.17, .16, (0, 0, .06), p, .15, .03); cyl(.05, .4, (0, 0, .3), p, .035); [rod((math.cos(a) * .13, math.sin(a) * .13, .12), (math.cos(a) * .04, math.sin(a) * .04, .46), .01, p) for a in (0, 1.57, 3.14, 4.71)]; cyl(.05, .07, (0, 0, .53), plain('#ffe9b0', .2, glow=3), .04); cyl(.055, .02, (0, 0, .575), p); group((x, y, z), (5, -8, 0), s, m)
@pic
def swirl():
    """Foam turning on the water, seen from above."""
    X, Y, F = grid(-1.05, 1.05, -1.05, 1.05, .012); R = np.hypot(X, Y); a = np.arctan2(Y, X); n = fractal2(X + 3, Y + 3, 3.2, 5, 4); s = np.sin(a * 3 + 8.5 * np.log(R + .1) + n * 1.3); A = sstep(.35, .95, s) * sstep(1.03, .75, R) * sstep(.05, .2, R) * sstep(-.35, .35, fractal2(X + 9, Y + 9, 9, 5, 6) + .25 * s)
    m = bpy.data.materials.new('foam'); q = Nodes(m); q.b.inputs['Base Color'].default_value = (.95, .98, 1, 1); q.set(q.b.inputs['Alpha'], q.math('MULTIPLY', attr(q, 'a'), .92)); sheet(X, Y, X * 0, F, m, dict(a=A)); shoot('swirl', (-105, -105, 210, 210), tilt=90, ground=False)
@pic
def mill():
    b = M('castle_brick_01', 1.0, light=1.35, bump=.03, moss=.3); pw = M('white_plaster_02', 1.1, '#f1e8d6', bump=.018, grime=.7); cyl(.76, .3, (0, 0, .15), b, .7, .02, n=64); cyl(.62, 1.45, (0, 0, 1.0), pw, .43, .01, n=72); cyl(.47, .07, (0, 0, 1.75), oak(.6), .5, .01)
    o = turned([(.54, 0), (.5, .14), (.38, .34), (.18, .5), (0, .55)], (0, 0, 1.78), M('thatch_roof_angled', .8, '#d2a75c', light=1.5, bump=.05)); rough_up(o, .025, 5); rod((0, -.35, 1.95), (0, -.66, 1.93), .05, oak(.5)); cyl(.09, .12, (0, -.64, 1.93), iron(), rot=(90, 0, 0), bevel=.02)
    door(0, -.61, .28, .32, .58, M('blue_painted_planks', .4, '#7a4a22', worn=.5), True); carved('1+1', .2, (0, -.55, 1.17), brass(), -7); window(-.3, -.46, 1.3, .13, .17, depth=.08); window(.3, -.46, 1.3, .13, .17, depth=.08); [box(.44, .15, .08, (0, -.92 + i * .1, .04 + i * .08), b, .01) for i in range(3)]
    sack = cloth('#cdb48a', 'rough_linen', .3)
    for x, y, s in ((-.86, -.38, .19), (-.62, -.62, .17), (.86, -.42, .18)): o = ball(s, (x, y, s * .95), sack, (.9, .75, 1.25)); rough_up(o, .03, 5); cyl(.03, .06, (x, y, s * 2.2), sack, .06)
    scanned('wine_barrel_01', (.98, -.08, 0), h=.42); tufts(around(24, 1.15, .85, 14)); shoot('mill', (-150, -245, 300, 290))
@pic
def blades():
    w = oak(.6, light=1.2); sail = cloth('#efe6d0', 'rough_linen', .3)
    for i in range(4):
        m = mark(); box(.05, .045, 1.14, (0, 0, .57), w, .008); [box(.3, .02, .018, (.16, 0, .26 + k * .12), w, .003) for k in range(8)]; [box(.016, .02, .88, (x, 0, .68), w, .003) for x in (.1, .2, .3)]
        X, Z, F = grid(.03, .3, .3, 1.1, .02); sheet(X, -.02 - .03 * np.sin((X - .03) / .27 * math.pi), Z, F, sail, {}); group((0, 0, 0), (0, i * 90, 0), since=m)
    cyl(.09, .12, (0, -.05, 0), iron(), rot=(90, 0, 0), bevel=.025); shoot('blades', (-125, -125, 250, 250), tilt=0, ground=False)
def lavamat():
    if 'lava' in MATS: return MATS['lava']
    m = bpy.data.materials.new('lava'); q = Nodes(m); d, r, h = q.scan('dark_rock', .8); n = q.noise(4.5, 8, 1.2); f = q.ramp(n, (.44, 1), (.56, 0)); q.set(q.b.inputs['Base Color'], q.mix(1, d, (.25, .22, .2, 1), 'MULTIPLY')); q.set(q.b.inputs['Emission Color'], q.ramp(n, (.32, '#ffd86a'), (.44, '#ff7a14'), (.56, '#b51d02'))); q.set(q.b.inputs['Emission Strength'], q.math('MULTIPLY', f, 7)); q.l.new(q.bump(n, .06), q.b.inputs['Normal']); MATS['lava'] = m; return m
@pic
def volcano():
    X, Y, F = grid(-1.55, 1.55, -1.5, 1.5, .014); R = np.hypot(X, Y); a = np.arctan2(Y, X); n = fractal2(X + 5, Y + 5, 1.1, 6, 3); ridge = np.abs(np.sin(a * 7 + n * 2.2)); prof = 1.92 * np.clip(1 - R / 1.42, 0, 1) ** 1.25 * 1.42
    Z = np.minimum(prof, 1.92) + (n * .12 - ridge * .1) * sstep(1.4, .9, R) * sstep(.1, .5, R); rim = .4 + n * .05; Z = np.where(R < rim, np.minimum(Z, 1.62 + .16 * (R / rim) ** 3 + 0 * R), Z); Z -= sstep(1.3, 1.5, R) * .2
    run = np.exp(-((X - .05 - .09 * np.sin(Y * 6)) / (.1 + .05 * R)) ** 2) * (Y < 0) * sstep(1.02, .85, R); run = np.maximum(run, np.exp(-((X + .34 + .12 * np.sin(Y * 5 + 1)) / .07) ** 2) * (Y < 0) * sstep(.78, .62, R)); hot = np.maximum(sstep(.35, .7, run), sstep(rim + .02, rim - .05, R)); Z -= run * .03 * (R > rim)
    m = bpy.data.materials.new('volc'); q = Nodes(m); d, r, h = q.scan('aerial_rocks_02', 1.8); d2, _, h2 = q.scan('dark_rock', 1.2); hz = attr(q, 'hz'); H = attr(q, 'hot'); no = q.noise(5, 8, 1.2); c = q.mix(hz, q.mix(1, d, (.95, .78, .66, 1), 'MULTIPLY'), q.mix(1, d2, (.5, .42, .4, 1), 'MULTIPLY')); q.set(q.b.inputs['Base Color'], q.mix(H, c, (.02, .015, .012, 1))); f = q.math('MULTIPLY', H, q.ramp(no, (.46, 1), (.6, .06))); q.set(q.b.inputs['Emission Color'], q.ramp(no, (.36, '#ffb02a'), (.45, '#ff4a06'), (.58, '#8a0f00'))); q.set(q.b.inputs['Emission Strength'], q.math('MULTIPLY', f, 2.6)); q.b.inputs['Roughness'].default_value = .9; q.l.new(q.bump(q.math('ADD', h, h2), .07), q.b.inputs['Normal'])
    sheet(X, Y, Z, F[(R.ravel()[F] < 1.46).all(1)], m, dict(hot=hot, hz=sstep(.7, 1.6, Z)))
    k = mark(); st = steel(); cyl(.42, .16, (0, 0, 0), M('castle_brick_01', .7, light=1.1), bevel=.03, n=64); cyl(.35, .1, (0, 0, .07), st, bevel=.02, n=64); ring(.31, .018, (0, 0, .125), brass()); [cyl(.022, .04, (math.cos(t) * .27, math.sin(t) * .27, .13), brass(), bevel=.008, n=16) for t in [i * math.pi / 6 for i in range(12)]]; ring(.15, .016, (0, 0, .2), brass()); [rod((0, 0, .2), (math.cos(t) * .2, math.sin(t) * .2, .2), .014, brass()) for t in [i * math.pi / 3 for i in range(6)]]; cyl(.05, .1, (0, 0, .18), brass(), bevel=.01); group((0, -1.12, .5), (72, 0, 0), since=k)
    rocks([(-1.25, -.6, -.03, .4, 0), (1.25, -.55, -.03, .45, 90), (.72, -1.05, -.02, .24, 40), (-.7, -1.1, -.02, .2, 200)], 'boulder_01'); shoot('volcano', (-155, -220, 310, 300))
@pic
def studio():
    pw = M('white_plaster_02', 1.1, '#f4dfd6', bump=.015, grime=.55); tr = oak(.6); box(1.86, .95, 1.0, (-.1, .15, .5), pw, .015); [box(.06, .98, 1.02, (-.1 + s * .92, .15, .51), tr, .008) for s in (-1, 1)]; gable(1.88, .56, .92, (-.1, .15, 1.0), M('raw_plank_wall', .8, light=1.2)); roof(1.9, 1.0, .62, (-.1, .15, .98), M('roof_slates_02', .9, '#2f8f86', bump=.03), .13, .05)
    X, Y, F = grid(-.95, .95, 0, .42, .02); 
    aw = bpy.data.materials.new('awning'); q = Nodes(aw); sep = q.n.new('ShaderNodeSeparateXYZ'); q.l.new(q.tc.outputs['Object'], sep.inputs[0]); w = q.math('GREATER_THAN', q.math('SINE', q.math('MULTIPLY', sep.outputs[0], 23)), 0); d, r, h = q.scan('rough_linen', .3); q.set(q.b.inputs['Base Color'], q.mix(1, q.mix(w, lin('#f3ead8'), lin('#d9642a')), q.mix(.5, (1, 1, 1, 1), d), 'MULTIPLY')); q.b.inputs['Roughness'].default_value = .85; q.l.new(q.bump(h, .005), q.b.inputs['Normal'])
    sheet(X - .1, -.34 - Y * .8, 1.04 - Y * .42 - .03 * np.abs(np.sin(X * 11.5)) * (Y / .42), F, aw, {}); [rod((-.1 + s * .93, -.34, .84), (-.1 + s * .93, -.67, .87), .01, iron()) for s in (-1, 1)]
    door(-.7, -.34, 0, .34, .68, M('blue_painted_planks', .4, '#5c3a94', worn=.5)); window(.02, -.33, .52, .42, .36)
    m = mark(); [rod(a, b, .02, tr) for a, b in (((-.24, 0, 0), (-.03, .06, .98)), ((.24, 0, 0), (.03, .06, .98)), ((0, .4, 0), (0, .08, .98)))]; box(.6, .05, .03, (0, -.03, .26), tr, .006); box(.58, .03, .46, (0, -.0, .52), cloth('#f5f0e6', 'rough_linen', .2), .004)
    for x, z, s, c in ((-.14, .55, .1, '#1f6fc4'), (-.02, .64, .08, '#e0a01e'), (.12, .56, .09, '#c8281c'), (.04, .44, .1, '#2f9a4a'), (-.16, .4, .06, '#7a3fb8')): o = ball(s, (x, -.02, z), plain(c, .28, coat=.4), (1, .16, .8)); rough_up(o, .03, 9)
    group((.6, -.72, 0), (-6, 0, -10), since=m); m = mark(); rod((0, 0, 0), (0, 0, 1.3), .05, M('blue_painted_planks', .4, '#e0a01e', worn=.5, coat=.3), .065); cyl(.07, .22, (0, 0, 1.38), brass(), .085); o = turned([(.08, 0), (.115, .1), (.1, .28), (.04, .44), (0, .5)], (0, 0, 1.48), plain('#c8281c', .3, coat=.5, bump=.02, scale=40)); rough_up(o, .02, 12); group((1.08, -.3, 0), (0, 5, 0), since=m)
    for x, y, c, s in ((-1.18, -.5, '#1f6fc4', .13), (-.98, -.74, '#e0a01e', .11), (.2, -.86, '#c43d74', .11)): cyl(s, s * 1.9, (x, y, s * .95), steel(), bevel=.008); ring(s, .008, (x, y, s * 1.9), steel()); cyl(s * .92, .02, (x, y, s * 1.8), plain(c, .1, coat=1), bevel=.002); tube([(x - s, y, s * 1.5), (x - s * .4, y - s * 1.2, s * 1.1), (x + s, y, s * 1.5)], .005, steel()); o = ball(s * .5, (x - s * .5, y - s * .8, s * 1.4), plain(c, .1, coat=1), (.4, .3, 1.1))
    tufts(around(18, 1.35, .8, 21)); shoot('studio', (-150, -245, 300, 300))

# ---------- the snowy island ----------
def feathers(o, colour, n=60000, L=.03, seed=1): return fur(o, int(n * min(1, QUICK * 1.4)), lambda P: np.full(len(P), L), colour, lambda P: np.stack([P[:, 0] * .2, P[:, 1] * 0, np.full(len(P), -1.)], 1), .0026, seed, .15, .92)
def knit(c): return cloth(c, 'jersey_melange', .16)
def penguin(hat='#b8202a', wing=(20, -20), spin=0, scale=1):
    """A king penguin with real plumage, looking to -y, in a knitted bobble hat."""
    m = mark(); sk = plain('#14171c', .5); pale = plain('#d9d8d0', .6)
    for s in (-1, 1): [ball(.05, (s * .16 + (f - 1) * .055, -.2 - .03 * (f == 1), .04), plain('#3a3230', .55, bump=.01), (1, 2.1, .6)) for f in range(3)]; ball(.1, (s * .16, -.06, .06), plain('#3a3230', .55, bump=.01), (1, 1.2, .6))
    b0 = mark(); turned([(0, 0), (.26, .02), (.39, .14), (.425, .36), (.4, .62), (.32, .86), (.235, 1.02), (0, 1.1)], (0, 0, .06), sk); ball(.33, (0, -.09, .46), sk, (1, .98, 1.2)); ball(.26, (0, -.02, 1.2), sk, (1, 1.04, 1)); ball(.2, (0, 0, 1.0), sk, (1.1, 1, 1.2)); ball(.13, (0, .33, .1), sk, (1, 1.2, .5)); body = melt(b0, .018, pale, 6)
    def col(P):
        x, y, z = P.T; e = np.abs(x); belly = sstep(.02, -.1, y + (e / .4) ** 3 * .22) * sstep(.98, .9, z); warm = sstep(.7, .95, z) * belly; patch = sstep(.1, .06, np.sqrt((y + .02) ** 2 + ((z - 1.13) * .7) ** 2)) * (e > .12)
        c = np.array([.012, .016, .024])[None] * (1 - belly[:, None]) + np.array([.78, .78, .74])[None] * belly[:, None]; c = c * (1 - warm[:, None]) + np.array([.85, .42, .05])[None] * warm[:, None]; c = np.where((sstep(.55, .3, y) * (y > .05))[:, None] > .5, c + np.array([.03, .04, .055]), c); return c * (1 - patch[:, None]) + np.array([.9, .4, .03]) * patch[:, None]
    fur(body, int(170000 * min(1, QUICK * 1.4)), lambda P: .034 * sstep(.05, .07, np.minimum(np.linalg.norm(P - [.115, -.215, 1.24], axis=1), np.linalg.norm(P - [-.115, -.215, 1.24], axis=1))), col, lambda P: np.stack([P[:, 0] * .2, P[:, 1] * 0, np.full(len(P), -1.)], 1), .0026, 1, .15, .92)
    for s, a in ((-1, wing[0]), (1, wing[1])): w0 = mark(); [ball(.1 - i * .006, (0, .0, -.05 - i * .075), sk, (.42, 1.15, 1)) for i in range(8)]; o = melt(w0, .014, sk, 5); feathers(o, lambda P: np.tile([.014, .018, .027], (len(P), 1)), 30000, .02); group((s * .35, 0, .92), (0, a, 0), since=w0)
    for s in (-1, 1): ball(.054, (s * .115, -.2, 1.24), plain('#efece4', .4), (1, .8, 1)); ball(.044, (s * .118, -.224, 1.24), glossy_eye()); ball(.006, (s * .12 - .012, -.264, 1.256), plain('#ffffff', .3, glow=2.5))
    k = mark(); turned([(.075, 0), (.06, .1), (.032, .22), (.008, .32)], (0, 0, 0), plain('#1a1a1c', .3, coat=.4)); turned([(.05, 0), (.042, .1), (.018, .22), (0, .27)], (0, .03, .01), plain('#e07a28', .3, coat=.4)); group((0, -.22, 1.17), (100, 0, 0), (1, 1, .82), k)
    if hat: h0 = mark(); o = turned([(.24, 0), (.25, .1), (.21, .24), (.11, .34), (0, .36)], (0, .05, 1.36), knit(hat), (-9, 0, 0)); rough_up(o, .02, 5); o = ring(.238, .045, (0, .05, 1.37), knit('#efe9dc'), (-9, 0, 0), (1, 1, 1.35)); rough_up(o, .015, 12); o = ball(.085, (0, .11, 1.75), knit('#efe9dc')); fur(o, 5000, lambda P: np.full(len(P), .05), lambda P: np.tile([.85, .82, .75], (len(P), 1)), lambda P: np.random.default_rng(1).normal(0, 1, P.shape), .003, 4, .5, .3)
    group((0, 0, 0), (0, 0, spin), scale, m)
def igloo(s=1, loc=(0, 0, 0), rot=0, glow=True):
    """Blocks of packed snow, laid in rings."""
    m = mark(); r = random.Random(4); sm = snowmat('#dfeaf6', .04); R = .8; rows = 6; ball(.74, (0, 0, 0), ice('#cfe6f5', '#8fc3e0'), (1, 1, 1.03))
    for j in range(rows):
        t0, t1 = j / rows * 1.36, (j + 1) / rows * 1.36; tm = (t0 + t1) / 2; n = max(4, round(2 * math.pi * R * math.cos(tm) / .3))
        for i in range(n):
            a = (i + (j % 2) * .5) / n * 2 * math.pi
            if abs((a + math.pi / 2 + math.pi) % (2 * math.pi) - math.pi) < .42 and j < 3: continue
            k = mark(); w = 2 * math.pi * R * math.cos(tm) / n; o = box(w * .955, .13, R * (t1 - t0) * .95, (0, 0, 0), sm, .028); rough_up(o, .012, 7, 0, i + j * 20); group((math.cos(a) * math.cos(tm) * R, math.sin(a) * math.cos(tm) * R, math.sin(tm) * R), (-math.degrees(tm), 0, math.degrees(a) + 90), since=k) if False else group((math.cos(a) * math.cos(tm) * R, math.sin(a) * math.cos(tm) * R, math.sin(tm) * R), (math.degrees(tm), 0, math.degrees(a) - 90), since=k)
    cyl(.24, .12, (0, 0, .83), sm, .16, .04)
    for d in (0, 1):
        for i in range(7): a = math.pi * (i + .5) / 7; k = mark(); o = box(.185, .2, .13, (0, 0, 0), sm, .03); rough_up(o, .01, 7, 0, i + d * 9); group((math.cos(a) * .36, -.78 - d * .2, .12 + math.sin(a) * .38), (0, 90 - math.degrees(a), 0), since=k)
    cut([(-.29, 0), (.29, 0), (.29, .16)] + [(math.cos(a) * .29, .13 + math.sin(a) * .31) for a in [i * math.pi / 10 for i in range(11)]] + [(-.29, .16)], .02, (0, -.8, 0), plain('#ff9a3c', .6, glow=1.2) if glow else darkhole(), .002); [ball(.2, (x, y, -.03), sm, (1.5, 1, .5)) for x, y in ((-.62, -.6), (.66, -.55))]
    group(loc, (0, 0, rot), s, m)
def snowbank(L):
    """Soft snow lying around a place."""
    m = mark(); [ball(r, (x, y, 0), snowmat(), (1.5, 1.1, z)) for x, y, r, z in L]; o = melt(m, .03, snowmat(), 10); rough_up(o, .03, 3); return o
def signpost(x, y, h, words=1):
    w = oak(.6, light=1.2, snow=.35); rod((x, y, -.05), (x, y, h), .038, M('pine_bark', .4, light=1.4))
def fish(loc, rot=(0, 0, 0), s=1):
    """A real fish: orange scales, fins with rays."""
    m = mark(); n, k = 30, 20; V = []; prof = lambda t: .2 * math.sin(math.pi * min(1, t * 1.03 + .02)) ** .75 * (1 - .45 * t) + .012
    for i in range(n):
        t = i / (n - 1)
        for j in range(k): a = j / k * 2 * math.pi; V.append((.45 - t * .86, math.cos(a) * prof(t) * .5, math.sin(a) * prof(t)))
    F = [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for i in range(n - 1) for j in range(k)] + [tuple(range(k))[::-1]]; me = bpy.data.meshes.new('fish'); me.from_pydata(V, [], F); o = bpy.data.objects.new('fish', me); bpy.context.collection.objects.link(o)
    if 'fish' not in MATS:
        mt = bpy.data.materials.new('fish'); q = Nodes(mt); sep = q.n.new('ShaderNodeSeparateXYZ'); q.l.new(q.tc.outputs['Object'], sep.inputs[0]); vo = q.n.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 26; q.l.new(q.tc.outputs['Object'], vo.inputs['Vector']); q.set(q.b.inputs['Base Color'], q.mix(q.ramp(vo.outputs[0], (.2, 0), (.6, .55)), q.ramp(q.math('ADD', sep.outputs[2], .5), (.36, '#f3d9b4'), (.5, '#ee7a22'), (.66, '#b83508')), lin('#7a2404'))); q.b.inputs['Roughness'].default_value = .22; q.b.inputs['Metallic'].default_value = .25; q.b.inputs['Coat Weight'].default_value = .7; q.l.new(q.bump(vo.outputs[0], .008), q.b.inputs['Normal']); MATS['fish'] = mt
    done(o, MATS['fish']); fin = plain('#e8641a', .3, coat=.4, sss=.3); cut(smooth([(-.36, .03), (-.68, .24), (-.62, .06), (-.6, 0), (-.62, -.06), (-.68, -.24), (-.36, -.03)], 5), .014, (0, 0, 0), fin, .004); cut(smooth([(.12, .17), (0, .33), (-.2, .25), (-.2, .11)], 5), .012, (0, 0, 0), fin, .003); cut(smooth([(.05, -.02), (-.14, .05), (-.16, -.12)], 5, True), .01, (0, -.1, -.03), fin, .003, (12, 0, 0)); ball(.034, (.3, -.075, .045), plain('#f4e6c0', .2)); ball(.021, (.302, -.1, .046), glossy_eye()); group(loc, rot, s, m)
@pic
def penguinbay():
    snowbank([(-.9, .3, .5, .4), (.2, .7, .6, .4), (1.0, .35, .45, .35), (.5, -.55, .4, .22), (-1.0, -.5, .3, .3)]); igloo(1.0, (-.42, .4, .03), -14); m = mark(); penguin(spin=14); group((.6, -.42, .05), s=.9, since=m)
    signpost(1.12, .2, 1.5); m = mark(); box(.78, .05, .36, (0, 0, 0), oak(.7, light=1.2, snow=.5), .02); fish((0, -.07, -.01), s=.52); group((1.05, .13, 1.32), (0, 5, 0), since=m); [cut([(-.02, 0), (.02, 0), (0, -r)], .02, (.75 + i * .08, .1, 1.15 - i * .003), ice(), .004) for i, r in enumerate((.08, .14, .06, .11, .16, .07, .1, .05))]
    shoot('penguinbay', (-150, -250, 300, 300))
def lattice(x, y, z0, z1, w, mat, n):
    for sx in (-1, 1):
        for sy in (-1, 1): rod((x + sx * w, y + sy * w, z0), (x + sx * w, y + sy * w, z1), .026, mat)
    for i in range(n):
        a, b = z0 + (z1 - z0) * i / n, z0 + (z1 - z0) * (i + 1) / n; f = 1 if i % 2 else -1
        for s in (-1, 1): rod((x - f * w, y + s * w, a), (x + f * w, y + s * w, b), .015, mat); rod((x + s * w, y - f * w, a), (x + s * w, y + f * w, b), .015, mat); rod((x - w, y + s * w, b), (x + w, y + s * w, b), .015, mat); rod((x + s * w, y - w, b), (x + s * w, y + w, b), .015, mat)
@pic
def crane():
    dk = M('weathered_planks', 1.1, light=2.2, bump=.02, snow=.25); r = random.Random(6); y1 = M('metal_plate', .8, '#e8a010', metal=.15, rough=.85, bump=.006); [box(.155, 1.3, .06, (-1.2 + i * .163, 0, .33), dk, .008, (0, 0, r.uniform(-1, 1))) for i in range(16)]
    for x in (-1.15, 0, 1.15): [rod((x, y, -.1), (x, y, .34 if y > 0 else .5), .055, M('pine_bark', .5, light=1.3), .05, .012) for y in (-.6, .55)]
    box(.72, .72, .16, (-.55, .15, .44), M('concrete_wall_007', .8, snow=.3), .02); lattice(-.55, .15, .52, 2.05, .2, y1, 6); cyl(.26, .08, (-.55, .15, 2.09), iron(), bevel=.01)
    cab = M('metal_plate', .8, '#b8281c', metal=.15, rough=.85, bump=.006, snow=.5); box(.5, .5, .44, (-.55, .15, 2.36), cab, .03); window(-.5, -.1, 2.4, .3, .22, True, iron(), .03)
    for s in (-1, 1): rod((-1.3, .15 + s * .09, 2.62), (1.12, .15 + s * .09, 2.62), .018, y1)
    rod((-1.2, .15, 2.78), (.95, .15, 2.78), .016, y1); [(rod((-1.25 + i * .17, .06, 2.62), (-1.17 + i * .17, .15, 2.78), .009, y1), rod((-1.17 + i * .17, .15, 2.78), (-1.08 + i * .17, .06, 2.62), .009, y1)) for i in range(13)]; rod((-.55, .15, 2.55), (-.55, .15, 2.96), .02, y1); [rod((-.55, .15, 2.94), (x, .15, 2.78), .006, iron()) for x in (.85, -1.15)]; box(.3, .3, .3, (-1.2, .15, 2.5), M('concrete_wall_007', .6), .02)
    rod((.92, .15, 2.6), (.92, .15, 1.62), .008, iron()); box(.08, .05, .12, (.92, .15, 1.6), y1, .015); [rod((.92, .15, 1.55), (.92 + sx * .22, .15 + sy * .2, 1.32), .006, iron()) for sx in (-1, 1) for sy in (-1, 1)]; woodbox(.5, (.92, .15, .82)); woodbox(.46, (.18, -.3, .36), 8); woodbox(.46, (.74, -.36, .36), -6, '#2f6f9e'); shoot('crane', (-175, -270, 330, 325))
def woodbox(w=.6, loc=(0, 0, 0), turn=0, col=None):
    """A nailed crate: boards inside, a stronger frame outside."""
    m = mark(); a = oak(.55, light=1.15) if not col else oak(.8, tint=col, light=1.7); f = oak(.5, light=.8) if not col else oak(.7, tint=col, light=1.1); n = 5; r = random.Random(3); box(w * .9, w * .9, w * .9, (0, 0, w / 2), darkhole(), .002)
    for i in range(n):
        q = (i + .5) / n - .5; z = w * (.5 + q * .92)
        for s in (-1, 1): box(w * .9, w * .04, w * .92 / n - .012, (0, s * w * .455, z), a, .006); box(w * .04, w * .9, w * .92 / n - .012, (s * w * .455, 0, z), a, .006)
        box(w * .92, w * .92 / n - .012, w * .04, (0, q * w * .92, w * .955), a, .006)
    for s in (-1, 1):
        for t in (-1, 1): box(w * .13, w * .04, w, (s * w * .435, t * w * .49, w / 2), f, .008); box(w * .04, w * .13, w, (s * w * .49, t * w * .435, w / 2), f, .008); box(w * .76, w * .04, w * .13, (0, t * w * .49, w * (.5 + s * .435)), f, .008); box(w * .04, w * .76, w * .13, (t * w * .49, 0, w * (.5 + s * .435)), f, .008); t > 0 and box(w * .13, w * .98, w * .04, (s * w * .435, 0, w * .985), f, .008); [cyl(w * .016, .01, (s * w * .435 + d * w * .03, t * w * .512, w * z), iron(), rot=(90, 0, 0), bevel=.002, n=10) for d in (-1, 1) for z in (.08, .92)]
    group(loc, (0, 0, turn), since=m)
def robot(s=1, loc=(0, 0, 0), rot=(0, 0, 0), wave=True):
    """A walking robot of worn painted steel, with hoses and round eyes."""
    m = mark(); b, d, br = M('metal_plate', .7, '#3f93b4', metal=.35, rough=.75, worn=.0, bump=.006, coat=.2), iron(), brass()
    for x in (-.2, .2): rod((x, 0, .1), (x, 0, .42), .06, d); [ring(.066, .012, (x, 0, .16 + i * .04), plain('#17191b', .6)) for i in range(6)]; box(.24, .38, .12, (x, -.05, .06), M('metal_plate', .5, '#b8281c', metal=.3, bump=.006), .035)
    box(.8, .54, .72, (0, 0, .76), b, .09, None); box(.52, .03, .36, (0, -.275, .8), steel(), .015); [cyl(.018, .02, (sx * .23, -.295, .8 + sz * .15), d, rot=(90, 0, 0), bevel=.004, n=12) for sx in (-1, 1) for sz in (-1, 1)]
    [(cyl(.05, .02, (-.14 + i * .14, -.295, .88), br, rot=(90, 0, 0), bevel=.006), ball(.036, (-.14 + i * .14, -.305, .88), plain(c, .1, coat=1, glow=1.2), (1, .5, 1))) for i, c in enumerate(('#e02818', '#f0a818', '#28b040'))]; cyl(.085, .02, (-.1, -.295, .72), plain('#f2ecd8', .4), rot=(90, 0, 0)); ring(.085, .012, (-.1, -.305, .72), br, (90, 0, 0)); rod((-.1, -.315, .72), (-.05, -.315, .77), .005, plain('#c01818', .4)); [box(.14, .012, .012, (.12, -.295, .68 + i * .035), d, .003) for i in range(4)]
    [ring(.13 - i * .004, .016, (0, 0, 1.13 + i * .025), plain('#17191b', .6)) for i in range(4)]; box(.68, .48, .46, (0, 0, 1.46), b, .11); [(cyl(.125, .05, (x, -.245, 1.5), br, rot=(90, 0, 0), bevel=.015), cyl(.1, .03, (x, -.265, 1.5), plain('#ffe7b0', .3, glow=1.6), rot=(90, 0, 0)), ball(.055, (x, -.28, 1.5), glossy_eye()), ball(.095, (x, -.262, 1.5), glass('#ffffff'), (1, .4, 1))) for x in (-.16, .16)]; box(.3, .02, .07, (0, -.245, 1.31), d, .01); [box(.02, .03, .07, (-.12 + i * .048, -.25, 1.31), steel(), .003) for i in range(6)]
    tube([(0, 0, 1.68), (.01, 0, 1.8), (-.01, 0, 1.92)], .012, d); ball(.05, (-.01, 0, 1.95), plain('#e02818', .1, coat=1, glow=1.4)); [(cyl(.1, .06, (x * .36, 0, 1.48), br, rot=(0, 90, 0), bevel=.015), cyl(.05, .1, (x * .38, 0, 1.48), d, rot=(0, 90, 0))) for x in (-1, 1)]
    for x, a in ((-1, 14), (1, -142 if wave else -14)): k = mark(); ball(.115, (0, 0, 0), br); [ring(.052, .016, (0, 0, -.1 - i * .036), plain('#17191b', .6)) for i in range(9)]; cyl(.06, .1, (0, 0, -.45), b); [rod((sx * .035, 0, -.48), (sx * .075, -.02, -.6), .022, steel()) for sx in (-1, 1)]; [rod((sx * .075, -.02, -.6), (sx * .03, -.03, -.68), .02, steel()) for sx in (-1, 1)]; group((x * .48, 0, 1.0), (0, a, 0), since=k)
    group(loc, rot, s, m)
def gear(R, t, n, mat, hub): pts = [(math.cos(a) * (R if i % 4 in (1, 2) else R * .8), math.sin(a) * (R if i % 4 in (1, 2) else R * .8)) for i in range(n * 4) for a in [(i + (.25 if i % 4 in (0, 2) else -.25)) / (n * 4) * 2 * math.pi]]; hole = [(math.cos(i / 24 * 2 * math.pi) * R * .55, math.sin(i / 24 * 2 * math.pi) * R * .55) for i in range(24)]; cut(pts, t, (0, 0, 0), mat, .008, holes=[hole]); [box(R * 1.2, t * .7, R * .16, (0, 0, 0), mat, .006, (0, a, 0)) for a in (0, 60, 120)]; cyl(R * .2, t * 1.4, (0, 0, 0), hub, rot=(90, 0, 0), bevel=.01)
@pic
def workshop():
    bk = M('red_brick_03', 1.0, light=1.25, bump=.025, grime=.5); st = iron(); box(1.75, 1.1, 1.05, (-.4, .3, .52), bk, .008); box(1.82, 1.16, .06, (-.4, .3, 1.05), M('concrete_wall_007', .8, snow=.5), .012); box(1.8, 1.14, .1, (-.4, .3, .05), M('concrete_wall_007', .8), .012)
    for i in range(3): x = -.98 + i * .58; cut([(-.29, 0), (.29, 0), (.29, .4), (-.29, .1)], 1.1, (x, .3, 1.08), M('corrugated_iron', .8, light=1.2, bump=.02, snow=.75), .01); box(.02, .9, .24, (x + .295, .28, 1.3), plain('#ffcf8a', .3, glow=.8), .002); [box(.03, .02, .28, (x + .3, -.14 + k * .2, 1.3), st, .003) for k in range(5)]
    door(-.78, -.27, .02, .5, .72, M('green_metal_rust', .6, '#2f6a58')); window(.02, -.26, .62, .42, .4, True, st, .04); [box(.42, .02, .012, (.02, -.275, .55 + i * .14), st, .002) for i in range(2)]; cyl(.115, .85, (-1.0, .55, 1.62), M('red_brick_03', .6, light=1.1, bump=.02), .09); cyl(.12, .06, (-1.0, .55, 2.04), M('concrete_wall_007', .5, snow=.5)); m = mark(); gear(.26, .06, 12, brass(), st); group((-.78, -.32, 1.0), since=m); m = mark(); gear(.15, .05, 8, steel(), st); group((-.43, -.32, 1.1), (0, 14, 0), since=m)
    snowbank([(-1.25, -.25, .22, .35), (.1, -.35, .16, .3), (1.25, .1, .35, .4)]); robot(.98, (.72, -.42, 0), (0, 0, -12)); shoot('workshop', (-150, -245, 300, 300))
@pic
def icevillage():
    snowbank([(-1.0, .9, .4, .4), (.2, 1.1, .5, .35), (1.15, .3, .3, .35), (-1.2, -.2, .25, .3)]); igloo(.66, (-.85, .5, 0), -10); igloo(.56, (.72, .9, 0), 8); igloo(.74, (.52, -.42, 0), 10); w = M('weathered_planks', .8, light=2.3, bump=.02)
    for a, b in (((-.5, -.2), (-.08, -.5)), ((-.25, .8), (.25, 1.0)), ((1.0, .22), (.95, .45))):
        t = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])); n = 7; [box(.07, .28, .03, (a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n, .07 + .04 * math.sin(i / n * math.pi)), w, .006, (0, 0, t)) for i in range(n + 1)]
    signpost(-1.05, -.65, 1.2); [cut([(-.26 * s, -.075), (.2 * s, -.075), (.32 * s, 0), (.2 * s, .075), (-.26 * s, .075)][::s], .035, (-1.05 + .08 * s, -.7, z), oak(.5, light=1.25, snow=.4), .01) for s, z in ((1, 1.05), (-1, .84))]
    P = [(-.85 + t * 1.6, .5, 1.5 - .16 * math.sin(t * math.pi)) for t in [i / 16 for i in range(17)]]; tube(P[::2], .006, iron()); [rod((x, .5, 0), (x, .5, 1.52), .025, M('pine_bark', .4, light=1.4)) for x in (-.85, .75)]; [(ball(.032, (P[i][0], .49, P[i][2] - .05), plain(c, .2, glow=5)), cyl(.014, .03, (P[i][0], .49, P[i][2] - .015), iron())) for i, c in zip(range(1, 16, 2), ('#ff8a3a', '#ffd070', '#ff5a4a', '#7fd0ff', '#ffd070', '#ff8a3a', '#7fe08a', '#ff5a4a'))]; shoot('icevillage', (-150, -230, 300, 300))
@pic
def garage():
    wl = M('blue_painted_planks', .8, '#3f7f9e', worn=.6, bump=.015, grime=.4); tr = M('white_plaster_02', .5, '#efece4'); box(1.55, .95, .95, (-.35, .35, .48), wl, .01); gable(1.57, .55, .92, (-.35, .35, .95), wl); roof(1.58, 1.0, .58, (-.35, .35, .94), M('roof_slates_02', .8, light=1.2, bump=.03, snow=.95), .13, .07); [box(.07, .04, .97, (-.35 + s * .75, -.13, .48), tr, .008) for s in (-1, 1)]
    box(1.0, .04, .78, (-.35, -.13, .39), darkhole(), .004); [box(.06, .06, .84, (-.35 + s * .52, -.15, .42), tr, .008) for s in (-1, 1)]; box(1.1, .06, .06, (-.35, -.15, .82), tr, .008); [box(1.0, .03, .055, (-.35, -.13, .78 - i * .06), M('corrugated_iron', .5, light=1.2), .01) for i in range(2)]
    m = mark(); s1 = steel(); cut([(-.035, -.3), (.035, -.3), (.035, .16), (-.035, .16)], .03, (0, 0, 0), s1, .008); cut([(-.11, .32), (-.13, .2), (-.07, .11), (.07, .11), (.13, .2), (.11, .32), (.05, .3), (.05, .21), (-.05, .21), (-.05, .3)], .03, (0, 0, 0), s1, .008); group((-.35, -.16, 1.17), (0, 40, 0), .62, m)
    [box(.07, .62, .22, (x, -.62, .11), M('pine_bark', .4, light=1.3), .02) for x in (.0, .74)]; skiff(1.3, (.36, -.6, .13), (0, 0, -5), '#b8281c'); [cyl(.1, .2, (x, -.75, .1), s1) for x in (-1.0, -.74)]; [cyl(.092, .02, (x, -.75, .195), plain(c, .1, coat=1)) for x, c in ((-1.0, '#2f9a4a'), (-.74, '#e0a01e'))]; scanned('wooden_crate_02', (-1.22, -.25, 0), (0, 0, 20), h=.26, snow=.4); snowbank([(-1.25, .3, .3, .4), (1.05, .4, .4, .35), (.6, .8, .5, .35)]); shoot('garage', (-150, -245, 300, 300))
@pic
def observatory():
    snowbank([(-1.0, -.1, .4, .35), (1.0, .0, .42, .35), (0, .8, .7, .3)]); cw = M('white_plaster_02', 1.0, '#efe9da', bump=.012, grime=.5); cyl(.98, .14, (0, 0, .07), M('castle_brick_01', .9, light=1.3, snow=.4), .94, .02, n=64); cyl(.8, .92, (0, 0, .6), cw, .78, .004, n=80); cyl(.85, .06, (0, 0, 1.06), M('concrete_wall_007', .7, light=1.2), bevel=.012, n=80)
    dm = plain('#cfd6de', .28, .85, bump=.002); X = 48; o = ball(.8, (0, 0, 1.08), dm, (1, 1, .96)); [ring(.803, .006, (0, 0, 1.08), iron(), (90, 0, a), (1, .96, 1)) for a in range(0, 180, 20)]
    m = mark(); [box(.4, .1, .13, (0, -math.cos(t) * .79, math.sin(t) * .76), plain('#0c0f1a', .6), .01, (90 - math.degrees(t) - 90, 0, 0)) for t in [.12 + i * .12 for i in range(11)]]; [box(.045, .13, .13, (s * .22, -math.cos(t) * .8, math.sin(t) * .77), iron(), .006, (-math.degrees(t), 0, 0)) for s in (-1, 1) for t in [.1 + i * .11 for i in range(13)]]; group((0, 0, 1.08), (0, 0, 14), since=m)
    m = mark(); cyl(.15, .75, (0, 0, .05), plain('#eef0f0', .25, coat=.6), bevel=.01); [cyl(.165, .04, (0, 0, z), brass(), bevel=.01) for z in (-.1, .2, .42)]; cyl(.18, .4, (0, 0, .6), plain('#eef0f0', .25, coat=.6), .19); cyl(.205, .07, (0, 0, .8), plain('#22262c', .4)); cyl(.17, .02, (0, 0, .835), plain('#2a3f8a', .02, coat=1), bevel=.002); rod((.2, 0, 0), (.2, 0, .5), .03, plain('#22262c', .4)); group((.13, -.5, 1.42), (42, 0, 14), since=m)
    door(0, -.8, .14, .34, .58, M('blue_painted_planks', .4, '#4a3a8c', worn=.5), True); [window(s * .48, -.64, .66, .16, .26, depth=.06) for s in (-1, 1)]; [box(.55, .16, .07, (0, -1.08 + i * .13, .035 + i * .06), M('castle_brick_01', .7, light=1.3, snow=.4), .01) for i in range(2)]; shoot('observatory', (-150, -270, 300, 325))
@pic
def icepalace():
    """Towers of clear blue ice with snow on every ledge."""
    a, b, sm = ice('#a8dcf5', '#3d8fc8'), ice('#cfeefb', '#6fb6dd'), snowmat(); box(1.5, .75, .98, (0, .15, .49), b, .03); box(1.56, .8, .05, (0, .15, .99), sm, .025); [box(.17, .12, .16, (-.62 + i * .207, -.18, 1.07), b, .02) for i in range(7)]; [cyl(.045, .9, (-.7 + i * .2, -.24, .46), a, .035, .01, n=6) for i in range(8) if i not in (3, 4)]
    for x, y, h, R, c in ((-.95, 0, 1.35, .31, a), (.95, 0, 1.35, .31, a), (-.42, .5, 1.85, .26, b), (.42, .5, 1.85, .26, b), (0, .6, 2.12, .3, a)):
        cyl(R, h, (x, y, h / 2), c, R * .86, .02, n=8); [rod((x + math.cos(t) * R, y + math.sin(t) * R, 0), (x + math.cos(t) * R * .87, y + math.sin(t) * R * .87, h), .02, b if c is a else a) for t in [i * math.pi / 4 for i in range(8)]]; cyl(R * 1.08, .07, (x, y, h), sm, bevel=.03, n=24); cyl(R * 1.04, .78, (x, y, h + .42), a, .008, .008, n=8); cyl(R * .5, .32, (x, y, h + .62), sm, .012, .01, n=8); ball(.03, (x, y, h + .83), glass('#ffffff')); window(x, y - R * .95, h * .66, .1, .2, True, b, .03)
        [cut([(-.018, 0), (.018, 0), (0, -L)], .02, (x + math.cos(t) * R * 1.05, y + math.sin(t) * R * 1.05, h - .02), b, .004) for i, L in enumerate((.12, .2, .09, .16, .22, .1, .14)) for t in [math.pi + (i + .5) * math.pi / 7]]
    cut([(-.24, 0), (.24, 0), (.24, .4), (0, .7), (-.24, .4)], .03, (0, -.24, 0), plain('#ffb45a', .5, glow=1.0), .004); [rod(p, q, .04, sm) for p, q in (((-.27, -.27, 0), (-.27, -.27, .42)), ((.27, -.27, 0), (.27, -.27, .42)), ((-.27, -.27, .42), (0, -.27, .76)), ((.27, -.27, .42), (0, -.27, .76)))]
    m = mark(); [(rod((0, 0, -.16), (0, 0, .16), .012, sm), [rod((0, 0, s * .09), (d * .05, 0, s * .15), .009, sm) for s in (-1, 1) for d in (-1, 1)], group((0, 0, 0), (0, t, 0), since=k)) for t in (0, 60, 120) for k in [mark()]]; group((0, -.27, .9), since=m)
    snowbank([(-1.1, -.35, .3, .4), (.3, -.4, .16, .3), (-.45, -.42, .2, .3), (1.25, .2, .3, .4), (0, 1.0, .6, .3)]); crystals_here(-1.15, -.65, .34); m = mark(); penguin('#5b2d91', (150, -20), 18); group((.95, -.7, 0), s=.46, since=m); shoot('icepalace', (-150, -290, 300, 345))
def crystals_here(x, y, s): crystals(0, 0, s, 0); GROUP[-1].location = (x, y, 0)
@pic
def pine():
    for part, turn, h in (('_a_', 40, 1.95), ('_b_', 160, 1.75), ('_c_', 280, 1.45), ('_c_', 60, 1.2)):
        P = scanned('fir_sapling_medium', (0, 0, 0), (0, 0, turn), h=h, keep=part, snow=.12); brighter(P, (1.6, 2.0, 1.3)); GROUP[-1].scale.x *= 1.3; GROUP[-1].scale.y *= 1.3
    snowbank([(0, 0, .3, .22)]); shoot('pine', (-110, -205, 220, 230), px=1.8)

# ---------- sky, sea and far hills ----------
def cloudbox(name, L, view, px, dens=9, seed=0, grey=1.0):
    """A real cloud: light scattered in a volume of water drops."""
    m = bpy.data.materials.new('cloud'); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear(); out = n.new('ShaderNodeOutputMaterial'); v = n.new('ShaderNodeVolumePrincipled'); l.new(v.outputs[0], out.inputs['Volume']); v.inputs['Color'].default_value = (grey, grey, grey, 1); v.inputs['Anisotropy'].default_value = .25; v.inputs['Emission Strength'].default_value = .2; v.inputs['Emission Color'].default_value = (.86, .92, 1, 1); geo = n.new('ShaderNodeNewGeometry'); acc = None
    def mt(op, a, b): q = n.new('ShaderNodeMath'); q.operation = op; [l.new(x, q.inputs[i]) if isinstance(x, bpy.types.NodeSocket) else setattr(q.inputs[i], 'default_value', x) for i, x in enumerate((a, b))]; return q.outputs[0]
    for x, z, r in L:
        d = n.new('ShaderNodeVectorMath'); d.operation = 'DISTANCE'; l.new(geo.outputs['Position'], d.inputs[0]); d.inputs[1].default_value = (x, 0, z); f = mt('SUBTRACT', 1, mt('DIVIDE', d.outputs['Value'], r)); acc = f if acc is None else mt('MAXIMUM', acc, f)
    no = n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 2.6; no.inputs['Detail'].default_value = 9; no.inputs['Roughness'].default_value = .62; mp = n.new('ShaderNodeMapping'); mp.inputs['Location'].default_value = (seed, 0, 0); l.new(geo.outputs['Position'], mp.inputs[0]); l.new(mp.outputs[0], no.inputs['Vector']); den = mt('ADD', acc, mt('MULTIPLY', mt('SUBTRACT', no.outputs[0], .52), 1.5)); r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .06; r.color_ramp.elements[1].position = .32; l.new(den, r.inputs[0]); l.new(mt('MULTIPLY', r.outputs[0], dens), v.inputs['Density'])
    bpy.ops.mesh.primitive_cube_add(size=1); o = A(); w = view[2] / 100; h = view[3] / 100; o.scale = (w * 1.3, 1.5, h * 1.3); o.location = (view[0] / 100 + w / 2, 0, -(view[1] / 100 + h / 2)); o.data.materials.append(m); GROUP.append(o)
    sc = bpy.context.scene; sc.cycles.volume_bounces = 5; sc.cycles.max_bounces = 9; sc.cycles.volume_step_rate = 1.5; shoot(name, view, px, 4, ground=False, samples=64)
@pic
def cloud3(): cloudbox('cloud3', [(-.75, .25, .55), (-.2, .45, .72), (.45, .4, .62), (.95, .18, .42), (-1.05, .12, .35), (.1, .12, .6)], (-165, -135, 330, 175), 2)
@pic
def cloud1(): cloudbox('cloud1', [(-.6, .2, .5), (0, .42, .66), (.6, .22, .52), (1.0, .1, .32)], (-150, -125, 300, 165), 1.7, seed=7)
@pic
def cloud2(): cloudbox('cloud2', [(-.75, .12, .36), (-.2, .24, .46), (.4, .2, .42), (.85, .1, .3)], (-130, -90, 260, 125), 1.7, seed=13)
@pic
def puff(): cloudbox('puff', [(-.2, 0, .3), (.12, .06, .34), (.35, -.04, .2)], (-65, -48, 130, 90), 1.6, 12, 3, .75)
def mountain(name, W, H, peaks, seed, snowy, view):
    X, Y, F = grid(-W * 1.05, W * 1.05, -1.5, 1.8, .016); E = np.zeros_like(X)
    for x, y, h, r in peaks: E = np.maximum(E, h * np.exp(-(((X - x) / r) ** 2 + ((Y - y) / (r * .9)) ** 2)))
    n = fractal2(X + 40, Y + 40, .9, 7, seed); rd = 1 - np.abs(fractal2(X + 9, Y + 9, 1.0, 6, seed + 1)) * 1.4; Z = E * (.62 + .5 * rd) + n * .13 * sstep(.05, .7, E) - .06
    m = bpy.data.materials.new('mountain'); q = Nodes(m); d, r, h = q.scan('aerial_rocks_02', 1.6); g, _, _ = q.scan('aerial_grass_rock', .9); nz = q.up(); ht = attr(q, 'h'); no = q.noise(3, 7)
    if snowy: c = q.mix(q.ramp(q.math('ADD', q.math('MULTIPLY', nz, .8), q.math('ADD', q.math('MULTIPLY', ht, .5), q.math('MULTIPLY', no, .35))), (.72, 0), (.86, 1)), q.mix(1, d, (.55, .6, .7, 1), 'MULTIPLY'), lin('#e6eef7'))
    else: c = q.mix(q.ramp(q.math('ADD', nz, q.math('MULTIPLY', no, .4)), (.5, 0), (.75, 1)), q.mix(1, d, (.9, .85, .75, 1), 'MULTIPLY'), q.mix(1, g, (.5, 1.1, .35, 1), 'MULTIPLY'))
    q.set(q.b.inputs['Base Color'], c); q.b.inputs['Roughness'].default_value = .95; q.l.new(q.bump(h, .03), q.b.inputs['Normal']); hz = q.n.new('ShaderNodeEmission'); hz.inputs[0].default_value = lin('#9cc4dd'); hz.inputs[1].default_value = .78; mx = q.n.new('ShaderNodeMixShader'); q.set(mx.inputs[0], q.ramp(ht, (0, .74), (.5, .5), (1, .36))); q.l.new(q.b.outputs[0], mx.inputs[1]); q.l.new(hz.outputs[0], mx.inputs[2]); q.l.new(mx.outputs[0], q.n['Material Output'].inputs[0])
    keep = (Z > -.03).ravel(); F = F[keep[F].any(1)]; sheet(X, Y, Z, F, m, dict(h=np.clip(Z / H, 0, 1))); shoot(name, view, 1.5, 9, ground=False)
@pic
def hill1(): mountain('hill1', 2.6, 2.0, [(-.5, .2, 1.75, .85), (.7, .1, 1.35, .75), (-1.45, 0, .8, .6), (1.6, 0, .7, .55), (0, -.4, .7, .9)], 5, False, (-265, -215, 530, 222))
@pic
def hill2(): mountain('hill2', 2.0, 1.4, [(-.4, .2, 1.2, .7), (.6, .1, .85, .6), (-1.1, 0, .55, .45), (1.2, 0, .4, .4)], 21, False, (-205, -145, 410, 152))
@pic
def hill3(): mountain('hill3', 2.6, 2.1, [(-.65, .2, 1.95, .7), (.45, .3, 1.7, .62), (-1.5, .1, 1.0, .5), (1.35, .1, 1.05, .55), (0, -.3, .6, 1.2)], 33, True, (-265, -215, 530, 222))
@pic
def sea():
    """The open sea up to the horizon, seen by a real camera."""
    sc = bpy.context.scene; n = 700; r0 = np.geomspace(3, 900, n).astype('f'); a = np.linspace(-.62, .62, 520, dtype='f'); Rr, Aa = np.meshgrid(r0, a); X, Y = Rr * np.sin(Aa), Rr * np.cos(Aa); Z = (fractal2(X, Y, .22, 5, 2) * .22 + fractal2(X, Y * .5, .05, 3, 4) * .3) * np.clip(1.4 - Rr / 700, .3, 1)
    ny, nx = X.shape; i = np.arange(nx * ny).reshape(ny, nx); F = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); m = bpy.data.materials.new('sea'); q = Nodes(m); fz = attr(q, 'far'); q.set(q.b.inputs['Base Color'], q.mix(fz, lin('#0d78a4'), lin('#0b4f7e'))); q.b.inputs['Roughness'].default_value = .12; q.b.inputs['IOR'].default_value = 1.33; q.l.new(q.bump(q.noise(1.4, 7, .8, (1, 1.8, 1), True), .22), q.b.inputs['Normal'])
    hz = q.n.new('ShaderNodeEmission'); hz.inputs[0].default_value = lin('#8fc0dc'); hz.inputs[1].default_value = .8; mx = q.n.new('ShaderNodeMixShader'); q.set(mx.inputs[0], q.math('MULTIPLY', q.math('POWER', fz, 3), .75)); q.l.new(q.b.outputs[0], mx.inputs[1]); q.l.new(hz.outputs[0], mx.inputs[2]); q.l.new(mx.outputs[0], q.n['Material Output'].inputs[0]); sheet(X, Y, Z, F, m, dict(far=np.log(Rr / 3) / math.log(300)))
    cam = bpy.data.cameras.new('c'); cam.lens = 36; cam.clip_end = 5000; o = bpy.data.objects.new('c', cam); bpy.context.collection.objects.link(o); o.location = (0, 0, 3.0); o.rotation_euler = (rad(90 - 8), 0, 0); sc.camera = o; sc.render.resolution_x, sc.render.resolution_y = 2400, 900; sc.render.filepath = f'{OUT}/sea.png'; sc.cycles.samples = int(48 * QUICK); bpy.ops.render.render(write_still=True)
    from PIL import Image
    im = np.asarray(Image.open(f'{OUT}/sea.png').convert('RGBA')).astype('f'); row = int(np.argmax(im[..., 3].mean(1) > 128)); im = im[row:row + 450]; w = 200; t = np.linspace(0, 1, w)[None, :, None]; body = im[:, w:].copy(); body[:, -w:] = body[:, -w:] * (1 - t) + im[:, :w] * t; body[..., 3] = 255; body[:3, :, 3] = np.array([60, 150, 220])[:, None]; Image.fromarray(body.astype('uint8')).save(f'{OUT}/sea.png')
def fg(L, seed, snow=0):
    pass
@pic
def fern():
    """Leaves and flowers close to the camera."""
    P = brighter(stock('fern_02'), (1.7, 2.1, 1.2)); g = brighter(stock('grass_medium_02'), (1.7, 2.1, 1)); f = stock('flower_gazania') + stock('celandine_01'); r = np.random.default_rng(4); x = r.uniform(-1.25, 1.25, 7); strew(P, x, r.uniform(-.2, .3, 7), x * 0, r, 1.1, 1.7); x = r.uniform(-1.4, 1.4, 60); strew(g, x, r.uniform(-.4, .3, 60), x * 0, r, .6, 1.15); x = r.uniform(-1.2, 1.2, 14); strew(f, x, r.uniform(-.5, 0, 14), x * 0, r, .55, .95); shoot('fern', (-150, -165, 300, 172), 1.7, 14, ground=False)
@pic
def drift():
    X, Y, F = grid(-1.75, 1.75, -1, 1, .02); Z = .75 * np.exp(-((X + .7) / .7) ** 2 - (Y / .7) ** 2) + .95 * np.exp(-((X - .55) / .75) ** 2 - ((Y - .1) / .7) ** 2) + fractal2(X, Y, 1.2, 5, 4) * .12 - .1; sheet(X, Y, Z, F, snowmat(), {}); P = stock('fir_sapling_medium', '_c_', .15); brighter(P, (1.6, 2, 1.3)); r = np.random.default_rng(2); strew(P, np.array([-1.0, -.05, 1.15]), np.array([.2, .4, .3]), np.array([.25, .15, .3]), r, .7, 1.05); shoot('drift', (-170, -150, 340, 157), 1.6, 8, ground=False)

# ---------- stones, stars and boards for the trails and games ----------
def _stone(k):
    def f():
        rk = M('castle_brick_01' if False else 'rock_face', 1.1, light={'done': 1.1, 'open': 1.0, 'shut': .8}[k], bump=.03); r = random.Random(5); pts = [(math.cos(i / 30 * 2 * math.pi) * (.56 + r.uniform(-.018, .018)), math.sin(i / 30 * 2 * math.pi) * (.56 + r.uniform(-.018, .018))) for i in range(30)]; cut(pts, .22, (0, 0, .11), rk, .045, up=False)
        top = {'done': plain('#f2ae14', .3, .35, coat=.5, bump=.002), 'open': plain('#e8701a', .22, coat=.8, bump=.003), 'shut': M('concrete_wall_007', .8, light=.95, bump=.01)}[k]; cyl(.455, .07, (0, 0, .235), top, bevel=.03, n=96); ring(.465, .022, (0, 0, .25), brass() if k != 'shut' else iron()); shoot('stone_' + k, (-70, -66, 150, 132), 1.7, 58, vivid=True)
    RENDER['stone_' + k] = f
for _k in ('done', 'open', 'shut'): _stone(_k)
def starmesh(mat, h=.3):
    P = smooth(star5(1, .5), 6, True); o = cut(P, .16, (0, 0, 0), mat, .05); n = len(P); V = [(x * .9, -.06, z * .9) for x, z in P] + [(0, -.06 - h, 0)]; me = bpy.data.meshes.new('s'); me.from_pydata(V, [], [(i, (i + 1) % n, n) for i in range(n)]); q = bpy.data.objects.new('s', me); bpy.context.collection.objects.link(q); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); me.materials.append(mat); [setattr(p, 'use_smooth', True) for p in me.polygons]; me.set_sharp_from_angle(angle=rad(24)); GROUP.append(q)
def _star(k, mat): RENDER['star_' + k] = lambda: (starmesh(mat()), shoot('star_' + k, (-105, -108, 210, 205), .9, 8, ground=False, vivid=True))
_star('on', lambda: plain('#f0ad1c', .16, 1, bump=.002)); _star('off', lambda: plain('#8d979e', .4, .9, bump=.004))
@pic
def boat_top(): skiff(1.86, (0, 0, 0), (0, 0, 90), '#f0ece0', sail=False); GROUP[-1].scale = (1.0, 1.75, 1.0); ring(.075, .02, (.0, -.35, .3), plain('#d6401f', .35)); box(.02, .62, .02, (.12, .1, .3), oak(.4), .006, (0, 0, 8)); shoot('boat_top', (-60, -110, 120, 220), 2, 90, vivid=True)
def flat(mat, extra=None): bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0)); o = A(); o.data.transform(Matrix.Diagonal((18, 14, 1, 1))); o.data.materials.append(mat); GROUP.append(o); extra and extra()
def _board(k, f): RENDER['board_' + k] = lambda: (f(), shoot('board_' + k, (-700, -525, 1400, 1050), 1.15, 90, ground=False, samples=48))
def _bay():
    X, Y, F = grid(-8, 8, -6.2, 6.2, .035); n = fractal2(X, Y, .13, 4, 3); sheet(X, Y, fractal2(X, Y, .7, 4, 5) * .03, F, watermat(), dict(deep=np.clip(.44 + n * .2, .25, .9), far=X * 0 + 1, cold=X * 0))
def _cave(): flat(M('rock_face', 5.5, '#5d5275', light=1.0, bump=.12, grime=.7))
def _vault():
    p = M('metal_plate', 3.2, '#7c1f3d', metal=.35, rough=.8, bump=.01, grime=.7); flat(darkhole()); [box(3.42, 3.42, .1, (x * 3.5, y * 3.5, 0), p, .03) for x in (-2, -1, 0, 1, 2) for y in (-1.5, -.5, .5, 1.5)]; [cyl(.07, .04, (x * 3.5 + a * 1.55, y * 3.5 + b * 1.55, .06), brass(), bevel=.02, n=20) for x in (-2, -1, 0, 1, 2) for y in (-1.5, -.5, .5, 1.5) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b]
def _icefloor(tint, deep):
    m = bpy.data.materials.new('icefloor'); q = Nodes(m); b = q.b; n = q.noise(.55, 9, .8); vo = q.n.new('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = .55; w = q.n.new('ShaderNodeMix'); w.data_type = 'VECTOR'; w.inputs[0].default_value = .12; q.l.new(q.tc.outputs['Object'], w.inputs['A']); nn = q.n.new('ShaderNodeTexNoise'); nn.inputs['Scale'].default_value = 1.6; nn.inputs['Detail'].default_value = 8; q.l.new(q.tc.outputs['Object'], nn.inputs['Vector']); q.l.new(nn.outputs['Color'], w.inputs['B']); q.l.new(w.outputs[1], vo.inputs['Vector']); cr = q.ramp(vo.outputs[0], (0, 1), (.012, .5), (.05, 0)); c = q.mix(q.ramp(n, (.32, 0), (.68, 1)), lin(deep), lin(tint)); c = q.mix(q.math('MULTIPLY', cr, .55), c, lin('#dff1fb')); fr = q.ramp(q.noise(1.3, 9), (.58, 0), (.74, .5)); q.set(b.inputs['Base Color'], q.mix(fr, c, lin('#e6f1f9'))); q.set(b.inputs['Roughness'], q.math('ADD', .16, q.math('MULTIPLY', fr, .8))); q.l.new(q.bump(q.math('ADD', q.math('MULTIPLY', cr, -.5), n), .04), b.inputs['Normal']); flat(m)
def _camp():
    X, Y, F = grid(-7.4, 7.4, -5.6, 5.6, .05); sheet(X, Y, fractal2(X, Y, .5, 4, 2) * .08, F, landmat(), dict(grass=X * 0 + 1, snow=X * 0, road=X * 0, wet=X * 0)); r = np.random.default_rng(3); g = brighter(stock('grass_medium_01') + stock('grass_medium_02'), (1.7, 2.1, 1)); n = 9000; x, y = r.uniform(-7.2, 7.2, n), r.uniform(-5.4, 5.4, n); strew(g, x, y, x * 0, r, .35, .6); f = stock('flower_gazania') + stock('celandine_01') + stock('flower_empodium'); n = 200; x, y = r.uniform(-7, 7, n), r.uniform(-5.2, 5.2, n); strew(f, x, y, x * 0, r, .4, .7)
_board('bay', _bay); _board('cave', _cave); _board('vault', _vault); _board('ice', lambda: _icefloor('#7fbfe0', '#2f7fae')); _board('dock', lambda: flat(M('weathered_planks', 4.2, light=1.5, bump=.05, grime=.6))); _board('village', lambda: _icefloor('#5aa6b8', '#1d6076')); _board('camp', _camp)
def wide(P, w):
    o, u = [], []
    for i, p in enumerate(P):
        a, b = P[max(0, i - 1)], P[min(len(P) - 1, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); o.append((p[0] - dy / L * w, p[1] + dx / L * w)); u.append((p[0] + dy / L * w, p[1] - dx / L * w))
    cap = lambda p, q: [((p[0] + q[0]) / 2 + math.cos(a) * w, (p[1] + q[1]) / 2 + math.sin(a) * w) for a in [math.atan2(p[1] - q[1], p[0] - q[0]) - math.pi * j / 10 for j in range(1, 10)]]
    return o + cap(o[-1], u[-1]) + u[::-1] + cap(u[0], o[0])
GP = {'and': [(-.44, -.28), (.04, -.28)] + [(.04 + .28 * math.cos(a), .28 * math.sin(a)) for a in [(-90 + i * 12) * math.pi / 180 for i in range(1, 15)]] + [(.04, .28), (-.44, .28)],
      'or': smooth([(-.44, -.28), (-.1, -.28), (.18, -.2), (.44, 0), (.18, .2), (-.1, .28), (-.44, .28)], 6)[:] + [(-.36, .14), (-.34, 0), (-.36, -.14)], 'not': [(-.4, -.28), (.26, 0), (-.4, .28)]}
GP['xor'] = [(x + .04, y) for x, y in GP['or']]; GP['nand'] = GP['and']
def _gate(k, c):
    def f():
        from shapely.geometry import Polygon
        en = plain(c, .4, coat=.25, bump=.002); fr = steel(); cut(GP[k], .16, (0, 0, .08), fr, .03, up=False); q = Polygon(GP[k]).buffer(-.045); cut(list(q.exterior.coords)[:-1], .07, (0, 0, .165), en, .025, up=False)
        if k == 'xor': cut(wide(smooth([(-.44, -.28), (-.36, -.1), (-.36, .1), (-.44, .28)], 6), .035), .18, (-.02, 0, .09), fr, .03, up=False)
        if k in ('not', 'nand'): cyl(.085, .2, (.34 if k == 'not' else .37, 0, .1), brass(), bevel=.03)
        shoot('gate_' + k, (-56, -40, 116, 84), 2.4, 90, vivid=True)
    RENDER['gate_' + k] = f
for _k, _c in (('and', '#3fa2ea'), ('or', '#58b947'), ('xor', '#ee6a9c'), ('not', '#f08a35'), ('nand', '#9a7ce8')): _gate(_k, _c)
def _lamp(on):
    def f():
        g = plain('#ffc84a', .1, coat=1, glow=1.15) if on else glass('#e6ecf2', .03); turned([(0, .84), (.17, .8), (.27, .66), (.28, .5), (.2, .32), (.13, .2), (.12, .12)], (0, 0, 0), g)
        if not on: ball(.24, (0, .1, .56), plain('#7c8794', .3), (1, .3, 1))
        fl = plain('#fff1c0', .4, glow=9) if on else plain('#4a3a2a', .4, 1); tube([(-.07, -.0 if not on else -.27, .3), (-.08, 0 if not on else -.28, .52), (-.03, 0 if not on else -.28, .6), (0, 0 if not on else -.28, .52), (.03, 0 if not on else -.28, .6), (.08, 0 if not on else -.28, .52), (.07, 0 if not on else -.27, .3)], .01, fl); cyl(.13, .2, (0, 0, .05), brass(), bevel=.02); [ring(.132 - i * .004, .015, (0, 0, .13 - i * .045), brass(), (0, 5, 0)) for i in range(5)]; cyl(.07, .06, (0, 0, -.08), iron(), .04)
        shoot('lamp_on' if on else 'lamp_off', (-42, -90, 84, 104), 2.4, 6, ground=False, vivid=True)
    RENDER['lamp_on' if on else 'lamp_off'] = f
_lamp(True); _lamp(False)
def _switch(on):
    def f(): box(.56, .7, .12, (0, 0, .06), steel(), .05); box(.47, .61, .04, (0, 0, .125), plain('#ffb81c', .4, coat=.25) if on else plain('#b9b4c4', .3, coat=.5), .02); [cyl(.025, .03, (x, y, .15), steel(), bevel=.008, n=16) for x in (-.19, .19) for y in (-.26, .26)]; box(.3, .13, .04, (0, -.13, .145), darkhole(), .015); m = mark(); cyl(.04, .2, (0, 0, .1), steel(), .05); ball(.085, (0, 0, .2), plain('#e8581a' if on else '#f2efe8', .15, coat=1)); group((0, -.13, .12), (0, 32 if on else -32, 0), since=m); shoot('switch_on' if on else 'switch_off', (-36, -44, 76, 90), 2.4, 90, vivid=True)
    RENDER['switch_on' if on else 'switch_off'] = f
_switch(True); _switch(False)
@pic
def tent():
    a, b = cloth('#0e7f78', 'rough_linen', .3), cloth('#efe8d8', 'rough_linen', .3); n = 34
    for i in range(6):
        for s in (-1, 1): X, T, F = grid(0, .42, 0, 1, .025); sag = np.sin(T * math.pi) * .07; sheet(s * 1.05 * T - s * sag * .8, X + i * .42 - .85, 1.5 * (1 - T) - sag, F if s > 0 else F[:, ::-1], a if i % 2 else b, {})
    for s in (-1, 1): P = [(0, 1.5), (s * 1.05, 0), (s * .52, 0), (s * .3, .45), (0, 1.05)]; o = cut(P[::s], .015, (0, -.86, 0), b, .004); rough_up(o, .02, 3, 3); tube([(s * 1.02, -.85, .06), (s * 1.35, -1.2, 0)], .008, M('rough_linen', .1, '#c9a873')); rod((s * 1.35, -1.2, -.02), (s * 1.38, -1.23, .12), .015, oak(.3))
    box(1.6, 2, .02, (0, .3, .01), cloth('#5a3a2a', 'rough_linen', .3), .004); rod((0, -.88, 0), (0, -.88, 1.95), .025, oak(.5)); rod((0, 1.7, 0), (0, 1.7, 1.55), .025, oak(.5)); flag((.02, -.88, 1.94), .42, .24, '#d9642a'); scanned('Lantern_01', (-.34, -1.0, 0), h=.34); ball(.045, (-.34, -1.0, .14), plain('#ff9a2e', .5, glow=16))
    [(cyl(.13, .85, (s * 1.62, -.75, .13), M('pine_bark', .6, light=1.4, bump=.04), rot=(0, 90, s * 24), bevel=.01), [cyl(.115, .012, (s * 1.62 + d * .427 * math.cos(rad(24)), -.75 + d * .427 * math.sin(rad(24)) * s, .13), oak(.3), rot=(0, 90, s * 24), bevel=.002) for d in (-1, 1)]) for s in (-1, 1)]; tufts(around(20, 1.2, 1.0, 5)); shoot('tent', (-215, -215, 430, 285), 1.4, 28, fade=.26)
@pic
def pad():
    r = random.Random(9); pts = [(math.cos(i / 34 * 2 * math.pi) * (.77 + r.uniform(-.025, .025)), math.sin(i / 34 * 2 * math.pi) * (.77 + r.uniform(-.025, .025))) for i in range(34)]; cut(pts, .13, (0, 0, .065), M('pine_bark', .5, light=1.3, bump=.03), .02, up=False)
    m = bpy.data.materials.new('rings'); q = Nodes(m); w = q.n.new('ShaderNodeTexWave'); w.wave_type = 'RINGS'; w.rings_direction = 'Z'; w.inputs['Scale'].default_value = 5; w.inputs['Distortion'].default_value = 1.6; w.inputs['Detail'].default_value = 4; q.l.new(q.tc.outputs['Object'], w.inputs[0]); q.set(q.b.inputs['Base Color'], q.mix(w.outputs[0], lin('#b98a55'), lin('#e3c08a'))); q.b.inputs['Roughness'].default_value = .6; cut([(x * .93, y * .93) for x, y in pts], .03, (0, 0, .13), m, .008, up=False); shoot('pad', (-90, -50, 185, 105), 1.4, 28)
@pic
def icon():
    juno(arm=(18, -150), mouth=1); shoot('icon', (-64, -186, 128, 128), 4, 10, ground=False)
    from PIL import Image
    j = Image.open(f'{OUT}/icon.png').convert('RGBA'); e = Image.open(f'{OUT}/sky.png').convert('RGBA').crop((900, 60, 1340, 500)).resize(j.size); e.alpha_composite(j); e.save(f'{OUT}/icon.png')
@pic
def play(): cyl(1, .22, (0, .1, 0), brass(), rot=(90, 0, 0), bevel=.08, n=128); cyl(.87, .2, (0, -.03, 0), plain('#e2620e', .14, coat=1, bump=.002), rot=(90, 0, 0), bevel=.09, n=128); cut(smooth([(-.26, -.44), (.5, 0), (-.26, .44)], 1, True), .14, (.02, -.14, 0), plain('#fbf5e8', .2, coat=.8), .05); shoot('play', (-108, -108, 216, 216), 2, 10, ground=False, vivid=True)
@pic
def title():
    from shapely.geometry import LineString; from shapely.ops import unary_union
    arc = lambda x, z, rx, rz, a, b, n=14: [(x + rx * math.cos(rad(a + (b - a) * i / n)), z + rz * math.sin(rad(a + (b - a) * i / n))) for i in range(n + 1)]
    L = {'V': [[(-.34, .5), (0, -.5), (.34, .5)]], 'J': [[(.22, .5), (.22, -.2)] + arc(-.04, -.2, .26, .3, 0, -160)], 'C': [arc(.04, 0, .38, .5, 48, 312, 22)], 'O': [arc(0, 0, .4, .5, 0, 340, 26) + [(.4, 0)]], 'D': [[(-.28, -.5), (-.28, .5)] + arc(-.12, 0, .42, .5, 90, -90, 18) + [(-.28, -.5)]], 'E': [[(.28, .5), (-.26, .5), (-.26, -.5), (.28, -.5)], [(-.26, 0), (.18, 0)]], 'R': [[(-.28, -.5), (-.28, .5)] + arc(.04, .24, .26, .26, 90, -90, 12) + [(-.28, -.02)], [(0, -.02), (.32, -.5)]], 'N': [[(-.3, -.5), (-.3, .5), (.3, -.5), (.3, .5)]]}
    cols = ['#c8281c', '#e0941a', '#2f8f4a', '#1f6fb4', '#6d42b0', '#d9601a']; i = 0; rnd = random.Random(5); w0 = M('oak_wood_planks', .9, light=.9, bump=.02)
    for word, z in (('VJ CODE', .78), ('CORNER', -.62)):
        x = -(len(word) - 1) / 2 * 1.05
        for c in word:
            if c != ' ':
                m = mark(); g = unary_union([LineString(st).buffer(.17, 6) for st in L[c]]).simplify(.004); q = unary_union([LineString(st).buffer(.115, 6) for st in L[c]]).simplify(.004); hl = lambda p: [list(t.coords)[:-1] for t in p.interiors]; cut(list(g.exterior.coords)[:-1], .3, (0, 0, 0), w0, .025, holes=hl(g)); cut(list(q.exterior.coords)[:-1], .06, (0, -.16, 0), oak(.9, tint=cols[i % 6], light=1.7, bump=.008, coat=.3), .02, holes=hl(q)); group((x, 0, z), (0, rnd.uniform(-5, 5), 0), 1, m); i += 1
            x += 1.05
    shoot('title', (-370, -160, 740, 320), 1.6, 8, ground=False, vivid=True)

# ---------- prizes for the camp, one for each place ----------
PV = (-90, -150, 185, 185)
def prize(f): RENDER['prize_' + f.__name__[2:]] = lambda: (f(), shoot('prize_' + f.__name__[2:], PV, 1.7, 24)); return f
@prize
def p_harbour():
    w = oak(.5, light=.85, coat=.4); m = mark(); ring(.46, .05, (0, 0, 0), w, (90, 0, 0)); ring(.46, .03, (0, -.035, 0), brass(), (90, 0, 0)); cyl(.12, .14, (0, 0, 0), brass(), rot=(90, 0, 0), bevel=.02)
    for i in range(8): a = i * math.pi / 4; d = Vector((math.cos(a), 0, math.sin(a))); rod(d * .1, d * .54, .03, w, .022); rod(d * .5, d * .74, .024, w, .036, .012); ball(.034, d * .74, w)
    group((0, 0, .85), since=m); box(.8, .4, .1, (0, 0, .05), w, .02); box(.12, .1, .85, (0, .14, .45), w, .015)
@prize
def p_lantern(): scanned('Lantern_01', (0, 0, 0), (0, 0, 20), h=1.4); ball(.13, (0, 0, .55), plain('#ff9a2e', .5, glow=18))
@prize
def p_temple():
    cyl(.46, .62, (0, 0, .36), M('blue_painted_planks', .5, '#a3262c', worn=.4, coat=.4), .5, .02, n=72); [cyl(r, .08, (0, 0, z), brass(), bevel=.015, n=72) for r, z in ((.525, .69), (.485, .05))]; cyl(.49, .03, (0, 0, .74), pbr('leather_white', .6) if os.path.exists(f'{SCANS}/tex/leather_white_diff.jpg') else plain('#ece2cc', .6), bevel=.012, n=72); rope = M('rough_linen', .1, '#e6d6b0')
    for i in range(12): a = i * math.pi / 6; b = a + math.pi / 12; rod((math.cos(a) * .49, math.sin(a) * .49, .08), (math.cos(b) * .53, math.sin(b) * .53, .66), .011, rope); rod((math.cos(b) * .53, math.sin(b) * .53, .66), (math.cos(b + math.pi / 12) * .49, math.sin(b + math.pi / 12) * .49, .08), .011, rope)
    for s in (-1, 1): rod((s * .35, -.12, .8), (-s * .25, -.05, 1.15), .02, oak(.4)); ball(.05, (-s * .27, -.05, 1.17), oak(.4), (1, 1, 1.3))
@prize
def p_lighthouse():
    for a in (90, 210, 330): rod((0, 0, .72), (math.cos(rad(a)) * .42, math.sin(rad(a)) * .42, 0), .028, oak(.5, light=.8), .02); ball(.03, (math.cos(rad(a)) * .42, math.sin(rad(a)) * .42, .02), brass())
    m = mark(); lt = pbr('brown_leather', .3, bump=.006); cyl(.1, .5, (0, 0, -.2), brass(), .11, .01, n=64); cyl(.135, .5, (0, 0, .28), lt, .145, .01, n=64); [cyl(r, .06, (0, 0, z), brass(), bevel=.015, n=64) for r, z in ((.165, .56), (.15, .05), (.115, -.42), (.075, -.48))]; cyl(.145, .02, (0, 0, .585), plain('#26406e', .02, coat=1), bevel=.002); group((0, 0, .9), (0, 58, -18), since=m); cyl(.06, .12, (0, 0, .74), brass(), bevel=.015)
@prize
def p_castle():
    rod((-.36, 0, 0), (-.36, 0, 1.45), .03, oak(.5)); turned([(0, 0), (.05, .02), (.02, .06), (.045, .1), (0, .17)], (-.36, 0, 1.44), gold()); cyl(.26, .1, (-.36, 0, .05), M('castle_brick_01', .6, light=1.3)); o = cut([(0, 0), (.78, 0), (.78, -.72), (.39, -.54), (0, -.72)], .025, (-.33, 0, 1.4), cloth('#4d2a80', 'cotton_jersey', .2), .008); rough_up(o, .03, 1.5, 4); cut(star5(.18, .08), .02, (.06, -.03, 1.08), gold(), .006); [box(.8, .035, .03, (.06, -.004, z), gold(), .008) for z in (1.385,)]
@prize
def p_ship():
    an = M('rusty_metal_02', .5, metal=.6, bump=.01); m = mark(); rod((0, 0, 0), (0, 0, .95), .05, an, .04); ring(.12, .025, (0, 0, 1.05), an, (90, 0, 0)); rod((-.28, 0, .8), (.28, 0, .8), .035, oak(.4, light=.7)); tube([(math.cos(rad(t)) * .46, 0, .42 + math.sin(rad(t)) * .42) for t in range(200, 341, 14)], .05, an); [cut([(-.13, -.08), (.13, -.08), (0, .17)], .05, (s * .44, 0, .32), an, .015, (0, s * -14, 0)) for s in (-1, 1)]; group((0, 0, .1), (0, 10, 0), since=m); tube([(.05, -.05, 1.12), (.35, -.1, .95), (.3, -.2, .5), (.5, -.2, .2), (.3, -.35, .05), (-.1, -.3, .05), (-.3, -.35, .04)], .026, M('rough_linen', .08, '#d8bb88', bump=.01)); cyl(.5, .07, (0, 0, .03), oak(.5), bevel=.015)
@prize
def p_whirl():
    b = smooth([(0, 1.42), (.2, 1.15), (.29, .7), (.25, .25), (.1, 0), (-.1, 0), (-.25, .25), (-.29, .7), (-.2, 1.15)], 6, True); m = mark(); cut(b, .06, (0, 0, 0), plain('#1f8fae', .1, coat=1), .028); cut([(-.012, .04), (.012, .04), (.012, 1.36), (-.012, 1.36)], .02, (0, -.024, 0), oak(.3), .003); [box(w, .012, h, (0, -.028, z), plain(c, .1, coat=1), .003) for w, h, z, c in ((.52, .1, .55, '#e8641a'), (.53, .05, .68, '#f2ead8'), (.5, .04, .46, '#f2ead8'))]; group((0, .05, .03), (6, 9, 0), since=m); o = ball(.4, (0, .05, -.05), M('coast_sand_01', .8), (1.4, 1, .5)); rough_up(o, .03, 4)
@prize
def p_mill():
    rod((0, .04, 0), (0, .04, 1.0), .022, oak(.4)); cyl(.26, .08, (0, 0, .04), oak(.5), bevel=.015); m = mark()
    for i, c in enumerate(('#c8281c', '#e8a818', '#2f8f4a', '#1f6fb4')): o = cut([(0, 0), (.05, .5), (.42, .42), (.3, .12)], .008, (0, 0, 0), plain(c, .25, coat=.6), .002, (0, i * 90, 0)); rough_up(o, .05, 1.6, 4, i)
    ball(.055, (0, -.05, 0), brass()); group((0, 0, 1.0), since=m)
@prize
def p_volcano():
    rocks([(math.cos(a) * .5, math.sin(a) * .5, -.02, .3, i * 70) for i in range(11) for a in [i / 11 * 2 * math.pi]], 'boulder_01')
    for a in (20, 80, 140): m = mark(); cyl(.065, .85, (0, 0, .15), M('pine_bark', .4, light=.8, bump=.03), rot=(0, 86, 0), bevel=.008); group((0, 0, 0), (0, 0, a), since=m)
    flame((0, 0, .2), 1.7); cyl(.35, .04, (0, 0, .02), lavamat())
@prize
def p_penguinbay():
    w = oak(.5); [tube([(-.6, s * .24, .04), (0, s * .24, .04), (.5, s * .24, .04), (.78, s * .24, .2), (.72, s * .24, .46), (.52, s * .24, .4)], .026, w) for s in (-1, 1)]; [rod((x, s * .24, .04), (x, s * .24, .34), .02, w) for x in (-.4, .05, .4) for s in (-1, 1)]; [box(1.05, .11, .03, (-.08, -.24 + i * .12, .36), oak(.6, light=1.2), .008) for i in range(5)]; woodbox(.34, (-.25, 0, .38), 10, '#2f6f9e'); fish((.22, -.05, .5), (-60, 0, 20), .6); tube([(.76, -.24, .3), (1.0, 0, .5), (.76, .24, .3)], .01, M('rough_linen', .08, '#c9a873'))
@prize
def p_crane(): scanned('treasure_chest', (0, 0, 0), (0, 0, 8), s=1.5); r = random.Random(2); [cyl(.06, .014, (r.uniform(-.6, .6), r.uniform(-.62, -.4), .02 + .0 * k), gold(), rot=(r.uniform(-14, 14), r.uniform(-14, 14), 0), bevel=.004, n=28) for k in range(16)]
@prize
def p_workshop(): robot(.72, (0, 0, 0), (0, 0, -10))
@prize
def p_icevillage():
    m = mark(); cyl(.58, .14, (0, 0, 0), brass(), bevel=.04, n=96); cyl(.5, .02, (0, 0, .07), plain('#f3ead2', .5), n=96); ring(.52, .035, (0, 0, .08), brass()); [box(.014, .09 if a % 90 else .16, .008, (math.sin(rad(a)) * .4, math.cos(rad(a)) * .4, .085), plain('#1c1a18', .5), .002, (0, 0, -a)) for a in range(0, 360, 15)]; cut(star5(.16, .05)[:0] or [(math.sin(i * math.pi / 8) * (.27 if i % 4 == 0 else .16 if i % 2 == 0 else .05), math.cos(i * math.pi / 8) * (.27 if i % 4 == 0 else .16 if i % 2 == 0 else .05)) for i in range(16)], .006, (0, 0, .084), plain('#1f6f8c', .4), .001, up=False)
    k = mark(); cut([(-.05, 0), (.05, 0), (0, .38)], .02, (0, 0, .12), plain('#c8281c', .2, coat=.6), .005, up=False); cut([(.05, 0), (-.05, 0), (0, -.38)], .02, (0, 0, .12), steel(), .005, up=False); cyl(.035, .04, (0, 0, .13), brass(), bevel=.01); group((0, 0, 0), (0, 0, -32), since=k); ring(.11, .025, (0, .68, 0), brass()); group((0, 0, .68), (62, 0, 0), since=m); box(.7, .3, .08, (0, .1, .04), oak(.5, light=.8), .02); box(.1, .08, .6, (0, .22, .33), oak(.5, light=.8), .015)
@prize
def p_garage():
    r = M('metal_plate', .5, '#b8281c', metal=.2, rough=.8, bump=.005); box(1.1, .48, .4, (0, 0, .22), r, .03); box(1.12, .5, .05, (0, 0, .43), r, .015); [box(.07, .03, .1, (x, -.255, .4), steel(), .01) for x in (-.32, .32)]; [rod((s * .3, 0, .45), (s * .3, 0, .7), .02, steel()) for s in (-1, 1)]; rod((-.34, 0, .7), (.34, 0, .7), .035, pbr('brown_leather', .3))
    m = mark(); rod((0, 0, 0), (0, 0, .75), .028, oak(.3), .034); box(.11, .1, .12, (.02, 0, .8), steel(), .02); cyl(.05, .1, (.12, 0, .8), steel(), rot=(0, 90, 0), bevel=.012); cut([(-.04, -.05), (-.04, .05), (-.24, -.05), (-.22, -.07)], .06, (0, 0, .82), steel(), .01); group((.66, -.1, 0), (0, -14, 0), since=m); m = mark(); rod((0, 0, 0), (0, 0, .42), .016, steel()); cyl(.05, .26, (0, 0, .54), plain('#e8a818', .3, coat=.5), .042, .015); group((-.55, -.32, .02), (86, 0, 30), since=m)
@prize
def p_observatory():
    cyl(.38, .08, (0, 0, .04), oak(.4, light=.7, coat=.4), bevel=.02); turned([(.09, 0), (.04, .06), (.03, .2), (.05, .3)], (0, 0, .08), brass()); m = mark(); pm = bpy.data.materials.new('planet'); q = Nodes(pm); q.set(q.b.inputs['Base Color'], q.ramp(q.noise(2.2, 8, .5, (.35, .35, 4)), (.3, '#8a4a22'), (.45, '#d79a5a'), (.55, '#f0d6a8'), (.68, '#b86a34'))); q.b.inputs['Roughness'].default_value = .35; q.b.inputs['Coat Weight'].default_value = .5; ball(.42, (0, 0, 0), pm); [ring(R, .028, (0, 0, 0), plain(c, .35, .4), s=(1, 1, .12)) for R, c in ((.56, '#c9a878'), (.62, '#8a6a4a'), (.68, '#d8bf94'), (.735, '#a08058'))]; group((0, 0, .84), (24, 18, 0), since=m); ball(.08, (.62, -.2, 1.25), M('concrete_wall_007', .3)); tube([(.1, 0, .2), (.5, -.12, .5), (.62, -.2, 1.18)], .01, brass())
@prize
def p_icepalace():
    g = gold(); cyl(.52, .14, (0, 0, .5), g, .54, .02, n=96); ring(.53, .03, (0, 0, .43), g); ring(.55, .025, (0, 0, .58), g); vel = cloth('#5b2d91', 'cotton_jersey', .3); o = ball(.46, (0, 0, .62), vel, (1, 1, .75)); rough_up(o, .03, 4)
    for i in range(8): a = i * math.pi / 4 + .39; m = mark(); cut([(-.2, 0), (-.12, .22), (-.04, .3), (0, .46), (.04, .3), (.12, .22), (.2, 0)], .04, (0, 0, 0), g, .012); ball(.045, (0, 0, .48), g); ball(.055, (0, -.02, .14), gem(['#c81830', '#1f6fd0'][i % 2]), (1, .6, 1.3)); ball(.035, (0, -.05, -.06), gem('#28a050'), (1, .7, 1)); group((math.sin(a) * .5, -math.cos(a) * .5, .56), (12 * math.cos(a), 0, math.degrees(a)), since=m)
    o = ball(.5, (0, 0, .2), cloth('#a3262c', 'cotton_jersey', .3), (1.25, 1.1, .5)); rough_up(o, .03, 2); [ball(.05, (x, y1, .14), g) for x, y1 in ((-.58, -.28), (.58, -.28))]

# ---------- pieces of the new games ----------
for _d, _a in (('s', 0), ('e', 90), ('n', 180), ('w', -90)):
    for _h, _c in (('a', '#b8202a'), ('b', '#2467b8')): RENDER[f'penguin_{_h}{_d}'] = (lambda d, a, h, c: lambda: (penguin(c, spin=a), shoot(f'penguin_{h}{d}', (-66, -165, 132, 190), 1.7, 32)))(_d, _a, _h, _c)
def _tile(k, top, rough=.18):
    def f():
        o = box(.98, .98, .16, (0, 0, .08), ice('#d2ebf8', '#8cc4e2'), .05); t = box(.84, .84, .06, (0, 0, .165), top(), .025); shoot('tile_' + k, (-50, -50, 100, 100), 1.8, 90, ground=False, vivid=True)
    RENDER['tile_' + k] = f
_tile('ice', lambda: snowmat('#e4eef8', .025)); _tile('red', lambda: plain('#e02c1c', .38, coat=.3, bump=.004)); _tile('yellow', lambda: plain('#ffb700', .38, coat=.3, bump=.004)); _tile('blue', lambda: plain('#1c74e0', .38, coat=.3, bump=.004))
@pic
def tile_block():
    m = mark(); r = random.Random(4); o = box(.96, .96, .5, (0, 0, .25), M('rock_face', .9, '#5a6f86', light=1.1, bump=.05), .1); rough_up(o, .05, 3, 4); [rough_up(ball(.24, (x, y, .45), snowmat(), (1, 1, .5)), .02, 5) for x, y in ((-.18, .16), (.16, -.08), (.05, .22))]; shoot('tile_block', (-50, -50, 100, 100), 1.8, 90, ground=False)
@pic
def fishy(): fish((.04, 0, .3), s=1.0); shoot('fishy', (-75, -70, 140, 80), 1.6, 10, vivid=True)
@pic
def goal(): o = ball(.34, (0, 0, -.02), snowmat(), (1, 1, .45)); rough_up(o, .02, 5); rod((0, 0, 0), (0, 0, 1.4), .03, oak(.4)); ball(.045, (0, 0, 1.42), gold()); flag((.02, 0, 1.37), .74, .44, '#c8202a'); shoot('goal', (-45, -145, 130, 165), 1.6, 24)
def _crate(k, c): RENDER['crate_' + k] = lambda: (woodbox(1, (0, 0, 0), 0, c), shoot('crate_' + k, (-56, -128, 112, 134), 1.8, 24, ground=False, vivid=True))
_crate('wood', None); _crate('blue', '#2f7fb4'); _crate('red', '#c0392b')
@pic
def hut(): igloo(1, (0, .1, 0)); shoot('hut', (-95, -100, 190, 175), 1.7, 34)
