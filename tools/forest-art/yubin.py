# 手紙のトロフィー6つと、飾る部屋「森のゆうびん局」。
# 小物: python3 yubin.py ltr1 ltr7 …（書き出し方は trophy5.py と同じ）。部屋: python3 yubin.py hall → post.py hall
import trophy5
from trophy5 import *
import hall
from room import _bloom
from hall import spot, lamp_on, group, sky, rug0, skein, fluff
RED = ('#c8414f', '#dc6470')
def env(s=1, c='#fff6e4', seal='#cf4a55', back='#f3e2c2'):
    """ふうとう。よこ1.4、たて0.95。まん中が原点で、手前（-y）が、とじる面"""
    m = mat(c, None, .9, 6, .06); q = mat(back, None, .9, 6, .06); slab([(-.7 * s, -.47 * s), (.7 * s, -.47 * s), (.7 * s, .47 * s), (-.7 * s, .47 * s)], -.05 * s, .05 * s, m, .025 * s)
    slab([(-.69 * s, .47 * s), (0, -.08 * s), (.69 * s, .47 * s)], -.085 * s, -.045 * s, q, .02 * s); [tube([(k * .68 * s, -.056 * s, -.45 * s), (k * .1 * s, -.056 * s, .0)], .011 * s, mat('#d9bd8f', None, .9)) for k in (-1, 1)]
    if seal: ball(mat(seal, None, .35), (0, -.1 * s, -.05 * s), (.13 * s, .05 * s, .13 * s))
def stamp(p, who, c, s=1, r=0):
    """切手。まわりは、ぎざぎざ"""
    def f():
        m = mat('#fffaf0', None, .9); box(m, (0, 0, 0), (1.26, .08, 1.6), bevel=.02)
        for i in range(11): [ball(m, (-.6 + i * .12, 0, k * .8), (.05, .035, .05)) for k in (-1, 1)]
        for i in range(14): [ball(m, (k * .63, 0, -.78 + i * .12), (.05, .035, .05)) for k in (-1, 1)]
        box(mat(c, None, .9, 4, .1), (0, -.05, .02), (1.0, .03, 1.3), bevel=.02); relief(who, .92, (0, -.07, -.42), .16, back=False)
    return group(f, p, s, (0, r, 0))
def bird(p, s=1, c='#5fa9cf', c2='#fff3df', f=1):
    """青い鳥。f=1 で右むき"""
    def g():
        a = yarn(c); b = yarn(c2); d = yarn('#4a8db5'); ball(a, (0, 0, 0), (.52, .38, .4)); ball(b, (.1, -.12, -.1), (.36, .3, .28)); ball(a, (.42, -.03, .38), .3); slab([(-.42, .08), (-1.0, .36), (-.92, .14), (-1.02, -.02), (-.42, -.12)], -.08, .08, d, .05); lathe([(0, 0), (.075, 0), (0, .2)], mat('#eba24a', None, .6), (.68, -.03, .36), r=(0, math.pi / 2, 0)); ball(mat('#2b2028', None, .2), (.5, -.29, .44), .045); ball(mat('#f2a6a0', None, .9), (.36, -.31, .32), (.07, .03, .05))
        for y, k in ((-.34, 1), (.34, .8)): slab([(.15, .05), (-.1, .62 * k), (-.42, .95 * k), (-.62, .78 * k), (-.52, .3), (-.25, -.08)], y - .05, y + .05, d, .05)
    return group(g, p, s, (0, 0, 0 if f > 0 else math.pi))
