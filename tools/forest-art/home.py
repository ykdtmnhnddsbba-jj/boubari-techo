# 「へや」の、けしきが決まっている部屋。 python3 home.py attic|terrace|garden → scene-名前.png（書き出しは post.py room）
# 壁と床を1まいで描く。ほかの部屋と同じ向き（20°の見下ろし）で、さかいは z=0, y=0
import hall
from hall import *
from room import W, C, Sn, light, cam, _bloom, _books, _basket
HH = 15.79; LINE = 10.29 / HH; WALLH = LINE * HH / C + .3      # .bg と同じ広さ（上に 2.37、下に 1.42 広い）
def strip(name): cam(W, HH, 0, (LINE * HH - HH / 2) / C); render(name, 1000, round(1000 * HH / W), True)
def at(x, s, y): """画面で、さかいから s だけ上に見える点（おくゆき y）"""; return (x, y, (s - y * Sn) / C)
def hill(y, s, c, d, a=.5, seed=0, e=.12):
    X = np.linspace(-7, 7, 70); T = [at(x, s + a * math.sin(x * .7 + seed) + a * .4 * math.sin(x * 1.9 + seed * 2), y) for x in X]; obj(mesh(T + [(x, y, z - 12) for x, _, z in T], [(k, k + 1, k + 71, k + 70) for k in range(69)], mat(c, d, 1, .8, emit=e)))
def bulbs(P0, P1, sag, n, y, cols=('#ffe6a8',), e=3, r=.1):
    P = [Vector(P0).lerp(Vector(P1), t) - Vector((0, 0, sag * 4 * t * (1 - t))) for t in np.linspace(0, 1, 40)]; tube(P, .025, mat('#4a3a34')); [ball(mat(cols[k % len(cols)], None, emit=e), P[int((k + .5) * 39 / n)] - Vector((0, 0, .14)), r) for k in range(n)]
# ---- 屋根裏 ----
def attic():
    light(.5, 2.1); rnd = random.Random(3); X = 5.0; ms = [wood(a, b) for a, b in (('#b98a62', '#d9b088'), ('#ad7e57', '#cda27a'), ('#c2946b', '#e0ba92'))]
    cz = 6.6; R = 1.75
    for j in range(18):
        z = .32 + j * .62; h = abs(z - cz); w = math.sqrt(max(0, (R + .1) ** 2 - h * h)) if h < R + .1 else 0
        for k, (a, b) in enumerate((((-5, -w), (w, 5)) if w else ((-5, 5),))): box(ms[(j + k) % 3], ((a + b) / 2, .1, z), (b - a, .2, .6), bevel=.03)
    A = np.linspace(0, 2 * math.pi, 60, endpoint=False); obj(mesh([(q * math.cos(a), .12, cz + q * math.sin(a)) for a in A for q in (R, R + .9)], [(2 * i, 2 * i + 1, (2 * i + 3) % 120, (2 * i + 2) % 120) for i in range(60)], ms[0]))
    # 丸い窓と、夕やけの森
    sky('#ffe0b8', '#8fb4dc', 14, (.2, 4.0), 1.0); hill(9, 6.3, '#8fae9c', '#abc4ae', .3, 1); hill(6, 5.5, '#6b9468', '#8fb47e', .22, 3); cl = mat('#fff4e2', None, 1, emit=.5); [ball(cl, (at(x, z, 12)[0] + dx * k, 12, at(x, z, 12)[2] + dz * k), q * k) for x, z, k in ((-.6, 7.5, .3), (.7, 7.0, .22)) for dx, dz, q in ((-1.1, 0, .7), (0, .3, 1), (1.1, 0, .75))]
    ring((0, -.05, cz), R, .17, wood('#7a5236', '#a0734f')); br = wood('#7a5236', '#a0734f', 'z'); box(br, (0, .02, cz), (.1, .1, 2 * R)); box(wood('#7a5236', '#a0734f'), (0, .02, cz), (2 * R, .1, .1)); box(wood('#8a6040', '#b08158'), (0, -.25, cz - R - .15), (2.6, .6, .14), bevel=.04)
    # ななめの屋根とはり
    dk = wood('#6e4a32', '#93694a'); H = WALLH + .4
    for s in (-1, 1):
        a, b = Vector((s * 5.4, 0, 5.4)), Vector((s * .9, 0, H + .3)); d = b - a; L = d.length; an = -math.atan2(d.z, d.x)
        for k in range(7): m = ms[k % 3]; o = box(wood('#a87a54', '#c79a70'), (0, 0, 0), (L, .5, .16), bevel=.03); o.location = (a + b) / 2 + Vector((0, -.25 - k * .5, 0)); o.rotation_euler = (0, an, 0)
        n = Vector((s * d.z, 0, -s * d.x)).normalized() if 0 else Vector((s * abs(d.z), 0, abs(d.x))).normalized()
        slabp = [(a.x + n.x * .1, a.z + n.z * .1), (b.x + n.x * .1, b.z + n.z * .1), (s * 5.6, H + 3)]; slab(slabp if s < 0 else slabp[::-1], -3.6, -.1, wood('#8a5f42', '#ab7f5c'), .02)
        for y in (-.2, -3.55): tube([a + Vector((0, y, -.12)), b + Vector((0, y, -.12))], .17, dk)
        box(wood('#6e4a32', '#93694a', 'z'), (s * 4.93, -.2, 2.7), (.34, .34, 5.4), bevel=.04)
    box(dk, (0, -.2, H - 1.35), (4.6, .36, .36), bevel=.04)
    bulbs((-4.3, -.6, 6.1), (-1.5, -.6, 8.9), .5, 6, 0); bulbs((1.5, -.6, 8.9), (4.3, -.6, 6.1), .5, 6, 0); lamp((0, -3, 6), 90, '#ffcf8f', .8); box(dk, (0, -.14, .16), (10, .16, .32), bevel=.03)
    # ほうきと、つるした花たば
    for s in (-1, 1): tube([(s * 2.35, -.4, 8.25), (s * 2.35, -.4, 7.6)], .02, yarn('#f2e4c6')); [tube([(s * 2.35, -.4, 7.65), (s * 2.35 + q * .5, -.45, 6.75 + abs(q) * .3)], .025, mat('#7f9a5a', '#a4bb78')) for q in np.linspace(-.8, .8, 7)]; [ball(mat(c, None, .9), (s * 2.35 + q * .5, -.5, 6.72 + abs(q) * .3), .1) for q, c in zip(np.linspace(-.8, .8, 7), ['#c98bb0', '#e7c36a', '#a98fd0', '#e59a94', '#a98fd0', '#e7c36a', '#c98bb0'])]
    fl = [wood(a, b) for a, b in (('#9a6c48', '#ba8a62'), ('#8f623f', '#ae7e57'), ('#a5764f', '#c4956c'))]
    box(wood('#7a5236', '#94694a'), (0, -10, -.24), (12, 22, .1), bevel=0)
    for j in range(22):
        off = (j * 3) % 7
        for k in range(-3, 4): box(fl[(j * 2 + k) % 3], (k * 3.5 + off * .5, -.45 - j * .88, -.1), (3.46, .85, .2), bevel=.03)
    strip('scene-attic')
