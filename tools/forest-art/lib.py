# あみ図の森 絵の道具箱（Blender = bpy）。形はすべてこのファイルの計算で作る
import bpy, math, random, os
import numpy as np
from mathutils import Vector, Matrix, Euler
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('ART_OUT', '/tmp/forest-out')
S = int(os.environ.get('ART_S', '40')); K = float(os.environ.get('ART_SCALE', '1'))
FONT = os.environ.get('ART_FONT', '/tmp/ZenMaru.ttf')
os.makedirs(OUT, exist_ok=True)
sc = None; _m = {}

def lin(h): return tuple((int(h[i:i+2], 16) / 255) ** 2.2 for i in (1, 3, 5)) + (1,)

def reset(seed=3, sky='#cfe6ea', sky_s=.9):
    global sc
    bpy.ops.wm.read_factory_settings(use_empty=True); _m.clear(); random.seed(seed); np.random.seed(seed)
    sc = bpy.context.scene; r = sc.render; r.engine = 'CYCLES'; c = sc.cycles
    c.device = 'CPU'; c.samples = S; c.use_denoising = True; c.max_bounces = 5; c.transparent_max_bounces = 8
    c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4
    sc.view_settings.view_transform = 'Standard'
    r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; r.threads_mode = 'FIXED'
    r.threads = int(os.environ.get('ART_T', '4'))
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    b = w.node_tree.nodes['Background']; b.inputs[0].default_value = lin(sky); b.inputs[1].default_value = sky_s

def add(o): sc.collection.objects.link(o); return o
def sun(d, e=3.5, c='#ffe6b8', a=6):
    l = bpy.data.lights.new('s', 'SUN'); l.energy = e; l.color = lin(c)[:3]; l.angle = math.radians(a)
    o = add(bpy.data.objects.new('s', l)); o.rotation_euler = Vector(d).to_track_quat('-Z', 'Y').to_euler(); return o
def lamp(p, e=60, c='#ffc46b', r=.15):
    l = bpy.data.lights.new('p', 'POINT'); l.energy = e; l.color = lin(c)[:3]; l.shadow_soft_size = r
    o = add(bpy.data.objects.new('p', l)); o.location = p; return o
def camera(p, t, lens=40, ortho=None):
    c = bpy.data.cameras.new('c'); o = add(bpy.data.objects.new('c', c)); o.location = p
    o.rotation_euler = (Vector(t) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); c.lens = lens
    if ortho: c.type = 'ORTHO'; c.ortho_scale = ortho
    sc.camera = o; return o
def render(name, w, h, alpha=True):
    r = sc.render; r.resolution_x = round(w * K); r.resolution_y = round(h * K); r.film_transparent = alpha
    r.filepath = f'{OUT}/{name}.png'; bpy.ops.render.render(write_still=True); print('OK', name, flush=True)

