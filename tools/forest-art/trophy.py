# 1つずつ形のちがうトロフィー（tp-名前-1）。 python3 trophy.py all  か  python3 trophy.py boat …
# 書き出しは post.py room。もとの6種と、お話のトロフィーは room.py にある
import sys
import room
from room import *
from room import _bloom, _glass
for w in ('meri', 'pocha', 'budou'): knit_face[w + '_happy'] = knit_face[w]; knit_keep[w + '_happy'] = knit_keep[w]
G3 = lambda: gold(3)
def rs(prof, cols, r=.07, p=(0, 0, 0), every=1, fill=True):
    """(半径, 高さ) の線を、編み目のわで同じ間かくにうめる。every=何だんごとに色をかえるか"""
    P = np.array(prof, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; n = max(2, int(d[-1] / (r * 1.55))); t = np.linspace(0, d[-1], n)
    ringstack([(max(.03, a), b) for a, b in zip(np.interp(t, d, P[:, 0]), np.interp(t, d, P[:, 1]))], 0, r, [cols[i // every % len(cols)] for i in range(n)], p)
    if fill: lathe([(max(0, a - r * .3), b) for a, b in P], yarn(cols[0]), p)
def ell(R, H, z=0, n=14, a=-1.5, b=1.5): return [(R * math.cos(t), z + H * math.sin(t)) for t in np.linspace(a, b, n)]
def disc(x, z, R, y0, y1, m, b=.03, n=40): return slab([(x + R * math.cos(a), z + R * math.sin(a)) for a in np.linspace(0, 6.2832, n, endpoint=False)], y0, y1, m, b)
def ring(c, R, r, m, ax='y', tilt=0):
    q = Euler((tilt, 0, 0)).to_matrix(); f = {'y': lambda a: (math.cos(a), 0, math.sin(a)), 'z': lambda a: (math.cos(a), math.sin(a), 0), 'x': lambda a: (0, math.cos(a), math.sin(a))}[ax]
    return tube([Vector(c) + q @ Vector([R * v for v in f(a)]) for a in np.linspace(0, 6.2832, 60, endpoint=False)], r, m, True)
def starp(x, z, R, m, y=-.1, k=5): return slab([(x + q * math.cos(a), z + q * math.sin(a)) for a, q in ((math.pi / 2 + i * math.pi / k, R if i % 2 == 0 else R * .5) for i in range(2 * k))], y - .08, y + .08, m, .05)
def pillar(h=.75, w=.62):
    m = mat('#efe7dc', '#fffaf2', .5, 2, .08); lathe([(0, 0), (w, 0), (w, .1), (w * .85, .14), (w * .72, .2), (w * .72, h - .18), (w * .88, h - .1), (w, h - .06), (w, h), (0, h)], m)
    for a in np.linspace(0, 6.2832, 16, endpoint=False): tube([(w * .74 * math.cos(a), w * .74 * math.sin(a), z) for z in (.2, h - .18)], .035, m)
    ring((0, 0, h - .03), w, .03, G3(), 'z')
def cloudbase(w=1):
    m = mat('#ffffff', '#eaf2fa', .95, 3, .3, emit=.1); [ball(m, (x * w, y, z), r) for x, y, z, r in ((-.7, 0, .28, .3), (-.3, -.25, .27, .33), (.2, -.28, .28, .34), (.68, 0, .28, .31), (0, .1, .36, .42), (-.45, .2, .4, .32), (.45, .2, .4, .34))]
def heartp(k, z): return [(k * 16 * math.sin(a) ** 3, z + k * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))) for a in np.linspace(0, 6.2832, 70, endpoint=False)][::-1]
def spark(L): [ball(mat('#fff3b8', None, .4, emit=.8), (x, -.3, z), r) for x, z, r in L]
# ---- 段の旅（編んだ段の合計） ----
def sprout():
    rs([(.38, .05), (.55, .7)], ['#d98a5a', '#d98a5a', '#fff1da'], .07); lathe([(0, .66), (.5, .66), (0, .74)], mat('#6b4a33', '#84603f', .95, 6, .5)); g = yarn('#7fb35a'); tube([(0, 0, .7), (.05, 0, 1.1), (0, 0, 1.55)], .07, g)
    for s in (-1, 1): knitted(lambda u, v, s=s: (s * (.05 + v * .72), -.05 - .08 * math.sin(3.14 * v), 1.5 + .42 * v + (u - .5) * .55 * math.sin(math.pi * min(1, v * .85 + .12))), 5, 7, [yarn('#8fc068')], r=.055)
    ball(yarn('#e58f94'), (0, -.05, 1.62), .13)
def muffler():
    base(3, .95, .36); w = wood('#b98350', '#dcae78'); [tube([(x, .05, .36), (x, .05, 2.0)], .06, G3()) for x in (-.72, .72)]; needle2((-1.02, 0, 2.05), (1.05, 0, 2.05), '#4f9a98', r=.075)
    M = [yarn('#cf5a6e'), yarn('#fff1da'), yarn('#eec05c')]; knitted(lambda u, v: ((u - .5) * 1.05, -.12 - .1 * math.sin(v * 5), 1.98 - v * 1.45), 9, 14, M, lambda i, j: (0, 0, 0, 1, 2, 1)[j % 6], .068); [tube([(-.48 + i * .137, -.1, .56), (-.47 + i * .137, -.22, .3)], .035, M[i % 3]) for i in range(8)]
def boat():
    for j, (y, c) in enumerate(((-.5, '#7fbcd6'), (-.15, '#5f9fc4'), (.25, '#4d87a3'))): tube([(x, y, .16 + .1 * math.sin(x * 7 + j * 2) + j * .05) for x in np.linspace(-1.15, 1.15, 60)], .17, yarn(c))
    w = wood('#9a6b45', '#c39365'); knit(lambda u, v: (((.6 + .42 * v) * math.cos(-u * 6.2832), (.28 + .18 * v) * math.sin(-u * 6.2832), .3 + .45 * v + .18 * v * math.cos(u * 6.2832) ** 4), Vector((math.cos(-u * 6.2832), math.sin(-u * 6.2832), 0))), 24, 5, .062, [yarn(c) for c in ('#cf5a6e', '#cf5a6e', '#fff1da', '#cf5a6e', '#cf5a6e')]); lathe([(0, 0), (.6, 0), (.92, .4), (0, .42)], w, (0, 0, .3), (1, .46, 1))
    tube([(0, 0, .6), (0, 0, 2.45)], .05, w); M = [yarn('#fff6e4'), yarn('#e2a43c')]; knitted(lambda u, v: (.08 + u * .85 * (1 - v), -.05 - .15 * math.sin(3.14 * u) * (1 - v), .95 + v * 1.4), 8, 13, M, lambda i, j: 1 if j in (3, 4) else 0, .055); knitted(lambda u, v: (-.08 - u * .55 * (1 - v), -.05, .95 + v * 1.1), 6, 10, M, r=.05); slab([(0, 2.42), (.34, 2.52), (0, 2.64)], -.03, .03, yarn('#cf5a6e'), .01)
def mill():
    turf(.95, .3); rs([(.55, .4), (.42, 1.4), (.36, 1.75)], ['#fff1da', '#fff1da', '#fff1da', '#e58f94'], .065); rs([(.46, 1.72), (.3, 2.0), (.04, 2.25)], ['#cf5a6e'], .065); slab([(-.14, .42), (.14, .42), (.14, .75), (0, .88), (-.14, .75)], -.68, -.5, wood('#6b4730', '#9b6d45', 'z'), .03); w = wood('#8a5d3c', '#b98458')
    for k in range(4):
        a = .5 + k * 1.5708; d = Vector((math.cos(a), 0, math.sin(a))); n = Vector((-math.sin(a), 0, math.cos(a))); c = Vector((0, -.56, 1.68)); tube([c, c + d * 1.12], .035, w); knitted(lambda u, v, d=d, n=n: tuple(c + d * (.25 + v * .85) + n * (.05 + u * .3)), 3, 8, [yarn(('#eec05c', '#8fb573', '#8b8fc7', '#5f9fa8')[k])], r=.05)
    ball(G3(), (0, -.62, 1.68), .11)
def balloon():
    cloudbase(.95); C = ['#cf5a6e', '#fff1da', '#eec05c', '#fff1da', '#4f9a98', '#fff1da']; P = lambda v: (.93 * math.sin(math.pi * (.06 + .84 * v)) ** .75, 1.55 + 1.75 * v - .18 * math.sin(6.28 * v) * .3)
    M = [yarn(c) for c in C]; knitted(lambda u, v: (P(v)[0] * math.sin((u - .5) * 3.3), -P(v)[0] * math.cos((u - .5) * 3.3), P(v)[1]), 24, 15, M, lambda i, j: i // 4 % 6, .085); lathe([(P(v)[0] * .95, P(v)[1]) for v in np.linspace(0, 1, 16)], yarn('#d9a08f')); lathe([(0, 0), (.36, -.1), (.42, -.2)], yarn('#cf5a6e'), (0, 0, 3.32)); ball(G3(), (0, 0, 3.36), .09)
    [tube([(s * .33, y, 1.62), (s * .24, y * .7, 1.12)], .02, wood('#8a5d3c', '#b98458')) for s in (-1, 1) for y in (-.25, .25)]; rs([(.24, .72), (.3, 1.1)], ['#b98350', '#d6a971'], .06); relief('pocha_happy', .55, (0, -.12, .98), .12)
def lighthouse():
    st = mat('#9aa39a', '#c3cbbd', .95, 3, .6); [ball(st, (x, y, z), r) for x, y, z, r in ((-.55, 0, .2, .38), (.5, .1, .2, .42), (0, -.3, .16, .42), (.1, .3, .3, .5))]; tube([(x, -.62 - .1 * math.cos(x), .1 + .05 * math.sin(x * 9)) for x in np.linspace(-1.05, 1.05, 40)], .12, yarn('#7fbcd6'))
    rs([(.52, .35), (.34, 1.95)], ['#fff6e4'] * 4 + ['#cf5a6e'] * 4, .062); lathe([(0, 1.95), (.5, 1.95), (.5, 2.03), (0, 2.03)], G3()); lathe([(0, 2.03), (.24, 2.03), (.24, 2.42), (0, 2.42)], mat('#ffe49a', None, .5, emit=1.8)); [tube([(.27 * math.cos(a), .27 * math.sin(a), 2.03), (.27 * math.cos(a), .27 * math.sin(a), 2.42)], .025, G3()) for a in np.linspace(0, 6.28, 8, endpoint=False)]; rs([(.4, 2.42), (.05, 2.75)], ['#4f8a80'], .06); ball(G3(), (0, 0, 2.82), .08); lamp((0, -.9, 2.25), 5)
    slab([(-.12, .5), (.12, .5), (.12, .8), (0, .92), (-.12, .8)], -.6, -.4, wood('#6b4730', '#9b6d45', 'z'), .02)
def rocket():
    cloudbase(.85); rs([(.3, .62), (.5, 1.1), (.5, 1.75), (.36, 2.2), (.05, 2.75)], ['#fff6e4'] * 9 + ['#cf5a6e'] * 20, .07); disc(0, 1.55, .24, -.62, -.4, G3()); disc(0, 1.55, .17, -.64, -.5, mat('#8fd0e0', '#c9eef4', .15, 2, emit=.2)); f = yarn('#cf5a6e')
    for s in (-1, 1): slab([(s * .42, 1.2), (s * .92, .72), (s * .86, .5), (s * .32, .75)][::s], -.07, .07, f, .05)
    slab([(-.07, 1.05), (.07, 1.05), (.07, .5), (-.07, .5)], -.62, -.4, f, .04); [tube([(x, 0, .65), (x * 1.6, -.1, .2)], .11, mat(c, None, .8, emit=.6), radii=[1, .3]) for x, c in ((-.16, '#f7a94c'), (.16, '#f7a94c'), (0, '#ffe08a'))]; spark(((-.85, 1.9, .06), (.8, 2.3, .05), (.95, 1.6, .045)))
def moon():
    base(3, .9, .36); tube([(0, .1, .36), (0, .1, .75)], .07, G3()); A = np.linspace(.85, 2 * math.pi - .85, 50); tube([(.12 + .8 * math.cos(a), 0, 1.72 + .8 * math.sin(a)) for a in A], .4, mat('#f6cf62', '#ffe9a0', .6, 3, .15, emit=.12), radii=[.06 + .94 * math.sin(math.pi * i / 49) ** .8 for i in range(50)], res=8); tube([(.35, -.05, 2.35), (.35, -.05, 1.9)], .02, G3()); yarnball((.35, -.05, 1.62), .29, '#8b8fc7', tail=False); needle2((.05, -.3, 1.95), (.68, -.3, 1.3), '#cf5a6e', r=.04); starp(-.85, 2.6, .17, G3()); starp(.85, 2.5, .13, G3()); ball(mat('#5a3a1c'), (-.68, -.4, 1.84), .05); tube([(-.62, -.41, 1.62), (-.54, -.42, 1.56), (-.46, -.39, 1.6)], .025, mat('#5a3a1c')); ball(mat('#f0a49a', None, .9), (-.78, -.36, 1.66), (.08, .04, .05))
def planet():
    pillar(.6, .6); g = G3(); tube([(0, 0, .6), (0, 0, .95)], .06, g); rs(ell(.72, .72, 1.68), ['#8b8fc7', '#8b8fc7', '#b9a3dd', '#e9a2b8', '#fff1da', '#b9a3dd'], .07, every=2); 
    for R, c in ((1.0, '#eec05c'), (1.14, '#fff1da'), (1.26, '#eec05c')): tube([Vector((R * math.cos(a), R * math.sin(a) * .95, 1.68 + R * .33 * math.cos(a) + R * .12 * math.sin(a))) for a in np.linspace(0, 6.2832, 90, endpoint=False)], .055, yarn(c), True)
    yarnball((-.85, -.3, 2.5), .17, '#e58f94', tail=False, turns=4, groups=4); spark(((.75, 2.6, .06), (-.35, 2.75, .045), (1.1, .95, .05)))
# ---- 時間の道具（編んだ時間の合計） ----
def hourglass():
    w = wood('#8a5d3c', '#c0905f'); [lathe([(0, 0), (.68, 0), (.72, .08), (.66, .18), (0, .18)], w, (0, 0, z)) for z in (0, 2.02)]; [tube([(.58 * math.cos(a), .58 * math.sin(a), .15), (.58 * math.cos(a), .58 * math.sin(a), 2.05)], .05, G3()) for a in (.5, 2.6, 3.9, 5.5)]
    lathe([(.0, .2), (.44, .2), (.46, .5), (.3, .85), (.05, 1.08), (.05, 1.12), (.3, 1.35), (.46, 1.7), (.44, 2.0), (0, 2.0)], _glass()); s = yarn('#e58f94'); rs([(.36, .24), (.34, .45), (.05, .72)], ['#e58f94'], .05); rs([(.05, 1.18), (.27, 1.42), (.33, 1.6), (.05, 1.62)], ['#e58f94'], .05); tube([(0, 0, .7), (0, 0, 1.2)], .02, s)
def teapot():
    tube([(1.0 * math.cos(a), 1.0 * math.sin(a) * .8, .08) for a in np.linspace(0, 6.2832, 60, endpoint=False)], .08, yarn('#fff1da'), True); lathe([(0, 0), (.98, 0), (.9, .1), (0, .1)], yarn('#e9a2a8'), s=(1, .8, 1)); p = mat('#fffaf0', None, .25)
    rs([(.42, .16), (.72, .5), (.74, .85), (.5, 1.22)], ['#7fb0a8', '#7fb0a8', '#fff1da'], .07); lathe([(0, 1.2), (.48, 1.2), (.4, 1.36), (.12, 1.44), (0, 1.46)], p); yarnball((0, 0, 1.56), .15, '#cf5a6e', tail=False, turns=4, groups=4); tube([(.6, 0, .6), (.95, 0, .8), (1.08, 0, 1.25)], .13, p, radii=[1.2, .8, .6]); tube([(-.65 - .34 * math.sin(a), 0, .78 + .34 * math.cos(a)) for a in np.linspace(0, 3.14, 14)], .08, p)
    [tube([(1.12 + .07 * math.sin(t * 5 + k), -.05, 1.45 + t * .7) for t in np.linspace(0, 1, 16)], .05, mat('#ffffff', None, 1, emit=.4), radii=list(np.linspace(1, .2, 16))) for k in (0,)]; _bloom((0, -.8, .72), '#f2a6b0', .24)
def cuckoo():
    w = wood('#8a5d3c', '#b98458'); r = wood('#5f4029', '#7d5839'); slab([(-.68, 1.0), (.68, 1.0), (.68, 2.05), (0, 2.62), (-.68, 2.05)], -.3, .3, w, .05); [box(r, (s * .46, -.05, 2.42), (1.25, .95, .13), (0, s * .69, 0), .04) for s in (-1, 1)]
    disc(0, 1.52, .4, -.38, -.28, mat('#fbf0d9', '#f3e2bf', .8, 1.5)); ring((0, -.38, 1.52), .41, .045, G3()); [ball(mat('#8a5d3c'), (.3 * math.cos(k * 1.5708), -.4, 1.52 + .3 * math.sin(k * 1.5708)), .035) for k in range(4)]; tube([(0, -.42, 1.52), (0, -.42, 1.78)], .025, mat('#5a3a26')); tube([(0, -.42, 1.52), (.16, -.42, 1.43)], .03, mat('#5a3a26'))
    disc(0, 2.2, .17, -.36, -.28, mat('#4a2f1e')); ball(yarn('#7fbcd6'), (0, -.48, 2.2), (.14, .16, .14)); lathe([(0, 0), (.045, 0), (0, .12)], mat('#eba24a'), (0, -.62, 2.2), r=(math.pi / 2, 0, 0)); [ball(mat('#2c1c14', None, .2), (x, -.6, 2.25), .025) for x in (-.06, .06)]
    for x, z in ((-.35, .55), (.35, .35)): tube([(x, -.05, 1.0), (x, -.05, z)], .02, G3()); rs(ell(.12, .2, z - .1, 8), ['#7a5236', '#96683f'], .045, (x, -.05, 0))
    tube([(0, -.1, 1.0), (0, -.1, .5)], .025, G3()); yarnball((0, -.1, .38), .19, '#cf5a6e', tail=False, turns=4, groups=5); [leaf((s * .3, 2.5), (1.1 if s < 0 else 2.0), .4, mat('#5f9a4a', '#8dbb5e'), -.5) for s in (-1, 1)]
def musicbox():
    b = mat('#b9a3dd', '#cdbcea', .5, 2); lathe([(0, 0), (.95, 0), (1.0, .08), (.95, .62), (1.0, .7), (0, .7)], b, n=60); [ring((0, 0, z), .97, .04, G3(), 'z') for z in (.12, .62)]; [_bloom((math.sin(a) * .98, -math.cos(a) * .98, .37), ['#fff3df', '#f2a6b0'][i % 2], .17) for i, a in enumerate(np.linspace(-1.2, 1.2, 5))]
    lathe([(0, .7), (.8, .7), (.8, .74), (0, .74)], mat('#dff1fa', None, .08)); tube([(1.0, 0, .35), (1.22, 0, .35), (1.22, 0, .55)], .04, G3()); ball(yarn('#cf5a6e'), (1.22, 0, .58), .07)
    relief('meri_happy', 1.0, (-.3, -.1, .76), .25); relief('pocha_happy', .95, (.38, -.14, .76), .22); [tube([(.8 * math.cos(a), .45, .74 + 1.35 * math.sin(a)) for a in np.linspace(0, math.pi, 40)], .05, G3())]; [ball(yarn(['#e58f94', '#fff1da', '#eec05c'][i % 3]), (.8 * math.cos(a), .4, .74 + 1.35 * math.sin(a)), .09) for i, a in enumerate(np.linspace(.3, 2.84, 9))]
def armillary():
    pillar(.62, .55); g = G3(); tube([(0, 0, .6), (0, 0, .82)], .08, g); c = (0, 0, 1.72); [ring(c, .9, .05, g, a, t) for a, t in (('y', 0), ('z', .45), ('x', .3))]; ring(c, .78, .035, gold(2), 'z', -.5); yarnball(c, .36, '#4f9a98', tail=False); needle2((-.95, -.1, 2.35), (.95, .1, 1.1), '#cf5a6e', r=.045); ball(yarn('#eec05c'), (.88, -.15, 1.98), .1); ball(yarn('#e58f94'), (-.62, -.45, 1.45), .08); starp(0, 2.78, .15, g, 0)
# ---- 完成のおいわい（作品） ----
def cake():
    lathe([(0, 0), (.3, 0), (.12, .12), (.12, .28), (1.0, .36), (1.02, .42), (0, .42)], mat('#fffaf0', None, .25), n=60)
    for R, z, h, c in ((.8, .42, .5, ['#f7d9b0', '#f7d9b0', '#e58f94', '#f7d9b0']), (.52, .98, .42, ['#fff1da', '#fff1da', '#cf5a6e'])): rs([(R, z + .05), (R, z + h)], c, .065); rs([(R, z + h), (.03, z + h + .03)], ['#fff8ea'], .065); [ball(yarn('#fff8ea'), (R * .93 * math.cos(a), R * .93 * math.sin(a), z + h + .04), .1) for a in np.linspace(0, 6.28, int(R * 20), endpoint=False)]
    [ball(yarn('#d2404a'), (.62 * math.cos(a), .62 * math.sin(a), 1.08), .11) for a in (-2.6, -1.9, -1.2, -.5)]; tube([(0, 0, 1.4), (0, 0, 1.8)], .06, yarn('#8fc3cf')); tube([(0, 0, 1.8), (.02, 0, 1.98)], .06, mat('#ffcf5e', None, .5, emit=1.6), radii=[1, .2])
def chest():
    w = wood('#8a5d3c', '#b98458'); g = G3(); box(w, (0, 0, .42), (1.9, 1.1, .84), bevel=.06); [box(g, (x, -.02, .42), (.14, 1.14, .88), bevel=.03) for x in (-.72, .72)]; box(g, (0, -.57, .74), (.34, .08, .34), bevel=.04); ball(mat('#5a3a1c'), (0, -.62, .74), .05)
    [box(w, (0, .5 + .06 * math.cos(a), 1.0 + (i * .17)), (1.9, .12, .2), (-.35 + i * .12, 0, 0), .04) for i, a in enumerate(np.linspace(0, 1, 5))]; [tube([(x, .42, .86), (x, .42, 1.3), (x, .56, 1.76)], .07, g) for x in (-.72, .72)]
    for i, (x, y, z, r, c) in enumerate(((-.58, -.1, 1.0, .32, '#cf5a6e'), (0, -.18, 1.05, .34, '#eec05c'), (.58, -.1, 1.0, .32, '#4f9a98'), (-.3, .12, 1.32, .28, '#8b8fc7'), (.32, .12, 1.32, .28, '#8fb573'))): yarnball((x, y, z), r, c, tail=False, seed=i + 1)
    tube([(.55, -.45, .95), (.62, -.68, .7), (.55, -.72, .3), (.8, -.8, .08), (1.1, -.75, .08)], .05, yarn('#4f9a98')); spark(((-.2, 1.75, .05), (.65, 1.65, .05), (-.85, 1.45, .045)))
def torso():
    w = wood('#8a5d3c', '#b98458', 'z'); [tube([(0, 0, .35), (.6 * math.cos(a), .5 * math.sin(a), .04)], .06, w) for a in (-.6, -2.5, 1.57)]; tube([(0, 0, .3), (0, 0, .9)], .07, w); prof = [(.52, .85), (.5, 1.25), (.56, 1.65), (.5, 1.95), (.24, 2.12)]
    P = np.array(prof); f = lambda u, v: (lambda R, z: (R * 1.1 * math.sin((u - .5) * 3.3), -R * .8 * math.cos((u - .5) * 3.3), z))(np.interp(v, np.linspace(0, 1, 5), P[:, 0]), np.interp(v, np.linspace(0, 1, 5), P[:, 1])); M = [yarn('#5f8fae'), yarn('#fff1da'), yarn('#cf5a6e')]
    knitted(f, 26, 18, M, lambda i, j: 2 if j < 2 else 1 if j in (10, 14) or (j in (11, 13) and i % 2) or (j == 12 and i % 4 == 0) else 0, .062); lathe([(a * .95, b) for a, b in prof], M[0], s=(1.1, .8, 1))
    for s in (-1, 1): [tube([(s * (.55 + .2 * t + .16 * math.cos(a)), .0 + .16 * math.sin(a), 1.88 - t * .85 + .04 * math.cos(a) * s) for a in np.linspace(0, 6.2832, 24, endpoint=False)], .055, M[2 if t > .9 else 1 if .4 < t < .5 else 0], True) for t in np.linspace(0, 1, 13)]
    tube([(.27 * math.cos(a), .2 * math.sin(a), 2.14) for a in np.linspace(0, 6.28, 30)], .08, M[2], True); lathe([(0, 2.1), (.2, 2.1), (.17, 2.36), (0, 2.42)], mat('#f0dcb8', '#f7e8cc')); ball(G3(), (0, 0, 2.48), .09)
def train():
    [box(wood('#8a5d3c', '#b98458'), (x, 0, .05), (.12, 1.1, .1)) for x in np.linspace(-1.25, 1.25, 8)]; [tube([(-1.35, y, .13), (1.35, y, .13)], .04, gold(2)) for y in (-.36, .36)]; g = G3(); k = lambda x, r: (disc(x, .13 + r, r, -.52, -.42, mat('#cf5a6e'), .03), ring((x, -.53, .13 + r), r, .04, g), ball(g, (x, -.55, .13 + r), .05)); [k(x, r) for x, r in ((-.95, .24), (-.42, .24), (.25, .2), (.72, .2), (1.05, .2))]
    n = 9; [tube([(-.72 + i * .0 + (-.42 + i * .105), .36 * math.cos(a), .82 + .36 * math.sin(a)) for a in np.linspace(0, 6.2832, 28, endpoint=False)], .062, yarn(['#4f8a80', '#4f8a80', '#fff1da'][i % 3]), True) for i in range(n)]; prim('cylinder', yarn('#4f8a80'), (-.72, 0, .82), (.34, .34, .46), (0, math.pi / 2, 0), radius=1, depth=2)
    ball(g, (-1.2, 0, .82), (.08, .3, .3)); box(yarn('#4f8a80'), (-.05, 0, .98), (.62, .86, .98), bevel=.08); box(mat('#ffe49a', None, .5, emit=.9), (-.05, -.44, 1.2), (.36, .03, .32), bevel=.02); box(yarn('#cf5a6e'), (-.05, 0, 1.52), (.8, 1.02, .12), bevel=.05); lathe([(0, 0), (.1, 0), (.12, .3), (.2, .42), (0, .42)], g, (-.98, 0, 1.15)); [ball(mat('#ffffff', None, 1, emit=.3), (-.95 + i * .2, 0, 1.75 + i * .17), .11 + i * .05) for i in range(4)]
    box(wood('#9a6b45', '#c39365'), (.78, 0, .56), (.95, .84, .4), bevel=.05); [yarnball((x, y, .95), .23, c, tail=False, seed=i, turns=5, groups=5) for i, (x, y, c) in enumerate(((.5, -.15, '#eec05c'), (.8, -.18, '#e58f94'), (1.08, -.12, '#8b8fc7')))]; relief('pocha_happy', .72, (.8, .05, 1.0), .15)
def hook():
    base(3, .9, .4); g = G3(); tube([(-.05, 0, .4), (0, 0, 2.2), (.02, 0, 2.42), (-.08, -.02, 2.56), (-.2, -.04, 2.5), (-.21, -.04, 2.38)], .1, g, radii=[1.2, 1, .95, .8, .6, .3]); box(mat('#cf5a6e', None, .4), (-.02, 0, 1.15), (.26, .2, .5), bevel=.08)
    for j in range(3): R = [.24, .46, .68][j]; [tube([(.42 + R * math.cos(a) + .13 * math.cos(b), -.3 + j * .05, 1.35 + R * math.sin(a) + .13 * math.sin(b)) for b in np.linspace(0, 6.2832, 16, endpoint=False)], .055, yarn(['#eec05c', '#fff1da', '#e58f94'][j]), True) for a in np.linspace(0, 6.2832, 6 + j * 5, endpoint=False)]
    ball(yarn('#eec05c'), (.42, -.32, 1.35), .16); tube([(-.2, -.06, 2.42), (.1, -.25, 2.25), (.42, -.28, 2.12)], .04, yarn('#e58f94'))
def needles():
    base(2, .95, .4); needle2((-.72, 0, 2.6), (.68, 0, .42), '#7a63b4', c='#c9d0da', r=.075); needle2((.72, -.12, 2.6), (-.68, -.12, .42), '#7a63b4', c='#c9d0da', r=.075); M = [yarn('#8b8fc7'), yarn('#fff1da')]
    knitted(lambda u, v: ((u - .5) * 1.0 * (1 - .0 * v), -.32 - .06 * math.sin(3.14 * u), .62 + v * .98), 9, 10, M, lambda i, j: 1 if (i + j) % 4 == 0 or (i - j) % 4 == 0 else 0, .066)
    for s in (-1, 1): [leaf((s * (1.0 - .012 * (i - 2.5) ** 2), .6 + i * .3), 1.57 + s * (.75 if i % 2 else -.75), .4, gold(2), .1) for i in range(6)]
# ---- 模様の作品だな（お手本を1つ編むごとに1つ） ----
def p_heart():
    base(3, .8, .36); H = heartp(.056, 1.4); slab(H, -.16, .16, yarn('#e88c91'), .18); from matplotlib.path import Path
    pt = Path(H); L = []
    for j in range(16):
        for i in range(17):
            x, z = -.95 + i * .118, .42 + j * .125
            if pt.contains_point((x, z)): d = min(math.hypot(x - a, z - b) for a, b in H); y = -.34 - .16 * min(1, d / .45) ** .5 + .16 * (1 - min(1, d / .14)); [L.append(((x + s * .03, y, z), (s * .035, 0, .062), .085, .055, 0)) for s in (-1, 1)]
    stitches(L, [yarn('#e88c91')])
def p_wave():
    turf(1.0, .25)
    for k, (x, y, R, H, c) in enumerate(((-.45, .15, .62, 1.75, '#82b9a5'), (.45, .1, .58, 1.4, '#6aa690'), (0, -.3, .5, 1.0, '#a9d3bf'))): rs([(R, .3), (R * .72, .3 + H * .5), (R * .3, .3 + H * .88), (.04, .3 + H)], [c, c, '#fff6e4' if k == 0 else c], .085, (x, y, 0))
    [ball(yarn('#fff8ea'), (-.45 + .1 * math.cos(a), .15 + .1 * math.sin(a), 2.02), .11) for a in (0, 2, 4)]; tube([(-.45, .15, 2.1), (-.45, .15, 2.5)], .03, G3()); slab([(-.45, 2.5), (-.08, 2.38), (-.45, 2.26)], .12, .18, yarn('#cf5a6e'), .01)
def p_accord():
    base(3, 1.0, .32); m = mat('#c9505f', '#d8646f', .35, 3); g = G3()
    for s in (-1, 1): box(m, (s * .78, 0, 1.12), (.36, .72, 1.3), (0, s * .1, 0), .08); [ball(mat('#fffaf0', None, .3), (s * .78, -.4, .72 + i * .2), .055) for i in range(5)]; ring((s * .78, -.36, 1.72), .09, .025, g)
    for i in range(9): x = -.54 + i * .135; box(yarn('#e8bc64' if i % 2 else '#fff1da'), (x, 0, 1.1 - .12 * math.cos((i - 4) * .35)), (.11, .62 - .12 * (i % 2), 1.12), bevel=.05)
    tube([(-.75, .1, 1.78), (0, .15, 2.2), (.75, .1, 1.78)], .05, wood('#7a5033', '#96683f')); [(ball(mat('#5a3a2c', None, .4), (x, -.45, z), .07), tube([(x + .06, -.45, z), (x + .06, -.45, z + .34)], .025, mat('#5a3a2c'))) for x, z in ((-.28, 2.42), (.34, 2.55))]
def _lay(f, at, rot):
    """f で作った物を、まとめて動かす"""
    n0 = set(lib.sc.collection.objects); f(); e = add(bpy.data.objects.new('e', None))
    for q in list(lib.sc.collection.objects):
        if q not in n0 and q != e and not q.parent: q.parent = e
    e.location = at; e.rotation_euler = rot; return e
def p_deer():
    turf(.92, .3); w = yarn('#fff1da'); leg = yarn('#a87449'); [tube([(x, y, .95), (x * 1.08, y, .36)], .1, leg) for x in (-.36, .3) for y in (-.16, .16)]; _lay(lambda: rs(ell(.36, .56), ['#c08a5a'], .065), (0, 0, 1.12), (0, math.pi / 2, 0))
    [ball(w, (x, -math.sqrt(max(0, .4 ** 2 - (z - 1.12) ** 2)) - .02, z), .055) for x, z in ((-.35, 1.25), (-.12, 1.3), (.1, 1.22), (-.22, 1.08), (.02, 1.05), (-.42, 1.02), (.25, 1.05))]; tube([(-.38, 0, 1.25), (-.62, -.05, 1.7)], .18, yarn('#c08a5a')); rs(ell(.3, .3), ['#c08a5a'], .058, (-.68, -.1, 1.92)); ball(w, (-.72, -.36, 1.82), (.16, .13, .12)); ball(mat('#3a2418', None, .2), (-.73, -.49, 1.86), .045)
    [ball(mat('#2c1c14', None, .15), (x, -.38, 1.98), .045) for x in (-.83, -.55)]; [ball(yarn('#c08a5a'), (-.68 + s * .32, -.05, 2.1), (.17, .07, .1), (0, s * -.4, 0)) for s in (-1, 1)]; [tube([(-.68 + s * .12, -.05, 2.18), (-.68 + s * .2, -.05, 2.5), (-.68 + s * .34, -.05, 2.64)], .035, wood('#8a5d3c', '#b98458')) for s in (-1, 1)]; [tube([(-.68 + s * .19, -.05, 2.42), (-.68 + s * .06, -.05, 2.56)], .03, wood('#8a5d3c', '#b98458')) for s in (-1, 1)]; ball(w, (.58, 0, 1.25), .13); [ball(mat('#f0a49a', None, .9), (x, -.37, 1.88), (.05, .03, .035)) for x in (-.88, -.52)]
def p_twin():
    turf(.95, .3); [(rs([(.16, .38), (.12, h - .1)], ['#fff1da'], .055, (x, y, 0)), rs([(R, h - .12), (R * 1.02, h + .02), (R * .75, h + .3), (.04, h + .48)], [c, c, '#fff1da', '#fff1da'], .065, (x, y, 0), 1)) for x, y, h, R, c in ((-.36, .1, 1.55, .56, '#d7826e'), (.42, -.1, 1.1, .48, '#cf5a6e'))]; [ball(mat('#8db26a', '#a9cf78'), (x, -.55, .42), (.16, .1, .08)) for x in (-.4, .05)]
def p_key():
    base(3, .8, .4); g = G3(); ring((0, 0, 2.05), .42, .1, g); [ring((.28 * math.cos(a), -.02, 2.05 + .28 * math.sin(a)), .12, .04, g) for a in (0.52, 2.62, 4.71)]; yarnball((0, -.05, 2.05), .2, '#dea850', tail=False, turns=4, groups=5); tube([(0, 0, 1.6), (0, 0, .4)], .1, g); [box(g, (.2, 0, z), (.34, .14, .13), bevel=.03) for z in (.62, .9)]; box(g, (.33, 0, .76), (.1, .14, .4), bevel=.03); [ring((0, 0, z), .13, .045, g, 'z') for z in (1.5, 1.38)]
    tube([(-.02, -.12, 1.52), (-.4, -.25, 1.35), (-.52, -.2, .95)], .05, yarn('#cf5a6e')); rs(ell(.1, .16, .82, 6), ['#cf5a6e'], .045, (-.52, -.2, 0))
def p_ladybug():
    g = mat('#6fa65a', '#a9cf78', .6, 2, trans=.2); lathe([(0, 0), (1.05, 0), (1.0, .08), (0, .12)], g, s=(1, .75, 1)); tube([(-1.0, 0, .12), (0, -.05, .2), (1.0, 0, .12)], .035, mat('#8dbb5e')); 
    P = lambda u, v: (.78 * math.sin((u - .5) * 3.3) * math.cos(v * 1.5), -.66 * math.cos((u - .5) * 3.3) * math.cos(v * 1.5), .2 + .85 * math.sin(v * 1.5)); knitted(P, 24, 12, [yarn('#7fc4d0')], r=.078); lathe([(0, 0), (.74, 0), (.72, .25), (.55, .55), (.3, .72), (0, .78)], yarn('#7fc4d0'), (0, 0, .2), (1, .85, 1)); [ball(yarn('#fff6e4'), P(u, v), (.13, .1, .13)) for u, v in ((.2, .3), (.8, .3), (.3, .62), (.7, .62), (.5, .78), (.08, .5), (.92, .5))]; tube([P(.5, v) for v in np.linspace(.3, 1, 14)], .04, yarn('#4d8fa0'))
    ball(yarn('#4a3a4a'), (0, -.62, .52), (.42, .3, .36)); [ball(mat('#fffdf6', None, .3), (x, -.88, .6), .09) for x in (-.15, .15)]; [ball(mat('#2c1c14', None, .15), (x, -.955, .6), .045) for x in (-.14, .14)]; [(tube([(s * .12, -.7, .82), (s * .3, -.78, 1.12)], .03, yarn('#4a3a4a')), ball(yarn('#eec05c'), (s * .3, -.78, 1.15), .08)) for s in (-1, 1)]; tube([(-.08, -.93, .45), (0, -.94, .41), (.08, -.93, .45)], .02, mat('#e58f94'))
def p_wings():
    pillar(.62, .55); g = G3(); tube([(0, 0, .62), (0, 0, 1.1)], .06, g); H = heartp(.021, 1.45); slab(H, -.24, 0, g, .08); w = [yarn('#fffaf0'), yarn('#f3e2c0')]
    for s in (-1, 1):
        for j in range(3):
            for i in range(7 - j): a = 1.25 - i * .3; L = (1.05 - j * .27) * (1 - .06 * i); b = Vector((s * .16, -.02 - j * .09, 1.45)); d = Vector((s * math.cos(a), 0, math.sin(a))); [tube([b + d * L * t + Vector((0, 0, 0)) for t in (.15, .6, 1)], .085, w[(i + j) % 2], radii=[.7, 1.15, .75])]
    ring((0, 0, 2.25), .26, .04, g, 'z', .25)
def p_anchor():
    base(3, .85, .36); g = mat('#5f7f9e', '#86a6c2', .4, 3, metal=.3); tube([(0, 0, .55), (0, 0, 2.2)], .1, g); ring((0, 0, 2.38), .19, .065, g); tube([(-.42, 0, 1.95), (.42, 0, 1.95)], .075, g); [ball(g, (s * .45, 0, 1.95), .11) for s in (-1, 1)]; tube([(.82 * math.sin(a), 0, 1.38 - .88 * math.cos(a)) for a in np.linspace(-1.2, 1.2, 26)], .11, g); [slab([(s * .56, 1.02), (s * .98, .98), (s * .84, 1.42)][::s], -.09, .09, g, .04) for s in (-1, 1)]
    cord([(.3 * math.cos(t * 14) * (1 if t < .85 else 1.5), -.24 * math.sin(t * 14) - .02, 2.2 - 1.45 * t) for t in np.linspace(0, 1, 120)], .11, ['#d6aa78', '#f3e2c4'], 1.6)
def p_braid():
    base(3, .85, .36); [tube([((.82 + .13 * math.sin(6.5 * a * 2 + k * 2.094)) * math.cos(a), -.05 - .11 * math.sin(13 * a * 2 + k * 4.188), 1.4 + (.82 + .13 * math.sin(6.5 * a * 2 + k * 2.094)) * math.sin(a)) for a in np.linspace(0, 6.2832, 260, endpoint=False)], .125, yarn(c), True) for k, c in enumerate(('#96b478', '#c6d8a4', '#fff1da'))]
    r = yarn('#cf5a6e'); [slab([(s * x, .62 + z) for x, z in ((.05, .06), (.4, .26), (.46, -.02), (.4, -.2), (.05, -.06))][::s], -.4, -.22, r, .07) for s in (-1, 1)]; ball(r, (0, -.36, .62), .12); ball(G3(), (0, -.05, 1.4), .13); tube([(0, -.05, 2.12), (0, -.05, 1.5)], .02, G3()); lathe([(.27, 0), (.2, .24), (.06, .38), (0, .4)], G3(), (0, -.05, 1.38))
# ---- がんばりの森（1日、1週間、1か月、編んだ日） ----
def shooting():
    cloudbase(.8); starp(.42, 2.05, .56, mat('#ffd45e', '#fff0a8', .4, 2, emit=.35), -.1); [tube([(.2 - .02 * i, 0, 1.95 - .16 * i + .16), (-.35, .02, 1.5 - .12 * i + .1), (-.85 + .08 * i, .05, .72 - .0 * i + .1 * i)], .1, yarn(c), radii=[1.1, .9, .4]) for i, c in enumerate(('#e58f94', '#eec05c', '#8fb573', '#7fbcd6'))]; [ball(mat('#5a3a1c'), (x, -.24, 2.08), .045) for x in (.3, .54)]; tube([(.36, -.23, 1.95), (.42, -.24, 1.91), (.48, -.23, 1.95)], .022, mat('#5a3a1c'))
def candle():
    lathe([(0, 0), (.85, 0), (.95, .16), (.88, .2), (0, .12)], G3()); tube([(.9 + .2 * math.sin(a), 0, .24 + .2 * math.cos(a)) for a in np.linspace(-.3, 3.3, 16)], .05, G3()); rs([(.42, .16), (.42, 1.35)], ['#fff1da', '#fff1da', '#e9a2a8'], .065); rs([(.42, 1.35), (.05, 1.32)], ['#fff1da'], .06); [tube([(.42 * math.cos(a), .42 * math.sin(a), 1.36), (.47 * math.cos(a), .47 * math.sin(a), 1.36 - L)], .07, mat('#fffaf0', None, .3), radii=[1, 1.2]) for a, L in ((-2.2, .35), (-1.4, .55), (-.7, .28))]
    tube([(0, 0, 1.3), (0, 0, 1.52)], .025, mat('#4a3a30')); lathe([(0, 0), (.12, .08), (.15, .22), (.08, .42), (0, .6)], mat('#ffc24a', '#ffe9a0', .5, 1, emit=2), (0, 0, 1.46)); lamp((0, -.6, 1.8), 5, '#ffb04a')
def rainbow():
    cloudbase(1.05)
    for i, c in enumerate(('#d9596b', '#eb9a55', '#f0cb5c', '#8fb573', '#6fb0cc', '#9a8fd0')): R = 1.08 - i * .125; tube([(R * math.cos(a), .05, .45 + R * 1.25 * math.sin(a)) for a in np.linspace(.0, math.pi, 50)], .078, yarn(c))
    yarnball((0, -.3, .78), .25, '#fff1da', tail=False)
def flowerclock():
    turf(1.05, .28); disc(0, 1.4, .85, -.12, .12, mat('#7d9f55', '#9dbb6c', .95, 4, .5, bscale=30), .06); [tube([(s * .5, .05, .35), (s * .42, .05, .8)], .08, wood('#8a5d3c', '#b98458', 'z')) for s in (-1, 1)]; [_bloom((.72 * math.cos(k * .5236), -.2, 1.4 + .72 * math.sin(k * .5236)), ['#f2a6b0', '#fff3df', '#b9a3dd'][k % 3], .19) for k in range(12)]; needle2((-.06, -.26, 1.3), (.1, -.26, 1.98), '#cf5a6e', r=.045); needle2((.08, -.3, 1.44), (-.42, -.3, 1.2), '#cf5a6e', r=.05); ball(G3(), (0, -.3, 1.4), .09); [mushroom((x, -.5, .34), .3, seed=i) for i, x in enumerate((-.55, .55))]
def nest():
    w = wood('#7a5033', '#96683f'); tube([(0, .1, 0), (.05, .1, .6), (-.05, .1, 1.0)], .16, w); [tube([(0, .1, .7), (s * .55, .1, 1.05), (s * .9, .1, 1.3)], .08, w, radii=[1, .8, .4]) for s in (-1, 1)]; [leaf((s * .85, 1.3 + d), a, .45, mat('#5f9a4a', '#8dbb5e'), 0) for s in (-1, 1) for d, a in ((0, 1.57 - s * 1.0), (.05, 1.57 - s * .2))]; lathe([(0, 0), (.8, 0), (.74, .12), (0, .14)], wood('#6d4930', '#8c6443')); [tube([((.42 + .035 * j) * math.cos(a) * 1.35, (.42 + .035 * j) * math.sin(a), 1.02 + j * .09 + .04 * math.sin(a * 5 + j)) for a in np.linspace(0, 6.2832, 40, endpoint=False)], .075, yarn(['#b98350', '#d6a971', '#a06f43'][j % 3]), True) for j in range(5)]
    for x, c in ((-.33, '#eec05c'), (.02, '#7fbcd6'), (.36, '#e58f94')): rs(ell(.21, .24), [c], .05, (x, -.14, 1.72)); [ball(mat('#2c1c14', None, .15), (x + s * .08, -.36, 1.8), .034) for s in (-1, 1)]; lathe([(0, 0), (.045, 0), (0, .1)], mat('#eba24a'), (x, -.35, 1.71), r=(math.pi / 2, 0, 0)); tube([(x, -.1, 1.95), (x + .03, -.1, 2.06)], .025, yarn(c))
def crown():
    m = mat('#7a5aa8', '#9276bd', .95, 30, .25, sheen=.5); box(m, (0, 0, .28), (1.75, 1.35, .5), bevel=.22); [yarnball((sx * .84, sy * .62, .3), .13, '#eec05c', tail=False, turns=3, groups=4) for sx in (-1, 1) for sy in (-1, 1)]; g = G3(); lathe([(.7, .52), (.74, .52), (.74, .78), (.7, .78)], g, n=60); ring((0, 0, .54), .74, .055, yarn('#fff6e4'), 'z'); ring((0, 0, .8), .74, .035, g, 'z')
    for i, a in enumerate(np.linspace(0, 6.2832, 8, endpoint=False)):
        a += .39; x, y = .74 * math.cos(a), .74 * math.sin(a); tube([(x, y, .78), (x * 1.12, y * 1.12, 1.12), (x * .72, y * .72, 1.52), (0, 0, 1.6)], .05, g); ball(yarn(['#cf5a6e', '#4f9a98', '#eec05c', '#8fb573'][i % 4]), (x * 1.03, y * 1.03, .66), .085); ball(g, (x * 1.13, y * 1.13, 1.12), .07)
    rs(ell(.52, .5, .85, 12, 0), ['#cf5a6e'], .06); yarnball((0, 0, 1.78), .2, '#eec05c', tail=False, turns=4, groups=5); starp(0, 2.12, .15, g, 0)
# ---- メリとぽちゃまる。人の形は、いつも img/ の絵から起こす ----
def m_book():
    c = mat('#4f8a80', '#639c92', .7, 3); 
    for s in (-1, 1): box(c, (s * .62, 0, .1), (1.28, 1.15, .1), (0, s * -.08, 0), .03); obj(mesh([(s * (.03 + u * 1.15), y, .18 + .17 * math.sin(math.pi * min(1, u + .12)) + .03) for u in np.linspace(0, 1, 12) for y in (-.52, .52)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2)[::s] for i in range(11)], mat('#fdf5e4', None, .9), True)); [box(mat('#d9b98a'), (s * (.75), -.1 - j * .11, .36), (.5, .03, .015), (0, 0, 0), .003) for j in range(3)]
    relief('meri_happy', 1.75, (0, .02, .3), .42, knit_=2); yarnball((-.85, -.25, .52), .2, '#cf5a6e', tail=False, turns=5, groups=5); needle2((.65, -.35, .95), (1.02, -.3, .35), '#eec05c', r=.04)
def m_chair():
    g = mat('#c4566a', '#d46f80', .95, 30, .3, sheen=.4); w = wood('#7a5033', '#96683f'); [tube([(x, y, .3), (x * 1.1, y * 1.1, .02)], .08, w) for x in (-.7, .7) for y in (-.4, .4)]; box(g, (0, 0, .48), (1.7, 1.1, .42), bevel=.18); slab([(-.85, .5), (.85, .5), (.98, 1.5), (.7, 2.25), (0, 2.5), (-.7, 2.25), (-.98, 1.5)], .28, .55, g, .16); [box(g, (s * .84, -.08, .85), (.3, 1.05, .5), bevel=.14) for s in (-1, 1)]; [ball(G3(), (x, .1, z), .05) for x, z in ((-.35, 2.1), (.35, 2.1), (0, 2.25), (-.62, 1.8), (.62, 1.8))]
    relief('meri', 1.55, (0, -.2, .66), .4, knit_=2); yarnball((.62, -.72, .25), .25, '#eec05c', tail=True)
def m_board():
    turf(1.1, .25); w = wood('#8a5d3c', '#b98458'); [tube([(s * .95, .25, .3), (s * .8, .2, 2.35)], .06, w) for s in (-1, 1)]; slab([(-.98, .95), (.98, .95), (.98, 2.3), (-.98, 2.3)], .05, .16, w, .04); slab([(-.88, 1.04), (.88, 1.04), (.88, 2.2), (-.88, 2.2)], .02, .08, mat('#3f6e58', '#4b7d66', .9, 4), .01); k = mat('#fffaf0', None, 1, emit=.3)
    for j in range(4):
        for i in range(4): x, z = .08 + i * .2, 1.25 + j * .24; tube([(x, 0, z - .07), (x, 0, z + .07)] if (i + j) % 2 else [(x - .07, 0, z), (x + .07, 0, z)], .018, k)
    relief('meri_happy', 1.45, (-.48, -.42, .34), .36, knit_=2); needle2((-.02, -.6, 1.02), (.55, -.35, 1.72), '#cf5a6e', r=.035)
def q_pot():
    rs([(.42, .1), (.62, .72), (.68, .78)], ['#5f9fa8', '#5f9fa8', '#fff1da'], .075); lathe([(0, .7), (.6, .7), (0, .78)], mat('#6b4a33', '#84603f', .95, 6, .5)); relief('pocha_happy', 1.75, (0, -.12, .62), .42, knit_=3); lathe([(0, 0), (.72, 0), (.75, .08), (0, .1)], G3()); _bloom((.5, -.55, .82), '#fff3df', .2); _bloom((-.52, -.5, .8), '#f2a6b0', .17)
def q_bath():
    w = mat('#fffaf0', None, .2); g = G3(); knit(lambda u, v: (((1.0 + .15 * v) * math.cos(-u * 6.2832), (.58 + .1 * v) * math.sin(-u * 6.2832), .25 + .62 * v), Vector((math.cos(-u * 6.2832), math.sin(-u * 6.2832), 0))), 34, 6, .075, [yarn(c) for c in ('#8fc3cf', '#8fc3cf', '#fff6e4', '#8fc3cf', '#8fc3cf', '#fff6e4')]); lathe([(0, 0), (.85, 0), (1.05, .55), (0, .6)], w, (0, 0, .25), (1, .58, 1)); [ball(g, (x, y, .12), .14) for x in (-.68, .68) for y in (-.32, .32)]
    relief('pocha_happy', 1.55, (.05, -.12, .62), .38, knit_=3); rnd = random.Random(2); C = ['#cf5a6e', '#eec05c', '#fff1da', '#e58f94', '#8b8fc7', '#8fb573']; [yarnball((-.95 + i * .27, -.42 + .1 * (i % 2), .92 + .05 * (i % 3)), .19, C[i % 6], tail=False, turns=4, groups=4, seed=i) for i in range(8)]
def q_swing():
    turf(1.15, .25); w = wood('#8a5d3c', '#b98458', 'z'); [tube([(s * 1.02, y, .3), (s * .82, 0, 2.6)], .07, w) for s in (-1, 1) for y in (-.35, .35)]; tube([(-1.0, 0, 2.6), (1.0, 0, 2.6)], .09, w); [cord([(s * .62, -.05, 2.58 - t * 1.85) for t in np.linspace(0, 1, 40)], .05, ['#e8c48c', '#fff1da'], 3) for s in (-1, 1)]; box(wood('#b98458', '#e0b482'), (0, -.08, .74), (1.45, .5, .1), bevel=.03); relief('pocha_happy', 1.5, (0, -.15, .78), .38, knit_=3); [_bloom((s * .62, -.12, 1.7 + d), c, .15) for s, d, c in ((-1, 0, '#f2a6b0'), (1, .2, '#eec05c'), (-1, .5, '#fff3df'), (1, -.3, '#b9a3dd'))]
def bud(who, *a, **k):
    """ぶどうくん。あたたかい光で灰色にならないように、紫を少し強くする"""
    o = relief(who, *a, **k); c = o.data.color_attributes['c'].data; v = np.empty(len(c) * 4, 'f4'); c.foreach_get('color', v); v = v.reshape(-1, 4); g = v[:, :3].mean(1, keepdims=True); d = v[:, :3] - g; v[:, :3] = np.clip((g + d * np.where(np.abs(d).max(1, keepdims=True) < .25, 1.75, 1)) * [.98, .95, 1.1], 0, 1); c.foreach_set('color', v.ravel()); return o
def m_leaf():
    turf(1.1, .25); relief('meri_happy', 1.7, (-.12, -.25, .3), .42, knit_=2); g = mat('#d9702c', '#f2a545', .7, 3, .25)
    H = [(0, 1.15), (.16, .82), (.4, .92), (.36, .6), (.98, .78), (.86, .5), (1.12, .3), (.62, .02), (.7, -.2), (.12, -.14)]; o = [(x * 1.12, 2.1 + z * 1.12) for x, z in H] + [(-x * 1.12, 2.1 + z * 1.12) for x, z in H[:0:-1]]; slab(o[::-1], .1, .2, g, .04)
    v = mat('#b9501f'); [tube([(0, .06, 1.98), (x * 1.0, .05, 2.1 + z * 1.0)], .025, v) for x, z in ((0, 1), (.8, .62), (-.8, .62), (.85, .22), (-.85, .22))]; tube([(0, .06, 1.98), (.35, -.1, 1.5), (.52, -.45, .98)], .05, wood('#8a5d3c', '#b98458')); acorn3((-.95, -.4, .32)); acorn3((.98, -.35, .3))
def acorn3(p, s=.17): x, y, z = p; ball(mat('#b9783c', '#d99a55', .4), p, (s * .85, s * .85, s)); rs([(s, s * .15), (s * .7, s * .75), (s * .1, s * 1.05)], ['#7a5033', '#8f6340'], s * .2, p); tube([(x, y, z + s), (x + s * .1, y, z + s * 1.5)], s * .12, wood())
def m_pin():
    m = mat('#cf4a55', '#dc6670', .9, 20, .3, sheen=.4); lathe([(0, 0), (.95, 0), (.98, .1), (0, .14)], G3())
    for k in range(8): a = k * .7854; ball(m, (.52 * math.cos(a), .52 * math.sin(a), .55), (.5, .5, .5), (0, 0, a)); tube([(1.0 * math.sin(t) * math.cos(a + .39), 1.0 * math.sin(t) * math.sin(a + .39), .55 + .5 * math.cos(t)) for t in np.linspace(.2, 2.8, 14)], .04, yarn('#6f9a5a'))
    relief('meri', 1.6, (0, -.12, 1.0), .4, knit_=2); [(tube([(x, -.3, .85), (x * 1.35, -.45, 1.45)], .025, mat('#d9dde2', None, .25, metal=1)), ball(mat(c, None, .3), (x * 1.35, -.45, 1.48), .1)) for x, c in ((-.78, '#eec05c'), (.78, '#4f9a98'))]
def m_tea():
    w = wood('#a87449', '#cf9d6e'); lathe([(0, .0), (1.15, 0), (1.18, .08), (0, .1)], w); lathe([(0, 0), (.35, 0), (.62, .06), (.75, .35), (.82, .85), (.76, .85), (.7, .7), (0, .7)], mat('#fff8ec', None, .3), (-.05, 0, .1), 1.05); [ring((-.05, 0, .1 + z), r, .035, mat('#d9727f', None, .4), 'z') for z, r in ((.75, .86), (.32, .79))]; tube([(.72 + .32 * math.sin(a), -.1, .55 + .25 * math.cos(a)) for a in np.linspace(0, 3.14, 16)], .07, mat('#fff8ec', None, .3))
    relief('meri_happy', 1.5, (-.05, -.18, .7), .4, knit_=2); lathe([(0, 0), (.74, 0), (.88, .3), (.82, .3)], mat('#fff8ec', None, .3), (-.05, -.02, .6)); [lathe([(0, 0), (.2, 0), (.22, .05), (.2, .1), (0, .1)], mat('#d9a05c', '#edc488', .8, 5, .3), (x, -.75, .1 + z)) for x, z in ((.6, 0), (.62, .1), (.95, 0))]; needle2((-.95, -.5, 1.6), (-.55, -.55, .75), '#4f9a98', r=.035)
def q_can():
    m = mat('#7fb0a8', '#9cc6bd', .35); lathe([(0, 0), (.85, 0), (.88, .06), (.78, .95), (.84, 1.0), (0, .92)], m); tube([(.7, 0, .3), (1.05, 0, .7), (1.25, 0, 1.2)], .11, m); lathe([(0, 0), (.1, 0), (.28, .2), (0, .25)], m, (1.23, 0, 1.12), 1, r=(0, .5, 0)); tube([(-.76 - .42 * math.sin(t), 0, .55 + .4 * math.cos(t)) for t in np.linspace(0, 3.14, 16)], .07, m); relief('pocha_happy', 1.7, (0, -.1, .75), .42, knit_=3); [ball(mat('#8fd0e8', '#c4ebf7', .1, emit=.15), (1.38 + dx, -.15, 1.0 - dz), (.05, .05, .08)) for dx, dz in ((.02, 0), (.12, .28), (-.02, .42), (.1, .62))]; [_bloom((x, -.86, .4), c, .15) for x, c in ((-.3, '#f2a6b0'), (.1, '#fff3df'), (.42, '#eec05c'))]
def q_cart():
    w = wood('#a87449', '#cf9d6e'); box(w, (0, 0, .62), (1.9, 1.0, .12), bevel=.03); [box(w, (0, s * .5, .9), (1.9, .08, .5), bevel=.03) for s in (-1, 1)]; [box(w, (s * .95, 0, .9), (.08, 1.0, .5), bevel=.03) for s in (-1, 1)]
    for x in (-.6, .6): [tube([(x + .32 * math.cos(a), -.62, .34 + .32 * math.sin(a)) for a in np.linspace(0, 6.2832, 40, endpoint=False)], .06, wood('#7a5033', '#96683f'), True)]; [tube([(x, -.62, .34), (x + .3 * math.cos(a), -.62, .34 + .3 * math.sin(a))], .03, w) for a in np.arange(6) * 1.047]; ball(G3(), (x, -.68, .34), .08)
    tube([(-.95, 0, .7), (-1.3, -.1, .9), (-1.42, -.15, 1.15)], .06, w); relief('pocha_happy', 1.6, (0, -.05, .8), .4, knit_=3); C = ['#cf5a6e', '#eec05c', '#5f9fa8', '#fff1da', '#b9a3dd']; [yarnball((-.75 + i * .37, -.3 + .08 * (i % 2), 1.12 + .06 * (i % 2)), .23, C[i], tail=False, turns=5, groups=5, seed=i) for i in range(5)]
def q_moss():
    turf(1.15, .25); m = mushroom((0, .1, .2), 1.75, '#c9483f', '#e0705a', seed=4); relief('pocha_happy', 1.35, (-.42, -.7, .3), .34, knit_=3); mushroom((.8, -.4, .25), .6, '#e2a43c', '#f0c468', seed=2); [_bloom((x, -.95, .38), c, .12) for x, c in ((.35, '#fff3df'), (.62, '#f2a6b0'), (-.98, '#eec05c'))]
def _gb(p, s, green=False, seed=0, n=5):
    """ぶどうの房。粒は毛糸玉のような玉"""
    x, y, z = p; C = ('#8fae52', '#c3d784') if green else ('#6b4a9c', '#a085d0'); m = mat(*C, .45, 3, .05, sheen=.3); rnd = random.Random(seed)
    for k in range(n):
        R = .4 * (1 - k / (n + .3)) ** .7; q = max(1, round(R * 17)); [ball(m, (x + s * R * math.cos(i / q * 6.2832 + k * .5), y + s * R * math.sin(i / q * 6.2832 + k * .5), z - s * (.14 + k * .2)), s * .165 * rnd.uniform(.94, 1.06)) for i in range(q)]
    tube([(x, y, z + .22 * s), (x, y, z - .1 * s)], .035 * s, wood()); leaf((x + .1 * s, z + .08 * s), .5, .42 * s, mat('#5c9a58', '#98c878'), y - .1); leaf((x - .1 * s, z + .08 * s), 2.6, .38 * s, mat('#4b8658', '#82b880'), y - .08)
def b_basket():
    for j in range(7): R = .85 + .16 * j / 6; tube([((R + .045 * (-1) ** (i + j)) * math.cos(i / 40 * 6.283), .72 * (R + .045 * (-1) ** (i + j)) * math.sin(i / 40 * 6.283), .1 + j * .115) for i in range(40)], .07, yarn(['#b98350', '#d6a971'][j % 2]), True)
    lathe([(0, .05), (.8, .05), (.95, .75), (0, .6)], mat('#8d6239'), s=(1, .72, 1)); bud('budou_happy', 1.55, (0, -.08, .62), .5, knit_=4); [_gb((x, -.62, 1.06), .62, g, i, 3) for i, (x, g) in enumerate(((-.72, False), (.7, True)))]; tube([(1.0 * math.cos(a), .15, .75 + 1.62 * math.sin(a)) for a in np.linspace(0, 3.1416, 40)], .07, yarn('#b98350'))
def b_moon():
    cloudbase(.95); A = np.linspace(2.2, 6.35, 60); tube([(.98 * math.cos(a), .05, 1.75 + .98 * math.sin(a)) for a in A], .34, mat('#f6cf62', '#ffe9a0', .6, 3, .15, emit=.12), radii=[.06 + .94 * math.sin(math.pi * i / 59) ** .75 for i in range(60)], res=8); bud('budou_happy', 1.3, (.05, -.28, 1.02), .42, knit_=4); [starp(x, z, r, mat('#fff0a8', '#ffe07a', .5, emit=.35), -.2) for x, z, r in ((.95, 2.75, .17), (.35, 2.95, .11), (1.2, 2.2, .1))]
def b_boat():
    [tube([(x, -.75 - .12 * j + .06 * math.sin(x * 7 + j * 2), .1 + .1 * math.sin(x * 5 + j * 1.8)) for x in np.linspace(-1.25, 1.25, 50)], .12, yarn(('#7fbcd6', '#a9d5e6')[j % 2])) for j in range(3)]; h = [yarn(c) for c in ('#8b6fc0', '#8b6fc0', '#fff1da', '#a98fd6', '#a98fd6')]
    knit(lambda u, v: (((.72 + .38 * v) * math.cos(-u * 6.2832), (.4 + .2 * v) * math.sin(-u * 6.2832), .12 + .62 * v), Vector((math.cos(-u * 6.2832), math.sin(-u * 6.2832), 0))), 30, 6, .075, h); lathe([(0, .1), (.72, .1), (1.02, .66), (0, .6)], yarn('#8b6fc0'), s=(1, .55, 1)); bud('budou', 1.55, (-.1, -.08, .66), .48, knit_=4); tube([(.8, .1, .6), (.8, .1, 2.6)], .05, wood('#8a5d3c', '#b98458', 'z')); obj(mesh([(.86, .05, 2.5), (1.32, -.05, 2.25), (.86, .05, 2.0)], [(0, 1, 2)], yarn('#eec05c'))).modifiers.new('s', 'SOLIDIFY').thickness = .06
def b_cloud():
    m = mat('#ffffff', '#eef2fb', .95, 3, .3, emit=.12); [ball(m, (x, y, z), r) for x, y, z, r in ((-.85, 0, .75, .36), (-.4, -.25, .7, .42), (.15, -.28, .72, .44), (.7, -.1, .75, .4), (0, .15, .85, .5), (1.02, .05, .82, .25))]; bud('budou_happy', 1.5, (0, -.22, .95), .48, knit_=4); [(tube([(x, 0, .5), (x + .02, 0, .5 - l)], .015, yarn('#fff1da')), ball(mat(c, None, .4, emit=.12), (x + .02, 0, .5 - l), .1)) for x, l, c in ((-.8, .34, '#eec05c'), (-.38, .22, '#b9a3dd'), (.1, .36, '#f2a6b0'), (.55, .24, '#8fd0e0'), (.92, .36, '#eec05c'))]
def b_gate():
    turf(1.2, .22); w = wood('#e9dcef', '#fbf4fb', 'z'); [tube([(s * 1.0, .15, .2), (s * 1.0, .15, 2.35)], .08, w) for s in (-1, 1)]; [tube([(-1.2, y, 2.4), (1.2, y, 2.4)], .07, wood('#e9dcef', '#fbf4fb')) for y in (-.1, .35)]; [_gb((x, -.1, 2.32), .72, i % 2 == 1, i, 4) for i, x in enumerate((-.72, 0, .72))]; bud('budou', 1.35, (0, -.45, .25), .45, knit_=4); [leaf((x, 2.5), a, .4, mat('#5c9a58', '#98c878'), -.2) for x, a in ((-1.0, .4), (-.4, 2.6), (.4, .5), (1.0, 2.7))]
def b_jelly():
    lathe([(0, 0), (.95, 0), (1.05, .06), (0, .08)], mat('#fff8ec', None, .3)); g = mat('#8f68c8', '#b28fe0', .08, 2, .05, emit=.1); lathe([(0, .08), (.8, .08), (.84, .2), (.72, .72), (.62, .8), (0, .82)], g, n=60); [tube([(.8 * math.cos(a), .8 * math.sin(a), .12), (.66 * math.cos(a), .66 * math.sin(a), .74)], .05, g) for a in np.arange(16) * .3927]; bud('budou_happy', 1.45, (0, -.1, .8), .46, knit_=4); W = mat('#fffdf6', None, .7); [ball(W, (.55 * math.cos(a), .5 * math.sin(a) - .1, .86), .16) for a in (-2.6, -2.0, -1.3, -.6, .1)]; ball(mat('#cf3f55', None, .25), (.72, -.35, 1.02), .13); leaf((.72, 1.12), .8, .25, mat('#5c9a58', '#98c878'), -.3)
TQ = {'sprout': (sprout, 2.3, 2.1), 'muffler': (muffler, 2.6, 2.6), 'boat': (boat, 2.8, 2.9), 'mill': (mill, 2.8, 3), 'balloon': (balloon, 2.6, 3.5), 'lighthouse': (lighthouse, 2.5, 3.1), 'rocket': (rocket, 2.6, 3), 'moon': (moon, 2.6, 3.1), 'planet': (planet, 2.9, 3),
 'hourglass': (hourglass, 1.8, 2.4), 'teapot': (teapot, 2.8, 2.5), 'cuckoo': (cuckoo, 2.6, 3), 'musicbox': (musicbox, 2.7, 2.4), 'armillary': (armillary, 2.5, 3.1),
 'cake': (cake, 2.3, 2.3), 'chest': (chest, 2.7, 2.2), 'torso': (torso, 2.5, 2.7), 'train': (train, 3.1, 2.7), 'hook': (hook, 2.7, 2.8), 'needles': (needles, 2.7, 2.9),
 'p-mery': (p_heart, 2.5, 2.4), 'p-gar': (p_wave, 2.5, 2.8), 'p-rib': (p_accord, 2.6, 3.1), 'p-moss': (p_deer, 2.6, 2.9), 'p-rib2': (p_twin, 2.4, 2.3), 'p-key': (p_key, 2.0, 2.7), 'p-dot': (p_ladybug, 2.5, 1.5), 'p-wing': (p_wings, 2.8, 2.8), 'p-rope': (p_anchor, 2.5, 2.8), 'p-braid': (p_braid, 2.4, 2.6),
 'shooting': (shooting, 2.5, 2.8), 'candle': (candle, 2.5, 2.3), 'rainbow': (rainbow, 2.9, 2.1), 'flowerclock': (flowerclock, 2.6, 2.6), 'nest': (nest, 2.6, 2.4), 'crown': (crown, 2.3, 2.6),
 'm-book': (m_book, 3.0, 2.3), 'm-chair': (m_chair, 2.6, 2.8), 'm-board': (m_board, 2.8, 2.6), 'q-pot': (q_pot, 2.4, 2.6), 'q-bath': (q_bath, 2.8, 2.4), 'q-swing': (q_swing, 2.8, 2.9),
 'm-leaf': (m_leaf, 2.8, 3.3), 'm-pin': (m_pin, 2.4, 2.9), 'm-tea': (m_tea, 2.8, 2.6), 'q-can': (q_can, 3.2, 2.8), 'q-cart': (q_cart, 3.0, 2.7), 'q-moss': (q_moss, 2.7, 2.7),
 'b-basket': (b_basket, 2.6, 2.8), 'b-moon': (b_moon, 2.9, 3.1), 'b-boat': (b_boat, 3.0, 2.9), 'b-cloud': (b_cloud, 2.7, 2.7), 'b-gate': (b_gate, 2.9, 2.9), 'b-jelly': (b_jelly, 2.4, 2.6)}
FL.update({f'tp-{k}-1': v for k, v in TQ.items()})
for k, (f, w, h) in TQ.items(): JOBS[f'it-tp-{k}-1'] = lambda k=k, f=f, w=w, h=h: sprite(f'it-tp-{k}-1', f, w, h, 130 if w < 2.4 else 100)
if __name__ == '__main__':
    a = sys.argv[1:]; part = [x for x in a if '/' in x]; i, n = map(int, part[0].split('/')) if part else (0, 1)
    for k in [k for k in TQ if 'all' in a or k in a][i::n]:
        try: JOBS[f'it-tp-{k}-1']()
        except Exception as e: import traceback; traceback.print_exc(); print('NG', k, flush=True)
