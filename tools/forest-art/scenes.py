# 森の背景。 python3 scenes.py hero-back hero-front woods trail
import sys
from lib import *
LEAF = [('#3f7a3a', '#8fc255'), ('#5a963f', '#b8d763'), ('#2f6b45', '#74ad5c')]
def clumps(k=0, **o): return [leafclump(mat(*LEAF[(k + i) % 3], .6, 2, trans=.4, vary=.22), seed=i, **o) for i in range(3)]

def H(x, y): return .10 * np.sin(x * .7 + 1) * np.cos(y * .5) + .05 * np.sin(x * 1.9 + y) + np.clip(np.abs(x) - 3.4, 0, 9) * .17 + np.clip(y - 5, 0, 30) * .05
def pathx(y): return .2 + 1.15 * np.sin((y + 3.2) * .42) * np.clip((y + 7) / 6, 0, 1)
def path(x, y): return np.clip(1.5 - np.abs(x - pathx(y)) / (.62 + .05 * np.sin(y * 3)) , 0, 1) * (y < 11)

def hero_back():
    reset(5, '#d5ecec', .85); sun((.55, .62, -.75), 4.6, '#ffe2a6', 4)
    camera((0, -11, 2.5), (0, 0, 2.25), 36)
    ground(H, path)
    c = [clumps(i) for i in range(3)]; rnd = random.Random(8)
    for i, (x, y, h, cr) in enumerate([(-5.2, 1.6, 8, 2.3), (5.6, 2.8, 8.5, 2.4), (-3.4, 6, 8, 2.2), (4.0, 8, 8.6, 2.3), (-6.5, 5.5, 9, 2.6), (7.4, 6.5, 9, 2.6), (-1.6, 11, 9, 2.4), (1.6, 13, 9.5, 2.5)]):
        tree((x, y, H(x, y) - .1), h, .3 + .02 * i % .1, cr, c[i % 3], 17, .3 * (-1) ** i, i)
    for i in range(34):
        x = rnd.uniform(-15, 15); y = rnd.uniform(13, 27); tree((x, y, H(x, y) - .2), rnd.uniform(8, 12), .3, rnd.uniform(2, 2.8), c[i % 3], 10, 0, i)
    for i in range(46):                                  # しげみ
        s = (-1) ** i; x = s * rnd.uniform(3.4, 8.5); y = rnd.uniform(1.5, 11); q = rnd.uniform(.45, 1); obj(rnd.choice(c[i % 3]), (x, y, H(x, y) + q * .35), (q * 1.25, q, q * .85), (0, 0, rnd.uniform(0, 6)))
    k = lambda x, y: (1 - path(x, y) * 1.6)
    blades(scatter(52000, (-8, 8), (-7.5, 8), H, k, 1), .17, mat('#5f9440', '#b5d765', .8, 1.2, trans=.4, coord='World'), .012, seed=2)
    blades(scatter(2600, (-7, 7), (-6, 7), H, lambda x, y: (path(x, y) < .1) * (np.abs(x) > 1.6), 3), .38, mat('#6f9f45', '#cfe27a', .8, 1.2, trans=.4, coord='World'), .016, .5, 4)
    cx, cy = 1.85, 2.3; cottage((cx, cy, H(cx, cy) - .03), .98)
    for i, p in enumerate(scatter(230, (-6, 6), (-5.5, 6), H, lambda x, y: (path(x, y) < .02) * 1.0, 6)):
        if (p[0] - cx) ** 2 + (p[1] - cy) ** 2 > 2: flower(p + np.array([0, 0, .2]), rnd.uniform(.055, .085), ['#fffaf0', '#ffd6df', '#ffe39a', '#cfd8ff'][i % 4], i)
    for x, y, s, a in [(-2.9, 1.6, .62, 0), (-2.45, 1.35, .4, 1), (-3.3, 1.25, .34, 2), (3.35, .9, .5, 0), (3.7, .65, .33, 1)]:
        mushroom((x, y, H(x, y) - .02), s, *[('#c9483f', '#e27860'), ('#d98a3c', '#f0b964'), ('#c65b78', '#e892a4')][a], seed=int(x * 9), tilt=.08)
    for x, y, r, cc in [(3.05, .1, .36, '#e2a43c'), (2.45, -.15, .25, '#5f9fa8'), (-2.2, 2.5, .3, '#c65b78')]: yarnball((x, y, H(x, y) + r * .93), r, cc, seed=int(r * 99))
    for x, y, s in [(-3.6, .5, .8), (4.2, 1.6, 1), (-1.9, 3.8, .7), (3.4, 4, .9), (-4.6, 3, 1)]: fern((x, y, H(x, y)), s, seed=int(x * 7))
    for x, y in [(.72, .9), (-.95, 3.4)]:                 # 道ばたの明かり
        z = H(x, y); w = wood('#6a4932', '#94704a', 'z'); tube([(x, y, z - .1), (x + .02, y, z + 1.05), (x + .05, y, z + 1.22)], .045, w); tube([(x, y, z + 1.12), (x - .34, y - .05, z + 1.16)], .03, w)
        lantern((x - .3, y - .05, z + .62), .5, 2.2); lamp((x - .3, y - .4, z + .8), 9)
    fog('#eaf2cc', 13, 21, .92); backdrop('#eaf2cc', '#fffbe0'); render('hero-back', 2000, 1000, False)