def parcel(p, w, d, h, c='#c79a66', rib='#cf5a6e', r=0):
    """小づつみ。毛糸のひもで、十字にむすぶ"""
    def g():
        box(mat(c, None, .9, 6, .12), (0, 0, h / 2), (w, d, h), bevel=.05); y = yarn(rib); e = .03
        tube([(0, -d / 2 - e, 0), (0, -d / 2 - e, h + e), (0, d / 2 + e, h + e), (0, d / 2 + e, 0)], .05, y); tube([(-w / 2 - e, 0, 0), (-w / 2 - e, 0, h + e), (w / 2 + e, 0, h + e), (w / 2 + e, 0, 0)], .05, y); slab([(w * .14, h * .55), (w * .4, h * .55), (w * .4, h * .85), (w * .14, h * .85)], -d / 2 - .02, -d / 2 + .02, mat('#fff6e4', None, .9), .01)
    return group(g, p, 1, (0, 0, r))
def postbox(s=1):
    """赤いゆうびんポスト。毛糸のぼうしをかぶっている"""
    m = mat(*RED, .38, 3); k = mat('#5a3038', None, .6); lathe([(0, 0), (.62, 0), (.62, .1), (.5, .16), (.5, .34), (0, .34)], k, s=s); lathe([(.5, .3), (.56, .36), (.56, 1.72), (.66, 1.76), (.66, 1.86), (.52, 1.98), (.25, 2.12), (0, 2.16)], m, s=s, n=60)
    box(k, (0, -.55 * s, 1.5 * s), (.62 * s, .12 * s, .11 * s), bevel=.02); slab([(-.36 * s, 1.6 * s), (.36 * s, 1.6 * s), (.36 * s, 1.67 * s), (-.36 * s, 1.67 * s)], -.68 * s, -.5 * s, m, .02); slab([(-.27 * s, .74 * s), (.27 * s, .74 * s), (.27 * s, 1.22 * s), (-.27 * s, 1.22 * s)], -.6 * s, -.5 * s, mat('#fff6e4', None, .8), .02)
    slab(heartp(.0125 * s, .99 * s), -.63 * s, -.59 * s, mat('#cf4a55', None, .6), .01); rs([(.7 * s, 1.84 * s), (.68 * s, 1.98 * s), (.55 * s, 2.16 * s), (.32 * s, 2.28 * s), (.04, 2.33 * s)], ['#fff1da', '#fff1da', '#5f9fa8'], .06 * s); yarnball((0, 0, 2.45 * s), .17 * s, '#eec05c', tail=False, turns=4, groups=5)
# ---- トロフィー ----
def ltr1():
    base(3, .85, .34); [tube([(s * .3, -.05, .34), (s * .3, -.05, .62)], .05, G3()) for s in (-1, 1)]; group(lambda: (env(1.25, seal=None), slab(heartp(.0145, -.06), -.17, -.08, yarn('#cf4a55'), .04)), (0, 0, 1.18), 1, (-.12, .1, 0)); spark([(-.95, 1.9, .05), (.98, 1.72, .06), (.75, 2.05, .035)])
def ltr7():
    cloudbase(1.0); tube([(0, 0, .3), (0, .05, 1.0)], .045, G3()); bird((-.05, 0, 1.45), 1.05); group(lambda: env(.72), (.86, -.2, 1.42), 1, (0, .22, 0)); tube([(.72, -.12, 1.84), (.84, -.2, 1.74)], .02, yarn('#fff1da'))
def ltr20():
    base(3, .95, .3); C = ['#fff6e4', '#dcebf2', '#fde3dc', '#fff0c9', '#e6eed6', '#fff6e4']
    for i, c in enumerate(C): group(lambda: (box(mat(c, None, .9, 6, .06), (0, 0, 0), (1.72 - .03 * (i % 2), 1.1, .15), bevel=.03), slab([(-.86, -.02), (.86, -.02), (.86, .0), (-.86, .0)], -.565, -.55, mat('#d9bd8f'), .004)), (.03 * (-1) ** i, 0, .4 + i * .17), 1, (0, 0, .06 * (-1) ** i))
    y = yarn('#cf5a6e'); t = 1.36; [tube([(x, -.62, .3), (x, -.62, t), (x, .62, t), (x, .62, .3)], .055, y) for x in (-.06, .06)]; [tube([(-.89, d, .3), (-.89, d, t), (.89, d, t), (.89, d, .3)], .055, y) for d in (-.06, .06)]
    for s in (-1, 1): tube([(s * (.02 + .42 * math.sin(a) * abs(math.sin(a / 2 + .2))), -.14 - .05 * a, t + .1 + .3 * abs(math.sin(a)) * (1.1 - a / 8)) for a in np.linspace(0, 3.1, 22)], .06, y); tube([(0, -.1, t + .08), (s * .3, -.4, t + .06), (s * .42, -.66, t - .25)], .055, y)
    ball(y, (0, -.1, t + .1), .11); needle2((-.62, -.25, t + .02), (.5, .35, t + .55), '#eec05c', r=.04)
