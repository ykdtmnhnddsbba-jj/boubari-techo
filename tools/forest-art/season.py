# 季節の品（節分〜ハロウィン）。 python3 season.py it-kingyo wr-oni rug-momiji …   書き出しは post.py（room / wear）
from ceil import *
from ceil import _bloom, ball, ring, plate, star, heart, disc, soft, pompom
from more import flat as rflat, lay, specs, hatbase
from room import _ribbon
W_ = '#fff8ee'
def m_(c, c2=None, r=.6): return mat(c, c2, r, 3, .12)
def bow(p, c, s=1.): m = yarn(c); [ball(m, (p[0] + d * .17 * s, p[1], p[2]), (.17 * s, .07 * s, .11 * s), (0, d * .35, 0)) for d in (-1, 1)]; ball(m, (p[0], p[1] - .05 * s, p[2]), .065 * s)
def face(x, y, z, s=1., cheek=True):
    k = mat('#2c1c14', None, .3); [ball(k, (x + d * .13 * s, y, z), .032 * s) for d in (-1, 1)]; tube([(x + .06 * s * math.cos(a), y - .01, z - .06 * s + .045 * s * math.sin(a)) for a in np.linspace(math.pi, TAU, 9)], .013 * s, k)
    if cheek: [ball(mat('#f2a08a', None, .9), (x + d * .23 * s, y + .015, z - .06 * s), (.05 * s, .02 * s, .035 * s)) for d in (-1, 1)]
def blossom(p, r=.2, c='#f8c3d0', c2='#e58fa4', y=0):
    m = mat(c, '#fde4ea', .8, 3); [plate([(p[0] + r * q * math.cos(a + d), p[2] + r * q * math.sin(a + d)) for q, d in ((.15, 0), (.7, -.5), (1, -.24), (.82, 0), (1, .24), (.7, .5))], p[1] - .05, p[1], m, .02) for a in ring(5, math.pi / 2)]; ball(mat(c2), (p[0], p[1] - .06, p[2]), r * .2); [ball(mat('#f3c04c'), (p[0] + r * .36 * math.cos(a), p[1] - .075, p[2] + r * .36 * math.sin(a)), r * .07) for a in ring(5, .4)]
def momiji(p, r, c, a=0.): P = [(r * q * math.cos(t + a), r * q * math.sin(t + a)) for k in range(14) for t, q in ((-math.pi / 2 + k * math.pi / 7, .1 if k == 0 else 1. * (.72 if k in (2, 12) else 1) if k % 2 == 0 else .42),)]; plate([(p[0] + x, p[2] + z) for x, z in P], p[1] - .05, p[1], mat(c, None, .85, 2, .15), .02)
# ---- 節分 ----
def w_oni():
    hatbase('#e2574f', '#fff1da', rx=1.12, rz=1.0); g = mat('#f3c04c', '#ffe08a', .4); [lathe([(0, 0), (.24, 0), (.17, .35), (0, .72)], g, (d * .55, -.2, .82), r=(0, d * .35, 0)) for d in (-1, 1)]; [tube([(d * .55 + d * .28 * t + .2 * (1 - t) * math.cos(a) * .9, -.2 - .2 * (1 - t) * abs(math.sin(a)), .9 + .55 * t) for a in np.linspace(math.pi, TAU, 10)], .02, mat('#8a5a2c')) for d in (-1, 1) for t in (.1, .35, .6)]
    h = yarn('#6b4530'); rnd = random.Random(1); [ball(h, (rnd.uniform(-.95, .95) , -1.22 + .25 * abs(rnd.random()), .12 + rnd.uniform(0, .2)), rnd.uniform(.14, .2)) for _ in range(40)]
def s_mame():
    w = wood('#d9b27c', '#efd2a2'); [box(w, p, s, bevel=.02) for p, s in (((0, -.45, .35), (1.2, .1, .7)), ((0, .45, .35), (1.2, .1, .7)), ((-.55, 0, .35), (.1, .9, .7)), ((.55, 0, .35), (.1, .9, .7)), ((0, 0, .05), (1.1, .9, .1)))]
    b = mat('#e3bd78', '#f3d9a0', .7, 5, .1); rnd = random.Random(3); [ball(b, (rnd.uniform(-.42, .42), rnd.uniform(-.33, .33), .62 + .25 * rnd.random() * (1 - abs(rnd.uniform(-1, 1)) * .5)), .105) for _ in range(70)]; [ball(b, p, .1) for p in ((.85, -.5, .1), (.7, -.75, .1), (-.8, -.6, .1))]; r = yarn('#e2574f'); lathe([(0, 0), (.17, .02), (.2, .16), (0, .2)], r, (0, -.52, .35), (1, .3, 1)); face(0, -.6, .47, .55)
# ---- バレンタイン ----
def s_choco():
    r = mat('#d9485f', '#e66c7c', .6, 2, .1); plate([(x * 1.0, .95 + z * .92) for x, z in heart(.95)], -.05, .35, r, .08); plate([(x, .95 + z * .92) for x, z in heart(.8)], -.09, -.02, mat('#fff1e0'), .03); C = ['#6b3f2a', '#8f5a3a', '#f6e0c2', '#e9a2a8']
    for i, (x, z) in enumerate(((-.42, 1.28), (0, 1.12), (.42, 1.28), (-.24, .82), (.24, .82), (0, .48))): c = mat(C[i % 4], None, .35, 3); (ball(c, (x, -.14, z), (.18, .13, .17)) if i % 2 else plate([(x + .17 * a, z + .17 * b) for a, b in heart(1.0)], -.24, -.08, c, .05)); tube([(x - .1 + .2 * q / 11, -.28, z + .035 * math.sin(q * 1.15) + .03 * q / 11) for q in range(12)], .013, mat('#fff4e4' if i % 4 != 2 else '#b06a4a'))
    bow((-.72, -.2, 1.62), '#f6cf62', 1.3)
