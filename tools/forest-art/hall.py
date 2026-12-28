# トロフィーを飾る部屋。 python3 hall.py meri|pocha|budou|kuma|sea|wa|sweet|ice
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
# ---- 海のそこ ----
def coral(p, s, c, seed=0, n=5):
    """枝の形のサンゴ"""
    m = yarn(*c); rnd = random.Random(seed)
    def br(a, d, L, r, k):
        P = [a + d * L * t + Vector((math.sin(t * 5 + k) * .06, 0, 0)) * s for t in np.linspace(0, 1, 7)]; tube(P, r, m, radii=list(np.linspace(1, .72, 7))); ball(m, P[-1], r * .8)
        if k: [br(P[4 + (q > 0)], (d + Vector((q * rnd.uniform(.5, .9), rnd.uniform(-.35, .35), rnd.uniform(0, .3)))).normalized(), L * rnd.uniform(.6, .8), r * .72, k - 1) for q in (-1, 1)]
    for i in range(n): a = (i - (n - 1) / 2) * .42; br(Vector(p), Vector((math.sin(a), rnd.uniform(-.2, .2), math.cos(a))), s * rnd.uniform(.7, 1.05), s * .13, 2)
def kelp(p, H, c, seed=0):
    """ゆれる海草（ひらたいリボン）"""
    x, y, z = p; T = np.linspace(0, 1, 40); V = []
    for t in T: q = x + .38 * math.sin(t * 7 + seed) * (.3 + t); w = .24 * math.sin(math.pi * min(1, t * .9 + .1)) ** .6 * (1 + .25 * math.sin(t * 40)); V += [(q - w, y + .16 * math.cos(t * 9 + seed), z + H * t), (q, y - .05 + .16 * math.cos(t * 9 + seed), z + H * t), (q + w, y + .16 * math.cos(t * 9 + seed), z + H * t)]
    obj(mesh(V, [f for i in range(39) for f in ((i * 3, i * 3 + 1, i * 3 + 4, i * 3 + 3), (i * 3 + 1, i * 3 + 2, i * 3 + 5, i * 3 + 4))], mat(*c, .7, 3, .2, trans=.35), True))
def scallop(p, s, c, r=(0, 0, 0)):
    """ほたて貝の形の、うしろ板"""
    V = [(0, 0, 0)]; n = 110
    for i in range(n + 1): a = -1.25 + 2.5 * i / n; q = 1 + .05 * abs(math.cos(a * 11.3)); V.append((q * math.sin(a), .12 + .09 * math.cos(a * 22.6), q * math.cos(a)))
    W = [(x * .55, .32 + (y - .12) * .6, z * .55) for x, y, z in V[1:]]; k = len(V); F = [(0, k + i, k + i + 1) for i in range(n)] + [(k + i, 1 + i, 2 + i, k + i + 1) for i in range(n)]; obj(mesh(V + W, F, mat(*c, .45, 1.5), True), p, s, r)
def fish(p, s, c, c2, f=1):
    def g():
        a = yarn(c); b = yarn(c2); ball(a, (0, 0, 0), (.62, .3, .44)); [tube([(x, .33 * q * math.cos(t), .46 * q * math.sin(t)) for t in np.linspace(0, 6.28, 30)], .045, b) for x, q in ((-.1, .98), (.16, .96))]
        slab([(-.5, 0), (-.98, .4), (-.86, 0), (-.98, -.4)], -.06, .06, b); slab([(-.15, .38), (.2, .4), (-.22, .72)], -.05, .05, b); ball(mat('#2b2430', None, .2), (.36, -.24, .1), .065); ball(mat('#ffffff', None, .2), (.38, -.295, .13), .022)
    group(g, p, (s * f, s, s) if 0 else s, (0, 0, 0 if f > 0 else math.pi))
def jelly(p, s, c, seed=0):
    x, y, z = p; m = mat(*c, .5, 2, .1, trans=.45, emit=.35); lathe([(0, .62), (.3, .58), (.56, .4), (.7, .12), (.72, -.02), (.6, .02), (.4, .1), (0, .16)], m, p, s, n=48); [tube([(x + s * (R * math.cos(a) + .09 * math.sin(t * 9 + a * 3 + seed)), y + s * R * math.sin(a), z - s * t * L) for t in np.linspace(0, 1, 24)], .035 * s, m) for a, R, L in ((k * .785, .5 if k % 2 else .3, 1.5 + .5 * math.sin(k * 2.3 + seed)) for k in range(8))]