def hero_front():
    """いちばん手前の草・花・枝。人物より前に重ねる"""
    reset(9, '#d5ecec', .9); sun((.55, .62, -.75), 4.6, '#ffe2a6', 4); camera((0, -11, 2.5), (0, 0, 2.25), 36); c = clumps(2, size=.15); rnd = random.Random(4)
    h0 = lambda x, y: 0 * x + 1.16 + .035 * np.clip(np.abs(x) - 1.2, 0, 9) ** 2
    m = mat('#4d8237', '#a9cf5c', .8, 1.2, trans=.4, coord='World')
    blades(scatter(5200, (-4.4, 4.4), (-7.2, -6.3), h0, lambda x, y: .35 + .65 * (np.abs(x) > 1.4), 1), .34, m, .012, .45, 2)
    for i, p in enumerate(scatter(64, (-4.2, 4.2), (-7, -6.4), h0, lambda x, y: (np.abs(x) > 1.0) * 1.0, 6)): flower(p + np.array([0, 0, rnd.uniform(.2, .36)]), rnd.uniform(.045, .07), ['#fffaf0', '#ffc9d6', '#ffe39a', '#cfd8ff'][i % 4], i)
    for x, s in [(-2.25, .55), (2.3, .6), (3.1, .7), (-3.1, .7)]: fern((x, -6.7, h0(x, 0) - .02), s, ('#3b7a3c', '#93c55c'), seed=int(x * 7))
    for x, y, s, a in [(-1.75, -6.8, .32, 0), (-1.52, -6.9, .2, 1), (1.72, -6.8, .27, 2), (-3.5, -6.8, .4, 1), (3.6, -6.8, .42, 0)]:
        mushroom((x, y, h0(x, 0) - .02), s, *[('#c9483f', '#e27860'), ('#d98a3c', '#f0b964'), ('#c65b78', '#e892a4')][a], seed=int(x * 9), tilt=.08)
    yarnball((2.0, -6.9, h0(2.0, 0) + .13), .14, '#c94f64'); yarnball((-2.75, -6.9, h0(-2.75, 0) + .16), .17, '#5f9fa8')
    render('hero-front', 2000, 1000, True)

def woods():
    """ページ全体のうしろ。字や紙が主役なので、しずかで暗めの森"""
    reset(12, '#7fb3a8', .5); sun((.4, .7, -.8), 2.6, '#e8f0b4', 5); camera((0, -11, 3.2), (0, 0, 3.7), 34); c = [clumps(i) for i in range(3)]; rnd = random.Random(21)
    h = lambda x, y: .1 * np.sin(x) + .06 * y; ground(h, lambda x, y: 0 * x, ('#2f5f42', '#55884f'))
    for i, (x, y) in enumerate([(-2.9, -1.5), (3.0, -.5), (-2.2, 4), (2.4, 5), (-4.2, 7), (4.6, 8), (.3, 10), (-1.8, 13), (1.9, 14), (-5, 14), (5.5, 15), (0, 18), (-3, 19), (3.4, 20)]): tree((x, y, h(x, y) - .1), 12, .34, 2.6, c[i % 3], 16, .3 * (-1) ** i, i, low=.42)
    blades(scatter(26000, (-6, 6), (-7, 8), h, lambda x, y: 0 * x + 1, 1), .25, mat('#3d7547', '#7fb063', .8, 1.2, trans=.4, coord='World'), .014, seed=2)
    for i in range(16): x = rnd.uniform(-4, 4); y = rnd.uniform(-4, 5); fern((x, y, h(x, y)), rnd.uniform(.5, .9), ('#2f6a44', '#6ba85a'), seed=i)
    fog('#8fc0a0', 11, 18, .92); backdrop('#8fc0a0', '#b9dcae'); render('woods', 900, 1600, False)

