"""Realistic 3D set for VJ Code Corner: every picture of the game is modelled here in code and rendered with Blender Cycles (bpy).
   python stage.py name [name ...]     renders those pictures to out/
   Materials, sky light and some plants, rocks and props are CC0 scans from Poly Haven. python fetch.py gets them into assets/.
   One map unit is 0.01 Blender units. The camera is orthographic, so pictures fit together on the map."""
import bpy, bmesh, math, sys, os, random
import numpy as np
from mathutils import Vector, Matrix, noise
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'out'); SCANS = os.environ.get('SCANS', os.path.join(HERE, 'assets'))
rad = math.radians
QUICK = float(os.environ.get('Q', '1'))

# ---------- materials ----------
MATS = {}
def lin(h):
    if not isinstance(h, str): return (*h, 1)
    h = h.lstrip('#'); f = lambda v: v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4
    return tuple(f(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4)) + (1,)
class Nodes:
    """Short names for building a material: v is a socket or a plain value."""
    def __init__(s, m): m.use_nodes = True; s.m, s.n, s.l = m, m.node_tree.nodes, m.node_tree.links; s.b = s.n['Principled BSDF']; s.geo = s.n.new('ShaderNodeNewGeometry'); s.tc = s.n.new('ShaderNodeTexCoord')
    def set(s, sock, v):
        if isinstance(v, bpy.types.NodeSocket): s.l.new(v, sock)
        else: sock.default_value = v
    def math(s, op, a, b=0, clamp=False): q = s.n.new('ShaderNodeMath'); q.operation = op; q.use_clamp = clamp; s.set(q.inputs[0], a); s.set(q.inputs[1], b); return q.outputs[0]
    def mix(s, f, a, b, mode='MIX'): q = s.n.new('ShaderNodeMix'); q.data_type = 'RGBA'; q.blend_type = mode; s.set(q.inputs[0], f); s.set(q.inputs['A'], a); s.set(q.inputs['B'], b); return q.outputs['Result']
    def ramp(s, v, *stops):
        q = s.n.new('ShaderNodeValToRGB'); e = q.color_ramp.elements
        while len(e) < len(stops): e.new(.5)
        for el, (p, c) in zip(e, stops): el.position = p; el.color = (c, c, c, 1) if isinstance(c, (int, float)) else lin(c)
        s.set(q.inputs[0], v); return q.outputs[0]
    def noise(s, scale, detail=5, dist=0, stretch=None, world=False):
        q = s.n.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = scale; q.inputs['Detail'].default_value = detail; q.inputs['Distortion'].default_value = dist; p = s.geo.outputs['Position'] if world else s.tc.outputs['Object']
        if stretch: mp = s.n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = stretch; s.l.new(p, mp.inputs[0]); p = mp.outputs[0]
        s.l.new(p, q.inputs['Vector']); return q.outputs[0]
    def scan(s, name, size, rot=(0, 0, 0), world=False):
        """The colour, roughness and height pictures of a scan, laid on from all sides. size: Blender units per repeat."""
        mp = s.n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / size,) * 3; mp.inputs['Rotation'].default_value = [rad(a) for a in rot]; s.l.new(s.geo.outputs['Position'] if world else s.tc.outputs['Object'], mp.inputs[0]); o = []
        for k in ('diff', 'rough', 'disp'):
            q = s.n.new('ShaderNodeTexImage'); q.image = bpy.data.images.load(f'{SCANS}/tex/{name}_{k}.jpg', check_existing=True); q.projection = 'BOX'; q.projection_blend = .3
            if k != 'diff': q.image.colorspace_settings.name = 'Non-Color'
            s.l.new(mp.outputs[0], q.inputs[0]); o.append(q.outputs[0])
        return o
    def bump(s, h, dist, strength=1, normal=None): q = s.n.new('ShaderNodeBump'); q.inputs['Strength'].default_value = strength; q.inputs['Distance'].default_value = dist; s.set(q.inputs['Height'], h); normal and s.l.new(normal, q.inputs['Normal']); return q.outputs[0]
    def up(s): q = s.n.new('ShaderNodeSeparateXYZ'); s.l.new(s.geo.outputs['Normal'], q.inputs[0]); return q.outputs[2]
