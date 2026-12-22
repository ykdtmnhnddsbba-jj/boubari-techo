# 天井まわりと窓。 天井 ceil-* ／ ライト it-light-* ／ つるす物 it-hang-* ／ 窓わく win-* ／ カーテン cur-*
#  python3 ceil.py ceil-star it-light-moon win-heart …   書き出しは post.py room（room.py と同じ）
# 天井は、ゆかと同じように「上から見た板」として描き、post.py で上下をひっくり返す（絵の下のはしが、壁とのさかい）。
# 窓わくとカーテンは、大きさをそろえて切り抜かずに出すので、どの組み合わせでもずれない（WINW×WINH、CURW×CURH）。
from more import *
from more import _bloom, ball, ring, plate, star, heart, disc, soft, pompom
import json
CW, CH = 10.0, 3.1; CT = math.radians(46); CS, CC = math.sin(CT), math.cos(CT); CD = CH / CS + .5       # 天井の絵の大きさ、見上げる角度、奥行き
def cstrip(name, w=1000):
    c = (0, -CH / 2 / CS, 0); camera((0, c[1] - 40 * CC, 40 * CS), c, 50, ortho=CW); lib.sc.camera.data.clip_end = 200; render(name, w, round(w * CH / CW), True)
def cbase(c, c2=None): box(mat(c, c2 or c, .95, 1.2, .1, bscale=40), (0, -CD / 2, -.12), (30, CD + 2, .2), bevel=0)
def edge(c, c2, w=None):
    """壁とのさかいの、ふちどりの木"""
    m = w or wood(c, c2); box(m, (0, -.06, .1), (30, .34, .3), bevel=.06); box(m, (0, -.3, .02), (30, .14, .14), bevel=.04)
def flat(o, y0, y1, m, p, b=.03, a=0): o = plate(o, y0, y1, m, b); o.rotation_euler = (-math.pi / 2, 0, a); o.location = p; return o
def tri(f): [f(d) for d in (-10, 0, 10)]
# ---- 天井 ----
def c_wood():
    cbase('#b08b62'); ms = [wood(a, b) for a, b in (('#ecd3a8', '#f8e8c8'), ('#e6caa0', '#f3dfba'), ('#f0dab4', '#fbeed4'))]; w = wood('#a87a52', '#c99a6c', 'y')
    for j in range(9):
        for k in range(-4, 5): box(ms[(j * 2 + k % 2) % 3], (k * 5 + j * 3 % 5, -.35 - j * .55, -.1), (4.97, .52, .2), bevel=.03)
    for x in np.arange(-13.75, 15, 2.5): box(w, (x, -CD / 2, .1), (.3, CD + 1, .3), bevel=.06)
    edge('#8a6040', '#ab7d54')
def c_beam():
    cbase('#a5835a')
    for k in range(-30, 30): box(wood('#e6cfa8' if k % 2 else '#dcc199', '#f3e2c2', 'y'), (k / 2 + .25, -CD / 2, -.1), (.49, CD + 1, .2), bevel=.02)
    w = wood('#7a5033', '#a87650', 'y')
    for x in range(-15, 16, 2): box(w, (x, -CD / 2, .2), (.46, CD + 1, .5), bevel=.09)
    box(wood('#7a5033', '#a87650'), (0, -2.3, .16), (30, .34, .4), bevel=.08); edge('#6b4530', '#8f6242')
def c_white():
    cbase('#f3e6cf', '#f8efdd'); w = wood('#fbf3e3', '#fffaf0'); g = mat('#e9c88a', None, .5)
    for x in np.arange(-15, 15.1, 1.25): box(w, (x, -CD / 2, .08), (.2, CD + 1, .26), bevel=.05)
    for y in np.arange(-.05, -CD - .5, -1.25): box(w, (0, y, .065), (30, .2, .26), bevel=.05)
    for i in range(-12, 12):
        for j in range(3): x, y = i * 1.25 + .625, -.675 - j * 1.25; lathe([(0, .1), (.12, .1), (.2, .04), (.3, .03), (.32, 0)], w, (x, y, 0), n=24); [ball(mat('#f0dcb6'), (x + .22 * math.cos(a), y + .22 * math.sin(a), .04), (.09, .09, .05)) for a in ring(6)]; ball(g, (x, y, .1), .07)
    edge('#f6ead4', '#fffaf0')
def c_check():
    a, b, c = (mat(x, None, .95, 3, .2, bscale=60) for x in ('#fff6e6', '#f2b9b4', '#dd8385'))
    for i in range(-30, 30):
        for j in range(10): box((a, b, c)[i % 2 + j % 2], (i / 2 + .25, -.2 - j * .5, -.1), (.5, .5, .2), bevel=0)
    st = mat('#fffdf6'); [ball(st, (x, -.45 - j, .01), (.05, .018, .02)) for j in range(5) for x in np.arange(-5, 5, .166)]
    edge('#fbf0dc', '#fff8ea')
def c_flower():
    cbase('#cfe0c4', '#dbe9cf'); C = ['#e58f94', '#fff3df', '#f0b565', '#b9a3dd']; g = mat('#7fa566', '#9cbf7e')
    def f(d):
        for i in range(8):
            for j in range(4):
                x, y = -5 + i * 1.25 + (j % 2) * .625 + .2 + d, -.65 - j * .95; m = yarn(C[(i + j * 2) % 4 if d == 0 or 1 else 0]); q = .8 + (i * 7 + j * 3) % 3 * .12
                [ball(m, (x + .19 * q * math.cos(a), y + .19 * q * math.sin(a), .04), (.13 * q, .13 * q, .06)) for a in ring(5, i + j)]; ball(yarn('#f3c04c'), (x, y, .09), .09 * q)
                [ball(g, (x + .42 * math.cos(a), y + .42 * math.sin(a), .01), (.16, .06, .03), (0, 0, a)) for a in (i + .5, i + 3.4)]
    tri(f); edge('#fbf0dc', '#fff8ea')
def c_cloud():
    cbase('#9ccbe0', '#b4dbe8'); m = [yarn('#ffffff'), yarn('#f6f2ff')]; rnd = random.Random(3); P = [(-3.9, -1.1, 1.0), (-1.3, -2.4, 1.1), (1.0, -.95, .9), (3.2, -2.1, 1.15), (4.6, -.9, .6), (-4.6, -3.0, .7), (-2.3, -.75, .5), (1.2, -3.3, .8)]
    sh = [[(rnd.uniform(-.75, .75), rnd.uniform(-.2, .2), rnd.uniform(.22, .36)) for _ in range(7)] for _ in P]
    tri(lambda d: [[ball(m[i % 2], (x + d + a * s, y + b * s, .05), (r * s, r * s, .2 * s)) for a, b, r in sh[i] + [(0, .06, .42)]] for i, (x, y, s) in enumerate(P)])
    y = yarn('#fff1c9'); tri(lambda d: [flat(star(5, .14, .065), -.03, .03, y, (x + d, q, .03), .02, x) for x, q in ((-2.9, -2.6), (-.2, -1.2), (2.2, -2.9), (.3, -2.4), (4.2, -3.2), (-4.9, -1.8))]); edge('#f3e7d0', '#fffaf0')
def c_star():
    cbase('#27306b', '#34408a'); g = mat('#ffd76a', '#ffe9a6', .4, 3, emit=.5); w = mat('#fff6d8', None, .5, emit=.8); rnd = random.Random(8); S = [(rnd.uniform(-5, 5), rnd.uniform(-3.7, -.55), rnd.uniform(.09, .24), rnd.uniform(0, 6)) for _ in range(26)]; D = [(rnd.uniform(-5, 5), rnd.uniform(-3.9, -.5), rnd.uniform(.018, .04)) for _ in range(120)]
    def f(d):
        [flat(star(5, r, r * .45), -.04, .02, g, (x + d, y, .03), .02, a) for x, y, r, a in S if abs(x - 2.6) + abs(y + 1.7) > 1.0]; [ball(w, (x + d, y, .01), r) for x, y, r in D]
        flat([(.62 * math.cos(a), .62 * math.sin(a)) for a in np.linspace(.75, 5.53, 30)] + [(.2 + .47 * math.cos(a), .47 * math.sin(a)) for a in np.linspace(5.2, 1.08, 24)], -.06, .02, g, (2.6 + d, -1.7, .03), .03, .5)
        L = [(-4.1, -1.2), (-3.4, -1.9), (-2.6, -1.6), (-1.9, -2.3), (-1.2, -2.1), (-.9, -2.9)]; tube([(x + d, y, .02) for x, y in L], .014, w); [ball(w, (x + d, y, .03), .06) for x, y in L]
    tri(f); edge('#4d3b6e', '#6d5894')