# ---- 材質 ----
def mat(c, c2=None, rough=.75, scale=3, bump=.0, trans=0, vary=0, stretch=(1, 1, 1), emit=0, sheen=0, coord='Object', detail=5, bscale=None, metal=0):
    """c と c2 をノイズでまぜる。trans=光が葉をすける、vary=物ごとの明るさのちがい、bump=でこぼこ"""
    key = (c, c2, rough, scale, bump, trans, vary, stretch, emit, sheen, coord, bscale, metal)
    if key in _m: return _m[key]
    m = bpy.data.materials.new('m'); m.use_nodes = True; t = m.node_tree; N = t.nodes; L = t.links; b = N['Principled BSDF']
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if sheen: b.inputs['Sheen Weight'].default_value = sheen
    tc = N.new('ShaderNodeTexCoord')
    if coord == 'World': src = N.new('ShaderNodeNewGeometry').outputs['Position']
    else: src = tc.outputs[coord]
    mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = stretch; L.new(src, mp.inputs[0])
    n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = detail; L.new(mp.outputs[0], n.inputs['Vector'])
    r = N.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .32; e[1].position = .68; e[0].color = lin(c); e[1].color = lin(c2 or c); L.new(n.outputs[0], r.inputs[0]); col = r.outputs[0]
    if vary:
        oi = N.new('ShaderNodeObjectInfo'); h = N.new('ShaderNodeHueSaturation'); a = N.new('ShaderNodeMapRange')
        a.inputs['To Min'].default_value = 1 - vary; a.inputs['To Max'].default_value = 1 + vary; L.new(oi.outputs['Random'], a.inputs[0]); L.new(a.outputs[0], h.inputs['Value'])
        a2 = N.new('ShaderNodeMapRange'); a2.inputs['To Min'].default_value = .5 - vary * .09; a2.inputs['To Max'].default_value = .5 + vary * .07
        L.new(oi.outputs['Random'], a2.inputs[0]); L.new(a2.outputs[0], h.inputs['Hue']); L.new(col, h.inputs['Color']); col = h.outputs[0]
    L.new(col, b.inputs['Base Color'])
    if bump:
        n2 = n
        if bscale: n2 = N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = bscale; n2.inputs['Detail'].default_value = 4; L.new(mp.outputs[0], n2.inputs['Vector'])
        bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .05; L.new(n2.outputs[0], bp.inputs['Height']); L.new(bp.outputs[0], b.inputs['Normal'])
    if emit: L.new(col, b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit
    if trans:
        tr = N.new('ShaderNodeBsdfTranslucent'); L.new(col, tr.inputs[0]); mx = N.new('ShaderNodeMixShader'); mx.inputs[0].default_value = trans
        L.new(b.outputs[0], mx.inputs[1]); L.new(tr.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], N['Material Output'].inputs[0])
    _m[key] = m; return m
def yarn(c, c2=None): return mat(c, c2 or c, .9, 9, .5, sheen=.35, bscale=26)
def wood(c='#7a5233', c2='#b98a58', axis='x'): return mat(c, c2, .7, 2.2, .35, stretch={'x': (.7, 9, 9), 'y': (9, .7, 9), 'z': (9, 9, .7)}[axis])
BARK = ('#5b4434', '#9a7c5e')
def fog(color='#e6efd2', near=14, length=16, top=.93):
    """遠くほど、もやにとける。すべての材質にあとからかける"""
    for m in bpy.data.materials:
        if not m.node_tree: continue
        N = m.node_tree.nodes; L = m.node_tree.links; o = N['Material Output']
        if not o.inputs[0].links: continue
        s = o.inputs[0].links[0].from_socket; c = N.new('ShaderNodeCameraData'); a = N.new('ShaderNodeMapRange')
        a.inputs['From Min'].default_value = near; a.inputs['From Max'].default_value = near + length; a.inputs['To Max'].default_value = top; a.interpolation_type = 'SMOOTHSTEP'
        e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = lin(color); x = N.new('ShaderNodeMixShader')
        L.new(c.outputs['View Distance'], a.inputs[0]); L.new(a.outputs[0], x.inputs[0]); L.new(s, x.inputs[1]); L.new(e.outputs[0], x.inputs[2]); L.new(x.outputs[0], o.inputs[0])

# ---- 形 ----
def mesh(v, f, m=None, smooth=False, name='x'):
    d = bpy.data.meshes.new(name); d.from_pydata([tuple(p) for p in v], [], [tuple(int(i) for i in q) for q in f]); d.update()
    if smooth: d.polygons.foreach_set('use_smooth', [True] * len(d.polygons))
    if m: d.materials.append(m)
    return d
def obj(d, p=(0, 0, 0), s=1, r=(0, 0, 0)):
    o = add(bpy.data.objects.new('o', d)); o.location = p; o.scale = (s,) * 3 if isinstance(s, (int, float)) else s; o.rotation_euler = r; return o
def prim(kind, m, p=(0, 0, 0), s=1, r=(0, 0, 0), bevel=0, seg=4, **k):
    getattr(bpy.ops.mesh, f'primitive_{kind}_add')(**k); o = bpy.context.object; o.location = p; o.scale = (s,) * 3 if isinstance(s, (int, float)) else s; o.rotation_euler = r; o.data.materials.append(m)
    if bevel:
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = seg
    o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons)); return o