def f_heartcush(): o = [(x * 1.35, 1.12 + z * 1.2) for x, z in heart(1.)]; plate(o, -.42, .28, yarn('#e9737c'), .32); cord([(x * 1.02, -.12, 1.12 + (z - 1.12) * 1.02) for x, z in o], .06, ['#fff1da', '#f7b3b9'], 1, True); face(0, -.47, 1.15, 1.5); [ball(yarn('#fff1da'), (x, -.44, z), .05) for x, z in ((-.7, 1.6), (.7, 1.6), (-.42, .72), (.42, .72))]
# ---- ひなまつり ----
def s_hina():
    g = mat('#d9ad4a', '#f3d88c', .4, 2, metal=.2); box(wood('#8a3f3a', '#a85650'), (0, .05, .08), (2.5, .9, .16), bevel=.03); plate([(-1.2, .16), (1.2, .16), (1.2, 1.7), (-1.2, 1.7)], .35, .42, g, .02); [tube([(x, .32, .16), (x, .32, 1.7)], .018, mat('#a97c2c')) for x in (-.6, 0, .6)]
    for d, c, c2 in ((-1, '#5b7fae', '#8fb0d6'), (1, '#e58f9c', '#f6c3ca')):
        x = d * .55; lathe([(0, .16), (.5, .16), (.4, .5), (.2, .85), (0, .9)], yarn(c), (x, 0, 0), (1, .65, 1)); lathe([(.17, .84), (.26, .72), (.1, .62)], yarn(c2), (x, -.02, 0)); ball(mat('#fdeedd'), (x, -.05, 1.05), .25); h = mat('#3a2a22', None, .5); ball(h, (x, .04, 1.12), (.27, .24, .25)); face(x, -.29, 1.03, .7); [ball(yarn(c2), (x + q * .33, -.2, .5), (.12, .1, .2), (0, q * .5, 0)) for q in (-1, 1)]
        (box(h, (x, .02, 1.45), (.07, .05, .3), bevel=.01), lathe([(0, 1.32), (.14, 1.32), (.12, 1.42), (0, 1.44)], h, (x, 0, 0))) if d < 0 else (plate([(x + .2 * math.cos(a), 1.36 + .13 * math.sin(a) + (.05 if i % 2 else 0)) for i, a in enumerate(np.linspace(math.pi, 0, 9))] + [(x + .2, 1.3), (x - .2, 1.3)], -.1, -.05, g, .01), lathe([(0, 0), (.02, 0), (.2, .26), (0, .2)], mat('#f3c04c'), (x, -.38, .32), (1, .3, 1)))
    [blossom((x, -.35, .3), .13) for x in (0, )]
def f_bonbori():
    w = wood('#4d3b2c', '#6b5240'); lathe([(0, 0), (.55, 0), (.5, .12), (.12, .2), (.06, .3), (.06, 1.75), (.2, 1.85), (0, 1.88)], w, n=6); lathe([(.3, 1.88), (.44, 2.3), (.3, 2.75)], GLOW('#ffdcb0', '#fff0d6', .5), n=6); lathe([(0, 2.75), (.36, 2.75), (.3, 2.86), (0, 2.9)], w, n=6); [tube([(r * math.cos(a), r * math.sin(a), z) for r, z in ((.31, 1.88), (.45, 2.3), (.31, 2.75))], .025, w) for a in ring(6)]; [blossom((x, -.46, z), .13) for x, z in ((-.08, 2.42), (.12, 2.2))]; bow((0, -.2, 1.72), '#e2574f', 1.4); lamp((0, -1, 2.4), 8)
def s_hishi():
    box(wood('#4d3b2c', '#6b5240'), (0, 0, .06), (1.5, .8, .12), bevel=.02); box(wood('#4d3b2c', '#6b5240'), (0, 0, .2), (.7, .4, .2))
    for i, c in enumerate(('#a9cf8a', '#fffaf2', '#f4a9b8')): plate([(-.72, 0), (0, -.36), (.72, 0), (0, .36)], -.1, .1, mat(c, None, .8, 3, .1), .03).rotation_euler = (-math.pi / 2, 0, 0); o = bpy.context.view_layer.objects.active; [setattr(q, 'location', (0, 0, .42 + i * .22)) for q in list(lib.sc.collection.objects)[-1:]]
    blossom((0, -.42, .62), .16)
