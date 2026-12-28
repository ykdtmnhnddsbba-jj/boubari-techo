# 手紙の絵。ふうとう・封ろう・切手・びんせんのかざり・ポスト。 python3 mail.py all（または名前）→ python3 mail.py post! で img/mail/ に書き出す
import sys
import room as R
from room import *
from ui import leaf, stitches, rr, slab, felt
from PIL import Image
PAL = {'p': dict(env=('#9fc191', '#b4d1a4'), edge='#fff3d6', lin=('#fff4d8', '#fffaea'), wax='#3f7d4c', dot='#7fae6c', bg=('#fbe7b6', '#fff0cc')),
       'b': dict(env=('#b7a6dc', '#c9bbe8'), edge='#fff3f3', lin=('#fbf0fa', '#fff8ff'), wax='#6d4fa3', dot='#a08ad2', bg=('#d9ebf0', '#e8f5f5')),
       'k': dict(env=('#8fbbdf', '#a9cdea'), edge='#fff6d8', lin=('#fff7de', '#fffcf0'), wax='#3a74a8', dot='#7fb0d8', bg=('#fde3b4', '#fff0cf'))}
EW, EH = 8, 5.4
def stage2(w, h, W, e=2.5): reset(4, '#fff3df', .6); sun((.4, .75, -.7), e, '#fff0d2', 9); camera((0, -20, 0), (0, 0, 0), 50, ortho=W if w >= h else W * h / w)
def floret(p, s=1, c=('#4d9a4d', '#7cc06a')):
    """小さなブロッコリー"""
    m = mat(*c, .9, 7, .7, sheen=.3, bscale=22); st = mat('#a9d184', '#c4e3a0', .85, 3, .2); x, y, z = p
    tube([(x, y, z - .5 * s), (x, y, z)], .17 * s, st, radii=[1.1, .9])
    for dx, dz, r in ((0, .2, .3), (-.27, .06, .24), (.27, .06, .24), (-.15, .3, .2), (.16, .31, .2)): ball(m, (x + dx * s, y - .06 * s, z + dz * s), r * s)
def grape(p, s=1, c=('#7a5cb0', '#a78bd6')):
    m = mat(*c, .35, 2, .05); x, y, z = p; k = 0
    for j, n in enumerate((4, 3, 3, 2, 1)):
        for i in range(n): ball(m, (x + (i - (n - 1) / 2) * .27 * s, y - .06 * (k % 3) * s, z - j * .23 * s), .16 * s); k += 1
    tube([(x, y, z + .1 * s), (x + .05 * s, y, z + .4 * s)], .035 * s, mat('#7a5a3a')); leaf((x + .04 * s, z + .28 * s), .5, .6 * s, mat('#5d9a55', '#94c573', .7, 2), y - .05)
def donguri(p, s=1, a=0., c=('#b9803f', '#dba765')):
    """どんぐり"""
    x, y, z = p; e = bpy.data.objects.new('e', None); lib.add(e); n = set(lib.sc.collection.objects); ball(mat(*c, .35, 3, .05), (0, 0, 0), (.24, .22, .32)); lathe([(0, 0), (.27, .02), (.3, .1), (.2, .25), (0, .29)], mat('#7a5233', '#9c7047', .9, 14, .8), (0, 0, .12)); tube([(0, 0, .38), (.03, 0, .52)], .035, mat('#6b4730'))
    for o in set(lib.sc.collection.objects) - n: o.parent = e
    e.location = p; e.scale = (s,) * 3; e.rotation_euler = (0, a, 0)