def h_sea():
    reset(8, '#9fdcf0', .85); sun((.18, .5, -1), 2.6, '#e2fbff', 3); lamp((0, -9, 9), 420, '#e6f8ff', 3); sky('#2a7fae', '#bff0f0', 26, (1, 21), 1.0); rnd = random.Random(4)
    ry = mat('#e0c890', '#f6e6ba', .95, 1.4, .4, bscale=20); n = 90; X, Y = np.meshgrid(np.linspace(-22, 22, n), np.linspace(-13, 24, n)); Z = .07 * np.sin(Y * 3 + np.sin(X * .7) * 1.6) + np.clip(Y - 3, 0, 99) * .1; obj(mesh(np.stack([X, Y, Z], -1).reshape(-1, 3), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], ry, True))
    # 奥の岩と、海草の森
    for i in range(10): x = -14 + i * 3.1; ball(mat('#4b8aa6', '#6fb0c0', .95, 1.5, .5), (x, 15 + rnd.uniform(0, 4), 1), (rnd.uniform(1.6, 2.6), 1.5, rnd.uniform(2, 5.5)))
    for i in range(16): kelp((-9 + i * 1.2 + rnd.uniform(-.3, .3), 5 + rnd.uniform(0, 4), .3), rnd.uniform(4, 9), ('#3f9a86', '#7cc7a4'), i)
    fog('#7cc4d8', 20, 24, .8)
    # 左右の岩のかべ
    rk = mat('#7d88a8', '#a7b2c8', .95, 1.3, .7, bscale=5); rk2 = mat('#6c7a9e', '#93a2be', .95, 1.3, .7, bscale=5)
    for s in (-1, 1):
        for k in range(34): z = rnd.uniform(0, 12.5); y = rnd.uniform(-7, .8); ball(rk if k % 2 else rk2, (s * (5.6 + rnd.uniform(-.3, .8) - .55 * max(0, z - 8) * .5), y, z), rnd.uniform(.9, 1.5))
    for k in range(26): a = math.pi * k / 25; ball(rk if k % 2 else rk2, (5.5 * math.cos(a), .9 + rnd.uniform(-.3, .3), 10.2 + 2.3 * math.sin(a)), rnd.uniform(.8, 1.15))
    # 岩のたな
    for x, y, z, w in ((-3.0, -1.1, 6.1, 1.5), (3.0, -1.1, 6.1, 1.5), (0, .2, 3.3, 1.35)):
        [ball(rk if k % 2 else rk2, (x + (k - 2) * w * .42, y + .1, z - .5 - .16 * (k % 2)), (.75, .8, .5)) for k in range(5)]; box(mat('#cfd6de', '#e8edf0', .8, 3, .2), (x, y, z - .06), (w * 1.7, 1.5, .16), bevel=.07); spot(x, y - .15, z + .03)
    [ball(rk if k % 2 else rk2, (rnd.uniform(-1.4, 1.4), .5 + rnd.uniform(-.2, .3), .3 + k * .22), rnd.uniform(.7, 1.0)) for k in range(12)]
    scallop((0, .75, 3.35), 2.7, ('#f3b7ae', '#fbd9cc'))
    # サンゴ
    for x, y, z, s, c, k in ((-4.3, -2.4, 0, 1.9, ('#e8705f', '#f59a80'), 1), (4.4, -2.2, 0, 1.8, ('#f0a24e', '#f9c67c'), 2), (-2.0, -.1, 0, 1.2, ('#f2a0b8', '#f9c6d2'), 3), (2.1, -.2, 0, 1.25, ('#a68ad0', '#c8b3e6'), 4), (-4.7, -.6, 6.0, .95, ('#f2a0b8', '#f9c6d2'), 5), (4.6, -.7, 6.0, .95, ('#e8705f', '#f59a80'), 6)): coral((x, y, z), s, c, k)
    for x, y, z, r in ((-1.35, -1.6, .25, .42), (-.75, -1.9, .2, .3), (1.3, -1.7, .24, .38)): ball(yarn('#7cc0a8', '#a8dcc4'), (x, y, z), (r * 1.2, r * 1.2, r)); [tube([(x + 1.2 * r * math.sin(t) * math.cos(a), y + 1.2 * r * math.sin(t) * math.sin(a), z + r * 1.02 * math.cos(t)) for t in np.linspace(.1, 1.7, 12)], .03, yarn('#e9f7e8')) for a in np.linspace(0, 6.28, 9)[:-1]]
    [kelp((x, y, 0), H, c, k) for k, (x, y, H, c) in enumerate(((-4.9, -4.0, 5.2, ('#4f9f5c', '#94cf7c')), (4.95, -3.9, 5.6, ('#4f9f5c', '#94cf7c')), (-4.4, -.4, 4.6, ('#3f9a86', '#7cc7a4')), (4.2, -.2, 4.4, ('#3f9a86', '#7cc7a4'))))]
    # 貝と、宝箱の台
    for x, c in ((-3.0, ('#f7d9c0', '#fdeedd')), (3.0, ('#c9d8f0', '#e6eefa'))): lathe([(0, 0), (.75, 0), (.95, .25), (.9, .6), (1.12, 1.0), (1.18, 1.35), (1.05, 1.48), (0, 1.48)], mat(*c, .5, 2, .15), (x, -4.7, 0), n=60); [tube([(x + R * math.cos(a), -4.7 + R * math.sin(a), z) for a in np.linspace(0, 6.28, 50)], .05, yarn('#fff8ec')) for R, z in ((.96, .25), (.93, .62), (1.15, 1.04))]; spot(x, -4.8, 1.5)
    chest_w = wood('#8a5a36', '#b98352'); go = mat('#e3b44c', None, .3, metal=.8); box(chest_w, (0, -2.7, .6), (2.4, 1.5, 1.2), bevel=.08); [box(go, (x, -2.7, .6), (.16, 1.56, 1.26), bevel=.03) for x in (-.85, .85)]; box(go, (0, -2.7, 1.2), (2.5, 1.6, .1), bevel=.03); ball(go, (0, -3.48, .8), .16); spot(0, -2.8, 1.27)
    # くらげのランプと、魚、あわ
    for x, y, z, s, c in ((-1.3, -1.0, 9.7, .95, ('#f7b6cf', '#fddbe6')), (1.5, -.7, 10.5, .8, ('#b9c6f7', '#dfe6fd')), (.1, .3, 8.6, .6, ('#fbe3a6', '#fff3cf'))): jelly((x, y, z), s, c, x)
    lamp((0, -2.5, 9.0), 130, '#ffe9d8', .8)
    for x, y, z, s, a, b, f in ((-3.7, -.8, 8.9, .62, '#f0a24e', '#fff3df', 1), (3.6, -1.0, 8.8, .55, '#5f9fd0', '#f7e08a', -1), (-1.9, 2.2, 7.0, .5, '#e8705f', '#fff3df', 1), (1.9, 2.6, 6.8, .45, '#f2c14e', '#5f9fa8', -1), (2.4, 2.8, 7.6, .38, '#f2c14e', '#5f9fa8', -1)): fish((x, y, z), s, a, b, f)
    bb = mat('#dff8ff', None, .08, trans=.6, emit=.12); [ball(bb, (rnd.uniform(-4.6, 4.6), rnd.uniform(-2, 1.5), rnd.uniform(2, 12)), rnd.uniform(.05, .17)) for _ in range(46)]
    st = mat('#f08a5e', '#f7b080', .9, 8, .5); [group(lambda: tube([Vector((q * math.cos(a), q * math.sin(a), .06)) for a, q in ((i * math.pi / 5, .45 if i % 2 == 0 else .17) for i in range(10))], .11, st, True) or ball(st, (0, 0, .07), (.26, .26, .13)), (x, y, .06), s, (0, 0, r)) for x, y, s, r in ((-2.9, -8.0, 1.0, .3), (3.4, -7.3, .75, 1.0))]
    [group(lambda: scallop((0, 0, 0), .5, ('#f3b7ae', '#fbe0d4')), (x, y, .12), 1, (-1.25, 0, r)) for x, y, r in ((2.6, -8.4, .4), (-3.7, -6.7, -.6), (1.7, -5.6, 1.2))]
    view(); out('sea')
