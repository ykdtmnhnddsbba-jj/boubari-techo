# ぽちゃまるの部屋と小物。 python3 room.py all  か  python3 room.py wall-wood it-lamp …
# 遠近のないカメラなので、部屋の絵は横にいくつでもつながる（物を置く場所は、よこ10 × たて12。壁と床の絵は、上下に少し広い）
import sys
import lib
from lib import *
from ui import slab, rr, even, felt, flower_big, leaf
T = math.radians(20); W, HH = 10.0, 15.385; LINE = 9.32 / HH        # カメラのかたむき、壁と床の絵の大きさ、そのさかい。物を置く 10×12 の場所（さかいは 7.92）より、上に 1.4、下に 1.985 広い
C, Sn = math.cos(T), math.sin(T)
def light(s=.62, e=3.0): reset(4, '#fff1dc', s); sun((.5, .75, -.85), e, '#ffeccb', 8)
def cam(w, h, cx=0, cz=0): camera((cx, -40 * C, cz + 40 * Sn), (cx, 0, cz), 50, ortho=max(w, h)); lib.sc.camera.data.clip_end = 200
def strip(name, w=1000):
    """壁は z=0 から上、床は z=0 から手前へ。つなぎ目が合うように、左右にもう1つずつ同じ物を置いてから描く"""
    top = LINE * HH; cz = (top - HH / 2) / C; cam(W, HH, 0, cz); render(name, w, round(w * HH / W), True)
WALLH = LINE * HH / C + .3; FLOORD = (1 - LINE) * HH / Sn + .6
def trim(c, c2, y=-.14):
    m = wood(c, c2); box(m, (0, y, .28), (W * 3, .2, .56), bevel=.05); box(m, (0, y - .06, .6), (W * 3, .22, .12), bevel=.04); box(m, (0, y, WALLH - .75), (W * 3, .24, .3), bevel=.06)
def wall_wood():
    light(); ms = [wood(a, b, 'z') for a, b in (('#c99a68', '#e6c090'), ('#bf8f5e', '#ddb584'), ('#d2a573', '#edcb9c'))]
    for k in range(-15, 15): box(ms[k % 10 % 3], (k + .5, .1, WALLH / 2), (.98, .2, WALLH), bevel=.04)
    trim('#8a6040', '#ab7d54'); strip('wall-wood')
def plain(c, c2): box(mat(c, c2, .95, 1.2, .12, bscale=40), (0, .1, WALLH / 2), (W * 3, .2, WALLH), bevel=0)
def wall_flower():
    light(); plain('#f6e3cd', '#f6e3cd')
    for i in range(-10, 10):
        for j in range(6):
            x = i * 1.25 + (j % 2) * .625 + .3; z = 1.5 + j * 1.5
            for k in range(5): a = k * 1.2566 + .3; ball(mat('#e58f94' if (i + j) % 2 else '#f0b565', None, .8), (x + .17 * math.cos(a), -.02, z + .17 * math.sin(a)), (.12, .03, .12))
            ball(mat('#fff3d8', None, .8), (x, -.04, z), (.09, .03, .09)); ball(mat('#8db26a', None, .8), (x + .3, -.01, z - .3), (.14, .02, .07), (0, .7, 0)); ball(mat('#8db26a', None, .8), (x - .3, -.01, z - .3), (.14, .02, .07), (0, -.7, 0))
    trim('#fbf0dc', '#fff8ea'); strip('wall-flower')
def wall_sky():
    light(); 
    for k in range(-15, 15): box(mat('#a9cfd6' if k % 2 else '#bfdde0', None, .95), (k + .5, .1, WALLH / 2), (1, .2, WALLH), bevel=0)
    for i in range(-6, 6):
        for j in range(3):
            x = i * 2.5 + j % 2 * 1.25 + .4; z = 2.6 + j * 2.6; m = mat('#fffdf5', None, .9)
            for dx, dz, r in ((-.3, 0, .2), (0, .1, .29), (.32, 0, .21), (.05, -.08, .24)): ball(m, (x + dx, -.02, z + dz), (r, .05, r * .85))
    trim('#e9dcc2', '#f8efdc'); strip('wall-sky')
def floor_wood():
    light(); ms = [wood(a, b) for a, b in (('#a87449', '#c9976a'), ('#9c6a41', '#bd8a5d'), ('#b27f53', '#d2a276'))]; rnd = random.Random(2)
    for j in range(27):
        off = (j * 3) % 10 / 1.0 % 5
        for k in range(-4, 5): box(ms[(j * 2 + k % 2) % 3], (k * 5 + off, -.36 - j * .72, -.1), (4.96, .69, .2), bevel=.03)
    strip('floor-wood')
def floor_tile():
    light(); a = mat('#f4e7d0', '#fbf2e1', .5, 3); b = mat('#d98d7c', '#e6a592', .5, 3)
    for j in range(17):
        for k in range(-15, 15): box(a if (j + k) % 2 else b, (k + .5, -.6 - j * 1.2, -.1), (.97, 1.16, .2), bevel=.04)
    strip('floor-tile')
def floor_moss():
    light(); h = lambda x, y: 0 * x; box(mat('#7d9f55', '#93b368', .95, 1), (0, -10, -.1), (W * 3, 20, .2), bevel=0)
    P = scatter(44000, (-5, 5), (-18.6, 0), h, lambda x, y: 0 * x + 1, 1); P = np.concatenate([P, P + [10, 0, 0], P - [10, 0, 0]])
    g = blades(P[:44000], .2, mat('#7ba14c', '#bcd676', .8, 1.2, trans=.4), .03, seed=2); [setattr(obj(g.data), 'location', (d, 0, 0)) for d in (-10, 10)]
    rnd = random.Random(4)
    for i in range(56):
        p = (rnd.uniform(-5, 5), rnd.uniform(-17.5, -.6), .2)
        for d in (-10, 0, 10): flower((p[0] + d, p[1], p[2]), .11, ['#fffaf0', '#ffc9d6', '#ffe39a'][i % 3], i)
    strip('floor-moss')
# ---- 部屋の作りつけ（場所ごとに1つ） ----
def sprite(name, f, w, h, px=100, cz=None):
    """w×h は、画面で見た大きさ。下のはしが床につく"""
    h += .7; w += .3; light(); f(); cam(w, h, 0, (h / 2 - .75) / C); render(name, round(w * px), round(h * px), True)
def onwall(name, f, w, h, px=100): light(); f(); cam(w, h, 0, 0); render(name, round(w * px), round(h * px), True)
def curtain(x, s, H, c):
    V = []; F = []; n = 40
    for i in range(n + 1):
        t = i / n
        for j in range(13): v = j / 12; w = .95 * (1 - .32 * math.sin(math.pi * v * .9) ** 2); V.append((x + s * t * w, -.35 - .1 * math.sin(t * 26), H * (.5 - v)))
        if i: F += [((i - 1) * 13 + j, i * 13 + j, i * 13 + j + 1, (i - 1) * 13 + j + 1) for j in range(12)]
    o = obj(mesh(V, F, mat(c, None, .9, 3, .3, sheen=.4, bscale=50), True)); o.modifiers.new('s', 'SOLIDIFY').thickness = .04
def _window():
    fr = wood('#8a5d3c', '#ad7c52'); sk = bpy.data.materials.new('g'); sk.use_nodes = True
    tube([(1.4 * math.cos(a), -.12, .35 + 1.4 * math.sin(a)) for a in np.linspace(0, math.pi, 30)], .13, fr)
    for x in (-1.4, 1.4): box(fr, (x, -.12, -.6), (.26, .28, 1.95))
    box(fr, (0, -.1, -.1), (.1, .14, 3.4)); box(fr, (0, -.1, .3), (2.7, .14, .1)); box(fr, (0, -.1, -.65), (2.7, .14, .1)); box(wood('#8a5d3c', '#ad7c52'), (0, -.3, -1.6), (3.3, .6, .18))
    tube([(-2.25, -.4, 1.95), (2.25, -.4, 1.95)], .07, wood('#8a5d3c', '#ad7c52')); [ball(mat('#e2a43c', None, .4), (x, -.4, 1.95), .14) for x in (-2.3, 2.3)]
    curtain(-2.15, 1, 3.7, '#d9727f'); curtain(2.15, -1, 3.7, '#d9727f')
def _wshelf():
    w = wood('#9a6b45', '#bf8f62')
    for z in (-.95, .55): box(w, (0, -.45, z), (3.3, .9, .14)); [tube([(x, -.02, z - .55), (x, -.05, z - .1), (x, -.7, z - .1)], .06, wood('#7a5033', '#96683f')) for x in (-1.3, 1.3)]
def _door():
    fr = wood('#7a5033', '#96683f', 'z'); o = [(1.15 * math.cos(a), 2.6 + 1.15 * math.sin(a)) for a in np.linspace(0, math.pi, 20)] + [(-1.15, 0), (1.15, 0)]
    slab([(x * 1.17, z * 1.05 if z else 0) for x, z in o], -.1, .1, fr, .05); slab(o, -.22, .05, wood('#4f8069', '#75a689', 'z'), .05)
    for x in (-.55, 0, .55): box(wood('#406b57', '#5b8a71', 'z'), (x, -.225, 1.6), (.04, .03, 3), bevel=.01)
    slab([(.42 * math.cos(a), 2.7 + .42 * math.sin(a)) for a in np.linspace(0, 6.28, 28, endpoint=False)], -.3, 0, fr, .03); slab([(.33 * math.cos(a), 2.7 + .33 * math.sin(a)) for a in np.linspace(0, 6.28, 28, endpoint=False)], -.33, 0, mat('#ffe2a0', None, emit=.8), .02); ball(mat('#e9bf62', None, .3, metal=1), (.82, -.35, 1.55), .1)
# ---- 小物 ----
def shade(c, prof, p, m=None): return lathe(prof, m or yarn(c), p, n=48)
def ringstack(prof, c, r=.1, cols=None, p=(0, 0, 0)):
    """かぎ針の、わを重ねた面。prof は (半径, 高さ)"""
    for i, (R, z) in enumerate(prof):
        n = max(10, int(R * 26)); m = yarn((cols or [c])[i % len(cols or [c])]); P = []
        for k in range(n * 8): a = k / (n * 8) * 6.2832; q = 1 + .035 / max(R, .2) * math.sin(a * n); P.append((p[0] + R * q * math.cos(a), p[1] + R * q * math.sin(a), p[2] + z + .02 * math.cos(a * n)))
        tube(P, r, m, True, res=2)
def ami(p, s, body, belly, ears, col2=None, face=True):
    """あみぐるみ"""
    def sph(c, R, cc, sq=1):
        n = max(7, int(R * 16)); ringstack([(R * math.sin(math.pi * (i + .5) / n), R * sq * -math.cos(math.pi * (i + .5) / n)) for i in range(n)], cc, R * .13, p=c); ball(yarn(cc), c, (R * .96, R * .96, R * .96 * sq))
    x, y, z = p; sph((x, y, z + .5 * s), .5 * s, body); sph((x, y - .04 * s, z + 1.24 * s), .5 * s, body); dk = mat('#2c1c14', None, .15)
    for q in (-1, 1): sph((x + q * .36 * s, y, z + 1.68 * s), .16 * s, body); sph((x + q * .47 * s, y - .15 * s, z + .62 * s), .17 * s, body); sph((x + q * .28 * s, y - .42 * s, z + .16 * s), .2 * s, body); ball(dk, (x + q * .2 * s, y - .56 * s, z + 1.33 * s), .062 * s); ball(mat('#f0a49a', None, .9), (x + q * .31 * s, y - .5 * s, z + 1.16 * s), (.075 * s, .04 * s, .05 * s))
    ball(yarn(belly), (x, y - .44 * s, z + 1.13 * s), (.2 * s, .17 * s, .15 * s)); ball(mat('#4a2c1e', None, .3), (x, y - .61 * s, z + 1.18 * s), (.06 * s, .04 * s, .042 * s)); ball(yarn(belly), (x, y - .36 * s, z + .5 * s), (.34 * s, .27 * s, .34 * s))
def _stool():
    lathe([(0, 0), (.95, 0), (.88, .15), (.82, .7), (.86, 1.0), (.8, 1.05), (0, 1.05)], mat('#6f4d35', '#a27a55', .9, 2, .8, stretch=(5, 5, .8)), wob=.03); ringstack([(r, 1.12 + .05 * (1 - r)) for r in np.linspace(.06, .82, 7)], 0, .085, ['#fff1da', '#d9727f'])
def _basket():
    for j in range(9): R = .72 + .2 * j / 8; tube([((R + .05 * (-1) ** (i + j)) * math.cos(i / 36 * 6.283), (R + .05 * (-1) ** (i + j)) * math.sin(i / 36 * 6.283), .08 + j * .12) for i in range(36)], .075, yarn(['#b98350', '#d6a971'][j % 2]), True)
    lathe([(0, .05), (.7, .05), (.88, .9), (0, .7)], mat('#8d6239'))
    for x, y, z, r, c in ((-.42, -.2, 1.15, .42, '#cf5a6e'), (.4, -.25, 1.1, .4, '#4f9a98'), (0, .35, 1.25, .45, '#eec05c'), (.02, -.1, 1.55, .34, '#8b8fc7')): yarnball((x, y, z), r, c, tail=False, seed=int(r * 100))
def _cushion():
    def f(u, v):
        a, b = u * 6.2832, (v - .5) * math.pi; q = abs(math.cos(a)) ** 3 + abs(math.sin(a)) ** 3; R = 1.15 * math.cos(b) ** .55 / q ** (1 / 3) if math.cos(b) > 0 else 0; d = Vector((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b) * 1.4 + .001)).normalized(); return (R * math.cos(a), R * math.sin(a), .48 + .46 * math.sin(b)), d
    knit(lambda u, v: f(-u, min(.985, max(.015, v))), 40, 13, .062, yarn('#e9a2a8')); ball(yarn('#d98890'), (0, 0, .48), (1.05, 1.05, .4)); ball(yarn('#fff1da'), (0, 0, .92), (.17, .17, .1))