def daisy(p, s=.3, c='#fffaf0'): _b = R._bloom(p, c, s)
def flat(o, y, m, t=.05, bev=.03): return slab(o, y, y + t, m, bev)
def pattern(w, y, ok):
    """ふうとうの内がわの、もよう"""
    k = 0
    for j in range(9):
        for i in range(12):
            x, z = -4 + i * .74 + (j % 2) * .37, 2.45 - j * .62; k += 1
            if not ok(x, z): continue
            if w == 'p': (floret((x, y, z), .3) if k % 2 else ball(mat('#f0b54a'), (x, y, z), (.07, .03, .07)))
            elif w == 'k': (donguri((x, y, z), .42, .3) if k % 2 else [ball(mat('#a9cdea', None, .8), (x + a, y, z + b), (r, .04, r)) for a, b, r in ((-.08, 0, .07), (.02, .04, .09), (.11, 0, .06))])
            else: ([ball(mat('#8f73c4', '#a98fd8', .7), (x + a, y, z + b), (.085, .04, .085)) for a, b in ((-.09, .06), (.09, .06), (0, -.09))] if k % 2 else ball(mat('#f0a9b8'), (x, y, z), (.06, .03, .06)))
def env_in(w):
    P = PAL[w]; stage2(960, 660, 8.4); flat(rr(EW, EH, .22), 0, mat(*P['env'], .9, 4, .15, bscale=40)); flat(rr(EW - .3, EH - .3, .15), -.05, mat(*P['lin'], .9, 4, .1)); pattern(w, -.1, lambda x, z: abs(x) < 3.6 and -2.3 < z < 2.4); render('env-in-' + w, 960, 660)
def env_front(w):
    P = PAL[w]; m = mat(*P['env'], .9, 4, .15, bscale=40); stage2(960, 660, 8.4); m = mat(*P['env'], .9, 4, .15, bscale=40); a, b = EW / 2, EH / 2
    flat([(-a, -b + .1), (-a + .1, -b), (-a + .3, -b), (.15, -.35), (.15, -.12), (0, -.02), (-a, b - .12)][::1], -.05, m); flat([(a, b - .12), (0, -.02), (-.15, -.12), (-.15, -.35), (a - .3, -b), (a - .1, -b), (a, -b + .1)], -.05, m)
    flat([(-a + .06, -b), (a - .06, -b), (.35, .02), (-.35, .02)], -.14, m, .06); y = yarn(P['edge'])
    dash([(-a + .35, -b + .2), (-.42, -.2), (.42, -.2), (a - .35, -b + .2)], -.18, y)
    render('env-front-' + w, 960, 660)
def dash(pts, y, m, step=.17, r=.028):
    """なみぬい（折れ線）"""
    P = [Vector((x, y, z)) for x, z in pts]
    for a, b in zip(P, P[1:]):
        n = max(2, round((b - a).length / step / 2))
        for i in range(n): q0 = a.lerp(b, (i + .15) / n); q1 = a.lerp(b, (i + .75) / n); mid = q0.lerp(q1, .5) + Vector((0, -.03, 0)); tube([q0, mid, q1], r, m)
FLAP = [(-3.95, 2.7), (-3.98, 2.55), (-.42, -.42), (-.2, -.56), (0, -.6), (.2, -.56), (.42, -.42), (3.98, 2.55), (3.95, 2.7)]
def env_flap(w):
    P = PAL[w]; stage2(960, 660, 8.4); m = mat(*P['env'], .9, 4, .15, bscale=40); flat(FLAP, -.05, m, .06); dash([(-3.6, 2.5), (-.3, -.24), (.3, -.24), (3.6, 2.5)], -.09, yarn(P['edge'])); render('env-flap-' + w, 960, 660)
def env_flapin(w):
    P = PAL[w]; stage2(960, 660, 8.4); flat(FLAP, 0, mat(*P['env'], .9, 4, .15, bscale=40), .06); flat([(x * .93, 2.7 - (2.7 - z) * .93) for x, z in FLAP], -.05, mat(*P['lin'], .9, 4, .1), .06); pattern(w, -.1, lambda x, z: abs(x) < (z + .25) * 1.2 and z < 2.5); render('env-flapin-' + w, 960, 660)