def c_knit():
    M = [yarn('#f3e2c4'), yarn('#d9828a'), yarn('#7fa3a0')]; cbase('#e6d2ae')
    def col(i, j): k = j % 13; return 1 if k in (3,) or k == 4 and i % 4 != 1 or k == 5 and i % 4 == 3 else 2 if k == 9 and i % 2 else 0
    L = knitted(lambda u, v: (u * 30 - 15, -CD - .3 + v * (CD + .2), 0), 300, 30, M, col, .042); edge('#9a6b45', '#bf8f62')
def c_leaf():
    cbase('#4f7f46', '#6d9d58'); g = [mat(a, b, .7, 2, .15) for a, b in (('#6fa656', '#9cc873'), ('#84b763', '#b4d987'), ('#5b9450', '#83b764'), ('#a3c96a', '#cbe391'))]; rnd = random.Random(5)
    P = [(rnd.uniform(-5, 5), rnd.uniform(-CD - .2, -.35), rnd.uniform(0, 6.28), rnd.uniform(.26, .44), rnd.randrange(4), rnd.uniform(-.5, .5), rnd.uniform(0, .25)) for _ in range(330)]
    tri(lambda d: [ball(g[k], (x + d, y, z), (s, s * .5, .05), (t, t * .6, a)) for x, y, a, s, k, t, z in P]); r = mat('#e2566a', None, .3); tri(lambda d: [ball(r, (x + d + dx, y, .36), .09) for x, y, *_ in P[::22] for dx in (-.08, .1)])
    [cord([(x, -.35 + .12 * math.sin(x * 1.2566 * 2 + k), .3) for x in np.linspace(-15, 15, 240)], .06, ['#7a5033', '#a87650'], 1) for k in (0, 3.1)]; edge('#7a5033', '#96683f')
def c_tent():
    A, B = (mat(c, c2, .95, 2, .2, bscale=60) for c, c2 in (('#e58a86', '#eba09a'), ('#fff4df', '#fffaf0')))
    for k in range(-15, 15): x = k + .5; V = [(x + (i / 8 - .5), y, .16 * math.cos((i / 8 - .5) * math.pi)) for i in range(9) for y in (.1, -CD - .6)]; obj(mesh(V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(8)], (A, B)[k % 2], True))
    for k in range(-15, 16): cord([(k, .1, .02), (k, -CD - .6, .02)], .04, ['#eec05c', '#fff1da'], 3)
    for k in range(-15, 15): flat([(.5 * math.cos(a), -.36 * math.sin(a)) for a in np.linspace(0, math.pi, 16)], -.06, .0, (B, A)[k % 2], (k + .5, -.1, .24), .03); ball(yarn('#eec05c'), (k + .5, -.52, .3), .09)
    box(yarn('#eec05c'), (0, -.02, .28), (30, .2, .12), bevel=.04)
def c_glass():
    C = [mat(c, c2, .15, 2, emit=.35) for c, c2 in (('#e8808a', '#f6b0b2'), ('#7cc0d8', '#b2e0ea'), ('#f3c65c', '#ffe59a'), ('#8dc07a', '#bfe0a4'), ('#b79be0', '#d9c6f3'), ('#f7e7c6', '#fffaf0'))]; ld = mat('#5b4632', '#7a6044', .4, metal=.4); cbase('#5b4632')
    for i in range(-6, 6):
        x = i * 2.5 + 1.25
        for y0 in (-1.35, -3.85):
            for q in range(8): a0, a1 = q * TAU / 8, (q + 1) * TAU / 8; P = [(0, 0)] + [(.95 * math.cos(a), .95 * math.sin(a)) for a in np.linspace(a0, a1, 7)]; flat(P, -.02, .02, C[q % 4 if i % 2 else (q + 2) % 5], (x, y0, .0), 0); tube([(x, y0, .03), (x + .95 * math.cos(a0), y0 + .95 * math.sin(a0), .03)], .03, ld)
            tube([(x + .95 * math.cos(a), y0 + .95 * math.sin(a), .03) for a in ring(40)], .045, ld, True); ball(C[2], (x, y0, .05), (.2, .2, .07)); tube([(x + .2 * math.cos(a), y0 + .2 * math.sin(a), .06) for a in ring(20)], .03, ld, True)
            for sx in (-1, 1):
                for sy in (-1, 1): flat([(sx * 1.25, sy * 1.25), (sx * .95 * .15, sy * 1.25)] + [(sx * 1.0 * math.sin(t), sy * 1.0 * math.cos(t)) for t in np.linspace(.15, math.pi / 2 - .15, 8)] + [(sx * 1.25, sy * .15)], -.02, .02, C[5 if sx * sy > 0 else 1], (x, y0, -.01), 0)
        tube([(x - 1.25, .1, .04), (x - 1.25, -CD - 1, .04)], .06, ld)
    [tube([(-15, y, .04), (15, y, .04)], .06, ld) for y in (-.1, -2.6)]; edge('#7a5033', '#96683f')
def c_lace():
    cbase('#c9a9c9', '#d3b7d3'); w = yarn('#fffaf0')
    def f(d):
        for i in range(4):
            for j in range(2):
                x, y = -5 + i * 2.5 + (1.25 if j else 0) + .6 + d, -1.25 - j * 1.75
                for r in (.2, .5, .86): tube([(x + r * math.cos(a), y + r * math.sin(a), .02) for a in ring(40)], .035, w, True)
                [tube([(x + .2 * math.cos(a), y + .2 * math.sin(a), .02), (x + .5 * math.cos(a), y + .5 * math.sin(a), .02)], .025, w) for a in ring(12)]; [tube([(x + .5 * math.cos(a + q), y + .5 * math.sin(a + q), .02), (x + .72 * math.cos(a), y + .72 * math.sin(a), .03), (x + .86 * math.cos(a - q), y + .86 * math.sin(a - q), .02)], .025, w) for a in ring(12) for q in (-.2, .2)]
                [tube([(x + .86 * math.cos(a) + .13 * math.cos(b), y + .86 * math.sin(a) + .13 * math.sin(b), .02) for b in np.linspace(a - 1.6, a + 1.6, 8)], .028, w) for a in ring(16)]; ball(w, (x, y, .03), .09)
    tri(f); [tube([(x + .3125 + .3125 * math.cos(a), -.3 - .24 * math.sin(a), .04) for a in np.linspace(0, math.pi, 10)], .035, w) for x in np.arange(-10, 10, .625)]; edge('#fbf0dc', '#fff8ea')
CE = {'wood': c_wood, 'beam': c_beam, 'white': c_white, 'check': c_check, 'flower': c_flower, 'cloud': c_cloud, 'star': c_star, 'knit': c_knit, 'leaf': c_leaf, 'tent': c_tent, 'glass': c_glass, 'lace': c_lace}
for k, f in CE.items(): JOBS['ceil-' + k] = lambda k=k, f=f: (light(.6, 2.1), f(), cstrip('ceil-' + k))
# ---- つるす物（z=0 が天井。下へ） ----
def cap(m=None): lathe([(0, 0), (.3, 0), (.28, -.09), (.08, -.16), (0, -.16)], m or wood('#8a5d3c', '#ad7c52'), n=30)
def wire(z, x=0, z0=-.1, c='#6b5140', r=.022): tube([(x, 0, z0), (x, 0, z)], r, mat(c))
GLOW = lambda c, c2, e=1.6: mat(c, c2, .5, 1.5, emit=e)
def bulb(z, r=.17, e=3): ball(GLOW('#fff1b8', '#fff8dc', e), (0, 0, z), r); lamp((0, -.8, z - .3), 14)
def l_wood():
    cap(); wire(-.75); w = mat('#c08a56', '#d6a570', .6, 2, .05); lathe([(0, -.7), (.12, -.7), (.16, -.82), (.55, -1.15), (.78, -1.5), (.72, -1.5), (.5, -1.2), (0, -.95)], w, n=50); tube([(.77 * math.cos(a), .77 * math.sin(a), -1.5) for a in ring(40)], .035, wood('#8a5d3c', '#ad7c52'), True); bulb(-1.5, .24)
def l_yarn():
    cap(); wire(-.6); g = GLOW('#ffc765', '#ffdc92', .6); ball(g, (0, 0, -1.2), .56); rnd = np.random.default_rng(4); m = [yarn('#f6d9a0'), yarn('#fff1da'), yarn('#eeb79a')]
    for i in range(22): n = Vector(rnd.normal(size=3)).normalized(); q = n.to_track_quat('Z', 'Y'); r = rnd.uniform(.5, .62); h = math.sqrt(max(0, .62 ** 2 - r * r)) * rnd.choice([-1, 1]); tube([Vector((0, 0, -1.2)) + q @ Vector((r * math.cos(a), r * math.sin(a), h)) for a in ring(48)], .035, m[i % 3], True)
    lamp((0, -1.2, -1.3), 14)
