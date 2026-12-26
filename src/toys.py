"""Painted wooden toy set: every object of VJ Code Corner, modelled here in code and rendered with Blender (bpy).
   python toys.py name [name ...]     renders those pictures to out/
   One map unit is 0.01 Blender units. The camera is orthographic, so pictures fit together on the map."""
import bpy, math, sys, os, random
from mathutils import Vector, Matrix
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
rad = math.radians
QUICK = float(os.environ.get('Q', '1'))

# ---------- materials ----------
MATS = {}
def lin(h):
    h = h.lstrip('#'); f = lambda v: v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4
    return tuple(f(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4)) + (1,)
def paint(col, worn=.55, rough=.42, axis='z', grain=.13, glow=0):
    """Paint on wood: faint grain, and bare wood showing at worn edges."""
    if min(lin(col)[:3]) > .6: grain *= .5
    key = (col, worn, rough, axis, grain, glow)
    if key in MATS: return MATS[key]
    m = bpy.data.materials.new(col); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links
    b = n['Principled BSDF']; b.inputs['Roughness'].default_value = rough
    b.inputs['Coat Weight'].default_value = .22; b.inputs['Coat Roughness'].default_value = .25
    tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); no = n.new('ShaderNodeTexNoise')
    s = [9, 9, 9]; s['xyz'.index(axis)] = .9; mp.inputs['Scale'].default_value = s
    no.inputs['Scale'].default_value = 2.2; no.inputs['Detail'].default_value = 5; no.inputs['Distortion'].default_value = .5
    l.new(tc.outputs['Object'], mp.inputs[0]); l.new(mp.outputs[0], no.inputs['Vector'])
    c = lin(col); dark = tuple(v * (1 - grain * 2.4) for v in c[:3]) + (1,); lite = tuple(min(1, v * (1 + grain)) for v in c[:3]) + (1,)
    r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .32; r.color_ramp.elements[1].position = .62
    r.color_ramp.elements[0].color = dark; r.color_ramp.elements[1].color = lite; l.new(no.outputs[0], r.inputs[0])
    out = r.outputs[0]
    if worn:
        g = n.new('ShaderNodeNewGeometry'); w = n.new('ShaderNodeValToRGB')
        w.color_ramp.elements[0].position = .535; w.color_ramp.elements[1].position = .62
        w.color_ramp.elements[1].color = (worn,) * 3 + (1,)
        mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs['B'].default_value = lin('#f0cf9a')
        l.new(g.outputs['Pointiness'], w.inputs[0]); l.new(w.outputs[0], mx.inputs[0]); l.new(out, mx.inputs['A']); out = mx.outputs['Result']
    l.new(out, b.inputs['Base Color'])
    bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .08; bp.inputs['Distance'].default_value = .02
    l.new(no.outputs[0], bp.inputs['Height']); l.new(bp.outputs[0], b.inputs['Normal'])
    if glow: b.inputs['Emission Color'].default_value = c; b.inputs['Emission Strength'].default_value = glow
    MATS[key] = m; return m
def wood(col='#d9a566', axis='x'): return paint(col, 0, .55, axis, .22)
INK = lambda: paint('#1d2a30', 0, .25)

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

# ---------- scene, light, camera ----------
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); MATS.clear(); GROUP.clear(); sc = bpy.context.scene
    sc.render.engine = 'CYCLES'; sc.cycles.samples = int(40 * QUICK); sc.cycles.use_denoising = True; sc.cycles.max_bounces = 5; sc.render.threads_mode = 'AUTO'
    sc.view_settings.view_transform = 'Standard'; sc.render.film_transparent = True; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.83, .91, 1, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .72
    for e, col, rot, ang in ((3.1, (1, .93, .82), (33, 0, -38), 12), (.5, (.8, .88, 1), (60, 0, 130), 30)):
        s = bpy.data.lights.new('s', 'SUN'); s.energy = e; s.color = col; s.angle = rad(ang); o = bpy.data.objects.new('s', s); o.rotation_euler = [rad(a) for a in rot]; bpy.context.collection.objects.link(o)
def floor(z=0):
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, z)); A().is_shadow_catcher = True
def soften(path):
    """The floor only catches shadows. Its faint overall tint is removed and shadows fade out before the picture's edge."""
    import numpy as np; from PIL import Image
    a = np.asarray(Image.open(path)).astype(np.float32); h, w = a.shape[:2]; al = a[..., 3] / 255
    y, x = np.mgrid[0:h, 0:w]; edge = np.clip(np.minimum(np.minimum(x, w - 1 - x), np.minimum(y, h - 1 - y)) / (.09 * w), 0, 1)
    sh = (a[..., :3].max(-1) < 6) & (al < .97); al = np.where(sh, np.clip((al - .1) / .9, 0, 1) * .8 * edge, al)
    a[..., 3] = al * 255; Image.fromarray(a.astype(np.uint8)).save(path)
def shoot(name, view, px=1.5, tilt=30, floor_z=0, ground=True, samples=None):
    """view: (x, y, w, h) in map units around the foot point, y pointing down as on screen. px: picture pixels per map unit."""
    sc = bpy.context.scene
    if ground: floor(floor_z)
    x, y, w, h = [v / 100 for v in view]; t = rad(tilt)
    right, up, back = Vector((1, 0, 0)), Vector((0, math.sin(t), math.cos(t))), Vector((0, -math.cos(t), math.sin(t)))
    cam = bpy.data.cameras.new('c'); cam.type = 'ORTHO'; cam.ortho_scale = max(w, h); cam.clip_end = 200; o = bpy.data.objects.new('c', cam); bpy.context.collection.objects.link(o)
    o.location = right * (x + w / 2) - up * (y + h / 2) + back * 60; o.rotation_euler = (rad(90 - tilt), 0, 0); sc.camera = o
    sc.render.resolution_x = round(view[2] * px); sc.render.resolution_y = round(view[3] * px)
    if samples: sc.cycles.samples = int(samples * QUICK)
    sc.render.filepath = f'{OUT}/{name}.png'; bpy.ops.render.render(write_still=True); ground and soften(sc.render.filepath); print('rendered', name, flush=True)

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'models.py')).read())
if __name__ == '__main__':
    for n in sys.argv[1:]: reset(); RENDER[n]()