def seal(w, g=False):
    stage2(300, 300, 2.6, 3.2); c = '#d9a53a' if g else PAL[w]['wax']; m = mat(c, None, .28, 2, .06, metal=.35 if g else 0); rnd = random.Random(5 if w == 'p' else 9)
    o = [((1.05 + .07 * math.sin(3 * a + 1) + .05 * math.sin(5 * a) + (.06 if g else 0) * math.sin(9 * a)) * math.cos(a), (1.05 + .06 * math.sin(4 * a) + .05 * math.cos(3 * a)) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 72, endpoint=False)]
    slab(o, -.16, .1, m, .13); prim('torus', m, (0, -.19, 0), 1, (math.pi / 2, 0, 0), major_radius=.8, minor_radius=.06, major_segments=72); q = -.2
    if w == 'p':
        for x, z, r in ((0, .3, .3), (-.33, .16, .24), (.33, .16, .24), (-.18, .42, .2), (.2, .43, .2)): ball(m, (x, q, z), (r, .13, r))
        tube([(0, q, .1), (0, q, -.5)], .17, m, radii=[1, 1.2]); [ball(m, (s * .3, q, -.12), (.15, .09, .08), (0, s * .5, 0)) for s in (-1, 1)]
    elif w == 'k':      # くまの足あと
        ball(m, (0, q, -.2), (.36, .14, .29)); [ball(m, (x, q, z), (.14, .11, .17), (0, x * .6, 0)) for x, z in ((-.42, .1), (-.16, .33), (.16, .33), (.42, .1))]
    else:
        for j, n in enumerate((3, 2, 1)): [ball(m, (((i - (n - 1) / 2) * .32), q, .12 - j * .27), (.17, .13, .17)) for i in range(n)]
        tube([(0, q - .02, .2), (.03, q - .02, .5)], .05, m); [ball(m, (s * .26, q, .42), (.22, .09, .12), (0, -s * .4, 0)) for s in (-1, 1)]
    render('seal-' + w + ('g' if g else ''), 300, 300)
def stamp(w, v=0):
    P = PAL[w]; stage2(330, 400, 3.3); W, H = 2.9, 3.6; o = []; r = .1
    def edge(x0, z0, x1, z1, n):
        for i in range(n):
            for t in np.linspace(0, math.pi, 7):
                c = (i + .5) / n; d = Vector((x1 - x0, 0, z1 - z0)); L = d.length; d.normalize(); nx = Vector((-d.z, 0, d.x)); p = Vector((x0, 0, z0)) + d * (c * L - math.cos(t) * L / n * .3) + nx * (math.sin(t) * L / n * .3); o.append((p.x, p.z))
    edge(-W / 2, -H / 2, W / 2, -H / 2, 9); edge(W / 2, -H / 2, W / 2, H / 2, 11); edge(W / 2, H / 2, -W / 2, H / 2, 9); edge(-W / 2, H / 2, -W / 2, -H / 2, 11)
    flat(o, 0, mat('#fffaf0', None, .95, 4, .1), .06, .01); bg = (('#f7c7c4', '#ffdcd6') if w == 'p' else ('#cfe5f7', '#e6f3fc') if w == 'k' else ('#fbe0a8', '#fff0cc')) if v else P['bg']; flat(rr(2.35, 3.05, .12), -.05, felt(*bg), .05, .02)
    if v: [ball(yarn('#fffdf5'), (x, -.08, z), (.07, .04, .07)) for x, z in ((-.9, 1.2), (.9, 1.25), (-.95, -.2), (.98, .3), (-.4, 1.32), (.45, 1.35))]
    else: [leaf((s * .95, -1.0), 1.57 + s * .35, .75, mat('#5d9a55', '#94c573', .7, 2), -.08) for s in (-1, 1)]; daisy((-.88, -.12, 1.15), .17); daisy((.9, -.12, 1.1), .14, '#f6b9c0')
    relief({'p': 'pocha', 'b': 'budou', 'k': 'kuma'}[w] + ('_happy' if v else ''), 1.75, (0, -.12, -.82), .22); text('もり郵便', mat('#6b4730', None, .8), (0, -.12, -1.2), .36, .02, .008); render(f'stamp-{w}{v}', 330, 400)
