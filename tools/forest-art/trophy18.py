# 18章のトロフィー2つ。 python3 trophy18.py ch18 p-doll。書き出し方は trophy5.py と同じ
import trophy5
from trophy5 import *
def house():                                               # 編み人形の家。まどに、あかり。屋根に雪
    turf(1.25, .2); w = mat('#f3e2c4', '#fff3dc', .9, 3, .3); t = wood('#8a5d3c', '#b98458', 'z'); sn = mat('#ffffff', '#e8f1f8', .9, 3, .25, emit=.08); g = mat('#ffd874', '#fff0b4', .6, 2, .1, emit=1.6); rf = yarn('#c65a58')
    box(w, (0, .1, .85), (1.5, 1.1, 1.3), bevel=.06)
    for s in (-1, 1): box(t, (s * .74, -.45, .85), (.12, .12, 1.32), bevel=.03)
    # とんがり屋根。毛糸で編んだように
    roof = lambda u, v: (1.12 * (1 - v) ** .9 * math.sin((u - .5) * 3.3), .05 - 1.0 * (1 - v) ** .9 * math.cos((u - .5) * 3.3), 1.45 + v * 1.55)
    knitted(roof, 24, 17, [rf, yarn('#f3e6cc')], lambda i, j: (j // 3) % 2, .062); lathe([(1.08, 1.42), (.55, 2.25), (0, 2.98)], rf, (0, .05, 0), n=40)
    ball(sn, (0, .05, 3.02), (.17, .17, .13))
    for i in range(15): q = (i / 14 - .5) * 3.1; ball(sn, (1.14 * math.sin(q), .05 - 1.02 * math.cos(q), 1.45), (.13, .1, .085 + .03 * (i % 3)))
    # とびらと、あかりのついたまど
    box(t, (-.33, -.47, .6), (.46, .08, .8), bevel=.05); ball(gold(3), (-.18, -.54, .6), .035)
    box(t, (.36, -.46, .88), (.56, .07, .56), bevel=.04); box(g, (.36, -.49, .88), (.44, .06, .44), bevel=.02); box(t, (.36, -.53, .88), (.04, .03, .46), bevel=.01); box(t, (.36, -.53, .88), (.46, .03, .04), bevel=.01)
    for x, y, r in ((-1.0, -.35, .2), (1.02, -.3, .24), (.9, -.62, .13)): ball(sn, (x, y, .24), (r, r, r * .6))
    spark([(-1.12, 2.4, .05), (1.1, 2.5, .05), (1.15, 1.6, .04)])
def doll():                                                # 編み人形。くつ、ズボン、セーター、かお、とんがりぼうし
    turf(.85, .2); R, B, C, S = yarn('#c65a58'), yarn('#6892c6'), yarn('#f6ecd4'), yarn('#fad6b8'); z0 = .2; d = mat('#4a3a34', None, .4)
    for s in (-1, 1):                                      # 足
        leg = lambda u, v, s=s: (lambda r: (s * .2 + r * math.sin((u - .5) * 6.2832), -r * .9 * math.cos((u - .5) * 6.2832), z0 + .03 + v * .72))(.2 * min(1, .55 + v * 5))
        knitted(leg, 14, 9, [R, B], lambda i, j: 0 if j < 3 else 1, .05); lathe([(0, z0), (.17, z0 + .02), (.19, z0 + .2), (.19, z0 + .75)], B, (s * .2, 0, 0), n=24)
    prof = lambda v: .41 * (1 - .12 * v) * (1 if v < .8 else math.sqrt(max(.2, 1 - ((v - .8) / .24) ** 2)))
    knitted(lambda u, v: (prof(v) * math.sin((u - .5) * 6.2832), -prof(v) * .82 * math.cos((u - .5) * 6.2832), z0 + .7 + v * .74), 28, 12, [C, R], lambda i, j: (j // 2) % 2, .05); lathe([(0, z0 + .66), (.33, z0 + .7), (.31, z0 + 1.3), (0, z0 + 1.42)], C, (0, 0, 0), n=32)
    for s in (-1, 1):                                      # うで
        a = lambda u, v, s=s: (s * (.4 + .05 * math.sin(v * 3)) + .115 * math.sin((u - .5) * 6.2832), -.1 - .115 * math.cos((u - .5) * 6.2832), z0 + .74 + v * .6)
        knitted(a, 9, 10, [C, R], lambda i, j: (j // 2) % 2, .045); ball(C, (s * .42, -.1, z0 + .74), .12); ball(R, (s * .41, -.09, z0 + 1.32), .125)
    hz = z0 + 1.76; ball(S, (0, 0, hz), (.42, .38, .37))
    knitted(lambda u, v: (.44 * math.cos((v - .5) * 2.3) * math.sin((u - .5) * 6.2832), -.4 * math.cos((v - .5) * 2.3) * math.cos((u - .5) * 6.2832), hz + .39 * math.sin((v - .5) * 2.3)), 28, 10, [S], r=.046)
    for s in (-1, 1): ball(d, (s * .14, -.445, hz - .02), (.036, .03, .055)); ball(mat('#ef9d94', None, .95), (s * .25, -.4, hz - .12), (.06, .03, .038))
    tube([(-.07, -.455, hz - .13), (0, -.462, hz - .165), (.07, -.455, hz - .13)], .017, mat('#a8434d', None, .6))
    cone = lambda u, v: (.46 * (1 - v) ** .85 * math.sin((u - .5) * 6.2832), -.43 * (1 - v) ** .85 * math.cos((u - .5) * 6.2832), hz + .16 + v * .78)
    knitted(cone, 28, 12, [R], r=.05); lathe([(.42, hz + .14), (.24, hz + .5), (0, hz + .92)], R, (0, 0, 0), n=32); knitted(lambda u, v: (.475 * math.sin((u - .5) * 6.2832), -.445 * math.cos((u - .5) * 6.2832), hz + .1 + v * .16), 30, 3, [yarn('#e58f8f')], r=.045, rib=True)
    spark([(-.72, 2.5, .05), (.74, 2.3, .045), (-.74, 1.3, .04)])
trophy5.Q.clear(); trophy5.Q.update({'ch18': (house, 3.0, 3.6), 'p-doll': (doll, 2.0, 3.3)})
if __name__ == '__main__': trophy5.main(__file__)
