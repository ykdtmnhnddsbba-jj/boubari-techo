# バレンタインのイベントの絵。 python3 va.py 名前…   （名前は下の J。書き出しまで、これ1つでする。道具は ny.py・xmas.py・more.py の物）
#   dai … チョコづくりの台   hako … ハートの箱（チョコは画面で重ねる。場所は HOLE）   chocos … 小さなチョコ 6つの形×3つの味   gi-m gi-p gi-b … 3人からのつつみ   garland … 部屋の上のかざり   tegami … 手紙の絵   → img/va/
#   bara post cake fondue wreath hang rug wall … 部屋の小物（img/room/ と、js/va.js に書く SIZE の行）   chohat hat ribbon box wing neck badge hoho … 身につける物（img/wear/）   fx … エフェクト fx-choco   p-xheart … 模様のトロフィー
#   dress dress2（ぽちゃまる）  coat coat2（ぶどうくん） … ふく。人の絵と同じ場所に描いて、js/va.js の PLACE に書く数字を出す
import ny, xmas
from ny import *
from more import heart, soft, disc, star, ring, pompom, brim, lay, hatbase
from more import flat as rflat, triple
from ceil import mobile, hook, TH
from PIL import ImageFilter
CHO, CHO2, ICH, SHI = ('#5f3522', '#7b4a30'), ('#8a5434', '#a86d45'), ('#ef8fa3', '#f8b3bf'), ('#fdeed6', '#fff8ea')
RD, PK, CR = '#d9485f', '#f3a3b2', '#fff1da'
AJI = [CHO2, ICH, SHI]                                   # 味: ミルク、いちご、ホワイト
def gl(c, r=.28): return mat(c[0], c[1], r, 2, .05)       # つやのあるチョコ
def shift(o, dx, dz, k=1., a=0.): return [(dx + k * (x * math.cos(a) - z * math.sin(a)), dz + k * (x * math.sin(a) + z * math.cos(a))) for x, z in o]
def rose(p, r, c, c2, seed=0):                            # 毛糸のバラ。うずまきの花びら
    m, d = yarn(c), yarn(c2); x, y, z = p; ball(d, p, (r * .92, r * .5, r * .92)); g = random.Random(seed); a0 = g.uniform(0, 6)
    for k, (n, q, w) in enumerate(((5, .74, .46), (4, .46, .38), (3, .2, .28))): [ball(m if (i + k) % 2 else d, (x + r * q * math.cos(a), y - r * (.18 + .2 * k), z + r * q * math.sin(a)), (r * w, r * .2, r * w * .72), (0, -a + math.pi / 2, 0)) for i, a in enumerate(ring(n, a0 + k))]
    tube([(x + r * .30 * (1 - t / 11) * math.cos(t + a0), y - r * .72, z + r * .30 * (1 - t / 11) * math.sin(t + a0)) for t in np.linspace(0, 9, 30)], r * .07, d)
def drip(xs, z, amp, seed=0):                             # とろけて、たれる線
    g = random.Random(seed); q = [g.uniform(.15, 1) for _ in range(40)]; return [z - amp * q[int(x * 1.9 + 20)] * (.5 - .5 * math.cos((x * 1.9 + 20) % 1 * TAU)) for x in xs]
def ichigo(p, s=1., a=0.):                                # いちご
    m = mat('#dc3f50', '#ec6470', .35, 2); x, y, z = p; o = lathe([(0, -1.0), (.3, -.85), (.72, -.2), (.8, .25), (.55, .6), (0, .68)], m, p, s, n=40, r=(0, a, 0)); sd = mat('#ffe39a', None, .5); q = lambda u, v: Vector(p) + Matrix.Rotation(a, 3, 'Y') @ Vector((u * s, -s * math.sqrt(max(.01, .62 - u * u * .95 - max(0, -v) ** 2 * .45)), v * s))
    [ball(sd, q(u, v), (.045 * s, .03 * s, .07 * s)) for u, v in ((-.4, .15), (0, .2), (.4, .15), (-.2, -.15), (.2, -.15), (0, -.45), (-.55, .32), (.55, .32))]; g = mat('#5f9a45', '#8dbb5e', .8, 3)
    [ball(g, Vector(p) + Matrix.Rotation(a, 3, 'Y') @ Vector((.34 * s * math.cos(b), -.34 * s * math.sin(b), .62 * s)), (.36 * s, .15 * s, .06 * s), (0, .25, -b)) for b in ring(7)]
def lace(o, y, c='#fffaf0', r=.1, n=34):                  # ふちの、丸いレース
    L = [Vector((x, 0, z)) for x, z in o] + [Vector((o[0][0], 0, o[0][1]))]; d = [0]
    for i in range(1, len(L)): d.append(d[-1] + (L[i] - L[i - 1]).length)
    m = yarn(c)
    for k in range(n): t = d[-1] * k / n; i = max(1, min(len(L) - 1, int(np.searchsorted(d, t)))); p = L[i - 1].lerp(L[i], (t - d[i - 1]) / max(1e-6, d[i] - d[i - 1])); ball(m, (p.x, y, p.z), (r, r * .5, r))
# ---- チョコ 6つの形。まん中 (0,0)、半径 1 くらい ----
def choco(k, a, p=(0, 0), s=1., y=0.):
    m = gl(AJI[a]); w = mat(['#fff4e4', '#fff4e4', '#c9798a'][a], None, .4); X, Z = p; q = lambda x, z, d=.0: (X + s * x, y - s * d, Z + s * z)
    if k == 'heart': plate(shift(heart(1.02), X, Z + .08 * s, s), y - .42 * s, y, m, .18 * s); tube([q(-.5 + i / 24, .12 + .1 * math.sin(i * .9), .45) for i in range(25)], .045 * s, w)
    elif k == 'star': plate(shift(soft(star(5, 1.12, .66), 5), X, Z, s), y - .42 * s, y, m, .17 * s); [ball(w, q(.32 * math.cos(b), .32 * math.sin(b), .43), .07 * s) for b in ring(5, .3)]
    elif k == 'ball':
        ball(m, q(0, 0, .1), (.92 * s, .5 * s, .92 * s))
        for g, (b, o) in enumerate(((.5, -.45), (.5, -.15), (.5, .15), (.5, .45), (-.9, .5), (-.9, .75))): tube([q(t * math.cos(b) - o * math.sin(b), t * math.sin(b) + o * math.cos(b), .1 + .5 * math.sqrt(max(0, 1 - (t * t + o * o) / .84))) for t in np.linspace(-1, 1, 24) * math.sqrt(max(.05, .8 - o * o))], .07 * s, m if g < 4 else w)
    elif k == 'hana': [ball(m, q(.58 * math.cos(b), .58 * math.sin(b), .1), (.46 * s, .36 * s, .46 * s)) for b in ring(5, math.pi / 2)]; ball(w, q(0, 0, .36), (.3 * s, .16 * s, .3 * s))
    elif k == 'kuma':
        [ball(m, q(e * .62, .62, .05), (.34 * s, .3 * s, .34 * s)) for e in (-1, 1)]; ball(m, q(0, -.05, .1), (.92 * s, .48 * s, .84 * s)); ball(w, q(0, -.28, .5), (.32 * s, .14 * s, .24 * s)); d = mat('#2c1c14' if a else '#24140c', None, .2); [ball(d, q(e * .34, .08, .55), .09 * s) for e in (-1, 1)]; ball(d, q(0, -.2, .64), (.1 * s, .05 * s, .07 * s))
    else: plate(shift([(-.8, -.85), (.8, -.85), (.8, .85), (-.8, .85)], X, Z, s), y - .3 * s, y, m, .1 * s); [plate(shift([(-.32, -.33), (.32, -.33), (.32, .33), (-.32, .33)], X + e * .38 * s, Z + f * .4 * s, s), y - .44 * s, y - .28 * s, m, .09 * s) for e in (-1, 1) for f in (-1, 1)]; plate(shift(heart(.34), X, Z, s), y - .54 * s, y - .4 * s, w, .06 * s)
