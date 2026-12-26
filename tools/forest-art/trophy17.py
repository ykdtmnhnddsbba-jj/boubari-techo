# 17章のトロフィー2つ。 python3 trophy17.py ch17 p-mitten。書き出し方は trophy5.py と同じ。顔のある生き物は入れない
import trophy5
from trophy5 import *
PAT8 = ('#e58f94', '#eec05c', '#8fb573', '#78aacd', '#b9a2dd', '#fff1da')
def steps():                                               # 百だんの石だんと、森の旗。旗のまん中の1まいは、まだ、まっ白
    turf(1.2, .2); st = mat('#a3a79d', '#c9ccc0', .95, 3, .5); sn = mat('#ffffff', '#e8f1f8', .9, 3, .2, emit=.08); n = 5
    for i in range(n):                                     # 段の上に雪。前から見ても、1だんずつ分かれて見えるように
        z, y, w0 = .2 + i * .21, -.95 + i * .33, 1.5 - i * .1; box(st, (-.24, y + .3, z + .06), (w0, .7, .24), bevel=.04); box(sn, (-.24, y + .13, z + .19), (w0 * .97, .34, .06), bevel=.03)
    w = wood('#8a5d3c', '#c08f62', 'z'); X = .62; tube([(X, .1, .25), (X, .1, 2.95)], .06, w); ball(gold(3), (X, .1, 3.02), .11)
    wave = lambda u, v: (X - .06 - u * 1.62, .02 - .11 * math.sin(u * 6.5), 1.62 + v * 1.12 - .1 * u + .05 * math.sin(u * 6))
    M = [yarn(c) for c in PAT8] + [yarn('#ffffff')]
    knitted(wave, 20, 15, M, lambda i, j: 6 if (i // 4, j // 5) == (2, 1) else ((i // 4) * 2 + (j // 5) * 3 + (i // 4) // 2) % 6, .056)
    r = yarn('#d9b77a'); tube([(X + .09, .02, 2.75), (X + .16, -.05, 1.6), (X + .1, -.12, .5)], .028, r); spark([(-1.12, 2.95, .05), (1.08, 2.3, .05), (-1.1, 1.3, .045)])
def mitt(x, s, z0=.3, tilt=.1):                            # ミトン1つ。下がゴム編み、横に親指。s=1 で親指が右
    m, d, k = yarn('#cd5c62'), yarn('#a8434d'), yarn('#e58f8f'); R = Euler((0, tilt * s, 0)).to_matrix(); at = lambda a, b, c: tuple(Vector((x, 0, z0)) + R @ Vector((a, b, c)))
    W = lambda t: .4 if t < .28 else (.42 + .04 * math.sin((t - .28) / .42 * 1.5708) if t < .7 else .46 * math.sqrt(max(0, 1 - ((t - .7) / .3) ** 2)))
    body = lambda u, v, a=.28, b=.995: (lambda t: at(W(t) * math.sin(u * 6.2832), -.62 * W(t) * math.cos(u * 6.2832), t * 1.75))(a + (b - a) * v)
    knitted(body, 26, 20, [m], r=.056); ball(m, at(0, 0, 1.73), (.17, .11, .06))
    for i in range(18): q = i * .34907; tube([at(.41 * math.sin(q), -.26 * math.cos(q), t) for t in np.linspace(0, .5, 5)], .058, k if i % 2 else d)
    A, B = Vector((s * .34, -.04, .82)), Vector((s * .78, -.06, 1.3)); ax = (B - A).normalized(); p = Vector((0, 1, 0)); q = ax.cross(p)
    def th(u, v): r = .185 * (1 if v < .7 else math.sqrt(max(0, 1 - ((v - .7) / .31) ** 2)) + .03); c = A + (B - A) * v * 1.12 + (p * math.cos(u * 6.2832) + q * math.sin(u * 6.2832)) * r; return at(*c)
    knitted(th, 12, 9, [m], r=.054)
def mittens():                                            # ミトン2つと、★の印
    turf(1.2, .25); mitt(-.6, -1); mitt(.6, 1); starp(0, .55, .17, gold(3), y=-.75); spark([(-1.12, 2.15, .05), (1.12, 2.15, .05), (0, 2.3, .06)])
trophy5.Q.clear(); trophy5.Q.update({'ch17': (steps, 2.9, 3.3), 'p-mitten': (mittens, 3.0, 2.6)})
if __name__ == '__main__': trophy5.main(__file__)
