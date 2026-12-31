# ---------- the landscape: one real terrain with beach, grass, snow and water, rendered in slices. Map coordinates; one unit is 0.01 Blender units. ----------
STOPS = [(360, 800), (800, 640), (1230, 780), (1650, 600), (2080, 770), (2520, 830), (2940, 640), (3350, 780), (3770, 600), (4140, 800), (4930, 800), (5340, 640), (5750, 790), (6170, 620), (6580, 790), (6990, 640), (7390, 770), (8200, 800), (8640, 640), (9090, 790), (9540, 620), (9990, 790), (10440, 650)]
ROAD = [[110,870],[360,800],[590,760],[800,640],[1010,640],[1230,780],[1440,800],[1650,600],[1860,620],[2080,770],[2300,870],[2520,830],[2740,720],[2940,640],[3150,680],[3350,780],[3560,740],[3770,600],[3960,640],[4140,800],[4320,860],[4500,860],[4700,850],[4930,810],[5130,740],[5340,640],[5550,650],[5750,790],[5960,780],[6170,620],[6380,650],[6580,790],[6790,770],[6990,640],[7190,650],[7390,770],[7580,850],[7760,866],[7960,860],[8200,800],[8420,730],[8640,640],[8860,660],[9090,790],[9310,780],[9540,620],[9760,640],[9990,790],[10220,770],[10440,650],[10620,680],[10780,790]]
EDGE = [[-60,590],[300,560],[600,480],[900,450],[1300,490],[1650,440],[2050,480],[2400,560],[2700,540],[2940,570],[3200,490],[3560,450],[3780,430],[4100,490],[4300,560],[4410,690],[4420,860],[4360,1090]]
SNOW = [[4730,1090],[4670,900],[4690,720],[4800,600],[5020,530],[5340,470],[5750,530],[6170,440],[6580,520],[6990,460],[7390,530],[7550,570],[7650,680],[7680,800],[7670,930],[7720,1090]]
DESERT = [[8080,1090],[8010,930],[8020,740],[8120,600],[8330,530],[8640,480],[9090,560],[9540,440],[9990,550],[10440,470],[10900,540]]
PONDS = [(330, 715, 225, 60), (2520, 745, 225, 62), (9975, 722, 228, 56)]
LAND = .3                                    # height of the land above the sea
C30, S30 = math.cos(rad(30)), .5
G = lambda x, y, z=LAND: (x / 100, -(y / 100 + z * C30) / S30)   # map point to ground point at height z
def road_at(x): R = smooth(ROAD, 24); return min(R, key=lambda p: abs(p[0] - x))
def fractal2(x, y, scale, oct=5, seed=0):
    """Smooth natural noise on whole arrays, from -1 to 1."""
    from scipy.ndimage import map_coordinates
    r = np.random.default_rng(seed); o = np.zeros_like(x, 'f'); a, f, t = 1, scale, 0
    for i in range(oct): g = r.uniform(-1, 1, (256, 256)).astype('f'); o += a * map_coordinates(g, [(y * f) % 256, (x * f) % 256], order=2, mode='grid-wrap'); t += a; a *= .5; f *= 2.03
    return o / t * 1.8
_F = {}
def fields():
    """Pictures of the whole map (2 units a pixel): distance to the shore, to the road, to the ponds and pads."""
    if _F: return _F
    from PIL import Image, ImageDraw; from scipy.ndimage import distance_transform_edt as edt
    q = 2; X0, Y0, w, h = -300, 100, 5900, 700
    def mask(draw): im = Image.new('L', (w, h)); draw(ImageDraw.Draw(im), lambda P: [((x - X0) / q, (y - Y0) / q) for x, y in P]); return np.asarray(im) > 0
    sq = lambda m: edt(m, sampling=(2, 1)) * q / 100          # ground distance: up and down counts double at this tilt
    sd = lambda m: sq(m) - sq(~m)
    a = mask(lambda d, t: d.polygon(t([[-600, 1500], [-600, 560]] + smooth(EDGE, 10) + [[4300, 1500]]), fill=255)); b = mask(lambda d, t: d.polygon(t([[4760, 1500]] + smooth(SNOW, 10) + [[7720, 1500]]), fill=255)); c = mask(lambda d, t: d.polygon(t([[8080, 1500]] + smooth(DESERT, 10) + [[11500, 560], [11500, 1500]]), fill=255))
    R = [p for p in smooth(ROAD, 24)]; rm = mask(lambda d, t: [d.line(t(R), fill=255, width=2)]); pm = mask(lambda d, t: [d.ellipse(t([(road_at(x + 112)[0] - 2, road_at(x + 112)[1] - 2), (road_at(x + 112)[0] + 2, road_at(x + 112)[1] + 2)]), fill=255) for x, y in STOPS]); po = mask(lambda d, t: [d.ellipse(t([(x - a2, y - b2), (x + a2, y + b2)]), fill=255) for x, y, a2, b2 in PONDS])
    _F.update(sun=sd(a), snow=sd(b), des=sd(c), road=sq(~rm), pad=sq(~pm), pond=sd(po), at=(q, X0, Y0)); return _F
