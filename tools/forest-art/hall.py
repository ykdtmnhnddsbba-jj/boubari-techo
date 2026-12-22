# トロフィーを飾る部屋。 python3 hall.py meri|pocha|budou|star|sea|wa|sweet
# 絵は hall-名前.png、トロフィーを置く場所は hall-名前.json（よこ%, たて%, 1マスのはば%）に出る。書き出しは post.py hall
import sys, json
import lib, trophy
from trophy import *
from room import _bloom, _basket, _cushion, _books, _plant
from bpy_extras.object_utils import world_to_camera_view as proj
def ball(m, p, s=1, r=(0, 0, 0)):
    """同じ材質の玉は、形を使い回す（数が多くても速い）"""
    d = bpy.data.meshes.get('bl' + m.name)
    if not d:
        V = [(math.sin(t) * math.cos(a), math.sin(t) * math.sin(a), math.cos(t)) for t in np.linspace(.001, math.pi - .001, 19) for a in np.linspace(0, 2 * math.pi, 32, endpoint=False)]; d = mesh(V, [(i * 32 + j, (i + 1) * 32 + j, (i + 1) * 32 + (j + 1) % 32, i * 32 + (j + 1) % 32) for i in range(18) for j in range(32)], m, True, 'bl' + m.name)
    return obj(d, p, s, r)
for q in (lib, room, trophy, sys.modules['ui']): q.ball = ball
RW, RH = 1000, 1500; SP = []
def spot(x, y, z): SP.append((x, y, z))
def view(p=(0, -17, 10.2), t=(0, 0, 4.7), lens=30): camera(p, t, lens); lib.sc.camera.data.clip_end = 300
def out(name):
    bpy.context.view_layer.update(); r = lib.sc.render; r.resolution_x, r.resolution_y = RW, RH; r.resolution_percentage = 100; L = []
    for x, y, z in SP:
        a = proj(lib.sc, lib.sc.camera, Vector((x - .5, y, z))); b = proj(lib.sc, lib.sc.camera, Vector((x + .5, y, z))); L.append([round((a.x + b.x) * 50, 1), round((1 - a.y) * 100, 1), round((b.x - a.x) * 100, 2)])
    json.dump(L, open(f'{OUT}/hall-{name}.json', 'w')); print(name, L, flush=True); render(f'hall-{name}', RW, RH, False)
    if os.environ.get('ART_SCALE', '1') == '1': open(f'{OUT}/hall-{name}.done', 'w')
def group(f, p, s=1, r=(0, 0, 0)):
    """f が作る物を、まとめて動かす"""
    n = set(lib.sc.collection.objects); f(); e = bpy.data.objects.new('e', None)
    for o in [o for o in lib.sc.collection.objects if o not in n and o.parent is None]: o.parent = e
    add(e); e.location = p; e.scale = (s,) * 3; e.rotation_euler = r; return e
def circ(R, n=40): return [(R * math.cos(a), R * math.sin(a)) for a in np.linspace(0, 6.2832, n, endpoint=False)]
def spool(p, c, R=.95, h=1.5):
    """糸まきの台。上の面が置き場所"""
    w = wood('#b98350', '#e0b482'); x, y, z = p; lathe([(0, 0), (R, 0), (R, .16), (R * .72, .26), (R * .72, h - .26), (R, h - .16), (R, h), (0, h)], w, p, n=60)
    n = int((h - .5) / .13); [tube([(x + (R * .84 + .03 * (i % 2)) * math.cos(a), y + (R * .84 + .03 * (i % 2)) * math.sin(a), z + .3 + i * .13 + a * .02) for a in np.linspace(0, 6.2832, 50)], .08, yarn(c)) for i in range(n)]; spot(x, y - .1, z + h)
def pincushion(p, c='#cf4a55', R=1.15, h=1.1):
    """まち針の針山。まん中をあけて、まわりに針"""
    x, y, z = p; m = mat(c, None, .9, 20, .3, sheen=.4); w = yarn('#6f9a5a')
    for k in range(8):
        a = k * .7854 + .39; ball(m, (x + R * .5 * math.cos(a), y + R * .5 * math.sin(a), z + h * .5), (R * .52, R * .52, h * .52), (0, 0, a)); tube([(x + R * 1.03 * math.sin(t) * math.cos(a + .39), y + R * 1.03 * math.sin(t) * math.sin(a + .39), z + h * .5 + h * .52 * math.cos(t)) for t in np.linspace(.15, 2.9, 16)], .045, w)
    prim('cylinder', wood('#b98350', '#e0b482'), (x, y, z + h + .02), (.72, .72, .1), bevel=.03, radius=1, depth=1)
    for a, c2 in ((-2.75, '#eec05c'), (-2.35, '#4f9a98'), (-.35, '#fff1da'), (-.7, '#eec05c')): q = Vector((x + R * .82 * math.cos(a), y + R * .82 * math.sin(a), z + h * .72)); d = Vector((math.cos(a) * .5, math.sin(a) * .3, .75)); tube([q, q + d], .025, mat('#d9dde2', None, .25, metal=1)); ball(mat(c2, None, .3), q + d, .11)
    spot(x, y - .05, z + h + .07)