def ball(m, p, s=1, r=(0, 0, 0)): return prim('uv_sphere', m, p, s, r, segments=40, ring_count=24, radius=1)
def box(m, p, s, r=(0, 0, 0), bevel=.05): return prim('cube', m, p, s, r, bevel, size=1)
def tube(pts, r, m, cyc=False, radii=None, res=3, kind='POLY'):
    c = bpy.data.curves.new('t', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = res; c.use_fill_caps = True
    s = c.splines.new(kind); s.points.add(len(pts) - 1)
    s.points.foreach_set('co', [x for p in pts for x in (*p, 1)])
    if radii is not None: s.points.foreach_set('radius', list(radii))
    s.use_cyclic_u = cyc; s.use_smooth = True
    c.materials.append(m); return add(bpy.data.objects.new('t', c))
def lathe(prof, m, p=(0, 0, 0), s=1, n=40, wob=0, r=(0, 0, 0)):
    """(半径, 高さ) の線を回して作る"""
    P = np.array(prof); a = np.linspace(0, 2 * math.pi, n, endpoint=False); v = []
    for R, z in P: v += [(R * math.cos(t) * (1 + wob * math.sin(3 * t + z * 2)), R * math.sin(t) * (1 + wob * math.cos(2 * t + 1)), z) for t in a]
    f = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(P) - 1) for j in range(n)]
    return obj(mesh(v, f, m, True), p, s, r)
def text(t, m, p, size=1, ext=.08, bev=.03, r=(math.pi / 2, 0, 0)):
    c = bpy.data.curves.new('t', 'FONT'); c.body = t; c.font = bpy.data.fonts.load(FONT); c.size = size; c.extrude = ext; c.bevel_depth = bev; c.bevel_resolution = 4
    c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.materials.append(m); o = add(bpy.data.objects.new('t', c)); o.location = p; o.rotation_euler = r; return o

# ---- 毛糸 ----
def yarnball(p, R=1, c='#c94f64', c2=None, turns=6, groups=7, tail=True, seed=1):
    m = yarn(c, c2); rnd = random.Random(seed); w = R * .1
    ball(m, p, R * .93)
    for g in range(groups):
        q = Euler((rnd.uniform(0, 6.3), rnd.uniform(0, 6.3), rnd.uniform(0, 6.3))).to_matrix(); pts = []
        for i in range(turns * 40):
            a = i / 40 * 2 * math.pi; h = (i / (turns * 40) - .5) * turns * w * 1.95; rr = math.sqrt(max(.05, 1 - (h / R) ** 2)) * R * (.93 + .09 * (g / groups))
            pts.append(Vector(p) + q @ Vector((rr * math.cos(a), rr * math.sin(a), h)))
        tube(pts, w, m, res=2)
    if tail:
        tube([Vector(p) + Vector((R * .5 + i * R * .06, -R * .75 - math.sin(i * .28) * R * .22, -R * .93 + .02)) for i in range(34)], w, m, res=2)
def cord(path, r, cols, m_turn=1.0, closed=False, strands=2):
    """2本よりのひも。path は点の列、m_turn は長さ1あたりの回転数"""
    P = [Vector(p) for p in path]; n = len(P); L = [0]
    for i in range(1, n): L.append(L[-1] + (P[i] - P[i - 1]).length)
    tot = L[-1] + ((P[0] - P[-1]).length if closed else 0); T = round(tot * m_turn) if closed else tot * m_turn
    for s in range(strands):
        pts = []
        for i in range(n):
            t = (P[(i + 1) % n] - P[i - 1]) if closed or 0 < i < n - 1 else (P[1] - P[0] if i == 0 else P[-1] - P[-2]); t.normalize()
            u = Vector((0, -1, 0)); v = t.cross(u).normalized(); u = v.cross(t).normalized(); a = 2 * math.pi * (L[i] / tot * T + s / strands)
            pts.append(P[i] + (u * math.cos(a) + v * math.sin(a)) * r * .55)
        tube(pts, r * .62, yarn(cols[s % len(cols)]), cyc=closed, res=3)