def sample(name, mx, my):
    from scipy.ndimage import map_coordinates
    F = fields(); q, X0, Y0 = F['at']; return map_coordinates(F[name].astype('f'), [(my - Y0) / q, (mx - X0) / q], order=1, mode='nearest')
def height(x, y):
    """Height and ground cover at ground points."""
    mx, my = x * 100, -(y * S30 + LAND * C30) * 100; wob = fractal2(x, y, .9, 4, 1) * .22; s1, s2, s3 = sample('sun', mx, my) + wob, sample('snow', mx, my) + wob, sample('des', mx, my) + wob; road, pad, pond = sample('road', mx, my), sample('pad', mx, my), sample('pond', mx, my) + wob * 1.1
    n = fractal2(x, y, .35, 5, 2); fine = fractal2(x, y, 2.2, 4, 3); flat = sstep(.4, 1.0, np.minimum(road, pad))
    near = np.zeros_like(x) + 9
    for sx, sy in STOPS: near = np.minimum(near, np.hypot(x - sx / 100, (y - G(sx, sy)[1])))
    flat = flat * sstep(1.2, 2.6, near); beach = np.maximum(s1, -1.2); h1 = np.where(beach < 0, beach * .35, LAND * sstep(0, 1.5, beach)) + (n * .16 + .05) * sstep(1.2, 2.4, s1) * flat + fine * .018 * sstep(0, .8, s1)
    s2c = np.maximum(s2, -1.2); h2 = np.where(s2c < 0, s2c * .9, LAND * (.55 + .45 * sstep(0, 1.1, s2c)) * sstep(0, .14, s2c)) + (n * .55 + np.abs(fractal2(x, y, .9, 3, 8)) * .22 + .1) * sstep(.4, 1.6, s2) * flat + fine * .05 * sstep(.1, .8, s2)
    s3c = np.maximum(s3, -1.2); dune = np.abs(fractal2(x + y * .5, y, .22, 2, 12)); ripple = np.sin((x * .75 + y * .66) * 21 + fractal2(x, y, .8, 3, 13) * 7) * .5 + .5
    h3 = np.where(s3c < 0, s3c * .35, LAND * sstep(0, 1.5, s3c)) + ((1 - np.minimum(dune * 1.7, 1)) ** 1.6 * .62 + n * .12) * sstep(1.0, 2.6, s3) * flat * sstep(-1.0, -2.0, pond) + ripple * .022 * sstep(.8, 1.6, s3) * sstep(.45, .7, road) * sstep(-.5, -.9, pond)
    h = np.maximum(np.maximum(h1, h2), h3); des = (x > 78.6) * 1.; cold = (x > 45.6) * (x < 78.6); h = h - sstep(-.5, .35, pond) * .24; h -= sstep(.42, .3, road) * np.where(cold, .09, .035) * (h > .1); h -= np.maximum(0, fractal2(x, y, 5.5, 2, 9) - .25) * sstep(.36, .2, road) * .16 * cold; h += sstep(.3, .5, road) * sstep(.75, .5, road) * .03 * (h > .1)
    grass = sstep(1.25, 1.75, s1 + n * .25) * sstep(.4, .56, road + fine * .06) * sstep(.12, -.35, pond + fine * .1) * (x < 45); grass = np.maximum(grass, des * sstep(-1.5, -.9, pond + n * .5) * sstep(.02, -.3, pond + fine * .1) * sstep(.4, .56, road + fine * .06)); snow = cold * 1.
    return h, dict(grass=grass, snow=snow, road=sstep(.46, .32, road + fine * .06) * (h > .05), shore=np.maximum(np.maximum(s1, s2), s3), pond=pond, s1=np.where(des > 0, s3, s1), s2=s2, des=des, s3=s3, pad=pad, near=near, road_d=road)