def _lamp():
    lathe([(0, 0), (.62, 0), (.64, .08), (.5, .16), (.2, .24), (.17, 1.2), (.2, 2.2), (0, 2.25)], mat('#f3e7cf', '#fff8ea', .7, 3, .15)); q = mat('#f4a98f', '#e77e70', .5, 2, emit=.55)
    lathe([(.18, 1.95), (.95, 1.8), (1.12, 1.88), (1.1, 2.1), (.9, 2.5), (.5, 2.82), (0, 2.92)], q); [ball(mat('#fff4dc', None, .8, emit=.7), (1.05 * math.sin(t) * math.cos(a), 1.05 * math.sin(t) * math.sin(a), 1.95 + .95 * math.cos(t)), .1) for a, t in ((-1.6, .9), (-.9, 1.15), (-2.3, 1.2), (-1.2, .5), (-2.2, .6), (-.3, 1.1), (-2.9, 1.0), (0, .2))]; lamp((0, -.6, 1.6), 14)
def _plant():
    ringstack([(.42 + .16 * i / 7, .08 + i * .12) for i in range(8)], 0, .08, ['#5f9fa8', '#5f9fa8', '#f6e7cf']); lathe([(0, 0), (.42, 0), (.55, .85), (0, .85)], mat('#6b4a33')); g = [mat('#4a8a48', '#8fc068', .6, 2, trans=.2), mat('#3c7550', '#6ba877', .6, 2, trans=.2)]
    for i in range(13):
        a = i * 2.4; h = 1.5 + .11 * i; r = .35 + .5 * (1 - i / 13); x, y = r * math.cos(a), r * math.sin(a); tube([(0, 0, .85), (x * .4, y * .4, h * .75), (x, y, h)], .03, g[1]); d = mesh([(0, -.03, 0), (.3, 0, .32), (.75, 0, .3), (1.05, 0, 0), (.75, 0, -.3), (.3, 0, -.32)], [(0, 1, 2, 3, 4, 5)], g[i % 2]); obj(d, (x, y - .1, h), .85, (.5 * math.sin(a * 2), -.5, a if math.sin(a) < .6 else a + 1))
def _table():
    w = wood('#a87449', '#cf9d6e'); lathe([(0, 1.32), (1.35, 1.32), (1.4, 1.38), (1.4, 1.46), (1.33, 1.52), (0, 1.52)], w, n=60); lathe([(0, 0), (.7, 0), (.68, .1), (.25, .22), (.17, .6), (.17, 1.0), (.4, 1.32), (0, 1.33)], w); ringstack([(r, 1.56) for r in np.linspace(.08, .95, 8)], 0, .05, ['#fff5e4'])
    for x, y in ((-.5, -.35), (.55, -.2)): _cup0((x, y, 1.6), .5)
    lathe([(0, 0), (.28, 0), (.42, .18), (.4, .4), (.2, .55), (.08, .6), (0, .68)], mat('#7fb0a8', '#9cc6bd', .3), (0, .35, 1.6), 1.1); tube([(.4, .35, 1.75), (.62, .35, 1.9), (.7, .35, 2.1)], .07, mat('#7fb0a8', None, .3)); tube([(-.4 - .22 * math.sin(a), .35, 1.88 + .2 * math.cos(a)) for a in np.linspace(0, 3.14, 12)], .05, mat('#7fb0a8', None, .3))
def _cup0(p, s): x, y, z = p; lathe([(0, 0), (.5, 0), (.62, .06), (.2, .05), (0, .05)], mat('#fff8ec', None, .3), p, s); lathe([(0, .08), (.2, .08), (.36, .28), (.4, .55), (.36, .55), (.3, .42), (0, .42)], mat('#fff8ec', None, .3), p, s); lathe([(0, .44), (.33, .44)], mat('#a8602c', None, .2), p, s); tube([(x + s * (.4 + .16 * math.sin(a)), y, z + s * (.32 + .14 * math.cos(a))) for a in np.linspace(0, 3.14, 12)], .045 * s, mat('#fff8ec', None, .3)); tube([(x + s * .385 * math.cos(a), y + s * .385 * math.sin(a), z + s * .4) for a in np.linspace(0, 6.28, 30)], .02 * s, mat('#d9727f', None, .4), True)
def _stove():
    k = mat('#4a4a4e', '#66666a', .55, 4, .15); lathe([(0, .45), (.95, .45), (1.02, .55), (1.02, 1.95), (.95, 2.05), (0, 2.1)], k, n=48); [tube([(.75 * math.cos(a), .75 * math.sin(a), .5), (.95 * math.cos(a), .95 * math.sin(a), 0)], .09, k) for a in (-2.4, -.75, .75, 2.4)]
    lathe([(0, 2.05), (.26, 2.05), (.26, 4.6), (0, 4.6)], k); box(k, (0, -1.0, 1.25), (1.1, .16, 1.05), bevel=.08); box(mat('#ffb04a', '#ff7a2c', .6, 2.5, emit=1.5), (0, -1.08, 1.28), (.82, .08, .74), bevel=.03); [tube([(x, -1.15, .95), (x, -1.15, 1.62)], .03, k) for x in (-.2, .2)]; ball(mat('#d9ac55', None, .3, metal=1), (.68, -1.12, 1.3), .07); box(mat('#a9826a', '#c79f86', .9, 3, .2), (0, -.1, .02), (2.6, 2.2, .1)); lamp((0, -1.8, 1.0), 10, '#ff9a45')
    lathe([(0, 0), (.33, 0), (.42, .2), (.3, .42), (0, .45)], mat('#c9483f', '#dc6a5c', .3), (.35, -.25, 2.1), .9); tube([(.35 + .33 * math.cos(a), -.25, 2.45 + .28 * math.sin(a)) for a in np.linspace(0, 3.14, 14)], .035, k)
def _wheel():
    w = wood('#8f5f3b', '#b98458'); c = (-.35, 0, 1.75)
    for q, th in ((1.12, .1), (.95, .05)): tube([(c[0] + q * math.cos(a), 0, c[2] + q * math.sin(a)) for a in np.linspace(0, 6.283, 60, endpoint=False)], th, w, True)
    for k in range(10): a = k * .628; tube([c, (c[0] + 1.08 * math.cos(a), 0, c[2] + 1.08 * math.sin(a))], .04, w)
    prim('cylinder', w, c, (.17, .17, .22), (math.pi / 2, 0, 0), radius=1, depth=2); box(w, (.15, 0, .85), (2.9, .5, .16), (0, .12, 0)); [tube([(x, y, .85), (x * 1.15, y * 1.8, 0)], .07, w) for x in (-1.1, 1.3) for y in (-.18, .18)]; [tube([(c[0], y, .85), (c[0], y, 1.8)], .07, w) for y in (-.3, .3)]
    tube([(1.35, 0, .75), (1.35, 0, 1.7)], .07, w); yarnball((1.35, 0, 1.75), .3, '#f3e2c4', tail=False); tube([(1.3, -.02, 2.02), (.4, -.02, 2.7), (-.2, -.02, 2.88)], .025, yarn('#f3e2c4')); yarnball((1.1, -.8, .28), .28, '#cf5a6e', seed=3)