def lamp_on(p, s=1, e=60, hang=0, glow=2.2, c='#ffb45e'): lantern(p, s, glow, hang); lamp((p[0], p[1] - .5 * s, p[2] + .2 * s), e, c, .3)
def leaves(n, area, cols, seed=1, s=.22, z=.03):
    """落ち葉"""
    rnd = random.Random(seed); D = []
    for c in cols:
        P = [(math.cos(a) * q, math.sin(a) * q, .03 * math.cos(a * 3)) for k in range(5) for a, q in ((.9 * (k - 2) / 1.2 - .22 + 1.57, .42), (.9 * (k - 2) / 1.2 + 1.57, 1 - .12 * abs(k - 2)), (.9 * (k - 2) / 1.2 + .22 + 1.57, .42))] + [(0, -.25, 0)]; D.append(mesh(P, [tuple(range(len(P)))], mat(*c, .7, 3, trans=.2)))
    for i in range(n): x, y = rnd.uniform(*area[0]), rnd.uniform(*area[1]); obj(D[i % len(D)], (x, y, z + rnd.random() * .05), s * rnd.uniform(.7, 1.3), (rnd.uniform(-.3, .3), rnd.uniform(-.3, .3), rnd.uniform(0, 6.3)))
def sky(lo, hi, y=9, z=(0, 14), e=1):
    o = backdrop(lo, hi, y, z)
    for n in o.data.materials[0].node_tree.nodes:
        if n.type == 'EMISSION': n.inputs[1].default_value = e
    return o
# ---- メリ: 大きな木のうろの、秋のアトリエ ----
def h_meri():
    reset(4, '#ffe0b8', .62); sun((.35, -.9, -.5), 1.6, '#ffb870', 6); sun((-.25, .8, -.7), .9, '#ffe2bd', 25)
    bark = mat('#6e4a31', '#b5855a', .9, 1.3, .8, stretch=(3, 3, .5)); R = 5.6; V = []; F = []; na, nz = 120, 60; g = lambda a, z: .16 * math.sin(a * 17 + .6 * math.sin(z * .5)) + .1 * math.sin(a * 41 + z * .35) + .07 * math.sin(z * 1.4 + a * 5)
    wx, wz, wr = 0, 8.9, 2.05
    for j in range(nz + 1):
        z = j / nz * 14.5; k = 1 if z < 8 else math.cos((z - 8) / 6.9 * 1.45) ** .55
        for i in range(na + 1): a = -.35 + i / na * 3.84; r = (R + g(a, z)) * k; V.append((r * math.cos(a), -5.2 + r * math.sin(a) * .95, z))
    for j in range(nz):
        for i in range(na):
            q = [j * (na + 1) + i, j * (na + 1) + i + 1, (j + 1) * (na + 1) + i + 1, (j + 1) * (na + 1) + i]; c = np.mean([V[t] for t in q], 0)
            if not (c[1] > -3 and math.hypot(c[0] - wx, c[2] - wz) < wr + .1): F.append(q)
    o = obj(mesh(V, F, bark, True)); o.modifiers.new('s', 'SOLIDIFY').thickness = .3
    # まるい窓と、外の秋の森
    fr = wood('#8a5d3c', '#c0915f'); yb = -.15; tube([(wx + wr * 1.06 * math.cos(a), yb - .1, wz + wr * 1.06 * math.sin(a)) for a in np.linspace(0, 6.2832, 70, endpoint=False)], .3, fr, True); tube([(wx, yb, wz - wr), (wx, yb, wz + wr)], .08, fr); tube([(wx - wr, yb, wz), (wx + wr, yb, wz)], .08, fr)
    box(fr, (wx, yb - .35, wz - wr - .2), (4.2, .8, .22)); sky('#ffd9a0', '#fff0cf', 14, (4, 15), 1.15)
    lf = [leafclump(mat(a, b, .7, 2, trans=.4, emit=.18), seed=i) for i, (a, b) in enumerate((('#d9702c', '#f2a545'), ('#c9502e', '#e98a45'), ('#e2a43c', '#f7cf6b')))]
    for i, (x, y, s) in enumerate(((-3.4, 8, 2.3), (3.5, 9, 2.6), (-1.6, 11, 1.9), (1.7, 11.5, 1.7), (-2.6, 5, 1.2), (2.7, 5, 1.3))): tube([(x, y, 2), (x, y, 8)], .16 * s / 2, wood('#6b4a33', '#8a6242')); [obj(lf[(i + k) % 3], (x + .8 * s * math.cos(k * 1.3), y, 8.2 + .55 * s * math.sin(k * 2.1) - (1 if s < 1.5 else 0)), s * .62, (k, i, k * 2)) for k in range(6)]
    # 床
    ws = [wood(a, b, 'y') for a, b in (('#a87449', '#c9976a'), ('#9c6a41', '#bd8a5d'), ('#b27f53', '#d2a276'))]
    for k in range(-7, 8): box(ws[k * 2 % 3], (k * .86, -7, -.1), (.84, 16, .2), bevel=.03)
    rug0((0, -5.6, .04), 3.1, ['#b8505f', '#f6e7cf', '#d98a4a', '#f6e7cf', '#5f7f5a'])
    # 根っこのはりと、ランプ
    for x, z, s in ((-1, 12.6, 1), (1, 12.9, -1)): tube([(x * 5.2 * (1 - t), -4 - .6 * math.sin(t * 6), 10.6 + 2.4 * math.sin(t * 1.5)) for t in np.linspace(0, 1, 14)], .22, bark, radii=np.linspace(1.6, .5, 14))
    lamp_on((-3.3, -4.2, 9.3), 1.15, 95, 2.5); lamp_on((3.3, -4.2, 9.6), 1.0, 85, 2.3)
    # ボタンと、メジャーのかざり
    P = [Vector((x, -2.0 - .09 * x * x, 12.35 - .95 * math.cos(x / 4.2 * 1.57))) for x in np.linspace(-3.9, 3.9, 60)]; tube(P, .035, yarn('#f2e4c6'))
    for i, c in enumerate(('#cf5a6e', '#eec05c', '#4f9a98', '#fff1da', '#d98a4a', '#8fb573', '#cf5a6e', '#eec05c', '#4f9a98')): q = P[5 + i * 6]; n = set(lib.sc.collection.objects); button(q.x, q.y - .08, q.z - .33, .32, c)
    # 半わりの丸太のたな
    for x, z, a in ((-3.35, 5.75, .55), (3.35, 5.75, -.55)): logshelf(x, -1.75, z, 2.5, a)
    # 棒針を2本、かべに
    for s in (-1, 1): needle2((s * 1.75, -.55, 6.15), (-s * 1.45, -.45, 4.0), ('#cf5a6e', '#4f9a98')[s > 0], r=.09)
    yarnball((0, -.75, 4.95), .62, '#d98a4a', tail=False, seed=8)
    # かせ（まいた毛糸）を、かべのくぎに
    for x, y, z, c in ((-4.05, -2.75, 8.4, '#4f9a98'), (4.05, -2.75, 8.4, '#b8505f'), (-2.7, -1.15, 8.0, '#eec05c'), (2.7, -1.15, 8.0, '#8fb573')): skein((x, y, z), c)
    # 台
    spool((-3.35, -4.4, 0), '#4f8a80', 1.05, 2.0); spool((3.35, -4.4, 0), '#d98a4a', 1.05, 2.0); pincushion((0, -2.3, 0), '#cf4a55', 1.35, 1.5)
    spool((2.35, -7.6, 0), '#b8505f', .85, .95)
    # まわりの小物
    group(_basket, (-1.95, -.95, 0), .8); group(_books, (2.05, -1.2, 0), .95, (0, 0, .3)); mushroom((-4.45, -6.6, 0), .95, seed=2); mushroom((-3.9, -7.0, 0), .6, '#d98a4a', '#efb070', seed=5)
    for x, y, s in ((-2.9, -7.9, .3), (-2.4, -8.3, .24), (1.2, -8.8, .22), (3.6, -6.6, .24)): acorn((x, y, s), s)
    leaves(90, ((-4.6, 4.6), (-9.5, -1.4)), (('#c9502e', '#e98a45'), ('#e2a43c', '#f7cf6b'), ('#a8462e', '#d9702c')), 3, .34, .06)
    lamp((0, -8, 8), 520, '#ffdcae', 2.5); view(); out('meri')