def l_lantern():
    cap(); wire(-.62); lantern((0, 0, -2.0), 1.75, 1.8); lamp((0, -1, -1.4), 10)
def l_star():
    cap(); wire(-.6); g = GLOW('#ffc848', '#ffdc78', .5); plate(star(5, .82, .4, (0, -1.3)), -.22, .1, g, .14); e = mat('#e2a43c', '#f3c65c', .4); P = star(5, .84, .41, (0, -1.3)); tube([(x, -.1, z) for x, z in P], .04, e, True); [ball(mat('#fffbe0', None, emit=2), (x * .5, -.26, -1.3 + (z + 1.3) * .5), .05) for x, z in P[::2]]; lamp((0, -1.2, -1.4), 12)
    [(tube([(x, -.05, -1.75), (x, -.05, z)], .015, e), plate(star(5, .15, .07, (x, z - .1)), -.1, 0, g, .03)) for x, z in ((-.45, -2.1), (.45, -2.25))]
def l_moon():
    cap(); [tube([(0, 0, -.1), (x, 0, z)], .018, mat('#c89a4a')) for x, z in ((-.05, -.55), )]; g = GLOW('#ffd35c', '#ffe48c', .45); O = [(.78 * math.cos(a), -1.3 + .78 * math.sin(a)) for a in np.linspace(.703, 5.58, 40)] + [(.27 + .6 * math.cos(a), -1.3 + .6 * math.sin(a)) for a in np.linspace(5.285, .998, 34)]; plate(O, -.24, .1, g, .13); d = mat('#7a5a34')
    tube([(-.52 + .1 * math.cos(a), -.3, -1.2 + .1 * math.sin(a)) for a in np.linspace(math.pi, TAU, 10)], .018, d); tube([(-.42 + .09 * math.cos(a), -.3, -1.45 + .06 * math.sin(a)) for a in np.linspace(math.pi, TAU, 8)], .015, d); ball(mat('#f2a08a', None, .8), (-.6, -.24, -1.4), (.1, .04, .07))
    tube([(.2, 0, -.62), (.3, 0, -1.1)], .014, d); plate(star(5, .26, .12, (.32, -1.3)), -.14, .02, GLOW('#fff2b4', '#fffbe0', 1.6), .05); lamp((0, -1.2, -1.4), 11)
def l_bell():
    g = mat('#5f9a50', '#8fc070'); cap(g); w = GLOW('#ffe6b4', '#fff3d6', .32); tube([(0, 0, -.1), (.1, 0, -.6), (-.05, 0, -1.1), (.05, 0, -1.5)], .045, g)
    for x, z, s in ((-.62, -1.0, .85), (.62, -.95, .85), (-.33, -1.65, .95), (.42, -1.7, .9)): tube([(0, 0, z + .5), (x * .6, 0, z + .52), (x, 0, z + .3)], .03, g); lathe([(0, .32), (.16, .28), (.27, .08), (.27, -.12), (.36, -.24), (.3, -.22), (.2, -.1), (0, .1)], w, (x, 0, z), s, n=36); [ball(w, (x + .3 * s * math.cos(a), .3 * s * math.sin(a), z - .22 * s), (.1 * s, .1 * s, .07 * s)) for a in ring(6, .5)]; ball(GLOW('#ffd97a', '#ffe9a8', 2.5), (x, 0, z - .22 * s), .08)
    [ball(g, (s * .42, .1, -.45), (.4, .05, .14), (0, s * .5, 0)) for s in (-1, 1)]; lamp((0, -1.2, -1.5), 12)
def l_mush():
    cap(); wire(-.6); r = GLOW('#e2574f', '#ee7a66', .35); lathe([(0, -.55), (.3, -.6), (.68, -.9), (.88, -1.3), (.84, -1.42), (.6, -1.36), (0, -1.25)], r, n=50); w = GLOW('#fff4dc', '#fffaf0', .7); [ball(w, (.62 * math.cos(a) * q, -.6 * abs(math.sin(a)) * q - .1, z), (.13 * s, .08, .11 * s)) for a, z, q, s in ((-1.2, -1.02, .95, 1.1), (-2.2, -1.1, 1.1, .95), (-.4, -1.12, 1.15, .9), (-1.65, -.75, .55, .8), (-1.75, -1.3, 1.3, .8))]
    lathe([(0, -1.25), (.25, -1.3), (.22, -1.75), (.27, -2.0), (.2, -2.06), (0, -2.06)], GLOW('#ffd894', '#ffe7b8', .45), n=36); lamp((0, -1.3, -1.9), 14)
def l_lace():
    cap(); wire(-.65); g = GLOW('#f7c987', '#fbd9a4', .35); S = lambda t: (.2 + .68 * math.sin(t * 1.35), -.65 - .85 * t); lathe([(S(t)[0] * .96, S(t)[1]) for t in np.linspace(0, 1, 16)], g, n=50); w = yarn('#fffaf0')
    for t in (0, .3, .62, 1): r, z = S(t); tube([(r * math.cos(a), r * math.sin(a), z) for a in ring(60)], .03, w, True)
    for t0, t1 in ((0, .3), (.3, .62), (.62, 1)):
        for k in range(20): (a, b), (c, d) = S(t0), S(t1); [tube([(a * math.cos(q * .314), a * math.sin(q * .314), b), (c * math.cos((q + s) * .314), c * math.sin((q + s) * .314), d)], .017, w) for q in (k,) for s in (-.5, .5)]
    r, z = S(1); [tube([(r * math.cos(a + q * .13) * 1.0, r * math.sin(a + q * .13), z - .15 * math.cos(q * math.pi / 2)) for q in np.linspace(-1, 1, 9)], .025, w) for a in ring(24)]; bulb(-1.5, .2)
def l_chande():
    g = mat(*METAL[3], .3, 3, metal=.5); cap(g); [tube([(.05 * math.cos(a), 0, z + .07 * math.sin(a)) for a in ring(12)], .018, g, True) for z in np.arange(-.25, -.6, -.11)]; lathe([(0, -.55), (.08, -.6), (.06, -.8), (.2, -.95), (.24, -1.1), (.12, -1.3), (.07, -1.5), (.13, -1.6), (0, -1.75)], g, n=36); ice = mat('#d8f0f8', '#ffffff', .05, 2, emit=.25)
    for i, a in enumerate(ring(6, .3)):
        c, s = math.cos(a), math.sin(a) * .6; tube([(.15 * c, .15 * s, -1.1), (.5 * c, .5 * s, -1.42), (.9 * c, .9 * s, -1.35), (1.05 * c, 1.05 * s, -1.05)], .04, g); lathe([(0, 0), (.15, .03), (.17, .08), (0, .06)], g, (1.05 * c, 1.05 * s, -1.05), n=20); lathe([(0, 0), (.07, 0), (.07, .28), (0, .3)], mat('#fff8e6'), (1.05 * c, 1.05 * s, -.98), n=16); lathe([(0, 0), (.055, .07), (.03, .17), (0, .26)], GLOW('#ffdf90', '#fff3c4', 3.5), (1.05 * c, 1.05 * s, -.68), n=14); [ball(ice, (r * c, r * s, z), (.06, .06, .1)) for r, z in ((1.05, -1.22), (.7, -1.55), (.42, -1.55))]
        b = a + TAU / 12; tube([(math.cos(a + t * TAU / 6) * (.95 - .12 * math.sin(t * math.pi)), .6 * math.sin(a + t * TAU / 6) * (.95 - .12 * math.sin(t * math.pi)), -1.12 - .22 * math.sin(t * math.pi)) for t in np.linspace(0, 1, 12)], .02, ice)
    ball(ice, (0, 0, -1.86), (.1, .1, .14)); lamp((0, -1.5, -1.2), 16)
def l_cloud():
    cap(); [wire(-.8, x) for x in (-.3, .3)]; w = GLOW('#ffecc8', '#fff4e0', .28); [ball(w, (x, y, z), r) for x, y, z, r in ((0, 0, -1.05, .5), (-.5, 0, -1.2, .36), (.5, 0, -1.18, .4), (-.85, 0, -1.3, .22), (.88, 0, -1.3, .24), (.15, -.2, -1.25, .36), (-.25, -.2, -1.28, .32))]; [(tube([(x, 0, -1.45), (x, 0, z)], .013, mat('#c9a86a')), ball(GLOW(c, None, .9), (x, 0, z), (.09, .06, .13))) for x, z, c in ((-.55, -1.85, '#8fd0ea'), (-.1, -2.05, '#ffe28a'), (.4, -1.9, '#8fd0ea'))]; lamp((0, -1.2, -1.6), 12)