def knit(surf, cols, rows, r, m, wrap=True, seg=16):
    """メリヤス編みの面。surf(u,v) が 0〜1 の場所を (点, 外向き) で返す。m は 1つか、だんごとの一覧"""
    for j in range(rows):
        pts = []
        for i in range(cols * seg + (0 if wrap else 1)):
            t = i / seg * 2 * math.pi; u = (i / seg - .19 * math.sin(2 * t)) / cols; v = (j + .5 - .78 * math.cos(t)) / rows; d = .55 * math.cos(2 * t)
            p, n = surf(u, v); pts.append(Vector(p) + Vector(n) * (-d * r))
        tube(pts, r, m[j % len(m)] if isinstance(m, list) else m, cyc=wrap, res=2)

# ---- 森 ----
def leafclump(m, n=420, size=.17, seed=0, flat=1.0):
    g = np.random.default_rng(seed); d = g.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; c = d * (g.uniform(.72, 1.04, (n, 1))); c[:, 2] *= flat
    a = np.cross(d, g.normal(size=(n, 3))); a /= np.linalg.norm(a, axis=1)[:, None]; b = np.cross(d, a); s = size * g.uniform(.7, 1.3, (n, 1)); up = d * s * .3
    V = np.stack([c - a * s, c - b * s * .5 + up, c + a * s * 1.1 - up, c + b * s * .5 + up], 1).reshape(-1, 3); i = np.arange(n) * 4
    f = np.concatenate([np.stack([i, i + 1, i + 2], 1), np.stack([i, i + 2, i + 3], 1)]); return mesh(V, f, m)
def blades(pos, h, m, w=.02, lean=.35, seed=0):
    """草。pos は根もとの場所の一覧"""
    g = np.random.default_rng(seed); n = len(pos); a = g.uniform(0, 6.28, n); H = h * g.uniform(.5, 1.25, n); s = np.stack([np.cos(a), np.sin(a), 0 * a], 1) * w
    b = g.uniform(0, 6.28, n); l = np.stack([np.cos(b), np.sin(b), 0 * b], 1) * (H * lean * g.uniform(.3, 1.4, n))[:, None]; z = np.zeros((n, 3)); z[:, 2] = H; p = np.asarray(pos)
    V = np.stack([p - s, p + s, p + s * .75 + l * .35 + z * .55, p - s * .75 + l * .35 + z * .55, p + l + z], 1).reshape(-1, 3); i = np.arange(n) * 5
    f = [*np.stack([i, i + 1, i + 2, i + 3], 1), *np.stack([i + 3, i + 2, i + 4], 1)]; return obj(mesh(V, f, m))
def tree(p, h=7, r=.32, crown=2.2, clumps=None, n=16, lean=0, seed=0, bark=BARK, low=.45):
    rnd = random.Random(seed); m = mat(*bark, .9, 1.6, .9, stretch=(5, 5, .8)); P = Vector(p)
    tr = [P + Vector((lean * (i / 9) ** 1.6 + math.sin(i * .9 + seed) * r * .3, 0, h * .82 * i / 9)) for i in range(10)]
    tube(tr, r, m, radii=[1.9, 1.25, 1.05, .95, .88, .8, .7, .6, .45, .3], res=6, kind='POLY')
    for k in range(5):
        a = k * 1.26 + seed; q = P + Vector((math.cos(a) * r * 1.3, math.sin(a) * r * 1.3, .25)); tube([q, q + Vector((math.cos(a) * r * 1.6, math.sin(a) * r * 1.6, -.28))], r * .42, m, radii=[1, .3])
    if clumps:
        for k in range(5):
            a = rnd.uniform(0, 6.3); b = tr[7 + k % 2]; tube([b, b + Vector((math.cos(a) * crown * .35, math.sin(a) * crown * .3, crown * .45))], r * .3, m, radii=[1, .3])
        for k in range(n):
            a = rnd.uniform(0, 6.3); e = rnd.uniform(-1, 1); R = crown * math.sqrt(1 - e * e * .8) * rnd.uniform(.45, 1)
            obj(rnd.choice(clumps), P + Vector((lean + math.cos(a) * R, math.sin(a) * R * .8, h * (low + .5) + e * crown * .75)), crown * rnd.uniform(.34, .52), (rnd.uniform(0, 6), rnd.uniform(0, 6), rnd.uniform(0, 6)))