# ---- 春 ----
def w_sakurapin(): [blossom(p, r, y=0) for p, r in (((-.25, 0, .15), .75), ((.62, -.1, -.35), .5), ((.5, .05, .62), .38))]; g = mat('#8fb573', '#b9d69a'); [ball(g, (x, .1, z), (.3, .06, .14), (0, a, 0)) for x, z, a in ((-.95, -.5, .7), (.05, -.85, -.2))]
def wa_sakura():
    plain('#f7d9dd', '#f9e1e2'); b = wood('#7a5a48', '#9a7862')
    def f(d):
        for Q in ([(-5, 7.6), (-3.4, 8.0), (-2.0, 7.3), (-.8, 7.5)], [(-3.4, 8.0), (-2.6, 8.7), (-1.6, 8.8)], [(5, 6.2), (3.8, 6.8), (2.4, 6.5), (1.4, 6.9)], [(3.8, 6.8), (3.0, 7.6), (2.2, 7.8)]): tube([(x + d, -.03, z) for x, z in Q], .09, b, radii=np.linspace(1.3, .4, len(Q)).tolist())
        rnd = random.Random(4)
        for x0, z0, x1, z1, n in ((-4.8, 7.6, -.7, 7.5, 17), (-3.2, 8.2, -1.5, 8.8, 9), (4.8, 6.3, 1.4, 6.9, 15), (3.6, 7.0, 2.1, 7.9, 8)): [blossom((x0 + (x1 - x0) * i / (n - 1) + d + rnd.uniform(-.2, .2), -.06 - i % 6 * .09, z0 + (z1 - z0) * i / (n - 1) + rnd.uniform(-.35, .35)), rnd.uniform(.22, .34), '#f4aabd') for i in range(n)]
        for _ in range(34): x, z, a = rnd.uniform(-5, 5), rnd.uniform(1.1, 6.6), rnd.uniform(0, 3); ball(mat('#f8c3d0', '#fde4ea', .8, 3), (x + d, -.03, z), (.11, .02, .07), (0, a, 0))
    tri(f); trim('#f3e2d0', '#fdf3e6'); strip('wall-sakura')
def f_sakura():
    b = wood('#7a5a48', '#9a7862', 'z'); lathe([(0, 0), (.62, 0), (.7, .5), (.62, .55), (0, .5)], mat('#8fb5c4', '#b4d3dc', .6, 3)); tube([(0, 0, .4), (.1, 0, 1.2), (-.08, 0, 2.0), (.05, 0, 2.6)], .16, b, radii=[1.3, 1.1, .9, .6]); [tube([(0, 0, z), (x * .5, -.05, z + .5), (x, -.08, z + .75)], .08, b, radii=[1, .8, .5]) for x, z in ((-.9, 1.5), (.95, 1.7), (-.5, 2.2), (.55, 2.3))]
    m = leafclump(mat('#f6b8c8', '#fde0e8', .8, 2, .1), n=520, size=.16, seed=3); [obj(m, p, s) for p, s in (((0, 0, 3.0), (1.1, .8, .8)), ((-.95, -.05, 2.5), (.75, .6, .6)), ((1.0, -.05, 2.6), (.78, .6, .62)), ((.1, -.2, 2.4), (.7, .5, .5)))]; rnd = random.Random(2); [blossom((x, -.75 + .1 * abs(x), z), .15) for x, z in ((-1.2, 2.5), (-.7, 2.8), (-.2, 3.2), (.4, 2.7), (.9, 3.0), (1.3, 2.5), (-.2, 2.3), (.7, 2.2))]; [ball(mat('#f8c3d0'), (rnd.uniform(-1, 1), rnd.uniform(-.7, .1), .02), (.09, .06, .02)) for _ in range(9)]
def h_sakura():
    hook(); b = wood('#7a5a48', '#9a7862'); tube([(-1.1, 0, -.5), (-.4, 0, -.42), (.4, 0, -.5), (1.1, 0, -.42)], .06, b); [tube([(0, 0, -.18), (x, 0, -.46)], .014, mat(TH)) for x in (-.8, .8)]
    for i, (x, l) in enumerate(((-.95, .7), (-.6, 1.2), (-.2, .85), (.2, 1.45), (.6, .95), (.98, 1.25))): tube([(x, -.02, -.45), (x, -.02, -.5 - l)], .012, mat(TH)); [blossom((x, -.06, -.62 - j * .3), .15 + .03 * ((i + j) % 2), '#f8c3d0' if (i + j) % 3 else '#fff1f0') for j in range(int(l / .3) + 1)]
# ---- こどもの日 ----
def w_kabuto():
    n = mat('#35508c', '#4b6cab', .7, 3, .1); g = mat(*METAL[3], .35, 3, metal=.35); plate([(-1.35, -.35), (1.35, -.35), (0, 1.15)], -.5, .1, n, .06); plate([(-1.45, -.5), (1.45, -.5), (1.25, .05), (-1.25, .05)], -.62, -.45, mat('#e2574f', '#ee7a66', .7), .05); [plate(soft([(d * .15, .1), (d * .5, .35), (d * .85, 1.35), (d * .62, 1.3), (d * .3, .6), (0, .35)], 5), -.72, -.6, g, .04) for d in (-1, 1)]; ball(g, (0, -.72, .18), (.26, .1, .26)); plate(star(5, .16, .07, (0, .18)), -.86, -.8, mat('#fff3d0'), .02); bow((-1.0, -.62, -.5), '#f3c04c', 1.2); bow((1.0, -.62, -.5), '#f3c04c', 1.2)
def koi(x, z, c, c2, s=1.): 
    M = cloth(c, c2, '#fffaf0'); V = []; F = []; I = []; n, k = 26, 14
    for i in range(n + 1):
        t = i / n; r = .24 * (1 - .45 * t) * (1 if t < .86 else 1 + (t - .86) * 5)
        for j in range(k): a = TAU * j / k; V.append((x + s * (t * 1.7), -.1 + s * r * .6 * math.sin(a), z + s * (r * math.cos(a) + .09 * math.sin(t * 5))))
    for i in range(n):
        for j in range(k): F.append((i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j)); I.append(2 if i < 3 else 1 if (i + (j % 2)) % 4 == 0 else 0)
    d = mesh(V, F, M[0], True); [d.materials.append(q) for q in M[1:]]; [setattr(p, 'material_index', q) for p, q in zip(d.polygons, I)]; obj(d); ball(mat('#fffaf0'), (x + .34 * s, -.27 * s, z + .1 * s), .085 * s); ball(mat('#2c1c14'), (x + .33 * s, -.34 * s, z + .1 * s), .045 * s)
