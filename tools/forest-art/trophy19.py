# 19章・20章のトロフィー3つ。 python3 trophy19.py ch19 p-sweater ch20。書き出し方は trophy5.py と同じ
import trophy5
from trophy5 import *
def aurora():                                              # 光のカーテンの下の、ものほしの小さなセーター
    turf(1.35, .2); sn = mat('#ffffff', '#e8f1f8', .9, 3, .25, emit=.08); w = wood('#8a5d3c', '#b98458', 'z')
    # 光のカーテン。細い光のすじを、ひだのようにならべる。下が緑、上へいくほど、青と紫
    K = [mat(c, None, .6, 2, 0, emit=.9) for c in ('#7be8b0', '#7fdcc8', '#8cc6ee', '#aba6ec', '#c9a0e8')]
    for i in range(74):
        t = i / 73; x = -1.02 + 2.04 * t; y = .55 + .2 * math.sin(t * 9.5); z = 1.72 + .15 * math.sin(t * 7 + .6); h = (1.0 + .28 * math.sin(t * 11 + 1) + .1 * math.sin(t * 37)) * (math.sin(math.pi * (.1 + .8 * t)) ** .6)
        for k in range(5): tube([(x, y, z + h * k / 5), (x, y, z + h * (k + 1.02) / 5)], .018 * (1 - .13 * k), K[k])
    for s in (-1, 1): tube([(s * 1.12, -.1, .2), (s * 1.12, -.1, 1.75)], .07, w); ball(sn, (s * 1.12, -.1, 1.79), (.12, .12, .08))
    L = lambda t: Vector((-1.12 + 2.24 * t, -.12, 1.66 - .16 * math.sin(math.pi * t))); tube([L(t) for t in np.linspace(0, 1, 20)], .022, yarn('#f3e6cc'))
    for t, c, c2 in ((.2, '#d9656a', '#fff3dc'), (.5, '#3f9d99', '#fff3dc'), (.8, '#eab54a', '#fff3dc')):
        p = L(t); M = [yarn(c), yarn(c2)]
        knitted(lambda u, v: (p.x + (u - .5) * .5, p.y - .1 * math.sin(math.pi * u) - .02, p.z - .62 + v * .64), 12, 9, M, lambda i, j: 1 if j < 2 or j == 5 and i % 3 == 0 else 0, .034)
        box(M[0], (p.x, p.y, p.z - .3), (.48, .1, .6), bevel=.04)
        for g in (-1, 1): tube([(p.x + g * .2, p.y, p.z - .05), (p.x + g * .36, p.y - .02, p.z - .27)], .085, M[0]); tube([(p.x + g * .35, p.y - .02, p.z - .255), (p.x + g * .39, p.y - .02, p.z - .32)], .092, M[1]); ball(w, (p.x + g * .16, p.y - .03, p.z + .02), (.025, .05, .07))
    for x, y, r in ((-.75, -.55, .2), (.7, -.6, .24), (.2, -.75, .13)): ball(sn, (x, y, .24), (r, r, r * .6))
    spark([(-1.05, 2.85, .05), (.95, 2.95, .05), (.1, 3.1, .04)])
def plush():
    import sweater19, bpy
    from mathutils import Matrix
    turf(1.0, .2); old = set(bpy.data.objects); sweater19.all_(); bpy.context.view_layer.update(); k = Matrix.Translation((-.06, 0, .36)) @ Matrix.Scale(.112, 4)
    for o in set(bpy.data.objects) - old: o.matrix_world = k @ o.matrix_world
    spark([(-1.05, 2.5, .05), (1.08, 2.3, .045), (-1.1, 1.1, .04)])
def tailor():                                              # 仕立て屋さんの、人台（トルソー）と、まき尺
    turf(1.15, .2); w = wood('#8a5d3c', '#b98458', 'z'); M = [yarn('#7f8fd0'), yarn('#fff3dc')]
    tube([(0, 0, .2), (0, 0, .95)], .07, w); lathe([(0, 0), (.42, 0), (.4, .08), (.1, .16), (0, .16)], w, (0, 0, .2))
    P = [(.0, .5), (.12, .56), (.5, .42), (.95, .56), (1.2, .57), (1.36, .5), (1.47, .3), (1.55, .19), (1.7, .19)]
    def r(v):
        z = v * 1.7
        for (a, p), (b, q) in zip(P, P[1:]):
            if z <= b: return p + (q - p) * (z - a) / (b - a)
        return P[-1][1]
    lathe([(0, 0)] + [(q * .96, z) for z, q in P] + [(0, 1.7)], M[0], (0, 0, .85), n=48)
    knitted(lambda u, v: (r(v) * math.sin((u - .5) * 3.4), -r(v) * .98 * math.cos((u - .5) * 3.4), .85 + v * 1.7), 24, 27, M, lambda i, j: 1 if j < 3 or j > 23 or j in (7, 18) and i % 3 == 0 else 0, .047)
    ball(w, (0, 0, 2.62), (.13, .13, .13))
    y = mat('#ffd45e', None, .6)
    path = lambda g, t: (lambda v: (g * (.2 + .17 * min(1, t * 2.2)), -math.sqrt(max(.01, (r(v) + .07) ** 2 - (.2 + .17 * min(1, t * 2.2)) ** 2)) * .98, .85 + v * 1.7))(.86 - (.5 + .1 * g) * t)
    for g in (-1, 1): tube([path(g, t) for t in np.linspace(0, 1, 26)], .042, y); [box(mat('#5a4030', None, .8), Vector(path(g, t)) + Vector((0, -.04, 0)), (.06, .02, .014), bevel=.004) for t in np.linspace(.1, .95, 9)]
    yarnball((.78, -.5, .45), .25, '#e58f94', tail=False); yarnball((-.76, -.45, .4), .2, '#eec05c', tail=False)
    spark([(-.95, 2.4, .05), (.95, 2.25, .05), (1.0, 1.3, .04)])
trophy5.Q.clear(); trophy5.Q.update({'ch19': (aurora, 3.1, 3.5), 'p-sweater': (plush, 2.7, 3.2), 'ch20': (tailor, 2.6, 3.3)})
if __name__ == '__main__': trophy5.main(__file__)