def pbr(name, size=1, tint=None, light=1, metal=None, bump=.02, rough=1, snow=0, rot=(0, 0, 0), worn=0, grime=.35, coat=0, world=False, moss=0):
    """A scanned material. tint paints it, worn lets the bare scan show at edges, snow and moss (0 to 1) lie on what faces up."""
    key = ('pbr', name, size, tint, light, metal, bump, rough, snow, rot, worn, grime, coat, world, moss)
    if key in MATS: return MATS[key]
    m = bpy.data.materials.new(name); q = Nodes(m); d, r, h = q.scan(name, size, rot, world); c = d; b = q.b
    if light != 1: c = q.mix(1, c, (light,) * 3 + (1,), 'MULTIPLY')
    if tint:
        grey = q.n.new('ShaderNodeRGBToBW'); q.l.new(d, grey.inputs[0]); p = q.mix(1, lin(tint), q.ramp(grey.outputs[0], (0, .35), (.55, 1)), 'MULTIPLY')
        c = q.mix(q.ramp(q.math('ADD', q.geo.outputs['Pointiness'], q.math('MULTIPLY', q.noise(6), .12)), (.565, 0), (.61, worn)), p, c) if worn else p
    if grime: c = q.mix(q.math('MULTIPLY', q.ramp(q.noise(1.3, 6), (.42, 0), (.7, 1)), grime), c, q.mix(1, c, (.42, .37, .32, 1), 'MULTIPLY'))
    ro = q.math('MULTIPLY', r, rough)
    if moss: f = q.math('MULTIPLY', q.ramp(q.math('ADD', q.up(), q.math('MULTIPLY', q.noise(3, 6), .9)), (.95, 0), (1.15, 1)), moss); c = q.mix(f, c, lin('#52692a'))
    nb = q.bump(h, bump)
    if snow: f = q.ramp(q.math('ADD', q.up(), q.math('MULTIPLY', q.noise(2.6, 7), .55)), (1.12 - snow * .5, 0), (1.17 - snow * .5, 1)); c = q.mix(f, c, lin('#f1f6fc')); ro = q.mix(f, ro, (.55,) * 3 + (1,)); nb = q.bump(f, .03, 1, nb); q.set(b.inputs['Subsurface Weight'], q.math('MULTIPLY', f, .25)); b.inputs['Subsurface Radius'].default_value = (.03, .05, .08)
    q.set(b.inputs['Base Color'], c); q.set(b.inputs['Roughness'], ro); q.l.new(nb, b.inputs['Normal'])
    if metal: b.inputs['Metallic'].default_value = metal
    b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .12; MATS[key] = m; return m
def plain(col, rough=.4, metal=0, coat=0, glow=0, bump=0, scale=20, sss=0, vary=.12):
    """Paint, metal, rubber: one colour with small uneven spots so that it never looks like plastic from a computer."""
    key = ('plain', col, rough, metal, coat, glow, bump, scale, sss, vary)
    if key in MATS: return MATS[key]
    m = bpy.data.materials.new('plain'); q = Nodes(m); b = q.b; c = lin(col); no = q.noise(scale, 6); big = q.noise(1.7, 6)
    q.set(b.inputs['Base Color'], q.mix(q.ramp(big, (.35, 0), (.7, 1)), c, tuple(v * (1 - 2 * vary) for v in c[:3]) + (1,))); q.set(b.inputs['Roughness'], q.math('ADD', rough - .08, q.math('MULTIPLY', big, .2)))
    b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .06
    if bump: q.l.new(q.bump(no, bump), b.inputs['Normal'])
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (.1, .05, .03)
    if glow: b.inputs['Emission Color'].default_value = c; b.inputs['Emission Strength'].default_value = glow
    MATS[key] = m; return m
def glass(col='#ffffff', rough=.02, ior=1.45, bump=0, scale=6, sheet=False):
    key = ('glass', col, rough, ior, bump, sheet)
    if key in MATS: return MATS[key]
    m = bpy.data.materials.new('glass'); q = Nodes(m); b = q.b; b.inputs['Base Color'].default_value = lin(col); b.inputs['Roughness'].default_value = rough; b.inputs['IOR'].default_value = ior; b.inputs['Transmission Weight'].default_value = 1
    if bump: q.l.new(q.bump(q.noise(scale, 5), bump), b.inputs['Normal'])
    MATS[key] = m; return m