def grid(x0, x1, y0, y1, step):
    nx, ny = int((x1 - x0) / step) + 1, int((y1 - y0) / step) + 1; X, Y = np.meshgrid(np.linspace(x0, x1, nx, dtype='f'), np.linspace(y0, y1, ny, dtype='f')); i = np.arange(nx * ny).reshape(ny, nx); f = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4); return X, Y, f
def sheet(X, Y, Z, F, mat, attrs):
    me = bpy.data.meshes.new('land'); n = X.size; me.vertices.add(n); me.vertices.foreach_set('co', np.stack([X, Y, Z], -1).astype('f').ravel()); k = len(F); me.loops.add(k * 4); me.loops.foreach_set('vertex_index', F.ravel().astype('i')); me.polygons.add(k); me.polygons.foreach_set('loop_start', np.arange(0, k * 4, 4, dtype='i')); me.update(); me.polygons.foreach_set('use_smooth', np.ones(k, bool))
    for a, v in attrs.items(): me.attributes.new(a, 'FLOAT', 'POINT').data.foreach_set('value', v.astype('f').ravel())
    me.materials.append(mat); o = bpy.data.objects.new('land', me); bpy.context.collection.objects.link(o); GROUP.append(o); return o
def attr(q, name): a = q.n.new('ShaderNodeAttribute'); a.attribute_name = name; return a.outputs['Fac']
def landmat():
    m = bpy.data.materials.new('landmat'); q = Nodes(m); b = q.b; sd, sr, sh = q.scan('coast_sand_01', 2.4, world=True); gd, gr, gh = q.scan('leafy_grass', 1.5, world=True); g2, _, _ = q.scan('aerial_grass_rock', 5, world=True); pd, pr, ph = q.scan('gravelly_sand', 1.7, world=True); wd, wr, wh = q.scan('snow_02', 2.2, world=True)
    grass, snow, road, wet, des = (attr(q, a) for a in ('grass', 'snow', 'road', 'wet', 'des')); ed, _, _ = q.scan('red_sand', 3.1, world=True); big = q.ramp(q.noise(.7, 5, world=True), (.35, 0), (.65, 1))
    c = q.mix(1, sd, (1.25, 1.12, .93, 1), 'MULTIPLY'); c = q.mix(road, c, q.mix(1, pd, (1.22, 1.08, .88, 1), 'MULTIPLY')); c = q.mix(des, c, q.mix(q.math('MULTIPLY', road, .8), q.mix(.4, lin('#d8a458'), q.mix(1, ed, (1.35, 1.3, .8, 1), 'MULTIPLY')), q.mix(1, pd, (1.5, 1.12, .75, 1), 'MULTIPLY'))); green = q.mix(1, q.mix(big, gd, g2), (1.15, 1.5, .5, 1), 'MULTIPLY'); c = q.mix(grass, c, green)
    white = q.mix(.35, lin('#cfdcec'), wd); trod = q.mix(q.math('MULTIPLY', road, .85), white, (.26, .38, .55, 1)); c = q.mix(snow, c, trod); c = q.mix(q.math('MULTIPLY', wet, q.math('SUBTRACT', 1, q.math('MULTIPLY', snow, .6))), c, q.mix(1, c, (.42, .36, .3, 1), 'MULTIPLY'))
    q.set(b.inputs['Base Color'], c); q.set(b.inputs['Roughness'], q.math('SUBTRACT', .92, q.math('MULTIPLY', wet, .6))); h = q.math('ADD', q.math('MULTIPLY', q.mix(grass, sh, gh), q.math('SUBTRACT', 1, snow)), q.math('MULTIPLY', q.math('ADD', wh, q.noise(5, 6, world=True)), snow)); q.l.new(q.bump(h, .05), b.inputs['Normal'])
    q.set(b.inputs['Subsurface Weight'], q.math('MULTIPLY', snow, .35)); b.inputs['Subsurface Radius'].default_value = (.04, .07, .12); return m