KATA = ['heart', 'star', 'ball', 'hana', 'kuma', 'ita']
HOLE = [(-.66, .50), (-.22, .42), (.22, .42), (.66, .50), (-.45, .03), (0, -.02), (.45, .03), (0, -.45)]      # 箱の中の、チョコの場所（ハートの半径が 1）
def hako():                                              # ふたをあけた、ハートの箱
    R = 2.75; o = heart(R); plate(shift(o, 0, 0, 1.0), -.1, .8, yarn(RD), .12); lace(shift(o, 0, 0, 1.03), .3, '#fffaf0', .2, 46); plate(shift(o, 0, .02, .9), -.14, .1, mat('#fff3e2', '#fffaf0', .95, 3, .1), .05); cord([(x, -.16, z) for x, z in shift(o, 0, 0, .965)], .07, [RD, PK], 1, True)
    for x, z in HOLE: x, z = x * R * .98, z * R + .18; tube([((x + .5 * (1 + .06 * math.cos(b * 16)) * math.cos(b)), -.2, z + .5 * (1 + .06 * math.cos(b * 16)) * math.sin(b)) for b in np.linspace(0, TAU, 130, endpoint=False)], .07, mat('#e8b4a4', None, .8), True); ball(mat('#c98d7c', '#d9a292', .9, 3), (x, -.1, z), (.48, .06, .48))
    bow((0, -.3, 2.25), '#f3c65f', 2.3)
def dai():                                               # チョコづくりの台
    w, w2 = wood('#b98350', '#dcae78'), wood('#9a6b45', '#c39365'); box(w, (0, 0, 1.55), (6.2, 2.4, .22), bevel=.08); box(w2, (0, .1, .75), (5.5, 1.9, 1.4), bevel=.06); n = 11
    c = mat('#fff3e2', '#fffaf0', .95, 3, .15, sheen=.4, bscale=40); plate([(-2.95, 1.7), (2.95, 1.7)] + [(2.95 - i * 5.9 / 60, 1.12 - .16 * abs(math.sin(i * math.pi / 6))) for i in range(61)], -1.32, -1.22, c, .02); [plate(shift(heart(.17), x, 1.38), -1.4, -1.32, yarn(RD if i % 2 else PK), .03) for i, x in enumerate(np.linspace(-2.6, 2.6, 9))]
    b = mat('#a9d3d6', '#c9e6e6', .3, 2); lathe([(0, 0), (.62, 0), (.66, .1), (1.15, .55), (1.32, 1.12), (1.42, 1.16), (1.40, 1.24), (1.25, 1.2)], b, (-1.05, -.15, 1.66), n=60); lathe([(0, .98), (1.27, .98)], gl(CHO2, .15), (-1.05, -.15, 1.66), n=60); tube([(-1.05 + r * math.cos(t), -.15 + r * math.sin(t), 2.67) for t, r in zip(np.linspace(0, 11, 60), np.linspace(.15, 1.05, 60))], .06, gl(CHO2, .15))      # ボウルのチョコ
    [tube([(-.62 + .2 * math.cos(q) * math.sin(t), -.15 + .2 * math.sin(q) * math.sin(t), 2.55 + .62 * (1 - math.cos(t)) / 1.0 * .75) for t in np.linspace(0, math.pi, 20)], .025, mat('#d5d9dd', '#ffffff', .2, metal=.7)) for q in np.linspace(0, math.pi, 5)[:-1]]; tube([(-.62, -.15, 3.42), (-.2, .0, 4.45)], .1, wood('#a5653a', '#c98a58', 'z')); [plate(shift(heart(.13), -1.05 + 1.33 * math.sin(t) , 2.42), -.15 - 1.36 * math.cos(t) - .05, -.15 - 1.3 * math.cos(t), mat('#fffaf0'), .01) for t in (-.7, 0, .7)]
    box(w2, (1.55, -.35, 1.72), (2.35, 1.15, .1), bevel=.03)
    for i, (k, a) in enumerate((('heart', 0), ('kuma', 1), ('star', 2))): n0 = len(lib.sc.collection.objects); choco(k, a, (0, 0), .36); e = add(bpy.data.objects.new('e', None)); [setattr(o, 'parent', e) for o in list(lib.sc.collection.objects)[n0:] if o is not e]; e.location = (.85 + .7 * i, -.55, 2.08); e.rotation_euler = (-.35, 0, 0)
    lathe([(0, 0), (.34, 0), (.4, .06), (.4, .8), (.36, .8), (.34, .1)], mat('#fff6ea', None, .3), (2.35, .45, 1.66), 1.1); [tube([(2.35 + dx * .2, .45, 2.2), (2.35 + dx, .45 + dy, 3.35 + h)], .045, mat(c, None, .4)) for dx, dy, h, c in ((-.25, 0, .0, '#d9485f'), (.05, .1, .25, '#f3c65f'), (.32, 0, .05, '#8fc3a0'))]; [ball(mat(c, None, .4), (2.35 + dx, .45 + dy, 3.35 + h), .1) for dx, dy, h, c in ((-.25, 0, .0, '#d9485f'), (.05, .1, .25, '#f3c65f'), (.32, 0, .05, '#8fc3a0'))]
    ichigo((.95, .5, 2.1), .5, .15); ichigo((1.55, .62, 2.12), .52, -.2); rose((-2.55, -.6, 1.95), .36, RD, '#b93549', 2); yarnball((2.72, -.75, 1.95), .3, PK, tail=False, seed=3)
def gi(k):                                               # 3人からのつつみ。きんちゃく形の毛糸のふくろ
    c, r = {'m': ('#c9485a', '#fff1da'), 'p': ('#6fa565', '#ffd7e2'), 'b': ('#9a88cc', '#ffe39a')}[k]; m, t = yarn(c), yarn(r); lathe([(0, 0), (.95, 0), (1.12, .25), (1.08, .85), (.72, 1.42), (.42, 1.62), (.62, 1.95), (.78, 2.2), (0, 2.1)], m, s=(1, .8, 1), n=50)
    rad = lambda z: float(np.interp(z, (0, .25, .85, 1.42, 1.62), (.95, 1.12, 1.08, .72, .42))) + .03; knitted(lambda u, v: (rad(.08 + v * 1.4) * math.sin((u - .5) * 3.1), -.8 * rad(.08 + v * 1.4) * math.cos((u - .5) * 3.1), .08 + v * 1.4), 24, 14, [m], r=.075)
    [ball(m, (.68 * math.cos(b), .5 * math.sin(b), 2.1 + .06 * (i % 2)), (.2, .16, .14)) for i, b in enumerate(ring(12))]; plate(shift(heart(.5), 0, .78), -1.06, -.9, t, .08); tube([(.46 * math.cos(b), .38 * math.sin(b), 1.62) for b in ring(24)], .1, t, True); bow((0, -.45, 1.64), r, 2.6); [tube([(0, -.5, 1.6), (d * .25, -.75, 1.3), (d * .42, -.9, 1.0)], .07, t) for d in (-1, 1)]
