# 8章のトロフィー2つ。 python3 trophy8.py ch8 p-mine。書き出し方は trophy5.py と同じ
import trophy5
from trophy5 import *
HEART = ['.##.##.', '#######', '#######', '.#####.', '..###..', '...#...']
def slab(at, u, v, w, m):                                # u・v 方向に広がる、うすい板。w=厚み
    U, V = np.array(u, float), np.array(v, float); n = np.cross(U, V); n = n / np.linalg.norm(n) * w; c = np.array(at, float)
    P = [c + a * U + b * V + s * n for s in (0, 1) for a, b in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5))]
    F = [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    me = bpy.data.meshes.new('slab'); me.from_pydata([tuple(p) for p in P], [], F); me.update(); o = bpy.data.objects.new('slab', me); bpy.context.collection.objects.link(o); me.materials.append(m); return o
def chartdots(at, u, v, s, m, r):                        # 板の上に、ハートの編み図をならべる
    U, V = [np.array(q, float) / np.linalg.norm(q) for q in (u, v)]; n = np.cross(U, V)
    for j, row in enumerate(HEART):
        for i, c in enumerate(row):
            p = np.array(at, float) + U * (i - 3) * s + V * (2.5 - j) * s + n * .03; ball(m[c == '#'], tuple(p), r if c == '#' else r * .45)
def book():
    base(3, .95, .36); paper = mat('#fff8e6', '#f6e8c8', .9, 6, .05); cover = mat('#3f7a5a', '#5b9a74', .7, 8, .1); M = [mat('#d9bfa0', None, .9), yarn('#cf5a6e')]
    for s in (-1, 1):
        u = (s * .3 + .62, -.0, .0); u = (1.0, s * .28, 0); v = (0, .42, 1.0)
        c = (s * .53, .05, 1.12); slab((c[0], c[1] + .1, c[2]), (1.12, s * .31, 0), (0, .47, 1.12), -.07, cover); slab(c, u, v, -.1, paper)
        if s > 0: chartdots(c, u, v, .115, M, .052)
        else:
            U, V = [np.array(q, float) / np.linalg.norm(q) for q in (u, v)]; n = np.cross(U, V)
            for j in range(6): a = np.array(c) + V * (.36 - j * .14) + n * .02; k = .34 if j % 3 != 2 else .2; tube([tuple(a - U * .34), tuple(a - U * .34 + U * 2 * k)], .02, M[0])
    tube([(0, -.02, .62), (.03, -.3, .5), (.06, -.42, .36)], .035, yarn('#eec05c')); yarnball((-.62, -.5, .52), .19, '#7fbcd6', tail=False)
def desk():
    turf(1.1, .25); w = wood('#8a5d3c', '#b98458', 'z'); paper = mat('#fff8e6', '#f6e8c8', .9, 6, .05); M = [mat('#d9bfa0', None, .9), yarn('#7a6fc0')]
    for s in (-1, 1): tube([(s * .62, -.12, .2), (s * .14, .1, 2.2)], .055, w)
    tube([(0, .7, .2), (0, .12, 2.1)], .055, w); tube([(-.62, -.16, .78), (.62, -.16, .78)], .06, w)
    u, v = (1.1, 0, 0), (0, .24, 1.12); c = (0, -.06, 1.38); slab(c, u, v, -.05, paper); chartdots(c, u, v, .135, M, .06)
    for x, c2, t in ((-.75, '#cf5a6e', -.12), (-.58, '#eec05c', .02), (-.42, '#7fbcd6', .14)):          # 色えんぴつ
        a, b = np.array((x, -.62, .26)), np.array((x + t, -.55, .98)); tube([tuple(a), tuple(b)], .06, mat(c2, None, .5)); ball(mat('#f0d2a4', None, .8), tuple(b + (b - a) * .06), .062); ball(mat(c2, None, .5), tuple(b + (b - a) * .15), .03)
    lathe([(0, .2), (.3, .2), (.33, .62), (.27, .62), (.25, .3), (0, .3)], yarn('#c99a62'), (-.58, -.6, 0), n=32)
    yarnball((.6, -.5, .45), .22, '#8fb573', tail=False)
trophy5.Q.clear(); trophy5.Q.update({'ch8': (book, 2.8, 2.5), 'p-mine': (desk, 2.7, 2.8)})
if __name__ == '__main__': trophy5.main(__file__)