def skein(p, c, s=1):
    x, y, z = p; ball(wood('#8a5d3c', '#b98458'), (x, y - .1, z + .02), .13 * s); m = yarn(c)
    for i in range(9): q = (i - 4) * .055 * s; tube([(x + q + (.2 + .03 * (i % 3)) * s * math.sin(t), y - .16 - .05 * (i % 2) * s, z - .85 * s + .88 * s * math.cos(t)) for t in np.linspace(0, 6.2832, 30, endpoint=False)], .055 * s, m, True, res=2)
    tube([(x + .36 * s * math.cos(t), y - .2 + .16 * s * math.sin(t) - .05, z - 1.15 * s) for t in np.linspace(0, 6.2832, 20, endpoint=False)], .07 * s, yarn('#fff1da'), True)
def rug0(p, R, cols, r=.12, sq=1):
    x, y, z = p
    for i, q in enumerate(np.arange(.12, R, r * 1.55)):
        n = max(8, int(q * 18)); tube([(x + q * math.cos(a) * (1 + .02 * math.sin(a * n)), y + q * math.sin(a) * sq, z + .03 * math.cos(a * n)) for a in np.linspace(0, 6.2832, n * 6, endpoint=False)], r, yarn(cols[i // 2 % len(cols)]), True, res=2)
def button(x, y, z, R, c):
    m = mat(c, None, .35); lathe([(0, -.05), (R, -.05), (R * 1.03, .03), (R * .92, .09), (R * .78, .05), (0, .05)], m, (x, y, z), r=(math.pi / 2, 0, 0), n=36); [ball(mat('#5a3a26'), (x + dx * R, y - .06, z + dz * R), R * .13) for dx in (-.24, .24) for dz in (-.24, .24)]
def logshelf(x, y, z, w, a=0):
    n = 20; o = [(.62 * math.cos(t), -.55 * math.sin(t)) for t in np.linspace(0, math.pi, n)]; V = [(sx * w / 2, p, q) for sx in (-1, 1) for p, q in o]; F = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)]
    e = obj(mesh(V, F, mat('#7a5033', '#a87a52', .85, 2, .6, stretch=(.6, 6, 6))), (x, y, z), 1, (0, 0, a)); b = e.modifiers.new('b', 'BEVEL'); b.width = .05; b.segments = 3
    q = box(wood('#c99a68', '#edcb9c'), (x, y, z + .02), (w - .1, 1.12, .08), (0, 0, a), .02); spot(x, y - .1, z + .06)
def acorn(p, s): x, y, z = p; ball(mat('#b9783c', '#d99a55', .4), p, (s * .8, s * .8, s)); rs([(s * .92, s * .1), (s * .75, s * .6), (s * .1, s * .95)], ['#7a5033', '#8f6340'], s * .16, p); tube([(x, y, z + s * .9), (x + s * .1, y, z + s * 1.4)], s * .1, wood())
# ---- ぽちゃまる: 昼の光の、ガラスの温室 ----
def broc(p, s=1, seed=0, stem='#b5d78a'):
    """ブロッコリーの木。ぽちゃまるの頭と同じ、まるいふさ"""
    x, y, z = p; rnd = random.Random(seed); m = [mat(a, b, .9, 7, .9, bscale=14) for a, b in (('#3f8a3a', '#86c25a'), ('#4b9643', '#97cd66'), ('#37803a', '#74b552'))]; st = mat(stem, '#cfe8a6', .7, 3, .15)
    tube([(x, y, z), (x + .04 * s, y, z + .7 * s), (x, y, z + 1.5 * s)], .27 * s, st, radii=[1.15, .9, 1.2]); [tube([(x, y, z + .95 * s), (x + .6 * s * math.cos(a), y + .5 * s * math.sin(a), z + 1.5 * s)], .14 * s, st) for a in (-.3, -1.6, -2.8)]
    ball(m[2], (x, y, z + 1.85 * s), (.92 * s, .85 * s, .68 * s))
    for i in range(30):
        t = math.acos(1 - 1.35 * (i + .5) / 30); a = i * 2.4; q = Vector((x + .85 * s * math.sin(t) * math.cos(a), y + .8 * s * math.sin(t) * math.sin(a), z + 1.78 * s + .72 * s * math.cos(t))); r = .3 * s * rnd.uniform(.85, 1.15); ball(m[i % 3], q, r)
        for k in range(9): b = Vector((rnd.gauss(0, 1), rnd.gauss(-.5, 1), rnd.gauss(.5, 1))).normalized(); ball(m[(i + k) % 3], q + b * r * .82, r * .33)
def pot(p, R=.95, h=1.5, c='#d98a5a', up=True, sp=True):
    """素焼きのはち。ふせて、台にする"""
    m = mat(c, '#e8a377', .85, 3, .15); x, y, z = p; pr = [(0, 0), (R, 0), (R, h * .2), (R * .93, h * .23), (R * .74, h - .05), (R * .7, h), (0, h)] if up else [(0, 0), (R * .7, 0), (R * .92, h * .76), (R, h * .78), (R, h), (R * .88, h), (R * .86, h * .85), (0, h * .85)]
    lathe(pr, m, p, n=60)
    if sp: prim('cylinder', wood('#c99a68', '#edcb9c'), (x, y, z + h + .04), (R * 1.0, R * 1.0, .1), bevel=.03, radius=1, depth=1); spot(x, y - .1, z + h + .09)
def cosy(p, R, h, cs):
    """編んだはちカバー"""
    n = max(5, int(h / .13)); knit(lambda u, v: ((p[0] + R * math.cos(-u * 6.2832), p[1] + R * math.sin(-u * 6.2832), p[2] + h * v), Vector((math.cos(-u * 6.2832), math.sin(-u * 6.2832), 0))), int(R * 26), n, .072, [yarn(cs[j // 2 % len(cs)]) for j in range(n)]); lathe([(R * .95, 0), (R * .95, h)], yarn(cs[0]), p)
def ivy(P, n, s=.2, seed=0, cols=(('#4f9a4a', '#8fc96a'), ('#5fa858', '#a5d67c'))):
    rnd = random.Random(seed); D = [mesh([(0, 0, 0), (.5, .1, .35), (.35, .25, .8), (0, .1, 1.15), (-.35, .25, .8), (-.5, .1, .35)], [(0, 1, 2, 3, 4, 5)], mat(*c, .6, 2, trans=.35)) for c in cols]
    tube(P, .03, mat('#6f9a4a'))
    for i in range(n): p = Vector(P[rnd.randrange(len(P))]); obj(D[i % len(D)], p + Vector((rnd.gauss(0, .07), rnd.gauss(-.06, .06), rnd.gauss(0, .05))), s * rnd.uniform(.7, 1.3), (rnd.uniform(.7, 2.2), rnd.uniform(0, 6), rnd.uniform(-1, 1)))
def h_pocha():
    reset(5, '#dcefff', 1.0); sun((.42, .75, -.95), 3.4, '#fff0cf', 3); fr = mat('#f7faf4', '#ffffff', .45); X = 5.0; H = 9.6
    sky('#eaf7ff', '#8fc8ee', 30, (2, 24), 1.05)
    lf = [leafclump(mat(a, b, .7, 2, trans=.4), seed=i) for i, (a, b) in enumerate((('#5f9f4c', '#a5cf6c'), ('#78b057', '#bfe084'), ('#4f8f58', '#8cc47c')))]; rnd = random.Random(3)
    for i in range(16): x = -11 + i * 1.5; [obj(lf[(i + k) % 3], (x + rnd.uniform(-.7, .7), 11 + rnd.uniform(-1, 3), .6 + k * 1.05), rnd.uniform(1.1, 1.7), (i, k, i * k)) for k in range(3 + i % 3)]
    cl = mat('#ffffff', None, 1, emit=.5); [ball(cl, (x + dx * s, 27, z + dz * s), r * s) for x, z, s in ((-5, 16.5, 1.5), (5.5, 19, 1.2)) for dx, dz, r in ((-1.1, 0, .7), (0, .3, 1), (1.1, 0, .75), (.4, -.1, .8))]
    box(mat('#8fbf62', '#a9d27a', .9), (0, 18, -.3), (60, 34, .3))
    # 骨ぐみ（うしろ・左右・屋根）
    T = lambda a, b, r=.07: tube([a, b], r, fr); xs = np.linspace(-X, X, 7); zr = lambda x: H + 3.6 * (1 - abs(x) / X)
    for x in xs: T((x, 0, 1.5), (x, 0, zr(x)), .08); T((x, 0, zr(x)), (x, -14, zr(x)), .07)
    for z in (1.5, 4.2, 6.9, H): T((-X, 0, z), (X, 0, z), .08 if z < H else .13); [T((s * X, 0, z), (s * X, -14, z), .08) for s in (-1, 1)]
    for y in np.linspace(0, -13, 7): [y < 0 and T((s * X, y, 1.5), (s * X, y, H), .08) for s in (-1, 1)]; tube([(-X, y, H), (0, y, H + 3.6), (X, y, H)], .11, fr)
    ring((0, .0, H + 1.55), .95, .07, fr); 
    # こしかべ（白いれんが）と、タイルの床
    bk = [mat(c, d, .9, 3, .2) for c, d in (('#f3ebdd', '#fbf6ea'), ('#ece1cf', '#f6eede'), ('#f8f1e4', '#fffaf0'))]
    for j in range(4):
        for i in range(11 + j % 2): box(bk[(i * 2 + j) % 3], (-5.0 + i * .96 - j % 2 * .48 + .1, .05, .2 + j * .37), (.92, .3, .34), bevel=.03)
    [box(bk[(k + j) % 3], (s * (X + .05), -.5 - k * .96 - j % 2 * .48, .2 + j * .37), (.3, .92, .34), bevel=.03) for s in (-1, 1) for j in range(4) for k in range(14)]
    w = wood('#c99a68', '#edcb9c'); box(w, (0, -.15, 1.55), (10.2, .75, .12)); a = mat('#f6eedd', '#fffaf0', .5, 3); b = mat('#a9cf9a', '#c1dfb0', .5, 3)
    for j in range(17):
        for i in range(-7, 8): box(a if (i + j) % 2 else b, (i * .9, -.4 - j * .9, -.1), (.87, .87, .2), bevel=.03)
    # うえこみと、ブロッコリーの木
    for x in (-3.9, 3.9): box(wood('#a87449', '#cf9d6e'), (x, -1.5, .5), (2.1, 1.5, 1.0), bevel=.06); box(mat('#6b4a33', '#84603f', .95, 6, .8, bscale=12), (x, -1.5, .98), (1.9, 1.3, .12)); broc((x, -1.5, 1.0), 1.45, int(x + 5))
    for i, x in enumerate((-2.1, -1.35, 1.35, 2.1)): pot((x, -.25, 1.6), .33, .55, ['#d98a5a', '#5f9fa8', '#eec05c', '#e58f94'][i], False, False); broc((x, -.25, 2.05), .42, i + 10) if i % 3 else [_bloom((x + dx, -.35, 2.75 + dz), c, .22) for dx, dz, c in ((-.18, 0, '#f2a6b0'), (.2, .1, '#fff3df'), (0, .35, '#eec05c'))]
    # つるした台（まん中と左右）
    for x, y, z, c in ((-2.6, -1.2, 6.1, '#5f9fa8'), (2.6, -1.2, 6.1, '#e58f94'), (0, -.9, 4.7, '#eec05c')): 
        prim('cylinder', w, (x, y, z), (1.05, 1.05, .14), bevel=.04, radius=1, depth=1); ring((x, y, z), 1.06, .07, yarn(c), 'z'); spot(x, y - .1, z + .08); [tube([(x + 1.0 * math.cos(q), y + 1.0 * math.sin(q), z), (x, y, z + 5.2)], .03, yarn('#f2e4c6')) for q in (.5, 2.64, -1.57 + .0)][:0]
        [tube([(x + sx * 1.0, y + .2, z), (x + sx * .72, y + .2, z + 5.6)], .035, yarn('#f2e4c6')) for sx in (-1, 1)]
    # 屋根からたれる、つる
    for i, (x, y, L) in enumerate(((-4.6, -1.5, 3.4), (-3.4, -.6, 2.2), (4.6, -1.5, 3.1), (3.5, -.6, 2.4), (-1.2, -.5, 1.6), (1.3, -.5, 1.7))): z0 = zr(x); ivy([(x + .12 * math.sin(t * 7 + i), y - .1, z0 - L * t) for t in np.linspace(0, 1, 26)], 46, .26, i)
    ivy([(x, -.35 - .1 * math.sin(x * 4), H + .15 * math.sin(x * 3)) for x in np.linspace(-5, 5, 60)], 130, .25, 9)
    # 床の台
    pot((-3.2, -4.6, 0), 1.1, 1.9); cosy((-3.2, -4.6, 0), 1.14, .42, ['#5f9fa8', '#fff1da']); pot((3.2, -4.6, 0), 1.1, 1.9); cosy((3.2, -4.6, 0), 1.14, .42, ['#d9727f', '#fff1da'])
    cr = wood('#b98458', '#dcae78'); [box(cr, (0, -3.0 - s, .28 + k * .42), (2.3, .1, .34), bevel=.03) for k in range(3) for s in (-.75, .75)]; box(cr, (0, -3.0, 1.32), (2.5, 1.75, .12), bevel=.03); [box(cr, (sx * 1.1, -3.0 - s, .65), (.14, .14, 1.3), bevel=.02) for sx in (-1, 1) for s in (-.75, .75)]; box(cr, (0, -3, .6), (2.1, 1.3, 1.1)); spot(0, -3.1, 1.39)
    # じょうろ
    def can():
        m = mat('#7fb0a8', '#9cc6bd', .35); lathe([(0, 0), (.6, 0), (.55, 1.0), (.5, 1.05), (0, .98)], m); tube([(.5, 0, .25), (1.0, 0, .7), (1.25, 0, 1.15)], .1, m); lathe([(0, 0), (.1, 0), (.26, .2), (0, .25)], m, (1.22, 0, 1.08), 1, r=(0, .5, 0)); tube([(-.5 - .42 * math.sin(t), 0, .55 + .42 * math.cos(t)) for t in np.linspace(0, 3.14, 14)], .055, m); tube([(.35 * math.cos(t), 0, 1.0 + .5 * math.sin(t)) for t in np.linspace(0, 3.14, 14)], .05, m)
    group(can, (2.4, -8.0, 0), .8, (0, 0, -.5)); group(_basket, (-2.9, -8.2, 0), .62)
    rug0((0, -6.4, .03), 2.0, ['#fff1da', '#8fb573', '#fff1da', '#eec05c']); [_bloom((x, y, .12), c, .13) for x, y, c in ((-1.9, -4.0, '#fff3df'), (1.8, -4.3, '#f2a6b0'), (4.1, -6.6, '#eec05c'), (-4.0, -6.9, '#f2a6b0'))]
    view(); out('pocha')
# ---- ぶどうくん: 夕ぐれの、ぶどうだなと、ふわふわのゆか ----
def bunch(p, s=1, seed=0, cols=(('#6b4a9c', '#9a7cc8'), ('#7d5bb0', '#b094d8'), ('#583a86', '#8566b4'))):
    x, y, z = p; rnd = random.Random(seed); D = [mat(a, b, .45, 3, .05, sheen=.3) for a, b in cols]
    for k in range(7):
        R = .46 * (1 - k / 7.4) ** .7; n = max(1, round(R * 17))
        for i in range(n): a = i / n * 6.2832 + k * .5 + seed; ball(D[rnd.randrange(3)], (x + s * R * math.cos(a), y + s * R * math.sin(a), z - s * (.16 + k * .2)), s * .165 * rnd.uniform(.92, 1.08))
    tube([(x, y, z + .3 * s), (x, y, z - s * 1.1)], .04 * s, wood()); 
def gleaf(m):
    P = []; [P.append((q * math.sin(a), q * math.cos(a) * .95 + .35, .1 * math.cos(3 * a))) for a, q in ((t, .62 + .3 * abs(math.cos(2.5 * t)) ** 1.5 + .05 * math.cos(17 * t)) for t in np.linspace(-2.75, 2.75, 60))]; P.append((0, .12, 0)); c = [(0, .4, .06)] + P; return mesh(c, [(0, i, i % (len(c) - 1) + 1) for i in range(1, len(c))], m, True)
def vine(P, n, s=.42, seed=0):
    rnd = random.Random(seed); D = [gleaf(mat(a, b, .65, 2.5, .2, trans=.35)) for a, b in (('#5c9a58', '#98c878'), ('#6fa862', '#b2d68a'), ('#4b8658', '#82b880'))]; tube(P, .09, wood('#6b4a3a', '#8f6a55'))
    for i in range(n): p = Vector(P[rnd.randrange(len(P))]); obj(D[i % 3], p + Vector((rnd.gauss(0, .22), rnd.gauss(-.1, .25), rnd.gauss(.02, .16))), s * rnd.uniform(.7, 1.25), (rnd.uniform(.5, 2.0), rnd.uniform(-.6, .6), rnd.uniform(0, 6.3)))
def fluff(p, R, h, m, n=5200, L=.16, seed=0):
    """もこもこの丸いいす"""
    x, y, z = p; lathe([(0, 0), (R * .86, 0), (R, h * .28), (R, h * .7), (R * .84, h * .95), (0, h)], m[0], p, n=50); g = np.random.default_rng(seed); a = g.uniform(0, 6.2832, n); t = g.uniform(0, 1, n); side = g.random(n) < .55
    r = np.where(side, R * (1 - .16 * (2 * t - 1) ** 4), R * .9 * np.sqrt(t)); zz = np.where(side, h * t, h * (.97)); N = np.where(side[:, None], np.stack([np.cos(a), np.sin(a), .25 + 0 * a], 1), np.stack([.2 * np.cos(a), .2 * np.sin(a), 1 + 0 * a], 1)); q = np.stack([x + r * np.cos(a), y + r * np.sin(a), z + zz], 1); fur(q, N, L, m[1], seed)
def fur(p, N, L, m, seed=0, w=.022):
    g = np.random.default_rng(seed); n = len(p); d = N + g.normal(0, .45, (n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; s = np.cross(d, g.normal(size=(n, 3))); s /= np.linalg.norm(s, axis=1)[:, None]; l = L * g.uniform(.6, 1.3, (n, 1)); V = np.stack([p - s * w, p + s * w, p + d * l * .6 + s * w * .8, p + d * l * .6 - s * w * .8, p + d * l + g.normal(0, .03, (n, 3))], 1).reshape(-1, 3); i = np.arange(n) * 5
    return obj(mesh(V, [*np.stack([i, i + 1, i + 2, i + 3], 1), *np.stack([i + 3, i + 2, i + 4], 1)], m))
def h_budou():
    reset(6, '#e4daf3', .85); sun((-.35, .85, -.6), 1.9, '#ffd6dc', 6); sun((.5, -.6, -.7), .9, '#e0d6ff', 10); sky('#ffc3b8', '#6f62b8', 40, (0, 27), 1.0)
    e = mat('#fff6d8', None, emit=1.5); ball(e, (-5.2, 36, 20.6), 1.35); rnd = random.Random(2); [ball(e, (rnd.uniform(-20, 20), 38, rnd.uniform(13, 33)), rnd.uniform(.05, .13)) for _ in range(70)]
    cl = mat('#f7b9c9', '#ffd9d3', 1, .3, emit=.35); [ball(cl, (x + dx * s, 34, z + dz * s), (r * s * 1.5, r * s, r * s * .7)) for x, z, s in ((-9, 13, 2), (8, 11.5, 1.7), (-1, 9.5, 1.5)) for dx, dz, r in ((-1.4, 0, .7), (0, .2, 1), (1.4, 0, .7), (.5, .1, .8))]
    for i, (y, z, c, d) in enumerate(((30, 5.6, '#a58ccc', '#b9a0da'), (22, 3.4, '#8a76b8', '#a08cca'), (15, 1.7, '#7c8f9c', '#93a8a6'))): obj(mesh([(x, y, z + 1.2 * math.sin(x * .25 + i * 2) + .5 * math.sin(x * .6 + i)) for x in np.linspace(-26, 26, 60)] + [(x, y, -9) for x in np.linspace(-26, 26, 60)], [(k, k + 1, k + 61, k + 60) for k in range(59)], mat(c, d, 1, .3, emit=.2)))
    # 遠くのぶどう畑
    lf = [leafclump(mat(a, b, .8, 2, trans=.3), seed=i) for i, (a, b) in enumerate((('#7fae7f', '#b5d6a2'), ('#8aae9c', '#bcd9b8')))]; [obj(lf[(i + j) % 2], (-11 + i * 1.3, 6 + j * 3, 1.0 - .1 * j), .75, (i, j, i)) for j in range(3) for i in range(18)]
    # ふわふわの床
    base = mat('#cfc1e6', '#dccff0', .95, 2); fm = mat('#d5c8ea', '#ece4f7', .95, 1.2, trans=.2); box(base, (0, -6, -.15), (14, 15, .3)); g = np.random.default_rng(1); n = 90000; P = np.stack([g.uniform(-5.5, 5.5, n), g.uniform(-12.2, 1.0, n), 0 * g.random(n)], 1); fur(P, np.tile([0, 0, 1.0], (n, 1)), .2, fm, 2, .018)
    # 白い柱と、ぶどうだな
    ww = wood('#e9dcef', '#fbf4fb', 'z'); wx = wood('#e4d6ec', '#f8f0fa'); wy = wood('#e4d6ec', '#f8f0fa', 'y')
    for x, y in ((-4.7, .3), (4.7, .3), (-4.9, -5.2), (4.9, -5.2)): box(ww, (x, y, 5.6), (.5, .5, 11.4), bevel=.07); box(ww, (x, y, .3), (.85, .85, .6), bevel=.08)
    box(wx, (0, .3, 11.1), (12, .4, .5)); box(wx, (0, -5.2, 11.1), (12, .4, .5)); [box(wy, (x, -3, 11.5), (.26, 9, .36)) for x in np.linspace(-4.8, 4.8, 7)]
    for i in range(3): vine([(x, .1 - i * 1.6, 11.1 + .25 * math.sin(x * 1.3 + i) - .1 * i) for x in np.linspace(-5.6, 5.6, 60)], 120, .5, i)
    for s in (-1, 1): vine([(s * (4.75 + .3 * math.sin(z * 1.6)), -.05 - .3 * math.cos(z * 1.6), z) for z in np.linspace(.4, 11, 60)], 46, .4, 5 + s)
    for i, (x, y, z, s) in enumerate(((-3.6, -1.2, 10.6, 1.15), (-2.2, -.6, 10.7, .95), (-1.0, -1.8, 10.8, 1.1), (.9, -.8, 10.8, 1.0), (2.2, -1.7, 10.7, 1.15), (3.6, -.9, 10.6, 1.0), (-4.3, -2.8, 10.3, .95), (4.3, -2.9, 10.3, .95))): bunch((x, y, z), s, i, (('#6b4a9c', '#9a7cc8'), ('#7d5bb0', '#b094d8'), ('#583a86', '#8566b4')) if i % 3 != 1 else (('#8fae52', '#c3d784'), ('#a2c063', '#d4e59a'), ('#7f9f48', '#b2ca74')))
    # 電球のかざり
    for k, (y, z) in enumerate(((-.5, 9.0), (-3.6, 9.3))):
        Q = [(x, y, z + .75 * (x / 4.8) ** 2 * 1.3) for x in np.linspace(-4.8, 4.8, 50)]; tube(Q, .025, mat('#5a4668')); [ball(mat('#ffe6a8', None, emit=3), Vector(Q[i]) - Vector((0, 0, .15)), .12) for i in range(3, 50, 6)]
    lamp((-2, -2.5, 8.8), 90, '#ffd08a', .6); lamp((2, -2.5, 8.8), 90, '#ffd08a', .6)
    # ひくい、かべとたな
    st = [mat(c, d, .9, 3, .25) for c, d in (('#d9cbe6', '#e9def2'), ('#cdbde0', '#e0d2ee'), ('#e4d8ee', '#f3ebf7'))]; [box(st[(i * 2 + j) % 3], (-4.75 + i * .95 + j % 2 * .47, .35, .3 + j * .5), (.96, .6, .46), bevel=.1) for j in range(5) for i in range(11 - j % 2)]; box(wx, (0, .15, 2.72), (10.4, 1.35, .2), bevel=.05); [spot(x, -.05, 2.83) for x in (-2.9, 0, 2.9)]
    # ぶらんこのたな
    for x in (-2.6, 2.6): box(wx, (x, -1.3, 6.2), (2.2, 1.1, .14), bevel=.04); [cord([(x + q * .95, -1.3, 6.2 + t * 5) for t in np.linspace(0, 1, 60)], .06, ['#b9a3dd', '#fff1da'], 1.6) for q in (-1, 1)]; spot(x, -1.4, 6.28)
    # もこもこのいすの台
    fl = [(mat(a, b, .95, 2), mat(c, d, .95, 2, trans=.2)) for a, b, c, d in (('#b7a3da', '#c9b8e6', '#c6b4e4', '#e2d6f5'), ('#f0c4d4', '#f7d6e0', '#f5cfdc', '#fdeaf0'), ('#f3ead6', '#fbf5e6', '#f9f1de', '#fffaf0'))]
    for x, y, k in ((-3.1, -4.6, 0), (3.1, -4.6, 1)): fluff((x, y, 0), 1.15, 1.35, fl[k], seed=k); prim('cylinder', wx, (x, y, 1.42), (.85, .85, .1), bevel=.03, radius=1, depth=1); spot(x, y - .1, 1.48)
    fluff((3.0, -8.2, 0), .75, .55, fl[2], 3500, seed=4); fluff((-3.1, -8.3, 0), .62, .5, fl[0], 3000, seed=5)
    def crate():
        w = wood('#a5835f', '#c9a67c'); [box(w, (0, s * .5, .16 + k * .28), (1.6, .07, .23), bevel=.02) for s in (-1, 1) for k in range(2)]; [box(w, (s * .8, 0, .16 + k * .28), (.07, 1, .23), bevel=.02) for s in (-1, 1) for k in range(2)]; r = random.Random(3); C = [mat('#6b4a9c', '#9a7cc8', .45, 3), mat('#7d5bb0', '#b094d8', .45, 3), mat('#8fae52', '#c3d784', .45, 3)]; [ball(C[(i // 14) % 3], (r.uniform(-.65, .65), r.uniform(-.38, .38), .5 + r.random() * .2), .16) for i in range(42)]
    group(crate, (0, -2.0, 0), 1.0, (0, 0, .12)); lamp_on((-1.9, -1.5, 0), 1.0, 40, 0, 2); lamp((0, -9, 9), 330, '#ffe2ee', 3); view(); out('budou')
HALL = {'meri': h_meri, 'pocha': h_pocha, 'budou': h_budou}
if __name__ == '__main__':
    for k in sys.argv[1:]: SP.clear(); HALL[k]()
