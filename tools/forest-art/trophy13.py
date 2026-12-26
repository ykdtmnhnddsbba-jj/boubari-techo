# 13章のトロフィー2つ。 python3 trophy13.py ch13 p-nawa。書き出し方は trophy5.py と同じ。顔のある生き物は入れない
import trophy5
from trophy5 import *
def cneedle(at, s, r, c):
    """なわ編み針。まん中が、へこんでいる"""
    x, y, z = at; m = mat(c, None, .3); f = lambda t: -.12 * s * math.exp(-(t * 9) ** 2)
    tube([(x + t * s, y, z + f(t)) for t in np.linspace(-.5, .5, 41)], r, m); [ball(m, (x + q * .5 * s, y, z), r * .98) for q in (-1, 1)]
def rope(P, r, c, c2, turns):
    """2本よりのなわ。P(t) が通り道"""
    L = np.linspace(0, 1, 90)
    for k, m in enumerate((yarn(c), yarn(c2))):
        pts = []
        for t in L:
            p, q = np.array(P(t)), np.array(P(min(1, t + .01))) - np.array(P(max(0, t - .01))); q = q / np.linalg.norm(q); u = np.cross(q, (0, 0, 1.)); u = u / (np.linalg.norm(u) or 1); v = np.cross(q, u); a = t * turns * 6.2832 + k * math.pi
            pts.append(tuple(p + r * .62 * (u * math.cos(a) + v * math.sin(a))))
        tube(pts, r * .72, m)
def hako():                                                # ひらいた木の箱と、3本の針
    turf(1.15, .25); w, w2, g = wood('#a8703f', '#d29c62', 'x'), wood('#8a5530', '#b67c48', 'x'), mat('#e2b04a', None, .3)
    box(w2, (0, .1, .36), (1.7, 1.0, .12), bevel=.04)
    for y in (-.38, .58): box(w, (0, y, .66), (1.7, .1, .62), bevel=.04)
    for x in (-.82, .82): box(w, (x, .1, .66), (.1, .96, .62), bevel=.04)
    box(yarn('#f3e3c0'), (0, .1, .78), (1.52, .84, .22), bevel=.1)
    for i in range(4): box(w if i % 2 else w2, (0, .74 + .02 * i, 1.1 + i * .22), (1.7, .1, .21), bevel=.03)       # うしろに立っている、ふた
    for x in (-.55, .55): box(g, (x, .55, .98), (.16, .1, .2), bevel=.03)
    box(g, (0, -.45, .82), (.24, .06, .24), bevel=.04); ball(mat('#6d4930', None, .5), (0, -.49, .82), (.045, .03, .06))
    # ふたのうらに、なわの交差
    rope(lambda t: (-.55 + 1.1 * t, .62, 1.42), .11, '#7ea6cf', '#f3e3c0', 3)
    for (y, z, s, r, c) in ((-.24, 1.0, 1.05, .042, '#f08aa4'), (.02, 1.1, 1.2, .056, '#ffcf4a'), (.28, 1.22, 1.34, .072, '#7cc49c')): cneedle((0, y, z), s, r, c)
    spark([(-1.02, 1.6, .05), (1.04, 1.75, .05), (.1, 2.12, .04)])
def band():                                                # 船つき場のくいに、ヘアバンド
    turf(1.15, .25); w = wood('#8a5d3c', '#b98458', 'z')
    lathe([(0, 1.95), (.42, 1.95), (.5, 1.88), (.5, .2), (0, .2)], w, (0, .1, 0), n=48)
    lathe([(0, 2.02), (.3, 2.0), (.44, 1.93), (0, 1.9)], wood('#c79a68', '#e0b988', 'x'), (0, .1, 0), n=48)
    b, l = '#7896be', '#a9c1de'; R = .62; m = yarn(b)
    lathe([(R - .06, 1.02), (R, 1.02), (R + .02, 1.36), (R, 1.7), (R - .06, 1.7)], m, (0, .1, 0), n=60)
    ring = lambda q, z: (lambda t: (q * math.sin(t * 6.2832), .1 + q * math.cos(t * 6.2832), z))   # つなぎ目は、うしろ
    rope(ring(R + .07, 1.36), .15, b, l, 9)
    for z in (1.1, 1.62): rope(ring(R + .035, z), .06, l, b, 16)
    for z in (1.02, 1.7): tube([ring(R + .01, z)(t) for t in np.linspace(0, 1, 60)], .035, yarn(l))
    rope(lambda t: (.84 * math.sin(t * 14.5) * (1 - .1 * t), .1 - .72 * math.cos(t * 14.5) * (1 - .1 * t), .36 + .2 * t), .085, '#d9b77a', '#f0d9a8', 26)
    spark([(-.98, 1.9, .05), (.98, 1.5, .05)])
trophy5.Q.clear(); trophy5.Q.update({'ch13': (hako, 2.7, 2.6), 'p-nawa': (band, 2.7, 2.6)})
if __name__ == '__main__': trophy5.main(__file__)