def snowmat(tone='#d8e4f1', bump=.03):
    key = ('snow', tone, bump)
    if key in MATS: return MATS[key]
    m = bpy.data.materials.new('snow'); q = Nodes(m); d, r, h = q.scan('snow_02', 1.6, world=False); b = q.b; q.set(b.inputs['Base Color'], q.mix(.25, lin(tone), d)); b.inputs['Roughness'].default_value = .55
    b.inputs['Subsurface Weight'].default_value = .4; b.inputs['Subsurface Radius'].default_value = (.04, .07, .12); q.l.new(q.bump(q.noise(9, 7), bump, 1, q.bump(h, bump)), b.inputs['Normal']); MATS[key] = m; return m
def ice(col='#a8dcf2', deep='#4fa3d1'):
    """Clear blue ice: light goes in, cracks and frost inside."""
    key = ('ice', col, deep)
    if key in MATS: return MATS[key]
    m = bpy.data.materials.new('ice'); q = Nodes(m); b = q.b; n = q.noise(2.2, 8, 1.2); f = q.ramp(n, (.4, 0), (.62, 1)); q.set(b.inputs['Base Color'], q.mix(f, lin(deep), lin(col)))
    q.set(b.inputs['Roughness'], q.math('ADD', q.math('MULTIPLY', f, .3), .06)); b.inputs['Transmission Weight'].default_value = .45; b.inputs['IOR'].default_value = 1.31; b.inputs['Subsurface Weight'].default_value = .6; b.inputs['Subsurface Radius'].default_value = (.08, .2, .35); b.inputs['Subsurface Scale'].default_value = .6
    q.l.new(q.bump(q.noise(5, 8, .8), .05), b.inputs['Normal']); MATS[key] = m; return m
def cloth(col, scan='rough_linen', size=.35): return pbr(scan, size, col, bump=.006, grime=.15)
def planks(col=None, size=1.2, name='weathered_planks', **k): return pbr(name, size, col, **k)

# ---------- shapes ----------
GROUP = []
def done(o, mat, bevel=0, seg=3, loc=None, rot=None):
    if loc: o.location = loc
    if rot: o.rotation_euler = [rad(a) for a in rot]
    me = o.data
    if mat: me.materials.clear(); me.materials.append(mat)
    if bevel:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = seg; b.limit_method = 'ANGLE'; b.angle_limit = rad(35)
        bpy.context.view_layer.objects.active = o
        dg = bpy.context.evaluated_depsgraph_get(); new = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data = new
    for p in o.data.polygons: p.use_smooth = True
    o.data.set_sharp_from_angle(angle=rad(38)); GROUP.append(o); return o
def A(): return bpy.context.active_object
def box(w, d, h, loc, mat, bevel=.03, rot=None):
    bpy.ops.mesh.primitive_cube_add(size=1); o = A(); o.data.transform(Matrix.Diagonal((w, d, h, 1))); return done(o, mat, bevel, loc=loc, rot=rot)
def cyl(r, h, loc, mat, r2=None, bevel=.03, rot=None, n=48):
    bpy.ops.mesh.primitive_cone_add(vertices=n, radius1=r, radius2=r if r2 is None else r2, depth=h); return done(A(), mat, bevel, loc=loc, rot=rot)