# ---- 春の和室 ----
def h_wa():
    reset(9, '#ffeedd', .8); sun((.35, .75, -.85), 2.6, '#ffe9cc', 5); lamp((0, -9, 9.5), 380, '#fff0dc', 3); sky('#ffe3e0', '#a9cdea', 30, (2, 20), 1.05); rnd = random.Random(6); X = 5.0
    dk = wood('#6a4632', '#90664a'); dz = wood('#6a4632', '#90664a', 'z'); dy = wood('#6a4632', '#90664a', 'y'); wl = mat('#d9c39a', '#e8d6b0', .97, 2.5, .3, bscale=36)
    # たたみ
    for i, (x0, x1) in enumerate(((-5.2, -1.75), (-1.75, 1.75), (1.75, 5.2))):
        for j in range(3): y1 = .2 - j * 4.6 - (i % 2) * 2.3 + 2.3; cx = (x0 + x1) / 2; box(mat('#a9b36c', '#c8cd8c', .9, 5, .5, stretch=(1, 14, 1)) if (i + j) % 2 else mat('#b3ba78', '#cfd296', .9, 5, .5, stretch=(1, 14, 1)), (cx, y1 - 2.3, -.1), (x1 - x0 - .02, 4.58, .2), bevel=.02); [box(mat('#4d6b58', '#5f8069', .8, 9), (q, y1 - 2.3, .008), (.2, 4.58, .02), bevel=0) for q in (x0 + .11, x1 - .11)]
    # うしろのかべと、丸窓
    R = 2.55; cz = 7.4; o = [(-6, 0), (6, 0), (6, 12.6), (-6, 12.6)]; A = np.linspace(0, 6.2832, 80, endpoint=False)
    V = []; F = []
    for a in A: u, v = math.cos(a), math.sin(a); k = min(6 / abs(u) if u else 99, ((12.6 - cz) if v > 0 else cz) / abs(v) if v else 99); V += [(R * u, .3, cz + R * v), (u * k, .3, cz + v * k)]
    F = [(2 * i, 2 * i + 1, (2 * i + 3) % 160, (2 * i + 2) % 160) for i in range(80)]; obj(mesh(V, F, wl)); ring((0, .25, cz), R, .17, dk); ring((0, .5, cz), R + .02, .1, dk)
    [box(dz, (x, .3, cz), (.07, .07, R * 2 * math.sqrt(max(0, 1 - (x / R) ** 2))), bevel=.01) for x in (-1.7, 1.7)]; [box(dk, (0, .3, cz + q), (R * 2 * math.sqrt(1 - (q / R) ** 2), .07, .07), bevel=.01) for q in (-1.75,)]
    # 窓の外の、さくらと山
    for y, z, c, d in ((26, 4.5, '#9db7d6', '#b8cce2'), (18, 2.6, '#8fb09c', '#b3cdb0')): obj(mesh([(x, y, z + 1.5 * math.cos((x - 2) * .22) + .35 * math.sin(x * .9)) for x in np.linspace(-24, 24, 60)] + [(x, y, -9) for x in np.linspace(-24, 24, 60)], [(k, k + 1, k + 61, k + 60) for k in range(59)], mat(c, d, 1, .3, emit=.15)))
    pk = [leafclump(mat(a, b, .8, 2, trans=.35), seed=i, size=.14) for i, (a, b) in enumerate((('#f2a9bd', '#fbd2dc'), ('#f7bccb', '#fde3e8'), ('#eb97b0', '#f7c3d0')))]; bk = mat('#4d352c', '#7a5848', .9, 2, .8)
    tube([(3.6, 4.5, -1), (3.0, 4.4, 5), (1.9, 4.3, 8.0), (.3, 4.2, 9.2), (-1.8, 4.1, 9.5)], .34, bk, radii=[1.4, 1.1, .8, .5, .25]); tube([(2.6, 4.4, 6.6), (.8, 4.2, 7.3), (-.9, 4.1, 7.2)], .16, bk, radii=[1, .7, .3])
    for x, z, r in ((-2.0, 9.6, .9), (-.7, 9.7, 1.0), (.6, 9.5, 1.1), (1.8, 9.0, 1.1), (2.7, 8.0, 1.1), (-.9, 7.3, .55), (.2, 7.5, .6), (3.0, 10, 1.3), (1.2, 10.4, 1.2)): obj(pk[rnd.randrange(3)], (x, 4.2 + rnd.uniform(-.3, .5), z), r, (rnd.uniform(0, 6), 0, rnd.uniform(0, 6)))
    pe = mat('#f9cdd8', None, .8, trans=.3); d = mesh([(0, -.5, 0), (.36, .1, .06), (.14, .5, 0), (0, .38, .03), (-.14, .5, 0), (-.36, .1, .06)], [tuple(range(6))], pe); [obj(d, (rnd.uniform(-2.4, 2.4), rnd.uniform(1, 3.5), rnd.uniform(5.2, 9.5)), .13, tuple(rnd.uniform(0, 6) for _ in range(3))) for _ in range(34)]; [obj(d, (rnd.uniform(-4.5, 4.5), rnd.uniform(-9, -.8), .04), .16, (0, 0, rnd.uniform(0, 6))) for _ in range(38)]
    # 柱・かもい・しょうじ（左右）
    for x in (-X, X): box(dz, (x, .15, 6), (.42, .42, 12.6)); box(dz, (x, -7.5, 6), (.42, .42, 12.6))
    box(dk, (0, .1, 11.2), (10.4, .36, .42)); box(dk, (0, .1, .12), (10.4, .3, .24))
    pp = mat('#fff8ea', '#fffdf6', .95, 5, .05, trans=.4, emit=.28); [box(pp, (s * (X + .12), -3.7, 5.6), (.05, 7.4, 10.8), bevel=0) for s in (-1, 1)]
    for s in (-1, 1): [box(dz, (s * X, y, 5.6), (.1, .12 if k % 4 else .24, 10.8), bevel=.01) for k, y in enumerate(np.linspace(-.1, -7.4, 9))]; [box(dy, (s * X, -3.7, z), (.08, 7.4, .1), bevel=.01) for z in np.linspace(1.6, 10.9, 9)]; box(dy, (s * X, -3.7, .75), (.14, 7.4, 1.5), bevel=.02)
    [box(dy, (x, -4, 12.35), (.3, 9, .36)) for x in (-3.4, -1.13, 1.13, 3.4)]
    # ちがいだな
    lk = mat('#8d2f33', '#a63e40', .25, 2)
    for x, y, z, w in ((-3.5, -.6, 5.7, 2.5), (3.5, -.6, 5.7, 2.5)): box(dk, (x, y, z), (w, 1.3, .16), bevel=.03); s = 1 if x > 0 else -1; [tube([(x + q * 1.05, y - .1, z), (x + q * 1.05, y - .1, 11)], .03, yarn('#c9473f')) for q in (-1, 1)]; spot(x * .97, y - .2, z + .1)
    # 窓の下の、とこの台
    box(dk, (0, -.6, 3.45), (6.4, 1.7, .22), bevel=.04); [box(dz, (x, -.5, 1.75), (.24, 1.3, 3.3)) for x in (-3.0, 3.0)]; box(wood('#8a6248', '#ad8261'), (0, .1, 1.7), (5.9, .12, 3.2)); [ring((x, -.0, 1.75), .42, .035, mat('#d9b25c', None, .3, metal=.8)) for x in (-1.5, 1.5)]
    for x in (-1.9, 1.9): box(mat('#3e6a78', '#51808c', .9, 6, .3), (x, -.75, 3.6), (1.9, 1.2, .1), bevel=.04); spot(x, -.85, 3.67)
    # てまり
    def temari(p, r, c, d):
        ball(yarn(c), p, r); x, y, z = p
        for k in range(6): a = k * math.pi / 6; [tube([(x + r * 1.01 * (math.cos(t) * math.cos(a + e)), y + r * 1.01 * math.sin(t), z + r * 1.01 * math.cos(t) * math.sin(a + e)) for t in np.linspace(0, 6.28, 40)], .02 * r / .3, yarn(d[k % len(d)])) for e in (-.06, 0, .06)]
    for i, (x, z, c, e) in enumerate(((-4.05, 9.5, '#c9473f', ['#fff1da', '#eec05c']), (4.05, 9.5, '#5b4a9a', ['#f7c9d4', '#fff1da']), (-3.1, 10.0, '#eec05c', ['#c9473f', '#fff1da']), (3.1, 10.0, '#4f9a98', ['#fff1da', '#f2a6b0']))): temari((x, -1.7, z), .4, c, e); tube([(x, -1.7, z + .4), (x, -1.7, 12.4)], .025, yarn('#c9473f')); [tube([(x + q, -1.7, z - .4), (x + q * 1.4, -1.7, z - .95)], .02, yarn('#c9473f')) for q in (-.08, -.03, .03, .08)]
    temari((-.55, -.9, 3.86), .3, '#c9473f', ['#fff1da', '#eec05c']); temari((.12, -1.0, 3.8), .24, '#4f9a98', ['#fff1da', '#f2a6b0']); temari((.6, -.85, 3.84), .28, '#f2a6b0', ['#fff1da', '#c9473f'])
    # ちゃぶ台・うるしの台・ざぶとん・あんどん
    prim('cylinder', wood('#8a5a3c', '#b07c56'), (0, -3.3, 1.2), (1.7, 1.25, .16), bevel=.05, radius=1, depth=1); [box(dz, (x, -3.3 + y, .58), (.18, .18, 1.16)) for x in (-1.0, 1.0) for y in (-.6, .6)]; ring((0, -3.3, 1.2), 1.0, .001, dk); spot(0, -3.4, 1.3)
    for x in (-3.2, 3.2): box(lk, (x, -4.9, 1.6), (2.2, 1.7, .16), bevel=.05); box(lk, (x, -4.9, .8), (1.7, 1.25, 1.5), bevel=.05); box(mat('#d9b25c', None, .3, metal=.8), (x, -4.9, 1.44), (1.74, 1.29, .06), bevel=.01); [ring((x + q, -5.54, .8), .2, .025, mat('#d9b25c', None, .3, metal=.8)) for q in (-.4, 0, .4)]; spot(x, -5.0, 1.7)
    for x, y, c, d in ((-2.7, -8.1, '#4a5f9a', '#6278b0'), (2.8, -8.0, '#c9596a', '#dd7d88')): box(mat(c, d, .95, 5, .35, bscale=30, sheen=.3), (x, y, .17), (1.7, 1.6, .3), (0, 0, .12 if x > 0 else -.1), bevel=.14); ball(yarn('#fff1da'), (x, y, .33), .07)
    for x, y in ((-1.95, -1.6), (1.95, -1.6)): box(mat('#fff0cf', '#ffe4b0', .9, 2, emit=1.1), (x, y, .85), (.75, .75, 1.3), bevel=.02); [box(dz, (x + a * .39, y + b * .39, .8), (.08, .08, 1.6), bevel=.01) for a in (-1, 1) for b in (-1, 1)]; [box(dk, (x, y - .39, z), (.8, .05, .05), bevel=0) for z in (.25, .85, 1.5)]; lamp((x, y - .9, .9), 26, '#ffc87e', .3)
    view(); out('wa')
