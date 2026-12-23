# クリスマスの2日間イベントの絵。 python3 xmas.py 名前…   （名前は下の J。書き出しまで、これ1つでする）
#   tree-off tree-on … イベントの大きなツリー（灯りの前とあと。同じ形なので、重ねて切りかえる）   box-m box-p box-b … プレゼントの箱   open-m open-p open-b … あけた箱   lights … 部屋の上の灯り   → img/xmas/
#   sori okashi … もらえる小物（img/room/ と、画面に出る SIZE の行）   tonakai … 頭につける物（img/wear/）   p-xtree … 模様のトロフィー（img/room/）
import os, sys
import trophy5
from season import *
from trophy5 import *
import post, season
bow = season.bow; ball = season.ball                      # trophy5 にも同じ名前の物がある
HERE = os.path.dirname(os.path.abspath(__file__)); IMG = os.path.join(HERE, '../../img'); SRC = os.environ.get('ART_OUT', '/tmp/forest-out')
def smooth(P, n=8):
    """点を通る、なめらかな線"""
    P = [np.array(p, float) for p in P]; Q = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]; f = lambda a, b, c, d, t: .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3); return [tuple(f(*Q[i:i + 4], k / n)) for i in range(len(P) - 1) for k in range(n)] + [tuple(P[-1])]
BULB = ['#ffd75e', '#ff7f6e', '#8fd8ff', '#ffb3d1', '#b8f08a']
DIM = dict(zip(BULB, ['#b89a4c', '#a8574e', '#5d8ea6', '#ad7a8f', '#7f9f66']))
def bulb(p, c, on, r=.075): ball(mat(c, None, .35, emit=1.1) if on else mat(DIM[c], None, .3), p, (r, r, r * 1.35)); ball(mat('#3a5a42'), (p[0], p[1], p[2] + r * 1.35), r * .55)
def tree(on):
    ringstack([(.72 + .14 * i / 6, .06 + i * .13) for i in range(7)], 0, .09, ['#b98350', '#d6a971']); lathe([(0, 0), (.7, 0), (.84, .8), (0, .8)], mat('#6b4a33')); tube([(0, 0, .7), (0, 0, 1.7)], .22, wood('#6b4a33', '#8a6242', 'z'))
    T4 = ((1.15, 2.35, 1.75), (2.3, 1.95, 1.65), (3.4, 1.55, 1.5), (4.4, 1.12, 1.35), (5.25, .72, 1.25)); g = ['#3f7d52', '#4f9163', '#458559']
    for k, (z0, R, h) in enumerate(T4):
        ringstack([(R * (1 - .84 * i / 13) + .03, z0 + h * i / 13) for i in range(14)], 0, .115, g); lathe([(0, 0), (R * .96, 0), (R * .16, h), (0, h)], yarn('#346848'), (0, 0, z0))
        n = 16 - k * 2; [ball(yarn('#fffaf0'), ((R + .1) * math.cos(a), (R + .1) * math.sin(a), z0 - .02), (.15, .15, .11)) for a in np.linspace(math.pi * 1.03, math.pi * 1.97, n)]      # すその雪
    S = lambda t, k: (lambda z0, R, h: (R * (1 - .84 * t) + .17, z0 + h * t))(*T4[k])
    for k in range(5):                                      # 灯りのひもは、だんごとに、ななめにさげる
        A = np.linspace(math.pi * 1.02, math.pi * 1.98, 40); P = []
        for i, a in enumerate(A): r, z = S(.2 + .3 * i / 39 if k % 2 else .5 - .3 * i / 39, k); P.append((r * math.cos(a), r * math.sin(a), z))
        tube(P, .022, mat('#2c4a36'))
        for j, i in enumerate(range(2, 39, 5 if k < 2 else 7 if k < 4 else 9)): x, y, z = P[i]; bulb((x * 1.04, y * 1.04 - .06, z - .12), BULB[(j + k) % 5], on, .125 if k < 3 else .11)
    O = ((0, .02, 1.2, '#d4495a'), (0, .02, 1.75, '#eec05c'), (0, .1, 1.48, '#fff1da'), (1, .06, 1.13, '#8b8fc7'), (1, .08, 1.62, '#d4495a'), (1, .1, 1.85, '#fff1da'), (2, .06, 1.25, '#eec05c'), (2, .06, 1.7, '#8b8fc7'), (3, .08, 1.45, '#d4495a'), (3, .1, 1.78, '#fff1da'), (4, .1, 1.35, '#eec05c'))
    for i, (k, t, a, c) in enumerate(O): r, z = S(t, k); a *= math.pi; yarnball(((r + .08) * math.cos(a), (r + .08) * math.sin(a), z - .02), .2 if k < 3 else .16, c, tail=False, turns=4, groups=4, seed=i)
    r, z = S(.55, 1); bow((.05, -r - .12, z + .05), '#d4495a', 1.6); r, z = S(.5, 0); x, y = -.75, -r + .1          # 小さな編み地のかざり
    k2 = [yarn('#fff1da'), yarn('#4f9163')]; knitted(lambda u, v: (.62 + (u - .5) * .66, -r - .28 + .2 * v, z - .5 + v * .62), 9, 9, k2, lambda i, j: 1 if (j in (3, 4) and 2 <= i <= 6) or (j == 5 and 3 <= i <= 5) or (j in (1, 2, 6) and i == 4) else 0, r=.045)
    s = slab([(q * math.cos(a), q * math.sin(a)) for a, q in ((math.pi / 2 + i * math.pi / 5, .58 if i % 2 == 0 else .27) for i in range(10))], -.12, .12, mat('#f7cf55', '#ffe58f', .5, 2, emit=1.5 if on else .12), .07); s.location = (0, -.1, 6.85)
    if on: lamp((0, -1.2, 6.8), 22, '#ffd98a'); [lamp((x, y, z), e, c) for x, y, z, e, c in ((-1.6, -2.4, 2.2, 26, '#ffca7a'), (1.6, -2.4, 2.6, 26, '#ffca7a'), (0, -2.1, 4.4, 20, '#ffd08a'))]