def mushroom(p, s=1, c='#c9483f', c2='#e0705a', dots=True, seed=0, tilt=0):
    e = bpy.data.objects.new('e', None); add(e); rnd = random.Random(seed)
    parts = [lathe([(.0, 0), (.2, 0), (.17, .2), (.13, .5), (.14, .8), (0, .85)], mat('#efe2c8', '#fff6e4', .8, 4, .2, stretch=(4, 4, .6))),
             lathe([(.12, .72), (.42, .66), (.56, .68), (.6, .76), (.55, .92), (.42, 1.08), (.22, 1.19), (0, 1.23)], mat(c, c2, .45, 2, .08)),
             lathe([(.1, .75), (.5, .69), (.57, .7)], mat('#ead9bb', None, .9))]
    if dots:
        for k in range(13):
            a = k * 2.4; t = .18 + .8 * (k / 13); R = .56 * math.sin(t * 1.45); z = .72 + .5 * math.cos(t * 1.45); q = ball(mat('#fff5e2', None, .8), (R * math.cos(a), R * math.sin(a), z), .035 + .035 * rnd.random()); parts.append(q)
    for o in parts: o.parent = e
    e.location = p; e.scale = (s,) * 3; e.rotation_euler = (tilt, tilt * .6, seed); return e
def flower(p, s=.1, c='#fff7ef', seed=0):
    rnd = random.Random(seed); m = mat(c, None, .7, trans=.25); d = bpy.data.meshes.get('fl' + c)
    if not d:
        V = []; F = []
        for k in range(5):
            a = k * 1.2566
            for t, w, z in ((.12, .1, 0), (.55, .36, .14), (.95, .3, .12), (1.06, 0, .08)):
                ca, sa = math.cos(a), math.sin(a); V += [(t * ca - w * sa, t * sa + w * ca, z), (t * ca + w * sa, t * sa - w * ca, z)]
            b = k * 8; F += [(b, b + 1, b + 3, b + 2), (b + 2, b + 3, b + 5, b + 4), (b + 4, b + 5, b + 7, b + 6)]
        d = mesh(V, F, m, name='fl' + c)
    r = (rnd.uniform(.3, 1.0), rnd.uniform(-.4, .4), rnd.uniform(0, 6)); obj(d, p, s, r); ball(mat('#f4b83f', None, .7), Vector(p) + Vector((0, -.01, s * .1)), s * .24)
    tube([Vector(p), Vector(p) - Vector((0, 0, s * 4))], s * .07, mat('#5c8a45'))
def fern(p, s=1, c=('#3f7d3f', '#86b957'), n=7, seed=0):
    rnd = random.Random(seed); V = []; F = []
    for k in range(n):
        a = k / n * 6.28 + rnd.uniform(-.3, .3); L = rnd.uniform(.75, 1.1); ca, sa = math.cos(a), math.sin(a)
        for i in range(1, 15):
            t = i / 14; x = L * t; z = L * (1.05 * t - .85 * t * t); w = .24 * math.sin(math.pi * min(1, t * .93 + .07)) ** .8 * L
            for sg in (1, -1):
                b = len(V); 
                for u, vv in ((0, -.028), (.6, -.04), (1, .02), (.6, .045), (0, .028)):
                    X = x + vv + u * .06; Y = sg * w * u; Z = z - .05 * u * u; V.append((X * ca - Y * sa, X * sa + Y * ca, Z))
                F.append((b, b + 1, b + 2, b + 3, b + 4))
    return obj(mesh(V, F, mat(*c, .7, 2, trans=.35)), p, s)