def ball(r, loc, mat, s=(1, 1, 1), rot=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=r); o = A(); o.data.transform(Matrix.Diagonal((*s, 1))); return done(o, mat, loc=loc, rot=rot)
def ring(R, r, loc, mat, rot=None, s=(1, 1, 1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=64, minor_segments=16); o = A(); o.data.transform(Matrix.Diagonal((*s, 1))); return done(o, mat, loc=loc, rot=rot)
def cut(pts, t, loc, mat, bevel=.025, rot=None, up=True, holes=()):
    """A flat shape sawn from a board of thickness t. up: standing (x, z), else lying (x, y)."""
    cu = bpy.data.curves.new('c', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; bevel = min(bevel, t * .45)
    cu.extrude = t / 2 - bevel; cu.bevel_depth = bevel; cu.bevel_resolution = 2; cu.offset = -bevel; q = cu.splines.new('POLY'); q.points.add(len(pts) - 1); q.use_cyclic_u = True
    for p, (x, y) in zip(q.points, pts): p.co = (x, y, 0, 1)
    for hole in holes:
        q = cu.splines.new('POLY'); q.points.add(len(hole) - 1); q.use_cyclic_u = True
        for p, (x, y) in zip(q.points, hole): p.co = (x, y, 0, 1)
    o = bpy.data.objects.new('c', cu); bpy.context.collection.objects.link(o); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o)
    import bmesh; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    if up: me.transform(Matrix.Rotation(math.pi / 2, 4, 'X'))
    o = bpy.data.objects.new('c', me); bpy.context.collection.objects.link(o); return done(o, mat, loc=loc, rot=rot)
def smooth(P, n=8, closed=False):
    k = len(P); g = (lambda i: P[i % k]) if closed else (lambda i: P[min(max(i, 0), k - 1)]); o = []
    for i in range(k if closed else k - 1):
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
        for j in range(n): t = j / n; o.append(tuple(.5 * (2 * b[q] + (c[q] - a[q]) * t + (2 * a[q] - 5 * b[q] + 4 * c[q] - d[q]) * t * t + (3 * b[q] - a[q] - 3 * c[q] + d[q]) * t ** 3) for q in (0, 1)))
    return o if closed else o + [tuple(P[-1])]
def turned(prof, loc, mat, rot=None, n=64, smooth=True):
    """Turned on a lathe: prof is a list of (radius, z)."""
    c = lambda a, b, d, e, t: .5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t * t + (3 * b - a - 3 * d + e) * t ** 3)
    if smooth:
        P = [prof[0]] + list(prof) + [prof[-1]]; prof = [(max(0, c(P[i][0], P[i + 1][0], P[i + 2][0], P[i + 3][0], t / 6)), c(P[i][1], P[i + 1][1], P[i + 2][1], P[i + 3][1], t / 6)) for i in range(len(P) - 3) for t in range(6)] + [prof[-1]]
    v, f = [], []; k = len(prof)
    for i in range(n):
        a = 2 * math.pi * i / n; v += [(r * math.cos(a), r * math.sin(a), z) for r, z in prof]
    for i in range(n):
        for j in range(k - 1): f.append((i * k + j, ((i + 1) % n) * k + j, ((i + 1) % n) * k + j + 1, i * k + j + 1))
    me = bpy.data.meshes.new('t'); me.from_pydata(v, [], f); o = bpy.data.objects.new('t', me); bpy.context.collection.objects.link(o)
    import bmesh; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); return done(o, mat, loc=loc, rot=rot)
def rod(a, b, r, mat, r2=None, bevel=.01):
    a, b = Vector(a), Vector(b); d = b - a; o = cyl(r, d.length, (a + b) / 2, mat, r2, bevel, n=32); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('Z', 'Y'); return o