def ltr50():
    turf(1.1, .26); group(lambda: postbox(1), (-.05, 0, .32), .95); group(lambda: env(.52), (.0, -.72, 1.86), 1, (.25, -.12, 0)); mushroom((.78, -.35, .3), .32, seed=3); [_bloom((x, -.62, .5), c, .12) for x, c in ((-.72, '#f2a6b0'), (-.5, '#fff3df'))]
def ltr100():
    base(3, 1.05, .28); L = mat('#a8683c', '#c98b58', .6, 3, .2); D = mat('#7d4a2a', '#96603a', .6, 3, .2); slab([(-.92, .32), (.92, .32), (1.0, .55), (.95, 1.5), (-.95, 1.5), (-1.0, .55)], -.32, .32, L, .09)
    for x, z, a, c in ((-.5, 1.62, -.16, '#fff6e4'), (.02, 1.72, .06, '#dcebf2'), (.5, 1.6, .2, '#fde3dc')): group(lambda: env(.62, c), (x, {-.5: .1, .02: .22, .5: -.03}[x], z), 1, (0, a, 0))
    slab([(-.96, 1.42), (-.9, .82), (-.35, .68), (.35, .68), (.9, .82), (.96, 1.42)], -.42, -.32, D, .04); [box(mat('#c98b58', None, .6), (s * .5, -.44, .82), (.15, .05, .5), bevel=.02) for s in (-1, 1)]; [box(G3(), (s * .5, -.48, .7), (.22, .05, .18), bevel=.03) for s in (-1, 1)]
    env2 = heartp(.012, 1.07); slab(env2, -.47, -.42, G3(), .02); tube([(math.cos(a) * 1.02, .2, 1.4 + 1.15 * math.sin(a)) for a in np.linspace(0, math.pi, 40)], .07, D); yarnball((1.02, -.45, .5), .22, '#5f9fa8', tail=False)
def ltr200():
    turf(1.45, .22); r = mat(*RED, .35, 3); k = mat('#4a3a3a', None, .5); g = G3(); R = .52; z = .32 + R; A, B = (-.85, 0, z), (.88, 0, z)
    for x, _, q in (A, B): ring((x, 0, q), R, .06, k); ring((x, 0, q), R * .88, .03, g); [tube([(x, 0, q), (x + R * .86 * math.cos(a), 0, q + R * .86 * math.sin(a))], .013, g) for a in np.linspace(0, 6.2832, 12, endpoint=False)]; ball(g, (x, 0, q), .07)
    S = (-.36, 0, 1.52); H = (.62, 0, 1.6); P = (-.08, 0, z - .06); [tube(q, .05, r) for q in ([A, P, S, A], [P, (.6, 0, 1.42), (-.34, 0, 1.42)], [B, H])]; ring(P, .16, .03, g); ball(mat('#7d4a2a', None, .7), (-.4, 0, 1.6), (.26, .16, .08)); tube([H, (.6, -.0, 1.82), (.48, -.32, 1.86), (.3, -.36, 1.82)], .04, g); tube([(.6, 0, 1.82), (.48, .32, 1.86), (.3, .36, 1.82)], .04, g)
    w = mat('#c99a62', '#e6c089', .8, 5, .3); lathe([(0, 0), (.3, 0), (.38, .42), (.41, .44), (.34, .42), (0, .1)], w, (1.02, -.02, 1.42), n=24); [ring((1.02, -.02, 1.45 + i * .09), .31 + .02 * i, .035, w, 'z') for i in range(5)]; [group(lambda: env(.42, c), (1.02 + d, -.1 - d * .4, 1.98), 1, (0, a, 0)) for d, a, c in ((-.17, -.3, '#fff6e4'), (.17, .25, '#fde3dc'))]
    parcel((-.98, 0, 1.44), .56, .5, .42, rib='#5f9fa8'); tube([(-.7, 0, 1.42), (-1.26, 0, 1.42)], .035, g); [tube([(-1.1, s * .1, 1.42), (-.86, s * .1, z)], .025, g) for s in (-1, 1)]; bird((-.98, 0, 2.06), .4)
