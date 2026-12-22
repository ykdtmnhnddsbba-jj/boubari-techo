# 看板・ボタン・吹き出し・小物。 python3 ui.py all  か  python3 ui.py sign frame …
import sys
import lib
from lib import *
def stage(w, h, W, e=2.55):
    """正面から見た台。W=絵のよこ幅ぶんの長さ"""
    reset(4, '#fff3df', .55); sun((.45, .75, -.72), e, '#fff0d2', 9); camera((0, -20, 0), (0, 0, 0), 50, ortho=W if w >= h else W * h / w)
def rr(w, h, r, n=10):
    P = []
    for cx, cz, a0 in ((w/2-r, h/2-r, 0), (-w/2+r, h/2-r, 1), (-w/2+r, -h/2+r, 2), (w/2-r, -h/2+r, 3)):
        P += [(cx + r * math.cos((a0 + i / n) * math.pi / 2), cz + r * math.sin((a0 + i / n) * math.pi / 2)) for i in range(n + 1)]
    return P
def slab(o, y0, y1, m, bev=.06):
    k = len(o); V = [(x, y0, z) for x, z in o] + [(x, y1, z) for x, z in o]
    d = mesh(V, [tuple(range(k)), tuple(range(2 * k - 1, k - 1, -1))] + [(i, i + k, (i + 1) % k + k, (i + 1) % k) for i in range(k)], m); q = obj(d)
    b = q.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 6; b.limit_method = 'ANGLE'; b.angle_limit = 1; return q
def even(o, step):
    """りんかくを、同じ長さで区切る"""
    P = [Vector((x, 0, z)) for x, z in o]; P.append(P[0]); L = [0]
    for i in range(1, len(P)): L.append(L[-1] + (P[i] - P[i-1]).length)
    n = max(4, round(L[-1] / step)); R = []; j = 0
    for i in range(n):
        t = L[-1] * i / n
        while L[j+1] < t: j += 1
        R.append(P[j].lerp(P[j+1], (t - L[j]) / max(1e-6, L[j+1] - L[j])))
    return R
def stitches(w, h, r, y, m, step=.24, th=.035, x0=0):
    """なみぬい。まっすぐな所は等間かく"""
    E = even(rr(w, h, r), step / 2)
    for i in range(0, len(E) - 1, 2):
        a, b = E[i], E[i+1]; c = (a + b) / 2; tube([(a.x, y + .03, a.z), (a.lerp(c, .5).x, y - .02, a.lerp(c, .5).z), (c.lerp(b, .5).x, y - .02, c.lerp(b, .5).z), (b.x, y + .03, b.z)], th, m, res=3)
def felt(c, c2): return mat(c, c2, .95, 5, .35, sheen=.4, bscale=60)
def pad(name, w, h, W, H, c, c2, st, r=.45, inset=.2, y=.16):
    stage(w, h, W); slab(rr(W - .16, H - .16, r), -y, y, felt(c, c2), .11); stitches(W - .16 - inset * 2, H - .16 - inset * 2, max(.1, r - inset * .7), -y, yarn(st)); render(name, w, h)
def btn_go(): pad('btn-go', 540, 210, 5.4, 2.1, '#c13d58', '#cb4a64', '#ffe9cf', .55)
def bub_cream(): pad('bub-cream', 420, 420, 4.2, 4.2, '#fdeecb', '#fff4dc', '#d9a05c', .55, .17)
def bub_mint(): pad('bub-mint', 420, 420, 4.2, 4.2, '#cfe6c0', '#dceecd', '#7ea564', .55, .17)
def tail(name, c, c2):
    stage(140, 140, 1.4); slab([(.75, .42), (.3, .30), (-.05, .1), (-.42, -.22), (-.48, -.32), (-.38, -.36), (.1, -.33), (.75, -.36)], -.13, .13, felt(c, c2), .08); render(name, 140, 140)
def tail_cream(): tail('tail-cream', '#fdeecb', '#fff4dc')
def tail_mint(): tail('tail-mint', '#cfe6c0', '#dceecd')
def plank(name, w, h, W, H, c, c2, dark):
    stage(w, h, W); o = rr(W - .2, H - .2, .3); slab([(x * 1.012, z * 1.03) for x, z in o], -.1, .16, wood(dark, dark), .08); slab(rr(W - .36, H - .36, .24), -.2, .1, wood(c, c2), .07); render(name, w, h)