def w_koi():
    w = wood('#c99a6c', '#e4c192'); tube([(-1.35, 0, -1.6), (-1.35, 0, 1.6)], .06, w); ball(gold(3), (-1.35, 0, 1.65), .12); [plate([(-1.35 + .28 * math.cos(a) * q, 1.42 + .28 * math.sin(a) * q) for a, q in ((b, 1 if i % 2 == 0 else .3) for i, b in enumerate(ring(12)))], -.1, -.04, mat('#f3c04c'), .02)]
    for z, c, c2, s in ((.95, '#3f4a66', '#6d7ba3', 1.25), (.15, '#e2574f', '#f39a8a', 1.1), (-.58, '#4f97c4', '#96c8e4', .95), (-1.2, '#7fae5c', '#b9d69a', .75)): koi(-1.28, z, c, c2, s)
def s_kashiwa():
    lathe([(0, 0), (.75, 0), (.85, .1), (.8, .12), (0, .06)], mat('#7fa3b8', '#a9c6d4', .3, 2), n=50); g = mat('#6f9a4c', '#93b96a', .7, 3, .2); [(ball(mat('#fffaf2', None, .6), (x, y, z), (.36, .3, .25)), plate(soft([(x - .4, z - .16), (x - .28, z + .06), (x, z + .1), (x + .3, z + .05), (x + .42, z - .14), (x + .2, z - .26), (x - .22, z - .26)], 4), y - .36, y - .3, g, .03), tube([(x - .4, y - .37, z - .13), (x + .4, y - .37, z - .1)], .014, mat('#a9c886'))) for x, y, z in ((-.35, 0, .32), (.37, 0, .32), (0, -.08, .68))]
# ---- つゆ ----
def h_teru():
    hook(); w = mat('#fffaf0', '#ffffff', .9, 3, .15)
    for x, l, r in ((-.62, .45, .85), (.05, .8, 1.), (.72, .3, .8)): z = -.2 - l; tube([(0, 0, -.18), (x, 0, z)], .014, mat(TH)); ball(w, (x, 0, z - .22 * r), .25 * r); lathe([(.1 * r, -.42 * r), (.2 * r, -.6 * r), (.4 * r, -.98 * r), (.36 * r, -.96 * r), (.12 * r, -.55 * r)], w, (x, 0, z), n=40, wob=.02); face(x, -.25 * r, z - .21 * r, .85 * r); bow((x, -.2 * r, z - .47 * r), ['#7fbcd6', '#e9737c', '#f3c04c'][int(x * 2 + 2) % 3], .8 * r)
def s_ajisai():
    lathe([(0, 0), (.34, 0), (.45, .5), (.4, .55), (0, .48)], mat('#fff4e2', '#fffaf0', .5, 3)); rnd = np.random.default_rng(3); C = ['#8fb0e6', '#b3a2e8', '#a9cdf2', '#d3a9e0']; g = mat('#5b9450', '#83b764'); [ball(g, (.55 * math.cos(a), -.1 + .3 * math.sin(a), .6), (.34, .16, .07), (0, .3 * math.cos(a), a)) for a in ring(6, .2)]
    for x, z, r, k in ((-.33, 1.0, .42, 0), (.38, .98, .4, 1), (.02, 1.42, .38, 2)):
        ball(mat(['#8399d6', '#a493dc', '#96b4e4'][k], None, .9), (x, 0, z), r * .97)
        for _ in range(130):
            v = Vector(rnd.normal(size=3)).normalized()
            if v.y < .3: p = Vector((x, 0, z)) + v * r; m = mat(C[(k + int(rnd.integers(0, 2))) % 4], '#eaf0ff', .8, 6); q = v.to_track_quat('Z', 'Y'); [ball(m, p + q @ Vector((.055 * math.cos(a), .055 * math.sin(a), 0)), .05) for a in ring(4, .4)]; ball(mat('#fff6c8'), p + v * .04, .02)
    ball(mat('#c99a6c', '#e4c192'), (.62, -.45, .8), (.12, .08, .12)); ball(mat('#f3dcb0'), (.55, -.45, .7), (.18, .06, .05))
