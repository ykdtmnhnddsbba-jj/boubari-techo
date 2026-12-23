# お正月のイベントの絵。 python3 ny.py 名前…   （名前は下の J。書き出しまで、これ1つでする。道具は xmas.py と more.py の物）
#   kane-dai kane … 大みそかの鐘（わくと、ゆれる鐘。同じ大きさの絵なので、重ねる）   kazari … お正月の大きなかざり   fk-m fk-p fk-b … ふろしきづつみ   fo-m fo-p fo-b … ひらいた所
#   tama … お年玉ぶくろ   kuji … おみくじの箱   nenga … 年賀状の絵   garland … 部屋の上のかざり   → img/ny/
#   osechi usukine … もらえる小物（img/room/ と、画面に出る SIZE の行）   fujihat … 頭につける物（img/wear/）   p-xsheep … 模様のトロフィー（img/room/）
import xmas
from xmas import *
from more import ny_sheep, hatbase
from ceil import _bloom
import season
def blossom(p, r=.2, c='#f8c3d0', y=0): season.blossom(p if len(p) == 3 else (p[0], y, p[1]), r, c)      # p は（よこ, たて）でもよい
RED, WHT, GLD = '#d8404f', '#fff8ea', '#e9b85c'
def kane_dai():                                          # 鐘つき堂のかわりの、木のわく。鐘は別の絵
    w, w2 = wood('#a5523c', '#c97558', 'z'), wood('#a5523c', '#c97558'); snow = yarn('#ffffff')
    for s in (-1, 1): tube([(s * 2.0, .1, .1), (s * 1.75, .1, 5.6)], .2, w); lathe([(0, 0), (.42, 0), (.36, .34), (0, .36)], mat('#8d8a86', '#b5b1aa', .9, 3, .3), (s * 2.0, .1, 0)); cord([(s * (1.99 - .045 * z) + .25 * math.cos(a), .1 - .25 * math.sin(a), z + a * .02) for z in (1.1,) for a in np.linspace(0, TAU, 24)], .07, [WHT, RED], 1, False)
    box(w2, (0, .1, 4.75), (4.3, .26, .3), bevel=.05); box(w2, (0, .1, 5.65), (4.7, .34, .34), bevel=.06)
    g = [yarn('#5d6f8c'), yarn('#71849f')]                # 屋根も編み地
    for s in (-1, 1): knitted(lambda u, v, s=s: (s * (.0 + 2.75 * u), -.5 + .1 * v, 7.0 - 1.1 * u ** .8 + (v - .5) * .5), 15, 4, g, lambda i, j: j % 2, r=.1)
    plate([(-2.85, 5.75), (0, 6.85), (2.85, 5.75), (2.7, 5.62), (-2.7, 5.62)], -.42, .5, wood('#7b4a38', '#9a6350'), .05); [ball(snow, (x, -.45, 7.12 - 1.1 * (abs(x) / 2.75) ** .8), (.24, .2, .13)) for x in np.linspace(-2.6, 2.6, 15)]
    ball(gold(3), (0, -.3, 7.25), .2); [_bloom((x, -.12, 4.75), c, .24) for x, c in ((-1.5, '#ef8f9c'), (1.5, '#ef8f9c'), (-1.15, '#fff6ee'), (1.15, '#fff6ee'))]
def kane():
    n = len(lib.sc.collection.objects)
    m = [yarn('#b98a3e'), yarn('#d3a757')]; pr = [(1.12, 0), (1.08, .25), (1.0, .7), (.95, 1.2), (.9, 1.7), (.78, 2.05), (.5, 2.3), (0, 2.38)]; lathe(pr, m[0], (0, 0, 1.75), n=50)
    def surf(u, v): z = v * 2.05; r = np.interp(z, [p[1] for p in pr], [p[0] for p in pr]) + .02; a = (u - .5) * 3.1; return (r * math.sin(a), -r * math.cos(a), 1.75 + z)
    knitted(surf, 24, 18, m, lambda i, j: 1 if j in (2, 3, 13) or i % 8 == 4 else 0, r=.075); tube([(1.13 * math.cos(a), 1.13 * math.sin(a), 1.76) for a in np.linspace(0, TAU, 50, endpoint=False)], .11, yarn('#e6c06f'), True)
    tube([(.26 * math.cos(a), 0, 4.12 + .3 * math.sin(a)) for a in np.linspace(-.3, math.pi + .3, 20)], .1, gold(3)); cord([(0, 0, 4.35), (0, 0, 4.75)], .08, [RED, WHT], 1); blossom((0, -1.12, 2.55), .36, '#ef8f9c')
    bow((0, -.95, 3.72), RED, 2.0)
    e = bpy.data.objects.new('e', None); add(e); K = 1.32
    for o in list(lib.sc.collection.objects)[n:]:
        if o is not e: o.parent = e
    e.scale = (K,) * 3; e.location = (0, 0, 4.75 * (1 - K))