def btn_wood(): plank('btn-wood', 540, 210, 5.4, 2.1, '#dcb886', '#f0d5a8', '#8d6440')
def btn_dark(): plank('btn-dark', 540, 210, 5.4, 2.1, '#7a5438', '#94694a', '#4d3322')
def btn_sun(): plank('btn-sun', 540, 210, 5.4, 2.1, '#f2c463', '#ffdf92', '#a86b2e')
def frame():
    """紙のふちどり。まん中3つ分が、ちょうど4回よりになる"""
    stage(600, 600, 6); E = even(rr(5.4, 5.4, .786, 24), .03); cord(E, .15, ['#c98f5a', '#f1dcb4'], 4/3, True); render('frame', 600, 600)
def leaf(p, a, s, m, y=0):
    V = []; F = []
    for i in range(9):
        t = i / 8; w = .3 * math.sin(math.pi * t ** .8) + .004; bend = .12 * t * t
        for u in (-1, 0, 1): X = t; Z = u * w + bend; V.append((p[0] + s * (X * math.cos(a) - Z * math.sin(a)), y - .10 * s * math.sin(math.pi * t) + abs(u) * .09 * s, p[1] + s * (X * math.sin(a) + Z * math.cos(a))))
        if i: b = i * 3; F += [(b-3, b-2, b+1, b), (b-2, b-1, b+2, b+1)]
    q = obj(mesh(V, F, m, True)); z = q.modifiers.new('s', 'SOLIDIFY'); z.thickness = .025; tube([(p[0] + s * t * math.cos(a) - s * .12 * t * t * math.sin(a), y - .10 * s * math.sin(math.pi * t) - .02, p[1] + s * t * math.sin(a) + s * .12 * t * t * math.cos(a)) for t in np.linspace(0, .93, 8)], .018 * s, mat('#d9e8a4'))
def sprig():
    """紙のかどの、葉っぱと実とボタン"""
    stage(420, 420, 4.2); g = [mat('#4f8a45', '#8dbb5e', .7, 2), mat('#3c7550', '#6ba877', .7, 2), mat('#86a94c', '#bcd06e', .7, 2)]
    for i, (a, l) in enumerate([(-.05, 1.9), (-.35, 1.5), (.28, 1.25), (-1.52, 1.9), (-1.2, 1.5), (-1.85, 1.25), (-.78, 1.55)]): leaf((-1.15, 1.15), a, l, g[i % 3], -.04 * (i % 3))
    for x, z, r in [(-.7, 1.42, .17), (-.42, 1.15, .14), (-1.45, .62, .17), (-1.2, .35, .14)]: ball(mat('#c23a4e', '#dc5a63', .3), (x, -.35, z), r); ball(mat('#6b2a30'), (x + .04, -.35 - r * .95, z - .02), r * .2)
    flower_big((-1.12, 1.12), .62); render('sprig', 420, 420)
def flower_big(p, s):
    """かぎ針の花モチーフ"""
    x, z = p
    for k in range(6):
        a = k * 1.047 + .3
        for j, rr0 in enumerate((.5, .36, .22)): tube([(x + s * (math.cos(a) * (.62) + math.cos(b) * rr0 * .8), -.42 - .05 * j, z + s * (math.sin(a) * .62 + math.sin(b) * rr0 * .8)) for b in np.linspace(0, 6.28, 20)], .1 * s, yarn('#fff3e2' if j < 2 else '#ffdfd8'), True)
    for j, q in enumerate((.32, .2, .06)): tube([(x + s * q * math.cos(b), -.6 - .05 * j, z + s * q * math.sin(b)) for b in np.linspace(0, 6.28, 22)], .1 * s, yarn('#eeb044'), True)