# ---- 飾る部屋「森のゆうびん局」 ----
def h_yubin():
    reset(9, '#ffeed6', .8); sun((.4, .6, -.9), 2.3, '#ffe6bd', 5); lamp((0, -9, 9), 430, '#fff0d8', 3); rnd = random.Random(7)
    pl = mat('#a9c4a4', '#bcd3b5', .95, 3, .15); w = wood('#a8744a', '#cf9d6e'); wd = wood('#7d5235', '#a37450'); wv = wood('#c08a5a', '#dfb283', 'z'); cr = mat('#f6ead2', '#fff6e4', .9, 4, .1); br = mat('#d9ab4a', '#f2cf78', .3, 3, metal=.7)
    # うしろの壁: 上はしっくい、まん中に、まるい窓。下は板
    R, wz = 1.55, 10.15; n = 72; V = []; F = []
    for y in (.0, .3):
        for i in range(n): a = i / n * 6.2832; V.append((R * math.cos(a), y, wz + R * math.sin(a)))
        for i in range(n): a = i / n * 6.2832; q = 8 / max(abs(math.cos(a)), abs(math.sin(a))); V.append((q * math.cos(a), y, wz + q * math.sin(a)))
    F = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [((i + 1) % n, i, 2 * n + i, 2 * n + (i + 1) % n) for i in range(n)]; obj(mesh(V, F, pl)); ring((0, -.08, wz), R, .17, wd); tube([(0, -.02, wz - R), (0, -.02, wz + R)], .06, wd); tube([(-R, -.02, wz), (R, -.02, wz)], .06, wd); box(w, (0, -.3, wz - R - .16), (3.2, .7, .16))
    sky('#cfeaf6', '#7fbfe6', 30, (4, 22), 1.05); [ball(mat('#ffffff', None, 1, emit=.5), (x + d, 26, z + e), r) for x, z in ((-2.2, 16.2), (2.0, 14.6)) for d, e, r in ((-.8, 0, .55), (0, .25, .8), (.8, 0, .55))]
    for y, z, c, d in ((22, 9.8, '#8fbf8a', '#aed39c'), (14, 8.6, '#74a86a', '#97c481')): obj(mesh([(x, y, z + .9 * math.sin(x * .5 + y)) for x in np.linspace(-14, 14, 60)] + [(x, y, 0) for x in np.linspace(-14, 14, 60)], [(k, k + 1, k + 61, k + 60) for k in range(59)], mat(c, d, 1, .6)))
    bird((.7, 1.6, wz + .35), .42, f=-1); group(lambda: env(.3), (.36, 1.4, wz + .28), 1)
    box(wd, (0, .16, 1.9), (12, .2, 4.0)); [box(pl, (s * 5.3, -.06, 6.5), (.2, .2, 13)) for s in (-1, 1)]
    for i in range(14): x = -5.6 + i * .86; box(wv, (x, -.08, 1.9), (.82, .16, 3.8), bevel=.03)
    box(w, (0, -.16, 3.86), (12, .4, .2)); box(wd, (0, -.16, .2), (12, .3, .4))
    # 左右の壁と、はり、床
    for s in (-1, 1): box(pl, (s * 5.45, -5, 6), (.3, 11, 13)); [box(wood('#c08a5a', '#dfb283', 'z'), (s * 5.27, -.6 - i * .86, 1.9), (.16, .82, 3.8), bevel=.03) for i in range(12)]; box(wood('#a8744a', '#cf9d6e', 'y'), (s * 5.2, -5, 3.86), (.36, 10.4, .2))
    [box(wd, (0, y, 12.7), (11.5, .5, .5), bevel=.08) for y in (-.6, -4.4)]; ws = [wood(a, b, 'y') for a, b in (('#b98458', '#dcae7e'), ('#ad784c', '#cf9f6e'), ('#c39063', '#e4ba8a'))]; [box(ws[k * 2 % 3], (k * .86, -6, -.1), (.84, 14, .2), bevel=.03) for k in range(-7, 8)]
    # 手紙の仕分けだな
    x0, z0, cw, ch = -1.72, 4.35, .86, .82; box(wd, (0, -.05, 5.98), (3.7, .2, 3.6)); [box(w, (x0 + i * cw, -.45, 5.98), (.1, .85, 3.5), bevel=.02) for i in range(5)]; [box(w, (0, -.45, z0 + j * ch), (3.6, .85, .1), bevel=.02) for j in range(5)]; box(wd, (0, -.5, 7.85), (4.0, 1.1, .2), bevel=.05); LC = ['#fff6e4', '#dcebf2', '#fde3dc', '#fff0c9', '#e6eed6', '#e8def2']
    for i in range(4):
        for j in range(4):
            x = x0 + (i + .5) * cw; z = z0 + j * ch + .05
            if (i, j) in ((1, 1), (3, 2)): yarnball((x, -.55, z + .27), .26, ('#cf5a6e', '#5f9fa8')[i > 1], tail=False, turns=4, groups=5); continue
            [box(mat(LC[(i * 3 + j * 5 + k) % 6], None, .9), (x - .27 + k * .1, -.45 - rnd.random() * .12, z + .22 + rnd.random() * .1), (.045, .6, .45 + rnd.random() * .14), (0, rnd.uniform(-.06, .12), 0), .008) for k in range(rnd.randint(3, 6))]; box(cr, (x, -.89, z + .02), (.34, .03, .12), bevel=.01)
    relief('budou_happy', .8, (-1.1, -.55, 7.95), .3); [lathe([(0, 0), (.2, 0), (.24, .3), (.2, .33), (0, .3)], mat(c, None, .5), (x, -.55, 7.95), 1, n=24) for x, c in ((1.2, '#5f9fa8'),)]; [ball(mat('#6fa35c', '#9cc87a', .8), (1.2 + .22 * math.cos(a), -.6 + .1 * math.sin(a), 8.42 + .1 * math.sin(a * 2)), .17) for a in np.linspace(0, 5.5, 7)]
    # 左右のたな。糸でつったかざり板
    for s in (-1, 1):
        x = s * 3.35; box(w, (x, -.85, 6.15), (2.35, 1.35, .16), bevel=.05); [tube([(x + k * .85, -.2, 5.35), (x + k * .85, -.95, 6.05)], .07, br) for k in (-1, 1)]; spot(x, -1.0, 6.24)
    stamp((-3.35, -.12, 9.75), 'meri_happy', '#f2c9a0', 1.05, -.07); stamp((3.35, -.12, 9.75), 'pocha_happy', '#a8d0dc', 1.05, .07)
    # カウンター
    box(wv, (0, -1.7, 1.25), (5.6, 1.5, 2.5), bevel=.06); [box(cr, (x, -2.47, 1.3), (1.55, .06, 1.6), bevel=.04) for x in (-1.82, 0, 1.82)]; group(lambda: env(.75, back='#eed8b0'), (0, -2.56, 1.3)); [slab([(p[0] + x, p[1] + .1) for p in heartp(.021, 1.15)], -2.56, -2.49, mat('#cf5a6e', None, .8), .03) for x in (-1.82, 1.82)]; box(w, (0, -1.75, 2.58), (6.1, 1.95, .18), bevel=.06); [spot(x, -1.95, 2.69) for x in (-1.95, 0, 1.95)]
    # 小づつみの台と、糸でまいた大きなスタンプ
    parcel((-3.35, -4.9, 0), 2.1, 1.8, 1.05, '#c79a66', '#cf5a6e', .1); parcel((-3.3, -4.9, 1.07), 1.75, 1.5, .75, '#e0bf8c', '#5f9fa8', -.08); spot(-3.3, -5.0, 1.88)
    lathe([(0, 0), (1.12, 0), (1.12, .42), (1.0, .5), (0, .5)], mat('#8c4a50', '#a8606a', .7, 3), (3.3, -4.9, 0), n=60); lathe([(1.05, .48), (1.1, .56), (1.1, .74), (.8, .9), (.62, 1.05), (.78, 1.35), (1.0, 1.6), (1.02, 1.8), (0, 1.84)], wood('#b98350', '#e0b482'), (3.3, -4.9, 0), n=60); [ring((3.3, -4.9, 1.0 + .08 * k), .68 + .02 * abs(k - 1), .06, yarn('#eec05c'), 'z') for k in range(3)]; spot(3.3, -5.0, 1.86)
    # かべぎわのポストと、かばん、まわりの小物
    group(lambda: postbox(1), (4.45, -2.5, 0), 1.2, (0, 0, -.35)); parcel((-4.35, -2.2, 0), 1.3, 1.2, 1.0, '#d9b07a', '#8fb573', .3); parcel((-4.3, -2.2, 1.02), .9, .8, .6, '#b98a5a', '#eec05c', -.2); bird((-4.3, -2.3, 1.98), .55)
    group(ltr100, (3.55, -8.2, -.28), .62, (0, 0, -.35)); [group(lambda: env(.55, LC[k]), (x, y, .04), 1, (-1.5, 0, a)) for k, (x, y, a) in enumerate(((-3.3, -7.6, .4), (-2.75, -8.3, -.5), (-3.75, -8.35, .1), (2.35, -7.6, .7)))]; yarnball((-4.2, -7.2, .36), .36, '#5f9fa8', tail=False)
    rug0((0, -6.6, .03), 2.35, ['#c8414f', '#fff1da', '#5f9fa8', '#fff1da', '#eec05c'])
    # 天じょうの糸に、せんたくばさみで手紙
    for y, z, k in ((-1.6, 11.7, 0), (-4.6, 11.9, 3)):
        Q = [Vector((x, y, z - .75 * (1 - (x / 5.2) ** 2))) for x in np.linspace(-5.2, 5.2, 60)]; tube(Q, .03, yarn('#fff1da'))
        for i in range(6):
            p = Q[5 + i * 10]
            if y < -2 and i in (2, 3): continue
            group(lambda: env(.52, LC[(i + k) % 6], ('#cf4a55', '#5f9fa8', '#d9a53c')[i % 3]), (p.x, p.y - .05, p.z - .3), 1, (0, .1 * (-1) ** i, 0)); box(w, (p.x, p.y - .07, p.z), (.07, .1, .2), bevel=.015)
    lamp_on((-4.3, -3.6, 9.1), 1.1, 90, 2.6); lamp_on((4.3, -3.6, 9.1), 1.1, 90, 2.6)
    hall.view(); hall.out('yubin')
trophy5.Q.clear(); trophy5.Q.update({'ltr1': (ltr1, 2.6, 2.5), 'ltr7': (ltr7, 3.0, 2.8), 'ltr20': (ltr20, 2.5, 2.3), 'ltr50': (ltr50, 2.5, 3.0), 'ltr100': (ltr100, 2.6, 2.9), 'ltr200': (ltr200, 3.3, 2.7)})
if __name__ == '__main__':
    if 'hall' in sys.argv: h_yubin()
    else: trophy5.main(__file__)