# ---- おかしのお城 ----
def h_sweet():
    reset(10, '#fff0f2', .95); sun((-.4, .75, -.9), 2.5, '#fff2dc', 5); lamp((0, -9, 9.5), 330, '#fff1e6', 3); sky('#ffe3ea', '#b7dcf5', 30, (2, 22), 1.05); rnd = random.Random(8); X = 5.1
    ck = [mat(a, b, .92, 3, .45, bscale=14) for a, b in (('#d9a05e', '#ecc084'), ('#cf9250', '#e4b272'), ('#e2ae6c', '#f2cc94'))]; ic = mat('#fffaf4', '#ffffff', .45); cho = mat('#6b3f2c', '#7e4d37', .35, 2); pk = mat('#f7a8bd', '#fbc3d0', .5, 2); mt = mat('#a9dcc4', '#c5ead7', .5, 2); ye = mat('#fbe08a', '#fdeeb4', .5, 2); lv = mat('#cdb6ea', '#dfd0f4', .5, 2); re = mat('#e0485a', '#ea6a74', .3)
    # 雲と、わたあめの木
    cl = mat('#ffffff', '#ffeef4', 1, emit=.4); [ball(cl, (x + dx * s, 27, z + dz * s), r * s) for x, z, s in ((-3.2, 13, 1.6), (3.6, 15.5, 1.4)) for dx, dz, r in ((-1.1, 0, .7), (0, .3, 1), (1.1, 0, .75), (.4, -.1, .8))]
    for i, (x, c) in enumerate(((-3.4, pk), (-1.6, mt), (0.1, lv), (1.8, pk), (3.4, ye))): tube([(x, 9, -1), (x, 9, 5.5 + i % 2)], .13, ic); [ball(c, (x + dx, 9, 6 + i % 2 + dz), r) for dx, dz, r in ((0, 0, 1), (-.7, .2, .7), (.7, .15, .72), (.1, .8, .75))]
    # ビスケットのれんがのかべ（ハートの窓）
    H = heartp(.155, 7.6); inn = lambda x, z: ((x / 2.48) ** 2 + ((z - 7.7) / 2.3 - .55 * math.sqrt(min(1, abs(x) / 2.48))) ** 2) < 1.03
    for j in range(17):
        for i in range(-6, 7): x = i * 1.0 + j % 2 * .5; z = .36 + j * .74; (abs(x) < 5.8 and not inn(x, z)) and box(ck[(i * 2 + j) % 3], (x, .3, z), (.96, .4, .7), bevel=.09)
    box(mat('#fff3e2', None, .8), (0, .5, 1.6), (12, .1, 4), bevel=0); tube([(x, .1, z) for x, z in H], .26, ic, True); [ball((pk, mt, ye, lv, re)[k % 5], (H[k * len(H) // 20][0], -.14, H[k * len(H) // 20][1]), .14) for k in range(20)]
    for s in (-1, 1):
        for j in range(17):
            for k in range(8): box(ck[(k * 2 + j) % 3], (s * (X + .3), -.6 - k * 1.0 - j % 2 * .5, .36 + j * .74), (.4, .96, .7), bevel=.09)
    # 上から、とろりとたれるクリーム
    def drip(P0, P1, n, m, seed):
        r = random.Random(seed); a, b = Vector(P0), Vector(P1); tube([a, b], .42, m)
        for k in range(n): p = a.lerp(b, (k + .5) / n); L = r.uniform(.4, 1.5); tube([p, p - Vector((0, 0, L))], .24, m); ball(m, p - Vector((0, 0, L)), .27)
    drip((-5.4, -.05, 12.0), (5.4, -.05, 12.0), 15, pk, 2); [drip((s * X, 0, 12.0), (s * X, -8, 12.0), 12, pk, 3 + s) for s in (-1, 1)]
    # あめのつえの柱
    for x, y in ((-4.7, -.4), (4.7, -.4)): tube([(x, y, 0), (x, y, 11.6)], .3, ic); [tube([(x + .3 * math.cos(t + a), y + .3 * math.sin(t + a), t * .36) for t in np.linspace(0, 32, 260)], .1, re) for a in (0, 3.14)]
    # ワッフルの床
    wa = mat('#e6b46e', '#f2cd90', .85, 3, .25); wb = mat('#d29a54', '#e0b06c', .85, 3, .25); box(wb, (0, -6, -.16), (12, 14, .2)); [box(wa, (0, y, -.03), (12, .16, .14), bevel=.05) for y in np.arange(.2, -13, -.86)]; [box(wa, (x, -6, -.03), (.16, 13, .14), bevel=.05) for x in np.arange(-5.16, 5.3, .86)]
    # チョコの棚と、つるした棚
    for x, y, z, c in ((-2.95, -.9, 6.0, mt), (2.95, -.9, 6.0, lv)): prim('cylinder', ck[0], (x, y, z), (1.1, 1.1, .2), bevel=.06, radius=1, depth=1); prim('cylinder', c, (x, y, z + .12), (1.0, 1.0, .12), bevel=.05, radius=1, depth=1); [ball(ic, (x + 1.02 * math.cos(a), y + 1.02 * math.sin(a), z + .12), .13) for a in np.linspace(0, 6.28, 19)[:-1]]; [tube([(x + s * .95, y + .3, z), (x + s * .75, y + .3, 12)], .05, re) for s in (-1, 1)]; spot(x, y - .1, z + .2)
    for i in range(6): box(cho, (-2.5 + i * 1.0, -.55, 3.55), (.97, 1.5, .3), bevel=.07); box(cho, (-2.5 + i * 1.0, -.55, 3.7), (.7, 1.15, .1), bevel=.04)
    [box(cho, (x, -.4, 1.75), (.4, 1.0, 3.4), bevel=.08) for x in (-2.75, 2.75)]; [spot(x, -.7, 3.76) for x in (-1.45, 1.45)]
    # たなの下：キャンディのびん
    def jar(x, cols, k):
        r = random.Random(k); [ball(cols[q % len(cols)], (x + r.uniform(-.42, .42), -.6 + r.uniform(-.35, .1), .22 + q * .034), .17) for q in range(42)]; lathe([(.72, .02), (.74, .1), (.72, 1.7), (.6, 1.85)], mat('#eefaff', None, .05, trans=.85), (x, -.6, 0), n=40) if 0 else None; [ring((x, -.6, z), .68, .05, ic, 'z') for z in (.06, 1.72)]; prim('cylinder', re if k % 2 else mt, (x, -.6, 1.85), (.72, .72, .24), bevel=.06, radius=1, depth=1); [tube([(x + .68 * math.cos(a), -.6 + .68 * math.sin(a), z) for z in (.06, 1.72)], .035, ic) for a in np.linspace(0, 6.28, 9)[:-1]]
    jar(-1.55, [pk, re, ic], 1); jar(1.55, [mt, ye, lv], 2)
    # ケーキの台
    def cake2(x, y, c, d):
        lathe([(0, 0), (1.35, 0), (1.42, .08), (1.35, .14), (0, .14)], ic, (x, y, 0), n=60); lathe([(0, .14), (1.12, .14), (1.12, .62), (1.12, .72), (0, .72)], ck[2], (x, y, 0), n=60); lathe([(0, .7), (1.16, .7), (1.18, .84), (1.12, .9), (0, .9)], ic, (x, y, 0), n=60); lathe([(0, .9), (1.12, .9), (1.12, 1.45), (0, 1.45)], ck[2], (x, y, 0), n=60); lathe([(0, 1.4), (1.16, 1.4), (1.2, 1.55), (1.1, 1.66), (0, 1.66)], c, (x, y, 0), n=60)
        for k in range(16): a = k * .3927; L = .2 + .3 * abs(math.sin(k * 2.1)); tube([(x + 1.17 * math.cos(a), y + 1.17 * math.sin(a), 1.55 - t * L) for t in (0, 1)], .13, c); ball(c, (x + 1.17 * math.cos(a), y + 1.17 * math.sin(a), 1.55 - L), .14); k % 2 or ball(d, (x + .98 * math.cos(a), y + .98 * math.sin(a), 1.76), .14)
        spot(x, y - .05, 1.69)
    cake2(-3.1, -4.6, pk, re); cake2(3.1, -4.6, mt, ye)
    # マカロンの台
    for k, c in enumerate((lv, ye)): z = k * .72; [lathe([(0, 0), (1.02, 0), (1.12, .12), (1.08, .26), (0, .3)] if q else [(0, .3), (1.08, .26) , (1.12, .14), (1.0, 0), (0, 0)][::-1], c, (0, -2.9, z + q * .42), n=60) for q in (0, 1)]; lathe([(0, .26), (1.02, .26), (1.06, .36), (1.02, .46), (0, .46)], ic, (0, -2.9, z), n=60)
    spot(0, -3.0, 1.45)
    # ペロペロキャンディ・グミ
    for x, y, z, R, c in ((-4.35, -2.4, 3.4, .8, re), (4.35, -2.4, 3.4, .8, lv), (-3.9, -1.6, 2.3, .55, mt), (3.9, -1.6, 2.3, .55, ye)): tube([(x, y, 0), (x, y, z)], .07, ic); prim('cylinder', ic, (x, y, z), (R, R, .2), (1.57, 0, 0), bevel=.08, radius=1, depth=1); tube([(x + R * .95 * t * math.cos(t * 15), y - .12, z + R * .95 * t * math.sin(t * 15)) for t in np.linspace(.04, .95, 100)], .085, c)
    for k in range(13): x, y = ((-1, 1)[k % 2] * rnd.uniform(1.6, 4.6), rnd.uniform(-9.3, -6.4)); lathe([(0, 0), (.24, 0), (.25, .08), (.2, .3), (.1, .38), (0, .39)], (pk, mt, ye, lv, re)[k % 5], (x, y, .05), rnd.uniform(.9, 1.4), n=24)
    view(); out('sweet')
# ---- 氷のお城 ----
def flake(p, R, m, r=.05):
    x, y, z = p
    for k in range(6):
        a = k * math.pi / 3 + math.pi / 6; u = Vector((math.cos(a), 0, math.sin(a))); v = Vector((-math.sin(a), 0, math.cos(a))); c = Vector(p); tube([c, c + u * R], r, m); [tube([c + u * R * q, c + u * R * (q + .24) + v * s * R * .24 * (1.3 - q * .4)], r * .8, m) for q in (.38, .64) for s in (-1, 1)]; ball(m, c + u * R, r * 1.5)
def crystal(p, h, w, m, tilt=(0, 0, 0)): lathe([(w * .8, 0), (w, h * .12), (w, h * .72), (0, h)], m, p, n=6, r=tilt).data.polygons.foreach_set('use_smooth', [False] * 18)
def h_ice():
    reset(11, '#cfe2ff', .75); sun((.3, .7, -.8), 1.5, '#dfeaff', 6); lamp((0, -9, 9.5), 360, '#e9f1ff', 3); sky('#8fd3cf', '#20306e', 40, (3, 26), 1.0); rnd = random.Random(12); X = 5.0
    # オーロラと星
    st = mat('#ffffff', None, emit=2); [ball(st, (rnd.uniform(-22, 22), 39, rnd.uniform(12, 34)), rnd.uniform(.05, .14)) for _ in range(110)]
    for i, (z, c, d) in enumerate(((15, '#6ff0c0', '#a4f7e0'), (19, '#7fd0ff', '#b6e6ff'), (23, '#c79bff', '#f0b9f0'))):
        m = bpy.data.materials.new('au'); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = lib.lin(c); e.inputs[1].default_value = .9; t = N.new('ShaderNodeBsdfTransparent'); x = N.new('ShaderNodeMixShader'); at = N.new('ShaderNodeAttribute'); at.attribute_name = 'h'; L.new(at.outputs['Fac'], x.inputs[0]); L.new(t.outputs[0], x.inputs[1]); L.new(e.outputs[0], x.inputs[2]); L.new(x.outputs[0], N['Material Output'].inputs[0])
        n = 160; T = np.linspace(-22, 22, n); V = []; A = []
        for k, h in enumerate((0, .12, .4, 1)): V += [(q, 34 + i + math.sin(q * .5) * .8, z + 1.6 * math.sin(q * .28 + i * 1.7) + .5 * math.sin(q * .9 + i) + h * 6.5) for q in T]; A += [(0, .75, .45, 0)[k] * (.72 + .28 * math.sin(q * 2.7 + math.sin(q * 1.3) * 3)) for q in T]
        me = mesh(V, [(r * n + j, r * n + j + 1, (r + 1) * n + j + 1, (r + 1) * n + j) for r in range(3) for j in range(n - 1)], m); a = me.attributes.new('h', 'FLOAT', 'POINT'); a.data.foreach_set('value', A); o = obj(me); o.visible_shadow = False
    sn = mat('#eef4ff', '#ffffff', .95, 2, .35, bscale=18, sheen=.2); ic = mat('#a9d4ef', '#d9f1fc', .13, 1.2, .25, trans=.3); ic2 = mat('#8cc0e8', '#c0e2f8', .13, 1.2, .25, trans=.3); ice3 = mat('#c3cdf5', '#e4e8ff', .13, 1.2, .25, trans=.3); si = mat('#e6eef8', None, .25, metal=.6)
    # 雪の山ともみの木
    for y, z, c, d in ((30, 6, '#8fa8dc', '#b4c6ea'), (22, 3.4, '#b8caee', '#d8e3f8')): obj(mesh([(x, y, z + 2.2 * abs(math.sin(x * .33 + y)) + .4 * math.sin(x * 1.7)) for x in np.linspace(-24, 24, 90)] + [(x, y, -9) for x in np.linspace(-24, 24, 90)], [(k, k + 1, k + 91, k + 90) for k in range(89)], mat(c, d, 1, .3, emit=.2)))
    for i in range(9): x = -8 + i * 2 + rnd.uniform(-.4, .4); y = 9 + rnd.uniform(0, 4); [lathe([(1.5 - q * .32, 0), (1.45 - q * .32, .12), (.35 - q * .08, 1.5), (0, 1.55)], mat('#4f8f8c', '#74b0a4', .9, 3, .4) if q % 1 == 0 else sn, (x, y, .6 + q * 1.05), n=20, wob=.05) for q in range(4)]; [lathe([(1.2 - q * .3, .42), (.35 - q * .08, 1.56), (0, 1.62)], sn, (x, y, .62 + q * 1.05), n=20, wob=.05) for q in range(4)]
    box(sn, (0, 14, -.5), (60, 28, .8))
    # 雪の床と、氷のタイル
    n = 80; Xg, Yg = np.meshgrid(np.linspace(-7, 7, n), np.linspace(-13, 1.6, n)); Zg = .05 * np.sin(Xg * 2 + np.sin(Yg)) + .3 * np.clip(np.abs(Xg) - 3.6, 0, 3) ** 1.2 - .02; obj(mesh(np.stack([Xg, Yg, Zg], -1).reshape(-1, 3), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], sn, True)); [prim('cylinder', (ic, ice3)[k % 2], (0, -6.2, .02 + .015 * k), (R, R * .8, .1), bevel=.03, radius=1, depth=1) for k, R in enumerate((2.5, 2.15, 1.0))]; flake((0, 0, 0), .01, si)
    # 氷のアーチと柱
    for s in (-1, 1):
        for y in (-.1, -5.0): lathe([(.75, 0), (.8, .3), (.5, .5), (.42, 1.0), (.38, 8.4), (.55, 8.8), (.72, 9.1), (.72, 9.3), (0, 9.3)], ic, (s * 4.75, y, 0), n=8); lathe([(.8, 9.3), (.82, 9.42), (.5, 9.56), (0, 9.6)], sn, (s * 4.75, y, 0), n=24)
        for k in range(8): box((ic2, ic, ice3)[k % 3], (s * (X + .55), -.7 - (k % 4) * 1.25, 1.0 + (k // 4) * 1.7), (.6, 1.2, 1.64), bevel=.08)
        box(sn, (s * (X + .5), -2.6, 3.6), (.8, 5.4, .3), bevel=.14); [crystal((s * (5.1 + rnd.uniform(-.2, .5)), y, 3.4), rnd.uniform(1.8, 4.2), rnd.uniform(.2, .36), (ic, ic2, ice3)[k % 3], (0, s * rnd.uniform(-.05, .22), 0)) for k, y in enumerate((-1.1, -1.9, -2.6, -3.4, -4.1))]
    for y in (-.1, -5.0): P = [(4.75 * math.cos(a), y, 9.3 + 2.5 * math.sin(a)) for a in np.linspace(0, math.pi, 50)]; tube(P, .36, ic, res=2); tube([(x, y, z + .3) for x, _, z in P], .22, sn); [lathe([(rnd.uniform(.09, .17), 0), (.07, -.4), (0, -rnd.uniform(.7, 1.7))], ic, P[k], n=10) for k in range(3, 48, 3)]
    # つり下げた氷の台と、雪のけっしょう
    for x, y, z in ((-2.75, -1.1, 6.0), (2.75, -1.1, 6.0)): prim('cylinder', ice3, (x, y, z), (1.1, 1.1, .2), bevel=.05, radius=1, depth=1); ring((x, y, z + .1), 1.05, .08, yarn('#ffffff'), 'z'); [tube([(x + s * .95, y + .2, z), (x + s * .8, y + .2, 10.8)], .03, si) for s in (-1, 1)]; [lathe([(.1, 0), (.06, -.3), (0, -rnd.uniform(.45, .85))], ic, (x + math.cos(a), y + math.sin(a), z - .05), n=8) for a in np.linspace(3.3, 6.1, 7)]; spot(x, y - .1, z + .13)
    gl = mat('#fff6d8', '#ffffff', .4, emit=1.3); [(flake((x, y, z), R, gl, .05), tube([(x, y, z + R), (x, y, 11.8)], .02, si)) for x, y, z, R in ((0, -.9, 9.3, .9), (-1.5, -1.8, 10.2, .5), (1.5, -1.8, 10.2, .5), (-3.7, -2.0, 9.3, .42), (3.7, -2.0, 9.3, .42))]; lamp((0, -2.4, 9.0), 120, '#fff0d0', .7)
    # 氷の段（まん中の奥）
    [box((ic2, ic)[k], (0, .1 - k * .1, .85 + k * 1.55), (6.6 - k * 1.2, 1.6 - k * .2, 1.55), bevel=.08) for k in range(2)]; box(sn, (0, .0, 3.2), (5.6, 1.6, .22), bevel=.1); [spot(x, -.2, 3.32) for x in (-1.85, 0, 1.85)]
    for i in range(5): box(ice3, (-2.4 + i * 1.2, -.78, .8), (.9, .1, .9), (0, .785, 0), bevel=.04) if i % 2 == 0 else flake((-2.4 + i * 1.2, -.84, .85), .5, sn, .06)
    # 雪だまと氷の台
    for x, m in ((-3.05, ic2), (3.05, ice3)): lathe([(1.2, 0), (1.25, .2), (.95, .5), (.85, 1.1), (1.1, 1.4), (1.1, 1.55), (0, 1.55)], m, (x, -4.7, 0), n=8); lathe([(1.12, 1.52), (1.16, 1.62), (1.0, 1.74), (0, 1.78)], sn, (x, -4.7, 0), n=40, wob=.02); spot(x, -4.8, 1.78)
    # ペンギンと、もみのえだ、ゆきだま
    def pen(c):
        b = yarn('#3d4c78', '#53659a'); w = yarn('#fff8ee'); ball(b, (0, 0, .62), (.5, .46, .62)); ball(w, (0, -.16, .55), (.39, .36, .5)); ball(b, (0, 0, 1.24), .4); [ball(w, (s * .13, -.2, 1.22), (.19, .2, .22)) for s in (-1, 1)]; [ball(mat('#231f2c', None, .2), (s * .14, -.385, 1.27), .045) for s in (-1, 1)]; ball(mat('#f2a24a', None, .6), (0, -.43, 1.16), (.09, .13, .055)); [ball(mat('#f2a24a', None, .7), (s * .2, -.28, .06), (.17, .24, .07)) for s in (-1, 1)]; [ball(b, (s * .5, -.02, .66), (.1, .2, .38), (0, s * -.35, 0)) for s in (-1, 1)]; [ring((0, 0, .98 + k * .07), .37, .07, yarn(c if k % 2 else '#fff1da'), 'z') for k in range(3)]
    group(lambda: pen('#d9596a'), (-1.75, -2.4, 0), 1.0, (0, 0, .3)); group(lambda: pen('#eec05c'), (1.8, -2.5, 0), .85, (0, 0, -.35)); [ball(sn, (x, y, r * .8), r) for x, y, r in ((-3.5, -7.7, .45), (-2.7, -8.2, .3), (3.4, -7.9, .5), (-3.1, -7.9, .28))]; [crystal((x, y, 0), h, .22, (ic2, ice3)[k % 2], (0, t, 0)) for k, (x, y, h, t) in enumerate(((4.1, -6.6, 1.5, .15), (3.75, -6.5, 1.0, -.25), (4.4, -7.0, .9, .4), (-4.3, -6.5, 1.4, -.12), (-3.95, -6.4, .9, .3)))]
    view(); out('ice')
# ---- ぷー: 空の見える、木の上の小屋 ----
def h_kuma():
    reset(4, '#e6f1fb', .85); sun((.4, .7, -.75), 2.0, '#ffedc4', 6); sun((-.5, -.5, -.7), .8, '#dcebff', 12); sky('#e6f4fb', '#6fb0e2', 40, (2, 24), 1.05); rnd = random.Random(8)
    cl = mat('#ffffff', '#eaf4fc', 1, .3, emit=.45); [ball(cl, (x + dx * s, y, z + dz * s), (r * s * 1.25, r * s * .8, r * s)) for x, y, z, s in ((-7, 30, 16.5, 2.4), (8, 32, 19, 2.0), (1.5, 34, 12.6, 1.7), (-3.5, 26, 8.6, 1.6), (9, 24, 9.6, 1.5)) for dx, dz, r in ((-1.3, 0, .6), (-.6, .4, .8), (.2, .55, .95), (1.0, .2, .75), (1.6, -.05, .5), (0, -.1, .9))]
    # 遠くの森
    for i, (y, z, a, b) in enumerate(((26, 4.6, '#8fbf9c', '#b4d8b4'), (18, 2.9, '#74ad78', '#9ccb8d'), (11, 1.2, '#5c9a5e', '#8cbf72'))): lf = leafclump(mat(a, b, .8, 2, trans=.3, emit=.1), seed=i); [obj(lf, (-13 + k * 2.1 + rnd.uniform(-.4, .4), y, z + rnd.uniform(-.5, .7)), 1.75, (k, i, k * 2)) for k in range(14)]
    # かべ。まん中に大きな丸まど
    ws = [wood(a, b, 'z') for a, b in (('#c79a66', '#e6c190'), ('#bd8e5a', '#dcb382'), ('#d2a672', '#eecb9b'))]; wz, wr, yb = 8.0, 2.75, .3
    for k in range(-7, 8):
        x = k * .82; h = math.sqrt(max(0, (wr + .1) ** 2 - max(0, abs(x) - .41) ** 2)) if abs(x) - .41 < wr + .1 else 0; m = ws[k * 2 % 3]
        if h: box(m, (x, yb, (wz - h) / 2), (.84, .24, wz - h), bevel=.03); box(m, (x, yb, (wz + h + 14.5) / 2), (.84, .24, 14.5 - wz - h), bevel=.03)
        else: box(m, (x, yb, 7.2), (.84, .24, 14.6), bevel=.03)
    fr = wood('#8a5d3c', '#b98458'); lathe([(wr, 0), (wr + .72, 0), (wr + .72, .08), (wr, .08)], wood('#a87449', '#cf9d6e'), (0, yb - .16, wz), r=(math.pi / 2, 0, 0), n=80); tube([(wr * 1.04 * math.cos(a), yb - .2, wz + wr * 1.04 * math.sin(a)) for a in np.linspace(0, 6.2832, 70, endpoint=False)], .24, fr, True); tube([(0, yb - .1, wz - wr), (0, yb - .1, wz + wr)], .07, fr); tube([(-wr, yb - .1, wz), (wr, yb - .1, wz)], .07, fr)
    for s in (-1, 1):      # 横のかべと、柱になっている木のえだ
        for k in range(9): box(ws[k % 3], (s * 5.6, -.3 - k * .95, 7.2), (.24, .92, 14.6), bevel=.03)
        bark = mat('#7a5438', '#a97c54', .9, 1.4, .8, stretch=(3, 3, .5)); tube([(s * (4.95 + .16 * math.sin(z * .7)), -.35, z) for z in np.linspace(-.2, 13.5, 30)], .42, bark, radii=np.linspace(1.2, .75, 30)); tube([(s * (4.9 - t * 2.9), -.4 - t * .3, 9.9 + 2.2 * t ** .7) for t in np.linspace(0, 1, 16)], .2, bark, radii=np.linspace(1.1, .45, 16))
        lf = [leafclump(mat(a, b, .7, 2, trans=.4, emit=.06), seed=i) for i, (a, b) in enumerate((('#5f9a4c', '#9ccb6e'), ('#78ad54', '#b9da82')))]; [obj(lf[i % 2], (s * x, -.6 - .2 * (i % 3), z), q, (i, i * 2, i)) for i, (x, z, q) in enumerate(((4.7, 12.3, 1.0), (3.6, 12.7, .85), (2.6, 12.9, .7), (4.9, 11.2, .7), (1.7, 13.0, .55)))]
    # 床と、丸いラグ
    fw = [wood(a, b, 'y') for a, b in (('#b07d4e', '#d0a070'), ('#a57345', '#c69564'), ('#ba8959', '#d9ac7c'))]; [box(fw[k * 2 % 3], (k * .86, -7, -.1), (.84, 16, .2), bevel=.03) for k in range(-7, 8)]; rug0((0, -5.7, .04), 3.0, ['#6fa9d8', '#fff6e2', '#f6cd5a', '#fff6e2', '#93b85c'])
    # まどの下の、長いたな
    st = wood('#a87449', '#cf9d6e'); box(st, (0, -.55, 3.0), (9.4, 1.45, .2), bevel=.05); [box(st, (x, -.35, 1.5), (.24, 1.0, 3.0), bevel=.05) for x in (-4.4, -1.5, 1.5, 4.4)]; [spot(x, -.7, 3.12) for x in (-2.95, 0, 2.95)]
    for x, c, sd in ((-2.95, '#6fa9d8', 3), (3.3, '#f6cd5a', 5), (2.55, '#93b85c', 6)): yarnball((x, -.45, .46), .46, c, tail=False, seed=sd)
    # 糸まきと、切りかぶの台
    spool((-3.25, -4.5, 0), '#6fa9d8', 1.05, 1.9)
    w = mat('#8d6239', '#b98a58', .85, 2, .6, stretch=(5, 5, .6)); lathe([(0, 0), (1.25, 0), (1.12, .2), (1.02, .8), (1.05, 1.75), (1.0, 1.85), (0, 1.85)], w, (3.25, -4.5, 0), wob=.03, n=60); [ring((3.25, -4.5, 1.87), r, .03, mat('#c99a68', None, .9), 'z') for r in (.25, .5, .75)]; lathe([(0, 1.85), (.98, 1.85), (.98, 1.87), (0, 1.88)], wood('#e0b482', '#f0d0a4'), (3.25, -4.5, 0)); spot(3.25, -4.6, 1.9)
    # つり下げた、木のひこうき（たな）を2つ
    for x, c in ((-3.0, '#6fa9d8'), (3.0, '#f0a878')):
        b = mat(c, None, .6); box(st, (x, -1.6, 6.05), (2.3, 1.15, .14), bevel=.05); [cord([(x + q * 1.0, -1.6, 6.1 + t * 6) for t in np.linspace(0, 1, 60)], .055, ['#fff6e2', c], 1.6) for q in (-1, 1)]; [slab([(x + q * .5, 6.0), (x + q * 1.05, 6.0), (x + q * .78, 5.62)], -2.18, -2.14, mat(k, None, .9), .01) for q, k in ((-1, c), (1, c))]; slab([(x - .28, 6.0), (x + .28, 6.0), (x, 5.6)], -2.19, -2.15, mat('#fff6e2', None, .9), .01); spot(x, -1.7, 6.13)
    # 紙ひこうきと、小さな雲のかざり
    def kami(x, y, z, s, a, c):
        for P, k in ((((-1, 0, .1), (1.1, 0, .5), (-.55, -.7, .3)), c), (((-1, 0, .1), (1.1, 0, .5), (-.55, .7, .3)), c), (((-1, 0, .1), (1.1, 0, .5), (-.75, 0, -.35)), '#cfe1ee')): obj(mesh([Vector(p) for p in P], [(0, 1, 2)], mat(k, None, .8, emit=.1)), (x, y, z), s, (.5, 0, a))
        tube([(x, y, z + .3 * s), (x, y, 13.5)], .012, mat('#fff6e2'))
    kami(-1.5, -1.9, 10.9, .62, .4, '#ffffff'); kami(1.35, -2.4, 10.2, .55, 2.6, '#fff0b8'); kami(.1, -1.5, 11.9, .5, -.3, '#dcecf9')
    # あかりと、小物
    lamp_on((-4.35, -2.9, 9.0), .95, 70, 2.6); lamp_on((4.35, -2.9, 9.2), .9, 65, 2.4); [acorn((x, y, s), s) for x, y, s in ((-2.3, -7.9, .32), (-1.75, -8.2, .25), (3.0, -7.6, .3), (3.5, -7.3, .24))]; group(_books, (3.7, -2.4, 0), .8, (0, 0, -.35)); group(_plant, (-4.2, -2.3, 0), .75)
    lamp((0, -9, 9), 420, '#fff0d4', 3); view(); out('kuma')
HALL = {'meri': h_meri, 'pocha': h_pocha, 'budou': h_budou, 'kuma': h_kuma, 'sea': h_sea, 'wa': h_wa, 'sweet': h_sweet, 'ice': h_ice}
if __name__ == '__main__':
    for k in sys.argv[1:]: SP.clear(); HALL[k]()