def sign():
    """題字の看板"""
    stage(1200, 560, 12); m = wood('#a87749', '#d3a673'); d = wood('#6d4930', '#8c6443')
    slab([(x + .06 * math.sin(z * 5), z + .07 * math.sin(x * 1.7)) for x, z in even2(rr(10.6, 3.1, .5), .25)], -.15, .3, d, .12)
    slab([(x + .05 * math.sin(z * 5), z + .06 * math.sin(x * 1.7)) for x, z in even2(rr(10.1, 2.65, .4), .25)], -.32, .1, m, .1)
    text('あみ図の森', yarn('#fff4dd'), (0, -.42, 0), 2.05, .12, .035); 
    for s in (-1, 1): cord([(s * 4.1, .0 - .3 * (i < 4), 1.25 + i * .13) for i in range(14)], .1, ['#caa06a', '#ecd6ab'], 2)
    g = [mat('#4f8a45', '#8dbb5e', .7, 2), mat('#3c7550', '#6ba877', .7, 2), mat('#86a94c', '#bcd06e', .7, 2)]
    for i, (a, l) in enumerate([(.1, 1.2), (.7, 1.1), (1.5, 1.0), (2.4, 1.15), (3.3, 1.0), (-.6, 1.0), (-1.4, .9), (4.0, .9)]): leaf((-4.75, -1.1), a, l, g[i % 3], -.35); leaf((4.8, 1.0), a + 3.1, l * .85, g[(i + 1) % 3], -.35)
    n = set(lib.sc.collection.objects); flower_big((-4.75, -1.1), .75); flower_big((4.8, 1.0), .6); [setattr(o, 'location', (0, -.2, 0)) for o in set(lib.sc.collection.objects) - n]
    for x, z, r in [(-3.85, -1.45, .17), (-3.6, -1.25, .13), (4.1, 1.4, .15)]: ball(mat('#c23a4e', '#dc5a63', .3), (x, -.6, z), r)
    render('sign', 1200, 560)
def even2(o, st): return [(p.x, p.z) for p in even(o, st)]
def prop(name, f):
    reset(4, '#fff3df', .6); sun((.5, .75, -.8), 3.6, '#ffeccb', 8); camera((0, -9, 2.6), (0, 0, .82), 78); f(); render(name, 440, 440)
def needle(a, b, c='#e2bd82', cap='#c94f64', r=.045): tube([a, Vector(a).lerp(Vector(b), .9), b], r, wood(c, '#f0d6a4', 'z'), radii=[1, 1, .25]); ball(mat(cap, None, .4), a, r * 2.3)
def _s1(): yarnball((0, 0, .8), .8, '#cf5a6e', seed=2); yarnball((-.95, -.35, .36), .36, '#eec05c', seed=5); needle((.85, -.2, 1.95), (-.5, -.35, .7)); needle((-.75, .1, 1.9), (.4, -.5, .75), cap='#4f9a98')
def _s2():
    w = wood('#7d5739', '#ab8055', 'z'); tube([(0, .1, 0), (.03, .1, 1), (0, .1, 1.95)], .1, w)
    for z, s, c in ((1.5, -1, '#d9ab70'), (.95, 1, '#e6c48e')):
        o = [(-.75, -.2), (.55, -.2), (.85, 0), (.55, .2), (-.75, .2)]; q = slab([(x * s, y) for x, y in o][::s], -.1, .02, wood(c, '#f0d6a4'), .03); q.location = (.05 * s, -.02, z)
        a = tube([(-.45 * s, -.13, z), (.42 * s, -.13, z)], .035, yarn('#c13d58')); tube([(.2 * s, -.13, z + .12), (.44 * s, -.13, z), (.2 * s, -.13, z - .12)], .035, yarn('#c13d58'))
    mushroom((-.6, -.1, 0), .55); mushroom((.55, -.25, 0), .36, '#d98a3c', '#f0b964', seed=3); blades(scatter(420, (-.85, .85), (-.4, .4), lambda x, y: 0 * x, lambda x, y: 0 * x + 1), .28, mat('#5f9440', '#b5d765', .8, 1.2, trans=.4), .018)
def _sw(c, back, cap):
    f = lambda u, v: ((( u - .5) * 1.75, -.06 * math.sin(u * 3.1) - .1 * (1 - v), .12 + v * 1.35), Vector((0, 1 if back else -1, 0)))
    knit(f, 9, 9, .056, yarn(c), wrap=False); box(yarn(c), (0, .02 if not back else .0, .8), (1.6, .03, 1.2))
    for i in range(9): x = (i + .5 - 4.5) * 1.75 / 9; tube([(x - .06, -.08, 1.42), (x - .05, -.2, 1.62), (x, -.1, 1.72), (x + .05, .06, 1.62), (x + .06, 0, 1.42)], .05, yarn(c))
    needle((1.25, -.06, 1.6), (-1.2, -.06, 1.58), cap=cap, r=.055); tube([(.86 + .16 * math.sin(t * 6) * t ** .5 + .1 * t, -.1 - .4 * t, 1.42 - 1.36 * t) for t in np.linspace(0, 1, 40)], .05, yarn(c))