BX = {'m': ('#c9485a', '#fff1da'), 'p': ('#5f9a63', '#f3cf62'), 'b': ('#8d7cc0', '#ffd7e2')}
def gift(k, op=False):
    c, r = BX[k]; m, w = yarn(c), yarn(r); box(m, (0, 0, .62), (1.7, 1.4, 1.24), bevel=.09)
    knitted(lambda u, v: ((u - .5) * 1.6, -.73, .08 + v * 1.1), 17, 11, [m], r=.055); box(w, (0, -.76, .62), (.3, .08, 1.24), bevel=.03)
    if op:
        box(mat('#3a2a26'), (0, 0, 1.2), (1.5, 1.2, .1)); t = mat('#fffaf0', '#ffffff', .9, 4); rnd = random.Random(4); [ball(t, (rnd.uniform(-.65, .65), rnd.uniform(-.55, .4), 1.24 + rnd.uniform(0, .12)), (.26, .2, .15)) for _ in range(16)]
        q = box(m, (1.12, .25, .85), (1.85, 1.5, .3), (0, 1.15, .1), bevel=.08); return
    box(m, (0, 0, 1.36), (1.88, 1.56, .34), bevel=.09); knitted(lambda u, v: ((u - .5) * 1.78, -.8, 1.24 + v * .24), 19, 3, [m], r=.055); box(w, (0, -.8, 1.36), (.32, .08, .34), bevel=.03); box(w, (0, 0, 1.55), (.32, 1.56, .06), bevel=.02)
    for d in (-1, 1): tube(smooth([(0, -.15, 1.6), (d * .4, -.25, 1.98), (d * .74, -.25, 1.96), (d * .68, -.25, 1.68), (0, -.2, 1.6)]), .1, w); tube([(0, -.3, 1.6), (d * .3, -.62, 1.64), (d * .52, -.84, 1.45)], .085, w)
    ball(w, (0, -.28, 1.68), .17)
def lights():
    X = np.linspace(-5.2, 5.2, 105); f = lambda x: -.55 * abs(math.sin((x + 5) * math.pi / 3.3333)) + .3; tube([(x, 0, f(x)) for x in X], .028, mat('#3a5a42'))
    for i in range(-15, 15): x = (i + .5) / 3; bulb((x, -.03, f(x) - .15), BULB[i % 5], True, .1)
def sori():                                              # 毛糸をのせた、木のそり
    w, w2, r = wood('#a86f43', '#cf9a66'), wood('#b98050', '#dcae7c'), yarn('#d4495a')
    for y in (-.62, .55): tube(smooth([(-1.7, y, .24), (-1.45, y, .1), (-.8, y, .07), (.9, y, .07), (1.45, y, .18), (1.78, y, .52), (1.76, y, .9), (1.5, y, 1.02), (1.36, y, .84)]), .085, r); [tube([(x, y, .1), (x, y, .62)], .07, w) for x in (-1.1, 0, 1.0)]
    [box(w2, (-.12, y, .68), (3.0, .3, .12), bevel=.04) for y in (-.52, -.18, .16, .5)]; [box(w, (x, -.02, .6), (.18, 1.3, .1), bevel=.03) for x in (-1.1, 1.0)]
    for x, y, z, R, c in ((-.95, -.15, 1.2, .5, '#d4495a'), (0, -.2, 1.22, .52, '#fff1da'), (.9, -.1, 1.14, .44, '#5f9a63'), (-.45, .1, 1.86, .43, '#eec05c'), (.45, .1, 1.82, .4, '#8b8fc7')): yarnball((x, y, z), R, c, tail=False, seed=int(R * 100))
    needle2((-.3, -.1, 2.9), (.12, -.1, 1.7), '#cf5a6e', r=.05); needle2((.42, -.1, 2.95), (-.12, -.1, 1.75), '#4f9a98', r=.05); tube(smooth([(1.72, -.62, .8), (2.02, -.75, .55), (1.95, -.9, .16), (1.45, -1.0, .06), (.9, -1.0, .06)]), .04, yarn('#fff1da')); bow((-.05, -.78, .72), '#eec05c', 1.5)