def orn(w):
    """びんせんの左上のかざり。左上のかどから、右と下へのびる"""
    stage2(640, 460, 6.4); g = [mat('#4f8a45', '#8dbb5e', .7, 2), mat('#3c7550', '#6ba877', .7, 2), mat('#86a94c', '#bcd06e', .7, 2)]; X, Z = -2.45, 1.2
    for i, (a, l) in enumerate([(-.05, 2.1), (-.3, 1.6), (.2, 1.3), (-1.5, 2.1), (-1.15, 1.7), (-1.8, 1.2), (-.72, 1.5)]): leaf((X + .15, Z - .1), a, l, g[i % 3], -.04 * (i % 3))
    tube([(X + .3 + t * 3.9, -.05, Z + .15 + .16 * math.sin(t * 7)) for t in np.linspace(0, 1, 60)], .035, g[0])
    for t in (.52, .66, .8, .93): x = X + .3 + t * 3.9; z = Z + .15 + .16 * math.sin(t * 7); leaf((x, z), .9 if round(t * 100) % 4 else -.9, .5, g[round(t * 100) % 3], -.06)
    if w == 'p':
        floret((X + .1, -.45, Z), 1.35); floret((X + 1.15, -.4, Z + .12), .8, ('#5fa65a', '#93cf7e')); floret((X - .1, -.4, Z - 1.1), .75, ('#5fa65a', '#93cf7e')); daisy((X + .72, -.65, Z - .52), .34); daisy((X + 1.85, -.4, Z + .1), .24, '#fff3c4'); daisy((X + .25, -.4, Z - 1.75), .2); [ball(mat('#e2637a', '#f08a96', .4), (X + a, -.4, Z + b), .1) for a, b in ((2.45, .3), (2.62, .1), (4.2, .25))]
    elif w == 'k':
        donguri((X + .1, -.45, Z + .05), 2.0, .35); donguri((X + 1.05, -.4, Z + .25), 1.25, -.5, ('#c98f4a', '#e6b878')); donguri((X - .05, -.4, Z - 1.15), 1.15, .15, ('#a87238', '#cc9552')); daisy((X + .75, -.65, Z - .5), .32, '#cfe6fa'); daisy((X + 1.9, -.4, Z + .1), .24, '#fff3c4'); daisy((X + .3, -.4, Z - 1.75), .2, '#cfe6fa')
        [ball(mat('#ffffff', '#e4f1fb', .9, 2), (X + a, -.4, Z + b), r) for a, b, r in ((2.75, .1, .16), (2.95, .2, .2), (3.17, .1, .15), (4.0, .3, .12), (4.16, .37, .15), (4.32, .3, .11))]
    else:
        grape((X + .15, -.45, Z + .15), 1.35); grape((X + 1.35, -.35, Z + .2), .8, ('#8f73c4', '#bda6e6')); daisy((X + .85, -.6, Z - .5), .3, '#f3e9ff'); daisy((X + 2.1, -.4, Z + .16), .24, '#ffe3ea'); daisy((X - .15, -.4, Z - 1.6), .22, '#ffe3ea')
        tube([(X + 2.9 + (.05 + .035 * a) * math.cos(a), -.2, Z - .15 + (.05 + .035 * a) * math.sin(a)) for a in np.linspace(0, 9, 50)], .025, g[2]); [ball(mat('#7a5cb0', '#a78bd6', .35), (X + a, -.4, Z + b), .1) for a, b in ((3.55, .3), (3.75, .16), (4.2, .25))]
    render('orn-' + w, 640, 460)
