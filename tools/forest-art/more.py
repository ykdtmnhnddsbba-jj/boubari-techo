# お店の品ぞろえ、その2。着る物（めがね・せなか・手に持つ物もある）、模様のラグ・かべ紙・ゆか、お正月の物。
#  python3 more.py wr-catear rug-aran wall-aran …   作り方と書き出しは room.py と同じ
from room import *
import room as R0
from room import _bloom, _muff, _cap, _mitt, _ribbon, _bdg
TAU = 2 * math.pi
def ball(m, p, s=1, r=(0, 0, 0)):
    """room.py の ball と同じ形。形を使い回すので、たくさん置いても速い"""
    n = 'bl' + m.name; d = bpy.data.meshes.get(n)
    if not d: o = prim('uv_sphere', m, (0, 0, 0), 1, segments=32, ring_count=18, radius=1); d = o.data; d.name = n; bpy.data.objects.remove(o)
    return obj(d, p, s, r)
def ring(n, a0=0.): return [a0 + TAU * i / n for i in range(n)]
def star(n, r1, r2, c=(0, 0), a0=math.pi / 2): return [(c[0] + q * math.cos(a), c[1] + q * math.sin(a)) for i in range(2 * n) for a, q in ((a0 + i * math.pi / n, r1 if i % 2 == 0 else r2),)]
def disc(r, c=(0, 0), n=40, k=1.): return [(c[0] + r * math.cos(a), c[1] + r * k * math.sin(a)) for a in ring(n)]
def cw(o):
    """slab の表がこちらを向くように、回る向きをそろえる"""
    s = sum(o[i][0] * o[(i + 1) % len(o)][1] - o[(i + 1) % len(o)][0] * o[i][1] for i in range(len(o))); return o if s > 0 else o[::-1]
def plate(o, y0, y1, m, b=.06): return slab(cw(o), y0, y1, m, b)
def pompom(p, r, c, n=150, seed=1):
    g = np.random.default_rng(seed); m = yarn(c); ball(m, p, r * .72)
    for _ in range(n): d = Vector(g.normal(size=3)).normalized(); tube([Vector(p) + d * r * .5, Vector(p) + d * r * g.uniform(.95, 1.12)], r * .085, m, res=1)
def heart(s=1., c=(0, 0), n=48): return [(c[0] + s * .0605 * 16 * math.sin(t) ** 3, c[1] + s * .0605 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))) for t in ring(n)]
def dome(rx=1.18, rz=1.25, ry=1.0, top=1.45): return lambda u, v: (rx * math.cos(v * top) * math.sin((u - .5) * 3.1), -ry * math.cos(v * top) * math.cos((u - .5) * 3.1), rz * math.sin(v * top))
def brim(rx, z0, z1, ry=1.1): return lambda u, v: (rx * math.sin((u - .5) * 3.1), -ry * math.cos((u - .5) * 3.1), z0 + v * (z1 - z0))
def hatbase(c, rib, col=None, cs=None, rx=1.18, rz=1.25, nu=22, nv=13, ribbed=True):
    M = [yarn(x) for x in (cs or [c])]; lathe([(rx * .94, -.1), (rx * .9, .4 * rz / 1.25), (rx * .68, .85 * rz / 1.25), (rx * .34, 1.15 * rz / 1.25), (0, 1.22 * rz / 1.25)], M[0], n=40)
    knitted(dome(rx, rz), nu, nv, M, col or (lambda i, j: 0), .075)
    if rib: knitted(brim(rx + .12, -.34, .16), 26, 4, [yarn(rib)], r=.08, rib=ribbed); lathe([(0, -.32), (rx + .02, -.32), (rx + .02, .12), (0, .12)], yarn(rib), n=40)
# ---- あたま ----
def h_catear():
    hatbase('#8e8a96', '#fff3df')
    for s in (-1, 1): plate(soft([(s * .42, .82), (s * 1.12, .42), (s * 1.12, 1.62)], 6), -.32, .1, yarn('#8e8a96'), .14); plate(soft([(s * .64, .9), (s * .98, .7), (s * .99, 1.32)], 6), -.42, -.25, yarn('#f2a6b0'), .06)
def h_bunny():
    w, p = yarn('#fffaf0'), yarn('#f5b3bd'); tube([(1.3 * math.cos(a), -.2, .95 * math.sin(a) - .75) for a in np.linspace(.12, math.pi - .12, 40)], .12, yarn('#f2a6b0'))
    for s in (-1, 1):
        up = [(s * (.5 + .16 * t), .05 + 1.5 * t) for t in np.linspace(0, 1, 16)]; P = up if s < 0 else up[:9] + [(.58 + .52 * math.sin(a), .8 + .5 - .5 * (1 - math.cos(a)) * 1.0) if a < 0 else (.6 + .55 * (1 - math.cos(a)), .85 + .42 * math.sin(a)) for a in np.linspace(.15, 2.75, 14)]
        q = np.linspace(0, 1, len(P)); rad = .33 * np.sin(np.pi * (q * .86 + .12)) ** .6; tube([(x, 0, z) for x, z in P], 1, w, radii=rad, res=6); tube([(x, -.2, z) for x, z in P[2:-2]], 1, p, radii=(rad * .62)[2:-2], res=6)
def h_straw():
    s1, s2 = '#e3bd73', '#f1d596'
    for i in range(9): r = 1.05 + i * .085; tube([(r * math.cos(a), .42 * r * math.sin(a), -.42 - .02 * i) for a in ring(80)], .062, yarn(s1 if i % 2 else s2), True)
    for i in range(12): v = i / 11 * 1.45; r = .98 * math.cos(v) ** .6; tube([(r * math.cos(a), .75 * r * math.sin(a), -.36 + .95 * math.sin(v)) for a in ring(60)], .062, yarn(s2 if i % 2 else s1), True)
    lathe([(0, -.4), (.95, -.36), (.88, .1), (.5, .5), (0, .56)], yarn(s1), s=(1, .74, 1), n=40); [tube([(1.02 * math.sin(a), -.8 * math.cos(a), z) for a in np.linspace(-1.6, 1.6, 40)], .09, yarn('#d9546c')) for z in (-.24, -.1)]; _bloom((.62, -.86, -.12), '#fff3df', .36); _bloom((.98, -.7, -.2), '#f2a6b0', .25)
def h_mush():
    r = mat('#d2453f', '#e2675a', .6, 3, .15, sheen=.4); lathe([(0, -.5), (1.3, -.5), (1.52, -.36), (1.5, -.1), (1.28, .38), (.8, .82), (.3, 1.0), (0, 1.03)], r, n=56); lathe([(0, -.55), (1.25, -.52), (1.45, -.42)], yarn('#fff3df'), n=50)
    for a, t, q in ((-1.57, .55, .24), (-2.35, .85, .2), (-.8, .85, .21), (-1.2, 1.2, .16), (-2.0, 1.2, .17), (-2.75, 1.15, .13), (-.38, 1.15, .13), (-1.5, .12, .16)): R = 1.45 * math.sin(t); ball(yarn('#fff6e4'), (R * math.cos(a), R * math.sin(a), -.38 + 1.36 * math.cos(t)), (q, .1, q))
def h_frog():
    hatbase('#7fb35a', '#a9d07e')
    for s in (-1, 1): ball(yarn('#7fb35a'), (s * .62, -.35, 1.12), .4); ball(mat('#fffdf6', None, .5), (s * .62, -.62, 1.16), (.27, .18, .27)); ball(mat('#2c1c14', None, .15), (s * .6, -.8, 1.16), .13); ball(mat('#ffffff', None, .3, emit=.6), (s * .6 - .05, -.92, 1.22), .035); ball(mat('#f2a6a0', None, .9), (s * .82, -.98, .5), (.16, .05, .1))
    tube([(.36 * math.sin(a), -1.05, .5 - .16 * math.cos(a)) for a in np.linspace(-1.3, 1.3, 20)], .035, mat('#4c6b34'))
def h_berry():
    M = [yarn('#dc4257')]; o = lambda u, v: (1.22 * math.cos(v * 1.5) ** .75 * math.sin((u - .5) * 3.1), -1.0 * math.cos(v * 1.5) ** .75 * math.cos((u - .5) * 3.1), -.35 + 1.5 * math.sin(v * 1.5)); lathe([(0, -.36), (1.12, -.34), (1.08, .2), (.8, .72), (.4, 1.0), (0, 1.1)], M[0], n=40); knitted(o, 22, 14, M, r=.08)
    for j in range(4):
        for i in range(6 - j % 2):
            u = (i + .5 + .5 * (j % 2)) / 6; x, y, z = o(.08 + u * .84, .1 + j * .2); ball(mat('#ffe39a', None, .5), (x * 1.06, y * 1.08 - .04, z), (.05, .04, .085))
    g = mat('#5f9a45', '#8dbb5e', .8, 3, .2); [leaf((0, 1.1), a, .68, g, -.35 - .12 * (k % 2)) for k, a in enumerate((-.35, -1.0, -1.57, -2.14, -2.8))]; tube([(0, -.2, 1.05), (.03, -.2, 1.3), (.16, -.2, 1.48)], .07, g)
def h_aran():
    c = '#f3e6cc'; hatbase(c, c, rz=1.3); f = dome(1.27, 1.36, 1.1); hi = yarn('#fff6e2')
    for u0 in (.26, .5, .74):
        for k in range(2): tube([Vector(f(u0 + .034 * math.sin(v * 15 + k * math.pi), v)) + Vector((0, -.05 * math.cos(v * 15 + k * math.pi), 0)) for v in np.linspace(.08, .88, 60)], .088, hi)
    for u0 in (.38, .62): [ball(hi, f(u0, v), .085) for v in (.16, .32, .48, .64)]
    pompom((0, -.05, 1.62), .42, '#fff6e2')
def h_kerchief():
    m = mat('#e9737c', None, .95, 3, .2, sheen=.4, bscale=50); o = lambda u, v: (1.25 * math.cos(v * 1.55) ** .8 * math.sin((u - .5) * 3.1), -1.02 * math.cos(v * 1.55) ** .8 * math.cos((u - .5) * 3.1), -.25 + .95 * math.sin(v * 1.55)); V = [o(i / 30, j / 14) for j in range(15) for i in range(31)]; obj(mesh(V, [(j * 31 + i, j * 31 + i + 1, (j + 1) * 31 + i + 1, (j + 1) * 31 + i) for j in range(14) for i in range(30)], m, True))
    for j in range(4):
        for i in range(7 - j % 2): p = o((i + .7 + .5 * (j % 2)) / 7.4, .1 + j * .22); ball(mat('#fff6e4', None, .9), Vector(p) * 1.005, (.095, .06, .095))
    tube([o(u, 0) for u in np.linspace(0, 1, 40)], .06, yarn('#fff3df'))
    for s in (-1, 1): plate(soft([(s * 1.15, -.2), (s * 1.75, .12), (s * 1.8, -.25), (s * 1.5, -.42)], 5), -.15, .05, m, .06)
def h_clover():
    g = mat('#5f9f4a', '#8cc266', .8, 3, .2, sheen=.4)
    for a in ring(4, math.pi / 4): plate([(math.cos(a) * .52 + (x * math.sin(a) + z * math.cos(a)) * .56, .15 + math.sin(a) * .52 + (-x * math.cos(a) + z * math.sin(a)) * .56) for x, z in heart(.8)], -.28, 0, g, .1); tube([(math.cos(a) * .12, -.3, .15 + math.sin(a) * .12), (math.cos(a) * .72, -.3, .15 + math.sin(a) * .72)], .03, mat('#cfe6a4'))
    tube([(0, -.1, .1), (.12, -.1, -.6), (.38, -.1, -1.05)], .075, g); ball(mat('#eaf6ff', '#ffffff', .05), (-.42, -.34, .62), .09)
def h_pomhair():
    for s, c in ((-1, '#f2a6b0'), (1, '#f7d27a')): pompom((s * 1.75, -.2, 0), .58, c, 260, 2 + s); tube([(s * 1.75 + .3 * math.cos(a), -.45, -.52 + .1 * math.sin(a)) for a in ring(20)], .06, yarn('#8fc3cf'), True)
def h_flake():
    m = mat('#cfeaf6', '#ffffff', .25, 3, emit=.15)
    for a in ring(6, math.pi / 6):
        d = Vector((math.cos(a), 0, math.sin(a))); tube([(0, -.1, 0), d * 1.1 + Vector((0, -.1, 0))], .085, m); ball(m, d * 1.12 + Vector((0, -.1, 0)), .13)
        for q, l in ((.55, .36), (.82, .24)): [tube([d * q + Vector((0, -.1, 0)), d * q + Vector((math.cos(a + s) * l, -.1, math.sin(a + s) * l))], .06, m) for s in (-.95, .95)]
    ball(mat('#8fcbe6', '#c9ebf7', .1), (0, -.2, 0), .22)
def h_wizard():
    m = mat('#5a4a94', '#7462b4', .95, 3, .25, sheen=.4, bscale=40); P = [(0, -.4), (0, .1), (.03, .6), (.14, 1.05), (.42, 1.4), (.85, 1.5)]; tube([(x, 0, z) for x, z in soft([(0, -.8)] + P + [(1.2, 1.35)], 8)[8:48]], 1, m, radii=list(np.interp(np.linspace(0, 5, 40), range(6), [.98, .78, .56, .36, .2, .05])), res=8); lathe([(0, -.52), (1.65, -.52), (1.72, -.45), (1.62, -.38), (.9, -.36), (0, -.36)], m, s=(1, .5, 1), n=60)
    tube([(.96 * math.sin(a), -.96 * math.cos(a), -.22) for a in np.linspace(-1.55, 1.55, 40)], .1, yarn('#f3c04c')); g = mat('#ffe08a', '#fff0b4', .4, emit=.3); [obj(plate(star(5, r, r * .48, (x, z)), -y - .06, -y + .06, g, .03).data) for x, z, r, y in ((.0, .3, .2, .82), (-.42, .02, .12, .82), (.36, .75, .12, .5), (.5, .02, .1, .8))]
def h_muffs():
    tube([(1.62 * math.cos(a), 0, 1.25 * math.sin(a) - .35) for a in np.linspace(0.05, math.pi - .05, 50)], .1, yarn('#c9404c')); [pompom((s * 1.62, -.15, -.45), .62, '#fff3df', 300, 5 + s) for s in (-1, 1)]