def _s3(): _sw('#e8a13f', False, '#c94f64')
def _s4(): _sw('#4f9a98', True, '#e8a13f')
def _s5():
    w = [yarn('#b98350'), yarn('#d6a971')]
    lathe([(0, 0), (.72, 0), (.88, .7), (.8, .7), (.66, .08), (0, .08)], mat('#8d6239'))
    for j in range(8): tube([((.76 + .14 * j / 7 + .035 * (-1) ** (i + j)) * math.cos(i / 32 * 6.283), (.76 + .14 * j / 7 + .035 * (-1) ** (i + j)) * math.sin(i / 32 * 6.283), .06 + j * .09) for i in range(32)], .055, w[j % 2], True)
    tube([(.88 * math.cos(a), .0, .7 + .95 * math.sin(a)) for a in np.linspace(0, 3.14, 24)], .06, w[0]); yarnball((-.36, -.1, .9), .4, '#cf5a6e', tail=False); yarnball((.36, -.2, .86), .36, '#4f9a98', tail=False, seed=4); yarnball((.05, .3, 1.0), .38, '#eec05c', tail=False, seed=7); needle((.6, .1, 1.95), (.1, -.1, .9)); needle((.25, .15, 2.0), (.3, -.1, .9), cap='#4f9a98')
def stops(): [prop(f'stop{i+1}', f) for i, f in enumerate((_s1, _s2, _s3, _s4, _s5))]
def peg():
    stage(120, 200, 1.2); w = wood('#d3a468', '#eecb95', 'z')
    slab([(-.2, .8), (-.03, .8), (-.03, -.72), (-.14, -.8), (-.24, -.6)], -.12, .12, w, .04); slab([(.24, -.6), (.14, -.8), (.03, -.72), (.03, .8), (.2, .8)], -.12, .12, w, .04)
    tube([(-.24, -.14, .2), (.24, -.14, .2)], .04, mat('#b9b4a8', None, .3, metal=1)); render('peg', 120, 200)
def beads():
    stage(96, 96, 2.3); yarnball((0, 0, 0), 1, '#cf5a6e', tail=False); render('bead-on', 96, 96)
    stage(96, 96, 2.3); lathe([(.3, -.3), (.8, -.35), (1, 0), (.8, .35), (.3, .3), (.22, 0), (.3, -.3)], wood('#c79b66', '#e8c994'), r=(math.pi / 2, 0, 0)); render('bead-off', 96, 96)
def medals():
    for n, c, c2 in (('medal', '#d9b07a', '#f1d6a8'), ('medal-ok', '#4d8a55', '#5f9c66')):
        stage(180, 180, 1.8); o = [(.78 * math.cos(a), .78 * math.sin(a)) for a in np.linspace(0, 6.283, 48, endpoint=False)]
        if n == 'medal': slab(o, -.1, .12, wood('#7d5739', '#95693f'), .06); slab([(x * .85, z * .85) for x, z in o], -.16, .1, mat(c, c2, .8, 2.5, .1), .04)
        else:
            slab(o, -.14, .14, felt(c, c2), .1); [tube([(.6 * math.cos(a), -.13, .6 * math.sin(a)), (.6 * math.cos(a + .1), -.18, .6 * math.sin(a + .1)), (.6 * math.cos(a + .2), -.13, .6 * math.sin(a + .2))], .03, yarn('#fff3dd')) for a in np.linspace(0, 6.283, 16, endpoint=False)]; tube([(-.3, -.2, .0), (-.08, -.22, -.24), (.33, -.2, .25)], .075, yarn('#fff3dd'))
        render(n, 180, 180)
ALL = [sign, frame, sprig, btn_go, btn_wood, btn_dark, btn_sun, bub_cream, bub_mint, tail_cream, tail_mint, stops, peg, beads, medals]
if __name__ == '__main__':
    for f in ALL:
        if 'all' in sys.argv or f.__name__.replace('_', '-') in sys.argv: f()