def l_paper():
    cap(wood('#4d3b2c', '#6b5240')); wire(-.55); b = wood('#4d3b2c', '#6b5240'); g = GLOW('#fbdca0', '#ffeac2', .4); R = lambda t: .32 + .42 * math.sin(t * math.pi); lathe([(R(t), -.62 - 1.25 * t) for t in np.linspace(0, 1, 30)], g, n=50); [tube([(R(t) * 1.01 * math.cos(a), R(t) * 1.01 * math.sin(a), -.62 - 1.25 * t) for a in ring(50)], .012, mat('#d8b98a'), True) for t in np.linspace(.08, .92, 10)]; [lathe([(0, z), (.36, z), (.36, z - .09), (0, z - .09)], b, n=40) for z in (-.55, -1.84)]
    p = yarn('#e2808a'); [ball(p, (.0 + .16 * math.cos(a), -.74, -1.2 + .16 * math.sin(a)), (.1, .04, .1)) for a in ring(5, .3)]; ball(yarn('#f3c04c'), (0, -.77, -1.2), .07); tube([(0, 0, -1.9), (0, 0, -2.2)], .03, p); lathe([(0, 0), (.06, 0), (.1, -.3), (0, -.3)], p, (0, 0, -2.18)); lamp((0, -1.3, -1.4), 12)
LT = {'wood': l_wood, 'yarn': l_yarn, 'lantern': l_lantern, 'star': l_star, 'moon': l_moon, 'bell': l_bell, 'mush': l_mush, 'lace': l_lace, 'chande': l_chande, 'cloud': l_cloud, 'paper': l_paper}
TH = '#d8c39a'
def hook(): ball(mat('#8a6040'), (0, 0, -.05), (.14, .14, .08)); tube([(.05 * math.cos(a), 0, -.15 + .05 * math.sin(a)) for a in ring(14)], .018, mat('#8a6040'), True)
def mobile(L, bar='#a87a52', z=-.55, w=1.0):
    """よこ棒につるす。L=[(よこ, 長さ, 形)]"""
    hook(); tube([(0, 0, -.18), (-w * .95, 0, z)], .014, mat(TH)); tube([(0, 0, -.18), (w * .95, 0, z)], .014, mat(TH)); tube([(-w, 0, z), (w, 0, z)], .05, wood(bar, '#cc9d6e')); [ball(mat('#eec05c'), (s * w, 0, z), .075) for s in (-1, 1)]
    for x, l, f in L: tube([(x, -.02, z), (x, -.02, z - l)], .013, mat(TH)); f(x, z - l)
def h_star():
    S = lambda c, r: lambda x, z: plate(star(5, r, r * .47, (x, z - r)), -.1, .03, yarn(c), .05); mobile([(-.85, .35, S('#f3c04c', .25)), (-.42, .85, S('#e58f94', .22)), (0, .25, S('#fff1da', .27)), (.42, 1.0, S('#8fc3cf', .22)), (.85, .5, S('#f3c04c', .25))])
def _bird(c, c2, s=1):
    def f(x, z): m = yarn(c); w = yarn(c2); ball(m, (x, -.05, z - .2 * s), (.27 * s, .2 * s, .2 * s)); ball(m, (x - .2 * s, -.08, z - .07 * s), .15 * s); ball(w, (x + .06 * s, -.24 * s, z - .2 * s), (.17 * s, .05, .11 * s), (0, .3, 0)); ball(w, (x + .33 * s, 0, z - .16 * s), (.16 * s, .05, .06 * s), (0, -.4, 0)); lathe([(0, 0), (.035 * s, 0), (0, .1 * s)], mat('#f0a84f'), (x - .33 * s, -.08, z - .07 * s), r=(0, -math.pi / 2, 0)); ball(mat('#2c1c14'), (x - .24 * s, -.22 * s, z - .04 * s), .024 * s)
    return f
def h_bird(): mobile([(-.8, .45, _bird('#7fbcd6', '#cfe8f0')), (0, .95, _bird('#e9a2a8', '#fff1da')), (.8, .3, _bird('#f0c765', '#fff3d2'))])
def h_yarn():
    hook()
    for x, z, c, s in ((-.55, -.85, '#cf5a6e', 1), (0, -1.45, '#eec05c', 2), (.55, -.7, '#4f9a98', 3), (.35, -1.95, '#b9a3dd', 4)): tube([(0, 0, -.18), (x * .8, 0, z * .5), (x, 0, z)], .022, yarn(c)); yarnball((x, 0, z - .24), .27, c, tail=False, seed=s, turns=5, groups=5)
def h_pom():
    hook()
    for x, z, c, r in ((-.5, -.75, '#f2a6b0', .25), (0, -1.05, '#fff3df', .3), (.5, -.7, '#8fc3cf', .25), (-.32, -1.6, '#f7d27a', .24), (.36, -1.65, '#b9a3dd', .26)): tube([(0, 0, -.18), (x * .7, 0, z * .45), (x, 0, z)], .018, mat(TH)); pompom((x, 0, z - .1), r, c, 130, int(z * 100) % 97)
def h_plant():
    hook(); w = yarn('#f2e2c2'); P = .52
    for a in ring(4, .75): tube([(0, 0, -.2), (.12 * math.cos(a), .12 * math.sin(a), -.5), (P * math.cos(a), P * math.sin(a), -1.15), (.42 * math.cos(a), .42 * math.sin(a), -1.6), (0, 0, -1.8)], .03, w)
    ball(w, (0, 0, -.45), .07); lathe([(0, -1.68), (.3, -1.68), (.44, -1.2), (.5, -1.16), (.46, -1.1), (0, -1.14)], mat('#d98a68', '#e6a484', .8, 3, .2), n=44); [tube([(0, 0, -1.75), (dx, dy, -2.2)], .02, w, res=1) for dx, dy in ((-.1, 0), (-.05, .03), (0, -.03), (.05, .02), (.1, 0))]; ball(w, (0, 0, -1.8), .08)
    g = [mat('#6fa656', '#9cc873'), mat('#5b9450', '#83b764')]; rnd = random.Random(2)
    for i in range(11): a = i * .571; l = rnd.uniform(.35, .95); Q = [Vector((.2 * math.cos(a), .2 * math.sin(a), -1.1)), Vector((.5 * math.cos(a), .5 * math.sin(a), -1.0)), Vector((.66 * math.cos(a), .66 * math.sin(a), -1.15 - l * .5)), Vector((.68 * math.cos(a), .68 * math.sin(a), -1.15 - l))]; tube(Q, .018, g[1]); [ball(g[(i + j) % 2], Q[1].lerp(Q[2], j / 2) if j < 2 else Q[2].lerp(Q[3], (j - 2) / 3), (.13, .07, .1), (rnd.random(), rnd.random(), a)) for j in range(6)]
    [ball(g[i % 2], (rnd.uniform(-.35, .35), rnd.uniform(-.35, .3), rnd.uniform(-1.05, -.82)), (.16, .08, .13), (rnd.random() * 3,) * 3) for i in range(16)]
def h_bell():
    hook(); wire(-.55, c=TH, r=.016); g = mat('#bfe6ee', '#e4f8fb', .08, 2, emit=.2); lathe([(.05, -.5), (.3, -.58), (.46, -.82), (.48, -1.05), (.4, -1.25), (.36, -1.25), (.42, -1.05), (.4, -.84), (.26, -.64), (0, -.56)], g, n=50); _bloom((-.12, -.46, -.88), '#e9737c', .28); _bloom((.24, -.42, -1.06), '#f7d27a', .2); [ball(mat('#6fa656'), (x, -.44, z), (.1, .03, .05), (0, a, 0)) for x, z, a in ((-.33, -.75, .6), (.08, -.75, -.6))]
    tube([(0, 0, -.6), (0, 0, -1.55)], .015, mat('#c9566a')); ball(mat('#c9566a', None, .2), (0, 0, -1.32), .07); plate(rr(.36, .8, .04), -.02, .02, mat('#fff6e2', '#fffaf0', .9), .01).location = (0, 0, -1.95); [tube([(-.1 + k * .1, -.04, -1.7), (-.1 + k * .1, -.04, -2.2)], .012, mat('#7fbcd6')) for k in range(3)]