def lantern(p, s=1, glow=1.6, hang=.0):
    P = Vector(p); br = mat('#5a4230', '#80603f', .5, 4); g = mat('#ffd98a', '#ffc25a', .5, 1, emit=glow)
    lathe([(0, 0), (.27, 0), (.3, .05), (.24, .1), (0, .1)], br, P, s); lathe([(.2, .1), (.235, .3), (.2, .52)], g, P, s)
    lathe([(.27, .5), (.31, .54), (.2, .7), (.06, .78), (0, .8)], br, P, s)
    for k in range(6):
        a = k * 1.047; tube([P + Vector((math.cos(a) * R, math.sin(a) * R, z)) * s for R, z in ((.22, .09), (.255, .3), (.23, .53))], .016 * s, br)
    tube([P + Vector((math.cos(a) * .1, 0, .84 + math.sin(a) * .1)) * s for a in np.linspace(0, 6.28, 20)], .015 * s, br)
    if hang: tube([P + Vector((0, 0, .93 * s)), P + Vector((0, 0, .93 * s + hang))], .012, br)
def cottage(p, s=1, rows=13):
    """毛糸の家。屋根は編んだ帽子"""
    n0 = set(sc.collection.objects)
    wall = mat('#f1e2c4', '#fbf1da', .9, 3, .35); br = wood('#6b4730', '#9b6d45', 'z')
    lathe([(0, 0), (1.12, 0), (1.18, .3), (1.13, .9), (1.0, 1.35), (0, 1.4)], wall, n=56, wob=.015)
    def hat(u, v):                                      # つばからてっぺんまで
        a = -2 * math.pi * u; t = min(1.02, max(0, v)); R = 1.5 * math.cos(t * 1.5) ** .8 + .04; z = 1.05 + 1.75 * t ** .92 + .15 * math.sin(t * 3); x = .28 * t * t
        n = Vector((math.cos(a), math.sin(a), .55)).normalized(); return (R * math.cos(a) + x, R * math.sin(a), z), n
    cs = ['#c4505f', '#c4505f', '#c4505f', '#f6e7cf', '#d98a4a', '#f6e7cf']; ms = [yarn(cs[(j - 2) % 6]) for j in range(rows)]
    knit(hat, 30, rows, .062, ms)
    lathe([(1.44, 1.1), (1.38, 1.4), (1.2, 1.8), (.85, 2.3), (.35, 2.72), (0, 2.8)], yarn('#a63f4e'), n=40)
    def brim(u, v):
        a = -2 * math.pi * u; f = v * 2 * math.pi; R = 1.5 + .13 * math.cos(f); return (R * math.cos(a), R * math.sin(a), 1.08 + .15 * math.sin(f)), Vector((math.cos(a) * math.cos(f), math.sin(a) * math.cos(f), math.sin(f)))
    prim('torus', yarn('#e8d3b0'), (0, 0, 1.08), (1, 1, 1.1), major_radius=1.48, minor_radius=.13, major_segments=60)
    knit(brim, 36, 8, .045, yarn('#f6e7cf'))
    g = np.random.default_rng(3)                         # ぽんぽん
    ball(yarn('#f6e7cf'), (.32, 0, 2.98), .27)
    for k in range(520):
        d = Vector(g.normal(size=3)).normalized(); c = Vector((.32, 0, 2.98)); tube([c + d * .2, c + d * (.36 + .05 * g.random()) + Vector((0, 0, -.02))], .016, yarn('#fff3df'), res=1)
    # とびら・まど（手前は -y）
    dr = [(x, z) for x, z in [(-.3, 0), (.3, 0), (.3, .55)] + [(.3 * math.cos(a), .55 + .3 * math.sin(a)) for a in np.linspace(.2, 2.94, 12)] + [(-.3, .55)]]
    def slab(o, y0, y1, m, ox=0, oz=0, f=1):
        k = len(o); V = [(ox + x * f, y0, oz + z * f) for x, z in o] + [(ox + x * f, y1, oz + z * f) for x, z in o]
        return obj(mesh(V, [tuple(range(k)), tuple(range(2 * k - 1, k - 1, -1))] + [(i, i + k, (i + 1) % k + k, (i + 1) % k) for i in range(k)], m))
    slab(dr, -1.23, -1.0, br, -.38, 0, 1.18); slab(dr, -1.27, -1.0, wood('#3f6e58', '#6b9c7c', 'z'), -.38, .02)
    ball(mat('#e9bf62', None, .3, metal=1), (-.18, -1.29, .42), .035)
    w = [(.21 * math.cos(a), .21 * math.sin(a)) for a in np.linspace(0, 6.28, 28, endpoint=False)]
    slab(w, -1.19, -.8, br, .48, .62, 1.3); slab(w, -1.21, -.8, mat('#ffd98a', None, emit=1.4), .48, .62)
    tube([(.48, -1.22, .42), (.48, -1.22, .82)], .02, br); tube([(.28, -1.22, .62), (.68, -1.22, .62)], .02, br)
    e = add(bpy.data.objects.new('e', None))
    for o in list(sc.collection.objects):
        if o not in n0 and o != e: o.parent = e
    e.location = p; e.scale = (s,) * 3; return e