def okashi():                                            # おかしの家
    b, i = mat('#a9683a', '#c4844f', .85, 4, .2), mat('#fffaf2', '#ffffff', .6, 3, .1); box(i, (0, 0, .06), (2.1, 1.3, .14), bevel=.06); plate([(-.68, .1), (.68, .1), (.68, .95), (0, 1.6), (-.68, .95)], -.4, .4, b, .04)
    for s in (-1, 1): box(b, (s * .44, -.02, 1.33), (1.28, 1.08, .1), (0, s * .765, 0), bevel=.03); tube([(s * (.02 + .88 * t), -.58, 1.78 - .85 * t + .03 * math.sin(t * 26)) for t in np.linspace(0, 1, 40)], .07, i); [ball(mat(c, None, .3), (s * (.16 + .2 * q), -.63, 1.65 - .195 * q), .065) for q, c in enumerate(('#d9485f', '#6fb06a', '#f0c04c', '#8b8fc7'))]
    [ball(i, (s * (.86 - .02 * q), -.45 + q * .3, .9), (.08, .1, .13)) for s in (-1, 1) for q in range(4)]
    plate([(-.2, .12), (.2, .12), (.2, .5)] + [(.2 * math.cos(a), .5 + .2 * math.sin(a)) for a in np.linspace(.3, 2.84, 8)] + [(-.2, .5)], -.44, -.38, mat('#7a4526'), .02); tube([(-.23, -.45, .13), (-.23, -.45, .52)] + [(.23 * math.cos(a), -.45, .52 + .23 * math.sin(a)) for a in np.linspace(math.pi, 0, 12)] + [(.23, -.45, .13)], .035, i); ball(mat('#f0c04c', None, .3), (.11, -.47, .36), .04)
    for s in (-1, 1): ball(mat('#ffe28a', None, .4, emit=.7), (s * .44, -.41, .62), (.14, .05, .14)); tube([(s * .44 + .16 * math.cos(a), -.45, .62 + .16 * math.sin(a)) for a in np.linspace(0, TAU, 20, endpoint=False)], .03, i, True)
    ball(mat('#d9485f', None, .3), (0, -.45, 1.17), (.13, .05, .12)); [tube([(s * .87, -.5 + 0, .12), (s * .87, -.5, .55), (s * .82, -.5, .68), (s * .73, -.5, .66), (s * .7, -.5, .56)], .05, mat('#e2574f', None, .4)) for s in (-1, 1)]; [ball(i, (s * .87, -.54, z), (.055, .03, .035)) for s in (-1, 1) for z in (.22, .36, .5)]; tube([(.42, .1, 1.3), (.42, .1, 1.86)], .13, b); ball(i, (.42, .08, 1.9), (.19, .17, .1))
def tonakai():                                           # トナカイのつの
    r, d, e = yarn('#8a5a3a', '#a06c48'), yarn('#b98350'), yarn('#f0c9ae'); A = np.linspace(.42, math.pi - .42, 30); tube([(1.3 * math.cos(a), -.25, 1.0 * math.sin(a) - .95) for a in A], .13, yarn('#d4495a'))
    for s in (-1, 1):
        tube([(s * .5, 0, -.1), (s * .62, 0, .5), (s * .95, 0, .95), (s * 1.0, 0, 1.5)], .15, r, radii=[1.15, 1, .9, .7]); tube([(s * .64, 0, .55), (s * .4, 0, .95), (s * .36, 0, 1.25)], .12, r, radii=[1, .85, .7]); tube([(s * .93, 0, .92), (s * 1.3, 0, 1.05), (s * 1.42, 0, 1.3)], .115, r, radii=[1, .85, .7]); [ball(r, p, q) for p, q in (((s * 1.0, 0, 1.52), .115), ((s * .36, 0, 1.27), .09), ((s * 1.43, 0, 1.32), .09))]
        ball(d, (s * 1.18, -.1, -.08), (.4, .14, .2), (0, -s * .45, 0)); ball(e, (s * 1.18, -.22, -.09), (.25, .08, .1), (0, -s * .45, 0))
    g = mat('#4f9163', '#6fb06a', .7); [ball(g, (s * .3, -.42, .1), (.3, .07, .14), (0, -s * .3, 0)) for s in (-1, 1)]; [ball(mat('#e2574f', None, .3), (x, -.5, z), .12) for x, z in ((-.1, .06), (.12, .08), (0, .24))]