STOP = [(.27, .1), (.73, .3), (.27, .5), (.73, .7), (.27, .9)]       # 地図の5つの場所（よこ、たて。左上が0）
def trail():
    """レッスンの地図の地面。真上に近いななめから見る。上から下へ道がつづく"""
    W, HH, T = 9.0, 17.0, math.radians(38); reset(17, '#d8ecdf', .8); sun((.55, .35, -.8), 4.2, '#ffe6b4', 5)
    d = Vector((0, math.sin(T), -math.cos(T))); camera(-d * 30, (0, 0, 0), 50, ortho=HH); k = 1 / math.cos(T)
    X = lambda u: (u - .5) * W
    Y = lambda v: (.5 - v) * HH * k
    def px(y): v = .5 - y / HH / k; return X(.5 - .23 * np.cos((v - .1) / .2 * np.pi))
    h = lambda x, y: .07 * np.sin(x * .9 + y * .4)
    def pa(x, y):
        q = np.clip(1.6 - np.abs(x - px(y)) / (.62 + .06 * np.sin(y * 2.3)), 0, 1)
        for u, v in STOP: q = np.maximum(q, np.clip((1.25 - np.hypot(x - X(u), y - Y(v))) * 3, 0, 1))
        return q
    ground(h, pa, x=(-6, 6), y=(-13, 14), n=(160, 340)); c = [clumps(i) for i in range(3)]; rnd = random.Random(5)
    blades(scatter(90000, (-5, 5), (-12, 13), h, lambda x, y: 1 - pa(x, y) * 1.6, 1), .16, mat('#5f9440', '#b5d765', .8, 1.0, trans=.4, coord='World'), .014, seed=2)
    P = scatter(520, (-4.6, 4.6), (-12, 12.4), h, lambda x, y: (pa(x, y) < .02) * 1.0, 6)
    for i, p in enumerate(P): flower(p + np.array([0, 0, .16]), rnd.uniform(.06, .1), ['#fffaf0', '#ffc9d6', '#ffe39a', '#cfd8ff'][i % 4], i)
    for i in range(44):                                  # りょうはじの、しげみ・木・きのこ
        s = (-1) ** i; y = -12.5 + i * .58; x = s * rnd.uniform(4.0, 5.0); q = rnd.uniform(.45, .85); obj(rnd.choice(c[i % 3]), (x, y, .3), (q * 1.1, q, q), (0, 0, rnd.uniform(0, 6)))
    for i, (u, v) in enumerate([(.88, .05), (.1, .2), (.9, .42), (.1, .62), (.92, .82), (.62, .985)]):
        x, y = X(u), Y(v)
        if i % 2: mushroom((x, y, 0), .6, seed=i); mushroom((x + .5, y - .3, 0), .36, '#d98a3c', '#f0b964', seed=i + 1); fern((x - .1, y + .6, 0), .8, seed=i)
        else: yarnball((x, y, .34), .36, ['#e2a43c', '#5f9fa8', '#c65b78'][i // 2 % 3], seed=i); fern((x + .4, y + .5, 0), .8, seed=i); mushroom((x - .55, y + .1, 0), .3, '#c65b78', '#e892a4', seed=i)
    for u, v in STOP:                                    # 場所ごとの、丸い広場の石
        for j in range(11):
            a = j * .571; x, y = X(u) + 1.12 * math.cos(a), Y(v) + 1.12 * math.sin(a); ball(mat('#b9ad98', '#ddd3bf', .9, 3, .3, vary=.12), (x, y, .03), (.2, .16, .1), (0, 0, a))
    render('trail', 900, 1700, False)

for n in sys.argv[1:]: globals()[n.replace('-', '_')]()