def kazari():                                            # 毛糸の大きなかがみもちと、びょうぶ、竹、ひつじ
    g = mat('#e2b84e', '#f7dc8f', .45, 3, .15, metal=.15)
    for i, (x0, x1) in enumerate(((-2.6, -1.3), (-1.3, 0), (0, 1.3), (1.3, 2.6))): y0, y1 = (1.4, 1.0) if i % 2 else (1.0, 1.4); obj(mesh([(x0, y0, .1), (x1, y1, .1), (x1, y1, 5.4), (x0, y0, 5.4)], [(0, 1, 2, 3)], g)); tube([(x0, y0 - .02, .1), (x0, y0 - .02, 5.4), (x1, y1 - .02, 5.4), (x1, y1 - .02, .1)], .07, wood('#8a3b34', '#a9544a', 'z'), True)
    [blossom((x, z), r, c, y=.85) for x, z, r, c in ((-1.95, 4.7, .42, '#ef8f9c'), (-1.35, 4.15, .3, '#fff6ee'), (1.9, 4.6, .4, '#fff6ee'), (1.4, 4.95, .3, '#ef8f9c'), (2.1, 3.85, .28, '#ef8f9c'), (-2.15, 3.85, .26, '#ef8f9c'))]
    w = wood('#c99a62', '#e6c592'); box(w, (0, -.1, .95), (3.0, 1.8, .16), bevel=.03); box(w, (0, -.1, .45), (1.9, 1.3, .9), bevel=.03); ball(mat('#8a5d3c'), (0, -.78, .45), (.24, .03, .24)); plate([(-1.3, 1.04), (1.3, 1.04), (1.05, .3), (.7, .7), (.35, .25), (0, .66), (-.35, .25), (-.7, .7), (-1.05, .3)], -1.06, -1.02, mat('#fffdf6'), .01)
    yarnball((0, -.1, 1.98), 1.12, WHT, '#f3e6cf', tail=False, turns=7, groups=8, seed=3); yarnball((0, -.1, 3.45), .8, WHT, '#f3e6cf', tail=False, turns=6, groups=7, seed=5)
    ball(mat('#ee8f2f', '#f7a94c', .45, 20, .15), (0, -.15, 4.42), (.42, .42, .36)); [leaf((0, 4.72), a, .55, mat('#4f8a45', '#8dbb5e'), -.3) for a in (.5, 2.6)]
    cord([(1.08 * math.sin(a), -.15 - 1.02 * math.cos(a), 2.78 - .16 * math.cos(a)) for a in np.linspace(-1.55, 1.55, 40)], .09, [RED, WHT], 1); bow((0, -1.25, 2.6), RED, 2.2)
    bm = [mat('#7fb069', '#a5cc84', .5, 2), mat('#6a9f5c', '#92bf78', .5, 2)]
    for s in (-1, 1):
        for k, (dx, h) in enumerate(((0, 2.9), (-.34, 2.3), (.34, 2.0))): x = s * 2.15 + dx; tube([(x, -.2 + .1 * k, .5), (x, -.2 + .1 * k, h)], .19, bm[k % 2]); [tube([(x + .2 * math.cos(a), -.2 + .1 * k + .2 * math.sin(a), z) for a in np.linspace(0, TAU, 20, endpoint=False)], .025, bm[1 - k % 2], True) for z in np.arange(1.1, h - .2, .5)]; ball(mat('#f3ecc8'), (x, -.2 + .1 * k, h), (.19, .19, .06), (.5, 0, 0))
        lathe([(0, 0), (.62, 0), (.66, .85), (0, .85)], yarn('#d3ae6a'), (s * 2.15, -.1, 0)); [tube([(s * 2.15 + .68 * math.cos(a), -.1 + .68 * math.sin(a), z) for a in np.linspace(0, TAU, 30, endpoint=False)], .07, yarn(c), True) for z, c in ((.3, RED), (.6, WHT))]; _bloom((s * 2.15, -.85, .95), '#ef8f9c', .3)