def sea(k):
    """びんせんの右下に置く、季節の花たば"""
    stage2(440, 300, 4.4); g = mat('#4f8a45', '#8dbb5e', .7, 2); g2 = mat('#3c7550', '#6ba877', .7, 2)
    L = {'w': ('#2f6b4a', '#5a9a6c'), 'a': ('#c9622e', '#eba04a')}.get(k); lm = mat(*L, .7, 2) if L else g
    for a, l in ((3.0, 1.7), (2.6, 1.4), (3.4, 1.3), (.15, 1.2), (.6, 1.1), (1.6, 1.0), (2.1, 1.2)): leaf((.6, -.35), a, l, lm if round(l * 10) % 2 else (mat('#d9a13a', '#f0c867', .7, 2) if k == 'a' else g2), -.03)
    if k == 's': [daisy(p, r, c) for p, r, c in (((.55, -.45, -.3), .52, '#ffd3dc'), ((-.35, -.4, -.1), .38, '#ffe6ea'), ((1.3, -.4, .1), .34, '#ffc2cf'), ((-1.15, -.3, .1), .2, '#ffd3dc'), ((.4, -.35, .5), .26, '#fff0f2'))]
    if k == 'r': rnd = random.Random(4); [daisy((.5 + .8 * math.cos(i * 2.4) * (i / 22) ** .5, -.6 + .3 * (i / 22), -.1 + .62 * math.sin(i * 2.4) * (i / 22) ** .5), .22, rnd.choice(['#9db7ee', '#b9a7ea', '#c9d8fa', '#8fa6e2'])) for i in range(22)]; [ball(mat('#cfe8f5', None, .1), (x, -.5, z), .07) for x, z in ((-1.0, .25), (-.7, -.4), (1.6, .3))]
    if k == 'u':
        y = yarn('#f3bb3c'); [ball(y, (.5 + .62 * math.cos(a), -.4, -.15 + .62 * math.sin(a)), (.3, .08, .13), (0, -a, 0)) for a in np.arange(14) * 2 * math.pi / 14]; ball(mat('#6b4527', '#8c6038', .95, 12, .8), (.5, -.5, -.15), (.42, .16, .42)); daisy((-.55, -.4, .0), .3, '#bfe3ee'); daisy((1.5, -.35, .15), .24, '#fffaf0'); ball(y, (-1.2, -.3, .15), .11)
    if k == 'a':
        for x, z, s in ((.35, -.35, 1), (1.05, -.1, .85), (-.4, -.15, .7)): ball(mat('#b9803f', '#d6a25a', .4), (x, -.5, z), (.24 * s, .22 * s, .32 * s)); lathe([(0, 0), (.27, .02), (.29, .1), (.18, .24), (0, .27)], mat('#7a5233', '#94693f', .9, 14, .8), (x, -.5, z + .12 * s), s)
        [ball(mat('#cf4a4a', '#e2705f', .35), (x, -.4, z), .11) for x, z in ((-.95, .1), (-1.15, -.1), (1.55, .25))]
    if k == 'w':
        [ball(mat('#cf3f50', '#e2606a', .3), (x, -.5, z), .19) for x, z in ((.45, -.2), (.75, -.38), (.72, -.02))]; [ball(yarn('#fffdf7'), (x, -.35, z), r) for x, z, r in ((-.25, .05, .24), (1.4, .12, .2), (-1.05, -.15, .15), (.3, .5, .15))]
        for i in range(6): a = i * math.pi / 3 + .3; e = (1.0 + 0, 0); tube([(-.95, -.5, .62), (-.95 + .42 * math.cos(a), -.5, .62 + .42 * math.sin(a))], .035, yarn('#cfe6f2')); [tube([(-.95 + .27 * math.cos(a), -.5, .62 + .27 * math.sin(a)), (-.95 + .27 * math.cos(a) + .13 * math.cos(a + s), -.5, .62 + .27 * math.sin(a) + .13 * math.sin(a + s))], .028, yarn('#cfe6f2')) for s in (-.9, .9)]
    render('sea-' + k, 440, 300)
