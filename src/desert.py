# ---------- the desert island: a fennec fox, six places, their prizes and the boards of the six games ----------
RED = lambda s=1.6, **k: M('rock_face', s, '#c9713a', light=1.3, bump=.09, **k)
SANDY = lambda s=1.4, **k: M('sandstone_blocks_08', s, '#dcb884', bump=.035, **k)
CLAY = lambda s=1.2, c='#d9ab78': M('clay_plaster', s, c, bump=.02, grime=.5)
def fennec(spin=0, loc=(0, 0, 0), s=1, paw=20, tilt=0):
    """A sitting desert fox with very big ears, looking to -y."""
    m = mark(); sk = plain('#9a6a3e', .6); b0 = mark(); turned([(0, 0), (.27, .01), (.33, .1), (.32, .28), (.24, .52), (.17, .7), (0, .78)], (0, .06, .02), sk); ball(.2, (0, -.06, .52), sk, (1, .9, 1.3))
    for x in (-1, 1): ball(.17, (x * .22, -.05, .15), sk, (.8, 1.25, 1)); ball(.075, (x * .2, -.27, .05), sk, (1, 1.6, .7)); [ball(.07 - i * .003, (x * (.1 + .006 * i), -.21 - .012 * i, .5 - i * .07), sk) for i in range(7)]; ball(.072, (x * .13, -.32, .05), sk, (1, 1.35, .75))
    for i in range(9): a = -.4 + i * .3; ball(.11 + .035 * math.sin(i / 8 * math.pi), (math.cos(a) * .42, .05 - math.sin(a) * .36 + .25, .12), sk)
    body = melt(b0, .018, sk, 6); sand, pale, tip = (np.array(c) for c in ((.66, .31, .11), (.88, .78, .62), (.07, .035, .02)))
    def col(P):
        x, y, z = P.T; t = sstep(-.02, -.2, y) * sstep(.2, .1, np.abs(x)) * sstep(.2, .3, z); e = sstep(.12, -.02, x) * sstep(-.1, -.25, y + 0 * x) * 0; k = sstep(-.38, -.5, y) * 0; t = np.maximum(t, sstep(.1, .05, z) * .8 * (np.abs(x) < .3)); end = (y < -.2) * (x > .25) * 0.; return (sand * (1 - t[:, None]) + pale * t[:, None]) * (1 - end[:, None]) + tip * end[:, None]
    fur(body, int(140000 * min(1, QUICK * 1.2)), lambda P: .062 * (.35 + .65 * sstep(.05, .2, P[:, 2])), col, lambda P: np.stack([P[:, 0] * .2, np.zeros(len(P)), np.full(len(P), -1.)], 1), .002, 5)
    h0 = mark(); ball(.25, (0, .02, 0), sk, (1.08, 1, .9)); ball(.15, (0, -.16, -.06), sk, (1.0, 1.05, .75)); ball(.085, (0, -.29, -.075), sk, (.85, 1.1, .75)); [ball(.12, (x * .14, -.06, -.07), sk) for x in (-1, 1)]; head = melt(h0, .012, sk, 5)
    def hc(P): x, y, z = P.T; t = np.maximum(sstep(-.02, -.09, z + np.abs(x) * .12), sstep(.05, .09, np.abs(x)) * sstep(-.1, -.2, y) * sstep(.12, .05, z) * .7); return sand * (1 - t[:, None]) + pale * t[:, None]
    def hl(P):
        L = .045 * (.25 + .75 * sstep(-.3, -.05, P[:, 1]))
        for x in (-1, 1): L *= sstep(.045, .07, np.linalg.norm(P - np.array([x * .115, -.2, .03]), axis=1))
        return L * sstep(.035, .06, np.linalg.norm(P - np.array([0, -.385, -.06]), axis=1))
    fur(head, int(80000 * min(1, QUICK * 1.2)), hl, hc, lambda P: np.stack([P[:, 0] * 1.2, P[:, 1] + .35, -.1 - np.abs(P[:, 0])], 1), .0015, 6, .25)
    for x in (-1, 1):
        ball(.05, (x * .112, -.205, .03), glossy_eye(), (1, .8, 1.05)); ball(.008, (x * .112 - .014, -.246, .048), plain('#ffffff', .3, glow=2.5)); ball(.056, (x * .112, -.196, .03), plain('#1b0e07', .6), (1.12, .75, 1.08))
        k = mark(); o = turned([(.0, 0), (.1, .02), (.125, .14), (.105, .28), (.05, .4), (0, .44)], (0, 0, 0), sk, n=40); o.scale = (1, .38, 1); bpy.context.view_layer.update(); o.data.transform(Matrix.Diagonal((1, .38, 1, 1))); o.scale = (1, 1, 1); fur(o, 26000, lambda P: np.full(len(P), .026), lambda P: np.where((P[:, 1] < -.004)[:, None] & (np.abs(P[:, 0]) < .08)[:, None], np.array([.78, .6, .5])[None], sand[None]), lambda P: np.stack([P[:, 0], np.zeros(len(P)), np.full(len(P), .8)], 1), .0014, 8 + x, .2); ball(.085, (0, -.036, .19), plain('#c98d78', .6, sss=.3), (.75, .16, 1.9)); group((x * .17, .03, .14), (-8, x * 24, x * -12), since=k)
    ball(.036, (0, -.385, -.055), plain('#120c0a', .3, coat=.6), (1.2, .8, .85)); tube([(-.06, -.32, -.125), (-.02, -.355, -.135), (0, -.365, -.115), (.02, -.355, -.135), (.06, -.32, -.125)], .005, plain('#1d110b', .5)); r = random.Random(2)
    [tube([(x * .05, -.32, -.09), (x * (.05 + L * .5), -.33, -.1 + z), (x * (.05 + L), -.27, -.13 + z)], .0018, plain('#2a1c12', .4)) for x in (-1, 1) for L, z in [(r.uniform(.16, .26), r.uniform(-.03, .05)) for _ in range(6)]]
    group((0, -.06, .93), (0, tilt, 0), since=h0); ring(.165, .045, (0, -.03, .74), cloth('#1f5f9e', 'jersey_melange', .2), (10, 0, 0)); cut([(-.09, 0), (.09, 0), (0, -.17)], .03, (0, -.2, .74), cloth('#1f5f9e', 'jersey_melange', .2), .01, (-14, 0, 0)); ball(.022, (0, -.245, .7), brass()); group(loc, (0, 0, spin), s, m)