def garland():                                           # ハートとリボンのひも
    f = lambda x: -.5 * abs(math.sin((x + 5) * math.pi / 3.3333)) + .34; cord([(x, 0, f(x)) for x in np.linspace(-5.2, 5.2, 160)], .045, [CHO2[0], CR], 1.4)
    for i in range(-9, 9):
        x = (i + .5) / 1.8; z = f(x) - .2
        if i % 3 == 0: plate(shift(heart(.24), x, z), -.14, -.02, yarn(RD if i % 2 else PK), .05)
        elif i % 3 == 1: choco(('heart', 'star', 'hana')[i // 3 % 3], i // 3 % 3, (x, z), .19, -.03)
        else: bow((x, -.05, z + .1), CR if i % 2 else PK, 1.2)
def tegami():                                            # 手紙の絵
    box(mat('#fbdfe0', '#fff0ea', .9, 1), (0, 3, 1.9), (9, .1, 4.4)); [ball(mat('#fffaf4', None, .9), (x, 2.7, z), .09) for x in np.arange(-4.2, 4.3, .6) for z in np.arange(.4, 4.1, .6)]; box(wood('#c99a62', '#e6c592'), (0, 0, -.05), (9, 4, .5), bevel=.02)
    e = add(bpy.data.objects.new('e', None)); n0 = len(lib.sc.collection.objects); hako(); [choco(KATA[i % 6], (i * 2 + i // 3) % 3, (x * 2.7, z * 2.75 + .18), .42, -.2) for i, (x, z) in enumerate(HOLE)]
    for o in list(lib.sc.collection.objects)[n0:]: o.parent = e
    e.scale = (.62,) * 3; e.location = (-1.5, .3, 1.95); e.rotation_euler = (-.12, 0, 0)
    plate([(1.0, .55), (3.6, .55), (3.6, 2.4), (1.0, 2.4)], .2, .3, mat('#fffaf0', '#ffffff', .9, 3, .1), .05); tube([(1.05, .16, 2.35), (2.3, .12, 1.45), (3.55, .16, 2.35)], .035, mat('#e8b4a4')); plate(shift(heart(.34), 2.3, 1.5), 0, .16, yarn(RD), .08)
    rose((3.55, -.5, .62), .42, RD, '#b93549', 1); rose((2.85, -.7, .5), .32, PK, '#e07f92', 4); rose((-3.75, -.5, .55), .38, PK, '#e07f92', 3); choco('kuma', 1, (1.9, .55), .34, -.7); choco('hana', 2, (1.15, .52), .32, -.7); [plate(shift(heart(.2), x, z, 1, a), 2.5, 2.6, yarn(c), .05) for x, z, a, c in ((-3.7, 3.2, .3, RD), (.6, 3.4, -.2, PK), (3.7, 3.3, -.3, RD), (2.1, 3.55, .2, '#fffaf0'))]
# ---- 部屋の小物 ----
def bara():                                              # 毛糸のバラのかご
    for j in range(7): R = .62 + .16 * j / 6; tube([((R + .045 * (-1) ** (i + j)) * math.cos(i / 32 * TAU), .8 * (R + .045 * (-1) ** (i + j)) * math.sin(i / 32 * TAU), .07 + j * .11) for i in range(32)], .065, yarn(['#b98350', '#d6a971'][j % 2]), True)
    lathe([(0, .05), (.6, .05), (.74, .75), (0, .7)], mat('#8d6239'), s=(1, .8, 1)); tube([(.78 * math.cos(a), .1, .7 + 1.25 * math.sin(a)) for a in np.linspace(0, math.pi, 30)], .055, yarn('#b98350')); g = mat('#4f8a45', '#8dbb5e', .8, 3); [leaf((x, .95), a, .5, g, y) for x, a, y in ((-.55, 2.7, -.3), (.55, .45, -.3), (-.2, 2.1, -.1), (.3, 1.1, -.1))]
    [rose(p, r, c, d, i) for i, (p, r, c, d) in enumerate((((-.42, -.32, 1.0), .33, RD, '#b93549'), ((.42, -.32, 1.02), .33, PK, '#e07f92'), ((0, -.5, .92), .3, CR, '#f0d3b0'), ((-.18, -.05, 1.38), .31, PK, '#e07f92'), ((.3, -.02, 1.4), .28, RD, '#b93549')))]; bow((0, -.72, .5), RD, 1.5)
def post_():                                             # ラブレターのポスト
    w = wood('#a5653a', '#cf9560', 'z'); lathe([(0, 0), (.85, 0), (.8, .14), (.3, .22), (0, .22)], w); tube([(0, 0, .2), (0, 0, 1.5)], .13, w); m = yarn('#e9737c'); box(m, (0, 0, 2.15), (1.9, 1.1, 1.3), bevel=.12); knitted(lambda u, v: ((u - .5) * 1.8, -.58, 1.56 + v * 1.18), 20, 13, [m, yarn('#fff1da')], lambda i, j: j in (0, 12), r=.06)
    [ball(yarn(CHO2[0]), (x, y, 2.86 + .5 * (1 - (x / 1.12) ** 2)), (.2, .62, .13)) for x in np.linspace(-1.05, 1.05, 11) for y in (0,)]; plate([(-.95, 2.7), (.95, 2.7)] + [(1.05 * math.cos(a), 2.78 + .5 * math.sin(a)) for a in np.linspace(0, math.pi, 20)], -.52, .5, m, .03)
    box(mat('#5a2f28'), (0, -.63, 2.42), (1.05, .06, .16), bevel=.03); plate([(-.4, 2.38), (.42, 2.38), (.5, 3.0), (-.32, 3.0)], -.8, -.72, mat('#fffaf0'), .02); tube([(-.31, -.83, 2.97), (.06, -.84, 2.66), (.49, -.83, 2.97)], .02, mat('#e8b4a4')); plate(shift(heart(.12), .07, 2.68), -.9, -.82, yarn(RD), .03); plate(shift(heart(.34), 0, 1.92), -.76, -.62, yarn('#fff1da'), .06)
    tube([(.98, -.1, 1.9), (1.2, -.1, 1.9), (1.2, -.1, 2.75)], .05, w); plate(shift(heart(.24), 1.24, 2.85), -.16, -.04, yarn(RD), .05); rose((-.62, -.55, .4), .3, RD, '#b93549', 2); rose((-.2, -.75, .28), .22, PK, '#e07f92', 5); [leaf((-.75, .3), a, .4, mat('#4f8a45', '#8dbb5e'), -.35) for a in (2.6, 1.7)]
def cake():                                              # ハートのチョコケーキ
    lathe([(0, 0), (.45, 0), (.3, .1), (.16, .2), (.16, .4), (.5, .48), (1.15, .5), (1.18, .58), (0, .56)], mat('#fff6ea', '#ffffff', .3)); h = heart(.98)
    def slabz(o, z0, z1, m, b=.05): p = plate(o, -(z1), -(z0), m, b); p.rotation_euler = (-math.pi / 2, 0, 0); return p
    slabz([(x, z * .85) for x, z in h], .58, 1.12, mat('#7b4a30', '#94603f', .9, 6, .3), .06); slabz([(x * 1.03, z * .87) for x, z in h], 1.0, 1.2, gl(CHO, .2), .08)
    F = [(x, z) for x, z in shift(h, 0, 0, 1.02) if z < .62]; [(tube([(x, z * .87, 1.12), (x, z * .87 - .02, 1.05 - l)], .1, gl(CHO, .2)), ball(gl(CHO, .2), (x, z * .87 - .02, 1.05 - l), (.115, .115, .12))) for i, (x, z) in enumerate(F[::2]) for l in (.1 + .3 * abs(math.sin(i * 2.3)),)]
    [ball(yarn('#fffaf0'), (x, z * .87, 1.24), (.13, .13, .12)) for x, z in shift(h, 0, 0, .8)[::4]]; ichigo((0, .05, 1.52), .38); ichigo((-.42, .28, 1.45), .28, -.3); ichigo((.42, .28, 1.45), .28, .3); [ball(yarn(PK), (x, z * .9, .62), .085) for x, z in shift(h, 0, 0, 1.1)[::3]]
def fondue():                                            # チョコの泉
    s = mat('#e9c06a', '#f7dc98', .3, 2, metal=.3); c = gl(CHO2, .16); lathe([(0, 0), (1.05, 0), (1.0, .2), (.5, .35), (.42, .8), (0, .8)], s, n=60); lathe([(0, .75), (1.2, .85), (1.45, 1.18), (1.38, 1.22), (1.15, 1.02), (0, 1.0)], s, n=60); lathe([(0, 1.1), (1.3, 1.1)], c, n=60)
    tube([(0, 0, 1), (0, 0, 3.5)], .16, s)
    for z, R, z2 in ((2.05, .98, 1.1), (2.95, .62, 2.1), (3.65, .32, 2.98)):
        lathe([(0, z), (R * .5, z + .02), (R * .92, z - .06), (R * .95, z - .14), (0, z - .16)], s, n=50); lathe([(0, z + .16), (R * .5, z + .13), (R * .95, z + .02), (R * 1.04, z - .12), (R * 1.05, z - .3)] + [(R * (1.05 + .02 * math.sin(q * 5)), z - .3 - (z - .3 - z2) * q) for q in np.linspace(.2, 1, 8)], c, n=70, wob=.02)
        [ball(c, (R * 1.04 * math.cos(a), R * 1.04 * math.sin(a), (z - .15 + z2) / 2), (.05 + .02 * (i % 3), .05 + .02 * (i % 3), (z - .15 - z2) / 2 * (1 - .12 * (i % 4)))) for i, a in enumerate(ring(19))]
    ball(c, (0, 0, 3.86), .16); plate(shift(heart(.3), 0, 4.1), -.1, .08, yarn(RD), .06)
    for a, k in ((-2.35, 0), (-1.95, 1), (-1.2, 0), (-.8, 2)):
        x, y = 1.28 * math.cos(a), 1.28 * math.sin(a)
        if k == 0: ichigo((x, y, 1.32), .27, .1)
        elif k == 1: ball(yarn('#fffaf0'), (x, y, 1.28), (.2, .2, .17))
        else: box(mat('#e9c58a', '#f3d9a8', .9, 5, .2), (x, y, 1.3), (.28, .28, .26), (.2, .1, .4), .05)
def wreath():                                            # ハートのリース
    o = heart(1.12, n=64); tube([(x, 0, z) for x, z in o], .12, yarn(CHO2[0]), True); g = [mat('#4f8a45', '#8dbb5e', .8, 2), mat('#86a94c', '#bcd06e', .8, 2)]; rnd = random.Random(2); [leaf((x, z), rnd.uniform(0, 6.2), .36, g[i % 2], -.08) for i, (x, z) in enumerate(o[::2])]
    for i, (x, z) in enumerate(o[1::4]): i % 4 == 3 and choco('heart', 2, (x, z), .2, -.16) or rose((x, -.2, z), (.25, .2, .22, .2)[i % 4], *((RD, '#b93549'), (PK, '#e07f92'), (CR, '#f0d3b0'), (PK, '#e07f92'))[i % 4], i)
    bow((0, -.3, .78), RD, 2.2); [tube([(0, -.32, .75), (d * .14, -.36, .4), (d * .26, -.34, .08)], .06, yarn(RD)) for d in (-1, 1)]
def hang():                                              # ハートのモビール
    hook(); w = wood('#a87a52', '#cc9d6e'); tube([(0, 0, -.18), (-.95, 0, -.55)], .014, mat(TH)); tube([(0, 0, -.18), (.95, 0, -.55)], .014, mat(TH)); tube([(-1, 0, -.55), (1, 0, -.55)], .05, w); [ball(yarn(RD), (s, 0, -.55), .09) for s in (-1, 1)]
    for i, (x, l, s, c) in enumerate(((-.88, .55, .32, RD), (-.44, 1.05, .28, PK), (0, .62, .36, CR), (.44, 1.2, .3, RD), (.88, .7, .3, PK))): tube([(x, 0, -.55), (x, 0, -.55 - l)], .014, mat(TH)); plate(shift(heart(s), x, -.72 - l), -.14, .02, yarn(c), .08); ball(yarn('#fffaf0'), (x, 0, -.6 - l * .5), .06)
    [choco(k, a, (x, z), .17, -.02) for k, a, x, z in (('heart', 0, -.88, -1.78), ('star', 1, 0, -1.92), ('ball', 0, .88, -1.95))]; [tube([(x, 0, z0), (x, 0, z1)], .014, mat(TH)) for x, z0, z1 in ((-.88, -1.5, -1.65), (0, -1.45, -1.75), (.88, -1.5, -1.8))]
PAT_H = ['.........', '..#...#..', '.###.###.', '.#######.', '.#######.', '..#####..', '...###...', '....#....', '.........'][::-1]
def rug():                                               # 編みこみハートのラグ
    w, d = 5.0, 3.9; cs = [yarn('#c9485a'), yarn('#fff1da'), yarn('#f3a3b2'), yarn(CHO2[0])]; box(cs[0], (0, 0, .04), (w, d, .08), bevel=.03)
    def col(i, j):
        if j < 2 or j > 20 or i < 2 or i > 44: return 3 if (i + j) % 2 else 1
        a, b = (i - 1) % 9, j - 7; q = PAT_H[b][a] == '#' if 0 <= b < 9 else False
        if q: return 1 if (i - 1) // 9 % 2 == 0 else 2
        return 2 if j in (4, 18) and i % 2 else 1 if j in (5, 17) and i % 4 == 1 else 0
    knitted(rflat(w, d), 47, 23, cs, col, r=.075); [tube([(s * w / 2, y, .08), (s * (w / 2 + .32), y + .03 * (i % 2), .04)], .045, cs[1 if i % 2 else 3]) for s in (-1, 1) for i, y in enumerate(np.linspace(-d / 2 + .1, d / 2 - .1, 24))]
def wall():                                              # 板チョコのかべ紙。下が板チョコ、上がいちごクリームで、とろけるチョコがたれる
    light(); plain('#f9d9dc', '#fbe5e4'); c, c2 = mat('#7a4830', '#8a5538', .4, 2, .04), mat('#8a5538', '#9a6444', .4, 2, .04); z1 = 3.55
    for i in range(-12, 12):
        for j in range(3): x, z = (i + .5) * 1.25, .62 + (j + .5) * .98; box(c, (x, -.02, z), (1.23, .16, .96), bevel=.05); box(c2, (x, -.12, z), (.86, .1, .6), bevel=.05); (i + j) % 3 == 0 and plate(shift(heart(.2), x, z), -.22, -.16, mat('#f3b0ba', None, .7), .03)
    def f(dx):
        X = np.linspace(-5, 5, 161); L = [.25 + .6 * abs(math.sin(q * 1.7 + 1)) for q in range(12)]; top = WALLH - .85; g = gl(CHO, .22)
        low = [top - .3 - L[int((x + 5) * 1.2) % 12] * (.5 - .5 * math.cos((x + 5) * 1.2 % 1 * TAU)) ** .45 for x in X]; plate([(x + dx, z) for x, z in zip(X, low)] + [(5 + dx, top + .3), (-5 + dx, top + .3)], -.12, .02, g, .05)
        for i in range(8):
            for j in range(3): x, z = -5 + 1.25 * i + .62 * (j % 2) + .3, 4.35 + j * 1.15; plate(shift(heart(.2 if j % 2 else .26), x + dx, z), -.05, .02, yarn(['#e9737c', '#fffaf0', '#f3a3b2'][(i + j) % 3]), .03)
    [f(d) for d in (-10, 0, 10)]; m = mat('#fff6ea', '#fffaf2', .6); box(m, (0, -.08, z1 + .1), (30, .24, .2), bevel=.05); [ball(m, (x, -.16, z1 - .02), (.16, .08, .13)) for x in np.arange(-15, 15, .3125)]; trim('#8a5538', '#a56c49'); strip('wall-va')
def cup():                                               # 小さなハートの編み地
    base(3, .95, .36); w = wood('#8a5d3c', '#b98458', 'z'); [tube([(s * 1.02, .05, .36), (s * 1.02, .05, 2.2)], .06, w) for s in (-1, 1)]; tube([(-1.15, .03, 2.12), (1.15, .03, 2.12)], .065, wood('#8a5d3c', '#b98458')); [ball(gold(3), (s * 1.18, .03, 2.12), .1) for s in (-1, 1)]
    a, b = yarn('#f3a3b2'), yarn('#fff6ea'); H = ['.....#.....', '....###....', '...#####...', '..#######..', '.#########.', '.#########.', '.###...###.', '..#.....#..']; box(a, (0, .02, 1.2), (1.6, .05, 1.42), bevel=.03); knitted(lambda u, v: ((u - .5) * 1.62, -.03, .5 + v * 1.42), 15, 13, [a, b], lambda i, j: 1 if 2 <= j < 10 and 2 <= i < 13 and H[j - 2][i - 2] == '#' else 0, r=.058)
    [tube([(x, -.03, 1.92), (x, -.05, 2.14), (x + .05, .1, 2.14)], .025, mat(RED)) for x in (-.62, -.2, .2, .62)]; rose((.72, -.35, .5), .2, RD, '#b93549', 1); choco('heart', 0, (-.72, .55), .17, -.35); spark([(-1.15, 1.7, .05), (1.2, 1.4, .045)])
# ---- 身につける物 ----
def chohat():                                            # とろけるチョコのぼうし
    b = yarn('#f6d9a8'); lathe([(0, -.42), (1.22, -.42), (1.24, .1), (1.1, .5), (.7, .95), (0, 1.12)], b, n=50); knitted(lambda u, v: (1.27 * math.sin((u - .5) * 3.1), -1.2 * math.cos((u - .5) * 3.1), -.42 + v * .55), 24, 5, [b], r=.085)
    g = gl(CHO, .18); V = []; n = 100
    for i in range(n): a = TAU * i / n; e = -.02 - .38 * abs(math.sin(a * 5 + .5)) ** 1.5 * (.55 + .45 * math.sin(a * 3 + 1)); V += [((1.36 * math.cos(q * 1.5) ** .8) * math.cos(a), -(1.3 * math.cos(q * 1.5) ** .8) * math.sin(a), e * (1 - q) ** 3 + 1.3 * math.sin(q * 1.5)) for q in np.linspace(0, 1, 16)]
    o = obj(mesh(V, [(i * 16 + j, (i + 1) % n * 16 + j, (i + 1) % n * 16 + j + 1, i * 16 + j + 1) for i in range(n) for j in range(15)], g, True)); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .12; q.offset = 1; o.modifiers.new('v', 'SUBSURF').render_levels = 1
    rnd = random.Random(5)
    for i in range(34): u, v = rnd.uniform(-1.2, 1.2), rnd.uniform(.22, .9); r = 1.47 * math.cos(v * 1.4) ** .8; p = Vector((r * math.sin(u), -r * .96 * math.cos(u), .08 + 1.36 * math.sin(v * 1.4))); d = rnd.uniform(0, 3.1); tube([p - Vector((math.cos(d), 0, math.sin(d))) * .07, p + Vector((math.cos(d), 0, math.sin(d))) * .07], .035, mat(['#f3a3b2', '#fff3d0', '#8fd0c6', '#f3c65f'][i % 4], None, .4))
    [ball(yarn('#fffaf0'), (.34 * math.cos(a), .3 * math.sin(a), 1.42), .23) for a in ring(7)]; ichigo((0, -.05, 1.85), .46, .12)
def hat(c='#fffaf0'):                                    # 職人のぼうし（まるくふくらんだ、白いぼうし）
    m = mat(c, '#ffffff', .95, 3, .15, sheen=.4, bscale=45); ball(m, (0, 0, .9), (1.2, 1.0, .62)); [ball(m, (1.02 * math.cos(a), -.72 * math.sin(a), .98 + .1 * math.sin(i * 2)), (.5, .5, .5)) for i, a in enumerate(ring(11))]; ball(m, (0, 0, 1.2), (.9, .8, .4)); lathe([(0, -.45), (1.08, -.45), (1.05, .55), (0, .6)], m, n=50)
    knitted(brim(1.14, -.46, .06), 24, 5, [yarn(CHO2[0]), yarn(CR)], lambda i, j: j == 2 and i % 2, r=.075); plate(shift(heart(.4), 0, .3), -1.32, -1.12, yarn(RD), .08); [tube([(x, -1.08 * math.cos(x * .7), .1), (x * 1.05, -1.12 * math.cos(x * .7), .7)], .03, mat('#eadfce')) for x in (-.85, -.55, .55, .85)]
def ribbon():                                            # ハートのカチューシャ
    A = np.linspace(.12, math.pi - .12, 40); cord([(1.32 * math.cos(a), -.2, .95 * math.sin(a) - .75) for a in A], .1, [CHO2[0], '#b57a50'], 1.2)
    for s in (-1, 1): tube([(s * .62, -.2, .1), (s * .78, -.2, .55)], .045, yarn(CHO2[0])); plate(shift(heart(.62), s * .88, 1.0, 1, -s * .22), -.42, -.05, yarn(RD), .16); plate(shift(heart(.34), s * .87, 1.0, 1, -s * .22), -.5, -.4, yarn(PK), .06)
    bow((0, -.42, .16), CR, 2.4); plate(shift(heart(.17), 0, .16), -.72, -.6, yarn(RD), .05)
def cbox():                                              # 手に持つ、チョコの小箱
    plate(heart(1.25), -.32, .2, yarn(RD), .1); lace(heart(1.33), 0, '#fffaf0', .11, 32); plate(heart(1.1), -.36, -.2, mat('#fff3e2', '#fffaf0', .95), .03); [choco(k, a, (x, z), .29, -.34) for k, a, x, z in (('heart', 0, -.62, .5), ('hana', 1, 0, .28), ('kuma', 0, .62, .5), ('star', 2, -.34, -.12), ('heart', 1, .34, -.12), ('ball', 0, 0, -.62))]; bow((-.85, -.45, 1.12), '#f3c65f', 1.5)
def wing():                                              # ハートのつばさ
    for s in (-1, 1):
        for k, (h, x, z, a, c, c2) in enumerate(((1.35, 1.35, .55, .62, PK, RD), (.85, 1.05, -.98, 1.45, CR, PK))):
            o = shift(heart(h, (0, .95 * h)), .1 + (.12 if k else 0), -.35 - .1 * k, 1, 0); q = [(s * (.12 + X * math.cos(a) + Z * math.sin(a)), -.35 - .12 * k + Z * math.cos(a) - X * math.sin(a)) for X, Z in heart(h, (0, .95 * h))]; plate(q, -.13 + .05 * k + .013 * (s > 0), .1 + .06 * k + .013 * (s > 0), yarn(c), .08); lace(q, .02 + .1 * k, '#fffaf0', .13, 30); cx, cz = np.mean(q, 0); plate([(cx + (X - cx) * .55, cz + (Z - cz) * .55) for X, Z in q], -.22 + .1 * k, -.08 + .1 * k, yarn(c2), .06)
    plate(shift(heart(.62), 0, -.62), -.42, .28, yarn(RD), .1); lace(shift(heart(.66), 0, -.62), -.3, '#fffaf0', .07, 26); plate([(-.35, 1.45), (.35, 1.45), (1.2, .1), (1.25, -.75), (.4, -1.25), (-.4, -1.25), (-1.25, -.75), (-1.2, .1)], -.02, .3, yarn(PK), .03); bow((0, -.5, -.42), CR, 1.3)
def neck():                                              # ハートチョコの首かざり
    f = lambda x: (x, -.55 * math.sqrt(max(0, 1 - (x / 1.6) ** 2)) - .1, .25 - .6 * (1 - (x / 1.5) ** 2)); cord([f(x) for x in np.linspace(-1.5, 1.5, 50)], .055, [RD, CR], 1.5); [ball(gl(AJI[i % 3]), f(x), .13) for i, x in enumerate((-1.2, -.9, -.6, .6, .9, 1.2))]; choco('heart', 0, (0, -.72), .5, -.72); bow((0, -.95, -.28), RD, 1.7)
def badge():                                             # ふうとうのバッジ
    m = mat('#fffaf0', '#ffffff', .9, 3, .15, sheen=.3); plate(soft([(-1.15, -.75), (1.15, -.75), (1.15, .75), (-1.15, .75)], 5) if False else [(-1.15, -.75), (1.15, -.75), (1.15, .75), (-1.15, .75)], -.22, 0, m, .1); plate([(-1.12, .74), (0, -.18), (1.12, .74)], -.3, -.2, mat('#fde3e2', '#fff0ee', .9, 3, .1), .05); tube([(-1.1, -.33, .72), (0, -.35, -.18), (1.1, -.33, .72)], .045, yarn(PK)); plate(shift(heart(.44), 0, -.1), -.52, -.32, yarn(RD), .12)
def hoho(): choco('heart', 0, (0, 0), 1.); [ball(mat(c, None, .5), (x, -.05, z), r) for x, z, r, c in ((1.15, .75, .16, '#f3a3b2'), (-1.2, -.5, .13, '#f3a3b2'))]
# ---- ふく。人の絵（640×640）と同じ場所に、同じ大きさで描く（hakana.py・wakaba.py と同じ決まり） ----
W7 = 7.68
def begin(sky=.68): reset(4, '#fff4e6', sky); sun((.5, .8, -.8), 2.3, '#fff1da', 10); sun((-.7, .5, -.1), .5, '#ffe3e6', 20); camera((0, -20, 0), (0, 0, 0), ortho=W7)
def surf(f, nu, nv, m, u=(0, 1)):
    U, V = np.meshgrid(np.linspace(*u, nu), np.linspace(0, 1, nv), indexing='ij'); X = np.stack([np.broadcast_to(np.asarray(a, float), U.shape) for a in f(U, V)], -1).reshape(-1, 3); i = (np.arange(nu - 1)[:, None] * nv + np.arange(nv - 1)).ravel(); return obj(mesh(X, np.stack([i, i + nv, i + nv + 1, i + 1], 1), m, True))
zz = lambda y: (320 - y) / 100
def dress(back, no=0):                                   # ぽちゃまる。とろけるチョコの、ケーキみたいなドレス
    begin(); CX = -.03; S_, G_, F_, B_ = [(('#f39fb0', '#f8bcc6'), CHO, CR, RD), (('#94603f', '#a9744e'), ('#ec8ea1', '#f5a9b7'), CR, '#c9485a')][no]; u = (.5, 1.5) if back else (-.5, .5); f = lambda c: mat(c[0], c[1], .95, 3, .18, sheen=.4, bscale=45)
    R = lambda V: .87 + .78 * (.5 * V + .5 * np.sin(V * math.pi / 2)) ** .9; pl = lambda T, V, a: a * V * np.sin(13 * T + .6)
    def sk(k, top, hem, amp=.05): return lambda U, V: (lambda T: (CX + (R(V) * k + pl(T, V, amp)) * np.sin(T), -.62 * (R(V) * k + pl(T, V, amp)) * np.cos(T), zz(top) + (zz(hem) - zz(top)) * V - .09 * np.cos(T) * V))(U * math.pi)
    rl = lambda U, r, z, a=0.: (CX + r * math.sin(U * math.pi), -.62 * r * math.cos(U * math.pi) - a, z - .09 * math.cos(U * math.pi))
    # すそのクリームのフリル
    m = yarn(F_)
    for k, (z, r, q, n) in enumerate(((582, 1.68, .15, 23), (570, 1.63, .12, 26))): [ball(m, rl(t, r, zz(z), .02 * k), (q, q * .8, q)) for t in np.linspace(*u, n)]
    surf(sk(1., 496, 576), 500, 60, f(S_), u)
    if not back:
        gz = gl(G_, .2); a = lambda U: (.5 - .5 * np.cos(U * TAU * 7 + .9)) ** .8 * (.68 + .32 * np.sin(U * 17 + 1))
        o = surf(lambda U, V: (lambda W_: tuple(sk(1.045, 496, 576, .04)(U, W_)))(V * (.40 + .42 * a(U))), 420, 40, gz, u); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .07; q.offset = 1; g = random.Random(4)
        E = lambda t: (.40 + .42 * float(a(np.float64(t)))); [ball(gz, tuple(float(v) for v in sk(1.055, 496, 576, .04)(np.float64(t), np.float64(E(t)))), (.05, .05, .045)) for t in np.linspace(-.49, .49, 170)]
        for i in range(44):
            t = g.uniform(-.46, .46); v = g.uniform(.05, max(.08, E(t) - .1)); p = Vector([float(x) for x in sk(1.11, 496, 576, .04)(np.float64(t), np.float64(v))]); d = g.uniform(0, 3.1); tube([p - Vector((math.cos(d), 0, math.sin(d))) * .035, p + Vector((math.cos(d), 0, math.sin(d))) * .035], .017, mat((['#f9c2cc', '#fff3d0', '#8fd0c6', '#f3c65f'] if no == 0 else ['#fffaf0', '#7b4a30', '#f3c65f', '#d9485f'])[i % 4], None, .4))
        surf(lambda U, V: (lambda T: (CX + (.87 + .03 * V) * np.sin(T), -.61 * np.cos(T), zz(463) - .10 * np.cos(T) ** 2 - .29 * V))(U * math.pi), 200, 20, f(S_), (-.5, .5)); [ball(m, (CX + .90 * math.sin(t * math.pi), -.64 * math.cos(t * math.pi), zz(464) - .10 * math.cos(t * math.pi) ** 2), (.075, .07, .075)) for t in np.linspace(-.5, .5, 23)]
        cord([rl(t, .92, zz(495), .02) for t in np.linspace(-.5, .5, 60)], .045, [B_, F_], 2); bow((CX, -.9, -1.87), B_, 1.9); [tube([(CX, -.95, -1.9), (CX + d * .13, -1.0, -2.1), (CX + d * .2, -1.05, -2.32)], .045, yarn(B_), radii=[1, 1, 1.3]) for d in (-1, 1)]; plate(shift(heart(.12), CX, -1.86), -1.2, -1.1, yarn(CR), .04)
        [ichigo((CX + s * 1.0, -.72, -2.02), .17, s * .3) for s in (-1, 1)]
    render(f'va-dress{no}-{"b" if back else "f"}', W7 * 200, W7 * 200)
HW = np.array([(210, 146, 493), (230, 137, 501), (250, 129, 508), (270, 122, 518), (290, 117, 526), (310, 112, 532), (330, 105, 538), (350, 99, 542), (370, 96, 545), (390, 93, 550), (410, 90, 553), (430, 89, 556), (450, 86, 557), (490, 84, 559), (530, 82, 561)], float)
def coat(no=0):                                          # ぶどうくん。チョコ職人のふく
    begin(); C1, C2, C3, B_ = [(('#fff6e8', '#fffdf6'), ('#7b4a30', '#8f5c3e'), RD, '#d9a84a'), (('#f6b1be', '#fac8d0'), ('#c9485a', '#d8606f'), '#7b4a30', '#fff6ea')][no]; f = lambda c: mat(c[0], c[1], .95, 3, .18, sheen=.4, bscale=45)
    def on(T, y, k=1.02):
        a, b = np.interp(y, HW[:, 0], HW[:, 1]), np.interp(y, HW[:, 0], HW[:, 2]); r = (b - a) / 200 * k; return ((a + b) / 2 - 320) / 100 + r * np.sin(T), -.62 * r * np.cos(T), zz(y)
    ri = lambda T: -32 * (1 - np.cos(T)); at = lambda T, y, k=1.02, d=0.: Vector([float(v) for v in on(np.float64(T), y + float(ri(np.float64(T))), k)]) + Vector((0, -d, 0))
    sh = lambda y0, y1, k0, k1, m, u: surf(lambda U, V: on(U, y0 + ri(U) * (1 - .75 * V) + (y1 - y0) * V + 5 * V * np.sin(9 * U), k0 + (k1 - k0) * V), 260, 40, m, u)
    sh(306, 500, 1.02, 1.045, f(C1), (-math.pi / 2, math.pi / 2)); e = lambda y, k, u=1.56, n=70: [on(np.float64(t), y + 5 * math.sin(9 * t) + ri(t) * .25, k) for t in np.linspace(-u, u, n)]; tube([tuple(map(float, p)) for p in e(500, 1.05)], .05, yarn(C2[0])); tube([tuple(map(float, p)) for p in e(488, 1.05)], .022, yarn(C2[0]))
    # 前あわせの線と、ハートのボタン2列
    tube([tuple(at(.10 + .10 * math.sin(v * 2), 312 + v * 100, 1.05)) for v in np.linspace(0, 1, 20)], .022, yarn(C2[0]))
    [(plate(shift(heart(.105), p.x, p.z), p.y - .09, p.y - .01, mat(B_, None, .4), .03)) for T in (-.30, .30) for y in (338, 366, 394) for p in (at(T, y, 1.03, .02),)]
    # まえかけ。上のはしに、たれるチョコのふち
    ap = sh(416, 494, 1.05, 1.075, f(C2), (-1.02, 1.02)); tube([tuple(map(float, on(np.float64(t), 416 + ri(t), 1.065))) for t in np.linspace(-1.56, 1.56, 70)], .05, yarn(C2[0])); m = yarn(CR); [ball(m, tuple(map(float, on(np.float64(t), 494 + 5 * math.sin(9 * t) + ri(t) * .25, 1.085))), (.085, .06, .085)) for t in np.linspace(-1.0, 1.0, 21)]
    p = at(0, 455, 1.09, .02); plate(shift(heart(.36), p.x, p.z), p.y - .12, p.y, yarn(C3), .08); lace(shift(heart(.40), p.x, p.z), p.y - .02, CR, .045, 26); [tube([tuple(at(T, y, 1.09)) for T, y in ((s * .62, 440), (s * .62, 474), (s * .9, 474), (s * .9, 440))], .018, m) for s in (-1, 1)]; tube([tuple(at(.76, 440, 1.1)), tuple(at(.72, 424, 1.12, .03))], .035, wood('#c98a58', '#e3b582', 'z')); ball(mat('#d5d9dd', '#ffffff', .3), at(.715, 419, 1.13, .03), (.07, .05, .1))
    # えりと、スカーフ
    for s in (-1, 1): plate([(float(at(s * T, y, 1.06).x), zz(y + float(ri(T)))) for T, y in ((.06, 306), (.75, 300), (.80, 326), (.42, 340))], float(at(.4, 320, 1.06).y) - .10, float(at(.4, 320, 1.06).y) + .1, f(C1), .05); tube([tuple(at(s * T, y, 1.06, .1)) for T, y in ((.10, 312), (.42, 340), (.80, 326))], .02, yarn(C2[0]))
    c = yarn(C3); cord([tuple(at(t, 302, 1.07)) for t in np.linspace(-1.55, 1.55, 60)], .055, [C3, C3], 1.5); q = at(0, 308, 1.08, .1); bow(tuple(q), C3, 2.3); [plate(shift([(-.03, 0), (.1, 0), (.24, -.36), (.02, -.42)], q.x + s * .03, q.z - .02) if s > 0 else [(q.x - .03 - x, q.z - .02 + z) for x, z in ((-.03, 0), (.1, 0), (.24, -.36), (.02, -.42))], q.y - .03, q.y + .06, c, .03) for s in (-1, 1)]
    render(f'va-coat{no}', W7 * 200, W7 * 200)
def fuku(n):
    import hakana as H, wakaba as K; no = int(n[-1] == '2'); u = 200 * KS; DST = f'{IMG}/wear'
    if n.startswith('dress'): dress(0, no); dress(1, no); L = [Image.open(f'{SRC}/va-dress{no}-{e}.png').convert('RGBA') for e in 'fb']; at = (.4935, .70)
    else: coat(no); L = [Image.open(f'{SRC}/va-coat{no}.png').convert('RGBA')]; at = (.5, .5)
    bb = [i.getchannel('A').point(lambda v: 255 * (v > 12)).getbbox() for i in L]; m = 6; b = (min(q[0] for q in bb) - m, min(q[1] for q in bb) - m, max(q[2] for q in bb) + m, max(q[3] for q in bb) + m); k = 125 / u; O = []
    for i in L:
        c = i.crop(b); c = c.resize((round(c.width * k), round(c.height * k)), Image.LANCZOS); A = c.getchannel('A'); e = np.asarray(A.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(.8)), 'f4') / 255 * .8; f = np.asarray(c, 'f4') / 255; al = f[..., 3]; o = al + e * (1 - al); rgb = (f[..., :3] * al[..., None] + np.array([.40, .27, .17]) * (e * (1 - al))[..., None]) / np.maximum(o, 1e-4)[..., None]; O.append(Image.fromarray((np.clip(np.dstack([rgb, o]), 0, 1) * 255).astype('u1')))
    if len(O) > 1: [i.save(f'{DST}/va-{n}-{e}.webp', quality=84, method=6) for i, e in zip(O, 'fb')]; t = Image.alpha_composite(O[1], O[0]); t.thumbnail((312, 312), Image.LANCZOS)
    else: t = O[0]
    t.save(f'{DST}/va-{n}.webp', quality=86, method=6); w = (b[2] - b[0]) * 100 / u / 640; print(f"'va-{n}':[{((b[0] + b[2]) / 2 * 100 / u - 64) / 640 - at[0]:.4f},{((b[1] + b[3]) / 2 * 100 / u - 64) / 640 - at[1]:.4f},{w:.4f},0]", t.size, flush=True)
RM = {'bara': (bara, 2.0, 2.3), 'post': (post_, 2.9, 3.6), 'cake': (cake, 2.35, 2.1), 'fondue': (fondue, 3.2, 4.6)}
WE = {'chohat': (chohat, 3.4, 4.2), 'hat': (hat, 3.6, 3.6), 'ribbon': (ribbon, 3.6, 3.4), 'box': (cbox, 3.2, 3.2), 'wing': (wing, 6.6, 5.2), 'neck': (neck, 3.6, 3), 'badge': (badge, 2.8, 2.2), 'hoho': (hoho, 3, 2.6)}
J = ['dai', 'hako', 'chocos', *('gi-' + k for k in 'mpb'), 'garland', 'tegami', *RM, 'wreath', 'hang', 'rug', 'wall', *WE, 'fx', 'p-xheart', 'dress', 'dress2', 'coat', 'coat2']
if __name__ == '__main__':
    trophy5.Q.clear(); trophy5.Q['p-xheart'] = (cup, 2.7, 2.8); KS = float(os.environ.get('ART_SCALE', '1')); D = f'{IMG}/va'; args = [a for a in sys.argv[1:] if a in J] or J
    size = lambda n, i, p: print('SIZE', f'va-{n}', [round(v / p / KS, 2) for v in i.size], flush=True)
    for n in args:
        t = 'va-' + n
        if n == 'dai': sprite(t, dai, 6.6, 5.4, 110); put(crop(t), f'{D}/dai.webp', 640, 82)
        elif n == 'hako': onwall(t, hako, 6.6, 6.2, 110); i = Image.open(f'{SRC}/{t}.png').convert('RGBA'); put(i, f'{D}/hako.webp', 620, 82); put(crop(t), f'{D}/icon.webp', 150)      # チョコを重ねるので、切り抜かない
        elif n == 'chocos':
            c = Image.new('RGBA', (120 * 6, 120 * 3))
            for i, k in enumerate(KATA):
                for a in range(3): onwall(f'{t}-{k}{a}', lambda: choco(k, a), 2.6, 2.6, 92); post.wear2 = None; q = Image.open(f'{SRC}/{t}-{k}{a}.png').convert('RGBA'); q = q.resize((120, 120), Image.LANCZOS); c.paste(q, (i * 120, a * 120))
            put(c, f'{D}/choco.webp', 720, 86)
        elif n[:3] == 'gi-': sprite(t, lambda: gi(n[-1]), 2.8, 2.7, 110); put(crop(t), f'{D}/{n}.webp', 300)
        elif n == 'garland': light(.62, 3); garland(); cam(10, 1.4, 0, 0); render(t, 1000, 140, True); put(Image.open(f'{SRC}/{t}.png'), f'{D}/{n}.webp', 1000, 78)
        elif n == 'tegami': light(.62, 3); tegami(); camera((0, -20, 2.4), (0, 0, 1.95), 50, ortho=8.4); render(t, 900, 440, False); put(Image.open(f'{SRC}/{t}.png').convert('RGB'), f'{D}/{n}.webp', 720, 78)
        elif n in RM: f, w, h = RM[n]; p = 100 if w > 2.4 else 130; sprite(t, f, w, h, p); i = crop(t); size(n, i, p); put(i, f'{IMG}/room/{t}.webp', 420, 84)
        elif n == 'wreath': onwall(t, wreath, 3.2, 3.2); i = crop(t); size(n, i, 100); put(i, f'{IMG}/room/{t}.webp', 420, 84)
        elif n == 'hang': light(); hang(); cam(2.6, 2.6, 0, -1.2); render(t, 260, 260, True); i = crop(t); size(n, i, 100); put(i, f'{IMG}/room/{t}.webp', 420, 84)
        elif n == 'rug': lay(t, rug); i = crop(t); size(n, i, 100); put(i, f'{IMG}/room/{t}.webp', 420, 84)
        elif n == 'wall': wall(); i = Image.open(f'{SRC}/wall-va.png').convert('RGB'); i = i.crop((0, 0, i.width, round(i.height * .611))); i.save(f'{IMG}/room/wall-va.webp', quality=84, method=6)
        elif n in WE: f, w, h = WE[n]; onwall('wr-' + t, f, w, h); print(*post.wear('wr-' + t), flush=True)
        elif n == 'fx': [onwall(f'fx-{k}', f, 2.9, 2.9) for k, f in (('cho', lambda: choco('heart', 0)), ('cho2', lambda: choco('hana', 1)), ('cho3', lambda: choco('star', 2)), ('choh', lambda: plate(heart(1.12, (0, .08)), -.4, 0, yarn(RD), .22)))]
        elif n == 'p-xheart': sys.argv = ['x', n]; trophy5.main(__file__)
        else: fuku(n)