def post(on):
    """森のポスト。きのこの屋根に、毛糸のえり"""
    light(); e = None; w = wood('#7a5233', '#b98a58', 'z'); box(w, (0, .1, .55), (.34, .34, 1.1), bevel=.06); r = mat('#cf5560', '#df7078', .6, 3, .08); box(r, (0, 0, 1.75), (1.9, 1.3, 1.45), bevel=.2)
    box(mat('#4d2a24', None, .9), (0, -.63, 1.98), (1.2, .12, .24), bevel=.04); box(mat('#f7d58a', '#ffe6ac', .5), (0, -.68, 2.16), (1.36, .16, .1), bevel=.03); lathe([(1.36, 0), (1.42, .1), (1.2, .5), (.75, .82), (0, .98)], mat('#fff1d6', '#fff8e8', .8, 3, .1), (0, 0, 2.42)); lathe([(0, 0), (1.36, 0)], mat('#e8d3b0'), (0, 0, 2.42))
    [ball(mat('#cf5560', None, .8), (1.2 * k * math.sin(a), -1.2 * k * math.cos(a), 2.44 + z), (.17, .1, .15)) for a, k, z in ((-.9, 1.0, .3), (-.2, .95, .42), (.55, 1.02, .25), (.15, .55, .82), (-.6, .62, .75), (1.0, .82, .55))]
    [ball(yarn(['#fff1da', '#8fb573'][i % 2]), (-.9 + i * .2, -.66, 1.02), .13) for i in range(10)]
    floret((-.45, -.72, 1.42), .55); grape((.45, -.74, 1.62), .55)
    if on:
        n = set(lib.sc.collection.objects); box(mat('#fffaf0', None, .9), (0, 0, 0), (1.05, .05, .72), bevel=.02); tube([(-.5, -.05, .33), (0, -.05, -.02), (.5, -.05, .33)], .018, mat('#cdb48a')); ball(mat('#6d4fa3', None, .3), (0, -.06, -.03), (.12, .06, .12)); q = bpy.data.objects.new('e', None); lib.add(q)
        for o in set(lib.sc.collection.objects) - n - {q}: o.parent = q
        q.location = (.05, -.86, 2.14); q.rotation_euler = (.25, .1, 0)
    fl = mat('#f0b93a', '#f7cf63', .5); tube([(1.02, -.5, 1.2), (1.12, -.5, 1.2)], .1, fl); tube([(1.12, -.55, 1.2), (1.12, -.55, 2.0) if on else (1.12, -.55, .5)], .05, fl)
    slab([(1.1, 1.62), (1.55, 1.72), (1.45, 1.86), (1.55, 2.0), (1.1, 2.05)] if on else [(1.1, .5), (1.1, .9), (1.5, .85), (1.42, .7), (1.5, .55)][::-1], -.6, -.52, yarn('#f0b93a'), .03)
    cam(3.2, 3.9, 0, (3.9 / 2 - .35) / C); render('post-on' if on else 'post', 320, 390)
J = {f'env-{n}-{w}': (lambda f=f, w=w: f(w)) for n, f in (('in', env_in), ('front', env_front), ('flap', env_flap), ('flapin', env_flapin)) for w in 'pbk'}
J |= {'seal-p': lambda: seal('p'), 'seal-b': lambda: seal('b'), 'seal-pg': lambda: seal('p', True), 'seal-bg': lambda: seal('b', True), 'seal-k': lambda: seal('k'), 'seal-kg': lambda: seal('k', True), 'post': lambda: post(False), 'post-on': lambda: post(True)}
J |= {f'stamp-{w}{v}': (lambda w=w, v=v: stamp(w, v)) for w in 'pbk' for v in (0, 1)} | {'orn-p': lambda: orn('p'), 'orn-b': lambda: orn('b'), 'orn-k': lambda: orn('k')} | {f'sea-{k}': (lambda k=k: sea(k)) for k in 'wsrua'}
SIZEW = {'env': 760, 'seal': 170, 'stamp': 200, 'orn': 560, 'sea': 340, 'post': 200}
def out():
    d = os.path.join(HERE, '../../img/mail'); os.makedirs(d, exist_ok=True); t = 0
    for n in J:
        f = f'{OUT}/{n}.png'
        if not os.path.exists(f): continue
        i = Image.open(f).convert('RGBA')
        if not n.startswith('env'): i = i.crop(i.getchannel('A').point(lambda v: 255 * (v > 30)).getbbox())
        w = SIZEW[n.split('-')[0]]; i = i.resize((w, round(i.height * w / i.width)), Image.LANCZOS); i.save(f'{d}/{n}.webp', quality=84, method=6); t += os.path.getsize(f'{d}/{n}.webp'); print(n, i.size, os.path.getsize(f'{d}/{n}.webp') // 1024, 'KB')
    print('合計', t // 1024, 'KB')
if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['post!']: out(); sys.exit()
    part = [x for x in a if '/' in x]; i, n = map(int, part[0].split('/')) if part else (0, 1)
    for k in [k for k in J if 'all' in a or k in a][i::n]:
        try: J[k]()
        except Exception: import traceback; traceback.print_exc(); print('NG', k, flush=True)