def tube(pts, r, mat):
    cu = bpy.data.curves.new('t', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 6; cu.use_fill_caps = True
    s = cu.splines.new('NURBS'); s.points.add(len(pts) - 1); s.use_endpoint_u = True; s.order_u = 4; s.resolution_u = 12
    for p, q in zip(s.points, pts): p.co = (*q, 1)
    o = bpy.data.objects.new('t', cu); bpy.context.collection.objects.link(o); cu.materials.append(mat); GROUP.append(o); return o
def group(loc=(0, 0, 0), rot=(0, 0, 0), s=1, since=0):
    """Moves everything made since a mark as one piece."""
    e = bpy.data.objects.new('g', None); bpy.context.collection.objects.link(e)
    for o in GROUP[since:]:
        if o.parent is None: o.parent = e
    e.location = loc; e.rotation_euler = [rad(a) for a in rot]; e.scale = s if isinstance(s, tuple) else (s, s, s); GROUP.append(e); return e
mark = lambda: len(GROUP)
def star5(R=.5, r=.24): return [(math.sin(i * math.pi / 5) * (r if i % 2 else R), math.cos(i * math.pi / 5) * (r if i % 2 else R)) for i in range(10)]
def text(s, size, loc, mat, rot=(90, 0, 0), t=.03):
    cu = bpy.data.curves.new('x', 'FONT'); cu.body = s; cu.size = size; cu.extrude = t; cu.bevel_depth = .008; cu.offset = size * .03; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    o = bpy.data.objects.new('x', cu); bpy.context.collection.objects.link(o); cu.materials.append(mat); o.location = loc; o.rotation_euler = [rad(a) for a in rot]; GROUP.append(o); return o


def scanned(name, loc=(0, 0, 0), rot=(0, 0, 0), h=None, s=None, keep=None, snow=0):
    """A Poly Haven model, standing on z = 0. h: wanted height. keep: only the parts whose name has this in it."""
    old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{SCANS}/model/{name}/{name}.gltf'); new = [o for o in bpy.data.objects if o not in old]; bpy.context.view_layer.update()
    ms = [o for o in new if o.type == 'MESH']; use = [o for o in ms if not keep or keep in o.name]; parts = []
    for o in use:
        me = o.data.copy(); me.transform(o.matrix_world); q = bpy.data.objects.new(o.name, me); bpy.context.collection.objects.link(q); parts.append(q)
    for o in new: bpy.data.objects.remove(o)
    lo, hi = bounds(parts); sc = s or (h / (hi.z - lo.z) if h else 1); m = mark(); c = (lo + hi) / 2
    for q in parts: q.data.transform(Matrix.Translation((-c.x, -c.y, -lo.z))); GROUP.append(q)
    if snow: [add_snow(mt, snow) for mt in {mt for q in parts for mt in q.data.materials if mt}]
    group(loc, rot, sc, m); return parts
def bounds(parts):
    P = np.concatenate([np.array([v for c in o.bound_box for v in c]).reshape(-1, 3) for o in parts]); return Vector(P.min(0)), Vector(P.max(0))
def add_snow(m, amount):
    """Snow on what faces up, on top of a scanned model's own material."""
    if m.get('snowy'): return
    m['snowy'] = 1; n, l = m.node_tree.nodes, m.node_tree.links; b = next(q for q in n if q.type == 'BSDF_PRINCIPLED'); geo = n.new('ShaderNodeNewGeometry'); sep = n.new('ShaderNodeSeparateXYZ'); l.new(geo.outputs['True Normal'], sep.inputs[0]); no = n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 3; l.new(geo.outputs['Position'], no.inputs['Vector'])
    ad = n.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; l.new(no.outputs[0], ad.inputs[0]); ad.inputs[1].default_value = .8; ab = n.new('ShaderNodeMath'); ab.operation = 'ABSOLUTE'; l.new(sep.outputs[2], ab.inputs[0]); l.new(ab.outputs[0], ad.inputs[2]); r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = 1.2 - amount * .8; r.color_ramp.elements[1].position = 1.28 - amount * .8; l.new(ad.outputs[0], r.inputs[0])
    mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; l.new(r.outputs[0], mx.inputs[0]); s = b.inputs['Base Color']; hs = n.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = .35; s.links and l.new(s.links[0].from_socket, hs.inputs['Color']); (l.new(hs.outputs[0], mx.inputs['A']) if s.links else setattr(mx.inputs['A'], 'default_value', s.default_value)); mx.inputs['B'].default_value = lin('#f2f7fc'); l.new(mx.outputs['Result'], s)
def scatter(parts, spots):
    """Many copies of the same mesh without using more memory. spots: (location, turn, size)."""
    for i, (loc, turn, s) in enumerate(spots): p = parts[i % len(parts)]; o = bpy.data.objects.new('i', p.data); o.matrix_world = Matrix.Translation(loc) @ Matrix.Rotation(rad(turn), 4, 'Z') @ Matrix.Scale(s, 4); bpy.context.collection.objects.link(o); GROUP.append(o)
def melt(since, voxel=.02, mat=None, smooth_n=6):
    """Joins everything made since a mark into one soft skin, as if it were clay."""
    bpy.context.view_layer.update(); parts = [o for o in GROUP[since:] if o.type == 'MESH']; bm = bmesh.new()
    for o in parts: me = o.data.copy(); me.transform(o.matrix_world); bm.from_mesh(me); bpy.data.meshes.remove(me)
    for o in GROUP[since:]: bpy.data.objects.remove(o)
    del GROUP[since:]; me = bpy.data.meshes.new('melt'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('melt', me); bpy.context.collection.objects.link(o)
    r = o.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = voxel; r.use_smooth_shade = True; s = o.modifiers.new('s', 'SMOOTH'); s.factor = .6; s.iterations = smooth_n; bake(o)
    if mat: o.data.materials.clear(); o.data.materials.append(mat)
    GROUP.append(o); return o
def bake(o): dg = bpy.context.evaluated_depsgraph_get(); new = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data = new
def rough_up(o, amount, scale=2, levels=0, seed=0, up=1):
    """Pushes a surface in and out with natural noise, for rock, snow and old walls."""
    if levels: s = o.modifiers.new('s', 'SUBSURF'); s.subdivision_type = 'SIMPLE'; s.levels = levels; bake(o)
    me = o.data; n = len(me.vertices); co = np.empty(n * 3, 'f'); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); no = np.empty(n * 3, 'f'); me.vertices.foreach_get('normal', no); no = no.reshape(-1, 3)
    d = np.array([noise.fractal(Vector(p) * scale + Vector((seed, 0, 0)), 1, 2, 5) for p in co]); co += no * (d * amount)[:, None]; me.vertices.foreach_set('co', co.ravel()); me.update()
    for p in me.polygons: p.use_smooth = True
    return o
def fur(o, n, length, colour, comb, thick=.0022, seed=1, wild=.35, lie=.72):
    """Real hairs on a mesh. length and colour are functions of positions (N x 3); comb gives the direction the hair lies in."""
    r = np.random.default_rng(seed); me = o.data; me.calc_loop_triangles(); T = np.empty(len(me.loop_triangles) * 3, 'i'); me.loop_triangles.foreach_get('vertices', T); T = T.reshape(-1, 3); V = np.empty(len(me.vertices) * 3, 'f'); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3); N = np.empty(len(me.vertices) * 3, 'f'); me.vertices.foreach_get('normal', N); N = N.reshape(-1, 3)
    a, b, c = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]; ar = np.linalg.norm(np.cross(b - a, c - a), axis=1); t = r.choice(len(T), n, p=ar / ar.sum()); u, v = r.random(n), r.random(n); f = u + v > 1; u[f], v[f] = 1 - u[f], 1 - v[f]; w = 1 - u - v
    P = a[t] * w[:, None] + b[t] * u[:, None] + c[t] * v[:, None]; Q = N[T[t, 0]] * w[:, None] + N[T[t, 1]] * u[:, None] + N[T[t, 2]] * v[:, None]; Q /= np.linalg.norm(Q, axis=1)[:, None] + 1e-9
    L = length(P) * r.uniform(.7, 1.15, n); k = L > .004; P, Q, L = P[k], Q[k], L[k]; n = len(P); D = comb(P); D = D - Q * (D * Q).sum(1)[:, None]; D /= np.linalg.norm(D, axis=1)[:, None] + 1e-6
    # neighbouring hairs clump together a little
    cl = np.array([noise.noise_vector(Vector(p) * 14) for p in P]); D = D + cl * wild + r.normal(0, .12, (n, 3)); D /= np.linalg.norm(D, axis=1)[:, None]; K = 5; pts = np.empty((n, K, 3), 'f')
    for i in range(K): s = i / (K - 1); pts[:, i] = P + (Q * (s * (1 - lie * .55 * s))[:, None] if False else Q * (s * (1 - lie * .6 * s)) * L[:, None]) + D * (lie * s ** 1.5 * L)[:, None]
    hc = bpy.data.hair_curves.new('fur'); hc.add_curves([K] * n); hc.points.foreach_set('position', pts.ravel()); rd = np.tile(np.linspace(1, .25, K, dtype='f') * thick, n); at = hc.attributes.get('radius') or hc.attributes.new('radius', 'FLOAT', 'POINT'); at.data.foreach_set('value', rd)
    C = np.ones((n, 4), 'f'); C[:, :3] = colour(P) * r.uniform(.72, 1.2, n)[:, None]; at = hc.attributes.new('tint', 'FLOAT_COLOR', 'CURVE'); at.data.foreach_set('color', C.ravel())
    if 'fur' not in MATS:
        m = bpy.data.materials.new('fur'); m.use_nodes = True; nd, l = m.node_tree.nodes, m.node_tree.links; h = nd.new('ShaderNodeBsdfHairPrincipled'); h.parametrization = 'COLOR'; h.inputs['Roughness'].default_value = .32; h.inputs['Radial Roughness'].default_value = .45; at = nd.new('ShaderNodeAttribute'); at.attribute_name = 'tint'; l.new(at.outputs['Color'], h.inputs['Color']); l.new(h.outputs[0], nd['Material Output'].inputs[0]); MATS['fur'] = m
    hc.materials.append(MATS['fur']); q = bpy.data.objects.new('fur', hc); bpy.context.collection.objects.link(q); q.matrix_world = o.matrix_world.copy(); GROUP.append(q); return q