def h_night():
    cs = ['#8fa8d8', '#fff3df']; P = [(0, -.3), (.05, .3), (.25, .8), (.7, 1.05), (1.2, .8), (1.5, .25)]; Q = soft([(0, -.8)] + P + [(1.6, -.2)], 9)[9:54]; Rr = np.interp(np.linspace(0, 5, 45), range(6), [1.05, .92, .68, .44, .27, .13])
    for i in range(0, 45): a, b = Q[max(0, i - 1)], Q[min(44, i + 1)]; t = Vector((b[0] - a[0], 0, b[1] - a[1])).normalized(); n = Vector((t.z, 0, -t.x)); tube([Vector((Q[i][0], 0, Q[i][1])) + n * Rr[i] * math.cos(q) + Vector((0, -Rr[i] * .9 * math.sin(q), 0)) for q in ring(36)], .062, yarn(cs[i // 4 % 2]), True)
    pompom((1.55, -.1, -.02), .34, '#f7d27a'); knitted(brim(1.18, -.52, -.12, 1.0), 24, 3, [yarn('#fff3df')], r=.085, rib=True)
def h_leafband():
    g = [mat('#4f8a45', '#8dbb5e', .7, 2), mat('#3c7550', '#6ba877', .7, 2), mat('#86a94c', '#bcd06e', .7, 2)]; arc = lambda a: (1.6 * math.cos(a), .95 * math.sin(a) - .45); tube([(arc(a)[0], -.1, arc(a)[1]) for a in np.linspace(.3, math.pi - .3, 40)], .07, wood('#7a5033', '#96683f'))
    for i, a in enumerate(np.linspace(.35, math.pi - .35, 13)): q = a + math.pi / 2 * (1 if a < math.pi / 2 else -1); leaf(arc(a), q + (.7 if i % 2 else -.7), .55, g[i % 3], -.15 - .05 * (i % 2))
    [ball(mat('#c23a4e', '#dc5a63', .25), (arc(a)[0], -.34, arc(a)[1] + d), .12) for a, d in ((1.35, .04), (1.6, .14), (1.82, 0), (.75, .05), (2.4, .05))]
def h_sprout():
    g = mat('#6fae4c', '#a5d46f', .7, 2, .1); tube([(0, 0, -.9), (.03, 0, -.3), (0, 0, .15)], .085, g); leaf((0, .1), .55, 1.25, g, -.05); leaf((0, .1), math.pi - .6, 1.05, g, -.1)
def h_kanzashi():      # お正月。つまみ細工の花
    def tsumami(c, r, cs, n=8):
        for i, a in enumerate(ring(n, .2)): m = mat(cs[i % len(cs)], None, .85, 3, .15, sheen=.4); ball(m, (c[0] + r * .6 * math.cos(a), -.12 - .03 * (i % 2), c[1] + r * .6 * math.sin(a)), (r * .46, .17, r * .27), (0, -a, 0))
        ball(mat('#f3c955', '#ffe39a', .25, metal=.4), (c[0], -.34, c[1]), r * .2)
    tsumami((-.1, .25), .85, ['#d8404f', '#ef7681']); tsumami((.78, -.2), .55, ['#fff3df', '#f7b7c0']); tsumami((-.85, -.3), .45, ['#f3c04c', '#fbe0a0'], 6)
    for k in range(4): [ball(mat(['#fff3df', '#ef7681'][j % 2], None, .7), (.5 + k * .2, -.2, -.78 - j * .2 - .07 * k), .085) for j in range(5 - k % 2)]; tube([(.5 + k * .2, -.15, -.4), (.5 + k * .2, -.15, -1.5 - .07 * k)], .018, yarn('#d8404f'))
def h_mochi():         # お正月。かがみもちのぼうし
    w = mat('#fbf5e8', '#fffdf6', .8, 2, .08, sheen=.4); ball(w, (0, 0, -.12), (1.25, 1.0, .5)); ball(w, (0, -.02, .56), (.88, .8, .4)); ball(mat('#ee8f2f', '#f7a94c', .5, 20, .15), (0, -.05, 1.12), (.42, .42, .36)); leaf((.04, 1.42), .5, .62, mat('#4f8a45', '#8dbb5e'), -.15); tube([(0, -.05, 1.4), (0, -.05, 1.55)], .04, wood('#6b4a33', '#8a6242')); [plate([(s * .05, .2), (s * .42, .42), (s * .46, .02)], -1.02, -.9, mat('#d8404f', None, .9), .04) for s in (-1, 1)]; ball(mat('#d8404f', None, .9), (0, -1.0, .2), .1)
def h_sheep():         # お正月。2027年は、ひつじ年
    g = np.random.default_rng(4); w = yarn('#fff8ea'); ball(w, (0, 0, .3), (1.0, .8, .75))
    for i in range(70): q = 1 - 1.35 * (i + .5) / 70; a = i * 2.4; s = math.sqrt(max(0, 1 - q * q)); p = (1.12 * s * math.cos(a), -.9 * abs(s * math.sin(a)), .28 + .82 * q); tube([(p[0] + .15 * (1 - t / 14) * math.cos(t), p[1] - .08 - .004 * t, p[2] + .15 * (1 - t / 14) * math.sin(t)) for t in np.linspace(0, 11, 26)], .062, w)
    for s in (-1, 1): h = mat('#c99a62', '#e3bf8c', .7, 6, .3); tube([(s * (1.02 + .36 * (1 - t / 9) * math.cos(t) - .1), -.35 - .03 * t, .5 + .4 * (1 - t / 9) * math.sin(t)) for t in np.linspace(1.6, 7.4, 40)], .15, h, radii=np.linspace(1.15, .35, 40)); leaf((s * 1.0, -.1), -.35 if s > 0 else math.pi + .35, .6, yarn('#f0c9b0'), -.2)
# ---- くび ----
def n_snood():
    g = np.random.default_rng(3); m = [yarn(c) for c in ('#f0e2ea', '#fff6fa', '#e4cfdd')]; pt = lambda a, k: (1.55 * math.cos(a), -.72 * math.sin(a), -.12 - .3 * math.sin(a) + k)
    tube([pt(a, .05) for a in np.linspace(.0, math.pi, 40)], .34, m[0])
    for i in range(150): a = g.uniform(.02, math.pi - .02); b = g.uniform(-1.9, 1.9); x, y, z = pt(a, .05); ball(m[i % 3], (x, y - .33 * math.cos(b), z + .36 * math.sin(b)), g.uniform(.1, .16))
def n_nordic():
    P = ['...#...', '.#.#.#.', '..###..', '###.###', '..###..', '.#.#.#.', '...#...', '.......']; M = [yarn('#3f5f8a'), yarn('#fff3df')]; y0 = lambda x: -.75 * math.sqrt(max(0, 1 - (x / 1.62) ** 2))
    band = lambda u, v: ((u * 2 - 1) * 1.5, y0((u * 2 - 1) * 1.5) - .16 * math.sin(math.pi * v), .12 - .34 * (1 - (u * 2 - 1) ** 2) + (v - .5) * .66); knitted(band, 32, 7, M, lambda i, j: P[i % 8][j] == '#', .06); tube([(x, y0(x) + .12, .12 - .34 * (1 - (x / 1.5) ** 2)) for x in np.linspace(-1.5, 1.5, 40)], .29, M[0])
    for s, x0 in ((1, .62), (-1, .1)):
        tl = lambda u, v: (x0 + (u - .5) * .8 + s * .16 * (1 - v), -.86 - .1 * math.sin(math.pi * u) + (.12 if s < 0 else 0), -.2 - (1 - v) * 1.15); knitted(tl, 9, 13, M, lambda i, j: P[(j + 1) % 8][i - 1] == '#' if 0 < i < 8 else 0, .062); plate([(x0 - .38, -.2), (x0 + .38, -.2), (x0 + .38 + s * .16, -1.35), (x0 - .38 + s * .16, -1.35)], -.8 + (.12 if s < 0 else 0), -.62, M[0], .03); [tube([(x0 - .3 + s * .16 + i * .12, -.8, -1.32), (x0 - .3 + s * .17 + i * .12, -.82, -1.6)], .045, M[i % 2]) for i in range(6)]
    ball(M[0], (.4, -.92, -.16), (.42, .2, .34)); knitted(lambda u, v: (.4 + (u - .5) * .84, -1.02 - .12 * math.sin(math.pi * u) * math.sin(math.pi * v), -.16 + (v - .5) * .66), 7, 5, M, r=.07)
def n_pom():
    M = [yarn('#8fb573')]; y0 = lambda x: -.75 * math.sqrt(max(0, 1 - (x / 1.62) ** 2)); knitted(lambda u, v: ((u * 2 - 1) * 1.5, y0((u * 2 - 1) * 1.5) - .16 * math.sin(math.pi * v), .12 - .34 * (1 - (u * 2 - 1) ** 2) + (v - .5) * .56), 30, 5, M, r=.07); tube([(x, y0(x) + .12, .12 - .34 * (1 - (x / 1.5) ** 2)) for x in np.linspace(-1.5, 1.5, 40)], .25, M[0])
    for s, l, c in ((-1, .62, '#fff3df'), (1, .85, '#e9737c')): cord([(s * t * .42, -.95, -.22 - t * l) for t in np.linspace(0, 1, 24)], .08, ['#8fb573', '#cfe0a8'], 3); pompom((s * .45, -1.0, -.34 - l), .31, c, 170, 3 + s)
    ball(M[0], (0, -.92, -.2), (.26, .2, .24))
def n_beads():
    cs = ['#e9737c', '#f7d27a', '#7fbcd6', '#fff6e4', '#a98fd0', '#8fc37a']
    for i, x in enumerate(np.linspace(-1.5, 1.5, 19)): ball(mat(cs[i % 6], None, .2), (x, -.55 * math.sqrt(max(0, 1 - (x / 1.6) ** 2)) - .1, .25 - .62 * (1 - (x / 1.5) ** 2)), .125 if i != 9 else .001)
    plate(heart(.36, (0, -.52)), -.85, -.6, mat('#e2556c', '#f0808f', .15), .1)
def n_sailor():
    m = mat('#3f5f9a', '#4f72b0', .95, 3, .2, sheen=.4, bscale=50); w = yarn('#fff6e4')
    for s in (-1, 1): plate([(s * x, z) for x, z in ((0, -.52), (.32, -.1), (.75, .22), (1.45, .4), (1.62, .1), (1.3, -.42), (.62, -.9))], -.42, -.12, m, .07); [tube([(s * x, -.47, z) for x, z in ((.08 + d * .2, -.62 - d * .12), (.62 - d * .2, -.78 + d * 1.0), (1.26 - d * .3, -.32 + d * .9), (1.5 - d * .6, .1 + d * .5))], .028, w) for d in (0, .13)]
    r = yarn('#dc4a5c'); [plate(soft([(s * .06, -.55), (s * .5, -.3), (s * .66, -.62), (s * .5, -.86), (s * .06, -.7)], 5), -.68, -.42, r, .1) for s in (-1, 1)]; [plate([(s * .03, -.66), (s * .22, -.7), (s * .46, -1.4), (s * .18, -1.34)], -.55, -.42, r, .04) for s in (-1, 1)]; ball(r, (0, -.66, -.62), (.15, .13, .16))
def n_scarf():
    m = mat('#dc4a4f', None, .95, 3, .25, sheen=.4, bscale=50); y = lambda x: -.6 * math.sqrt(max(0, 1 - (x / 1.65) ** 2)); T = lambda x: .3 - .36 * (1 - (x / 1.5) ** 2); B = lambda x: T(x) - .28 - 1.0 * max(0, 1 - abs(x) / 1.15)
    V = []; n = 48
    for i in range(n + 1): x = -1.5 + 3 * i / n; V += [(x, y(x) - .12 * math.sin(math.pi * j / 8) - .02 * math.sin(x * 14) * j / 8, T(x) + (B(x) - T(x)) * j / 8) for j in range(9)]
    o = obj(mesh(V, [(i * 9 + j, i * 9 + j + 1, (i + 1) * 9 + j + 1, (i + 1) * 9 + j) for i in range(n) for j in range(8)], m, True)); o.modifiers.new('s', 'SOLIDIFY').thickness = .08; w = mat('#fff6e4', None, .9)
    for x, k in ((-1.2, .5), (-.8, .5), (-.4, .35), (0, .3), (.4, .35), (.8, .5), (1.2, .5), (-.42, .75), (0, .62), (.42, .75), (0, .88)): ball(w, (x, y(x) - .16 - .06 * math.sin(math.pi * k), T(x) + (B(x) - T(x)) * k), (.075, .04, .075))
def n_acorn():
    tube([(x, -.5 * math.sqrt(max(0, 1 - (x / 1.6) ** 2)), .25 - .5 * (1 - (x / 1.5) ** 2)) for x in np.linspace(-1.5, 1.5, 40)], .07, yarn('#a5653a'))
    for x, z, a in ((-.32, -.62, .25), (.32, -.62, -.25)): ball(mat('#c2853f', '#e0a55c', .3, 2), (x, -.7, z), (.24, .22, .34), (0, a, 0)); q = [(x + math.sin(a) * h, -.7, z + math.cos(a) * h) for h in (.18, .26, .34)]; [tube([(c[0] + r * math.cos(t) * math.cos(a), c[1] + r * math.sin(t), c[2] - r * math.cos(t) * math.sin(a)) for t in ring(24)], .06, yarn('#7a5236'), True) for c, r in zip(q, (.26, .2, .1))]; ball(yarn('#7a5236'), q[1], .17)
    leaf((0, -.3), -.5, .5, mat('#5f9a45', '#8dbb5e'), -.62); leaf((0, -.3), math.pi + .5, .5, mat('#4f8a45', '#7fae58'), -.62)
def n_leafmuff():
    g = [mat('#5f9a45', '#8dbb5e', .8, 3, .15), mat('#86a94c', '#bcd06e', .8, 3, .15), mat('#4a8a5a', '#74b084', .8, 3, .15)]; pt = lambda x: (x, .2 - .36 * (1 - (x / 1.5) ** 2)); y = lambda x: -.6 * math.sqrt(max(0, 1 - (x / 1.65) ** 2)) - .1
    tube([(x, y(x) + .1, pt(x)[1]) for x in np.linspace(-1.5, 1.5, 40)], .13, yarn('#5f8a45'))
    for k in range(2):
        for i in range(9): x = -1.36 + i * .34 + k * .17; x < 1.45 and leaf((x, pt(x)[1] + .1 - k * .1), -1.57 + x * .22, .72 - .1 * k, g[(i + k) % 3], y(x) - .06 - .08 * k)
    [ball(mat('#d8404f', '#ef6a70', .25), (x, -.95, z), .11) for x, z in ((-.12, -.02), (.12, .0), (0, -.18))]
def n_frill():
    m = [yarn('#fff6f0'), yarn('#f7bcc6')]; pt = lambda x, d, f: (x, -.6 * math.sqrt(max(0, 1 - (x / 1.65) ** 2)) - f, .25 - .36 * (1 - (x / 1.5) ** 2) - d)
    for k, (d, n, r) in enumerate(((.42, 13, .2), (.2, 14, .17))):
        for i in range(n): x = -1.4 + 2.8 * i / (n - 1); p = pt(x, d, .05 + .14 * k); ball(m[k], p, (r, .12, r * 1.2)); tube([(p[0], p[1] - .11, p[2] + r * 1.1), (p[0], p[1] - .13, p[2] - r * .3)], .02, m[1 - k])
    tube([pt(x, 0, .22) for x in np.linspace(-1.5, 1.5, 50)], .09, yarn('#c98fb8')); ball(mat('#fdfdf8', '#ffffff', .1), (0, -1.0, -.14), .17)
# ---- 手 ----
def g_cat():
    M = [yarn('#f6ead6')]; ball(M[0], (0, 0, .2), (.86, .45, .9)); knitted(lambda u, v: (.98 * math.sin((u - .5) * 3) * math.sqrt(max(.05, 1 - max(0, v * 1.55 - .55) ** 2.4)), -.52 * math.cos((u - .5) * 2.8), -.62 + v * 1.8), 11, 11, M, r=.085); p = yarn('#f29aa6'); ball(p, (0, -.56, .02), (.36, .14, .28)); [ball(p, (x, -.52, z), (.15, .12, .18)) for x, z in ((-.46, .42), (-.16, .66), (.16, .66), (.46, .42))]
    knitted(lambda u, v: ((u - .5) * 1.6, -.5 * math.cos((u - .5) * 2.6), -1.1 + v * .46), 11, 3, [yarn('#c98f5a')], r=.085, rib=True); ball(yarn('#c98f5a'), (0, 0, -.86), (.72, .38, .28))
def g_nordic():
    _mitt('#c9404c', '#fff1dc'); s = yarn('#fff1dc'); [tube([(0, -.62, .3), (.42 * math.cos(a), -.6, .3 + .42 * math.sin(a))], .06, s) for a in ring(6, math.pi / 6)]
def g_berry():
    _mitt('#e2556c', '#7fae58'); [ball(mat('#ffe39a', None, .5), (x, -.58, z), (.045, .04, .08)) for x, z in ((-.35, -.1), (0, -.12), (.35, -.1), (-.18, .75), (.18, .75), (0, .98))]
def g_bangle():
    cs = ['#7fbcd6', '#fff6e4', '#a98fd0', '#f7d27a']; [ball(mat(cs[i % 4], None, .15), (-.88 + i * .22, -.35 * math.cos((i - 4) * .36), .05 * math.cos(i * 3.14)), .15) for i in range(9)]; plate(star(5, .34, .17, (0, -.05)), -.62, -.46, mat('#f3c955', '#ffe39a', .3, metal=.4), .06)
def g_bouquet():
    w = mat('#fff3df', '#fbe3c0', .9, 3, .2); lathe([(0, -1.0), (.12, -1.0), (.62, .1), (.55, .12), (0, 0)], w, n=30, wob=.03); g = mat('#5f9a45', '#8dbb5e'); [leaf((0, -.05), a, .85, g, -.1) for a in (.3, .9, 2.2, 2.85)]
    for x, z, c, r in ((-.42, .22, '#f2a6b0', .42), (.42, .22, '#f7d27a', .42), (0, .16, '#fff3df', .42), (-.2, .58, '#b9a3dd', .4), (.26, .6, '#e9737c', .4)): _bloom((x, -.45, z), c, r, '#f3c04c' if c != '#f7d27a' else '#c9803f')
    r = yarn('#e9737c'); [ball(r, (s * .2, -.42, -.55), (.18, .1, .13)) for s in (-1, 1)]; ball(r, (0, -.46, -.55), .09)
def g_bag():
    for j in range(8): q = .72 + .1 * math.sin(j / 7 * 3); tube([(q * math.cos(a), .5 * q * math.sin(a), -.75 + j * .13) for a in ring(40)], .075, yarn(['#c98f5a', '#e0b67c'][j % 2]), True)
    lathe([(0, -.78), (.7, -.76), (.76, .1), (0, .1)], mat('#8d6239'), s=(1, .5, 1)); [yarnball(p, r, c, tail=False, seed=int(r * 90)) for p, r, c in (((-.32, -.1, .3), .32, '#e9737c'), ((.32, -.1, .3), .3, '#7fbcd6'), ((0, -.05, .48), .3, '#f7d27a'))]; tube([(.72 * math.cos(a), .1, .15 + 1.0 * math.sin(a)) for a in np.linspace(0, math.pi, 30)], .065, yarn('#a5653a')); _bloom((0, -.5, -.3), '#fff3df', .3)
def g_candy():
    tube([(0, 0, -1.15), (0, 0, .1)], .07, mat('#fffaf0', None, .5)); lathe([(0, -.13), (.66, -.13), (.72, 0), (.66, .13), (0, .13)], mat('#ffd9e0', None, .2), (0, 0, .5), r=(math.pi / 2, 0, 0)); tube([(.055 * t * math.cos(t), -.15, .5 + .055 * t * math.sin(t)) for t in np.linspace(.4, 11.4, 140)], .07, mat('#ea5f78', None, .2)); r = yarn('#7fbcd6'); [plate(soft([(s * .04, -.28), (s * .38, -.1), (s * .4, -.46)], 5), -.2, -.05, r, .06) for s in (-1, 1)]; ball(r, (0, -.18, -.28), .1)
def g_wand():
    needle2((0, 0, .1), (0, 0, -1.2), '#f3c955', r=.08); plate(soft(star(5, .7, .38, (0, .5)), 3), -.22, .1, mat('#ffd45e', '#fff0a8', .4, 2, emit=.2), .12); tube([(.2 * math.sin(t * 7), -.2 - .0 * t, .02 - t * .9) for t in np.linspace(0, 1, 40)], .035, yarn('#e9737c')); ball(mat('#ffffff', None, .3), (-.2, -.25, .72), (.09, .04, .06))
# ---- むね ----
def medal(c, c2=None): g = gold(3); lathe([(0, 0), (.95, 0), (1.0, .1), (.92, .2), (0, .16)], g, r=(math.pi / 2, 0, 0), n=60); lathe([(0, .18), (.82, .18), (.8, .22), (0, .24)], mat(c, c2, .9), r=(math.pi / 2, 0, 0), n=60)
def b_face(w, c): medal(c); relief(w, 1.3 if w[0] == 'p' else 1.15, (0, -.28, -.66 if w[0] == 'p' else -.58), .16)
def b_star(): plate(soft(star(5, 1.0, .62), 4), -.34, 0, yarn('#f6cf62'), .16); [ball(mat('#2c1c14', None, .2), (s * .24, -.38, .08), .07) for s in (-1, 1)]; tube([(.14 * math.sin(a), -.38, -.06 - .1 * math.cos(a)) for a in np.linspace(-1.2, 1.2, 12)], .03, mat('#a5502a')); [ball(mat('#f29a7a', None, .9), (s * .42, -.36, -.08), (.09, .04, .06)) for s in (-1, 1)]
def b_mush(): lathe([(0, -.9), (.34, -.9), (.26, -.3), (.26, .1), (0, .1)], yarn('#fff3df')); lathe([(0, -.15), (.9, -.12), (.95, .1), (.78, .5), (.4, .82), (0, .92)], yarn('#d8504a'), s=(1, .5, 1)); [ball(mat('#fff6e4', None, .9), p, (.13, .06, .13)) for p in ((-.45, -.42, .22), (.1, -.44, .42), (.52, -.36, .16), (-.12, -.36, .7))]
def b_rosette():
    for i, a in enumerate(ring(16)): ball(yarn(['#5f8fbe', '#7fbcd6'][i % 2]), (.68 * math.cos(a), 0, .25 + .68 * math.sin(a)), (.24, .14, .24))
    [plate([(s * .08, -.2), (s * .52, -.3), (s * .72, -1.25), (s * .42, -1.08), (s * .2, -1.3)], .0, .1, yarn('#5f8fbe'), .04) for s in (-1, 1)]; lathe([(0, 0), (.56, 0), (.56, .16), (0, .2)], mat('#fff6e4', None, .9), (0, 0, .25), r=(math.pi / 2, 0, 0), n=50); needle2((-.3, -.28, .6), (.28, -.28, -.05), '#e9737c', r=.04); needle2((.3, -.3, .6), (-.28, -.3, -.05), '#f3c04c', r=.04)
def b_cookie():
    m = mat('#d99e5a', '#ecc083', .8, 4, .4); ball(m, (0, 0, -.05), (.72, .24, .62)); [ball(m, (s * .5, 0, .48), (.27, .2, .27)) for s in (-1, 1)]; ball(mat('#f7e2bd', None, .9), (0, -.2, -.18), (.3, .12, .22)); [ball(mat('#4a2c1e', None, .3), p, r) for p, r in (((-.28, -.23, .1), .06), ((.28, -.23, .1), .06), ((0, -.33, -.1), .07))]
def b_leaf(): g = mat('#d9783a', '#f0b04c', .8, 2, .2, sheen=.3); P = [(q * math.cos(a), -.05 + q * math.sin(a)) for a, q in ((-math.pi / 2 + k * math.pi / 7, (.12 if k == 0 else 1.0 if k % 2 == 0 else .5) * (1 if k not in (2, 12) else .75)) for k in range(14))]; plate(P, -.24, 0, g, .08); tube([(0, -.05, -.2), (.06, -.05, -1.05)], .06, mat('#a5502a')); [tube([(0, -.27, -.1), (.62 * math.cos(a), -.27, -.05 + .62 * math.sin(a))], .022, mat('#fbe0a0')) for a in (.2, .85, 1.57, 2.3, 2.94)]
def b_rope():
    medal('#4f7f9a', '#5f8fae'); w = yarn('#fff3df')
    for k in range(2): tube([(.26 * math.sin(t * 6 + k * math.pi), -.34 - .08 * math.cos(t * 6 + k * math.pi), -.62 + t * 1.24) for t in np.linspace(0, 1, 60)], .125, w)
def b_fuji():          # お正月
    g = gold(3); lathe([(0, 0), (.95, 0), (1.0, .1), (.92, .2), (0, .16)], g, r=(math.pi / 2, 0, 0), n=60); lathe([(0, .18), (.82, .18), (.8, .22), (0, .24)], mat('#f7d9b0', None, .9), r=(math.pi / 2, 0, 0), n=60); ball(mat('#e04a45', None, .6), (.3, -.24, .3), (.24, .04, .24)); plate([(-.68, -.42), (.68, -.42), (.18, .36), (-.18, .36)], -.36, -.2, mat('#4f72a8', '#5f86bc', .9), .03); plate([(-.33, .1), (-.2, .0), (-.1, .12), (.02, -.02), (.12, .12), (.22, .0), (.33, .1), (.18, .38), (-.18, .38)], -.4, -.3, mat('#fffdf6', None, .9), .02)
# ---- め（めがね） ----
def specs(shape, fr, tint, bridge=.16, th=.075):
    from mathutils import Vector as V3
    m = mat(fr, None, .3); gl = bpy.data.materials.new('g'); gl.use_nodes = True; N = gl.node_tree.nodes; L = gl.node_tree.links; t = N.new('ShaderNodeBsdfTransparent'); d = N.new('ShaderNodeEmission'); x = N.new('ShaderNodeMixShader'); d.inputs[0].default_value = lin(tint[0]); x.inputs[0].default_value = tint[1]; L.new(t.outputs[0], x.inputs[1]); L.new(d.outputs[0], x.inputs[2]); L.new(x.outputs[0], N['Material Output'].inputs[0])
    for s in (-1, 1): o = [(s * 1.0 + s * a, b) for a, b in shape]; tube([(p[0], -.1, p[1]) for p in o], th, m, True); k = len(o); obj(mesh([(p[0], -.08, p[1]) for p in cw(o)], [tuple(range(k))], gl)).visible_shadow = False
    tube([(x, -.16, .1 + .1 * math.cos(x * 6)) for x in np.linspace(-bridge * 1.6, bridge * 1.6, 12)], th, m); w = max(a for a, b in shape); [tube([(s * (1 + w), -.1, .1), (s * (1.22 + w), .1, .14)], th, m) for s in (-1, 1)]
def e_round(): specs(disc(.72), '#8a5d3c', ('#e6f6fa', .16))
def e_heart(): specs(heart(.86, (0, .06)), '#e2556c', ('#f78fa4', .5), .12)
def e_star(): specs(soft(star(5, .98, .58, (0, -.02)), 3), '#f0b53c', ('#ffe08a', .42), .1)
def e_flower(): specs([((.5 + .32 * abs(math.cos(2.5 * (a - math.pi / 2))) ** .7) * math.cos(a), (.5 + .32 * abs(math.cos(2.5 * (a - math.pi / 2))) ** .7) * math.sin(a)) for a in ring(100)], '#8a72c0', ('#e2d6f7', .3), .14, .085)
# ---- せなか（体のうしろに描く） ----
def c_cape():
    m, t = mat('#c23f50', '#d4566a', .95, 3, .2, sheen=.4, bscale=50), yarn('#f3c955'); V = []; n = 80
    f = lambda u, v: ((u - .5) * (1.5 + 2.6 * v ** .8), .06 * math.sin(u * 38) * (.2 + v), 1.3 - 2.9 * v - .12 * v * math.cos(u * 19))
    V = [f(i / n, j / 20) for i in range(n + 1) for j in range(21)]; obj(mesh(V, [(i * 21 + j, i * 21 + j + 1, (i + 1) * 21 + j + 1, (i + 1) * 21 + j) for i in range(n) for j in range(20)], m, True)); tube([Vector(f(u, 1)) + Vector((0, -.05, 0)) for u in np.linspace(0, 1, 120)], .07, t); tube([Vector(f(u, .93)) + Vector((0, -.06, 0)) for u in np.linspace(0, 1, 120)], .03, t)
def wings(o, m, hole=None):
    for s in (-1, 1):
        for P, y, c in o: plate(soft([(s * x, z) for x, z in P], 5), y - .1, y + .06, c, .07)
def c_wing():
    w = [mat('#fffaf0', None, .9, 4, .1), mat('#e6f1f7', None, .9, 4, .1)]
    for s in (-1, 1):
        for i, (a, l) in enumerate(((1.0, 1.5), (.7, 1.9), (.4, 2.05), (.1, 1.9), (-.22, 1.55), (-.55, 1.15))): d = Vector((s * math.cos(a), 0, math.sin(a))); ball(w[i % 2], Vector((s * .35, .02 * i, 0)) + d * l * .55, (l * .5, .1, .26), (0, -a if s > 0 else a, 0))
        for i, a in enumerate((.95, .55, .15, -.25)): d = Vector((s * math.cos(a), 0, math.sin(a))); ball(w[0], Vector((s * .35, -.14, 0)) + d * .62, (.52, .09, .2), (0, -a if s > 0 else a, 0))
def c_fly():
    a, b, c = mat('#7a63b4', '#9a84d0', .9, 3, .15, sheen=.4), mat('#f2a6c0', '#fbc9d6', .9, 3, .15), mat('#fff3df', None, .9)
    up, lo = [(.15, .1), (.7, 1.15), (1.6, 1.5), (2.05, 1.05), (1.75, .3), (.9, 0)], [(.15, 0), (1.0, -.08), (1.6, -.45), (1.45, -1.1), (.95, -1.25), (.45, -.7)]; sh = lambda P, k: [(x0 + (x - x0) * k, z0 + (z - z0) * k) for x0, z0 in [(sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P))] for x, z in P]
    wings([(up, 0, a), (lo, .04, a), (sh(up, .66), -.12, b), (sh(lo, .62), -.09, b)], None); [ball(c, (s * x, -.27, z), (r, .05, r)) for s in (-1, 1) for x, z, r in ((1.72, 1.2, .1), (1.45, .85, .17), (1.0, .62, .1), (1.12, -.62, .14))]
def c_leafwing():
    g = [mat('#5f9a45', '#a5d46f', .7, 2, .2, sheen=.3), mat('#4a8a5a', '#86c08c', .7, 2, .2, sheen=.3)]
    for s in (-1, 1): [leaf((s * .25, z), a if s > 0 else math.pi - a, l, g[k % 2], -.1 + k * .05) for k, (a, l, z) in enumerate(((.62, 2.25, .1), (.05, 2.1, 0), (-.5, 1.6, -.1)))]
def c_night():
    m = mat('#39406b', '#4b5a96', .95, 2, .2, sheen=.4, bscale=50); f = lambda u, v: ((u - .5) * (1.5 + 2.6 * v ** .8), .06 * math.sin(u * 38) * (.2 + v), 1.3 - 2.9 * v - .12 * v * abs(math.sin(u * 15.7))); n = 80
    V = [f(i / n, j / 20) for i in range(n + 1) for j in range(21)]; obj(mesh(V, [(i * 21 + j, i * 21 + j + 1, (i + 1) * 21 + j + 1, (i + 1) * 21 + j) for i in range(n) for j in range(20)], m, True)); tube([Vector(f(u, 1)) + Vector((0, -.05, 0)) for u in np.linspace(0, 1, 160)], .06, yarn('#dfe5ee')); st = mat('#ffe08a', '#fff0b4', .4, emit=.3)
    for x, z, r in ((-1.45, -.95, .22), (1.4, -.75, .22), (-1.0, -.2, .15), (1.02, .1, .15), (-.55, -1.1, .15), (.6, -1.2, .18), (-1.7, -1.35, .11), (1.75, -1.3, .11), (0, -.5, .2), (.4, .5, .12), (-.4, .4, .14)): plate(star(5, r, r * .5, (x, z)), -.2, -.12, st, .03)
WX = {'catear': (h_catear, 3.2, 3.6), 'bunny': (h_bunny, 3.6, 4), 'straw': (h_straw, 4.2, 2.6), 'mushhat': (h_mush, 3.6, 2.6), 'frog': (h_frog, 3, 3.6), 'berry': (h_berry, 3, 3.8), 'aran': (h_aran, 3, 4.6), 'kerchief': (h_kerchief, 4.2, 2.4), 'clover': (h_clover, 2.8, 3), 'pomhair': (h_pomhair, 5.2, 1.8), 'flakepin': (h_flake, 2.8, 2.8), 'wizard': (h_wizard, 3.8, 3.8), 'earmuff': (h_muffs, 4.9, 3), 'nightcap': (h_night, 4.4, 3.6), 'leafband': (h_leafband, 4.4, 2.8), 'sprout': (h_sprout, 3, 2.6), 'kanzashi': (h_kanzashi, 3.2, 3.8), 'mochihat': (h_mochi, 3, 3.8), 'sheephat': (h_sheep, 3.8, 3),
 'snood': (n_snood, 4.2, 2.4), 'muff-nordic': (n_nordic, 3.6, 4.2), 'muff-pom': (n_pom, 3.6, 4), 'beads': (n_beads, 3.5, 2.6), 'sailor': (n_sailor, 3.8, 3.4), 'bandana': (n_scarf, 3.5, 3.2), 'acorn-n': (n_acorn, 3.5, 2.8), 'muff-leaf': (n_leafmuff, 3.8, 3), 'frill': (n_frill, 3.8, 2.6),
 'mitt-cat': (g_cat, 2.6, 2.8), 'mitt-nordic': (g_nordic, 2.6, 2.8), 'mitt-berry': (g_berry, 2.6, 2.8), 'bangle': (g_bangle, 2.4, 1.2), 'bouquet': (g_bouquet, 2.6, 3), 'yarnbag': (g_bag, 2.4, 2.8), 'candy': (g_candy, 2, 3.2), 'wand': (g_wand, 2, 3.4),
 'b-pocha': (lambda: b_face('pocha_happy', '#fbe3da'), 2.3, 2.3), 'b-budou': (lambda: b_face('budou_happy', '#dfeccb'), 2.3, 2.3), 'b-kuma': (lambda: b_face('kuma_happy', '#d3e8f6'), 2.3, 2.3), 'b-star': (b_star, 2.4, 2.4), 'b-mush': (b_mush, 2.4, 2.4), 'b-rosette': (b_rosette, 2.4, 3.4), 'b-cookie': (b_cookie, 2.2, 2.2), 'b-maple': (b_leaf, 2.6, 2.8), 'b-rope': (b_rope, 2.3, 2.3), 'b-fuji': (b_fuji, 2.3, 2.3),
 'g-round': (e_round, 5, 2), 'g-heart': (e_heart, 5, 2.2), 'g-star': (e_star, 5, 2.4), 'g-flower': (e_flower, 5, 2.2),
 'cape': (c_cape, 5, 3.6), 'wing': (c_wing, 5.2, 4), 'butterfly': (c_fly, 5, 3.6), 'leafwing': (c_leafwing, 5.8, 5.2), 'nightcape': (c_night, 5, 3.6), 'bigbow': (lambda: _ribbon('#ee9fb2', '#c46a82'), 3, 2.6)}
# ==== 模様のラグ ====
def lay(name, f): light(); f(); cam(6, 2.3); render(name, 600, 230, True)
def flat(w, d, z=.1): return lambda u, v: ((u - .5) * w, (v - .5) * d, z)
def under(w, d, c): box(yarn(c), (0, 0, .04), (w, d, .08), bevel=.03)
def fringe(w, d, cs, n=26):
    for s in (-1, 1): [tube([(s * w / 2, y, .08), (s * (w / 2 + .18), y + .03, .06), (s * (w / 2 + .34), y - .02 + .04 * (i % 2), .04)], .045, yarn(cs[i % len(cs)])) for i, y in enumerate(np.linspace(-d / 2 + .1, d / 2 - .1, n))]
def twist(P, r, m, amp, turns, up=.07, side=(0, 1, 0)):
    """2本のなわ。P は まん中の線"""
    S_ = Vector(side); n = len(P)
    for k in range(2): tube([Vector(p) + S_ * amp * math.sin(TAU * turns * i / n + k * math.pi) + Vector((0, 0, up * math.cos(TAU * turns * i / n + k * math.pi))) for i, p in enumerate(P)], r, m)
def r_aran():
    c, h = '#efe2c8', yarn('#fff6e2'); under(5.0, 4.6, c); knitted(flat(5.0, 4.6), 44, 38, [yarn(c)], r=.055)
    for y, a, t in ((-1.55, .26, 5), (0, .34, 4), (1.55, .26, 5)): twist([(x, y, .24) for x in np.linspace(-2.4, 2.4, 160)], .12, h, a, t)
    for y in (-.78, .78): [ball(h, (x, y, .22), (.16, .16, .13)) for x in np.linspace(-2.2, 2.2, 12)]
    for y in (-2.1, -1.12, -.45, .45, 1.12, 2.1): tube([(x, y, .2) for x in np.linspace(-2.45, 2.45, 8)], .05, h)
    fringe(5.0, 4.6, ['#fff6e2', c])
def r_lace():
    w = yarn('#fffaf0'); circ = lambda r, th, m=w: tube([(r * math.cos(a), r * math.sin(a), .08) for a in ring(120)], th, m, True)
    [circ(r, .07) for r in (.12, .28, .42, 1.0, 1.12, 1.75, 1.86)]
    for n, r0, r1, wd in ((12, .42, 1.0, .11), (20, 1.12, 1.75, .13)):
        for a in ring(n): tube([((r0 + r1) / 2 * math.cos(a) + (r1 - r0) / 2 * math.cos(t) * math.cos(a) - wd * math.sin(t) * math.sin(a), (r0 + r1) / 2 * math.sin(a) + (r1 - r0) / 2 * math.cos(t) * math.sin(a) + wd * math.sin(t) * math.cos(a), .08) for t in ring(20)], .05, w, True)
    for a in ring(24): tube([(2.18 * math.cos(a) + .33 * math.cos(t) * math.cos(a) - .25 * math.sin(t) * math.sin(a), 2.18 * math.sin(a) + .33 * math.cos(t) * math.sin(a) + .25 * math.sin(t) * math.cos(a), .08) for t in ring(20)], .06, w, True); ball(yarn('#e9a2a8'), (2.2 * math.cos(a), 2.2 * math.sin(a), .1), .11); ball(w, (2.58 * math.cos(a), 2.58 * math.sin(a), .09), .08)
def r_granny():
    cs = ['#e9737c', '#f0b84f', '#7fbcd6', '#a98fd0', '#8fc37a', '#f2a6b0']; e = '#fff1da'; q = 1.28
    for j in range(4):
        for i in range(4):
            x, y = (i - 1.5) * q, (j - 1.5) * q; under_ = box(yarn(e), (x, y, .04), (q * .98, q * .98, .07), bevel=.03)
            for k, (r, c) in enumerate(((.13, cs[(i * 2 + j * 3 + 1) % 6]), (.32, cs[(i + j * 2) % 6]), (.5, e))):
                n = 2 * k + 1 + (k > 0); [ball(yarn(c), (x + (a * r if b else s * r), y + (s * r if b else a * r), .12), (.13 if b else .1, .1 if b else .13, .07)) for s in (-1, 1) for b in (0, 1) for a in np.linspace(-1, 1, max(2, n))]
            ball(yarn(cs[(i * 2 + j * 3 + 1) % 6]), (x, y, .13), (.12, .12, .07))
    P = [(x, y, .1) for x, y in rr(q * 4 + .1, q * 4 + .1, .12)]; tube(P, .1, yarn('#5f9fa8'), True)
def r_argyle():
    M = [yarn(c) for c in ('#f3e4c8', '#7f9f86', '#d9828a', '#fffaf0')]; under(5.2, 4.8, '#f3e4c8')
    def col(i, j): a, b = (i + .5) % 14 - 7, (j + .5) % 14 - 7; k = abs(a) + abs(b) < 6.6; l = abs(abs((i + .5 + 7) % 14 - 7) + abs((j + .5 + 7) % 14 - 7) - 6.9) < .6; return 3 if l and not k else (3 if abs(abs(a) - abs(b)) < .1 and k and (i + j) % 2 == 0 else (1 + (i // 14 + j // 14) % 2 if k else 0))
    knitted(flat(5.2, 4.8), 56, 42, M, col, .05); fringe(5.2, 4.8, ['#7f9f86', '#d9828a', '#fffaf0'])
def r_leaf():
    g = [yarn(c) for c in ('#6fa556', '#8fbf68', '#5b9050')]; wd = lambda t: 2.25 * math.sin(math.pi * min(1, t ** .8 * .97 + .03)) ** .8
    for s in (-1, 1):
        knitted(lambda u, v: (-2.55 + 5.0 * u, s * v * wd(u), .1 + .05 * (1 - v)), 44, 18, g, lambda i, j: (i + j) // 4 % 2, .06); V = [(-2.55 + 5 * t, s * v * wd(t), .05) for t in np.linspace(0, 1, 40) for v in (0, 1)]; obj(mesh(V, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(39)], g[2]))
        for t in np.linspace(.12, .78, 6): tube([(-2.55 + 5 * (t + .16 * q), s * q * wd(min(1, t + .16 * q)) * .88, .2) for q in np.linspace(0, 1, 10)], .05, yarn('#d6e8a6'))
        tube([(-2.55 + 5 * t, s * wd(t), .1) for t in np.linspace(0, 1, 60)], .1, yarn('#4a7d43'))
    tube([(-2.9, .1, .12), (-2.5, 0, .16), (0, 0, .2), (2.4, 0, .16)], .1, yarn('#d6e8a6'))
def r_fluffy():
    g = np.random.default_rng(2); L = []; w = [yarn(c) for c in ('#fffaf0', '#f6ecd9', '#fff3e4')]
    for i in range(5200):
        a = g.uniform(0, TAU); q = math.sqrt(g.random()); R = 2.35 + .22 * math.cos(6 * a); x, y = R * q * math.cos(a), R * q * math.sin(a) * 1.02; d = Vector((g.normal() * .8 + math.cos(a) * q, g.normal() * .8 + math.sin(a) * q - .3, .9)).normalized(); L.append(((x, y, .12 + .12 * (1 - q)), d, .17, .055, i % 3))
    R0.stitches(L, w)
def r_star():
    cs = ['#5b5a9c', '#5b5a9c', '#8b8fc7', '#f3c95e', '#fff1da', '#5b5a9c', '#8b8fc7']
    for i, q in enumerate(np.linspace(.12, 2.75, 19)):
        o = star(5, q, q * .62, (0, 0)); P = soft(o, 14); tube([(x, y * 1.02 - .1, .08 + .02 * math.cos(k * 1.3)) for k, (x, y) in enumerate(P)], .1, yarn(cs[i % 7]), True)
def r_garter():
    cs = ['#d98a5a', '#f3e2c4', '#8c6a8e', '#f3e2c4', '#5f8f8a', '#e9b85c']
    for j in range(34):
        y = -2.4 + j * .145; n = 34; m = yarn(cs[j // 4 % 6]); tube([(-2.6 + 5.2 * t, y + .035 * math.sin(t * n * TAU), .11 + .06 * abs(math.cos(t * n * math.pi))) for t in np.linspace(0, 1, n * 10)], .062, m, res=2)
    under(5.2, 4.9, '#d9c4a0'); fringe(5.2, 4.8, cs[:3])
def r_nordic():
    P = ['......#......', '.#..#.#.#..#.', '..#..###..#..', '...#..#..#...', '.#..#.#.#..#.', '..#..###..#..', '#############', '..#..###..#..', '.#..#.#.#..#.', '...#..#..#...', '..#..###..#..', '.#..#.#.#..#.', '......#......']; M = [yarn('#3f6288'), yarn('#fff6e4'), yarn('#c9485a')]; under(5.3, 4.8, '#3f6288')
    def col(i, j):
        if j in (1, 38): return 1 if i % 2 else 2
        if j in (3, 36, 19, 20): return 2 if j in (3, 36) else (1 if (i + j) % 3 == 0 else 0)
        b = j - 5 if j < 19 else j - 22; return 1 if 0 <= b < 13 and P[b][(i + 3) % 15 - 1 if 0 < (i + 3) % 15 < 14 else 0] == '#' and 0 < (i + 3) % 15 < 14 else 0
    knitted(flat(5.3, 4.8), 60, 40, M, col, .048); fringe(5.3, 4.8, ['#fff6e4', '#3f6288'])
def r_asanoha():
    box(mat('#c8424c', '#d35660', .95, 4, .25, sheen=.4), (0, 0, .05), (5.4, 4.9, .1), bevel=.04); w = mat('#fff4e2', None, .9); q = 1.3; h = q * math.sqrt(3) / 2; ins = lambda p: abs(p[0]) < 2.52 and abs(p[1]) < 2.27; L = set()
    for j in range(-4, 5):
        for i in range(-5, 6):
            c = ((i + .5 * (j % 2)) * q, j * h)
            for k in range(6):
                a = k * math.pi / 3; p1 = (c[0] + q * math.cos(a), c[1] + q * math.sin(a)); g = (c[0] + q / math.sqrt(3) * math.cos(a + math.pi / 6), c[1] + q / math.sqrt(3) * math.sin(a + math.pi / 6)); L.add(tuple(sorted((tuple(np.round(c, 3)), tuple(np.round(p1, 3)))))); L.add(tuple(sorted((tuple(np.round(c, 3)), tuple(np.round(g, 3))))))
    for a, b in L:
        pts = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for t in np.linspace(0, 1, 24)]; pts = [p for p in pts if ins(p)]; len(pts) > 1 and tube([(x, y, .11) for x, y in pts], .032, w)
    tube([(x, y, .11) for x, y in rr(5.1, 4.6, .05)], .05, mat('#eebf52', None, .4), True); fringe(5.4, 4.8, ['#eebf52', '#fff4e2'])
for k, f in {'aran': r_aran, 'lace': r_lace, 'granny': r_granny, 'argyle': r_argyle, 'leaf': r_leaf, 'fluffy': r_fluffy, 'star': r_star, 'garter': r_garter, 'nordic': r_nordic, 'asanoha': r_asanoha}.items(): JOBS['rug-' + k] = lambda k=k, f=f: lay('rug-' + k, f)
# ==== 壁と床。よこ10マスで、くり返しがつながる ====
def triple(f):
    """f で作った物を、左右にもう1つずつ写す"""
    n0 = set(lib.sc.collection.objects); f(); L = [o for o in lib.sc.collection.objects if o not in n0]
    for d in (-10, 10):
        for o in L: q = o.copy(); q.location = Vector(o.location) + Vector((d, 0, 0)); lib.sc.collection.objects.link(q)
def w_aran():
    c = '#eadcc2'; h = yarn('#fff5e2'); plain(c, c)
    def f():
        knitted(lambda u, v: (u * 10 - 5, -.02, v * WALLH), 84, 70, [yarn(c)], r=.055); Z = np.linspace(0, WALLH, 260)
        for i in range(4):
            x = -5 + 2.5 * i + .7
            for k in range(2): tube([(x + .27 * math.sin(z * 3.2 + k * math.pi), -.2 - .09 * math.cos(z * 3.2 + k * math.pi), z) for z in Z], .13, h)
            for d in (-.52, .52): tube([(x + d, -.12, 0), (x + d, -.12, WALLH)], .06, h)
            for s in (-1, 1): tube([(x + 1.25 + s * .36 * abs((z / 1.45) % 1 * 2 - 1), -.13, z) for z in Z], .065, h)
            for q in np.arange(.72, WALLH, 1.45): ball(h, (x + 1.25, -.1, q), (.14, .12, .14)); 
    triple(f); trim('#a87a52', '#c99a6c', -.36); strip('wall-aran')
def w_lace():
    plain('#d9a3a6', '#dba8aa'); w = yarn('#fff8ee')
    def f():
        for i in range(4):
            for j in range(7):
                x = -5 + 2.5 * i + (1.25 if j % 2 else 0) + .3; z = 1.35 + j * 1.55; C_ = lambda r, th, cx=x, cz=z: tube([(cx + r * math.cos(a), -.03, cz + r * math.sin(a)) for a in ring(40)], th, w, True); C_(.12, .035); C_(.3, .03); C_(.62, .035)
                for a in ring(10): C_(.1, .024, x + .46 * math.cos(a), z + .46 * math.sin(a)); C_(.09, .024, x + .74 * math.cos(a + .31), z + .74 * math.sin(a + .31))
                [ball(w, (x + dx, -.02, z), .05) for dx in (1.02, 1.25, 1.48)]
    triple(f); trim('#fbf0dc', '#fff8ea'); strip('wall-lace')
def w_argyle():
    plain('#e8e2c8', '#ebe6cf'); A, B, st = (mat(c, None, .95, 5, .2, sheen=.3) for c in ('#8fae8c', '#dcb46a', '#fffaf0'))
    def f():
        for i in range(4):
            for j in range(6):
                x = -5 + 2.5 * i + .5; z = .7 + j * 2.1; plate([(x - 1.21, z), (x, z + 1.02), (x + 1.21, z), (x, z - 1.02)], -.04, .0, A if (i + j) % 2 == 0 else B, .01)
                for s in (-1, 1): [ball(st, (x + t * 1.25, -.05, z + s * t * 1.05), (.06, .02, .02), (0, -s * .7, 0)) for t in np.arange(-.93, 1, .155)]
    triple(f); trim('#7a5a42', '#94705a'); strip('wall-argyle')
def w_brick():
    box(mat('#efe3cf', None, .95, 8, .4), (0, .12, WALLH / 2), (W * 3, .2, WALLH), bevel=0); ms = [mat(a, b, .9, 5, .5, vary=.05) for a, b in (('#c9785c', '#d88d70'), ('#bd6a52', '#cc7e64'), ('#d58f70', '#e3a688'), ('#c48468', '#d2977c'))]; rnd = random.Random(8)
    def f(): [box(ms[rnd.randrange(4)], (-5 + i * 1.25 + (.625 if j % 2 else 0) + .3, 0, .3 + j * .56), (1.17, .2, .48), bevel=.05) for j in range(20) for i in range(8)]
    triple(f); trim('#6d4930', '#8c6443'); strip('wall-brick')
def w_night():
    light(); reset(4, '#c9d2f2', .75); sun((.5, .75, -.85), 2.6, '#f3ecff', 8); plain('#3a4274', '#434c82'); s1 = mat('#ffe08a', '#fff0b4', .4, emit=.5); s2 = mat('#e8ecff', None, .4, emit=.5); rnd = random.Random(5)
    def f():
        for k in range(25): x, z = -4.8 + 2 * (k % 5) + rnd.uniform(-.6, .6), 1.6 + 1.75 * (k // 5) + (.8 if k % 2 else 0) + rnd.uniform(-.3, .3); plate(star(5, r := [.24, .15, .19][k % 3], r * .5, (x, z), rnd.uniform(0, 1)), -.07, -.01, s1 if k % 3 else s2, .02)
        [ball(s2, (rnd.uniform(-5, 5), -.01, rnd.uniform(1, WALLH - 1)), .035) for _ in range(80)]; plate(disc(.8, (2.0, 5.9)), -.08, -.01, s1, .02); plate(disc(.68, (2.36, 6.05)), -.1, -.01, mat('#3a4274', '#434c82', .95, 1.2, .12, bscale=40), .01)
    triple(f); trim('#6b6396', '#8079ac'); strip('wall-night')
def w_woods():
    plain('#dfe9d3', '#e6eedb'); far = [mat(c, None, .95) for c in ('#c6d8bd', '#b3caa9')]; bk = mat('#fbf6ea', '#e9dfcc', .9, 2, .3, stretch=(1, 1, 4)); dk = mat('#6b5a4c'); g = mat('#7fa870', '#a3c584', .9, 2, .1)
    def f():
        for i in range(5): x = -4.6 + 2 * i; plate(soft([(x - .75, .5), (x - .5, 2.4), (x - .28, 4.0), (x, 5.2 + i % 2), (x + .28, 4.0), (x + .5, 2.4), (x + .75, .5)], 4), -.02, 0, far[i % 2], .01)
        for i, (x, q) in enumerate(((-4, .2), (-1.7, .27), (.6, .19), (3.1, .25))):
            tube([(x, -.02, 0), (x + .08, -.02, 4), (x - .05, -.02, WALLH)], q, bk); [ball(dk, (x + (-1) ** k * q * .5, -.05 - q * .8, .9 + k * .83 + .2 * (i % 2)), (.13, .03, .035)) for k in range(9)]; [ball(g, (x + dx, -.1 - .05 * k, WALLH - 1.35 + dz), (.62, .12, .45)) for k, (dx, dz) in enumerate(((-.6, .2), (.55, .25), (0, -.1)))]
        for x, s, c in ((-2.9, .75, '#d2554a'), (-2.35, .5, '#e2a050'), (1.8, .85, '#d2554a'), (4.2, .55, '#e2a050')): lathe([(0, 0), (.16, 0), (.12, .7), (0, .7)], mat('#fff4e0'), (x, -.05, .6), (s, .2, s)); lathe([(0, .6), (.5, .6), (.46, .8), (.26, 1.04), (0, 1.12)], mat(c), (x, -.08, .6), (s, .2, s)); [ball(mat('#fff8ea'), (x + a * s, -.2, .6 + z * s), .05 * s) for a, z in ((-.24, .78), (.05, .92), (.26, .74))]
    triple(f); trim('#8a6040', '#ab7d54', -.4); strip('wall-woods')
def w_quilt():
    cs = [('#f3d9d3', 'dot'), ('#cfe0d4', ''), ('#f6e6c0', 'x'), ('#d5dcee', 'dot'), ('#ead7e6', ''), ('#f9efdc', 'fl')]; plain('#fbf4e6', '#fbf4e6'); st = yarn('#c98f7a')
    def f():
        for j in range(6):
            for i in range(5):
                c, k = cs[(i * 2 + j * 3) % 6 if i < 4 or 1 else 0]; x, z = -5 + 2 * i + 1.1, 1.55 + j * 2 - .1; box(mat(c, None, .95, 3, .2, sheen=.3), (x, .0, z), (1.94, .12, 1.94), bevel=.05)
                [ball(st, (x + (a if b else s * .83), -.06, z + (s * .83 if b else a)), (.075 if b else .02, .02, .02 if b else .075)) for s in (-1, 1) for b in (0, 1) for a in np.arange(-.72, .8, .24)]
                if k == 'dot': [ball(mat('#fffaf0', None, .9), (x + a, -.06, z + b), (.09, .02, .09)) for a, b in ((-.4, .4), (.4, .4), (0, 0), (-.4, -.4), (.4, -.4))]
                if k == 'fl': [ball(yarn('#e58f94'), (x + .24 * math.cos(a), -.07, z + .24 * math.sin(a)), (.17, .04, .17)) for a in ring(5, .3)]; ball(yarn('#f3c04c'), (x, -.1, z), (.12, .04, .12))
                if k == 'x': [ball(yarn('#e2a43c'), (x + s * t, -.06, z + t), (.07, .02, .03), (0, -s * .78, 0)) for s in (-1, 1) for t in np.arange(-.5, .6, .2)]
    triple(f); trim('#fbf0dc', '#fff8ea'); strip('wall-quilt')
def w_ume():
    plain('#f3e4c0', '#f7ebcd'); br = wood('#6b4a3a', '#8a6450'); g = mat('#e3bd62', '#f0d48c', .5, 2)
    def bl(x, z, r, c): [ball(mat(c, None, .85, 3, .1), (x + r * .6 * math.cos(a), -.05, z + r * .6 * math.sin(a)), (r * .46, .04, r * .46)) for a in ring(5, math.pi / 2)]; ball(mat('#f3c04c'), (x, -.09, z), (r * .22, .04, r * .22)); [ball(mat('#f3c04c'), (x + r * .42 * math.cos(a), -.09, z + r * .42 * math.sin(a)), r * .06) for a in ring(5, .9)]
    def f():
        for i in range(8):
            for k, r in enumerate((.6, .42, .24)): [tube([(-5 + 1.25 * i + .3 + .625 * (j % 2) + r * math.cos(a), -.02 - .02 * (2 - j), .7 + .3 * j + r * math.sin(a)) for a in np.linspace(.0, math.pi, 20)], .028, g) for j in range(1)]
        for x0, z0, s in ((-4.9, 2.6, 1), (4.9, 4.9, -1)):
            P = [(x0 + s * 6.2 * t, -.03, z0 + 2.0 * t + .35 * math.sin(t * 9)) for t in np.linspace(0, 1, 30)]; tube(P, .1, br, radii=np.linspace(1.3, .3, 30))
            for q, (t, up) in enumerate(((.25, 1), (.45, -1), (.62, 1), (.8, -1))): p = P[int(t * 29)]; e = (p[0] + s * .7, -.03, p[2] + up * .75); tube([p, e], .05, br, radii=[1, .4]); bl(e[0], e[2], .4, ['#d8505f', '#fffaf4', '#ef8f9c'][q % 3])
            [bl(P[k][0], P[k][2] + .1, .34, c) for k, c in ((5, '#ef8f9c'), (12, '#d8505f'), (21, '#fffaf4'), (28, '#ef8f9c'))]; [ball(mat('#d8505f'), (P[k][0], -.08, P[k][2] - .2), .1) for k in (9, 16, 24)]
    triple(f); trim('#8c3f3a', '#a8544c'); strip('wall-ume')
def fl_herring():
    light(); ms = [wood(a, b, ax) for ax in 'xy' for a, b in (('#a87449', '#c9976a'), ('#94623c', '#b58256'), ('#ba8759', '#dbab7e'))]; q = 5 / 8 * math.sqrt(2); n = 4; box(mat('#6d4930'), (0, -9.5, -.2), (30, 21, .1), bevel=0)
    root = bpy.data.objects.new('r', None); add(root)
    s = q; L = 4
    for a in range(-34, 35):
        for b in range(-11, 12):
            for ax in (0, 1):
                x, y = (a + b * L + (L - 1) / 2, a - b * L) if ax == 0 else (a + b * L - .5 - .5 + 1 - 1, a - b * L + 1 + (L - 1) / 2 )
                if ax == 1: x = a + b * L; y = a - b * L + (L + 1) / 2
                c, sn = math.cos(math.pi / 4), math.sin(math.pi / 4); X, Y = (x * c - y * sn) * s, (x * sn + y * c) * s
                X, Y = Y, X
                if -16 < X < 16 and -19.5 < Y < 1.5: k = (a * 7 + ax * 3) % 3; box(ms[(3 if ax == 0 else 0) + k] if 0 else ms[k], (X, Y - 0, -.1), (L * s * .985, s * .96, .2), (0, 0, (math.pi / 4) if ax == 0 else -math.pi / 4), bevel=.02)
    strip('floor-herring')
def fl_hex():
    light(); cs = [mat(c, d, .5, 3) for c, d in (('#f6ecd8', '#fbf4e4'), ('#8fb3ad', '#a5c5bf'), ('#e6b98a', '#efcaa2'), ('#f6ecd8', '#fbf4e4'))]; box(mat('#cbb698', None, .95, 5, .2), (0, -9.5, -.16), (30, 21, .2), bevel=0); r = 1 / math.sqrt(3)
    def f():
        for j in range(16):
            for i in range(10):
                x, y = -5 + i + .5 * (j % 2), 1 - j * 1.732; k = 1 if j % 4 == 2 and i % 5 in (1, 2) or j % 4 in (1, 3) and i % 5 in ((0, 2) if 0 else (0, 2)) else 2 if j % 4 == 2 and i % 5 == 4 else 0; obj(_hexm(cs[k]), (x, y, 0))
    triple(f); strip('floor-hex')
def _hexm(m):
    n = 'hx' + m.name; d = bpy.data.meshes.get(n)
    if d: return d
    r = 1 / math.sqrt(3); V = [(q * math.cos(a), 2 * q * math.sin(a), z) for q, z in ((r * .955, -.15), (r * .955, -.03), (r * .9, 0)) for a in ring(6, math.pi / 6)]; F = [(k * 6 + i, k * 6 + (i + 1) % 6, k * 6 + 6 + (i + 1) % 6, k * 6 + 6 + i) for k in (0, 1) for i in range(6)] + [tuple(range(12, 18))]; return mesh(V, F, m, name=n)
def fl_stone():
    light(); box(mat('#7f9a5c', '#94b06c', .95, 3, .5), (0, -9.5, -.2), (30, 21, .2), bevel=0); rnd = random.Random(6); ms = [mat(a, b, .85, 2, .5, bscale=7) for a, b in (('#cdbfa8', '#e0d5c0'), ('#bfb3a2', '#d3c9b8'), ('#d6c4a6', '#e8dabf'), ('#b8b2a8', '#cbc6bc'))]
    def f():
        for j in range(17):
            w = [rnd.uniform(.8, 1.5) for _ in range(8)]; k = 10 / sum(w); x = -5 + .37 * j % 1
            for q in w: q *= k; o = ball(ms[rnd.randrange(4)], (x + q / 2, -.55 - j * 1.17 + rnd.uniform(-.06, .06), -.12), (q * .5, .6, .17), (0, 0, rnd.uniform(-.12, .12))); x += q; _sq(o)
        P = [(rnd.uniform(-5, 5), -rnd.uniform(0, 18.5)) for _ in range(780)]; blades([(x, y, -.1) for x, y in P], .2, mat('#7ba14c', '#a9c968', .8, 1.2), .025, seed=3)
    triple(f); strip('floor-stone')
def _sq(o):
    """球を、角の丸い石の形にする"""
    o.data = o.data.copy()
    v = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); n = (np.abs(v) ** 4).sum(1) ** .25; v = v / np.maximum(n, 1e-6)[:, None] * [1, 1, 1]; v[:, 2] = np.clip(v[:, 2], -1, 1); o.data.vertices.foreach_set('co', v.ravel()); o.data.update()
def fl_garter():
    light(); cs = ['#f3e4c8', '#f3e4c8', '#e3a9a4', '#f3e4c8', '#f3e4c8', '#a9bfae']; box(yarn('#d9c4a0'), (0, -9.5, -.12), (30, 21, .2), bevel=0)
    for j in range(98): y = -.08 - j * .19; n = 90; tube([(-15 + 30 * t, y + .045 * math.sin(t * n * TAU + j * math.pi), .06 * abs(math.cos(t * n * math.pi + j * 1.57))) for t in np.linspace(0, 1, n * 8 + 1)], .08, yarn(cs[j // 6 % 6]), res=2)
    strip('floor-garter')
def fl_leaves():
    light(); box(mat('#8a6240', '#a37a52', .95, 2, .5), (0, -9.5, -.15), (30, 21, .2), bevel=0); rnd = random.Random(3); ms = [mat(a, b, .8, 3, .1, vary=0) for a, b in (('#d9783a', '#eda456'), ('#e2a83c', '#f4cb68'), ('#c4523c', '#de7a52'), ('#a9803f', '#c9a55c'), ('#cf8f3a', '#e6b45c'))]
    mp = [(q * math.cos(a), q * math.sin(a), .05 * (k % 2)) for k, (a, q) in enumerate((-math.pi / 2 + k * math.pi / 7, (.12 if k == 0 else 1.0 if k % 2 == 0 else .5) * (1 if k not in (2, 12) else .75)) for k in range(14))]; ov = [(.95 * math.cos(a), .5 * math.sin(a) * (1 - .3 * math.cos(a)), .06 * math.sin(a * 2)) for a in ring(16)]; D = [mesh([(0, 0, .03)] + P, [(0, i + 1, (i + 1) % len(P) + 1) for i in range(len(P))], m) for m in ms for P in (mp, ov)]
    def f(): [obj(D[rnd.randrange(10)], (rnd.uniform(-5, 5), -rnd.uniform(0, 18.6), .01 + k * .00023), rnd.uniform(.26, .44), (rnd.uniform(-.22, .22), rnd.uniform(-.22, .22), rnd.uniform(0, 6.3))) for k in range(1700)]; [ball(mat('#a5703c', '#c98f52', .4), (rnd.uniform(-5, 5), -rnd.uniform(.5, 17), .45), (.1, .13, .1)) for _ in range(20)]
    triple(f); strip('floor-leaves')
def fl_cloud():
    light(.6, 2.2); box(mat('#a9cbe6', None, .95), (0, -8.5, -.5), (30, 21, .2), bevel=0); rnd = random.Random(4); m = [mat(c, None, .95, 3, .1) for c in ('#f4f2f4', '#d6e6f6', '#f4d9e2', '#c4dcf4')]
    def f(): [ball(m[rnd.randrange(4)], (-5 + (i + rnd.uniform(-.3, .3)) * .77, 1.2 - j * .9 + rnd.uniform(-.2, .2), -.45 + rnd.uniform(-.08, .1)), (rnd.uniform(.55, .8), rnd.uniform(.55, .75), rnd.uniform(.35, .5))) for j in range(24) for i in range(13)]
    triple(f); strip('floor-cloud')
def fl_snow():
    light(.5, 2.4); g = np.random.default_rng(3); X, Y = np.meshgrid(np.linspace(-15, 15, 601), np.linspace(-19.5, 1.5, 361)); Z = .1 * np.sin(X * TAU / 5 + Y * .7) * np.sin(Y * 1.1) + .05 * np.sin(X * TAU / 2 + 1) * np.cos(Y * 1.9)
    for k in range(9):       # 小さな足あと
        t = k / 8; x0, y0 = -4.4 + 1.12 * k, -7.5 + 2.6 * math.sin(k * .7); s = 1 if k % 2 else -1
        for d in (-10, 0, 10):
            for dx, dy, r in ((0, 0, .2), (.22, .16, .08), (.27, 0, .08), (.22, -.16, .08)): Z -= .2 * np.exp(-(((X - x0 - d - dx) ** 2 + (Y - y0 - s * .33 - dy) ** 2) / r ** 2) ** 2)
    V = np.stack([X, Y, Z], -1).reshape(-1, 3); a = 601; obj(mesh(V, [(j * a + i, j * a + i + 1, (j + 1) * a + i + 1, (j + 1) * a + i) for j in range(360) for i in range(600)], mat('#c3dbf3', '#dcebfa', .8, 2, .15, bscale=60), True))
    def f(): [ball(mat('#ffffff', None, .2, emit=.6), (g.uniform(-5, 5), -g.uniform(0, 18.5), .1), .025) for _ in range(130)]
    triple(f); strip('floor-snow')
def fl_tatami():
    light(); e = mat('#4f6b4a', '#5c7a56', .9, 6, .2); g = mat('#d3c98c', '#dfd79f', .9, 3, .1); w = mat('#c5ba78', None, .95)
    def f():
        for j in range(8):
            for i in range(2):
                x, y = -5 + i * 5 + 2.5 + (2.5 if j % 2 else 0), -1.25 - j * 2.5; box(g, (x, y, -.1), (4.98, 2.48, .2), bevel=.02); [box(e, (x, y + s * 1.13, .005), (4.98, .22, .03), bevel=.01) for s in (-1, 1)]; [box(w, (x - 2.4 + k * .1, y, .0), (.02, 2.0, .012), bevel=0) for k in range(49)]
    triple(f); strip('floor-tatami')
JOBS.update({'wall-aran': w_aran, 'wall-lace': w_lace, 'wall-argyle': w_argyle, 'wall-brick': w_brick, 'wall-night': w_night, 'wall-woods': w_woods, 'wall-quilt': w_quilt, 'wall-ume': w_ume, 'floor-herring': fl_herring, 'floor-hex': fl_hex, 'floor-stone': fl_stone, 'floor-garter': fl_garter, 'floor-leaves': fl_leaves, 'floor-cloud': fl_cloud, 'floor-snow': fl_snow, 'floor-tatami': fl_tatami})
for k in ('aran', 'lace', 'argyle', 'brick', 'woods', 'quilt', 'ume'): JOBS['wall-' + k] = lambda f=JOBS['wall-' + k]: (light(), f())
# ==== お正月の物 ====
def ny_kado():
    st = [yarn('#c9a25c'), yarn('#ddbb7c')]; [tube([(.82 * math.cos(a), .82 * math.sin(a), .1 + j * .13) for a in ring(50)], .085, st[j % 2], True) for j in range(7)]; lathe([(0, 0), (.8, 0), (.8, .95), (0, .95)], st[0]); [tube([(.93 * math.cos(a), .93 * math.sin(a), z) for a in ring(50)], .06, yarn('#d8404f'), True) for z in (.36, .62)]
    g = [mat('#7fb069', '#a5cc84', .5, 2), mat('#6a9f5c', '#92bf78', .5, 2)]; cut = mat('#f3ecc8', None, .7)
    for k, (x, y, h) in enumerate(((0, -.1, 3.3), (-.42, .12, 2.75), (.42, .12, 2.4))):
        n = 28; r = .27; V = [(x + r * math.cos(a), y + r * math.sin(a), .8) for a in ring(n)] + [(x + r * math.cos(a), y + r * math.sin(a), h + 1.3 * r * math.sin(a)) for a in ring(n)]; obj(mesh(V, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], g[k % 2], True)); obj(mesh(V[n:], [tuple(range(n))], cut)); [tube([(x + r * 1.03 * math.cos(a), y + r * 1.03 * math.sin(a), z) for a in ring(24)], .028, g[1 - k % 2], True) for z in np.arange(1.25, h - .5, .62)]
    pn = mat('#3c7550', '#5c9668', .7); rnd = random.Random(2)
    for s in (-1, 1): [tube([(s * .5, -.45, .95), (s * (.5 + .75 * math.cos(a)), -.55 + rnd.uniform(-.2, .1), .95 + .75 * math.sin(a))], .025, pn) for a in np.linspace(-.15, 1.4, 16)]
    [ball(mat(c, None, .85), (x + .13 * math.cos(a), -.92, z + .13 * math.sin(a)), (.11, .06, .11)) for x, z, c in ((-.38, 1.1, '#e0596a'), (.36, 1.08, '#fff6ee'), (0, 1.22, '#ef8f9c')) for a in ring(5, .3)]; [ball(mat('#f3c04c'), (x, -.98, z), .06) for x, z in ((-.38, 1.1), (.36, 1.08), (0, 1.22))]
def ny_sheep():
    g = np.random.default_rng(1); w = yarn('#fff8ea'); sk = yarn('#e8c4a4'); ball(w, (0, .05, .85), (.88, .66, .66))
    for i in range(120): q = 1 - 2 * (i + .5) / 120; a = i * 2.4; s = math.sqrt(1 - q * q); c = Vector((.95 * s * math.cos(a), .05 + .72 * s * math.sin(a), .85 + .72 * q)); c.y < .5 and tube([c + Vector((.13 * (1 - t / 13) * math.cos(t), -.05, .13 * (1 - t / 13) * math.sin(t))) for t in np.linspace(0, 9, 20)], .055, w)
    [lathe([(0, 0), (.15, 0), (.13, .35), (0, .4)], sk, (x, y, 0)) for x, y in ((-.42, -.3), (.42, -.3), (-.42, .3), (.42, .3))]; ball(sk, (0, -.68, 1.2), (.4, .32, .42))
    for i in range(16): a = .25 + i * .176; ball(w, (.42 * math.cos(a), -.66, 1.3 + .34 * math.sin(a)), .15)
    dk = mat('#2c1c14', None, .15); [ball(dk, (s * .16, -.98, 1.2), .05) for s in (-1, 1)]; [ball(mat('#f0a49a', None, .9), (s * .25, -.93, 1.08), (.07, .03, .05)) for s in (-1, 1)]; tube([(.07 * math.sin(a), -1.01, 1.06 - .05 * math.cos(a)) for a in np.linspace(-1.3, 1.3, 12)], .018, mat('#7a4a3a'))
    for s in (-1, 1): ball(sk, (s * .52, -.62, 1.22), (.2, .07, .1), (0, s * .4, 0)); tube([(s * (.42 + .17 * (1 - t / 9) * math.cos(t)), -.72, 1.48 + .18 * (1 - t / 9) * math.sin(t)) for t in np.linspace(1.6, 7.2, 30)], .07, mat('#c99a62', '#e3bf8c', .7, 6), radii=np.linspace(1.1, .4, 30))
    tube([(.5 * math.cos(a), -.45 + .42 * math.sin(a) * .5, .86) for a in np.linspace(math.pi, TAU, 20)], .06, yarn('#d8404f')); ball(gold(3), (0, -.75, .78), .1)
def ny_shime():
    P = [(.95 * math.cos(a), -.05, .25 + .95 * math.sin(a)) for a in ring(90, -math.pi / 2)]; cord(P, .24, ['#d9b56c', '#ecd196', '#cfa85c'], 1.1, True, 3); rnd = random.Random(3); y = yarn('#ddbb7c')
    for s in (-1, 1): [tube([(s * .12, -.1, -.7), (s * (.2 + .1 * k / 6 + .1), -.12, -1.1), (s * (.25 + .075 * k), -.12, -1.65 + rnd.uniform(-.06, .06))], .035, y) for k in range(8)]
    w = mat('#fffdf6', None, .9); [box(w, (s * (.55 + .13 * k), -.3 - .01 * k, -.75 - .27 * k), (.26, .03, .27), (0, 0, 0), bevel=.01) for s in (-1, 1) for k in range(4)]; g = mat('#3c7550', '#6ba877'); [leaf((0, -.55), a, .75, g, -.35) for a in (.35, 1.0, 2.14, 2.8)]
    ball(mat('#ee8f2f', '#f7a94c', .45, 20, .15), (0, -.52, -.55), .27); r = mat('#d8404f', None, .85, 3, .2)
    for s in (-1, 1): plate(soft([(s * .1, -.92), (s * .52, -.68), (s * .62, -1.0), (s * .5, -1.22), (s * .1, -1.0)], 5), -.5, -.36, r, .06)
    ball(r, (0, -.5, -.95), .12); [_bloom((x, -.36, z), c, .24) for x, z, c in ((-.62, .95, '#ef8f9c'), (-.86, .62, '#fff6ee'), (.74, .86, '#d8505f'))]
def ny_hago():
    w = wood('#d9b98a', '#efd6a8', 'z'); plate([(-.62, 1.5), (.62, 1.5), (.34, -.55), (.13, -.7), (.13, -1.6), (-.13, -1.6), (-.13, -.7), (-.34, -.55)], -.1, .06, w, .05); f = mat('#d8404f', '#e2606c', .9, 3, .2)
    plate([(-.5, 1.38), (.5, 1.38), (.28, -.42), (-.28, -.42)], -.13, -.08, mat('#fbeed2', None, .9), .02); [_bloom((x, -.2, z), c, r) for x, z, c, r in ((-.08, .85, '#d8404f', .5), (.2, .25, '#ef8f9c', .34), (-.14, -.12, '#fff6ee', .26))]; leaf((.1, 1.1), .6, .4, mat('#4f8a45', '#8dbb5e'), -.16); tube([(0, -.1, -1.55), (.25, -.15, -1.75), (.35, -.15, -2.0)], .035, yarn('#d8404f'))
    ball(mat('#2c1c14', None, .3), (.85, -.2, -.75), .13); [leaf((.85, -.68), a, .55, mat(c, None, .8), -.2 - .02 * k) for k, (a, c) in enumerate(((1.0, '#fffdf6'), (1.35, '#ef8f9c'), (1.75, '#fffdf6'), (2.1, '#7fbcd6')))]
def ny_koma():
    def koma(p, s, cs, tilt):
        e = bpy.data.objects.new('e', None); add(e); prof = [(.05, 0), (.3, .22), (.62, .45), (.78, .62), (.76, .74), (.5, .82), (.2, .86), (.0, .86)]
        for (a, b), c in zip(zip(prof, prof[1:]), cs * 3): lathe([a, b], mat(c, None, .35), n=50).parent = e
        o = tube([(0, 0, .8), (0, 0, 1.5)], .065, wood('#b98350', '#dcae78', 'z')); o.parent = e; e.location = p; e.scale = (s,) * 3; e.rotation_euler = tilt
    koma((-.35, 0, 0), .95, ['#d8404f', '#fff1da', '#5f9f6a', '#f0b84f'], (.12, .1, 0)); koma((.62, -.35, .05), .72, ['#5b7fc0', '#fff1da', '#d8404f', '#fff1da'], (.1, .75, 0)); tube([(-.9 + .1 * t, -.75 + .12 * math.sin(t * 1.3), .05) for t in np.linspace(0, 16, 60)], .035, yarn('#fff1da'))
def ny_tako():
    plate(rr(1.9, 2.3, .06), -.06, .0, mat('#fff8e8', None, .9, 3, .1), .02); plate(rr(1.7, 2.1, .06), -.08, -.03, mat('#d8404f', '#e2606c', .9, 3, .15), .02); ball(mat('#fff8e8', None, .9), (0, -.08, .05), (.72, .05, .72)); relief('meri_happy', 1.25, (0, -.13, -.56), .2)
    w = wood('#c99a5c', '#e3bf86', 'z'); [tube([(-.95 * s, -.1, 1.15), (-.8 * s, -.1, 1.0)], .04, w) for s in (-1, 1)]
    for s in (-1, 1): [plate([(s * .55 + .1 * math.sin(k * 1.3 + s) - .1, -1.15 - k * .3), (s * .55 + .1 * math.sin(k * 1.3 + s) + .1, -1.15 - k * .3), (s * .55 + .1 * math.sin((k + 1) * 1.3 + s) + .1, -1.47 - k * .3), (s * .55 + .1 * math.sin((k + 1) * 1.3 + s) - .1, -1.47 - k * .3)], -.05, -.01, mat('#fff8e8' if k % 2 else '#f0b84f', None, .9), .01) for k in range(4)]
def ny_shishi():
    r = mat('#d23c42', '#e25a58', .35, 3); g = gold(3); lathe([(0, 0), (1.0, 0), (1.05, .25), (.85, .75), (0, .9)], yarn('#4f8a6a'), n=50); [ball(mat('#fff1da'), (.98 * math.cos(a), .98 * math.sin(a), .3), (.12, .08, .12)) for a in np.linspace(math.pi + .3, TAU - .3, 6)]
    box(r, (0, -.15, 1.3), (1.35, 1.0, .75), bevel=.22); box(r, (0, -.3, .78), (1.2, .85, .28), bevel=.1); [box(mat('#fffdf6', None, .4), (x, -.7, z), (.16, .08, .14), bevel=.02) for x in np.linspace(-.45, .45, 6) for z in (.88,)]; ball(g, (0, -.72, 1.3), (.26, .16, .18)); [ball(mat('#3a1a16'), (s * .1, -.87, 1.28), .04) for s in (-1, 1)]
    for s in (-1, 1): ball(mat('#fffdf6', None, .3), (s * .36, -.6, 1.55), (.2, .14, .2)); ball(mat('#2c1c14', None, .2), (s * .34, -.73, 1.55), .09); tube([(s * .14, -.66, 1.75), (s * .36, -.66, 1.86), (s * .62, -.58, 1.76)], .06, g); ball(r, (s * .78, 0, 1.55), (.22, .1, .26), (0, s * .5, 0))
    w = yarn('#fffaf0'); [tube([(x, .1, 1.62), (x * 1.15, .05 - .1 * k, 1.95), (x * 1.5, -.05 - .15 * k, 1.85 - .05 * k)], .06, w) for x in np.linspace(-.6, .6, 13) for k in range(2)]
# ==== 家具と小物 ====
def loft(cs, w, d, h, p, bev=.2, r=.07, nu=26, nv=10, col=None):
    """編んだカバーのかかった箱。手前の面だけ編み目"""
    x, y, z = p; box(yarn(cs[0]), (x, y, z + h / 2), (w, d, h), bevel=bev); knitted(lambda u, v: (x + (u - .5) * (w - bev * .6), y - d / 2 - .02 + .18 * (2 * abs(u - .5)) ** 8, z + bev * .4 + v * (h - bev * .8)), nu, nv, [yarn(c) for c in cs], col or (lambda i, j: 0), r)
def f_sofa():
    w = wood('#8a5d3c', '#b98458', 'z'); [lathe([(0, 0), (.1, 0), (.14, .35), (0, .35)], w, (x, y, 0)) for x in (-1.6, 1.6) for y in (-.5, .5)]; c, c2 = '#7fa3a0', '#93b5b0'
    loft([c], 3.5, .6, 1.5, (0, .5, .9), .28, .08, 34, 14); loft([c], 3.2, 1.3, .55, (0, -.05, .3), .2, .08, 32, 5); [box(yarn(c2), (s * .78, -.12, .98), (1.5, 1.2, .36), bevel=.16) for s in (-1, 1)]
    for s in (-1, 1): loft([c], .55, 1.45, 1.05, (s * 1.75, 0, .3), .24, .08, 5, 10)
    P = [(-1.05, .02, 1.5), (1.05, .02, 1.5)]; box(yarn('#e9b85c'), P[0], (.75, .3, .75), (-.25, .25, 0), .14); box(yarn('#d9828a'), P[1], (.75, .3, .75), (-.25, -.3, 0), .14); [ball(yarn('#fff1da'), (-1.05 + a, -.2, 1.45 + b), .06) for a in (-.18, 0, .18) for b in (-.18, 0, .18)]
def f_rock():
    w = wood('#8a5d3c', '#b98458', 'z')
    for s in (-1, 1): tube([(s * .85, 1.25 * math.sin(a), 1.35 - 1.25 * math.cos(a) - .02) for a in np.linspace(-.95, .95, 24)], .085, w); [tube([(s * .8, y, .1 + .1 * abs(y)), (s * .8, y * .9, 1.0)], .075, w) for y in (-.6, .6)]; tube([(s * .85, -.75, 1.55), (s * .85, .5, 1.6)], .09, w); tube([(s * .85, -.62, 1.0), (s * .85, -.62, 1.55)], .06, w); tube([(s * .75, .55, 1.0), (s * .78, .85, 3.0)], .09, w)
    tube([(x, .85, 3.0 + .22 * math.cos(x * 2)) for x in np.linspace(-.8, .8, 16)], .13, w); [tube([(x, .58, 1.1), (x, .84, 3.05)], .05, w) for x in (-.45, -.15, .15, .45)]; box(w, (0, 0, 1.0), (1.75, 1.4, .14), bevel=.05); box(yarn('#e3a9a4'), (0, -.05, 1.18), (1.5, 1.25, .28), bevel=.13)
    M = [yarn(c) for c in ('#f3e4c8', '#d9727f', '#7fa3a0', '#e9b85c')]; knitted(lambda u, v: ((u - .5) * 1.35, .45 + .3 * v, 1.55 + v * 1.45), 14, 14, M, lambda i, j: (i // 3 + j // 3) % 4, .075); [tube([(-.62 + i * .115, .45, 1.55), (-.62 + i * .115, .4, 1.36)], .03, M[0]) for i in range(12)]
def f_piano():
    w = wood('#7a4e38', '#9c6b4e'); d = wood('#6a4230', '#85583f'); box(w, (0, .35, 1.35), (3.4, .9, 2.7), bevel=.07); box(d, (0, .2, 2.75), (3.6, 1.2, .14), bevel=.05); box(w, (0, -.45, 1.2), (3.4, .9, .22), bevel=.05); [lathe([(0, 0), (.13, 0), (.09, .3), (.14, .8), (0, 1.1)], w, (s * 1.55, -.75, 0)) for s in (-1, 1)]
    ky, bk = mat('#fffaf0', None, .3), mat('#2f2624', None, .3); [box(ky, (-1.5 + i * .2, -.62, 1.36), (.18, .52, .1), bevel=.015) for i in range(16)]; [box(bk, (-1.4 + i * .2, -.5, 1.44), (.1, .32, .1), bevel=.015) for i in range(15) if i % 7 not in (2, 6)]; box(d, (0, -.2, 1.85), (1.5, .08, .1), bevel=.02)
    box(mat('#fdf5e4', None, .9), (-.36, -.18, 2.25), (.68, .03, .75), (-.12, 0, 0), .01); box(mat('#fdf5e4', None, .9), (.36, -.18, 2.25), (.68, .03, .75), (-.12, 0, 0), .01); [box(yarn(['#e58f94', '#8fb573', '#eec05c'][(i + j) % 3]), (x - .22 + i * .145, -.24 + j * .02, 2.02 + j * .15), (.1, .04, .1), bevel=.01) for x in (-.36, .36) for i in range(4) for j in range(4)]
    V = [(x, -.42 + .0, 2.84) for x in ()]; w2 = yarn('#fff8ee'); [tube([(x + .18 * math.cos(a), -.42, 2.62 + .18 * math.sin(a)) for a in np.linspace(math.pi, TAU, 12)], .035, w2) for x in np.arange(-1.6, 1.7, .36)]; box(w2, (0, .2, 2.84), (3.4, 1.15, .04), bevel=.01); _cup0b((1.2, .1, 2.86)); yarnball((-1.15, .1, 3.12), .28, '#e9737c', tail=False); yarnball((-.62, .1, 3.06), .22, '#7fbcd6', tail=False, seed=4)
def _cup0b(p): lathe([(0, 0), (.22, 0), (.16, .1), (.2, .42), (.24, .46), (.18, .46), (0, .4)], mat('#8fb3ad', '#a5c5bf', .3), p); [_bloom((p[0] + dx, p[1] - .05, p[2] + z), c, .18) for dx, z, c in ((-.16, .62, '#f2a6b0'), (.16, .66, '#fff3df'), (0, .86, '#f7d27a'))]
def f_canopy():
    w = wood('#a87a52', '#d3a677', 'z'); [lathe([(0, 0), (.13, 0), (.1, .2), (.1, 4.4), (.14, 4.5), (0, 4.65)], w, (x, y, 0)) for x in (-2.2, 2.2) for y in (-.95, .95)]; [ball(gold(3), (x, y, 4.75), .14) for x in (-2.2, 2.2) for y in (-.95, .95)]; box(w, (-2.2, 0, 1.2), (.16, 1.8, 1.6), bevel=.07); box(w, (0, 0, .6), (4.4, 1.9, .3), bevel=.05); box(mat('#fff6e6', None, .95, 3, .2), (0, 0, 1.0), (4.2, 1.8, .5), bevel=.2); box(mat('#fffaf0', None, .95, 3, .2), (-1.55, 0, 1.4), (.95, 1.35, .42), bevel=.19)
    M = [yarn(c) for c in ('#b9a3dd', '#fff3df', '#f2a6b0')]; box(M[0], (.6, 0, 1.03), (2.9, 1.98, .6), bevel=.1); knitted(lambda u, v: (-.85 + 2.9 * u, -1.03, .75 + .58 * v), 28, 6, M, lambda i, j: 1 if (i + j) % 6 == 0 or (i - j) % 6 == 0 else 0, .07); knitted(lambda u, v: (-.85 + 2.9 * u, -1.0 + 1.9 * v, 1.38), 28, 18, M, lambda i, j: 1 if (i + j) % 6 == 0 or (i - j) % 6 == 0 else 0, .07)
    cu = mat('#f7d9de', '#fbe6e8', .95, 3, .2, trans=.25, bscale=50)
    for s in (-1, 1):
        V = []; n = 40
        for i in range(n + 1):
            t = i / n
            for j in range(15): v = j / 14; k = 1.0 * (1 - .55 * math.sin(math.pi * v ** .8 * .82) ** 2); V.append((s * (2.2 - t * k * 1.15), -1.05 - .07 * math.sin(t * 24), 4.35 - v * 3.7))
        obj(mesh(V, [(i * 15 + j, (i + 1) * 15 + j, (i + 1) * 15 + j + 1, i * 15 + j + 1) for i in range(n) for j in range(14)], cu, True)).modifiers.new('s', 'SOLIDIFY').thickness = .03; ball(yarn('#d9728a'), (s * 1.95, -1.15, 2.05), (.28, .12, .1))
    [tube([(-2.2 + 4.4 * t, y, 4.4) for t in (0, 1)], .06, w) for y in (-.95, .95)]; [plate([(x + .3 * math.cos(a), 4.42 + .34 * math.sin(a)) for a in np.linspace(math.pi, TAU, 14)], -1.12, -1.05, yarn(['#f2a6b0', '#fff3df'][i % 2]), .02) for i, x in enumerate(np.linspace(-1.92, 1.92, 8))]; plate(star(5, .36, .18, (0, 4.5)), -1.3, -1.15, gold(3), .04)
def f_tank():
    w = wood('#8a5d3c', '#b98458'); box(w, (0, 0, .5), (3.1, 1.2, 1.0), bevel=.06); [box(wood('#a87a52', '#cc9d6e'), (s * .75, -.6, .5), (1.35, .06, .78), bevel=.03) for s in (-1, 1)]; [ball(gold(3), (s * .2, -.68, .55), .07) for s in (-1, 1)]; box(mat('#9fd6e2', '#c6ecf0', .3, 1.2, emit=.35), (0, .3, 1.95), (2.8, .5, 1.7), bevel=.05); box(mat('#e8d3a4', '#f3e4c0', .95, 8, .4), (0, -.1, 1.15), (2.85, .9, .2), bevel=.08)
    for x, h, c in ((-1.1, 1.0, '#6fae5c'), (-.85, .7, '#4f9a78'), (1.05, 1.15, '#6fae5c'), (.8, .6, '#d9828a')): [tube([(x + d + .08 * math.sin(t * 7 + d * 9), -.2 + d, 1.2 + h * t) for t in np.linspace(0, 1, 14)], .055, yarn(c), radii=np.linspace(1.2, .5, 14)) for d in (-.09, 0, .09)]
    for x, z, s, c, c2 in ((-.35, 2.1, .3, '#f08a4b', '#fff3df'), (.45, 1.75, .24, '#f3c04c', '#fff3df'), (.25, 2.45, .2, '#b9a3dd', '#f2a6b0')): d = 1 if x < .3 else -1; ball(yarn(c), (x, -.35, z), (s, s * .5, s * .7)); ball(yarn(c2), (x, -.36, z), (s * .22, s * .52, s * .68)); plate([(x - d * s * .8, z), (x - d * s * 1.6, z + s * .6), (x - d * s * 1.6, z - s * .6)], -.42, -.32, yarn(c), .03); ball(mat('#2c1c14', None, .2), (x + d * s * .6, -.35 - s * .42, z + s * .15), .04)
    [ball(mat('#f4fdff', None, .1, emit=.4), (-.7 + .1 * math.sin(k * 2), -.35, 1.6 + k * .22), .035 + .012 * (k % 3)) for k in range(5)]; m = mat('#e9f3f2', None, .2); [tube([(x, -.55, 1.05), (x, -.55, 2.85)], .045, m) for x in (-1.45, 1.45)]; box(w, (0, 0, 2.88), (3.05, 1.15, .13), bevel=.04); lathe([(0, 0), (.12, 0), (.2, .25), (0, .25)], yarn('#e9737c'), (1.0, 0, 2.95)); [leaf((1.0, 3.15), a, .5, mat('#5f9a45', '#8dbb5e'), -.1) for a in (.6, 1.4, 2.3)]
def f_carousel():
    g = gold(3); r = mat('#d9727f', '#e48a94', .6, 3); c = mat('#fff4e2', None, .6); lathe([(0, 0), (1.75, 0), (1.8, .12), (1.7, .3), (0, .3)], r, n=64); lathe([(1.7, .3), (1.72, .36), (1.6, .42), (0, .42)], g, n=64); lathe([(0, .4), (.3, .4), (.26, 1.4), (.3, 2.9), (0, 2.9)], c, n=40); [tube([(.3 * math.cos(a + t * 5), .3 * math.sin(a + t * 5), .5 + 2.3 * t) for t in np.linspace(0, 1, 40)], .04, r) for a in ring(3)]
    n = 16
    for k in range(n):
        m = mat('#d9727f', None, .9, 3, .2) if k % 2 else mat('#fff4e2', None, .9, 3, .2); V = []; aa = np.linspace(k, k + 1, 6) * TAU / n
        for q, z in ((0, 4.0), (.5, 3.62), (1.1, 3.3), (1.8, 3.02), (1.82, 2.78)): V += [(q * math.cos(a), q * math.sin(a), z) for a in aa]
        obj(mesh(V, [(j * 6 + i, j * 6 + i + 1, j * 6 + 7 + i, j * 6 + 6 + i) for j in range(4) for i in range(5)], m, True)); a = (k + .5) * TAU / n; ball(m, (1.82 * math.cos(a), 1.82 * math.sin(a), 2.78), (.33, .33, .2) if 0 else (.3, .3, .17)); ball(mat('#ffe9a8', None, .3, emit=1.2), (1.95 * math.cos(a), 1.95 * math.sin(a), 3.0), .055)
    tube([(1.83 * math.cos(a), 1.83 * math.sin(a), 3.02) for a in ring(60)], .05, g, True); ball(g, (0, 0, 4.12), .16); yarnball((0, 0, 4.42), .24, '#eec05c', tail=False)
    [tube([(x, y, .4), (x, y, 2.9)], .045, g) for x, y in ((-1.12, -.85), (1.12, -.85), (0, -1.45), (-1.3, .5), (1.3, .5))]; [relief(w, q, (x, y, z), .35) for w, q, x, y, z in (('pocha_happy', 1.35, -1.08, -.95, .95), ('budou_happy', 1.15, 1.08, -.95, 1.15), ('meri_happy', 1.3, 0, -1.55, .62))]
def f_house():
    cottage((0, 0, 0), 1)
    [flower((x, y, .32), .13, c, i) for i, (x, y, c) in enumerate(((-1.2, -.9, '#ffc9d6'), (-1.0, -1.15, '#fffaf0'), (1.05, -1.0, '#ffe39a'), (1.3, -.75, '#ffc9d6'), (.82, -1.2, '#fffaf0')))]
def f_kotatsu():
    M = [yarn(c) for c in ('#c9485a', '#fff1da', '#3f6288')]; 
    def fr(u, v): x = (u - .5) * 2; k = 1.35 + .75 * (1 - v) ** 1.6; return (x * k + 0, -(.85 + .75 * (1 - v) ** 1.6) + .05 * math.sin(u * 30) * (1 - v), .05 + 1.0 * v)
    V = []; n = 40; lathe([(0, 0)] * 2 + [(1, 0)], M[0], s=(.01, .01, .01)); q = lambda t, z: (1.35 + .75 * (1 - z) ** 1.6, .85 + .75 * (1 - z) ** 1.6)
    for j in range(9):
        z = j / 8; a, b = q(0, z)
        for t in ring(64): c, s = math.cos(t), math.sin(t); V.append((a * abs(c) ** .35 * (1 if c > 0 else -1), b * abs(s) ** .35 * (1 if s > 0 else -1), .02 + 1.02 * z))
    obj(mesh(V, [(j * 64 + i, j * 64 + (i + 1) % 64, (j + 1) * 64 + (i + 1) % 64, (j + 1) * 64 + i) for j in range(8) for i in range(64)], M[0], True)); knitted(lambda u, v: (lambda p: (p[0], p[1] - .06, p[2]))(fr(u, v)), 38, 11, M, lambda i, j: 1 if j in (2, 8) else 2 if (i % 6 == 3 and j in (4, 6)) or (i % 6 in (2, 4) and j == 5) else 1 if i % 6 == 3 and j == 5 else 0, .085)
    w = wood('#a87449', '#cf9d6e'); box(w, (0, 0, 1.14), (3.0, 1.95, .16), bevel=.06); lathe([(0, 0), (.3, 0), (.5, .22), (.46, .22), (.28, .05), (0, .05)], wood('#c99a68', '#e6c090'), (-.4, 0, 1.22), n=40); [ball(mat('#ee8f2f', '#f7a94c', .45, 20, .15), (-.4 + x, y, 1.42 + z), (.17, .17, .14)) for x, y, z in ((-.2, -.08, 0), (.18, -.1, 0), (0, .18, 0), (0, -.02, .22))]; lathe([(0, 0), (.15, 0), (.2, .32), (.16, .32), (0, .26)], mat('#7fa3a0', '#9cc0ba', .3), (.7, -.25, 1.22))
def s_music():
    w = wood('#8a5d3c', '#b98458'); box(w, (0, 0, .3), (1.5, 1.05, .6), bevel=.07); box(gold(3), (0, -.53, .3), (1.2, .03, .06), bevel=.01); box(w, (0, .52, 1.05), (1.5, .1, 1.0), (.15, 0, 0), .05); box(mat('#e3a9a4', None, .95), (0, .46, 1.05), (1.3, .05, .8), (.15, 0, 0), .02); lathe([(0, .6), (.45, .6), (.45, .66), (0, .67)], gold(3), n=40); relief('pocha_happy', .85, (0, -.1, .66), .35); tube([(.75, 0, .3), (1.0, 0, .3), (1.0, 0, .5)], .05, gold(3)); ball(yarn('#d9727f'), (1.0, 0, .55), .1)
def s_globe():
    w = wood('#7a4e38', '#a5744f'); lathe([(0, 0), (.45, 0), (.42, .1), (.12, .18), (.1, .35), (0, .4)], w); ball(yarn('#7fb6cf'), (0, 0, .98), .52); rnd = random.Random(5)
    for a, t, q in ((-1.9, .3, .24), (-1.4, .1, .2), (-1.1, -.3, .22), (-2.1, -.35, .17), (-.7, .4, .2), (-1.6, .75, .18), (-1.55, -.75, .16)): ball(yarn('#93c07a'), (.42 * math.cos(t) * math.cos(a), .42 * math.cos(t) * math.sin(a), .98 + .42 * math.sin(t)), (q, .14, q * .8))
    tube([(.62 * math.sin(a), 0, .98 - .62 * math.cos(a)) for a in np.linspace(.0, 2.8, 30)], .045, gold(3)); [ball(gold(3), p, .06) for p in ((0, 0, .4), (.2, 0, 1.57))]
def s_teapot():
    c = mat('#f3b7bd', '#f9ced2', .3, 2); lathe([(0, 0), (.32, 0), (.58, .3), (.52, .68), (.3, .85), (0, .88)], c, n=48); lathe([(0, .85), (.28, .85), (.16, .98), (0, 1.0)], c); ball(yarn('#eec05c'), (0, 0, 1.05), .1); tube([(.5, 0, .4), (.78, 0, .55), (.88, 0, .88)], .09, c, radii=[1.3, 1, .75]); tube([(-.5 - .26 * math.sin(a), 0, .48 + .24 * math.cos(a)) for a in np.linspace(0, math.pi, 14)], .06, c)
    M = [yarn('#7fa3a0'), yarn('#fff3df')]; knitted(lambda u, v: ((.6 - .5 * (v - .42) ** 2) * math.sin((u - .5) * 3.1), -(.6 - .5 * (v - .42) ** 2) * math.cos((u - .5) * 3.1), .14 + v * .48), 22, 6, M, lambda i, j: 1 if j in (1, 4) else 0, .045); _bloom((0, -.66, .4), '#fff3df', .2)
def s_candle():
    for x, h, c in ((-.42, .75, '#f6e3b8'), (.08, 1.05, '#f3c9c4'), (.5, .5, '#cfe0d4')): lathe([(0, .08), (.19, .08), (.18, h), (.12, h - .03), (0, h - .05)], mat(c, None, .5), (x, 0, 0)); tube([(x, 0, h - .05), (x, 0, h + .08)], .015, mat('#5a4030')); lathe([(0, 0), (.055, .08), (.03, .2), (0, .3)], mat('#ffd98a', '#ffb04a', .5, 2, emit=2.2), (x, 0, h + .04)); lamp((x, -.5, h + .3), 2.5)
    lathe([(0, 0), (.82, 0), (.86, .08), (0, .08)], wood('#a87a52', '#cc9d6e'), s=(1, .55, 1), n=50); g = mat('#4f8a45', '#8dbb5e'); [leaf((x, .12), a, .34, g, -.38) for x, a in ((-.6, .3), (-.2, 2.8), (.3, .4), (.65, 2.6))]; [ball(mat('#d8404f', None, .3), (x, -.45, .13), .06) for x in (-.35, .1, .5)]
def s_sheepdoll(): ny_sheep()
def s_cakes():
    lathe([(0, 0), (.45, 0), (.4, .06), (.2, .12), (.18, .32), (.75, .38), (.78, .44), (0, .42)], mat('#fff6ea', None, .3), n=50); lathe([(0, .42), (.55, .42), (.55, .62), (0, .62)], yarn('#e0b67c'), n=40); lathe([(0, .62), (.57, .62), (.57, .7), (0, .7)], yarn('#fff8ee'), n=40); lathe([(0, .7), (.55, .7), (.54, .9), (0, .9)], yarn('#e0b67c'), n=40); [ball(yarn('#fff8ee'), (.44 * math.cos(a), .44 * math.sin(a), .97), .13) for a in ring(10)]; ball(yarn('#fff8ee'), (0, 0, .92), (.5, .5, .09))
    [(ball(yarn('#dc4257'), (.3 * math.cos(a), .3 * math.sin(a), 1.12), (.12, .12, .15)), ball(mat('#5f9a45'), (.3 * math.cos(a), .3 * math.sin(a), 1.25), (.08, .08, .03))) for a in ring(5, -1.57)]
def w_cuckoo():
    w = wood('#8a5d3c', '#b98458', 'z'); d = wood('#6b4430', '#8c5e42'); plate([(-.85, -.8), (.85, -.8), (.85, .55), (0, 1.25), (-.85, .55)], -.25, .1, w, .05); [box(d, (s * .52, -.2, .98), (1.45, .5, .14), (0, s * .69, 0), .04) for s in (-1, 1)]; lathe([(0, 0), (.5, 0), (.5, .06), (0, .06)], mat('#fff4dc'), (0, -.25, -.18), r=(math.pi / 2, 0, 0), n=48); [ball(mat('#c94f64' if k % 3 == 0 else '#8a5d3c'), (.4 * math.cos(k * .5236), -.33, -.18 + .4 * math.sin(k * .5236)), .045 if k % 3 == 0 else .025) for k in range(12)]; tube([(0, -.35, -.18), (-.2, -.35, .02)], .03, d); tube([(0, -.36, -.18), (.08, -.36, .16)], .025, d)
    plate([(.2 * math.cos(a), .58 + .2 * math.sin(a)) for a in ring(24)], -.3, -.2, mat('#5a3a2a'), .02); ball(yarn('#7fbcd6'), (0, -.45, .55), (.15, .17, .14)); ball(yarn('#7fbcd6'), (0, -.55, .7), .11); lathe([(0, 0), (.04, 0), (0, .12)], mat('#f0a84f'), (0, -.64, .69), r=(math.pi / 2, 0, 0)); [ball(mat('#2c1c14'), (s * .05, -.65, .73), .02) for s in (-1, 1)]
    g = mat('#4f8a45', '#8dbb5e'); [leaf((s * .72, -.62), a if s > 0 else math.pi - a, .4, g, -.28) for s in (-1, 1) for a in (.5, 1.3, 2.2)]; [(tube([(s * .35, -.1, -.8), (s * .35, -.1, -1.5 - .2 * s)], .02, d), lathe([(0, 0), (.12, .06), (.13, .22), (.09, .38), (0, .46)], mat('#a5703c', '#c98f52', .7, 8, .5), (s * .35, -.1, -1.95 - .2 * s))) for s in (-1, 1)]
def w_flags():
    cs = ['#e9737c', '#fff1da', '#7fa3a0', '#eec05c', '#b9a3dd', '#fff1da', '#8fb573']; Y = lambda x: .55 - .55 * math.cos(x / 2.1 * math.pi / 2); tube([(x, -.05, Y(x) ) for x in np.linspace(-2.1, 2.1, 40)], .035, yarn('#a5653a'))
    for i, c in enumerate(cs):
        x = -1.8 + i * .6; z = Y(x) - .03; M = [yarn(c), yarn('#fff8ee' if c != '#fff1da' else '#d9828a')]; knitted(lambda u, v, x=x, z=z: (x + (u - .5) * .54 * max(.06, v), -.08, z - .72 + .72 * v), 7, 9, M, (lambda i, j: 1 if j == 7 else 0), .042); plate([(x - .25, z), (x + .25, z), (x, z - .7)], -.06, .0, M[0], .01)
def w_dream():
    w = yarn('#c98f5a'); R = .85; cord([(R * math.cos(a), -.05, .55 + R * math.sin(a)) for a in ring(80)], .09, ['#c98f5a', '#e0b67c'], 2, True); th = yarn('#fff8ee')
    for k, (r0, r1) in enumerate(((.85, .58), (.58, .34), (.34, .14))): n = 12; [tube([(r0 * math.cos(a), -.06, .55 + r0 * math.sin(a)), (r1 * math.cos(a + math.pi / n), -.07, .55 + r1 * math.sin(a + math.pi / n)), (r0 * math.cos(a + TAU / n), -.06, .55 + r0 * math.sin(a + TAU / n))], .018, th) for a in ring(n, k * math.pi / n)]
    ball(mat('#7fbcd6', '#b5e0ec', .1), (0, -.1, .55), .12); [ball(mat(c, None, .2), (.46 * math.cos(a), -.1, .55 + .46 * math.sin(a)), .06) for a, c in ((.5, '#e9737c'), (2.4, '#eec05c'), (4.2, '#a98fd0'))]
    for x, l, c in ((-.55, .55, '#e3a9a4'), (0, .85, '#7fa3a0'), (.55, .55, '#eec05c')): z = .55 - math.sqrt(R * R - x * x); tube([(x, -.05, z), (x, -.05, z - l)], .02, th); [ball(mat(b, None, .3), (x, -.06, z - q), .07) for q, b in ((.18, '#fff1da'), (.33, c))]; m = mat(c, '#fff3e4', .8, 2, .1); plate(soft([(x, z - l), (x + .15, z - l - .3), (x + .1, z - l - .62), (x, z - l - .8), (x - .1, z - l - .62), (x - .15, z - l - .3)], 4), -.08, -.03, m, .02); tube([(x, -.1, z - l), (x, -.1, z - l - .72)], .015, th)
def w_mirror():
    g = wood('#a87a52', '#d3a677'); o = lambda k, dy=0: [(k * .85 * math.cos(a), k * 1.15 * math.sin(a) + dy) for a in ring(60)]; plate(o(1.0), -.12, .05, g, .08); plate(o(.8), -.14, -.1, mat('#cfe6ee', '#f2fbfd', .08, .8, emit=.15), .01); [tube([(x - .1, -.16, z - .35), (x + .2, -.16, z + .2)], .03, mat('#ffffff', None, .3, emit=.5)) for x, z in ((-.2, .35), (0, .25))]
    for i, a in enumerate(ring(14, .2)): _bloom((.9 * .92 * math.cos(a), -.2, 1.15 * .92 * math.sin(a)), ['#f2a6b0', '#fff3df', '#b9a3dd', '#f7d27a'][i % 4], .24 if i % 2 else .19)
    gl = mat('#5f9a45', '#8dbb5e'); [leaf((.86 * math.cos(a), 1.1 * math.sin(a)), a + .8, .3, gl, -.14) for a in ring(14, .42)]
FL2 = {'kadomatsu': (ny_kado, 2.9, 4), 'hitsuji': (ny_sheep, 2.3, 2.2), 'koma': (ny_koma, 2.6, 1.9), 'shishi': (ny_shishi, 2.35, 2.5),
 'sofa': (f_sofa, 4.7, 3), 'rocking': (f_rock, 2.6, 3.9), 'piano': (f_piano, 4, 4.1), 'canopy': (f_canopy, 5.2, 5.6), 'tank': (f_tank, 3.5, 4.1), 'carousel': (f_carousel, 4.5, 5.4), 'house': (f_house, 3.9, 4.6), 'kotatsu': (f_kotatsu, 4.8, 2.8),
 'musicbox': (s_music, 2.4, 2), 'globe': (s_globe, 1.6, 2), 'teapot': (s_teapot, 2.2, 1.5), 'candle': (s_candle, 2.1, 1.7), 'cake': (s_cakes, 1.9, 1.8)}
WL2 = {'shimekazari': (ny_shime, 2.9, 3.8), 'hagoita': (ny_hago, 2.6, 4.2), 'tako': (ny_tako, 2.3, 5), 'cuckoo': (w_cuckoo, 2.5, 4.6), 'flags': (w_flags, 4.7, 1.9), 'dream': (w_dream, 2.3, 4), 'mirror': (w_mirror, 2.4, 2.9)}
FL.update(FL2); WL.update(WL2)
for k, (f, w, h) in FL2.items(): JOBS['it-' + k] = lambda k=k, f=f, w=w, h=h: sprite('it-' + k, f, w, h, 130 if w < 2.4 else 100)
for k, (f, w, h) in WL2.items(): JOBS['it-' + k] = lambda k=k, f=f, w=w, h=h: onwall('it-' + k, f, w, h)
for k, (f, w, h) in WX.items(): JOBS['wr-' + k] = lambda k=k, f=f, w=w, h=h: onwall('wr-' + k, f, w, h)
if __name__ == '__main__':
    import time
    for k in [k for k in JOBS if k in sys.argv[1:]]:
        t = time.time()
        try: JOBS[k](); print(k, round(time.time() - t, 1), flush=True)
        except Exception: import traceback; traceback.print_exc(); print('NG', k, flush=True)