def watermat():
    """Sea water: clear at the shore, turquoise over sand, deep blue outside, with foam where waves run up."""
    m = bpy.data.materials.new('water'); q = Nodes(m); b = q.b; d, far, cold = attr(q, 'deep'), attr(q, 'far'), attr(q, 'cold'); n = q.noise(1.1, 6, world=True); e = q.math('ADD', d, q.math('MULTIPLY', q.math('SUBTRACT', n, .5), .5))
    c = q.mix(cold, q.ramp(e, (0, '#7fd0c2'), (.16, '#2fb0b4'), (.42, '#0d7f9c'), (1, '#0a4f78')), q.ramp(e, (0, '#7fb9c9'), (.2, '#2f8bab'), (.6, '#0f5c86'), (1, '#0a4468'))); w = q.noise(5.5, 7, 1.5, (1, 2.2, 1), True); foamy = q.noise(16, 6, 2.5, world=True)
    f = q.math('MULTIPLY', q.ramp(q.math('ADD', d, q.math('MULTIPLY', n, .12)), (.03, 1), (.105, .85), (.125, 0), (.155, .0), (.175, .55), (.215, 0)), q.ramp(foamy, (.4, 0), (.56, 1))); q.set(b.inputs['Base Color'], q.mix(f, c, (.92, .96, .97, 1))); q.set(b.inputs['Roughness'], q.math('ADD', .07, q.math('MULTIPLY', f, .6))); b.inputs['IOR'].default_value = 1.33
    q.l.new(q.bump(q.math('ADD', w, q.math('MULTIPLY', q.noise(1.6, 3, .6, (1, 2.5, 1), True), 1.6)), .06), b.inputs['Normal'])
    q.set(b.inputs['Alpha'], q.math('MULTIPLY', q.ramp(d, (0, .15), (.09, .82), (.3, 1)), far)); return m
def terrain(x0, x1, y0, y1, step):
    X, Y, F = grid(x0, x1, y0, y1, step); Z, A = height(X, Y); wet = sstep(.12, .03, Z) * (A['shore'] > -1) ; wet = np.maximum(wet, sstep(-.3, -.05, A['pond']))
    keep = (A['shore'] > -1.0) | ((X > 43.6) & (X < 47.4) & (-Y * 50 > 760)) | ((X > 76) & (X < 81) & (-Y * 50 > 760)); F = F[keep.ravel()[F].any(1)]; sheet(X, Y, Z, F, landmat(), dict(grass=A['grass'], snow=A['snow'], road=A['road'], wet=wet, des=A['des'])); st = .06; X, Y, F = grid(x0, x1, y0, y1, st); H, A = height(X, Y); sh = A['shore']
    deep = np.where(A['pond'] > -.4, np.clip((A['pond'] + .1) * .5, 0, .33), np.clip(-sh / 3.2, 0, 1)); back = sstep(-2.6, -1.1, sh) ; my = -Y * S30 * 100; keep = np.maximum(back, sstep(700, 800, my)); keep = np.where(((X > 43) & (X < 48)) | ((X > 76) & (X < 81)), np.maximum(keep, sstep(520, 640, my)), keep)
    keep = np.where(A['pond'] > -.4, 1, keep); sheet(X, Y, np.where(A['pond'] > -.4, .185, 0) + fractal2(X, Y, .8, 3, 7) * .012, F, watermat(), dict(deep=deep, far=keep, cold=sstep(43.8, 46.6, X) * sstep(80.4, 77.8, X))); return height
def spots(n, x0, x1, y0, y1, seed, want):
    r = np.random.default_rng(seed); x, y = r.uniform(x0, x1, n).astype('f'), r.uniform(y0, y1, n).astype('f'); h, A = height(x, y); k = r.random(n) < want(A); return x[k], y[k], h[k], r
def plants(name): m = mark(); p = scanned(name, (0, 0, -50)); bpy.context.view_layer.update(); return p
def seeds(parts, size): return [(p, size / max(p.dimensions)) for p in parts]
def strew(parts, x, y, h, r, lo, hi, sink=0):
    T = r.uniform(0, 360, len(x)); S = r.uniform(lo, hi, len(x)); I = r.integers(0, len(parts), len(x))
    for i in range(len(x)): p = parts[I[i]]; o = bpy.data.objects.new('i', p.data); b = p['c']; M = Matrix.Translation((x[i], y[i], h[i] - sink)) @ Matrix.Rotation(rad(T[i]), 4, 'Z') @ Matrix.Rotation(rad(r.uniform(-9, 9)), 4, 'X') @ Matrix.Scale(S[i], 4) @ Matrix.Translation((-b[0], -b[1], -b[2])); o.matrix_world = M; bpy.context.collection.objects.link(o)