def stones(L, c=None):
    r = random.Random(9); mats = [plain(k, .12, coat=1, bump=.002, scale=6) for k in (c or ('#2f7fc4', '#d2402f', '#e0a01e', '#2f9a4a'))]; [ball(.055, (x, y, z), mats[i % len(mats)], (1.1, 1, .7)) for i, (x, y, z) in enumerate(L)]
def rug(w, d, loc, kind=0, rot=0, wavy=.0, lift=None):
    """A knotted carpet with borders and diamonds, woven from the same cloth scan."""
    m = bpy.data.materials.new('rug'); q = Nodes(m); sep = q.n.new('ShaderNodeSeparateXYZ'); q.l.new(q.tc.outputs['UV'], sep.inputs[0]); from PIL import Image; W, H = 96, 144; P = [((140, 24, 24), (20, 38, 86), (222, 184, 108), (238, 222, 190)), ((18, 92, 96), (150, 34, 28), (228, 170, 66), (240, 226, 200)), ((104, 28, 92), (24, 74, 120), (236, 150, 60), (242, 226, 204))][kind]; a = np.zeros((H, W, 4), 'f')
    for y in range(H):
        for x in range(W):
            e = min(x, y, W - 1 - x, H - 1 - y); u, v = abs(x - W / 2 + .5), abs(y - H / 2 + .5); k = 3 if e < 2 else 1 if e < 5 else 2 if e < 7 else (0 if (x + y) // 4 % 2 else 3) if e < 13 else 2 if e < 15 else 1 if u * 1.5 + v < 22 else 2 if u * 1.5 + v < 27 else 3 if u * 1.5 + v < 33 and int(u * 1.5 + v) % 3 else 0 if (int(u) % 16 + int(v) % 16) not in (8, 9) else 2; a[y, x, :3] = [(c / 255) ** 2.2 for c in P[k]]; a[y, x, 3] = 1
    im = bpy.data.images.new('rug', W, H, float_buffer=True); im.colorspace_settings.name = 'Non-Color'; im.pixels.foreach_set(a.ravel()); t = q.n.new('ShaderNodeTexImage'); t.image = im; t.interpolation = 'Closest'; X, Y, F = grid(-w / 2, w / 2, -d / 2, d / 2, .025); Z = np.sin(X * 6 + Y * 3) * wavy + fractal2(X, Y, 1.5, 3, 4) * .008; o = sheet(X, Y, Z, F, m, dict(u=X / w + .5, v=Y / d + .5)); c = q.n.new('ShaderNodeCombineXYZ'); q.l.new(attr(q, 'u'), c.inputs[0]); q.l.new(attr(q, 'v'), c.inputs[1]); q.l.new(c.outputs[0], t.inputs[0])
    dd, rr, hh = q.scan('rough_linen', .3); q.set(q.b.inputs['Base Color'], q.mix(.55, t.outputs[0], q.mix(1, t.outputs[0], dd, 'MULTIPLY'))); q.b.inputs['Roughness'].default_value = .9; q.b.inputs['Sheen Weight'].default_value = .3; q.l.new(q.bump(hh, .008), q.b.inputs['Normal']); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .03
    fr = cloth('#efe3c8'); k = mark(); [rod((x, sy * d / 2, 0), (x, sy * (d / 2 + .07), -.01), .006, fr) for x in np.linspace(-w / 2 + .02, w / 2 - .02, int(w / .05)) for sy in (-1, 1)]; g = group((0, 0, 0), since=k - 1); g.location = loc; g.rotation_euler = [rad(v) for v in (rot if isinstance(rot, tuple) else (0, 0, rot))]; return g
def jar(name, loc, h, rot=0): scanned(name, loc, (0, 0, rot), h=h)
def dome(R, loc, mat, tall=1.0):
    turned([(R, 0), (R * 1.06, R * .22 * tall), (R * 1.0, R * .5 * tall), (R * .78, R * .82 * tall), (R * .42, R * 1.12 * tall), (R * .12, R * 1.32 * tall), (0, R * 1.42 * tall)], loc, mat); x, y, z = loc; z += R * 1.42 * tall; rod((x, y, z - .05), (x, y, z + .2), .014, gold()); ball(.042, (x, y, z + .05), gold()); ball(.028, (x, y, z + .13), gold())
@pic
def foxden():
    rk = RED(1.7); m = mark(); r = random.Random(8)
    for i in range(15): a = math.pi * i / 14; ball(.36 + r.uniform(-.05, .08), (math.cos(a) * .95 - .15, .45 + r.uniform(-.1, .1), max(.1, math.sin(a) * 1.35)), rk, (1, 1.3, 1))
    for i in range(9): a = math.pi * i / 8; ball(.45, (math.cos(a) * .7 - .15, .95, max(.1, math.sin(a) * 1.2)), rk, (1, 1, 1.1))
    ball(.5, (-1.0, .4, .2), rk, (1.1, 1, .9)); ball(.42, (.95, .45, .2), rk); o = melt(m, .035, rk, 3); rough_up(o, .16, 1.6, 0, 3); rough_up(o, .05, 5, 0, 4); box(1.5, .05, 1.3, (-.15, 1.0, .6), darkhole(), .01)
    rug(1.75, 1.15, (.02, -.55, .03), 0, 4); box(.62, .44, .07, (.42, -.62, .2), oak(.5, light=.7, coat=.4), .03); [cyl(.03, .16, (.42 + x * .24, -.62 + y * .15, .09), oak(.5, light=.6)) for x in (-1, 1) for y in (-1, 1)]; stones([(.42 + (i % 5 - 2) * .11, -.62 + (i // 5 - .5) * .13, .26) for i in range(9)]); fennec(16, (-.32, -.42, .04), 1.06)
    scanned('Lantern_01', (-.98, -.62, 0), (0, 0, 20), h=.48); ball(.045, (-.98, -.62, .2), plain('#ff9a2e', .5, glow=20)); [box(.4, .3, .1, (.95, -.05, .06 + 0), rk, .04)]; jar('brass_vase_03', (1.1, -.35, 0), .42); rocks([(-1.3, -.1, -.03, .35, 0), (1.32, .05, -.03, .4, 90)], 'namaqualand_boulder_05'); shoot('foxden', (-160, -245, 320, 315))
@pic
def pyramid():
    st = SANDY(1.3); n = 9
    for i in range(n): w = 2.5 * (1 - i / (n + .8)); box(w, w, .185, (0, .55, .092 + i * .185), st, .018); 
    k = mark(); bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=.33, radius2=0, depth=.36, location=(0, .55, n * .185 + .18), rotation=(0, 0, rad(45))); done(A(), gold(), .004); box(.62, .42, .74, (0, -.72, .37), st, .02); box(.76, .5, .1, (0, -.72, .79), SANDY(.8, light=1.1), .02); box(.36, .06, .58, (0, -.92, .29), plain('#120a05', .9), .004); box(.26, .02, .48, (0, -.94, .25), plain('#ffb14a', .5, glow=1.0), .01); [cyl(.055, .62, (x * .24, -.95, .31), SANDY(.6, light=1.15), .05, .012) for x in (-1, 1)]
    beam = plain('#fff2a8', .5, glow=9)
    for x, z in ((-1.08, .0), (1.1, .0)): m = mark(); cyl(.17, .06, (0, 0, .03), brass(), .13, .015); rod((0, 0, .05), (0, 0, .62), .03, brass(), .022); ring(.23, .032, (0, 0, .88), brass(), (90, 0, 0)); cyl(.215, .02, (0, 0, .88), plain('#e9eef2', .02, 1), rot=(90, 0, 0), bevel=.003, n=64); group((x, -.72, z), (0, 0, -34 if x < 0 else 30), since=m)
    rod((-1.06, -.76, .9), (1.06, -.76, .9), .013, beam); rod((-1.06, -.76, .9), (-1.42, -1.0, 1.75), .013, beam); m = mark(); jar('ceramic_vase_02', (.62, -.95, 0), .34); rocks([(-1.42, -.2, -.03, .32, 0), (1.42, -.1, -.03, .3, 90), (-.62, -1.0, -.02, .16, 40)], 'namaqualand_boulder_06'); shoot('pyramid', (-160, -270, 320, 325))
@pic
def bazaar():
    w = oak(.6, light=.75); [rod((x, y, 0), (x, y, 1.5 if y > 0 else 1.36), .04, w) for x in (-1.1, 1.1) for y in (-.05, .6)]; rod((-1.18, -.05, 1.33), (1.18, -.05, 1.33), .035, w); X, Y, F = grid(-1.25, 1.25, -.12, .72, .02); aw = bpy.data.materials.new('awning'); q = Nodes(aw); sep = q.n.new('ShaderNodeSeparateXYZ'); q.l.new(q.tc.outputs['Object'], sep.inputs[0]); wv = q.math('GREATER_THAN', q.math('SINE', q.math('MULTIPLY', sep.outputs[0], 15)), 0); d, r, h = q.scan('rough_linen', .3); q.set(q.b.inputs['Base Color'], q.mix(1, q.mix(wv, lin('#f1e3c4'), lin('#8f2350')), q.mix(.5, (1, 1, 1, 1), d), 'MULTIPLY')); q.b.inputs['Roughness'].default_value = .85; q.l.new(q.bump(h, .005), q.b.inputs['Normal']); sheet(X, Y, 1.43 + Y * .262 - .03 * np.sin((Y + .12) / .84 * math.pi), F, aw, {})
    X, Y, F = grid(-1.25, 1.25, 0, .2, .02); sheet(X, X * 0 - .125, 1.4 - Y * (.55 + .45 * np.abs(np.sin(X * 7.5))), F, aw, {}); box(2.1, .04, 1.3, (0, .62, .65), M('raw_plank_wall', .8, light=.7), .01); rug(.72, .95, (-.72, -.14, .68), 1, (80, 0, 0)); rug(.72, .95, (.03, -.14, .68), 0, (80, 0, 0)); rug(.7, .95, (.78, -.14, .68), 2, (80, 0, 0)); rug(1.05, .95, (-.45, -.78, .03), 2, -8)
    r = random.Random(3); [(cyl(.085, .78, (.52 + i * .19 - (i > 2) * .475, -.62 + (i > 2) * .02, .09 + (i > 2) * .15), cloth(c, 'jersey_melange', .15), rot=(90, 0, 8), bevel=.02), [ring(.055 - k * .022, .009, (.58 + i * .19 - (i > 2) * .475, -1.012, .09 + (i > 2) * .15), cloth('#ecd9b0'), (90, 0, 0)) for k in range(2)]) for i, c in enumerate(('#8c1f1f', '#1f5f6e', '#c47a1e', '#6a2260', '#22477e'))]
    jar('brass_vase_01', (.2, -.62, 0), .4); jar('brass_pot_01', (.22, -.98, 0), .2); [(tube([(x, -.2, 1.35), (x, -.2, 1.2)], .004, iron()), ball(.075, (x, -.2, 1.13), plain(c, .2, coat=1, glow=1.5), (1, 1, 1.15)), ring(.05, .01, (x, -.2, 1.205), brass())) for x, c in ((-.8, '#ff9a2e'), (0, '#2e9ad0'), (.8, '#e0408a'))]; jar('ceramic_vase_02', (-1.25, -.7, 0), .5); jar('ceramic_pot' if os.path.isdir(f'{SCANS}/model/ceramic_pot') else 'planter_pot_clay', (1.3, -.5, 0), .3); shoot('bazaar', (-160, -215, 320, 285))
def goblet_drum(h, loc, c, rot=(0, 0, 0)):
    m = mark(); turned([(.3, 0), (.27, .05), (.17, .28), (.16, .4), (.3, .68), (.38, .86), (.38, 1.0)], (0, 0, 0), M('brown_planks_05' if os.path.exists(f'{SCANS}/tex/brown_planks_05_diff.jpg') else 'oak_wood_planks', .5, c, coat=.35)); cyl(.375, .02, (0, 0, 1.0), plain('#eadbbd', .6, bump=.004), bevel=.008, n=64); [ring(R, .02, (0, 0, z), brass()) for R, z in ((.39, .97), (.315, .7), (.18, .34), (.3, .03))]; rope = M('rough_linen', .1, '#e6d6b0'); [rod((math.cos(a) * .39, math.sin(a) * .39, .96), (math.cos(a + d) * .318, math.sin(a + d) * .318, .7), .012, rope) for a in [i * math.pi / 8 for i in range(16)] for d in (-.2, .2)]; group(loc, rot, h, m)
@pic
def drumtent():
    c, dk = cloth('#ead9b6', 'rough_linen', .5), cloth('#8a3a1c', 'rough_linen', .4); X, Y, F = grid(-1.5, 1.5, -.6, 1.0, .025); peak = 1.55 - .5 * np.abs(X) ** 1.15 * .72 - .42 * np.abs(Y - .2) ** 1.5; sag = -.07 * np.sin(np.abs(X) * 2.1 * math.pi / 1.5) ** 2; sheet(X, Y, np.maximum(peak + sag, .05), F, c, {}); [rod((x, -.55, 0), (x * .96, -.52, z), .03, oak(.5)) for x, z in ((-1.3, .82), (0, 1.38), (1.3, .82))]
    X, Z, F = grid(-1.5, 1.5, 0, 1, .03); top = 1.55 - .5 * np.abs(X) ** 1.15 * .72 - .42 * .8 ** 1.5; sheet(X, X * 0 + 1.0 + .03 * np.sin(X * 14), Z * np.maximum(top, .05), F, dk, {}); X, Y, F = grid(-1.5, 1.5, 0, .16, .02); f = 1.55 - .5 * np.abs(X) ** 1.15 * .72 - .42 * .8 ** 1.5; sheet(X, X * 0 - .605, f + .0 - .0 - Y * (.5 + .5 * np.abs(np.sin(X * 9))) - .07 * np.sin(np.abs(X) * 2.1 * math.pi / 1.5) ** 2, F, dk, {})
    [tube([(x * 1.45, -.58, .8), (x * 1.62, -.95, .02)], .009, M('rough_linen', .1, '#c9a873')) for x in (-1, 1)]; rug(2.2, 1.0, (0, -.42, .03), 1, 0); goblet_drum(.72, (-.72, -.35, .04), '#9a4a22'); goblet_drum(.92, (.02, -.12, .04), '#6e2f1c'); goblet_drum(.6, (.7, -.42, .04), '#b0702c'); cyl(.3, .1, (.98, -.02, .42), M('oak_wood_planks', .4, coat=.3), rot=(68, 0, -16), bevel=.012, n=64); cyl(.285, .012, (.965, -.07, .44), plain('#eadbbd', .6), rot=(68, 0, -16), n=64); [ball(.13, (x, -.72, .1), cloth(k, 'jersey_melange', .15), (1.5, 1, .6)) for x, k in ((-.25, '#b8302a'), (.36, '#1f5f9e'))]; scanned('Lantern_01', (-1.18, -.66, 0), (0, 0, 20), h=.42); ball(.04, (-1.18, -.66, .17), plain('#ff9a2e', .5, glow=20)); shoot('drumtent', (-168, -210, 336, 275))
@pic
def oasis():
    st = SANDY(.9); cyl(.5, .5, (.15, .1, .25), st, .47, .03, n=40); cyl(.4, .04, (.15, .1, .49), plain('#0d5f7c', .04), bevel=.002, n=64); ring(.46, .075, (.15, .1, .5), SANDY(.5, light=1.1), s=(1, 1, .75)); [rod((.15 + x * .47, .1, .3), (.15 + x * .4, .1, 1.42), .05, oak(.5, light=.8), .04) for x in (-1, 1)]; rod((-.36, .1, 1.36), (.66, .1, 1.36), .045, oak(.5, light=.8)); cyl(.1, .3, (.15, .1, 1.36), oak(.4), rot=(0, 90, 0)); rope = M('rough_linen', .1, '#c9a873'); [ring(.105, .014, (.05 + i * .035, .1, 1.36), rope, (0, 90, 0)) for i in range(7)]; tube([(.2, 0, 1.36), (.2, -.01, 1.0), (.2, 0, .86)], .012, rope); b = turned([(0, 0), (.1, .0), (.13, .2), (.12, .2), (.09, .02), (0, .02)], (.2, 0, .62), M('raw_plank_wall', .3)); [ring(.11 + i * .014, .009, (.2, 0, .67 + i * .1), iron()) for i in range(2)]
    roof(1.1, .7, .3, (.15, .1, 1.4), M('thatch_roof_angled', .8, '#d2a95c', light=1.3, bump=.06), .1, .06); m = mark(); [jar(n, (x, y, 0), h) for n, x, y, h in (('ceramic_vase_02', -.62, -.35, .62), ('planter_pot_clay', -.95, -.62, .3), ('ceramic_vase_02', -.3, -.62, .4))]; jar('brass_pot_01', (.78, -.52, 0), .24); tufts(around(26, 1.2, .8, 6)); P = brighter(stock('potted_plant_04'), (1.2, 1.4, 1)) if 0 else None; rocks([(1.12, -.3, -.02, .34, 0), (-1.22, -.12, -.02, .3, 90), (.45, -.78, -.02, .15, 20)], 'namaqualand_boulder_06'); shoot('oasis', (-150, -215, 300, 270))
def mosaic(a='#1d6fa8', b='#1fa39a'):
    m = bpy.data.materials.new('mosaic'); q = Nodes(m); d, r, h = q.scan('marble_mosaic_tiles', .8); g = q.n.new('ShaderNodeRGBToBW'); q.l.new(d, g.inputs[0]); q.set(q.b.inputs['Base Color'], q.mix(1, q.mix(q.ramp(q.noise(3, 3), (.42, 0), (.58, 1)), lin(a), lin(b)), q.ramp(g.outputs[0], (0, .3), (.5, 1.1)), 'MULTIPLY')); q.b.inputs['Roughness'].default_value = .18; q.b.inputs['Coat Weight'].default_value = .5; q.l.new(q.bump(h, .012), q.b.inputs['Normal']); return m
@pic
def wisdom():
    w, tr = CLAY(1.3, '#ecd3a6'), SANDY(.7, light=1.12); mo = mosaic(); box(2.1, 1.0, .95, (0, .35, .475), w, .02); box(2.2, 1.1, .09, (0, .35, .97), tr, .02); box(1.0, .5, 1.15, (0, -.05, .575), w, .02); box(1.08, .56, .08, (0, -.05, 1.17), tr, .015); dome(.52, (0, .35, 1.02), mo, 1.05); cyl(.53, .14, (0, .35, 1.05), tr, bevel=.02, n=64)
    for x in (-1, 1): cyl(.17, 1.75, (x * 1.12, .1, .875), w, .14, .02, n=48); cyl(.21, .07, (x * 1.12, .1, 1.45), tr, bevel=.015); cyl(.2, .06, (x * 1.12, .1, 1.76), tr, bevel=.015); dome(.155, (x * 1.12, .1, 1.78), mo, 1.05); window(x * .74, -.15, .52, .2, .4, depth=.05, frame=tr); [cyl(.17 - .017 * (z / 1.75) + .008, .05, (x * 1.12, .1, z), mo, bevel=.004, n=48) for z in (.5, 1.2)]
    door(0, -.32, 0, .42, .74, M('blue_painted_planks', .4, '#1c5f7a', worn=.5), True); box(.62, .02, .98, (0, -.302, .5), mo, .004); [box(.9 - i * .1, .16, .07, (0, -.62 + i * .12, .035 + i * .06), tr, .012) for i in range(3)]; robot(.62, (.68, -.68, 0), (0, 0, -14)); m = mark(); [box(.34 - i * .02, .25, .07, (0, 0, .035 + i * .072), pbr('brown_leather', .3, c, bump=.003), .012, (0, 0, i * 9 - 8)) for i, c in enumerate(('#8a2a20', '#1f4f7a', '#2f6a3a'))]; group((-.62, -.68, 0), since=m); jar('brass_vase_01', (-1.02, -.55, 0), .36); shoot('wisdom', (-155, -265, 310, 320))
@prize
def p_foxden(): box(1.15, .5, .14, (0, 0, .09), oak(.5, light=.7, coat=.5), .05); [ball(.095, (x * .19, y * .11, .165), plain('#2c1709', .5), (1, 1, .35)) for x in range(-2, 3) for y in (-1, 1)]; stones([(x * .19 + a, y * .11 + b, .2) for x in range(-2, 3) for y in (-1, 1) for a, b in ((-.03, .01), (.035, -.01))]); k = mark(); fennec(-12, (.0, .5, 0), .8)
@prize
def p_pyramid():
    m = mark(); cyl(.3, .07, (0, 0, .035), brass(), .24, .02); rod((0, 0, .06), (0, 0, .5), .04, brass(), .03); ring(.42, .045, (0, 0, .95), brass(), (90, 0, 0)); cyl(.4, .02, (0, 0, .95), plain('#eef3f6', .02, 1), rot=(90, 0, 0), bevel=.003, n=96); [ball(.035, (math.cos(a) * .47, 0, .95 + math.sin(a) * .47), plain(c, .1, coat=1), None) for i in range(8) for a, c in [(i * math.pi / 4, ('#d2402f', '#2f7fc4', '#2f9a4a', '#e0a01e')[i % 4])]] if 0 else [ball(.035, (math.cos(i * math.pi / 4) * .47, 0, .95 + math.sin(i * math.pi / 4) * .47), plain(('#d2402f', '#2f7fc4', '#2f9a4a', '#e0a01e')[i % 4], .1, coat=1)) for i in range(8)]; group((0, 0, 0), (0, 0, -22), since=m)
@prize
def p_bazaar(): rug(1.25, 1.0, (0, 0, .5), 0, (14, 0, -8), .045)
@prize
def p_drumtent(): scanned('Ukulele_01', (0, .1, 0), (0, 0, 0), h=1.42)
@prize
def p_oasis(): scanned('ceramic_vase_02', (.28, .1, 0), (0, 0, 0), h=.95); scanned('ceramic_vase_02', (-.32, -.12, 0), (0, 0, 60), h=.62); jar('brass_pot_01', (.12, -.42, 0), .28)
@prize
def p_wisdom():
    m = mark(); L = pbr('brown_leather', .4, '#7a2230', bump=.004); box(1.1, .8, .05, (0, 0, .03), L, .015); [cut([(0, 0), (.52, 0), (.5, .06), (.3, .11), (.1, .1), (0, .03)] if s > 0 else [(0, 0), (0, .03), (-.1, .1), (-.3, .11), (-.5, .06), (-.52, 0)], .74, (0, 0, .055), plain('#eadfc4', .8, bump=.003), .004) for s in (-1, 1)]; group((0, 0, .12), (24, 0, 0), since=m); m = mark(); ball(.24, (0, 0, .3), glass('#fff6d8'), (1, 1, 1.1)); cyl(.1, .16, (0, 0, .02), brass(), .12); tube([(-.06, 0, .1), (-.07, 0, .3), (0, 0, .38), (.07, 0, .3), (.06, 0, .1)], .012, plain('#ffc24a', .4, glow=30)); group((0, .28, .72), since=m)
_board('sand', lambda: flat(M('red_sand', 5, '#e2a765', light=1.0, bump=.06, grime=.25)))
_board('tomb', lambda: flat(M('sandstone_blocks_08', 5.5, '#8a6a48', bump=.1, grime=.6)))
_board('mosaic', lambda: flat(M('terracotta_floor_tiles', 5, '#b0623e', bump=.04, grime=.5)))
_board('velvet', lambda: flat(M('quatrefoil_jacquard_fabric', 2.6, '#7a2036', bump=.03, grime=.5)))
_board('oasis', lambda: flat(M('sandstone_cracks', 6, '#c99a62', bump=.1, grime=.35)))
_board('wisdom', lambda: flat(mosaic('#174f7c', '#1d7f86'), None))
@pic
def fox(): fennec(12, (0, 0, 0), 1.32); shoot('fox', (-95, -218, 190, 232), 2.6, 12, fade=.3)
@pic
def quiver(): scanned('quiver_tree_02', (0, 0, 0), (0, 0, 30), h=2.05); rocks([(-.3, -.22, -.02, .2, 0), (.34, -.12, -.02, .16, 70)], 'namaqualand_boulder_05'); tufts(around(8, .3, .2, 3, .12, .22), 'wild_rooibos_bush', (1.4, 1.5, 1.1)); shoot('quiver', (-110, -205, 220, 230), px=1.8)
@pic
def dune():
    X, Y, F = grid(-1.75, 1.75, -1, 1, .015); Z = .7 * np.exp(-((X + .6) / .8) ** 2 - (Y / .7) ** 2) + .55 * np.exp(-((X - .75) / .7) ** 2 - ((Y - .1) / .7) ** 2) + (np.sin((X * .75 + Y * .66) * 26 + fractal2(X, Y, .8, 3, 13) * 7) * .5 + .5) * .014; o = np.zeros_like(X); sheet(X, Y, Z - .05, F, landmat(), dict(grass=o, snow=o, road=o, wet=o, des=o + 1)); fg([(-.95, -.35, .5), (.3, -.3, .4), (1.15, -.2, .5)], 4) if 0 else None
    for x, y, h in ((-.95, -.3, .42), (1.1, -.25, .36)): P = brighter(stock('wild_rooibos_bush'), (1.4, 1.5, 1.1)); r = np.random.default_rng(5); strew(P, np.array([x]), np.array([y]), np.array([.3]), r, h, h + .1, .02)
    shoot('dune', (-170, -150, 340, 157), 1.5, 12, ground=False)