def h_balloon():
    hook(); C = [mat(c, None, .85, 3, .25, bscale=50) for c in ('#e9737c', '#fff1da', '#7fbcd6', '#fff1da', '#f3c04c', '#fff1da')]; n = 48; m = 20; V = []; R = lambda t: .66 * math.sin(t * math.pi * .83) ** .8 + .0
    for i in range(n):
        for j in range(m + 1): t = j / m; r = R(t) * (1 + .035 * abs(math.sin(i * math.pi / 4))); V.append((r * math.cos(TAU * i / n), r * math.sin(TAU * i / n), -.2 - 1.25 * t))
    d = mesh(V, [(i * (m + 1) + j, i * (m + 1) + j + 1, (i + 1) % n * (m + 1) + j + 1, (i + 1) % n * (m + 1) + j) for i in range(n) for j in range(m)], C[0], True); [d.materials.append(c) for c in C[1:]]; [setattr(p, 'material_index', (k // m) // 4 % 6) for k, p in enumerate(d.polygons)]; obj(d)
    r = R(1); [tube([(r * math.cos(a), r * math.sin(a), -1.44), (.2 * math.cos(a), .2 * math.sin(a), -1.8)], .015, mat(TH)) for a in ring(6, .2)]; lathe([(0, -2.12), (.19, -2.12), (.24, -1.8), (.2, -1.8), (0, -1.95)], mat('#b98350', '#dcae78', .8, 12, .5), n=30); cord([(.24 * math.cos(a), .24 * math.sin(a), -1.8) for a in ring(40)], .04, ['#a5703c', '#e0b67c'], 1, True); relief('pocha', .5, (0, -.05, -1.92), .3)
def h_moon():
    hook(); [tube([(0, 0, -.18), (x, 0, z)], .014, mat(TH)) for x, z in ((-.35, -.75), (.5, -.62))]; O = [(.85 * math.cos(a), -1.3 + .85 * math.sin(a)) for a in np.linspace(1.352, 6.011, 44)] + [(.3 + .66 * math.cos(a), -1.12 + .66 * math.sin(a)) for a in np.linspace(5.617, 1.748, 36)]; plate(O, -.16, .16, yarn('#f6d27a'), .1); relief('meri', .95, (.12, -.12, -1.75), .4); plate(star(5, .16, .075, (.72, -.95)), -.1, .02, yarn('#fff1c9'), .03); tube([(.5, 0, -.62), (.72, 0, -.85)], .012, mat(TH))
def h_whale():
    hook(); [tube([(0, 0, -.18), (x, 0, -.85)], .014, mat(TH)) for x in (-.5, .45)]; b = yarn('#6fa3c4'); w = yarn('#f4f1e6'); lathe([(0, -.95), (.2, -.88), (.4, -.6), (.48, -.2), (.42, .25), (.24, .7), (.12, .95), (0, 1.0)], b, (0, 0, -1.2), r=(0, math.pi / 2, 0), n=44); ball(w, (-.28, -.09, -1.33), (.58, .42, .36)); [ball(b, (1.05, 0, -.92 + .0), (.3, .12, .1), (0, a, 0)) for a in (-.7,)]; ball(b, (1.1, 0, -1.2), (.24, .12, .09), (0, .7, 0)); ball(b, (.1, -.46, -1.4), (.26, .07, .13), (0, .6, 0)); ball(mat('#2c1c14'), (-.55, -.42, -1.12), .045); tube([(-.86 + t * .3, -.36 - .1 * math.sin(t * 3), -1.28 - .07 * math.sin(t * math.pi)) for t in np.linspace(0, 1, 8)], .015, mat('#3b5870'))
    k = yarn('#cfe8f4'); [tube([(-.3, 0, -.75), (-.3 + s * .1, 0, -.5), (-.3 + s * .28, 0, -.52)], .035, k) for s in (-1, 1)]; [ball(k, p, .06) for p in ((-.6, 0, -.55), (0, 0, -.55), (-.3, 0, -.42))]
def h_cage():
    hook(); g = mat('#e6b75a', '#f6d88c', .35, 3, metal=.35); R = .52; H = lambda t: (R * math.cos(t), -.95 + .5 * math.sin(t))
    for a in ring(14): tube([(R * math.cos(a), R * math.sin(a), -1.85), (R * math.cos(a), R * math.sin(a), -.95)] + [(H(t)[0] * math.cos(a), H(t)[0] * math.sin(a), H(t)[1]) for t in np.linspace(.15, math.pi / 2, 8)], .018, g)
    [tube([(R * math.cos(a), R * math.sin(a), z) for a in ring(40)], .028, g, True) for z in (-.95, -1.4, -1.82)]; lathe([(0, -1.95), (.56, -1.95), (.58, -1.86), (0, -1.84)], wood('#a87a52', '#cc9d6e'), n=40); ball(g, (0, 0, -.42), .07); wire(-.4, c='#e6b75a', r=.018); tube([(-.3, 0, -1.45), (.3, 0, -1.45)], .025, wood('#8a5d3c', '#ad7c52')); [tube([(x, 0, -1.45), (0, 0, -.6)], .01, g) for x in (-.3, .3)]; _bird('#f0c765', '#fff3d2', .9)(.02, -1.05); [_bloom((.5 * math.cos(a), .5 * math.sin(a) - .08, -1.86), c, .17) for a, c in ((-1.0, '#e9737c'), (-1.6, '#fff1da'), (-2.2, '#b9a3dd'))]
def h_prism():
    hook(); C = ['#f08a94', '#f6c065', '#f6ea8a', '#93d3a2', '#86c5e8', '#b9a3ea']; m = lambda c: mat(c, None, .1, 1.2, emit=.12); g = mat('#d8b25c', None, .3, metal=.6); tube([(.55 * math.cos(a), .2 * math.sin(a), -.6) for a in ring(40)], .03, g, True); [tube([(0, 0, -.18), (s * .55, 0, -.6)], .012, g) for s in (-1, 1)]
    for i, x in enumerate(np.linspace(-.5, .5, 6)): l = .55 + .45 * math.sin((i + .5) / 6 * math.pi); tube([(x, -.1, -.6), (x, -.1, -.65 - l)], .01, g); [ball(m(C[(i + j * 2) % 6]), (x, -.1, -.75 - j * .2), .05) for j in range(int(l / .2))]; lathe([(0, 0), (.1, .13), (.1, .2), (0, .36)], m(C[i]), (x, -.1, -1.0 - l), n=6)
    lathe([(0, 0), (.15, .2), (.15, .3), (0, .5)], m('#ffffff'), (0, 0, -1.35), n=6)
def h_flag():
    for s in (-1, 1): ball(mat('#8a6040'), (s * 1.4, 0, -.05), (.1, .1, .07))
    Y = lambda x: -.12 - .75 * (1 - (x / 1.4) ** 2); tube([(x, 0, Y(x)) for x in np.linspace(-1.4, 1.4, 40)], .03, yarn('#fff1da'))
    for i, c in enumerate(('#e9737c', '#f3c04c', '#8fb573', '#7fbcd6', '#b9a3dd', '#e58f94')): x = -1.08 + i * .432; z = Y(x); plate([(x - .19, z), (x + .19, z), (x, z - .5)], -.05, .02, felt(c, c), .02); [ball(yarn('#fff8ee'), (x + q, -.07, z - .13 - abs(q) * .0), .03) for q in (-.07, .07)]
    [pompom((s * 1.4, 0, -.35), .14, '#fff1da', 70, 3 + s) for s in (-1, 1)]
def h_flake():
    def F(r, c='#c4e2f2'):
        m = mat(c, None, .5, 3); return lambda x, z: [(tube([(x, 0, z - r), (x + r * math.cos(a), 0, z - r + r * math.sin(a))], .035, m), [tube([(x + r * .6 * math.cos(a), 0, z - r + r * .6 * math.sin(a)), (x + r * .6 * math.cos(a) + r * .3 * math.cos(a + s), 0, z - r + r * .6 * math.sin(a) + r * .3 * math.sin(a + s))], .028, m) for s in (-.9, .9)]) for a in ring(6, math.pi / 2)]
    B = lambda x, z: pompom((x, 0, z - .15), .16, '#ffffff', 80, 5); mobile([(-.85, .3, F(.27)), (-.42, 1.0, B), (0, .4, F(.34, '#cfe8f6')), (.42, 1.15, B), (.85, .5, F(.27))], '#8fa9b8')
def h_mochi():
    hook(); w = wood('#7a5a3c', '#a58058'); C = ['#f6b6bf', '#fff8ee', '#fff8ee', '#cfe3a8']; rnd = random.Random(6); tube([(0, 0, -.18), (-.1, 0, -.5), (.05, 0, -.8)], .05, w)
    for i, (dx, dz) in enumerate(((-1.0, -.55), (-.7, -1.15), (-.3, -1.45), (.2, -1.5), (.62, -1.2), (1.0, -.6))):
        P = [(0, 0, -.45), (dx * .55, -.1, -.5 + dz * .1), (dx * .9, -.12, -.45 + dz * .6), (dx, -.12, -.45 + dz)]; tube(P, .03, w, radii=[1.3, 1, .8, .5]); Q = [Vector(P[1]).lerp(Vector(P[2]), t) for t in (.1, .5, .9)] + [Vector(P[2]).lerp(Vector(P[3]), t) for t in (.35, .7, 1)]; [ball(mat(C[(i + j) % 4], None, .7), q + Vector((0, -.05, 0)), .105) for j, q in enumerate(Q)]
    p = yarn('#d8404f'); [ball(p, (s * .16, -.12, -.42), (.17, .06, .1), (0, s * .4, 0)) for s in (-1, 1)]; ball(yarn('#eec05c'), (0, -.18, -.42), .06)
HG = {'star': h_star, 'bird': h_bird, 'yarn': h_yarn, 'pom': h_pom, 'plant': h_plant, 'bell': h_bell, 'balloon': h_balloon, 'moon': h_moon, 'whale': h_whale, 'cage': h_cage, 'prism': h_prism, 'flag': h_flag, 'flake': h_flake, 'mochi': h_mochi}
def hung(name, f): light(.75); f(); cam(3.4, 2.7, 0, -1.15); render(name, 340, 270, True)
for p, D in (('light-', LT), ('hang-', HG)):
    for k, f in D.items(): JOBS['it-' + p + k] = lambda n='it-' + p + k, f=f: hung(n, f)
# ---- 窓わく。外のけしきが見える形（OUT）は、js/data.js の WIN にも書く（python3 ceil.py clip） ----
WINW, WINH = 4.4, 4.2; CURW, CURH = 5.2, 4.4
def arch(w, z0, zc, n=30): return [(w * math.cos(a), zc + w * math.sin(a)) for a in np.linspace(0, math.pi, n)] + [(-w, z0), (w, z0)]
def gothic(w, z0, zc, n=16): R = 2 * w; return [(-w + R * math.cos(a), zc + R * math.sin(a)) for a in np.linspace(0, math.pi / 3, n)] + [(w - R * math.cos(a), zc + R * math.sin(a)) for a in np.linspace(math.pi / 3, 0, n)] + [(-w, z0), (w, z0)]
SHAPE = {'arch': arch(1.4, -1.58, .35), 'square': [(1.5, 1.5), (-1.5, 1.5), (-1.5, -1.5), (1.5, -1.5)], 'round': disc(1.6, n=60), 'lattice': arch(1.45, -1.58, .3), 'hex': [(1.68 * math.cos(a), 1.68 * math.sin(a)) for a in ring(6)], 'gothic': gothic(1.4, -1.62, -.45),
 'heart': [(x * 1.62, z * 1.62 + .12) for x, z in heart(1, n=70)], 'flower': [((1.3 + .32 * math.cos(5 * (a - math.pi / 2))) * math.cos(a), (1.3 + .32 * math.cos(5 * (a - math.pi / 2))) * math.sin(a) - .05) for a in ring(80)], 'log': [(1.5, 1.35), (-1.5, 1.35), (-1.5, -1.4), (1.5, -1.4)], 'yarn': [(1.62 * math.copysign(abs(math.cos(a)) ** .5, math.cos(a)), 1.5 * math.copysign(abs(math.sin(a)) ** .5, math.sin(a))) for a in ring(72)]}
def span(o, x=None, z=None):
    """りんかくの中を通る、たて（x）か、よこ（z）の線のはし"""
    k = 0 if x is not None else 1; v = x if k == 0 else z; H = []
    for i in range(len(o)):
        a, b = o[i], o[(i + 1) % len(o)]
        if (a[k] - v) * (b[k] - v) <= 0 and a[k] != b[k]: t = (v - a[k]) / (b[k] - a[k]); H.append(a[1 - k] + t * (b[1 - k] - a[1 - k]))
    return min(H), max(H)
def bars(o, m, xs=(), zs=(), r=.05):
    for x in xs: a, b = span(o, x=x); tube([(x, -.1, a), (x, -.1, b)], r, m)
    for z in zs: a, b = span(o, z=z); tube([(a, -.1, z), (b, -.1, z)], r, m)
def rim(o, m, r=.13, y=-.12): tube([(x, y, z) for x, z in o], r, m, True)
def sill(m, z, w=3.3): box(m, (0, -.3, z), (w, .6, .18))
def n_arch(o):
    fr = wood('#8a5d3c', '#ad7c52'); tube([(1.4 * math.cos(a), -.12, .35 + 1.4 * math.sin(a)) for a in np.linspace(0, math.pi, 30)], .13, fr); [box(fr, (x, -.12, -.6), (.26, .28, 1.95)) for x in (-1.4, 1.4)]
    box(fr, (0, -.1, -.1), (.1, .14, 3.4)); [box(fr, (0, -.1, z), (2.7, .14, .1)) for z in (.3, -.65)]; sill(fr, -1.6)
def n_square(o):
    w = wood('#f1e6d2', '#fffaf0'); [box(w, (x, -.12, 0), (.28, .3, 3.25)) for x in (-1.5, 1.5)]; [box(w, (0, -.13, z), (3.3, .3, .28)) for z in (1.5, -1.5)]; bars(o, w, (0,), (.45, -.5), .055); sill(w, -1.68, 3.7); g = mat('#6fa656', '#9cc873')
    for i in range(7): x = -1.2 + i * .4; lathe([(0, 0), (.12, 0), (.16, .2), (0, .2)], mat('#d98a68'), (x, -.45, -1.6), n=16) if i % 3 == 0 else None
    for x in (-1.2, 0, 1.2): _bloom((x, -.5, -1.2), '#e9737c' if x else '#f7d27a', .15); [ball(g, (x + s * .1, -.45, -1.34), (.1, .04, .05), (0, s, 0)) for s in (-1, 1)]
def n_round(o): w = wood('#9a6b45', '#c0905f'); rim(o, w, .16); rim([(x * .9, z * .9) for x, z in o], wood('#7a5033', '#96683f'), .035); bars(o, w, (0,), (0,), .06); [ball(mat('#e2a43c', None, .4), (1.6 * math.cos(a), -.26, 1.6 * math.sin(a)), .07) for a in ring(8, .39)]
def n_lattice(o):
    w = wood('#4f7f6b', '#74a58c'); rim(o, w, .14); d = mat('#e8d9b8', '#f6ecd4', .5)
    for k in np.arange(-3.2, 3.3, .62):
        for s in (-1, 1):
            P = [(x, s * x * 1.15 + k) for x in np.linspace(-1.42, 1.42, 80)]; P = [(x, z) for x, z in P if -1.55 < z < .3 + math.sqrt(max(0, 1.45 ** 2 - x * x))]
            if len(P) > 2: tube([(P[0][0], -.08, P[0][1]), (P[-1][0], -.08, P[-1][1])], .026, d)
    sill(w, -1.66, 3.4)
def n_hex(o): w = wood('#d49a3c', '#f0c065'); rim(o, w, .15); d = wood('#c0852f', '#e0ab50'); h = [(.56 * math.cos(a), .56 * math.sin(a)) for a in ring(6)]; rim(h, d, .045, -.1); [tube([(x, -.1, z), (x * 3.0, -.1, z * 3.0)], .045, d) for x, z in h]; b = yarn('#f3c04c'); k = yarn('#4a3524'); [(ball(b, (x, -.32, z), (.17, .13, .12)), ball(k, (x + .02, -.33, z), (.04, .135, .125)), ball(k, (x - .16, -.33, z + .02), .075), [ball(mat('#eef6fa', None, .3), (x + .04, -.36, z + .15), (.06, .03, .12), (0, s, 0)) for s in (-.5, .5)]) for x, z in ((-1.2, 1.12), (1.35, -.8))]
def n_gothic(o):
    w = wood('#6b4a6e', '#8f6c93'); rim(o, w, .14); d = mat('#5b4632', '#7a6044', .4, metal=.4); C = ['#f08a94', '#f6cf68', '#86c5e8', '#93d3a2', '#b9a3ea']; top = [(x, z) for x, z in o if z >= -.45]
    for i in range(6): a, b = i * .5236 * 2, (i + 1) * .5236 * 2; P = [(0, .9)] + [(.5 * math.cos(t), .9 + .5 * math.sin(t)) for t in np.linspace(a, b, 8)]; plate(P, -.12, -.06, mat(C[i % 5], None, .15, 1.5, emit=.12), 0)
    rim([(.5 * math.cos(a), .9 + .5 * math.sin(a)) for a in ring(40)], d, .045); [tube([(0, -.12, .9), (.5 * math.cos(a), -.12, .9 + .5 * math.sin(a))], .025, d) for a in ring(6)]; [tube([(x, -.1, -1.6), (x, -.1, z)], .04, d) for x, z in ((-.47, .72), (.47, .72))]; bars(o, d, (), (-.45,), .04); tube([(0, -.1, .4), (0, -.1, -1.6)], .0401, d); sill(w, -1.7, 3.3)
def n_heart(o): w = yarn('#e58f9c'); rim(o, mat('#d9727f', '#e896a0', .5, 2), .16); bars(o, wood('#fff1e4', '#fffaf4'), (0,), (.35,), .05); [ball(yarn('#fff8ee'), (x, -.29, z), .05) for x, z in o[::5]]
def n_flower(o): rim(o, wood('#f3e2c0', '#fff6e2'), .15); r = [(.42 * math.cos(a), .42 * math.sin(a) - .05) for a in ring(30)]; y = wood('#e2a43c', '#f6cb6c'); rim(r, y, .05, -.1); [tube([(.42 * math.cos(a), -.1, .42 * math.sin(a) - .05), (1.0 * math.cos(a), -.1, 1.0 * math.sin(a) - .05)], .04, y) for a in ring(5, math.pi / 2 + math.pi / 5)]; g = mat('#6fa656', '#9cc873'); [(_bloom((x, -.32, z), c, .24), ball(g, (x + .28, -.25, z - .12), (.16, .05, .07), (0, .5, 0))) for x, z, c in ((-1.25, -1.15, '#e9737c'), (-.95, -1.4, '#f7d27a'), (1.2, 1.0, '#b9a3dd'))]
def n_log(o):
    w = wood('#8a5d3c', '#b98458'); e = mat('#e6c08e', '#d3a56e', .8, 6)
    for z in (1.42, -1.47): lathe([(0, -1.95), (.2, -1.95), (.21, 0), (.2, 1.95), (0, 1.95)], w, (0, -.15, z), r=(0, math.pi / 2, 0), n=20); [lathe([(0, 0), (.16, 0), (.16, .02), (0, .02)], e, (s * 1.95, -.15, z), r=(0, s * math.pi / 2, 0), n=20) for s in (-1, 1)]
    for x in (-1.52, 1.52): lathe([(.17, -1.35), (.18, 0), (.17, 1.35)], w, (x, -.12, 0), n=20)
    bars(o, wood('#7a5033', '#96683f'), (0,), (0,), .07); mushroom((1.05, -.35, -1.32), .55); mushroom((1.4, -.35, -1.34), .38, '#e9b85c', '#f3cf80'); [leafclump_ for leafclump_ in ()]; g = mat('#7ba14c', '#a7c96c'); [ball(g, (x, -.3, 1.6), (.26, .16, .09)) for x in (-1.5, -1.1, -.6, .7)]
def n_yarn(o):
    cord([(x, -.14, z) for x, z in o], .19, ['#e58f94', '#fff1da', '#8fc3cf'], 1.2, True, 3); bars([(x * .97, z * .97) for x, z in o], yarn('#f3e2c4'), (0,), (.0,), .05); b = yarn('#eec05c'); [ball(b, (s * .28, -.36, -1.52), (.3, .1, .18), (0, s * .35, 0)) for s in (-1, 1)]; ball(b, (0, -.42, -1.52), .11); [tube([(s * .05, -.4, -1.55), (s * .3, -.42, -1.95)], .05, b) for s in (-1, 1)]
NW = {'arch': n_arch, 'square': n_square, 'round': n_round, 'lattice': n_lattice, 'hex': n_hex, 'gothic': n_gothic, 'heart': n_heart, 'flower': n_flower, 'log': n_log, 'yarn': n_yarn}
for k, f in NW.items(): JOBS['win-' + k] = lambda k=k, f=f: onwall('win-' + k, lambda: f(SHAPE[k]), WINW, WINH)
# ---- カーテン（まん中はあけて、けしきが見えるように） ----
def rod(c='#8a5d3c', c2='#ad7c52', b='#e2a43c'): tube([(-2.25, -.4, 1.95), (2.25, -.4, 1.95)], .07, wood(c, c2)); [ball(mat(b, None, .4), (x, -.4, 1.95), .14) for x in (-2.35, 2.35)]
WAIST = lambda v: .95 * (1 - .32 * math.sin(math.pi * v * .9) ** 2)
def drape(M, col, W=WAIST, H=3.7, top=1.85, nx=60, ny=150, wave=26, amp=.1, x0=2.15, hem=None, y=-.35):
    """左右の布。col(u,v,x,z) は M の番号（u,v は布の上の場所 0〜1）。hem(u) は、すその長さのちがい"""
    for s in (1, -1):
        V = []; F = []; I = []
        for i in range(nx + 1):
            t = i / nx
            for j in range(ny + 1): v = j / ny; V.append((-s * x0 + s * t * W(v), y - amp * math.sin(t * wave), top - H * v * (hem(t) if hem else 1)))
        for i in range(nx):
            for j in range(ny): a = i * (ny + 1) + j; F.append((a, a + ny + 1, a + ny + 2, a + 1)); I.append(col((i + .5) / nx, (j + .5) / ny))
        k = [q for q, c in enumerate(I) if c is not None]; d = mesh(V, [F[q] for q in k], M[0], True); [d.materials.append(m) for m in M[1:]]; [setattr(p, 'material_index', I[q]) for p, q in zip(d.polygons, k)]; o = obj(d); o.modifiers.new('s', 'SOLIDIFY').thickness = .04
def cloth(*c): return [mat(x, None, .9, 3, .3, sheen=.4, bscale=50) for x in c]
def ties(c, z=-.02, b=True): m = yarn(c); [(cord([(s * (2.15 - t * .72), -.36 - .22 * math.sin(t * math.pi), z + .12 * t) for t in np.linspace(0, 1, 14)], .06, [c, c], 1), ball(m, (s * 1.6, -.6, z - .02), .1)) for s in (-1, 1)]
def valance(M, col, n=6, d=.5, w=2.25, z=1.95):
    for k in range(n):
        a = -w + 2 * w * k / n; g = 2 * w / n; V = []; F = []; I = []
        for i in range(13):
            for j in range(9): u = i / 12; v = j / 8; V.append((a + g * u, -.5 - .1 * math.sin(u * math.pi) - .05 * math.sin(v * 6), z + .05 - v * (d * .45 + d * math.sin(u * math.pi))))
        for i in range(12):
            for j in range(8): F.append((i * 9 + j, i * 9 + 9 + j, i * 9 + 10 + j, i * 9 + j + 1)); I.append(col(k, i, j))
        e = mesh(V, F, M[0], True); [e.materials.append(m) for m in M[1:]]; [setattr(p, 'material_index', q) for p, q in zip(e.polygons, I)]; obj(e).modifiers.new('s', 'SOLIDIFY').thickness = .04
def k_red(): rod(); curtain(-2.15, 1, 3.7, '#d9727f'); curtain(2.15, -1, 3.7, '#d9727f')
def k_check(): rod('#f1e6d2', '#fffaf0', '#8fb573'); drape(cloth('#fff8ea', '#a9cfa2', '#74ab72'), lambda u, v: int(u * 6) % 2 + int(v * 22) % 2, ny=132); ties('#fff1da')
def k_dots(): rod(b='#7fbcd6'); drape(cloth('#86b9d3', '#fffaf0'), lambda u, v: 1 if ((u * 4 + (int(v * 15) % 2) * .5) % 1 - .5) ** 2 * .07 + ((v * 15) % 1 - .5) ** 2 * .062 < .0052 else 0, ny=180, nx=80); ties('#fffaf0')
def k_stripe(): rod('#8a5d3c', '#ad7c52', '#e9737c'); drape(cloth('#fff6e2', '#f0b35c', '#e58a72'), lambda u, v: (0, 1, 0, 2)[int(u * 12) % 4], W=lambda v: .82, nx=96, ny=30); valance(cloth('#fff6e2', '#e58a72'), lambda k, i, j: 1 if j > 5 else 0, 6, .32)
def k_flower():
    rod('#f1e6d2', '#fffaf0', '#e58f94')
    def col(u, v):
        x, z = u * 3.0 + (int(v * 11) % 2) * .5, v * 11; dx, dz = x % 1 - .5, z % 1 - .5; dx *= .9; r = math.hypot(dx, dz); a = math.atan2(dz, dx); k = (int(x) * 3 + int(z)) % 3
        return 4 if r < .09 else (1 + k) if r < .2 + .1 * abs(math.cos(2.5 * a)) else 5 if abs(dz - .38) < .06 and dx > .1 else 0
    drape(cloth('#fff3e2', '#e58f94', '#b9a3dd', '#f0b565', '#fff8d8', '#8fb573'), col, nx=100, ny=230); ties('#e58f94')
def k_star():
    rod('#5a4a78', '#7d6a9e', '#ffd76a')
    def col(u, v):
        x, z = u * 2.6 + (int(v * 10) % 2) * .5, v * 10; dx, dz = (x % 1 - .5) * 1.0, z % 1 - .5; r = math.hypot(dx, dz); a = (math.atan2(-dz, dx) - math.pi / 2) % (TAU / 5); a = min(a, TAU / 5 - a); return 1 if r * (math.cos(a) + 1.9 * math.sin(a)) < .3 else 0
    drape(cloth('#343f86', '#ffd76a'), col, nx=100, ny=230); ties('#ffd76a')
def k_lace():
    rod('#f1e6d2', '#fffaf0', '#f2c9ce'); w = yarn('#fffaf0'); W = lambda v: .9 * (1 - .22 * math.sin(math.pi * v * .9) ** 2)
    P = lambda s, u, v: (-s * 2.15 + s * u * W(v), -.36 - .06 * math.sin(u * 20), 1.85 - 3.6 * v)
    for s in (1, -1):
        for u in np.linspace(0, 1, 9): tube([P(s, u, v) for v in np.linspace(0, 1, 40)], .018, w)
        for j, v in enumerate(np.linspace(0, 1, 23)): tube([P(s, u, v) for u in np.linspace(0, 1, 30)], .018, w)
        for i in range(8):
            for j in range(22):
                if (i + j) % 2 == 0 or j > 19 or i > 6: q = [P(s, *t) for t in ((i / 8, j / 22), ((i + 1) / 8, j / 22), ((i + 1) / 8, (j + 1) / 22), (i / 8, (j + 1) / 22))]; obj(mesh(q, [(0, 1, 2, 3)], w))
        for u in np.linspace(.06, .94, 8): c = Vector(P(s, u, 1)); tube([c + Vector((.055 * math.cos(a), 0, -.1 * math.sin(a))) for a in np.linspace(0, math.pi, 8)], .02, w)
def k_knit():
    rod('#9a6b45', '#bf8f62', '#8fb573'); M = [yarn('#e9dcc0')]; h = yarn('#f6ecd6')
    for s in (1, -1):
        knitted(lambda u, v, s=s: (-s * 2.1 + (u if s > 0 else -u) * .85, -.34 - .05 * math.sin(u * 12), -1.75 + v * 3.6), 13, 36, M, r=.04)
        for x in (.22, .62): [tube([(-s * 2.1 + s * (x + .09 * math.sin(z * 5 + k * math.pi)), -.46 - .05 * math.cos(z * 5 + k * math.pi), z) for z in np.linspace(-1.75, 1.85, 90)], .055, h) for k in range(2)]
        [tube([(-s * 2.1 + s * u, -.36, -1.75), (-s * 2.1 + s * u, -.36, -2.0)], .025, h) for u in np.linspace(.03, .82, 13)]
def k_ivy():
    cord([(x, -.4, 1.95 + .05 * math.sin(x * 4)) for x in np.linspace(-2.4, 2.4, 60)], .08, ['#7a5033', '#a87650'], 1); g = [mat(a, b, .7, 2) for a, b in (('#6fa656', '#9cc873'), ('#5b9450', '#83b764'), ('#8fc070', '#bfe098'))]; rnd = random.Random(9)
    for x, l in ((-2.2, 3.5), (-1.95, 2.9), (-1.68, 3.2), (-1.4, 1.6), (-1.05, .9), (-.6, .65), (-.15, .5), (.3, .6), (.75, .75), (1.1, 1.1), (1.42, 1.9), (1.7, 3.3), (1.97, 2.7), (2.22, 3.45)):
        f = lambda t: Vector((x + .07 * math.sin(t * 5 + x), -.42, 1.9 - t)); tube([f(t) for t in np.linspace(0, l, 14)], .018, g[1])
        for i, t in enumerate(np.arange(.08, l, .17)): s = 1 if i % 2 else -1; p = f(t); z = rnd.uniform(.8, 1.15); ball(g[rnd.randrange(3)], p + Vector((s * .1, -.05, -.02)), (.14 * z, .04, .09 * z), (0, s * .7, 0))
        if rnd.random() < .7: _bloom(tuple(f(l * .75) + Vector((0, -.1, 0))), rnd.choice(['#fff8ee', '#e9a2c8', '#f7d27a']), .16)
def k_frill(): rod('#f1e6d2', '#fffaf0', '#f2a6b0'); valance(cloth('#f4b9c0', '#fffaf0'), lambda k, i, j: 1 if j > 6 else 0, 5, .62); valance(cloth('#fffaf0', '#f4b9c0'), lambda k, i, j: 0, 10, .2, z=2.02); m = yarn('#d9727f'); [(ball(m, (x + s * .12, -.68, 1.9), (.13, .05, .09), (0, s * .4, 0)), ball(m, (x, -.72, 1.9), .05)) for x in np.linspace(-1.35, 1.35, 4) for s in (-1, 1)]
def k_bead():
    rod(b='#b9a3dd'); C = ['#f08a94', '#f6c065', '#86c5e8', '#93d3a2', '#b9a3ea', '#fff3df']; M = [mat(c, None, .15, 1.5) for c in C]
    for i in range(23):
        x = -2.15 + i * 4.3 / 22; l = .55 + 2.9 * abs(x / 2.15) ** 2.6; tube([(x, -.4, 1.9), (x, -.4, 1.9 - l)], .012, mat(TH)); [ball(M[(i * 2 + j) % 6], (x, -.42, 1.82 - t), .062 if j % 3 else .085) for j, t in enumerate(np.arange(0, l, .155))]; lathe([(0, 0), (.07, .08), (0, .24)], M[i % 5], (x, -.42, 1.75 - l), n=8)
def k_cafe():
    rod('#8a5d3c', '#ad7c52', '#e9b85c'); valance(cloth('#fffaf0', '#e9b85c'), lambda k, i, j: 1 if j in (6,) else 0, 7, .3); tube([(-1.75, -.36, -.62), (1.75, -.36, -.62)], .04, wood('#8a5d3c', '#ad7c52')); M = cloth('#fffaf0', '#e9b85c'); drape(M, lambda u, v: 1 if .7 < v < .78 or .84 < v < .88 else 0, W=lambda v: 1.62, H=.95, top=-.66, nx=90, ny=50, wave=60, amp=.05, x0=1.7, y=-.38)
KC = {'red': k_red, 'check': k_check, 'dots': k_dots, 'stripe': k_stripe, 'flower': k_flower, 'star': k_star, 'lace': k_lace, 'knit': k_knit, 'ivy': k_ivy, 'frill': k_frill, 'bead': k_bead, 'cafe': k_cafe}
for k, f in KC.items(): JOBS['cur-' + k] = lambda k=k, f=f: onwall('cur-' + k, f, CURW, CURH)
def clip():
    """js/data.js の WIN。[よこ, たて, まん中からの上下, clip-path]（部屋のはばが10）"""
    R = {}
    for k, o in SHAPE.items():
        P = [(x, z * C + .04) for x, z in o]; a, b, c, d = min(p[0] for p in P), max(p[0] for p in P), min(p[1] for p in P), max(p[1] for p in P); R['win-' + k] = [round(b - a, 2), round(d - c, 2), round(-(c + d) / 2, 2), ','.join(f'{(x - a) / (b - a) * 100:.0f}% {(d - z) / (d - c) * 100:.0f}%' for x, z in P[::1 if len(P) < 50 else 2])]
    print('const WIN=' + json.dumps(R, separators=(',', ':')) + ';')
if __name__ == '__main__':
    import time
    if 'clip' in sys.argv: clip(); sys.exit()
    for k in [k for k in JOBS if k in sys.argv[1:]]:
        t = time.time()
        try: JOBS[k](); print(k, round(time.time() - t, 1), flush=True)
        except Exception: import traceback; traceback.print_exc(); print('NG', k, flush=True)