# ---- 星の見えるテラス ----
def terrace():
    reset(4, '#8fa2dc', .5); sun((.5, .75, -.85), 1.15, '#cdd8ff', 8); rnd = random.Random(5); sky('#6f86c8', '#1b2458', 20, (-6, 3.6), 1.0)
    st = mat('#fffbe8', None, emit=2.2); [ball(st, at(rnd.uniform(-5.2, 5.2), rnd.uniform(3.6, 10.5), 19), rnd.choice((.02, .025, .032, .045))) for _ in range(150)]
    mw = mat('#aebcf2', None, emit=.9); [ball(mw, at(-4.5 + t * 9 + rnd.gauss(0, .3), 4.6 + t * 4.2 + rnd.gauss(0, .42), 19), rnd.uniform(.012, .028)) for t in (rnd.random() for _ in range(420))]
    moon = mat('#fff3c4', None, emit=1.5); mx, ms_ = -2.9, 7.6; A = np.linspace(.6, 5.68, 40); O = [(.82 * math.cos(a), .82 * math.sin(a)) for a in A]; I = [(.3 + .66 * math.cos(a), .66 * math.sin(a)) for a in np.linspace(5.45, .83, 40)]; c = at(mx, ms_, 18); V = [(c[0] + x, 18, c[2] + z / C) for x, z in O + I]; obj(mesh(V, [(k, k + 1, 78 - k, 79 - k) for k in range(39)], moon))
    # かぎ針座（つないだ星）
    Q = [at(x, s, 18) for x, s in ((1.0, 8.9), (.55, 8.5), (.6, 8.0), (1.05, 7.8), (1.5, 7.2), (2.0, 6.6))]; [ball(mat('#ffffff', None, emit=3), q, .075) for q in Q]; tube(Q, .012, mat('#b9c6f7', None, emit=.8))
    hill(14, 4.5, '#4a5f98', '#5b70a8', .35, 1); hill(10, 3.5, '#3b5478', '#4b6488', .3, 3)
    for i in range(16): x = -5.6 + i * .75 + rnd.uniform(-.2, .2); y = 6 + rnd.uniform(0, 1.5); b = at(x, 2.0 + rnd.uniform(-.2, .3), y); [lathe([(.62 - q * .15, 0), (.12, .75), (0, .78)], mat('#2f5560', '#44707a', .95, 3, .3), (x, y, b[2] - .3 + q * .48), n=14) for q in range(3)]
    # てすりと柱
    ww = wood('#a98566', '#cba888'); wz = wood('#a98566', '#cba888', 'z'); box(ww, (0, 0, 2.3), (10, .34, .18), bevel=.05); box(ww, (0, 0, .4), (10, .2, .16), bevel=.04)
    for x in np.arange(-4.6, 4.7, .46): lathe([(.07, .4), (.07, .8), (.13, 1.15), (.08, 1.5), (.07, 2.25)], wz, (x, 0, 0), n=14)
    for s in (-1, 1): box(wz, (s * 4.86, -.05, 5.6), (.36, .36, 11.6), bevel=.05)
    # 右の、こうしのかべ（物をかける所）と、つる
    [box(wz, (x, .02, 4.0), (.12, .1, 8.0), bevel=.02) for x in np.linspace(1.75, 4.6, 7)]; [box(ww, (3.18, -.04, z), (3.0, .1, .12), bevel=.02) for z in np.arange(.6, 8.1, .62)]; box(wz, (1.7, -.05, 4.1), (.24, .24, 8.2), bevel=.04); box(ww, (3.2, -.05, 8.2), (3.5, .4, .2), bevel=.04)
    ivy([(1.7 + .12 * math.sin(z * 3), -.2, z) for z in np.linspace(.3, 9.2, 60)], 90, .2, 3, (('#4d7d5c', '#77a57c'), ('#5a8a64', '#86b48a'))); ivy([(x, -.25, 8.3 + .1 * math.sin(x * 4)) for x in np.linspace(1.7, 4.9, 40)], 70, .2, 4, (('#4d7d5c', '#77a57c'), ('#5a8a64', '#86b48a'))); [_bloom((x, -.35, z), c, .15) for x, z, c in ((1.6, 7.6, '#fff3df'), (1.85, 5.1, '#d9c8f5'), (1.55, 2.9, '#fff3df'), (2.7, 8.4, '#d9c8f5'), (4.0, 8.35, '#fff3df'))]
    # 電球と、ランタン
    cs = ('#ffe6a8', '#ffd08a'); bulbs((-4.8, -.4, 8.9), (1.7, -.4, 8.5), .95, 9, 0, cs, 3.2, .12); bulbs((-4.8, -.5, 7.2), (1.7, -.5, 7.2), .7, 8, 0, cs, 3.2, .1)
    for x, z in ((-4.45, 2.4), (.9, 2.4)): lamp_on((x, -.05, z), .95, 26, 0, 2.6)
    lamp((-1.5, -2.5, 7.6), 100, '#ffd9a0', .8); lamp((0, -9, 6), 160, '#ffe2bd', 2)
    pot((-3.6, -.2, 2.4), .34, .5, '#d98a5a', False, False); ivy([(-3.6 + .2 * math.cos(a), -.25, 3.0 + .15 * math.sin(a)) for a in np.linspace(0, 6.28, 20)], 40, .16, 8); [_bloom((-3.6 + q, -.4, 3.15 + abs(q)), c, .15) for q, c in ((-.2, '#f2c9d6'), (.18, '#fff3df'), (0, '#d9c8f5'))]
    box(wood('#6a5240', '#7d6452'), (0, -10, -.26), (12, 21, .1), bevel=0); box(ww, (0, -.1, 9.35), (10, .4, .32), bevel=.05)
    fl = [wood(a, b, 'y') for a, b in (('#94755c', '#b3937a'), ('#8a6b53', '#a98a70'), ('#9d7f66', '#bd9d83'))]; [box(fl[(k * 2 + j) % 3], (-4.75 + k * .5, -2.6 - j * 5.0 - (k % 3) * 1.4 + 2.6, -.1), (.47, 4.97, .2), bevel=.03) for k in range(20) for j in range(-1, 5) if -2.6 - j * 5.0 - (k % 3) * 1.4 + 2.6 < -2.3 or 0] ; [box(fl[k % 3], (-4.75 + k * .5, -1.4, -.12), (.47, 2.9, .2), bevel=.03) for k in range(20)]
    strip('scene-terrace')