def g_kasa():
    C = [mat(c, None, .4, 3) for c in ('#8fc070', '#a9d48c')]; n = 8; V = [(0, 0, 1.0)]; F = []
    for i in range(n * 4): a = TAU * i / (n * 4); V += [(1.0 * math.cos(a) * .6, .6 * math.sin(a) * .6 , .78), (1.0 * math.cos(a), .6 * math.sin(a), .25 + .07 * abs(math.sin(a * n / 2)))]
    N = n * 4
    for i in range(N): a, b = 1 + 2 * i, 1 + 2 * ((i + 1) % N); F += [(0, a, b), (a, a + 1, b + 1, b)]
    d = mesh(V, F, C[0], True); d.materials.append(C[1]); [setattr(p, 'material_index', (k // 2) // 4 % 2) for k, p in enumerate(d.polygons)]; obj(d).modifiers.new('s', 'SOLIDIFY').thickness = .04; tube([(0, 0, 1.12), (0, 0, -1.0)] + [(.16 - .16 * math.cos(a), 0, -1.0 - .16 * math.sin(a)) for a in np.linspace(.3, math.pi, 8)], .045, wood('#a87a52', '#cc9d6e')); [(ball(C[0], (s * .36, -.42, .98), .2), ball(mat('#fffaf0'), (s * .36, -.58, 1.0), .12), ball(mat('#2c1c14'), (s * .35, -.68, 1.0), .06)) for s in (-1, 1)]
# ---- 七夕・夏 ----
def f_sasa():
    g = wood('#6f9a4c', '#9cc06e', 'z'); lathe([(0, 0), (.5, 0), (.58, .55), (0, .5)], wood('#a87a52', '#cc9d6e', 'z')); P = [(0, 0, .4), (.05, 0, 1.6), (.12, 0, 2.7), (.4, 0, 3.6)]; tube(P, .075, g, radii=[1.2, 1.1, .8, .4]); [ball(g, (x, 0, z), (.105, .105, .03)) for x, z in ((.02, 1.0), (.05, 1.6), (.09, 2.2), (.13, 2.75))]; L = mat('#7fb05c', '#aed388', .6, 3); C = ['#f08a94', '#f6cf62', '#86c5e8', '#b9a3ea', '#fffaf0', '#93d3a2']
    for i, (z, x, dz) in enumerate(((1.3, -.8, .5), (1.6, .9, .45), (2.1, -1.0, .4), (2.4, 1.05, .35), (2.8, -.65, .5), (3.1, 1.0, .25))):
        a = Vector((.05 + z * .03, 0, z)); b = Vector((x, -.1, z + dz)); tube([a, b], .025, g); [ball(L, a.lerp(b, t) + Vector((0, -.05, s * .06)), (.24, .03, .06), (0, s * .6 + (0 if x > 0 else math.pi), 0)) for t in (.45, .7, 1.) for s in (-1, 1)]; [(tube([a.lerp(b, t) + Vector((0, -.08, 0)), a.lerp(b, t) + Vector((0, -.08, -.2))], .01, mat(TH)), plate([(q.x + u, q.z + v) for q in (a.lerp(b, t),) for u, v in ((-.08, -.62), (.08, -.62), (.08, -.2), (-.08, -.2))], -.2, -.17, mat(C[(i * 2 + int(t * 3)) % 6], None, .9), .01)) for t in (.62, .98)]
    plate(star(5, .22, .1, (.42, 3.65)), -.16, -.06, gold(3), .03)
def f_himawari():
    lathe([(0, 0), (.6, 0), (.72, .75), (.64, .8), (0, .7)], mat('#e58a6a', '#eea686', .8, 3, .2)); g = mat('#5b9450', '#83b764'); y = mat('#f6bd2f', '#ffd966', .7, 3); k = mat('#6b4226', '#8f5a34', .9, 14, .6)
    for x, z, r in ((-.55, 2.1, .52), (.55, 1.8, .46), (.05, 2.85, .58)): tube([(x * .2, 0, .7), (x * .7, .05, z * .6), (x, 0, z)], .06, g); [ball(y, (x + r * .85 * math.cos(a), -.12, z + r * .85 * math.sin(a)), (r * .38, .05, r * .17), (0, -a, 0)) for a in ring(16)]; [ball(y, (x + r * .75 * math.cos(a), -.17, z + r * .75 * math.sin(a)), (r * .32, .05, r * .15), (0, -a, 0)) for a in ring(16, .2)]; ball(k, (x, -.2, z), (r * .5, .12, r * .5)); face(x, -.33, z, r * 1.2)
    [ball(g, (x, -.1, z), (.34, .1, .2), (0, a, 0)) for x, z, a in ((-.6, 1.3, .6), (.62, 1.15, -.5), (.4, 2.2, -.7))]
def s_suika():
    lathe([(0, 0), (.8, 0), (.88, .09), (0, .06)], mat('#a9d3e4', '#cfe8f0', .2, 2), n=50); 
    for x, y, a in ((-.32, .05, .12), (.34, -.12, -.1)): P = [(.55 * math.cos(t), .1 + .62 * math.sin(t)) for t in np.linspace(0, math.pi, 24)]; Q = lambda k: [(x + (px * k), .5 + (.42 - pz) * 1.0 * k + (.0)) for px, pz in P]; plate([(x - .55, .22), (x + .55, .22), (x, 1.2)], y - .15, y + .1, mat('#ee5d5f', '#f47f78', .5, 4), .05); box(mat('#fff3dc'), (x, y - .025, .22), (1.14, .27, .07), bevel=.02); box(mat('#5b9450', '#83b764', .5, 9), (x, y - .025, .14), (1.18, .29, .12), bevel=.04); [ball(mat('#3a2418', None, .3), (x + sx, y - .17, z), (.028, .02, .045)) for sx, z in ((-.26, .38), (0, .4), (.26, .38), (-.13, .58), (.13, .58), (0, .78))]
def s_kingyo():
    g = mat('#bfe3f0', '#dff3f9', .08, 1.5, emit=.12); lathe([(0, 0), (.4, 0), (.72, .35), (.7, .75), (.5, 1.0), (0, .95)], g, n=60); tube([(.52 * math.cos(a), .52 * math.sin(a), 1.02) for a in ring(24)], .06, mat('#7fbcd6', None, .2), True); r = mat('#ee5a44', '#f7886a', .5)
    for x, z, s, d in ((-.2, .62, 1, 1), (.26, .38, .8, -1)): ball(r, (x, -.68, z), (.17 * s, .08, .11 * s)); [ball(mat('#f7a08a'), (x + d * .23 * s, -.68, z + q * .06), (.12 * s, .03, .05 * s), (0, -d * q * .5, 0)) for q in (-1, 1)]; ball(mat('#2c1c14'), (x - d * .1 * s, -.76, z + .02), .02)
    [ball(mat('#ffffff', None, .1), p, .03) for p in ((-.38, -.68, .75), (-.35, -.68, .86), (.1, -.74, .52))]; w = mat('#5fa86a', '#8dc88a'); [tube([(.42 + k * .05, -.55, .12), (.4 + k * .1, -.6, .4), (.45 + k * .04, -.58, .62)], .025, w) for k in range(3)]
def fl_beach():
    box(mat('#f3dfae', '#faeccb', .95, 6, .35, bscale=60), (0, -10, -.1), (30, 20.2, .2), bevel=0); rnd = random.Random(7); s = mat('#7cc6d8', '#a6dce6', .2, 2, emit=.1)
    def f(d):
        X = np.linspace(-5, 5, 80); E = lambda x, k=0.: -12.9 + .5 * math.sin(x * 1.2566 + .6) + .18 * math.sin(x * 2.5133 + 2) - k; V = [q for x in X for q in ((x + d, E(x), .03), (x + d, -24, .03))]; obj(mesh(V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(79)], s, True)); wh = mat('#ffffff', None, .8); [tube([(x + d, E(x * 1.0, k), .04) for x in X], r, wh) for k, r in ((0, .16), (.75, .05), (1.7, .035))]
        for i in range(9): x, y = rnd.uniform(-4.8, 4.8), rnd.uniform(-11.5, -1); (flat(soft(star(5, .32, .14), 3), -.08, .02, mat('#f0a07a', '#f7bd98', .9, 6, .4), (x + d, y, .06), .05, i) if i % 3 == 0 else [ball(mat(['#fbd3c4', '#fff1da', '#f3b9c4'][i % 3]), (x + d + .05 * q, y + .1 * abs(q), .06), (.06, .26 - .04 * abs(q), .06), (0, 0, -q * .3)) for q in range(-3, 4)])
        for i in range(60): ball(mat('#e3c88e'), (rnd.uniform(-5, 5) + d, rnd.uniform(-12, -.6), .01), (.05, .05, .03))
    for d in (-10, 0, 10): rnd.seed(7); f(d)
    strip('floor-beach')
def e_sun(): specs(soft([(-.75, .35), (.75, .35), (.72, -.2), (.3, -.5), (-.3, -.5), (-.72, -.2)], 5), '#3a4a6b', ('#5b6f94', .85), .11)
def c_ukiwa():
    for i in range(16): a0 = TAU * i / 16; tube([(1.45 * math.cos(a), .0, 1.45 * math.sin(a)) for a in np.linspace(a0, a0 + TAU / 16 + .01, 7)], .42, mat('#ee6f6f' if i % 4 < 2 else '#fffaf0', None, .3, 3))
def g_fan():
    tube([(0, 0, -1.3), (0, 0, -.3)], .07, wood('#c99a6c', '#e4c192')); plate(disc(.85, (0, .4), k=.92), -.06, .06, mat('#fffaf0', '#fff3df'), .03); [tube([(0, -.075, -.35), (.8 * math.cos(a), -.075, .4 + .74 * math.sin(a))], .008, mat('#e3d0ac')) for a in np.linspace(.1, 3.04, 13)]; ball(mat('#ee5a44'), (-.1, -.09, .48), (.26, .04, .16)); [ball(mat('#f7886a'), (.24, -.09, .48 + q * .1), (.18, .03, .07), (0, -q * .5, 0)) for q in (-1, 1)]; ball(mat('#2c1c14'), (-.25, -.13, .52), .028); [tube([(x, -.09, .08 + .03 * math.sin(x * 9)) for x in np.linspace(-.5, .5, 20)], .02, mat('#7fbcd6'))]
# ---- 秋 ----
def s_dango():
    w = wood('#e4c192', '#f3dcb4'); box(w, (0, 0, .25), (.8, .6, .5), bevel=.03); lathe([(0, -.0), (.12, 0), (0, .01)], mat('#6b4530')); ball(mat('#5a3f2c'), (0, -.3, .27), (.13, .03, .13)); box(w, (0, 0, .55), (1.3, .9, .1), bevel=.03); d = mat('#fffaf0', '#ffffff', .5); [ball(d, (x, y, z), .2) for z, L in ((.78, [(-.38, -.18), (0, -.18), (.38, -.18), (-.38, .2), (0, .2), (.38, .2)]), (1.09, [(-.19, -.05), (.19, -.05), (0, .2)]), (1.38, [(0, 0)])) for x, y in L]
    [(tube([(.6, .2, .6), (.75 + k * .1, .2, 1.3), (.72 + k * .3, .2, 1.85 - k * .1)], .015, mat('#b0a060')), tube([(.72 + k * .3 - .0, .2, 1.8 - k * .1), (.86 + k * .32, .2, 1.72 - k * .14), (.96 + k * .32, .2, 1.45 - k * .14)], .06, yarn('#efdcae'), radii=[.6, 1.2, .3])) for k in range(3)]
def w_acorn():
    lathe([(1.12, -.3), (1.2, .05), (1.02, .55), (.6, .92), (0, 1.05)], mat('#8a5a34', '#a8744a', .9, 3, .3), n=50); m = [yarn('#9a6b45'), yarn('#b98458')]; knitted(dome(1.22, 1.1), 24, 11, m, lambda i, j: (i + j) % 2, .09); knitted(brim(1.3, -.4, .0), 28, 3, [yarn('#7a5033')], r=.09); tube([(0, 0, 1.0), (.05, 0, 1.3), (.2, 0, 1.45)], .1, wood('#7a5033', '#96683f'), radii=[1.2, 1, .8]); ball(mat('#d9783a', '#f0a850'), (.5, -.3, 1.3), (.34, .06, .17), (0, .5, 0))
def r_momiji():
    M = [yarn('#f3e2c4'), yarn('#d9783a'), yarn('#c9503f'), yarn('#e9b04c')]; knitted(rflat(5.3, 5.3), 58, 48, M, lambda i, j: 3 if min(i, 57 - i) < 2 or min(j, 47 - j) < 2 else 0, .075); rnd = random.Random(3)
    for i in range(16): x, y = -2.05 + (i % 6) * .82 + (i // 6) * .3, -1.75 + (i // 6) * 1.75; r = .44; P = [(r * q * math.cos(t), r * q * math.sin(t)) for k in range(14) for t, q in ((-math.pi / 2 + k * math.pi / 7, .1 if k == 0 else (.72 if k in (2, 12) else 1.) if k % 2 == 0 else .42),)]; flat(P, -.06, .02, M[1 + i % 3], (min(2.2, x), y, .2), .03, rnd.uniform(0, 6))
def h_momiji():
    hook(); b = wood('#7a5a48', '#9a7862'); tube([(-1.1, 0, -.45), (-.3, 0, -.55), (.5, 0, -.42), (1.1, 0, -.52)], .055, b); [tube([(0, 0, -.18), (x, 0, -.46)], .014, mat(TH)) for x in (-.8, .8)]; C = ['#d9583a', '#f0a83c', '#c9403f', '#e98a3a', '#f3c65c']
    for i, (x, l) in enumerate(((-.95, .8), (-.55, 1.3), (-.15, .7), (.25, 1.4), (.65, .9), (1.0, 1.2))): tube([(x, 0, -.45), (x, 0, -.45 - l)], .012, mat(TH)); [momiji((x, -.05, -.75 - j * .42), .24, C[(i * 2 + j) % 5], .3 * (-1) ** (i + j)) for j in range(max(1, int(l / .42)))]
    [(ball(mat('#b9783f', '#d89a58', .35), (x, -.05, z), (.09, .09, .13)), ball(yarn('#7a5033'), (x, -.05, z + .09), (.11, .11, .06))) for x, z in ((-.55, -1.92), (.25, -2.02), (1.0, -1.78))]
def s_kuri():
    lathe([(0, 0), (.45, 0), (.72, .3), (.74, .36), (.66, .34), (0, .2)], mat('#c99a5c', '#e4c088', .8, 14, .6), n=50); c = mat('#7a4526', '#96592f', .3, 2); t = mat('#d8b27a'); [(ball(c, (x, y, z), (.25, .2, .22)), lathe([(0, 0), (.1, 0), (0, .16)], c, (x, y, z + .17)), ball(t, (x, y - .02, z - .13), (.2, .18, .1))) for x, y, z in ((-.36, -.1, .48), (.36, -.1, .48), (0, -.25, .52), (0, .1, .8))]; [tube([Vector((.72, -.3, .22)), Vector((.72, -.3, .22)) + Vector(v).normalized() * .3], .018, mat('#a9b85c')) for v in np.random.default_rng(1).normal(size=(90, 3))]; ball(mat('#93a84c'), (.72, -.3, .22), .2)
# ---- ハロウィン ----
def pumpkin(p, s, y=True):
    m = mat('#ee8a35', '#f7a955', .6, 2, .1); [ball(m, (p[0] + .36 * s * math.cos(a), p[1] + .36 * s * math.sin(a), p[2] + .48 * s), (.36 * s, .36 * s, .48 * s)) for a in ring(9, .35)]; tube([(p[0], p[1], p[2] + .85 * s), (p[0] + .04 * s, p[1], p[2] + 1.05 * s), (p[0] + .16 * s, p[1], p[2] + 1.15 * s)], .08 * s, mat('#6f8a45', '#93ad62')); ball(mat('#7fa85c'), (p[0] - .2 * s, p[1] - .15 * s, p[2] + .93 * s), (.24 * s, .12 * s, .06 * s), (0, .3, .4))
def s_kabocha():
    pumpkin((0, 0, 0), 1.15); g = mat('#ffd34f', '#ffe68a', .5, emit=1.2); Y = -.83; [plate([(d * .3 - .13, .6), (d * .3 + .13, .6), (d * .3, .82)], Y - .06, Y + .1, g, .02) for d in (-1, 1)]; plate(soft([(-.4, .42), (-.2, .3), (0, .27), (.2, .3), (.4, .42), (.2, .17), (0, .13), (-.2, .17)], 4), Y - .06, Y + .1, g, .02)
def h_obake():
    hook(); w = mat('#fffaf4', '#ffffff', .9, 3, .1)
    for x, l, s in ((-.65, .3, .9), (.05, .7, 1.05), (.75, .25, .8)):
        z = -.2 - l; tube([(0, 0, -.18), (x, 0, z)], .014, mat(TH)); V = []; n = 40
        for i in range(n):
            a = TAU * i / n
            for t in np.linspace(0, 1, 14): r = .33 * math.sin(min(1, t * 2.2) * math.pi / 2) * (1 + .12 * t); V.append((x + s * r * math.cos(a), s * r * math.sin(a) * .8, z - s * (.95 * t + (.09 * math.sin(a * 5) if t > .95 else 0))))
        obj(mesh(V, [(i * 14 + j, i * 14 + j + 1, (i + 1) % n * 14 + j + 1, (i + 1) % n * 14 + j) for i in range(n) for j in range(13)], w, True)); face(x, -.3 * s, z - .36 * s, 1.0 * s); [ball(w, (x + d * .36 * s, -.1, z - .52 * s), (.12 * s, .08, .07 * s), (0, d * .5, 0)) for d in (-1, 1)]
def w_kabocha():
    m = [yarn('#ee8a35'), yarn('#f3a050')]; [ball(m[k % 2], (.62 * math.sin(a), -.45 * math.cos(a), .32), (.42, .42, .78)) for k, a in enumerate(np.linspace(-1.5, 1.5, 7))]; knitted(brim(1.22, -.42, -.05), 26, 4, [yarn('#6f8a45')], r=.08, rib=True); tube([(0, 0, 1.0), (.06, 0, 1.3), (.25, 0, 1.42)], .12, yarn('#6f8a45')); ball(yarn('#7fa85c'), (-.35, -.35, 1.05), (.36, .12, .14), (0, .3, 0)); g = yarn('#4a3524'); [plate([(d * .38 - .14, .3), (d * .38 + .14, .3), (d * .38, .54)], -.98, -.82, g, .02) for d in (-1, 1)]; tube([(.36 * math.cos(a), -.98, .18 + .16 * math.sin(a)) for a in np.linspace(math.pi + .2, TAU - .2, 14)], .05, g)
def c_bat():
    m = mat('#5a4a86', '#7564a6', .8, 2, .15, sheen=.4); [plate([(d * x, z) for x, z in soft([(.1, .4), (.6, 1.0), (1.2, 1.35), (2.2, 1.15), (2.5, .2), (2.0, .25), (1.75, -.35), (1.3, -.1), (.95, -.7), (.5, -.25), (.1, -.5)], 3)], -.08, .04, m, .05) for d in (-1, 1)]; [tube([(d * .3, -.12, .3), (d * 1.2, -.13, 1.1), (d * x, -.12, z)], .035, mat('#8f7ec0')) for d in (-1, 1) for x, z in ((2.35, .3), (1.7, -.2), (.95, -.55))]
F3 = {'mame': (s_mame, 2.1, 1.3), 'choco': (s_choco, 2.3, 2.1), 'heartcush': (f_heartcush, 3.2, 2.6), 'hina': (s_hina, 2.8, 2.1), 'bonbori': (f_bonbori, 1.5, 3.3), 'hishi': (s_hishi, 1.8, 1.4), 'sakura-tree': (f_sakura, 4.2, 4.2), 'kashiwa': (s_kashiwa, 2, 1.3), 'ajisai': (s_ajisai, 2.2, 2.1), 'sasa': (f_sasa, 3.2, 4.3), 'himawari': (f_himawari, 2.6, 3.8), 'suika': (s_suika, 2.2, 1.5), 'kingyo': (s_kingyo, 1.9, 1.5), 'dango': (s_dango, 2.8, 2.2), 'kuri': (s_kuri, 2.3, 1.4), 'kabocha': (s_kabocha, 2.1, 1.7)}
W3 = {'oni': (w_oni, 3.2, 3.4), 'sakurapin': (w_sakurapin, 3, 2.6), 'kabuto': (w_kabuto, 3.6, 4), 'g-sun': (e_sun, 5, 2), 'ukiwa': (c_ukiwa, 4.4, 4.2), 'kasa': (g_kasa, 2.6, 3.2), 'fan': (g_fan, 2.4, 3.4), 'acornhat': (w_acorn, 3.4, 3.8), 'kabohat': (w_kabocha, 3.4, 3.8), 'bat': (c_bat, 5.6, 3.6)}
FL.update(F3); WL['koinobori'] = (w_koi, 3.7, 4)
for k, (f, w, h) in F3.items(): JOBS['it-' + k] = lambda k=k, f=f, w=w, h=h: sprite('it-' + k, f, w, h, 130 if w < 2.4 else 100)
for k, (f, w, h) in W3.items(): JOBS['wr-' + k] = lambda k=k, f=f, w=w, h=h: onwall('wr-' + k, f, w, h)
for k, f in {'sakura': h_sakura, 'teru': h_teru, 'momiji': h_momiji, 'obake': h_obake}.items(): JOBS['it-hang-' + k] = lambda k=k, f=f: hung('it-hang-' + k, f)
JOBS.update({'it-koinobori': lambda: onwall('it-koinobori', w_koi, 3.7, 4), 'wall-sakura': lambda: (light(), wa_sakura()), 'floor-beach': lambda: (light(), fl_beach()), 'rug-momiji': lambda: lay('rug-momiji', r_momiji)})
if __name__ == '__main__':
    import time
    for k in [k for k in JOBS if k in sys.argv[1:]]:
        t = time.time()
        try: JOBS[k](); print(k, round(time.time() - t, 1), flush=True)
        except Exception: import traceback; traceback.print_exc(); print('NG', k, flush=True)