def cup():                                               # 小さなツリーの編み地
    base(3, .95, .36); w = wood('#8a5d3c', '#b98458', 'z'); [tube([(s * .92, .05, .36), (s * .92, .05, 2.36)], .06, w) for s in (-1, 1)]; tube([(-1.05, .03, 2.28), (1.05, .03, 2.28)], .065, wood('#8a5d3c', '#b98458')); [ball(gold(3), (s * 1.08, .03, 2.28), .1) for s in (-1, 1)]
    a, b = yarn('#fff1da'), yarn('#4f9163'); W = {4: 1, 5: 3, 6: 3, 7: 2, 8: 2, 9: 1, 10: 1, 11: 0}; box(a, (0, .02, 1.3), (1.4, .05, 1.6), bevel=.03); knitted(lambda u, v: ((u - .5) * 1.42, -.03, .5 + v * 1.6), 13, 15, [a, b], lambda i, j: 1 if (j in W and abs(i - 6) <= W[j]) or (j == 3 and i == 6) else 0, r=.058)
    [tube([(x, -.03, 2.08), (x, -.05, 2.3), (x + .05, .1, 2.3)], .025, mat('#d4495a')) for x in (-.55, -.18, .18, .55)]; o = slab([(q * math.cos(t), q * math.sin(t)) for t, q in ((math.pi / 2 + i * math.pi / 5, .2 if i % 2 == 0 else .09) for i in range(10))], -.06, .06, gold(3), .03); o.location = (0, -.13, 1.86); [ball(mat(c, None, .4), (x, -.13, z), .055) for x, z, c in ((-.2, 1.12, '#d4495a'), (.17, 1.32, '#eec05c'), (.05, 1.02, '#8b8fc7'), (-.05, 1.5, '#d4495a'))]; spark([(-1.05, 1.8, .05), (1.1, 1.5, .045)])
def crop(n): i = Image.open(f'{SRC}/{n}.png').convert('RGBA'); return i.crop(i.getchannel('A').point(lambda v: 255 * (v > 40)).getbbox())
def put(i, f, m, q=82): i = i.copy(); i.thumbnail((m, m), Image.LANCZOS); os.makedirs(os.path.dirname(f), exist_ok=True); i.save(f, quality=q, method=6); print(os.path.basename(f), i.size, os.path.getsize(f) // 1024, 'KB', flush=True)
J = ['tree-off', 'tree-on', *('box-' + k for k in BX), *('open-' + k for k in BX), 'lights', 'sori', 'okashi', 'tonakai', 'p-xtree']
if __name__ == '__main__':
    trophy5.Q.clear(); trophy5.Q['p-xtree'] = (cup, 2.7, 2.9); KS = float(os.environ.get('ART_SCALE', '1'))
    for n in [a for a in sys.argv[1:] if a in J] or J:
        t = 'xm-' + n
        if n.startswith('tree'): sprite(t, lambda: tree(n == 'tree-on'), 5.4, 7.6, 110); put(crop(t), f'{IMG}/xmas/{n}.webp', 720, 80); n == 'tree-on' and put(crop(t), f'{IMG}/xmas/icon.webp', 170)
        elif n.startswith(('box', 'open')): sprite(t, lambda: gift(n[-1], n[0] == 'o'), 3.6, 2.6, 100); put(crop(t), f'{IMG}/xmas/{n}.webp', 230)
        elif n == 'lights': light(.62, 3); lights(); cam(10, 1.4, 0, 0); render(t, 1000, 140, True); put(Image.open(f'{SRC}/{t}.png'), f'{IMG}/xmas/{n}.webp', 1000, 78)
        elif n == 'tonakai': onwall('wr-tonakai', tonakai, 3.4, 3.2); post.wear('wr-tonakai')
        elif n == 'p-xtree': sys.argv = ['x', n]; trophy5.main(__file__)
        else: w, h = {'sori': (4.6, 3.3), 'okashi': (2.3, 2.2)}[n]; p = 100 if w > 2.4 else 130; sprite(t, {'sori': sori, 'okashi': okashi}[n], w, h, p); i = crop(t); print('SIZE', n, [round(v / p / KS, 2) for v in i.size]); put(i, f'{IMG}/room/{n}.webp', 420, 84)