def stock(name, keep=None, snow=0):
    """A scanned plant or rock, each part ready to be copied with its foot at 0."""
    P = [p for p in scanned(name, (0, 0, -80), keep=keep, snow=snow)]
    for p in P: lo, hi = bounds([p]); p['c'] = ((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, lo.z); p['w'] = max(hi.x - lo.x, hi.y - lo.y, hi.z - lo.z)
    big = max(p['w'] for p in P)
    for p in P: me = p.data; me.transform(Matrix.Scale(1 / big, 4)); p['c'] = tuple(v / big for v in p['c'])
    return P
def brighter(P, k):
    """Sunlit leaves: light also shines through them."""
    for m in {m for p in P for m in p.data.materials if m}:
        if m.get('lit'): continue
        m['lit'] = 1; n, l = m.node_tree.nodes, m.node_tree.links; b = next(q for q in n if q.type == 'BSDF_PRINCIPLED'); s = b.inputs['Base Color']
        if s.links: x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; l.new(s.links[0].from_socket, x.inputs['A']); x.inputs['B'].default_value = (*k, 1); l.new(x.outputs['Result'], s); l.new(x.outputs['Result'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .12
    return P
def slab(x, y, cold):
    m = mark(); r = random.Random(x); pts = [(math.cos(i / 26 * 2 * math.pi) * (.74 + r.uniform(-.035, .035)), math.sin(i / 26 * 2 * math.pi) * (.74 + r.uniform(-.035, .035))) for i in range(26)]; cut(pts, .11, (0, 0, 0), pbr('rock_face' if cold else 'marble_cliff_01', 2.2, light=1.25, bump=.05), .03, up=False)
    if cold: cut([(a * .9, b * .9) for a, b in pts], .05, (0, 0, .05), snowmat(), .02, up=False)
    group((*G(x, y, LAND + .03), LAND + .03), since=m)
def bridge(start=4362):
    w = planks(None, 1.1, 'weathered_planks', bump=.03, light=2.6, grime=.2); post = pbr('pine_bark', .6, bump=.03, light=1.5); rope = pbr('rough_linen', .12, '#c9a873', bump=.01); r = random.Random(2); P = []
    for i in range(31):
        x = start + i * 13.2; y = road_at(x)[1]; sag = -.07 * math.sin(math.pi * i / 30); m = mark(); box(.118, r.uniform(1.4, 1.52), .07, (0, 0, 0), w, .012, (r.uniform(-1.5, 1.5), r.uniform(-2, 2), r.uniform(-2.5, 2.5))); gx, gy = G(x, y, .36); group((gx, gy, .36 + sag), since=m); P.append((gx, gy, .36 + sag))
    for s in (-1, 1):
        for i in range(0, 31, 6): rod((P[i][0], P[i][1] + s * .68, -.5), (P[i][0], P[i][1] + s * .68, .98), .06, post, .052, .015); [ring(.066, .017, (P[i][0], P[i][1] + s * .68, .84 + k * .03), rope) for k in range(3)]
        for z0 in (.86, .6): tube([(p[0], p[1] + s * .68, z0 - .11 * abs(math.sin(i * math.pi / 6)) + p[2] - .36) for i, p in enumerate(P)], .02, rope)
        tube([(p[0], p[1] + s * .5, p[2] - .05) for p in P], .035, rope)
def snowman(x, y, s):
    m = mark(); sm = snowmat(); [rough_up(ball(r0, (0, 0, z), sm), .02, 4) for r0, z in ((.36, .3), (.26, .78), (.19, 1.13))]; coal = pbr('dark_rock', .2, light=.4)
    [ball(.026, (a, -.175, 1.18), coal) for a in (-.07, .07)]; [ball(.03, (0, -.25 - .0 * i, .86 - i * .13), coal) for i in range(2)]; [ball(.014, (math.sin(a) * .1, -.18, 1.1 - math.cos(a) * .05), coal) for a in (-.8, -.4, 0, .4, .8)]; rod((0, -.17, 1.13), (.03, -.42, 1.11), .032, plain('#d9661c', .6, bump=.01), .004)
    sc = cloth('#a3262c', 'jersey_melange', .2); ring(.2, .055, (0, 0, .98), sc); cut([(-.05, 0), (.05, 0), (.06, -.3), (-.04, -.3)], .035, (.12, -.25, .96), sc, .012, (-8, 0, 0)); felt = pbr('denim_fabric', .2, '#22252c'); cyl(.23, .025, (0, 0, 1.28), felt); cyl(.145, .24, (0, 0, 1.41), felt, .15); cyl(.15, .05, (0, 0, 1.33), sc, .15)
    for k in (-1, 1): a, b = Vector((k * .24, 0, .82)), Vector((k * .62, -.06, 1.05)); rod(a, b, .017, pbr('pine_bark', .3), .01); [rod(a.lerp(b, t), a.lerp(b, t) + Vector((k * .1, -.02, d)), .009, pbr('pine_bark', .3), .004) for t, d in ((.6, .13), (.78, -.03), (.85, .11))]
    group((*G(x, y), LAND + .05), (0, 0, r_of(x) * 30 - 15), s, m)
def r_of(x): return random.Random(x).random()
def crystals(x, y, s, z=None):
    m = mark(); r = random.Random(x * 3)
    for i in range(7): h = r.uniform(.5, 1.2) * (1 if i < 3 else .5); k = mark(); cyl(.13 * r.uniform(.7, 1.2), h, (0, 0, h / 2 - .05), ice(), .05, .012, n=6); group((r.uniform(-.28, .3), r.uniform(-.2, .2), 0), (r.uniform(-14, 14), r.uniform(-22, 22), r.uniform(0, 60)), since=k)
    group((*G(x, y, LAND if z is None else z), LAND if z is None else z), s=s, since=m)
def slice_scene(i):
    x0, x1 = i * 5.5, (i + 1) * 5.5; a, b = x0 - 1.2, x1 + 1.2; terrain(a, b, -23.5, -6.5, .035)
    if x0 < 45: green_things(a, b)
    if x1 > 45 and x0 < 78: white_things(a, b)
    if b > 78: dry_things(a, b)
    if a < 48 and b > 43: bridge()
    if a < 81 and b > 76: bridge(7655)
    for x, y in STOPS:
        g = road_at(x + 112)
        if a - 1 < g[0] / 100 < b + 1: slab(*g, 4500 < x < 7700)
def green_things(a, b):
    area = (b - a) * 17; lawn = lambda A: A['grass'] * sstep(.45, .7, A['road_d']) * sstep(.75, 1.05, A['pad'])
    g = stock('grass_medium_01') + stock('grass_medium_02'); x, y, h, r = spots(int(area * 150), a, b, -23.5, -6.5, 11, lambda A: lawn(A)); strew(brighter(g, (1.7, 2.1, 1.0)), x, y, h, r, .2, .42, .005)
    f = stock('flower_gazania') + stock('celandine_01') + stock('flower_empodium') + stock('periwinkle_plant'); x, y, h, r = spots(int(area * 5), a, b, -23.5, -6.5, 12, lambda A: lawn(A) * sstep(.7, 1.3, A['near'])); strew(f, x, y, h, r, .3, .55, .01)
    f = stock('fern_02') + stock('shrub_02'); x, y, h, r = spots(int(area * .5), a, b, -23.5, -6.5, 13, lambda A: lawn(A) * (A['near'] > 1.9) * (A['road_d'] > .8)); strew(brighter(f, (1.5, 1.8, 1.1)), x, y, h, r, .55, 1.0, .02)
    k = stock('namaqualand_boulder_02') + stock('namaqualand_boulder_04') + stock('boulder_01') + stock('rock_07'); x, y, h, r = spots(int(area * .5), a, b, -23.5, -6.5, 14, lambda A: ((A['grass'] > .5) * .35 + (A['s1'] > -.3) * (A['s1'] < 1.2) * .5) * (A['near'] > 1.7) * (A['road_d'] > .7) * (A['pad'] > 1)); strew(k, x, y, h, r, .15, .6, .04)
    x, y, h, r = spots(int(area * 14), a, b, -23.5, -6.5, 15, lambda A: (A['grass'] < .3) * (A['s1'] > .1) * (A['s1'] < 1.6) * .25 + (A['pond'] > -.45) * (A['pond'] < -.05) * .9); strew(k, x, y, h, r, .03, .13, .01)
    x, y, h, r = spots(int(area * 1.0), a, b, -23.5, -6.5, 16, lambda A: (A['s1'] > .2) * (A['s1'] < 1.2) * .25 * (A['near'] > 1.4)); strew(stock('lambis_shell'), x, y, h, r, .1, .16, .01)
def dry_things(a, b):
    area = (b - a) * 17; k = stock('namaqualand_boulder_05') + stock('namaqualand_boulder_06') + stock('namaqualand_boulder_02'); far = lambda A: (A['des'] > 0) * (A['near'] > 1.7) * (A['road_d'] > .75) * (A['pad'] > 1)
    x, y, h, r = spots(int(area * .55), a, b, -23.5, -6.5, 34, lambda A: far(A) * (A['s3'] > -.2) * (.25 + .5 * (A['s3'] < 1.2))); strew(k, x, y, h, r, .15, .65, .05)
    x, y, h, r = spots(int(area * 8), a, b, -23.5, -6.5, 35, lambda A: (A['des'] > 0) * (A['s3'] > .2) * (.12 + (A['pond'] > -.45) * (A['pond'] < -.05) * .9) * (A['road_d'] > .5)); strew(k, x, y, h, r, .03, .11, .01)
    x, y, h, r = spots(int(area * 1.1), a, b, -23.5, -6.5, 36, lambda A: far(A) * (A['s3'] > 1.2) * .45); strew(brighter(stock('wild_rooibos_bush') + stock('cheiridopsis_succulent'), (1.4, 1.5, 1.1)), x, y, h, r, .22, .5, .01)
    x, y, h, r = spots(int(area * 1.5), a, b, -23.5, -6.5, 37, lambda A: far(A) * (A['s3'] > 1.2) * .4); strew(stock('grass_medium_02'), x, y, h, r, .2, .4, .01)
    g = brighter(stock('grass_medium_01') + stock('grass_medium_02'), (1.7, 2.1, 1.0)); x, y, h, r = spots(int(area * 90), a, b, -23.5, -6.5, 38, lambda A: A['des'] * A['grass'] * sstep(.45, .7, A['road_d'])); strew(g, x, y, h, r, .2, .42, .005)
def white_things(a, b):
    area = (b - a) * 17; k = stock('namaqualand_boulder_02', snow=.55) + stock('namaqualand_boulder_04', snow=.55) + stock('boulder_01', snow=.55); x, y, h, r = spots(int(area * .4), a, b, -23.5, -6.5, 24, lambda A: (A['s2'] > .1) * (.5 * (A['s2'] < 1.4) + .25) * (A['near'] > 1.7) * (A['road_d'] > .8) * (A['pad'] > 1)); strew(k, x, y, h, r, .25, .75, .06)
    x, y, h, r = spots(int(area * 2.5), a, b, -23.5, -6.5, 25, lambda A: (A['s2'] > 1) * (A['near'] > 1.5) * (A['road_d'] > .7) * .25); strew(stock('grass_medium_02', snow=.4), x, y, h, r, .3, .5, .03)
    for (x, y, s, f) in [(4840,940,1,crystals),(5120,930,1.0,snowman),(5330,900,.9,crystals),(5700,950,.8,crystals),(5965,590,.6,crystals),(6370,880,1,crystals),(6580,960,.95,snowman),(6790,570,.7,crystals),(7000,920,.8,crystals),(7360,950,1,crystals),(7560,975,.95,snowman)]:
        if a - 1 < x / 100 < b + 1: f(x, y, s)
    r = random.Random(4)  # floes on the strait
    for x, y, s in ((4535, 640, .5), (4490, 720, .4), (4600, 560, .6), (4545, 960, .55), (4620, 1010, .45), (4500, 1040, .35)):
        if a - 1 < x / 100 < b + 1: pts = [(math.cos(t * .449) * s * r.uniform(.8, 1.05), math.sin(t * .449) * s * r.uniform(.65, .9)) for t in range(14)]; pts = smooth(pts, 3, True); cut(pts, .14, (*G(x, y, .02), .02), ice(), .03, up=False); cut([(p[0] * .93, p[1] * .93) for p in pts], .05, (*G(x, y, .1), .1), snowmat(), .02, up=False)
def _slice(i): RENDER[f'island{i}'] = lambda: (slice_scene(i), shoot(f'island{i}', (i * 550, 400, 552, 600), 1.5, ground=False, samples=56))
for _i in range(20): _slice(_i)