# ---- お庭 ----
def garden():
    light(.85, 3.0); rnd = random.Random(7); sky('#e4f4f8', '#86c3ea', 20, (-6, 2.6), 1.03); cl = mat('#ffffff', None, 1, emit=.55)
    for x, s, k in ((-2.4, 7.8, .62), (1.3, 6.5, .42), (.6, 9.4, .4)): c = at(x, s, 18); [ball(cl, (c[0] + dx * k, 18, c[2] + dz * k), r * k) for dx, dz, r in ((-1.1, 0, .7), (0, .3, 1), (1.1, 0, .75), (.4, -.1, .8), (-.5, -.05, .8))]
    hill(15, 5.3, '#a4c9b4', '#bfdcc4', .35, 1); hill(11, 4.3, '#8fbd78', '#abd08c', .3, 3); hill(7.5, 3.2, '#79ad5c', '#9cc774', .2, 5)
    lf = [leafclump(mat(a, b, .8, 2, trans=.35), seed=i) for i, (a, b) in enumerate((('#5f9f4c', '#a5cf6c'), ('#78b057', '#bfe084'), ('#4f8f58', '#8cc47c')))]
    [obj(lf[i % 3], at(-5.4 + i * .8, 2.35 + .25 * (i % 2), 3.2), rnd.uniform(.75, .95), (i, i, i)) for i in range(15)]; [_bloom(at(rnd.uniform(-5, 1.6), rnd.uniform(1.9, 3.0), 2.3), ('#f2a6b0', '#fff3df', '#eec05c')[i % 3], .15) for i in range(16)]
    # 左の木
    tree((-4.35, .9, 0), 8.6, .36, 1.75, lf, 26, .34, 2); [ball(mat('#d9473f', '#ea6a52', .35), (-4.1 + dx, -.75, z), .2) for dx, z in ((-.7, 6.9), (.5, 7.6), (.95, 6.7), (-.1, 8.4), (.2, 6.1))]
    # 白いさく
    wt = mat('#fbf6ea', '#ffffff', .7, 3, .1); [slab([(x - .17, .1), (x + .17, .1), (x + .17, 1.75), (x, 2.0), (x - .17, 1.75)], -.06, .06, wt, .03) for x in np.arange(-4.8, 1.75, .46)]; [box(wt, (-1.6, .1, z), (6.9, .1, .16), bevel=.03) for z in (.6, 1.4)]
    # 右の小屋（かべに物をかけられる）
    sw = [mat(a, b, .9, 3, .2) for a, b in (('#a8cbc4', '#c0ddd5'), ('#9fc3bd', '#b8d6cf'))]; [box(sw[j % 2], (3.45, .1, .3 + j * .5), (3.5, .3, .48), bevel=.04) for j in range(15)]; wz = wood('#f0e2c8', '#fff5e2', 'z'); [box(wz, (x, .0, 3.8), (.24, .4, 7.6), bevel=.04) for x in (1.75, 4.95)]
    rf = [yarn('#cf5a6e'), yarn('#fff1da')]
    for j in range(6): [ball(rf[(j // 1) % 2], (1.35 + (k + j % 2 * .5) * .46, -.75 + j * .16, 7.35 + j * .33), (.27, .2, .25)) for k in range(9)]
    # しばふ
    box(mat('#86b556', '#a5cb6e', .95, 1), (0, -9, -.1), (12, 21, .2), bevel=0); h = lambda x, y: 0 * x; P = scatter(52000, (-5.1, 5.1), (-18.6, .9), h, lambda x, y: 0 * x + 1, 1); blades(P, .24, mat('#7fb04f', '#bfdc7c', .8, 1.2, trans=.4), .03, seed=2)
    sm = mat('#d5cdbf', '#eae4d8', .9, 2, .4); [prim('cylinder', sm, (x, y, .08), (rx, ry, .22), bevel=.08, radius=1, depth=1) for x, y, rx, ry in ((3.3, -1.0, .75, .8), (2.7, -3.2, .72, .85), (1.9, -5.4, .75, .85), (1.0, -7.7, .78, .9), (.5, -10.2, .75, .9), (-.2, -12.8, .8, .9), (-.7, -15.4, .8, .95))]
    for i in range(46): x = rnd.uniform(-4.9, 4.9); y = rnd.uniform(-17, -.4); flower((x, y, .25), .13, ['#fffaf0', '#ffc9d6', '#ffe39a', '#d9c8f5'][i % 4], i)
    for x, c in ((-3.0, '#f2a6b0'), (-2.0, '#eec05c'), (-.9, '#d9c8f5'), (.2, '#f2a6b0'), (1.2, '#fff3df')): obj(lf[1], (x, -.45, .25), .42, (x, 1, 0)); [_bloom((x + dx, -.85, .55 + dz), c, .17) for dx, dz in ((-.25, 0), (.2, .12), (0, .33))]
    strip('scene-garden')
if __name__ == '__main__':
    for k in sys.argv[1:]: {'attic': attic, 'terrace': terrace, 'garden': garden}[k]()