# ---------- scene, light, camera ----------
SUN = (40, 0, -42)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); MATS.clear(); GROUP.clear(); sc = bpy.context.scene
    try: bpy.ops.preferences.addon_enable(module='io_scene_gltf2')
    except Exception: pass
    sc.render.engine = 'CYCLES'; c = sc.cycles; c.samples = int(72 * QUICK); c.use_denoising = True; c.use_adaptive_sampling = True; c.adaptive_threshold = .025; c.max_bounces = 8; c.transparent_max_bounces = 16; c.caustics_reflective = c.caustics_refractive = False; sc.render.threads_mode = 'AUTO'; sc.render.use_persistent_data = False
    sc.cycles_curves.shape = 'RIBBONS'; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Punchy'; sc.view_settings.exposure = .55; sc.render.film_transparent = True; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; n, l = w.node_tree.nodes, w.node_tree.links; e = n.new('ShaderNodeTexEnvironment'); e.image = bpy.data.images.load(f'{SCANS}/hdri/kloofendal_43d_clear_puresky.hdr'); mp = n.new('ShaderNodeMapping'); tc = n.new('ShaderNodeTexCoord'); mp.inputs['Rotation'].default_value = (0, 0, rad(SKYTURN)); l.new(tc.outputs['Generated'], mp.inputs[0]); l.new(mp.outputs[0], e.inputs[0]); sep = n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Generated'], sep.inputs[0]); lt = n.new('ShaderNodeMath'); lt.operation = 'LESS_THAN'; l.new(sep.outputs[2], lt.inputs[0]); lt.inputs[1].default_value = 0; mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; l.new(lt.outputs[0], mx.inputs[0]); l.new(e.outputs[0], mx.inputs['A']); mx.inputs['B'].default_value = (.62, .57, .5, 1); l.new(mx.outputs['Result'], n['Background'].inputs[0]); n['Background'].inputs[1].default_value = .75
    s = bpy.data.lights.new('s', 'SUN'); s.energy = 4.2; s.color = (1, .92, .8); s.angle = rad(1.2); o = bpy.data.objects.new('s', s); o.rotation_euler = [rad(a) for a in SUN]; bpy.context.collection.objects.link(o)