def ground(H, path, g1=('#6f9a4c', '#a3c566'), g2=('#c9a878', '#e6cda0'), x=(-14, 14), y=(-8, 30), n=(180, 230)):
    """H(x,y)=高さ、path(x,y)=道のこさ 0〜1"""
    X, Y = np.meshgrid(np.linspace(*x, n[0]), np.linspace(*y, n[1])); Z = H(X, Y); V = np.stack([X, Y, Z], -1).reshape(-1, 3); a = n[0]
    F = [(j * a + i, j * a + i + 1, (j + 1) * a + i + 1, (j + 1) * a + i) for j in range(n[1] - 1) for i in range(a - 1)]
    m = mat(*g1, .95, 1.1, .3, coord='World', bscale=9).copy(); d = mesh(V, F, m, True); at = d.attributes.new('path', 'FLOAT', 'POINT'); at.data.foreach_set('value', np.clip(path(X, Y), 0, 1).ravel().astype('f'))
    N = m.node_tree.nodes; L = m.node_tree.links; b = N['Principled BSDF']; q = N.new('ShaderNodeAttribute'); q.attribute_name = 'path'
    n2 = N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 4; ge = N.new('ShaderNodeNewGeometry'); L.new(ge.outputs['Position'], n2.inputs['Vector'])
    r = N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = lin(g2[0]); r.color_ramp.elements[1].color = lin(g2[1]); r.color_ramp.elements[0].position = .35; r.color_ramp.elements[1].position = .65; L.new(n2.outputs[0], r.inputs[0])
    x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; s = b.inputs['Base Color'].links[0].from_socket; L.new(q.outputs['Fac'], x.inputs[0]); L.new(s, x.inputs[6]); L.new(r.outputs[0], x.inputs[7]); L.new(x.outputs[2], b.inputs['Base Color'])
    return obj(d)
def backdrop(lo, hi, y=34, z=(1, 12)):
    """いちばん奥の空。下はもやの色、上は光の色"""
    m = bpy.data.materials.new('sky'); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; g = N.new('ShaderNodeNewGeometry'); p = N.new('ShaderNodeSeparateXYZ'); a = N.new('ShaderNodeMapRange')
    a.inputs['From Min'].default_value, a.inputs['From Max'].default_value = z; x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.inputs[6].default_value = lin(lo); x.inputs[7].default_value = lin(hi); e = N.new('ShaderNodeEmission')
    L.new(g.outputs['Position'], p.inputs[0]); L.new(p.outputs[2], a.inputs[0]); L.new(a.outputs[0], x.inputs[0]); L.new(x.outputs[2], e.inputs[0]); L.new(e.outputs[0], N['Material Output'].inputs[0])
    o = obj(mesh([(-60, y, -10), (60, y, -10), (60, y, 40), (-60, y, 40)], [(0, 1, 2, 3)], m)); o.visible_shadow = False; o.visible_diffuse = False; return o
def scatter(n, x, y, H, keep, seed=0):
    g = np.random.default_rng(seed); X = g.uniform(*x, n); Y = g.uniform(*y, n); k = g.random(n) < keep(X, Y); X, Y = X[k], Y[k]; return np.stack([X, Y, H(X, Y)], 1)