def _bed():
    w = wood('#9a6b45', '#c39365', 'z'); box(w, (-2.05, 0, 1.1), (.25, 1.9, 2.2), bevel=.12); box(w, (2.05, 0, .75), (.22, 1.9, 1.5), bevel=.1); box(w, (0, 0, .55), (4, 1.8, .4)); box(mat('#fff6e6', None, .95, 3, .2), (0, 0, .95), (3.9, 1.75, .5), bevel=.2); box(mat('#fffaf0', None, .95, 3, .2), (-1.45, 0, 1.35), (.95, 1.3, .42), bevel=.19)
    cs = ['#5f9fa8', '#f6e7cf', '#d9727f', '#f6e7cf', '#e2a43c', '#f6e7cf']; knit(lambda u, v: ((-.75 + 2.65 * v, *((-1.0, 1.28 - (.25 - u) * 3.6) if u < .25 else (-1.0 + (u - .25) * 2.67, 1.28 + .05 * math.sin(u * 9)))), Vector((0, -1, 0) if u < .25 else (0, 0, 1))), 26, 20, .066, [yarn(cs[j // 2 % 6]) for j in range(20)], wrap=False); box(yarn('#cbb99a'), (.58, 0, .95), (2.6, 1.9, .58), bevel=.05)
def _bear(): ami((0, 0, 0), 1.25, '#c08a5a', '#f0dcb8', 1); [tube([(.52 * math.cos(a), .52 * math.sin(a) - .03, 1.12) for a in np.linspace(0, 6.28, 30)], .09, yarn('#c94f64'), True), tube([(.2, -.55, 1.1), (.32, -.72, .7)], .1, yarn('#c94f64'))]
def _pouf(): 
    def f(u, v): a = -u * 6.2832; b = (min(.99, max(.01, v)) - .5) * math.pi; R = 1.15 * math.cos(b) ** .5; return (R * math.cos(a), R * math.sin(a), .72 + .7 * math.sin(b)), Vector((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b)))
    knit(f, 20, 9, .115, yarn('#8fb573')); ball(yarn('#7ba160'), (0, 0, .72), (1.04, 1.04, .62)); prim('cylinder', wood('#9a6b45', '#c39365'), (0, 0, 1.45), (.22, .22, .05), radius=1, depth=1)
def _frame():
    slab(rr(2.0, 2.3, .12), -.1, .1, wood('#8a5d3c', '#b98458'), .05); slab(rr(1.62, 1.92, .05), -.13, .05, mat('#fdf4df', '#f4e6c8', .9, 2), .01); lathe([(.0, 0), (.2, 0), (.15, .4), (0, .45)], mat('#f1e3c8'), (0, -.12, -.62), (1, .15, 1.3)); lathe([(0, 0), (.62, 0), (.6, .2), (.35, .52), (0, .62)], mat('#c9483f', '#dc6a5c', .6), (0, -.12, -.1), (1, .15, 1)); [ball(mat('#fff5e2'), (x, -.24, z), (.08, .02, .08)) for x, z in ((-.25, .12), (.1, .3), (.3, .06), (-.02, .05))]; [ball(mat('#8db26a'), (x, -.13, -.68), (.22, .02, .09)) for x in (-.45, .45, 0)]
def _clock():
    lathe([(0, -.1), (1.05, -.1), (1.08, .02), (1.0, .12), (0, .12)], mat('#7a5236', '#a87a52', .85, 2, .6), r=(math.pi / 2, 0, 0), n=60, wob=.02); lathe([(0, .13), (.86, .13)], mat('#fbf0d9', '#f3e2bf', .8, 1.5), r=(math.pi / 2, 0, 0), n=50); [ball(mat('#c94f64' if k % 3 == 0 else '#8a5d3c', None, .5), (.7 * math.cos(k * .5236), -.16, .7 * math.sin(k * .5236)), .075 if k % 3 == 0 else .045) for k in range(12)]
    tube([(0, -.2, 0), (-.3, -.2, .28)], .05, wood('#5a3a26', '#6d4a33')); tube([(0, -.22, 0), (.2, -.22, .58)], .04, wood('#5a3a26', '#6d4a33')); ball(mat('#d9ac55', None, .3, metal=1), (0, -.24, 0), .08); leaf((.0, .95), .5, .6, mat('#6ba35a', '#9cc46e'), -.1); leaf((.0, .95), 2.6, .6, mat('#6ba35a', '#9cc46e'), -.1)
def _garland():
    P = [(x, -.1, .75 - .75 * math.sin((x + 2.1) / 4.2 * math.pi)) for x in np.linspace(-2.1, 2.1, 40)]; tube(P, .035, yarn('#f2e4c6'))
    for i, c in enumerate(('#cf5a6e', '#eec05c', '#4f9a98', '#fff1da', '#8b8fc7', '#e58f94', '#8fb573')):
        x = -1.8 + i * .6; z = .75 - .75 * math.sin((x + 2.1) / 4.2 * math.pi) - .3
        if i % 2: yarnball((x, -.12, z), .24, c, tail=False, turns=5, groups=5, seed=i)
        else: g = np.random.default_rng(i); ball(yarn(c), (x, -.12, z), .17); [tube([Vector((x, -.12, z)), Vector((x, -.12, z)) + Vector(g.normal(size=3)).normalized() * .27], .022, yarn(c), res=1) for _ in range(170)]
def _wreath():
    rnd = random.Random(3); g = [mat('#4f8a45', '#8dbb5e', .7, 2), mat('#3c7550', '#6ba877', .7, 2), mat('#86a94c', '#bcd06e', .7, 2)]; tube([(.8 * math.cos(a), 0, .8 * math.sin(a)) for a in np.linspace(0, 6.28, 40)], .09, wood('#7a5033', '#96683f'), True)
    for i in range(40): a = i * .157; leaf((.8 * math.cos(a), .8 * math.sin(a)), a + rnd.choice((-.9, .9, 1.6, -1.7)) + .3, .42, g[i % 3], -.05 - .1 * rnd.random())
    n = set(lib.sc.collection.objects); flower_big((0, 0), .5); m = [o for o in lib.sc.collection.objects if o not in n]; [setattr(o, 'location', (-.55, .1, -.62)) for o in m]; [ball(mat('#c23a4e', '#dc5a63', .3), (.8 * math.cos(a), -.25, .8 * math.sin(a)), .1) for a in (.3, .5, 1.4, 1.6, 2.6, 5.3, 5.5)]
def _tapestry():
    tube([(-1.15, -.05, 1.35), (1.15, -.05, 1.35)], .07, wood('#8a5d3c', '#b98458')); [ball(mat('#e2a43c', None, .4), (x, -.05, 1.35), .12) for x in (-1.2, 1.2)]; tube([(-.9, 0, 1.4), (0, .02, 1.95), (.9, 0, 1.4)], .03, yarn('#e0c493'))
    H = ['............', '...#....#...', '..###..###..', '.##########.', '.##########.', '..########..', '...######...', '....####....', '.....##.....', '............', '#.#.#.#.#.#.', '.#.#.#.#.#.#']
    for j in range(12):
        for i in range(12): c = H[j][i] == '#'; box(yarn('#cf5a6e' if c else '#fff3de'), (-.92 + i * .167, -.04, 1.2 - j * .185), (.158, .1, .175), bevel=.035)
    [tube([(-.92 + i * .167, -.04, -.95), (-.92 + i * .167 + .02, -.05, -1.3)], .035, yarn('#fff3de')) for i in range(12)]
def _hoop():
    tube([(1.0 * math.cos(a), -.08, math.sin(a)) for a in np.linspace(0, 6.28, 50)], .09, wood('#b98350', '#dcae78'), True); lathe([(0, 0), (.98, 0)], mat('#fff8ea', None, .95, 60, .3), r=(math.pi / 2, 0, 0), n=50); box(mat('#d9ac55', None, .3, metal=1), (0, -.08, 1.14), (.2, .12, .16)); g = mat('#5c9450', '#86b56a'); tube([(0, -.05, -.65), (.05, -.05, -.1), (0, -.05, .35)], .035, g); [leaf(p, a, .38, g, -.06) for p, a in (((0, -.4), .5), ((.03, -.2), 2.6), ((.04, 0), .7))]
    for x, z, c, s in ((0, .42, '#e58f94', .28), (-.45, .1, '#eec05c', .2), (.48, .16, '#8b8fc7', .2)): [ball(yarn(c), (x + s * .75 * math.cos(k * 1.047), -.07, z + s * .75 * math.sin(k * 1.047)), (s * .42, .05, s * .42)) for k in range(6)]; ball(yarn('#fff3d0'), (x, -.12, z), (s * .4, .06, s * .4))
def _cup(): _cup0((0, 0, 0), 1.3)
def _jar():
    lathe([(0, 0), (.5, 0), (.56, .08), (.56, .85), (.42, 1.05), (.42, 1.12), (.38, 1.12), (.38, 1.03), (.5, .83), (.5, .1), (0, .08)], mat('#f2fbff', None, .05, Transmission_Weight=1) if False else _glass()); rnd = random.Random(1)
    for i in range(46): a = rnd.uniform(0, 6.3); r = .4 * math.sqrt(rnd.random()); prim('cylinder', mat(['#cf5a6e', '#eec05c', '#4f9a98', '#8b8fc7', '#fff1da', '#8fb573'][i % 6], None, .35), (r * math.cos(a), r * math.sin(a), .16 + i * .013), (.13, .13, .035), (rnd.uniform(-.7, .7), rnd.uniform(-.7, .7), 0), .01, 2, radius=1, depth=2, vertices=24)
    prim('cylinder', yarn('#d9727f'), (0, 0, 1.17), (.47, .47, .1), bevel=.05, radius=1, depth=1.5); ringstack([(.46, 1.1)], '#fff1da', .05)
def _glass():
    m = bpy.data.materials.new('gl'); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; t = N.new('ShaderNodeBsdfTransparent'); g = N.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = .08; f = N.new('ShaderNodeLayerWeight'); f.inputs[0].default_value = .35; x = N.new('ShaderNodeMixShader'); t.inputs[0].default_value = (.93, .98, .97, 1); L.new(f.outputs['Facing'], x.inputs[0]); L.new(t.outputs[0], x.inputs[1]); L.new(g.outputs[0], x.inputs[2]); L.new(x.outputs[0], N['Material Output'].inputs[0]); return m
def _yarn3(): yarnball((-.5, 0, .42), .42, '#cf5a6e', tail=False); yarnball((.42, 0, .42), .42, '#4f9a98', tail=False, seed=4); yarnball((-.04, .05, 1.08), .4, '#eec05c', tail=False, seed=7)
def _lantern(): lantern((0, 0, 0), 1.5, 1.4); lamp((0, -.7, .5), 3)
def _books():
    for i, (c, w, h, a) in enumerate((('#b8505f', 1.5, .27, .05), ('#4f8a80', 1.35, .22, -.12), ('#e2a43c', 1.2, .25, .1))): z = [.14, .39, .63][i]; box(mat(c, None, .6), (0, 0, z), (w, 1.0, h), (0, 0, a), .03); box(mat('#fdf5e4', None, .9), (.04, -.03, z), (w - .04, 1.0, h - .08), (0, 0, a), .01)
    yarnball((-.15, 0, 1.02), .26, '#fff1da', tail=False); needle2((.55, -.1, 1.3), (-.6, -.2, .95))
def needle2(a, b, cap='#cf5a6e', c='#e2bd82', r=.045): tube([a, Vector(a).lerp(Vector(b), .9), b], r, wood(c, '#f0d6a4', 'z'), radii=[1, 1, .25]); ball(mat(cap, None, .4), a, r * 2.3)
def _trophy():
    g = mat('#d9a83c', '#f0cc68', .28, 3, metal=1); prim('cylinder', wood('#6d4930', '#8c6443'), (0, 0, .15), (.62, .62, .3), bevel=.06, radius=1, depth=1); lathe([(0, .3), (.32, .3), (.12, .45), (.1, .7), (.3, .85), (.52, 1.1), (.56, 1.4), (.5, 1.4), (.4, 1.12), (0, 1.0)], g); yarnball((0, 0, 1.5), .42, '#e9b94c', tail=False, seed=9)
    for s in (-1, 1): tube([(s * .75, .05, 2.35), (s * -.25, -.1, 1.3)], .045, g); ball(g, (s * .75, .05, 2.35), .11)
def _cactus():
    ringstack([(.36 + .1 * i / 5, .07 + i * .11) for i in range(6)], 0, .07, ['#e08a5c', '#e08a5c', '#fff1da']); lathe([(0, 0), (.36, 0), (.45, .6), (0, .6)], mat('#6b4a33'))
    def c(p, r, h): n = int(h / .11); ringstack([(r * math.sqrt(max(.03, 1 - max(0, (i - n + 3) / 3.2) ** 2)), i * .11) for i in range(n)], 0, .075, ['#6fa565', '#7db571'], p); lathe([(0, 0), (r, 0), (r, h * .8), (0, h)], yarn('#5f9456'), p)
    c((0, 0, .6), .3, 1.05); c((.42, 0, .95), .14, .5); c((-.4, 0, .85), .14, .42); [ball(yarn('#e58f94'), (.02 + .1 * math.cos(k * 1.26), .1 * math.sin(k * 1.26), 1.75), .09) for k in range(5)]
def _meri(): relief('meri', 1.98, (0, 0, .02), .45, knit_=2)
def _snow():
    lathe([(0, 0), (.6, 0), (.62, .12), (.52, .3), (0, .32)], wood('#8a5d3c', '#b98458')); ball(mat('#fdfdf8', None, .9), (0, 0, .5), (.5, .5, .22)); ball(_glass(), (0, 0, .85), .62); ball(mat('#f7e8cc'), (0, 0, .72), (.2, .2, .2)); lathe([(.3, 0), (.24, .2), (.1, .42), (0, .5)], yarn('#cf5a6e'), (0, 0, .78)); ball(yarn('#fff5e4'), (0, 0, 1.3), .07); [ball(mat('#ffffff', None, .8, emit=.3), (.45 * math.cos(k * 2.4) * (k % 5 + 1) / 5, -.2, .75 + (k * .37 % .6)), .022) for k in range(22)]
# ---- 季節の小物 ----
def _tree():
    ringstack([(.5 + .1 * i / 5, .08 + i * .13) for i in range(6)], 0, .085, ['#b98350', '#d6a971']); lathe([(0, 0), (.5, 0), (.6, .75), (0, .75)], mat('#6b4a33')); tube([(0, 0, .7), (0, 0, 1.5)], .16, wood('#6b4a33', '#8a6242', 'z')); rnd = random.Random(5)
    P = []; 
    for k, (z0, R, h) in enumerate(((1.05, 1.5, 1.35), (1.95, 1.2, 1.2), (2.75, .88, 1.1))): ringstack([(R * (1 - .8 * i / 11) + .03, z0 + h * i / 11) for i in range(12)], 0, .1, ['#4b8658', '#57966a']); lathe([(0, 0), (R * .96, 0), (R * .2, h), (0, h)], yarn('#3c7048'), (0, 0, z0)); P += [(R * 1.02 * (1 - .8 * t), z0 + h * t, a) for t, a in ((.06, -2.6 + k * .3), (.06, -1.9 + k * .2), (.06, -1.1 - k * .1), (.1, -.5), (.45, -2.2), (.45, -1.3), (.5, -.8))]
    for i, (r, z, a) in enumerate(P): yarnball((r * math.cos(a), r * math.sin(a) - .04, z), .13, ['#cf4a55', '#eec05c', '#fff1da', '#8b8fc7'][i % 4], tail=False, turns=4, groups=4, seed=i)
    st = [(q * math.cos(a), q * math.sin(a)) for a, q in ((math.pi / 2 + k * math.pi / 5, .4 if k % 2 == 0 else .18) for k in range(10))]; o = slab(st, -.09, .09, mat('#f3c84e', '#ffe08a', .5, 2, emit=.35), .05); o.location = (0, -.05, 4.05); lamp((0, -1, 4), 5)
def _stocking():
    N = 34
    for i in range(N):
        t = i / (N - 1); r = .47
        if t < .52: x, z, th = 0, 1.05 - t / .52 * 1.5, 0
        elif t < .78: th = (t - .52) / .26 * 1.5; x, z = .52 - .52 * math.cos(th), -.45 - .52 * math.sin(th)
        else: th = 1.5; x = .48 + (t - .78) / .22 * .55; z = -.97; r = .47 * math.sqrt(max(.12, 1 - ((t - .78) / .24) ** 2))
        k = 1.13 if i < 5 else 1; c = '#fff5e4' if i < 5 or i in (9, 10, 14, 15) or t > .86 else '#c9404c'
        tube([(x + math.cos(th) * r * k * math.cos(a), -.3 * k * math.sin(a) - .05, z + math.sin(th) * r * k * math.cos(a)) for a in np.linspace(0, 6.2832, 40, endpoint=False)], .075, yarn(c), True)
    tube([(-.5, -.05, 1.1), (-.62, -.05, 1.4), (-.45, -.05, 1.5), (-.4, -.05, 1.1)], .05, yarn('#c9404c')); leaf((.15, 1.15), .5, .5, mat('#3c7550', '#6ba877'), -.45); leaf((.15, 1.15), 2.4, .5, mat('#4f8a45', '#8dbb5e'), -.45); [ball(mat('#c23a4e', '#dc5a63', .3), (x, -.58, z), .09) for x, z in ((.1, 1.12), (.24, 1.2))]
def _snowman():
    m = mat('#f6f8f8', '#ffffff', .95, 3, .25); ball(m, (0, 0, .78), .85); ball(m, (0, 0, 1.95), .6); [ball(mat('#33241c', None, .3), (x, -.55, 2.08), .06) for x in (-.2, .2)]; lathe([(0, 0), (.08, 0), (0, .5)], mat('#e58a3c', '#f0a35a'), (0, -.55, 1.93), r=(math.pi / 2, 0, 0)); [ball(yarn(c), (0, -.84, z), .08) for z, c in ((1.05, '#cf4a55'), (.7, '#4f9a98'))]
    for j in range(3): tube([((.56 + .03 * (j % 2)) * math.cos(a), (.56 + .03 * (j % 2)) * math.sin(a), 1.42 + j * .11) for a in np.linspace(0, 6.28, 40)], .1, yarn('#4f8a6a'), True)
    tube([(.25, -.6, 1.45), (.38, -.82, 1.1), (.36, -.88, .8)], .13, yarn('#4f8a6a')); ringstack([(.6 * math.cos(i / 10 * 1.45), 2.3 + .55 * math.sin(i / 10 * 1.45)) for i in range(11)], 0, .08, ['#cf4a55', '#cf4a55', '#fff5e4']); lathe([(0, 0), (.58, 0), (.4, .4), (0, .52)], yarn('#cf4a55'), (0, 0, 2.3)); ball(yarn('#fff5e4'), (0, 0, 2.95), .17); [tube([(s * .75, 0, 1.15), (s * 1.2, -.1, 1.6), (s * 1.35, -.1, 1.9)], .04, wood('#6b4a33', '#8a6242')) for s in (-1, 1)]
def _kagami():
    w = wood('#d9b98a', '#f0dcb4'); box(w, (0, 0, .28), (1.5, 1.2, .56), bevel=.03); box(w, (0, 0, .62), (1.9, 1.5, .1), bevel=.03); box(mat('#fffdf6', None, .9), (0, -.1, .69), (1.5, 1.35, .03)); box(mat('#d2404a', None, .9), (0, -.78, .55), (.5, .03, .32), (0, .78, 0), .01); m = mat('#fbf7ec', '#fffdf6', .7, 2, .05); ball(m, (0, 0, .98), (.72, .72, .33)); ball(m, (0, 0, 1.42), (.52, .52, .26)); ball(mat('#ee8f2f', '#f7a94c', .45, 20, .15), (0, 0, 1.86), (.28, .28, .24)); leaf((.03, 2.05), .5, .5, mat('#4f8a45', '#8dbb5e'), -.05); tube([(0, 0, 2.05), (0, 0, 2.16)], .03, wood('#6b4a33', '#8a6242'))
def _daruma():
    ball(mat('#cc3f45', '#dc5a58', .55, 2), (0, 0, .72), (.76, .72, .74)); ball(mat('#fbe9d3'), (0, -.42, .88), (.5, .36, .38)); [ball(mat('#fffdf6', None, .5), (x, -.72, .95), (.14, .06, .14)) for x in (-.2, .2)]; [ball(mat('#2c1c14', None, .3), (x, -.785, .95), .055) for x in (-.2, .2)]; [tube([(s * .1, -.75, 1.16), (s * .22, -.72, 1.21), (s * .35, -.65, 1.13)], .035, mat('#2c1c14')) for s in (-1, 1)]; tube([(-.1, -.8, .72), (0, -.81, .68), (.1, -.8, .72)], .025, mat('#b5303c')); [ball(mat('#ef9b95'), (x, -.7, .8), (.08, .04, .05)) for x in (-.33, .33)]
    g = mat('#eebf52', None, .4); [tube([(s * .45, -.57, .55), (s * .55, -.46, .3), (s * .3, -.62, .2)], .035, g) for s in (-1, 1)]; ball(g, (0, -.7, .35), (.12, .05, .12))
def _rabbit():
    m = mat('#f6f8f8', '#ffffff', .95, 3, .2); ball(m, (0, 0, .5), (.95, .7, .55)); g = mat('#4f8a45', '#8dbb5e', .5, 2); [leaf((s * .1 - .3, .85), 1.57 + s * -.35, .7, g, -.3) for s in (-1, 1)]; [ball(mat('#c9303c', None, .25), (x, -.58, .62), .075) for x in (-.6, -.12)]; ball(mat('#ef9b95'), (-.37, -.68, .5), (.06, .04, .04)); ball(m, (.85, 0, .55), .2); box(wood('#8a5d3c', '#b98458'), (0, 0, -.02), (2.3, 1.5, .1), bevel=.04)
def rug(name, cols, petals=0):
    light(); R = np.linspace(.1, 2.6, 17)
    for i, r in enumerate(R):
        n = max(8, int(r * 15)); m = yarn(cols[i % len(cols)]); amp = .05 if not petals else .05 + .22 * (i / 17) ** 2; tube([((r + (amp * math.cos(a * petals) if petals else 0) + .035 * math.sin(a * n)) * math.cos(a), (r + (amp * math.cos(a * petals) if petals else 0) + .035 * math.sin(a * n)) * math.sin(a), .06 + .02 * math.cos(a * n)) for a in np.linspace(0, 6.2832, n * 8, endpoint=False)], .095, m, True, res=2)
    cam(6, 2.3); render(name, 600, 230, True)
def icon(name, f, w, h, lift=.5): light(); f(); cam(w, h, 0, (h / 2 - lift) / C); render(name, 240, round(240 * h / w), True)
def _s_house(): cottage((0, 0, 0), 1)
def _s_note():
    e = set(lib.sc.collection.objects); box(mat('#c9505f', '#d8646f', .7, 3), (0, 0, 1.2), (2.0, .34, 2.4), bevel=.1); box(mat('#fdf5e4', None, .9), (.06, -.02, 1.2), (1.94, .24, 2.28), bevel=.03); box(mat('#c9505f', '#d8646f', .7, 3), (0, -.2, 1.2), (2.0, .08, 2.4), bevel=.04); box(mat('#fdf5e4', None, .9), (.12, -.26, 1.45), (1.2, .05, 1.0), bevel=.02)
    for j in range(3):
        for i in range(4): box(yarn(['#8fb573', '#eec05c', '#e58f94'][(i + j) % 3]), (-.32 + i * .3, -.31, 1.77 - j * .3), (.22, .06, .22), bevel=.02)
    [tube([(-1.0 + .12 * math.cos(a), -.05 + .26 * math.sin(a), z) for a in np.linspace(0, 6.28, 16)], .045, mat('#d9ac55', None, .3, metal=1)) for z in (.5, .97, 1.43, 1.9)]; needle2((1.15, -.45, 2.5), (.2, -.45, .25), '#4f9a98', r=.075); yarnball((.75, -.5, .38), .4, '#eec05c', tail=False, seed=5)
def awning(w, y, z, n=9):
    for i in range(n):
        x0 = -w / 2 + w * i / n; x1 = x0 + w / n; V = []; F = []; m = mat('#cf5a64' if i % 2 == 0 else '#fff3de', None, .9, 3, .15, bscale=50)
        for j in range(9): t = j / 8; V += [(x0, y - 1.5 * t, z - .95 * t - .1 * math.sin(t * 3.1)), (x1, y - 1.5 * t, z - .95 * t - .1 * math.sin(t * 3.1))]
        F = [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(8)]; o = obj(mesh(V, F, m, True)); o.modifiers.new('s', 'SOLIDIFY').thickness = .06; q = prim('cylinder', m, ((x0 + x1) / 2, y - 1.5, z - .98), (w / n / 2, w / n / 2, .05), (math.pi / 2, 0, 0), radius=1, depth=1)
def _s_shop():
    w = wood('#9a6b45', '#c39365'); box(w, (0, -.2, .6), (3, 1.1, 1.2), bevel=.06); box(wood('#c39365', '#e0b88a'), (0, -.25, 1.25), (3.3, 1.4, .16), bevel=.05); [box(wood('#7a5033', '#96683f', 'z'), (x, .2, 1.6), (.16, .16, 3.2), bevel=.03) for x in (-1.45, 1.45)]; awning(3.6, .4, 3.5, 7); yarnball((-.75, -.4, 1.7), .4, '#4f9a98', tail=False); yarnball((.05, -.45, 1.65), .36, '#eec05c', tail=False, seed=3); yarnball((.8, -.4, 1.7), .4, '#cf5a6e', tail=False, seed=6)
def shop_back():
    light(.55, 2.6); box(wood('#b88a5e', '#d2a679', 'z'), (0, .6, 3.5), (12, .2, 9), bevel=0); 
    for k in range(-6, 7): box(wood('#a87a50', '#c0946a', 'z'), (k, .48, 3.5), (.05, .05, 9), bevel=.01)
    rnd = random.Random(3); P = ['#cf5a6e', '#eec05c', '#4f9a98', '#8b8fc7', '#fff1da', '#e58f94', '#8fb573', '#d98a4a']
    for z in (2.7, 4.3): 
        box(wood('#7a5033', '#96683f'), (0, 0, z), (9.6, 1.0, .16), bevel=.03)
        for i in range(11):
            x = -4.4 + i * .88
            if abs(x) < 1.4 and z < 4: continue
            yarnball((x, -.05, z + .46), .38, P[(i * 3 + int(z)) % 8], tail=False, seed=i, turns=5, groups=6)
    cam(10, 7.2, 0, 3.7); render('shop-back', 1000, 720, True)
def shop_front():
    light(.55, 2.6); box(wood('#a87449', '#cc9a6b'), (0, -.6, .9), (9.6, 1.0, 1.9), bevel=.06); [box(wood('#8a5d3c', '#ad7c52', 'z'), (x, -1.12, .9), (.14, .1, 1.8), bevel=.03) for x in np.linspace(-4.6, 4.6, 8)]; box(wood('#c39365', '#e3bd90'), (0, -.7, 1.95), (10, 1.6, .22), bevel=.07)
    [box(wood('#7a5033', '#96683f', 'z'), (x, -.3, 4), (.26, .26, 8), bevel=.05) for x in (-4.75, 4.75)]; awning(10.4, -.1, 7.6, 13)
    yarnball((-3.6, -.8, 2.5), .46, '#cf5a6e', tail=False); yarnball((-2.75, -.95, 2.42), .38, '#eec05c', tail=False, seed=4); mushroom((3.9, -.8, 2.05), .75); ringstack([(.5 + .06 * i, 2.1 + i * .11) for i in range(5)], 0, .07, ['#b98350', '#d6a971'], (2.75, -.8, 0)); [yarnball((2.75 + dx, -.8 + dy, 2.65), .28, c, tail=False, seed=i) for i, (dx, dy, c) in enumerate(((-.25, 0, '#8b8fc7'), (.27, 0, '#8fb573'), (0, -.2, '#e58f94')))]
    cam(10, 7.2, 0, 3.7); render('shop-front', 1000, 720, True)
# ---- 実績のごほうび（銅・銀・金）と、3人のかざり。3人の形は img/ の絵から起こす ----
METAL = {1: ('#a8623a', '#dd9a68'), 2: ('#8f97a3', '#e6eaf0'), 3: ('#c88a22', '#ffd970')}
knit_face = {'meri': .72, 'pocha': .9, 'budou': .6, 'kuma': .62}; knit_keep = {'meri': [(.5, .5, .06, .11), (.965, .33, .04, .1), (.965, .66, .04, .1)], 'pocha': [], 'budou': [], 'kuma': []}      # 編み目にせず、もとの絵を残す所（たて, よこ, 大きさ）
def relief(who, size, at=(0, 0, 0), deep=.3, metal=None, back=True, knit_=0):
    """絵をふくらませて立体にする。metal は 1銅 2銀 3金。なければ、もとの色のフェルト。at は、足もとのまん中"""
    from PIL import Image, ImageFilter
    n = 440 if knit_ else 230; i = Image.open(os.path.join(HERE, f'../../img/{who}.webp')).convert('RGBA'); i = i.crop(i.getchannel('A').point(lambda v: 255 * (v > 128)).getbbox()); w = round(n * i.width / i.height); i = i.resize((w, n), Image.LANCZOS)
    p = Image.new('RGBA', (w + 60, n + 60)); p.paste(i, (30, 30)); A = np.asarray(p).astype(float) / 255; a = A[..., 3]; rgb = A[..., :3]; lum = rgb @ [.3, .59, .11]
    bl = lambda x, r: np.asarray(Image.fromarray((np.clip(x, 0, 1) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(r))) / 255
    f = n / 230
    if knit_: a = np.clip((bl(a > .5, knit_) - .4) * 8, 0, 1)                     # 毛先をまとめて、編んだふちにする
    m = a > .5; d = np.clip(bl(m, 16 * f) * 2 - 1, 0, 1) ** .5 * .7 + np.clip(bl(m, 5 * f) * 2 - 1, 0, 1) ** .5 * .3; H = deep * d + size * .035 * (bl(lum * a, 1.2) - bl(lum * a, 9)) * 4 * a
    if knit_:      # 細編みの目。1目ごとに、もとの絵の色をまとめる。目・鼻・口は、もとの絵のまま
        cw, ch = 17.0, 14.0; Y, X = np.mgrid[:m.shape[0], :m.shape[1]].astype(float); rr_ = np.floor(Y / ch); U = X / cw + .5 * (rr_ % 2); uu = np.abs(U % 1 - .5) * 2; vv = Y / ch + uu * .5; cell = (np.floor(vv).astype(int) * 1000 + np.floor(X / cw + .5 * (np.floor(vv) % 2)).astype(int)).ravel()
        q, inv = np.unique(cell, return_inverse=True); wt = (a > .3).ravel() * 1.0 + 1e-6; av = np.stack([np.bincount(inv, rgb[..., k].ravel() * wt) / np.bincount(inv, wt) for k in range(3)], 1)[inv].reshape(rgb.shape)
        ft = np.clip((np.abs(np.stack([bl(rgb[..., k], 1.5) for k in range(3)], -1) - np.stack([bl(rgb[..., k], 26) for k in range(3)], -1)).max(-1) - .17) * 9, 0, 1) * (Y < m.shape[0] * knit_face[who]) ; ft = np.clip(bl(ft, 2.5) * 2.2, 0, 1)[..., None]
        for ky, kx, ry, rx in knit_keep[who]: ft = np.maximum(ft, np.clip(1.6 - ((Y - 30 - ky * n) / (ry * n)) ** 2 - ((X - 30 - kx * w) / (rx * w)) ** 2, 0, 1)[..., None])
        st = np.sin(math.pi * (vv % 1)) ** .6 * (.5 + .5 * np.sin(math.pi * uu) ** .5); rgb = (av * (.8 + .28 * st[..., None])) * (1 - ft) + rgb * ft; H = deep * d + size * .02 * st * (1 - ft[..., 0]) * np.clip(d * 3, 0, 1)
    u = size / n; hh, ww = m.shape; ix = -np.ones(m.shape, int); ys, xs = np.nonzero(m); ix[ys, xs] = range(len(ys))
    V = [(at[0] + (x - ww / 2) * u, at[1] - H[y, x], at[2] + (n + 30 - y) * u) for y, x in zip(ys, xs)]
    q = m[:-1, :-1] & m[1:, :-1] & m[:-1, 1:] & m[1:, 1:]; F = [(ix[y, x], ix[y + 1, x], ix[y + 1, x + 1], ix[y, x + 1]) for y, x in zip(*np.nonzero(q))]
    k = bpy.data.materials.new('rl'); k.use_nodes = True; N = k.node_tree.nodes; L = k.node_tree.links; b = N['Principled BSDF']; at_ = N.new('ShaderNodeVertexColor'); at_.layer_name = 'c'; L.new(at_.outputs[0], b.inputs['Base Color'])
    if metal: c1, c2 = (np.array(lin(c)[:3]) for c in METAL[metal]); t = np.clip((lum - .1) / .7, 0, 1)[..., None]; col = (c1 * .22) * (1 - t) ** 2 + 2 * t * (1 - t) * c1 + t ** 2 * c2; b.inputs['Metallic'].default_value = .55; b.inputs['Roughness'].default_value = .34
    else: col = np.clip(rgb * [.98, 1.0, 1.09 if who == 'budou' else 1.04], 0, 1) ** 2.2; b.inputs['Roughness'].default_value = .95; b.inputs['Sheen Weight'].default_value = .25
    me = mesh(V, F, k, True); ca = me.color_attributes.new('c', 'FLOAT_COLOR', 'POINT'); ca.data.foreach_set('color', np.c_[col[ys, xs], np.ones(len(ys))].astype('f4').ravel()); o = obj(me)
    if back: o.modifiers.new('s', 'SOLIDIFY').thickness = .08
    return o
def gold(t, r=.3): return mat(*METAL[t], r, 2.5, metal=.6)
def base(t, w=.8, h=.42, p=(0, 0, 0)):
    d = wood('#6d4930', '#8c6443'); lathe([(0, 0), (w, 0), (w, .1), (w * .9, .16), (w * .86, h - .06), (w * .92, h), (0, h)], d, p); box(gold(t), (p[0], p[1] - w * .88, p[2] + h * .55), (w * .8, .05, h * .4), bevel=.02)
def tp_statue(who, t):
    base(t); lathe([(0, .42), (.6, .42), (.62, .5), (.5, .56), (0, .58)], gold(t)); relief(who, 1.55, (0, -.1, .56), .42, t)
    if t == 3: [ball(mat('#fff3b8', None, .4, emit=.7), (x, -.3, z), r) for x, z, r in ((-.72, 1.9, .05), (.75, 1.55, .045), (.62, 2.1, .035))]
SHIELD = [(0, -1.12), (.42, -.86), (.74, -.5), (.92, -.05), (.95, .45), (.92, .86), (.5, .84), (0, 1.0), (-.5, .84), (-.92, .86), (-.95, .45), (-.92, -.05), (-.74, -.5), (-.42, -.86)]
def tp_shield(who, t):
    z = 1.5; S1 = lambda k, y0, y1, m, b: slab([(x * k, z + q * k) for x, q in SHIELD], y0, y1, m, b); S1(1.12, -.1, .12, wood('#6d4930', '#8c6443'), .08); S1(.97, -.2, -.08, gold(t), .07); S1(.83, -.235, -.18, mat({1: '#5c7f63', 2: '#4f7f86', 3: '#a83a50'}[t], None, .85, 3, .2), .02)
    k = 1.2 if who == 'budou' else 1.5; relief(who, k, (0, -.24, z + .03 - k / 2), .22, t, False); yarnball((0, -.25, z + 1.02), .2, {1: '#d98d62', 2: '#dfe5ee', 3: '#f3c955'}[t], tail=False)
    box(wood('#6d4930', '#8c6443'), (0, -.1, .1), (1.5, .8, .2), bevel=.06); [box(gold(t), (x, -.3, .28), (.12, .2, .22), bevel=.03) for x in (-.45, .45)]
def tp_cup(t):
    base(t, 1.0, .5); g = gold(t); lathe([(0, .5), (.55, .5), (.5, .6), (.17, .75), (.15, 1.05), (.35, 1.25), (.85, 1.6), (1.08, 2.2), (1.12, 2.85), (1.18, 2.92), (1.08, 2.95), (1.0, 2.8), (0, 2.6)], g, n=60)
    for s in (-1, 1): tube([(s * (1.05 + .5 * math.sin(a)), 0, 2.2 + .5 * math.cos(a)) for a in np.linspace(.1, 3.0, 24)] + [(s * .8, 0, 1.62)], .09, g)
    for x, y, q, r, c in ((-.5, -.2, 2.95, .42, '#cf5a6e'), (.5, -.2, 2.92, .4, '#4f9a98'), (0, .2, 3.1, .46, '#eec05c')): yarnball((x, y, q), r, c, tail=False, seed=int(r * 100))
    relief('meri_happy', .95, (-.68, -.72, 1.72), .28, t); relief('pocha_happy', .95, (.66, -.76, 1.72), .28, t); relief('budou_happy', .8, (0, -1.0, 1.62), .3, t)
def tp_medal(t):
    c = {1: '#5c7f63', 2: '#4f7f86', 3: '#c9404c'}[t]
    for s in (-1, 1): box(mat(c, None, .9, 3, .3), (s * .3, .02, 1.05), (.42, .05, 1.3), (0, s * -.32, 0)); box(mat('#fff1da', None, .9, 3, .3), (s * .3, -.02, 1.05), (.12, .05, 1.3), (0, s * -.32, 0))
    ringd = lambda R, y, m, b=.05: slab([(R * math.cos(a), -.3 + R * math.sin(a)) for a in np.linspace(0, 6.2832, 60, endpoint=False)], y - .1, y, m, b)
    [ball(gold(t), (1.02 * math.cos(a), -.03, -.3 + 1.02 * math.sin(a)), .13) for a in np.linspace(0, 6.2832, 24, endpoint=False)]; ringd(1.02, 0, gold(t)); ringd(.88, -.07, mat(c, None, .85, 3, .2), .02)
    relief('meri_happy', .95, (-.4, -.18, -.42), .16, t, False); relief('pocha_happy', .95, (.4, -.18, -.42), .16, t, False); relief('budou_happy', .72, (0, -.26, -1.06), .18, t, False); tube([(-.6, -.02, 1.6), (.6, -.02, 1.6)], .08, wood('#8a5d3c', '#b98458'))
# ---- お話のトロフィー（レッスンの章ごとに1つ。色ちがいは作らない） ----
def turf(r=.95, h=.34):
    d = wood('#6d4930', '#8c6443'); lathe([(0, 0), (r, 0), (r, .1), (r * .93, .16), (r * .9, h), (0, h)], d, n=60); lathe([(0, h), (r * .88, h), (r * .8, h + .08), (0, h + .12)], mat('#7d9f55', '#9dbb6c', .95, 4, .5, bscale=30), n=48)
    rnd = random.Random(3); [ball(mat(['#8fb35f', '#a7c878', '#78994f'][i % 3]), (r * .8 * math.sqrt(rnd.random()) * math.cos(i * 2.4), r * .8 * math.sqrt(rnd.random()) * math.sin(i * 2.4), h + .07), (.09, .09, .06)) for i in range(60)]
def tp_first():
    base(3, .95, .4); g = gold(3)
    for x in (-.62, .62): tube([(x, 0, .4), (x, 0, 1.25)], .055, g); ball(g, (x, 0, 1.27), .1)
    needle2((-1.0, 0, 1.36), (1.02, 0, 1.36), '#cf5a6e', r=.07); y = yarn('#e58f94')
    K = np.array([(-.98, -.62, .5), (-.6, -.6, .5), (-.32, -.3, .52), (-.12, -.12, .66), (-.24, -.12, .95), (-.24, -.1, 1.3), (-.1, 0, 1.52), (.1, .02, 1.52), (.24, -.1, 1.3), (.24, -.16, .95), (.12, -.2, .66), (.34, -.36, .52), (.7, -.4, .5)]); u = np.linspace(0, len(K) - 1, 120)
    sm = lambda v: np.convolve(np.pad(np.interp(u, range(len(K)), v), 7, 'edge'), np.ones(15) / 15, 'valid'); cord([tuple(q) for q in np.stack([sm(K[:, i]) for i in range(3)], 1)], .125, ['#e58f94', '#f4b3b2'], 3.2)
    [ball(mat('#fff3b8', None, .4, emit=.8), (x, -.25, z), r) for x, z, r in ((-.45, 1.75, .06), (.42, 1.8, .05), (0, 1.98, .045))]
def tp_sign():
    turf(); w = wood('#8a5d3c', '#b98458', 'z'); tube([(0, .05, .3), (.03, .05, 2.5)], .12, w); ball(yarn('#cf5a6e'), (.03, .05, 2.58), .19)
    for z, s, c, sy in ((2.02, 1, ('#e8c48c', '#f6dfb4'), 'k'), (1.38, -1, ('#dfb478', '#f0d09c'), 'p')):
        slab([(s * x, z + q) for x, q in ((-.78, -.25), (.62, -.25), (.95, 0), (.62, .25), (-.78, .25))][::s], -.2, -.04, wood(*c), .05); k = mat('#7a3340', None, .6)
        for i in range(3): x = s * (-.5 + i * .42); tube([(x, -.25, z - .13), (x, -.25, z + .13)] if sy == 'k' else [(x - .13, -.25, z), (x + .13, -.25, z)], .045, k)
    mushroom((-.55, -.35, .4), .42, seed=1); yarnball((.52, -.42, .62), .24, '#eec05c', tail=False)
def tp_door():
    turf(1.05); bark = mat('#7a5a40', '#a07c58', .9, 2, 1, stretch=(5, 5, .7)); lathe([(0, .3), (.98, .3), (.8, .55), (.72, 1.2), (.74, 2.1), (.66, 2.3), (0, 2.32)], bark, wob=.05, n=50)
    for a in (-2.7, -1.0, -.3, 2.2, .9): tube([(.7 * math.cos(a), .7 * math.sin(a), .75), (1.0 * math.cos(a), 1.0 * math.sin(a), .42)], .16, bark)
    c = leafclump(mat('#5f9a4a', '#a3cc6c', .7, 2, emit=.08), seed=4); [obj(c, p, s) for p, s in (((0, .1, 2.75), .72), ((-.62, .1, 2.5), .5), ((.62, .1, 2.5), .52), ((0, -.35, 2.5), .42))]
    o = [(.36 * math.cos(a), 1.3 + .36 * math.sin(a)) for a in np.linspace(0, math.pi, 16)] + [(-.36, .5), (.36, .5)]; slab([(x * 1.2, .5 + (z - .5) * 1.07) for x, z in o], -.86, -.6, wood('#5f4029', '#7d5839'), .04); slab(o, -.9, -.62, mat('#ffe49a', None, .8, emit=1.4), .02); lamp((0, -1.3, 1.0), 3)
    d = slab([(x, z) for x, z in o], -.05, .05, wood('#4f8069', '#75a689', 'z'), .03); d.location = (-.42, -1.12, 0); d.rotation_euler = (0, 0, -1.15)
    for i, k in enumerate(('#e88c91', '#82b9a5', '#e8bc64', '#a09bd7')): box(yarn(k), ((i % 2) * .5 - .25, -.79, 2.03 - (i // 2) * .0) if False else (-.54 + i * .36, -.74 - .04 * (i in (1, 2)), 1.95), (.27, .1, .27), (0, 0, (i - 1.5) * .25), .05)
    g = gold(3); tube([(.62 + .13 * math.cos(a), -1.0, .82 + .13 * math.sin(a)) for a in np.linspace(0, 6.28, 24)], .045, g, True); tube([(.62, -1.0, .7), (.62, -1.0, .42)], .045, g); [box(g, (.7, -1.0, z), (.14, .06, .06), bevel=.015) for z in (.46, .56)]
def tp_bird():
    base(3, .95, .4); g = gold(3); tube([(0, 0, .4), (0, 0, .8)], .09, g); tube([(1.05 * math.cos(a), .12, 1.78 + 1.05 * math.sin(a)) for a in np.linspace(0, 6.283, 70, endpoint=False)], .07, g, True); b = yarn('#fff6e4')
    ringstack([(.42 * math.sin(math.pi * (i + .5) / 11), -.5 * math.cos(math.pi * (i + .5) / 11)) for i in range(11)], '#fff6e4', .062, p=(0, -.12, 1.55)); ball(b, (0, -.12, 1.55), (.4, .4, .48)); ball(b, (0, -.22, 2.16), (.37, .36, .35))
    k = mat('#2c1c14', None, .15); [ball(k, (x, -.55, 2.2), .055) for x in (-.15, .15)]; lathe([(0, 0), (.085, 0), (0, .2)], mat('#eba24a', None, .5), (0, -.54, 2.1), r=(math.pi / 2, 0, 0)); [ball(mat('#f3b0a8', None, .9), (x, -.52, 2.07), (.07, .04, .045)) for x in (-.24, .24)]
    [tube([(0, -.2, 2.4), (x, -.2, 2.72)], .03, b) for x in (-.09, 0, .09)]; [ball(yarn('#8fc3cf'), (x, -.2, 2.74), .055) for x in (-.09, 0, .09)]
    for s in (-1, 1):                                   # 羽：わを重ねたレース
        for j, (n, R) in enumerate(((3, .5), (4, .78), (5, 1.04))):
            for i in range(n):
                a = .95 - i * 1.45 / (n - 1); x, z = .16 + R * math.cos(a), 1.62 + R * math.sin(a); q = .125 + .018 * j; tube([(s * (x + q * math.cos(t)), -.16 - .05 * j, z + q * math.sin(t)) for t in np.linspace(0, 6.283, 22, endpoint=False)], .042, yarn('#fff6e4' if j < 2 else '#9fd0da'), True)
            tube([(s * (.16 + (R - .13) * math.cos(a)), -.14 - .05 * j, 1.62 + (R - .13) * math.sin(a)) for a in np.linspace(1.05, -.6, 20)], .04, b)
    [tube([(x * .4, -.05, 1.15), (x, -.1, .86)], .07, b) for x in (-.22, 0, .22)]
def tp_bridge():
    base(3, 1.05, .4); st = mat('#9aa39a', '#c3cbbd', .95, 3, .6)
    for s in (-1, 1): ball(st, (s * .8, 0, .55), (.34, .42, .32)); ball(mat('#7d9f55', '#9dbb6c', .95, 4, .5, bscale=30), (s * .8, 0, .78), (.33, .4, .13)); [(lambda q: (tube([(s * .86, q, .7), (s * .88, q, 1.75)], .075, wood('#8a5d3c', '#b98458', 'z')), ball(yarn('#cf5a6e' if s < 0 else '#eec05c'), (s * .88, q, 1.8), .12)))(q) for q in (-.3, .3)]
    for q in (-.32, .32):                                 # 手すり：3本の毛糸のみつあみ
        for j, c in enumerate(('#e8c48c', '#f6e3bd', '#d9a86a')): tube([(-.88 + 1.76 * t, q * 1.25 + .05 * math.sin(2 * (t * 22 + j * 2.094)), 1.7 - .42 * math.sin(math.pi * t) + .075 * math.sin(t * 22 + j * 2.094)) for t in np.linspace(0, 1, 110)], .06, yarn(c))
    for i in range(8): x = -.7 + i * .2; z = .92 - .2 * math.sin(math.pi * (x + .8) / 1.6); box(wood('#b98458', '#e0b482'), (x, 0, z), (.15, .66, .06), (0, .25 * math.cos(math.pi * (x + .8) / 1.6), 0), .02)
    w = mat('#ffffff', '#eef4fb', .95, 3, .3, emit=.12); [ball(w, (x, y, z), r) for x, y, z, r in ((.42, .55, 2.3, .25), (.72, .5, 2.44, .33), (1.06, .55, 2.36, .28), (1.3, .6, 2.24, .2), (.2, .6, 2.2, .17), (.76, .5, 2.22, .24))]
def felt_wall(who, c, c2):
    P = [(1.12 * math.cos(a), -.08, 1.12 * math.sin(a)) for a in np.linspace(0, 6.2832, 200, endpoint=False)]; lathe([(0, 0), (1.1, 0)], mat(c, None, .95, 40, .35), r=(math.pi / 2, 0, 0), n=60)
    for k, q in ((1.12, c2), (1.0, '#fff1da')): tube([((k + .035 * math.cos(a * 34)) * math.cos(a), -.08 - .03 * math.sin(a * 34), (k + .035 * math.cos(a * 34)) * math.sin(a)) for a in np.linspace(0, 6.2832, 600, endpoint=False)], .075, yarn(q), True, res=2)
    relief(who, 1.62, (0, -.08, -.82), .2, None, False); tube([(-.25, -.05, 1.15), (0, -.02, 1.5), (.25, -.05, 1.15)], .035, yarn(c2)); [yarnball((x, -.15, -1.12 - (x == 0) * .1), .17, q, tail=False, turns=4, groups=4) for x, q in ((-.36, c2), (0, '#fff1da'), (.36, c2))]
def _pocha(): relief('pocha', 1.98, (0, 0, .02), .45, knit_=3)
def _budou(): relief('budou', 1.75, (0, 0, .02), .45, knit_=4)
def _duobed():
    """3人がすわる、ゆりかご形のクッション"""
    knit(lambda u, v: ((1.95 * math.cos(-u * 6.2832) * (.8 + .2 * math.sin(v * 3.14)), 1.1 * math.sin(-u * 6.2832) * (.8 + .2 * math.sin(v * 3.14)), .08 + .75 * v), Vector((math.cos(-u * 6.2832), math.sin(-u * 6.2832), .3)).normalized()), 36, 9, .1, yarn('#e9a2a8')); lathe([(0, 0), (1.5, 0), (1.6, .62), (0, .7)], yarn('#fff1da'), (0, 0, 0), (1, .62, 1))
    relief('meri_happy', 1.6, (-.95, -.05, .5), .42); relief('pocha_happy', 1.6, (.95, -.05, .5), .42); relief('budou_happy', 1.3, (0, -.4, .52), .42)
# ---- 部屋に落ちているたからもの（tr-*）。どれも1マスくらい ----
def _btn(c, n=4, petals=0):
    P = [((.42 + (.07 * math.cos(a * petals) if petals else 0)) * math.cos(a), (.42 + (.07 * math.cos(a * petals) if petals else 0)) * math.sin(a) + .5) for a in np.linspace(0, 6.2832, 60, endpoint=False)]; m = mat(c, None, .3); slab(P, -.1, .06, m, .05); tube([(.33 * math.cos(a), -.11, .5 + .33 * math.sin(a)) for a in np.linspace(0, 6.2832, 40, endpoint=False)], .035, m, True)
    for k in range(n): a = k * 6.2832 / n + .785; ball(mat('#5a3a2c', None, .8), (.11 * math.cos(a), -.11, .5 + .11 * math.sin(a)), (.045, .03, .045))
def _t_acorn(): ball(mat('#b9783f', '#d89a58', .35, 2), (0, 0, .42), (.3, .3, .4)); ringstack([(.33, .55), (.33, .63), (.28, .71), (.19, .78), (.08, .82)], 0, .055, ['#7a5236']); ball(yarn('#7a5236'), (0, 0, .62), (.3, .3, .17)); tube([(0, 0, .8), (.05, 0, .97)], .035, wood('#6b4a33', '#8a6242'))
def _t_cone():
    ball(mat('#5d3f2b'), (0, 0, .45), (.24, .24, .4)); m = mat('#8a5f3f', '#b98960', .8, 3)
    for j in range(8):
        for k in range(9): a = k * .698 + j * .35; R = .34 * math.sin(math.pi * (j + 1.2) / 9.5); ball(m, (R * math.cos(a), R * math.sin(a), .1 + j * .1), (.1, .1, .045), (.4 * math.sin(a), -.4 * math.cos(a), 0))
def _t_clover():
    g = mat('#4f9a4a', '#8cc768', .6, 2); tube([(0, 0, .55), (.06, 0, .25), (.02, 0, 0)], .03, g)
    for k in range(4): a = k * 1.5708 + .785; [ball(g, (.22 * math.cos(a + e * .42), -.03, .58 + .22 * math.sin(a + e * .42)), (.15, .05, .15)) for e in (-1, 1)]
def _t_feather():
    tube([(-.3, 0, .05), (0, 0, .45), (.28, 0, .95)], .022, mat('#fff8ea')); c = [mat('#7fb6d6', '#b9dbe9', .8, 3), mat('#5f98c0', '#8fc0dc', .8, 3)]
    for i in range(22): t = .2 + i * .036; p = Vector((-.3 + .58 * t, 0, .05 + .9 * t)); L = .27 * math.sin(math.pi * min(1, (t - .1) * 1.05)) + .05; [tube([p, p + Vector((e * L * .8 + .02, -.01, L * (.9 if e < 0 else .35)))], .03, c[i // 6 % 2], radii=[1, .4]) for e in (-1, 1)]
def _t_heart(): P = [(.028 * 16 * math.sin(a) ** 3, .5 + .028 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))) for a in np.linspace(0, 6.2832, 70, endpoint=False)]; slab(P, -.16, .1, mat('#c9c0b8', '#e9e2da', .6, 6, .2), .12)
def _t_spool(): w = wood('#b98350', '#dcae78'); lathe([(0, 0), (.36, 0), (.36, .12), (.2, .16), (.2, .84), (.36, .88), (.36, 1.0), (0, 1.0)], w); [tube([(.27 * math.cos(a), .27 * math.sin(a), .2 + i * .068) for a in np.linspace(0, 6.2832, 24, endpoint=False)], .045, yarn('#8b8fc7'), True) for i in range(10)]
def _t_thimble():
    g = mat('#b9c0ca', '#eef1f5', .25, 3, metal=.7); lathe([(.36, 0), (.4, .02), (.4, .1), (.35, .13), (.29, .62), (.2, .74), (0, .78)], g); [ball(mat('#8a93a0', None, .5), (.325 * math.cos(a) * (1 - j * .045), .325 * math.sin(a) * (1 - j * .045), .27 + j * .1), .028) for j in range(4) for a in np.linspace(0, 6.28, 16, endpoint=False)]
def _t_pin(): tube([(-.32, 0, .05), (.2, 0, .72)], .025, mat('#c9ced6', None, .2, metal=.8)); ball(mat('#e9b13c', '#f6cf68', .2), (.25, 0, .8), .17)
def _t_bell(): g = mat(*METAL[3], .25, 3, metal=.6); ball(g, (0, 0, .42), .38); tube([(.385 * math.cos(a), .385 * math.sin(a), .42) for a in np.linspace(0, 6.2832, 40, endpoint=False)], .035, g, True); box(mat('#5a3a1c'), (0, -.33, .24), (.07, .12, .24)); tube([(.09 * math.cos(a), 0, .87 + .09 * math.sin(a)) for a in np.linspace(0, 6.28, 16)], .03, g, True); tube([(-.3, -.1, 1.0), (0, -.05, .84), (.3, -.1, 1.0)], .05, yarn('#cf4a55'))
def _t_ribbon(): m = mat('#e58fa4', '#f0b0be', .5, 2); [lathe([(.06, 0), (.24, .32), (.26, .42), (.2, .42), (.05, .08)], m, (0, 0, .58), (1, .5, 1), r=(0, s * 1.75, 0)) for s in (-1, 1)]; [box(m, (s * .16, 0, .28), (.15, .05, .5), (0, s * -.35, 0), .02) for s in (-1, 1)]; ball(m, (0, -.05, .58), .1)
def _t_shell():
    for k in range(9): a = .5 + k * .268; ball(mat('#f6c9b4' if k % 2 else '#fde6d8', None, .4), (.25 * math.cos(a), 0, .22 + .25 * math.sin(a) * 1.3), (.075, .11, .33), (0, 1.5708 - a, 0))
    ball(mat('#f0b69e', None, .4), (0, 0, .14), (.17, .1, .09))
def _t_marble(): ball(mat('#5fb3c4', '#a6dce4', .05, 2), (0, 0, .4), .4); [ball(mat(c, None, .1), (x, -.33, z), (.15, .05, .07), (0, a, 0)) for x, z, a, c in ((-.08, .45, .6, '#fff1da'), (.1, .32, .6, '#eec05c'))]; ball(mat('#ffffff', None, .1, emit=1), (-.13, -.33, .6), .05)
def _t_key(): g = mat(*METAL[3], .3, 3, metal=.6); tube([(.17 * math.cos(a), 0, .78 + .17 * math.sin(a)) for a in np.linspace(0, 6.28, 30)], .055, g, True); tube([(0, 0, .6), (0, 0, .04)], .05, g); box(g, (.12, 0, .1), (.2, .08, .09)); box(g, (.1, 0, .26), (.15, .08, .08))
def _t_star(): slab([(q * math.cos(a), .48 + q * math.sin(a)) for a, q in ((math.pi / 2 + k * math.pi / 5, .48 if k % 2 == 0 else .24) for k in range(10))], -.12, .1, mat('#ffd45e', '#fff0a8', .4, 2, emit=.35), .07)
def _t_mush(): lathe([(0, 0), (.17, 0), (.13, .42), (0, .45)], mat('#fff4e0')); lathe([(0, .36), (.42, .36), (.4, .52), (.24, .74), (0, .82)], mat('#cf4a45', '#e0685c', .4)); [ball(mat('#fff8ea'), (.34 * math.cos(a), .34 * math.sin(a), z), (.06, .05, .06)) for a, z in ((-1.9, .55), (-1.2, .62), (-.5, .52), (-2.6, .6))]
def _t_maple(): P = [(q * math.cos(a), .55 + q * math.sin(a)) for a, q in ((-math.pi / 2 + k * math.pi / 7, (.12 if k == 0 else .46 if k % 2 == 0 else .22) * (1 if k not in (2, 12) else .8)) for k in range(14))]; slab(P, -.04, .03, mat('#d9542f', '#f08a3c', .6, 2), .02); tube([(0, 0, .5), (.03, 0, .02)], .025, mat('#a8452a'))
def _t_flake(): m = mat('#dff1fa', '#ffffff', .3, 3, emit=.2); [tube([(0, 0, .5), (.45 * math.cos(a), 0, .5 + .45 * math.sin(a))], .04, m) for a in np.linspace(0, 6.2832, 6, endpoint=False) + .5236]; [tube([(.27 * math.cos(a), 0, .5 + .27 * math.sin(a)), (.27 * math.cos(a) + .15 * math.cos(a + e * .9), 0, .5 + .27 * math.sin(a) + .15 * math.sin(a + e * .9))], .03, m) for a in np.linspace(0, 6.2832, 6, endpoint=False) + .5236 for e in (-1, 1)]
def _t_berry(): g = mat('#4f8a45', '#8dbb5e', .5); tube([(-.18, 0, .3), (0, 0, .85), (.2, 0, .32)], .025, g); [ball(mat('#cc2f45', '#e0586a', .15), (x, 0, z), .2) for x, z in ((-.2, .22), (.2, .24))]; leaf((.02, .82), .4, .42, g, 0); leaf((-.02, .82), 2.7, .36, g, 0)
def _t_letter(): box(mat('#fff4de', None, .9), (0, 0, .4), (1.0, .06, .68), bevel=.02); tube([(-.46, -.04, .7), (0, -.05, .36), (.46, -.04, .7)], .014, mat('#d8bd90')); ball(mat('#c9404c', None, .4), (0, -.06, .38), (.11, .05, .11))
def _t_scrap(): tube([(.32 * math.cos(a) * (1 - a / 40), -.02 * a, .32 + .22 * math.sin(a) + a * .012) for a in np.linspace(0, 17, 90)], .055, yarn('#5f9fa8')); tube([(.2, -.35, .3), (.45, -.4, .12), (.5, -.4, .02)], .05, yarn('#5f9fa8'))
def _t_honey(): lathe([(0, 0), (.32, 0), (.38, .1), (.38, .55), (.28, .68), (0, .68)], mat('#f0a92c', '#ffc859', .12, 2, emit=.12)); lathe([(0, .66), (.33, .66), (.33, .82), (0, .84)], yarn('#d9727f')); box(mat('#fff4de', None, .9), (0, -.37, .33), (.36, .06, .24), bevel=.02)
def _t_patch(): slab(rr(.84, .84, .06, ) if False else [(x, .48 + z) for x, z in rr(.84, .84, .06)], -.05, .05, mat('#e9a2a8', None, .95, 30, .3), .02); [ball(yarn('#fff1da'), (-.28 + i * .28, -.07, .2 + j * .28), (.08, .03, .08)) for i in range(3) for j in range(3)]
TR = {'acorn': _t_acorn, 'cone': _t_cone, 'btn-red': lambda: _btn('#d2505e'), 'btn-blue': lambda: _btn('#5f9fc4', 2), 'btn-flower': lambda: _btn('#eebb4c', 4, 6), 'clover': _t_clover, 'feather': _t_feather, 'heart': _t_heart, 'spool': _t_spool, 'thimble': _t_thimble, 'pin': _t_pin, 'bell': _t_bell, 'ribbon': _t_ribbon, 'shell': _t_shell, 'marble': _t_marble, 'key': _t_key, 'star': _t_star, 'mush': _t_mush, 'maple': _t_maple, 'flake': _t_flake, 'berry': _t_berry, 'letter': _t_letter, 'scrap': _t_scrap, 'honey': _t_honey}
def view(kind):
    """窓の外の木。空は CSS で時間と天気に合わせてかえる"""
    a, b = {'green': ('#6fa65a', '#a9cf78'), 'spring': ('#e9a2b8', '#ffd9e2'), 'autumn': ('#cf7a35', '#f0b54c'), 'snow': ('#dfeaf0', '#ffffff')}[kind]
    c = leafclump(mat(a, b, .7, 2, emit=.2), seed=1); g = leafclump(mat('#6fa65a', '#a9cf78', .7, 2, emit=.2), seed=2)
    for x, z, s in ((-.9, -1.1, .55), (-.2, -1.25, .5), (.6, -1.1, .6), (1.1, -.9, .4), (-1.3, -.95, .4)): obj(c if kind != 'spring' or s > .5 else g, (x, -.06, z), (s, .06, s))
    if kind == 'snow': [lathe([(.3, 0), (.24, .3), (0, .75)], mat('#7fa890', '#e9f3f3', .8, 3), (x, 0, z), s) for x, z, s in ((-.55, -.95, 1.1), (.2, -.95, .8))]
    box(mat({'snow': '#f4f8fa'}.get(kind, '#7ea65c')), (0, .1, -1.55), (3, .1, .5))
FL = {'stool': (_stool, 2.3, 2.2), 'basket': (_basket, 2.3, 2.6), 'cushion': (_cushion, 2.9, 1.9), 'lamp': (_lamp, 2.7, 3.4), 'plant': (_plant, 3.4, 4.2), 'table': (_table, 3.2, 3.3), 'stove': (_stove, 3, 5.4), 'wheel': (_wheel, 3.8, 3.5), 'bed': (_bed, 4.8, 3.1), 'bear': (_bear, 2.1, 2.8), 'pouf': (_pouf, 2.7, 2.3),
      'cup': (_cup, 2, 1.2), 'jar': (_jar, 1.4, 1.7), 'yarn3': (_yarn3, 2.1, 1.8), 'lantern': (_lantern, 1.3, 1.8), 'books': (_books, 2, 1.8), 'trophy': (_trophy, 2, 2.8), 'cactus': (_cactus, 1.5, 2.3), 'meri': (_meri, 1.9, 2.2), 'snow': (_snow, 1.5, 1.9),
      'tree': (_tree, 3.4, 5), 'snowman': (_snowman, 3, 3.5), 'kagami': (_kagami, 2.2, 2.8), 'daruma': (_daruma, 1.8, 1.8), 'rabbit': (_rabbit, 2.5, 2)}
FL.update({'pocha': (_pocha, 2.2, 2.4), 'budou': (_budou, 2.1, 2), 'duo': (_duobed, 4.4, 2.9)})
WL = {'frame': (_frame, 2.3, 2.6), 'clock': (_clock, 2.5, 3), 'garland': (_garland, 4.6, 2), 'wreath': (_wreath, 2.7, 2.7), 'tapestry': (_tapestry, 2.8, 3.7), 'hoop': (_hoop, 2.4, 2.6), 'stocking': (_stocking, 2.2, 3)}
FL['kuma'] = (lambda: relief('kuma', 1.95, (0, 0, .02), .45, knit_=3), 2.1, 2.3)
WL.update({'kuma-wall': (lambda: felt_wall('kuma', '#d3e8f6', '#5f94c8'), 2.7, 3.4), 'meri-wall': (lambda: felt_wall('meri', '#f7e3c0', '#cf5a6e'), 2.7, 3.4), 'budou-wall': (lambda: felt_wall('budou', '#dfeccb', '#8d78b8'), 2.7, 3.4), 'pocha-wall': (lambda: felt_wall('pocha', '#f9d9d3', '#5f9c4c'), 2.7, 3.4)})
for t in (1, 2, 3): FL.update({f'tp-rows-{t}': (lambda t=t: tp_statue('pocha_happy', t), 2, 2.6), f'tp-hours-{t}': (lambda t=t: tp_statue('meri_happy', t), 2, 2.6), f'tp-days-{t}': (lambda t=t: tp_shield('meri', t), 2.3, 3), f'tp-read-{t}': (lambda t=t: tp_shield('budou', t), 2.3, 3), f'tp-fin-{t}': (lambda t=t: tp_cup(t), 3.4, 3.9)}); WL[f'tp-vis-{t}'] = (lambda t=t: tp_medal(t), 2.6, 3.6)
FL.update({'tp-les1-1': (tp_first, 2.3, 2.5), 'tp-ch1-1': (tp_sign, 2.3, 3.2), 'tp-ch2-1': (tp_door, 2.8, 3.7), 'tp-ch3-1': (tp_bird, 3, 3.4), 'tp-ch4-1': (tp_bridge, 3, 3.2)})
# ---- 身につける小物。正面から見た形。置く場所は js/wear.js ----
def soft(o, n=8):
    """角のあるりんかくを、なめらかな曲線にする"""
    k = len(o); R = []
    for i in range(k):
        a, b, c, d = (np.array(o[(i + j) % k], float) for j in (-1, 0, 1, 2))
        for t in np.linspace(0, 1, n, endpoint=False): R.append(tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)))
    return R
def stitches(L, m):
    """V の編み目をたくさん、1つの網にまとめる。L=[(まん中, 向き, 長さ, 太さ, m の番号)]"""
    import bpy
    N, R = 10, 6; U = [(math.sin(math.pi * j / R) * math.cos(6.2832 * i / N), math.sin(math.pi * j / R) * math.sin(6.2832 * i / N), math.cos(math.pi * j / R)) for j in range(R + 1) for i in range(N)]; vs, fs, mi = [], [], []
    for c, d, l, r, k in L:
        q = Vector(d).to_track_quat('Z', 'Y'); o = len(vs); c = Vector(c); vs += [tuple(c + q @ Vector((x * r, y * r, z * l))) for x, y, z in U]
        for j in range(R):
            for i in range(N): fs.append((o + j * N + i, o + j * N + (i + 1) % N, o + (j + 1) * N + (i + 1) % N, o + (j + 1) * N + i)); mi.append(k)
    d = bpy.data.meshes.new('st'); d.from_pydata(vs, [], fs); [d.materials.append(x) for x in m]; d.polygons.foreach_set('material_index', mi); d.polygons.foreach_set('use_smooth', [True] * len(fs)); d.update(); return obj(d)
def knitted(f, nu, nv, m, col=lambda i, j: 0, r=.062, rib=False):
    """f(u,v) の面を、編み目でうめる。u はよこ、v はたて（0〜1）"""
    L = []
    for i in range(nu):
        for j in range(nv):
            u, v = (i + .5) / nu, (j + .5) / nv; c, a, b = (Vector(f(*q)) for q in ((u, v), (u + .5 / nu, v), (u, min(1, v + .5 / nv)))); dx, dz = a - c, b - c; low = Vector((0, .07, 0)) if rib and i % 2 else Vector()
            for s in (-1, 1): L.append((c + dx * .46 * s + low, dz * 1.1 + dx * .75 * s, dz.length * 1.25, r, col(i, j)))
    return stitches(L, m)
def _muff(c, c2=None, mode=''):
    M = [yarn(c), yarn(c2 or c)]; st = (lambda i, j: (i // 3) % 2) if c2 else (lambda i, j: 0); tl = (lambda i, j: (j // 3) % 2) if c2 else (lambda i, j: 0); y0 = lambda x: -.75 * math.sqrt(max(0, 1 - (x / 1.62) ** 2))
    band = lambda u, v: ((u * 2 - 1) * 1.5, y0((u * 2 - 1) * 1.5) - .16 * math.sin(math.pi * v), .12 - .34 * (1 - (u * 2 - 1) ** 2) + (v - .5) * .62)
    knitted(band, 30, 5, M, st, .07, mode == 'rib'); tube([(x, y0(x) + .12, .12 - .34 * (1 - (x / 1.5) ** 2)) for x in np.linspace(-1.5, 1.5, 40)], .27, yarn(c))
    tail = lambda u, v: (.62 + (u - .5) * .74 + .16 * (1 - v), -.86 - .1 * math.sin(math.pi * u), -.2 - (1 - v) * 1.05); knitted(tail, 8, 11, M, tl, .07, mode == 'rib'); slab([(.28, -.2), (.98, -.2), (1.1, -1.22), (.4, -1.22)], -.82, -.7, yarn(c), .03)
    [tube([(.47 + i * .115, -.85, -1.2), (.49 + i * .118, -.87, -1.48 + .03 * (i % 2))], .045, M[i % 2]) for i in range(6)]
    ball(M[0], (.6, -.92, -.2), (.42, .2, .36)); knitted(lambda u, v: (.6 + (u - .5) * .84, -1.02 - .12 * math.sin(math.pi * u) * math.sin(math.pi * v), -.2 + (v - .5) * .66), 7, 5, M, r=.07)
    if mode == 'rope':
        for k in range(2):
            c3 = yarn('#fff6e0')
            tube([(.68 + .16 * (1 - t) + .13 * math.sin(t * 9 + k * math.pi), -1.04 - .06 * math.cos(t * 9 + k * math.pi), -.55 - t * .62) for t in np.linspace(0, 1, 60)], .085, c3); tube([(x, y0(x) - .24 - .06 * math.cos(x * 9 + k * math.pi), .12 - .34 * (1 - (x / 1.5) ** 2) + .13 * math.sin(x * 9 + k * math.pi)) for x in np.linspace(-1.42, 1.42, 110)], .085, c3)
def _ribbon(c, c2, dots=True):
    m, k = yarn(c), yarn(c2)
    for s in (-1, 1):
        o = [(.08, .1), (.45, .5), (.95, .68), (1.25, .5), (1.3, 0), (1.25, -.42), (.95, -.55), (.45, -.36), (.08, -.1)]; slab(soft([(s * x, z) for x, z in o][::s], 4), -.3, .06, m, .16); slab([(s * x, z) for x, z in ((.1, -.12), (.42, -.05), (.95, -1.12), (.62, -1.02), (.42, -1.25))][::-s], .02, .16, m, .06)
        tube([(s * .2, -.33, .05), (s * .6, -.35, .12), (s * .85, -.33, .1)], .035, k); tube([(s * .2, -.33, -.04), (s * .55, -.35, -.12)], .03, k)
        if dots: [ball(mat('#fff6e4', None, .9), (s * x, -.3, z), (.085, .04, .085)) for x, z in ((.62, .33), (1.02, .38), (1.08, -.05), (.72, -.24), (1.0, -.36))]
    ball(m, (0, -.28, 0), (.27, .2, .28)); [tube([(x, -.47, .17), (x * 1.1, -.49, 0), (x, -.47, -.17)], .02, k) for x in (-.08, .08)]
def _bloom(p, c, r=.3, cc='#f3c04c'): m = yarn(c); [ball(m, (p[0] + r * .62 * math.cos(a), p[1], p[2] + r * .62 * math.sin(a)), (r * .46, r * .24, r * .46)) for a in np.arange(5) * 1.2566 + .3]; ball(yarn(cc), (p[0], p[1] - r * .2, p[2]), (r * .3, r * .24, r * .3))
def _crownf():
    g = yarn('#6f9c4f'); arc = lambda a, k=1: (1.65 * k * math.cos(a), -.2, 1.0 * k * math.sin(a) - .45); tube([arc(a) for a in np.linspace(.25, math.pi - .25, 40)], .09, g)
    for i, a in enumerate(np.linspace(.3, math.pi - .3, 7)): x, y, z = arc(a, 1.03); _bloom((x, -.35, z), ['#f2a6b0', '#fff3df', '#b9a3dd', '#f7d27a'][i % 4], .42 if i % 2 else .34)
    for a in np.linspace(.42, math.pi - .42, 6): x, y, z = arc(a, 1.12); ball(mat('#86b35c', '#a9cf78', .8), (x, -.2, z), (.2, .07, .1), (0, -a + 1.2, 0))
def _cap(c, c2):
    M = [yarn(c), yarn(c2)]; dome = lambda u, v: (1.18 * math.cos(v * 1.45) * math.sin((u - .5) * 3.1), -1.0 * math.cos(v * 1.45) * math.cos((u - .5) * 3.1), 1.25 * math.sin(v * 1.45)); lathe([(1.1, -.1), (1.05, .4), (.8, .85), (.4, 1.15), (0, 1.22)], M[0], n=40); knitted(dome, 22, 13, M, lambda i, j: 1 if j in (3, 4, 7) else 0, .075)
    knitted(lambda u, v: (1.3 * math.sin((u - .5) * 3.1), -1.12 * math.cos((u - .5) * 3.1), -.34 + v * .5), 26, 4, [yarn(c2)], r=.08, rib=True); lathe([(0, -.32), (1.2, -.32), (1.2, .12), (0, .12)], yarn(c2), n=40)
    rnd = random.Random(2); w = yarn('#fff6e4'); [ball(w, (.3 * math.cos(i * 2.4) * math.sqrt(1 - q * q), -.3 * abs(math.sin(i * 2.4)) * math.sqrt(1 - q * q) - .02, 1.5 + .3 * q), .13) for i in range(60) for q in [1 - 2 * (i + .5) / 60]]; ball(w, (0, 0, 1.5), .33)
def _beret(c):
    M = [yarn(c)]; ball(M[0], (.1, 0, .1), (1.3, .9, .52)); knitted(lambda u, v: (.1 + 1.36 * math.sin((u - .5) * 3) * math.cos(v * 1.4 - .3), -.95 * math.cos((u - .5) * 3) * math.cos(v * 1.4 - .3), .1 + .58 * math.sin(v * 1.4 - .3)), 26, 8, M, r=.08); knitted(lambda u, v: (.86 * math.sin((u - .5) * 3), -.85 * math.cos((u - .5) * 3), -.42 + v * .26), 20, 2, M, r=.08, rib=True); tube([(.1, 0, .6), (.13, 0, .85), (.25, 0, .95)], .06, M[0]); _bloom((-.72, -.9, .02), '#fff3df', .3)
def _pins():
    needle2((-.95, -.1, .95), (.9, -.1, -.75), '#cf5a6e', r=.085); needle2((.95, -.2, .95), (-.9, -.2, -.75), '#7a63b4', r=.085); yarnball((0, -.45, .1), .52, '#eec05c', tail=False)
def _starpin(): g = gold(3); slab([((.8 if i % 2 == 0 else .4) * math.sin(i * math.pi / 5), (.8 if i % 2 == 0 else .4) * math.cos(i * math.pi / 5)) for i in range(10)][::-1], -.3, 0, yarn('#f6cf62'), .16); [ball(yarn('#fff6e4'), (x, -.34, z), .09) for x, z in ((0, .1), (-.2, -.1), (.2, -.1))]; ball(mat('#ffffff', None, .5), (-.12, -.36, .38), (.09, .04, .05), (0, .5, 0))
def _grad():
    k = mat('#39406b', '#4b5488', .85, 4, .2); lathe([(0, -.6), (.82, -.6), (.86, 0), (0, 0)], k, n=40); [tube([(.86 * math.sin(a), -.86 * math.cos(a), z) for a in np.linspace(-1.55, 1.55, 30)], .045, yarn('#f3c04c')) for z in (-.52,)]; g = gold(3)
    slab([(-1.55, .12), (0, -.22), (1.55, .12), (0, .46)][::-1], -.3, -.18, k, .05); ball(g, (0, -.36, .13), .1); tube([(0, -.4, .13), (.6, -.42, .06), (1.1, -.44, -.05), (1.12, -.44, -.7)], .04, yarn('#f3c04c')); lathe([(0, 0), (.09, -.05), (.14, -.45), (0, -.45)], yarn('#f3c04c'), (1.12, -.44, -.62), n=20)
def _king():
    g = gold(3); o = [(-1.1, -.55), (1.1, -.55), (1.25, .65), (.62, .05), (0, .85), (-.62, .05), (-1.25, .65)]; slab(o, -.3, -.12, g, .09); tube([(-1.1, -.36, -.42), (1.1, -.36, -.42)], .07, yarn('#cf5a6e')); [ball(g, (x, -.2, z), .15) for x, z in ((-1.25, .72), (0, .95), (1.25, .72))]; [ball(mat(c, None, .2), (x, -.34, z), r) for x, z, c, r in ((0, .1, '#e2556c', .17), (-.62, -.1, '#7fb9d8', .12), (.62, -.1, '#8fc37a', .12))]
def _santa():
    r = yarn('#cf3f50'); P = [(0, 0), (.02, .45), (.12, .85), (.42, 1.12), (.8, 1.1), (1.05, .8)]; tube([(x, 0, z) for x, z in soft([(0, -.4)] + P + [(1.1, .5)], 6)[6:37]], 1, r, radii=list(np.interp(np.linspace(0, 5, 31), range(6), [1.0, .84, .62, .42, .26, .16]))); w = yarn('#fff8ea'); ball(w, (1.1, -.1, .62), .27); [ball(w, (1.02 * math.sin(a), -.95 * math.cos(a), -.05), .24) for a in np.linspace(-1.6, 1.6, 19)]
def _tie(c, c2):
    m = yarn(c); [slab([(s * x, z) for x, z in ((.08, .13), (.5, .42), (1.05, .5), (1.1, 0), (1.05, -.5), (.5, -.42), (.08, -.13))][::s], -.28, 0, m, .08) for s in (-1, 1)]; [ball(yarn(c2), (s * x, -.27, z), (.07, .04, .07)) for s in (-1, 1) for x, z in ((.5, .12), (.8, .28), (.85, -.05), (.55, -.2), (.85, -.32))]; ball(yarn(c2), (0, -.24, 0), (.22, .16, .22))
def _bell():
    r = yarn('#cf5a6e'); tube([(x, -.5 * math.sqrt(max(0, 1 - (x / 1.6) ** 2)), .25 - .4 * (1 - (x / 1.5) ** 2)) for x in np.linspace(-1.5, 1.5, 40)], .13, r); g = gold(3); ball(g, (0, -.7, -.45), .4); tube([(.42 * math.sin(a), -.7 - .42 * math.cos(a), -.45) for a in np.linspace(-1.6, 1.6, 24)], .045, g); ball(mat('#5a3a1a'), (0, -1.05, -.6), (.1, .06, .1)); tube([(0, -1.08, -.65), (0, -1.02, -.8)], .035, mat('#5a3a1a'))
def _lace():
    w = yarn('#fffaf0'); pt = lambda x, d: (x, -.6 * math.sqrt(max(0, 1 - (x / 1.65) ** 2)) - .05, .2 - .36 * (1 - (x / 1.5) ** 2) - d)
    for d, r in ((0, .1), (.2, .05)): tube([pt(x, d) for x in np.linspace(-1.5, 1.5, 50)], r, w)
    for i in range(13):
        x = -1.38 + i * .23; q = pt(x, .42); tube([(q[0] + .125 * math.cos(a), q[1], q[2] + .16 * math.sin(a)) for a in np.linspace(0, 6.2832, 20, endpoint=False)], .04, w, True); tube([(q[0] + .06 * math.cos(a), q[1], q[2] - .24 + .06 * math.sin(a)) for a in np.linspace(0, 6.2832, 12, endpoint=False)], .035, yarn('#9fd0da'), True); ball(w, pt(x + .115, .12), .045)
    _bloom((0, -.78, -.18), '#9fd0da', .3)
def _mitt(c, c2, pat=''):
    M = [yarn(c), yarn(c2)]; H = {(4, 2), (3, 3), (4, 3), (5, 3), (2, 4), (3, 4), (4, 4), (5, 4), (6, 4), (2, 5), (3, 5), (5, 5), (6, 5), (2, 6), (6, 6)} | {(3, 6), (5, 6)}
    ball(M[0], (0, 0, .25), (.74, .4, .95)); knitted(lambda u, v: ((u - .5) * 1.6 * math.sqrt(max(.05, 1 - max(0, v * 1.5 - .5) ** 2.4)), -.46 * math.cos((u - .5) * 2.8), -.55 + v * 1.75), 9, 11, M, (lambda i, j: 1 if (i, j) in H else 0) if pat == 'heart' else (lambda i, j: 1 if j in (3, 6) or (j in (4, 5) and i % 2) else 0), .085)
    ball(M[0], (.82, -.05, .12), (.25, .24, .5), (0, .5, 0)); knitted(lambda u, v: (.62 + v * .42 + (u - .5) * .42, -.28 - .06 * math.sin(3.14 * u), -.15 + v * .55), 3, 5, M, r=.075); knitted(lambda u, v: ((u - .5) * 1.5, -.46 * math.cos((u - .5) * 2.6), -1.05 + v * .48), 11, 3, [M[1]], r=.085, rib=True); ball(M[1], (0, 0, -.82), (.68, .36, .28))
def _wrist(): [ball(yarn(['#f2a6b0', '#fff3df', '#8fc3cf', '#f7d27a'][i % 4]), (-.8 + i * .32, -.35 * math.cos((i - 2.5) * .5), .06 * (i % 2)), .22) for i in range(6)]; ball(yarn('#cf5a6e'), (0, -.62, .02), .3)
def _bdg(kind):
    if kind == 'heart': m = yarn('#e2637a'); slab([(.052 * 16 * math.sin(t) ** 3, .052 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) + .06) for t in np.linspace(0, 6.2832, 60, endpoint=False)][::-1], -.34, 0, m, .16); ball(yarn('#e2637a'), (0, -.26, .05), (.56, .16, .5)); ball(mat('#ffd9dd', None, .8), (-.4, -.42, .3), (.11, .05, .07), (0, .7, 0)); return
    if kind == 'flower': _bloom((0, -.1, 0), '#f7b7c0', 1.15); ball(mat('#fff3df', None, .5), (0, -.45, 0), (.3, .1, .3)); [ball(mat('#a5653a'), (x, -.55, z), .05) for x in (-.09, .09) for z in (-.09, .09)]; return
    g = gold(3); lathe([(0, 0), (.95, 0), (1.0, .1), (.92, .2), (0, .16)], g, r=(math.pi / 2, 0, 0), n=60); lathe([(0, .18), (.82, .18), (.8, .22), (0, .24)], {'yarn': mat('#5f9a7a', '#74b08e', .9), 'key': mat('#7a5aa8', '#9276bd', .9), 'meri': mat('#f7e3c0', None, .9)}[kind], r=(math.pi / 2, 0, 0), n=60)
    if kind == 'yarn': yarnball((0, -.4, -.06), .42, '#e58f94', tail=False); needle2((-.55, -.5, .55), (.5, -.5, -.5), '#cf5a6e', r=.05); needle2((.55, -.55, .55), (-.5, -.55, -.5), '#eec05c', r=.05)
    if kind == 'key': tube([(.24 * math.cos(a), -.34, .25 + .24 * math.sin(a)) for a in np.linspace(0, 6.2832, 24, endpoint=False)], .075, g, True); tube([(0, -.34, .02), (0, -.34, -.58)], .075, g); [box(g, (.13, -.34, z), (.24, .1, .1), bevel=.02) for z in (-.36, -.54)]
    if kind == 'meri': relief('meri_happy', 1.3, (0, -.28, -.68), .16)
WR = {'muff-red': (lambda: _muff('#cf5a6e', '#fff1dc'), 3.6, 4.2), 'muff-rib': (lambda: _muff('#e9b85c', mode='rib'), 3.6, 4.2), 'muff-rope': (lambda: _muff('#5f8fae', mode='rope'), 3.6, 4.2), 'lace': (_lace, 3.6, 2.6), 'tie': (lambda: _tie('#5b7fc0', '#fff1dc'), 2.6, 1.5), 'bell': (_bell, 3.5, 2.6),
 'rib-red': (lambda: _ribbon('#d9546c', '#9c2f45'), 3, 2.6), 'rib-sky': (lambda: _ribbon('#7fbcd6', '#4d87a3'), 3, 2.6), 'crownf': (_crownf, 4.2, 2.4), 'cap': (lambda: _cap('#5f9a9a', '#fff1dc'), 3, 4), 'beret': (lambda: _beret('#c4566a'), 3.2, 2.4), 'pins': (_pins, 2.8, 2.6), 'star': (_starpin, 2.4, 2.2), 'grad': (_grad, 3.6, 2.4), 'king': (_king, 3.2, 2.6), 'santa': (_santa, 3.4, 3),
 'mitt-red': (lambda: _mitt('#d9546c', '#fff1dc', 'heart'), 2.6, 2.8), 'mitt-sky': (lambda: _mitt('#5f8fbe', '#fff1dc'), 2.6, 2.8), 'wrist': (_wrist, 2.4, 1.2), 'b-heart': (lambda: _bdg('heart'), 2, 2), 'b-flower': (lambda: _bdg('flower'), 2.6, 2.6), 'b-yarn': (lambda: _bdg('yarn'), 2.3, 2.3), 'b-key': (lambda: _bdg('key'), 2.3, 2.3), 'b-meri': (lambda: _bdg('meri'), 2.3, 2.3)}
JOBS = {'wall-wood': wall_wood, 'wall-flower': wall_flower, 'wall-sky': wall_sky, 'floor-wood': floor_wood, 'floor-tile': floor_tile, 'floor-moss': floor_moss,
        'rug-round': lambda: rug('rug-round', ['#fff1da', '#d9727f', '#fff1da', '#8fb573']), 'rug-flower': lambda: rug('rug-flower', ['#eec05c', '#eec05c', '#e9a2a8', '#e9a2a8', '#d9727f', '#fff1da'], 8), 'rug-forest': lambda: rug('rug-forest', ['#4f8a6a', '#8fb573', '#cfdc9a', '#fff1da', '#5f9fa8']),
        'shop-back': shop_back, 'shop-front': shop_front, 'ic-room': lambda: icon('ic-room', _s_house, 3.5, 3.7, .6), 'ic-log': lambda: icon('ic-log', _s_note, 3, 3), 'ic-shop': lambda: icon('ic-shop', _s_shop, 4.2, 4.6, .6),
        'fix-window': lambda: onwall('fix-window', _window, 5, 4.4), 'fix-shelf': lambda: onwall('fix-shelf', _wshelf, 3.7, 3), 'fix-door': lambda: sprite('fix-door', _door, 3.1, 4.2)}
for k, (f, w, h) in FL.items(): JOBS['it-' + k] = lambda k=k, f=f, w=w, h=h: sprite('it-' + k, f, w, h, 130 if w < 2.4 else 100)
for k, (f, w, h) in WR.items(): JOBS['wr-' + k] = lambda k=k, f=f, w=w, h=h: onwall('wr-' + k, f, w, h)
for k, (f, w, h) in WL.items(): JOBS['it-' + k] = lambda k=k, f=f, w=w, h=h: onwall('it-' + k, f, w, h)
for k, f in TR.items(): JOBS['tr-' + k] = lambda k=k, f=f: sprite('tr-' + k, f, 1.2, 1.1, 130)
for k in ('green', 'spring', 'autumn', 'snow'): JOBS['view-' + k] = lambda k=k: onwall('view-' + k, lambda: view(k), 2.9, 3.6)
if __name__ == '__main__':
    a = sys.argv[1:]; part = [x for x in a if '/' in x]; i, n = map(int, part[0].split('/')) if part else (0, 1)
    todo = [k for k in JOBS if 'all' in a or k in a]
    for k in todo[i::n]:
        try: JOBS[k]()
        except Exception as e: import traceback; traceback.print_exc(); print('NG', k, flush=True)