SKYTURN = 0
def floor(z=0):
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, z)); A().is_shadow_catcher = True
def soften(path, fade=.09):
    """The floor only catches shadows. Its faint overall tint is removed and shadows fade out before the picture's edge."""
    from PIL import Image
    a = np.asarray(Image.open(path)).astype(np.float32); h, w = a.shape[:2]; al = a[..., 3] / 255
    y, x = np.mgrid[0:h, 0:w]; edge = np.clip(np.minimum(np.minimum(x, w - 1 - x), np.minimum(y, h - 1 - y)) / (fade * w), 0, 1)
    sh = (a[..., :3].max(-1) < 6) & (al < .97); al = np.where(sh, np.clip((al - .1) / .9, 0, 1) * .85 * edge, al)
    a[..., 3] = al * 255; Image.fromarray(a.astype(np.uint8)).save(path)
def shoot(name, view, px=1.5, tilt=30, floor_z=0, ground=True, samples=None, fade=.09, vivid=False):
    """view: (x, y, w, h) in map units around the foot point, y pointing down as on screen. px: picture pixels per map unit."""
    sc = bpy.context.scene
    if ground: floor(floor_z)
    x, y, w, h = [v / 100 for v in view]; t = rad(tilt)
    right, up, back = Vector((1, 0, 0)), Vector((0, math.sin(t), math.cos(t))), Vector((0, -math.cos(t), math.sin(t)))
    cam = bpy.data.cameras.new('c'); cam.type = 'ORTHO'; cam.ortho_scale = max(w, h); cam.clip_end = 200; o = bpy.data.objects.new('c', cam); bpy.context.collection.objects.link(o)
    o.location = right * (x + w / 2) - up * (y + h / 2) + back * 60; o.rotation_euler = (rad(90 - tilt), 0, 0); sc.camera = o
    sc.render.resolution_x = round(view[2] * px); sc.render.resolution_y = round(view[3] * px)
    if vivid: sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'; sc.view_settings.exposure = -.62  # strong colours for game pieces
    if samples: sc.cycles.samples = int(samples * QUICK)
    sc.render.filepath = f'{OUT}/{name}.png'; bpy.ops.render.render(write_still=True); ground and soften(sc.render.filepath, fade); print('rendered', name, flush=True)


for part in ('models.py', 'land.py', 'desert.py'): exec(open(os.path.join(HERE, part)).read())
if __name__ == '__main__':
    import time
    for n in sys.argv[1:]: t = time.time(); reset(); RENDER[n](); print(n, round(time.time() - t), 's', flush=True)