def bundle(k, op=False):                                 # ふろしきづつみ
    c, r = BX[k]; m = yarn(c); t = yarn(r)
    if not op:
        ball(m, (0, 0, .72), (1.02, .8, .72)); knitted(lambda u, v: (1.03 * math.cos((v - .42) * 2.1) * math.sin((u - .5) * 3), -.82 * math.cos((v - .42) * 2.1) * math.cos((u - .5) * 3), .72 + .75 * math.sin((v - .42) * 2.1)), 22, 11, [m, t], lambda i, j: (i // 3 + j // 2) % 2 * (j < 9), r=.075)
        for s in (-1, 1): ball(m, (s * .42, -.15, 1.62), (.44, .2, .24), (0, s * .5, 0)); tube([(s * .1, -.3, 1.45), (s * .5, -.6, 1.38), (s * .78, -.72, 1.12)], .15, m, radii=[1, 1, .3])
        ball(t, (0, -.32, 1.5), (.24, .2, .2)); return
    o = [(1.35 * q * math.cos(a), .95 * q * math.sin(a)) for a, q in ((i * math.pi / 4 + math.pi / 8 * 0, 1.0 if i % 2 == 0 else .74) for i in range(8))]; p = plate(o, -.04, .06, m, .05); p.rotation_euler = (-math.pi / 2, 0, 0); p.location = (0, 0, .1)
    for s in (-1, 1): ball(m, (s * 1.12, 0, .2), (.3, .22, .16), (0, -s * .6, 0))
    box(t, (0, .05, .42), (1.05, .72, .5), bevel=.06); st = mat('#ffd970', '#fff0b0', .5, 2, emit=.35); [ball(st, p, r) for p, r in (((-.35, -.2, 1.0), .09), ((.3, -.1, 1.2), .12), ((0, -.2, .86), .07), ((.55, -.1, .88), .06), ((-.1, -.1, 1.42), .06))]; bow((0, -.42, .5), RED, 1.6)
def tama():                                              # お年玉ぶくろ
    b = mat('#fffaf0', '#ffffff', .85, 3, .1); plate([(-.95, 0), (.95, 0), (.95, 2.5), (-.95, 2.5)], -.06, .06, b, .06); plate([(-.98, 2.55), (.98, 2.55), (.98, 2.12), (0, 1.86), (-.98, 2.12)], -.13, -.06, mat(RED, '#e7626f', .85, 3, .1), .04)
    knitted(lambda u, v: ((u - .5) * 1.7, -.1, .1 + v * .5), 15, 5, [yarn(RED), yarn(WHT)], lambda i, j: (i + j) % 2, r=.055); yarnball((0, -.22, 1.22), .42, '#ef8f9c', tail=False, seed=7); needle2((-.55, -.2, 1.75), (.2, -.2, .95), GLD, r=.04); blossom((.62, 1.75), .2, y=-.12); blossom((-.66, .82), .15, '#fff0d8', y=-.12)
def kuji():                                              # おみくじの箱
    w = wood('#b0503f', '#cf7560', 'z'); lathe([(0, 0), (.86, 0), (.86, 2.1), (0, 2.1)], w, n=6, r=(0, 0, math.pi / 6)); [lathe([(0, z), (.95, z), (.95, z + .16), (0, z + .16)], gold(3), n=6, r=(0, 0, math.pi / 6)) for z in (0, 1.98)]
    ball(mat('#3a2320'), (0, 0, 2.15), (.2, .2, .03)); [tube([(x, y, 2.1), (x * 2.4, y * 2, h)], .06, wood('#e3c28e', '#f6dfb4', 'z')) for x, y, h in ((-.06, 0, 2.95), (.08, .04, 2.75))]; ball(yarn(RED), (-.145, 0, 2.95), .1)
    plate([(-.36, .42), (.36, .42), (.36, 1.75), (-.36, 1.75)], -.86, -.8, mat('#fffaf0'), .03); yarnball((0, -.95, 1.38), .23, RED, tail=False, seed=2); yarnball((0, -.95, .82), .19, GLD, tail=False, seed=4); cord([(-.9, -.35, .62), (-.45, -.8, .5), (0, -.95, .3), (.45, -.8, .5), (.9, -.35, .62)], .05, [RED, WHT], 1)
def nenga():                                             # 年賀状の絵。初日の出と、ひつじ
    box(mat('#fbe3c4', '#ffeed6', .9, 1), (0, 3, 1.9), (9, .1, 4.4)); ball(yarn('#e8584f'), (1.75, 2.6, 2.15), (.95, .1, .95)); f = [yarn('#5b86b5'), yarn('#ffffff')]
    H = lambda x: 2.75 - abs(x + 1.1) ** .9 * 1.05
    for j in range(20):
        z = .2 + j * .135; X = [x for x in np.arange(-4.4, 2.4, .2) if H(x) > z]; [ball(f[1 if z > 1.95 - .28 * (i % 2) else 0], (x, 2.2, z), (.115, .08, .085)) for i, x in enumerate(X)]
    [ball(yarn(c), (x, 1.4, .1), (1.5, .4, r)) for x, r, c in ((-3.2, .5, '#8fb573'), (-.8, .4, '#a7c887'), (1.6, .5, '#8fb573'), (3.6, .55, '#a7c887'))]
    n = len(lib.sc.collection.objects); ny_sheep(); e = bpy.data.objects.new('e', None); add(e)
    for o in list(lib.sc.collection.objects)[n:]:
        if o is not e: o.parent = e
    e.location = (1.5, -.6, .1); e.scale = (.82,) * 3; [blossom((x, z), r, c, y=.2) for x, z, r, c in ((-3.7, 3.35, .4, '#ef8f9c'), (-3.1, 3.7, .28, '#fff6ee'), (3.55, 3.45, .36, '#fff6ee'), (3.05, 3.75, .26, '#ef8f9c'), (3.75, 2.8, .22, '#ef8f9c'))]
    for x, r, c in ((-2.6, .34, RED), (-1.95, .28, WHT), (-3.1, .26, GLD)): yarnball((x, -.4, r + .22), r, c, tail=False, seed=int(r * 100))
def garland():                                           # 紅白のひもに、毛糸だまと梅
    f = lambda x: -.5 * abs(math.sin((x + 5) * math.pi / 3.3333)) + .34; X = np.linspace(-5.2, 5.2, 160); cord([(x, 0, f(x)) for x in X], .05, [RED, WHT], 1.4)
    for i in range(-9, 9):
        x = (i + .5) / 1.8; z = f(x) - .17
        if i % 3 == 0: blossom((x, z), .2, '#ef8f9c' if i % 2 else '#fff6ee', y=-.05)
        elif i % 3 == 1: yarnball((x, -.05, z), .14, (RED, GLD, '#5f9a63')[i // 3 % 3], tail=False, turns=4, groups=4, seed=i + 20)
        else: p = mat('#fffdf6'); [box(p, (x + (.05 if k % 2 else -.05), -.05, z + .02 - .13 * k), (.15, .02, .14), bevel=.005) for k in range(3)]
def osechi():                                            # 毛糸のおせち（重箱）
    b, r = mat('#2f2422', '#4a3834', .3, 2), mat('#c23a40', None, .45); box(b, (0, 0, .28), (2.1, 1.5, .5), bevel=.04); box(b, (0, 0, .8), (2.1, 1.5, .5), bevel=.04); box(gold(3), (0, 0, .54), (2.12, 1.52, .04)); box(r, (0, 0, 1.05), (1.96, 1.36, .06)); [box(r, p, s) for p, s in (((0, 0, 1.1), (.05, 1.36, .14)), ((0, 0, 1.1), (1.96, .05, .14)))]
    [blossom((x, .52), .17, c, y=-.8) for x, c in ((-.6, '#ef8f9c'), (0, '#fff0d8'), (.6, '#ef8f9c'))]
    for i in range(3): tube([(-.8 + .28 * i + .1 * (1 - t / 13) * math.cos(t), .32, 1.27 + .14 * (1 - t / 13) * math.sin(t)) for t in np.linspace(0, 12, 40)], .06, yarn('#f3c04c'))            # だてまき
    [ball(yarn('#3f2f3a'), (.22 + .17 * (i % 5), .18 + .2 * (i // 5), 1.2 + .1 * (i % 2)), .1) for i in range(15)]                   # くろまめ
    for i in range(3): x = -.78 + .27 * i; ball(yarn('#fffaf2'), (x, -.38, 1.22), (.13, .2, .15)); ball(yarn('#ef8f9c'), (x, -.37, 1.3), (.135, .2, .1))      # かまぼこ
    tube([(.5 + .3 * math.cos(a), -.36, 1.22 + .24 * math.sin(a)) for a in np.linspace(.1, 3.05, 20)], .13, yarn('#ec7f5a'), radii=np.linspace(1.15, .5, 20)); [tube([(.8 + .02, -.36, 1.24), (.95, -.42 + .05 * d, 1.5)], .02, mat('#c9553a')) for d in (-1, 1)]; [ball(mat('#2c1c14'), (.76, -.5, 1.34), .035)]; [ball(yarn('#f0b54a'), (.38 + .12 * i, -.52, 1.17), .08) for i in range(3)]
def usukine():                                           # うすときね。毛糸のおもち
    w, w2 = wood('#b98350', '#dcae78', 'z'), wood('#a06c42', '#c9976a'); lathe([(0, 0), (.92, 0), (.86, .18), (.68, .5), (.74, .85), (1.0, 1.15), (1.02, 1.5), (.82, 1.52), (.72, 1.3), (0, 1.2)], w, n=50); tube([(1.03 * math.cos(a), 1.03 * math.sin(a), 1.2) for a in np.linspace(0, TAU, 50, endpoint=False)], .05, yarn(RED), True)
    ball(yarn('#fffaf2'), (0, -.05, 1.5), (.72, .68, .34)); ball(yarn('#fffaf2'), (.1, -.1, 1.75), (.36, .34, .2)); tube([(1.7, .3, .55), (.35, .1, 2.75)], .075, w2); q = tube([(-.15, .0, 2.38), (.72, .18, 3.0)], .27, wood('#c99a62', '#e6c592')); [ball(yarn(WHT), (-1.35 + .42 * i, -.75, .2), (.23, .2, .18)) for i in range(2)]; ball(yarn('#ef8f9c'), (-1.12, -.72, .5), (.22, .2, .17)); blossom((0, .85), .24, '#ef8f9c', y=-.78)
def fujihat():                                           # ふじ山のニットぼうし
    M = [yarn('#5b86b5'), yarn('#ffffff'), yarn('#e8584f')]; R = lambda v: 1.22 * (1 - v) ** .85 + .3 * v; lathe([(R(v), v * 1.75 - .1) for v in np.linspace(0, 1, 14)] + [(0, 1.68)], M[0], n=50)
    knitted(lambda u, v: ((R(v) + .03) * math.sin((u - .5) * 3.1), -(R(v) + .03) * math.cos((u - .5) * 3.1), v * 1.72 - .08), 22, 15, M, lambda i, j: 1 if j > 9 + (0, 1, -1, 1)[i % 4] else 0, r=.085)
    knitted(lambda u, v: (1.3 * math.sin((u - .5) * 3.1), -1.3 * math.cos((u - .5) * 3.1), -.42 + v * .42), 24, 4, [yarn('#fff1da')], r=.09, rib=True); lathe([(0, -.42), (1.25, -.42), (1.25, .05), (0, .05)], yarn('#fff1da'), n=50); pompom((.0, -.05, 1.98), .34, '#e8584f') if False else [ball(M[2], (.0 + .3 * math.sqrt(1 - q * q) * math.cos(i * 2.4), -.05 + .3 * math.sqrt(1 - q * q) * math.sin(i * 2.4), 1.95 + .3 * q), .12) for i in range(50) for q in (1 - 2 * (i + .5) / 50,)]; ball(M[2], (0, -.05, 1.95), .32)
def cup():                                               # 小さなひつじの編み地
    base(3, .95, .36); w = wood('#8a5d3c', '#b98458', 'z'); [tube([(s * 1.02, .05, .36), (s * 1.02, .05, 2.2)], .06, w) for s in (-1, 1)]; tube([(-1.15, .03, 2.12), (1.15, .03, 2.12)], .065, wood('#8a5d3c', '#b98458')); [ball(gold(3), (s * 1.18, .03, 2.12), .1) for s in (-1, 1)]
    a, b, h = yarn('#86aed6'), yarn('#fffaf0'), yarn('#e8c4a4'); box(a, (0, .02, 1.2), (1.6, .05, 1.42), bevel=.03); knitted(lambda u, v: ((u - .5) * 1.62, -.03, .5 + v * 1.42), 15, 13, [a], r=.058)
    [ball(b, (x, -.13, z), (.17, .1, .15)) for x, z in ((-.18, 1.42), (.08, 1.5), (.34, 1.42), (-.22, 1.18), (.05, 1.2), (.34, 1.18), (.5, 1.3), (-.02, 1.05), (.22, 1.05))]; ball(h, (-.46, -.16, 1.44), (.17, .1, .19)); ball(b, (-.44, -.2, 1.6), (.15, .08, .09)); [tube([(x, -.12, .98), (x, -.12, .78)], .045, h) for x in (-.12, .06, .28, .42)]; ball(mat('#2c1c14'), (-.52, -.27, 1.45), .028)
    [tube([(x, -.03, 1.92), (x, -.05, 2.14), (x + .05, .1, 2.14)], .025, mat(RED)) for x in (-.62, -.2, .2, .62)]; blossom((.62, .72), .13, y=-.1); spark([(-1.15, 1.7, .05), (1.2, 1.4, .045)])
S = {'kane-dai': (kane_dai, 6.2, 7.8, 620, 78), 'kane': (kane, 6.2, 7.8, 620, 80), 'kazari': (kazari, 6.0, 5.9, 640, 80), 'tama': (tama, 2.2, 2.8, 260, 82), 'kuji': (kuji, 2.2, 3.3, 330, 82)}
J = [*S, *('fk-' + k for k in BX), *('fo-' + k for k in BX), 'nenga', 'garland', 'osechi', 'usukine', 'fujihat', 'p-xsheep']
if __name__ == '__main__':
    trophy5.Q.clear(); trophy5.Q['p-xsheep'] = (cup, 2.7, 2.8); KS = float(os.environ.get('ART_SCALE', '1')); D = f'{IMG}/ny'
    for n in [a for a in sys.argv[1:] if a in J] or J:
        t = 'ny-' + n
        if n.startswith('kane'): f, w, h, m, q = S[n]; sprite(t, f, w, h, 100); put(Image.open(f'{SRC}/{t}.png').convert('RGBA'), f'{D}/{n}.webp', m, q)      # 重ねるので、切り抜かない
        elif n in S: f, w, h, m, q = S[n]; sprite(t, f, w, h, 110); put(crop(t), f'{D}/{n}.webp', m, q); n == 'kazari' and put(crop(t), f'{D}/icon.webp', 150)
        elif n[:3] in ('fk-', 'fo-'): sprite(t, lambda: bundle(n[-1], n[1] == 'o'), 3.0, 2.2, 100); put(crop(t), f'{D}/{n}.webp', 230)
        elif n == 'nenga': light(.62, 3); nenga(); camera((0, -20, 2.4), (0, 0, 1.95), 50, ortho=8.4); render(t, 900, 440, False); put(Image.open(f'{SRC}/{t}.png').convert('RGB'), f'{D}/{n}.webp', 720, 78)
        elif n == 'garland': light(.62, 3); garland(); cam(10, 1.4, 0, 0); render(t, 1000, 140, True); put(Image.open(f'{SRC}/{t}.png'), f'{D}/{n}.webp', 1000, 78)
        elif n == 'fujihat': onwall('wr-fujihat', fujihat, 3.4, 5); post.wear('wr-fujihat')
        elif n == 'p-xsheep': sys.argv = ['x', n]; trophy5.main(__file__)
        else: w, h = {'osechi': (2.6, 1.9), 'usukine': (3.6, 3.6)}[n]; p = 100 if w > 2.4 else 130; sprite(t, {'osechi': osechi, 'usukine': usukine}[n], w, h, p); i = crop(t); print('SIZE', n, [round(v / p / KS, 2) for v in i.size]); put(i, f'{IMG}/room/{n}.webp', 420, 84)
