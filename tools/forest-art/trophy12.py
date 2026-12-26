# 12章のトロフィー2つ。 python3 trophy12.py ch12 p-puku。書き出し方は trophy5.py と同じ。顔のある生き物は入れない（ねどこからは、しっぽだけ）
import trophy5
from trophy5 import *
def cushion(at, w, d, h, c, c2, seed=0):
    """ふかふかのざぶとん。まるい山を、1目ずつずらしてならべる"""
    x, y, z = at; m, n = yarn(c), yarn(c2); box(m, (x, y, z + h * .4), (w, d, h * .8), bevel=h * .38)
    for j in range(7):
        k = 7 - j % 2
        for i in range(k):
            u = (i - (k - 1) / 2) / 7; v = (j - 3) / 7; e = 1 - (abs(u) * 1.75) ** 4 * .3 - (abs(v) * 1.75) ** 4 * .3
            ball(n if (i + j) % 2 else m, (x + u * w * .96, y + v * d * .96, z + h * .74 * e), (w * .078, d * .08, h * .3))
    for s in (-1, 1):
        tube([(x + s * w * .49, y + t * d * .44, z + h * .42) for t in np.linspace(-1, 1, 9)], h * .16, n); tube([(x + t * w * .46, y + s * d * .49, z + h * .42) for t in np.linspace(-1, 1, 9)], h * .16, n)
        for q in (-1, 1): ball(yarn('#fff1da'), (x + s * w * .5, y + q * d * .5, z + h * .42), h * .3)
def button(at, r):                                         # 木のボタン。4つ穴
    x, y, z = at; w, d = wood('#a8703f', '#d29c62', 'x'), mat('#4a2f1c', None, .6); f = lambda a, q, b=0: (x + q * math.cos(a), y - b, z + q * math.sin(a))
    lathe([(0, .07), (r * .86, .07), (r, .1), (r, -.05), (0, -.05)], w, at, n=40, r=(math.pi / 2, 0, 0))
    tube([f(a, r * .9, .1) for a in np.linspace(0, 6.2832, 40)], r * .1, w); [ball(d, f(math.pi / 4 + i * math.pi / 2, r * .32, .075), (r * .13, .03, r * .13)) for i in range(4)]
def nest():                                               # 葉っぱと枝のねどこ。ざぶとんの上で、しっぽだけ見えている
    turf(1.1, .25); w, g, g2 = wood('#8a5d3c', '#b98458', 'z'), yarn('#7fa863'), yarn('#a9c47c')
    for j in range(5):
        r = .8 + j * .055
        for i in range(9): a = i * .698 + j * .35; tube([(r * math.cos(a + t), .05 + r * .8 * math.sin(a + t), .32 + j * .1 + .03 * math.sin(t * 9)) for t in np.linspace(0, .85, 7)], .062, w)
    for i in range(16): a = i * .3927; ball(g if i % 2 else g2, (1.06 * math.cos(a), .05 + .86 * math.sin(a), .8 + .03 * (i % 3)), (.17, .1, .1), (0, .5, a))
    cushion((0, .02, .62), 1.3, 1.0, .3, '#dc8f74', '#eeb094')
    f, l = yarn('#c39a6b'), yarn('#ddbd90'); ball(f, (.06, .1, 1.12), (.42, .36, .3)); ball(l, (.1, .02, 1.2), (.3, .28, .24))
    T = [(.4, -.05, 1.02), (.3, -.36, 1.02), (0, -.46, 1.04), (-.3, -.36, 1.08), (-.44, -.12, 1.18), (-.4, .02, 1.36)]
    for i in range(150):                                   # ふさふさのしっぽ。細長い毛のたばを、まわりに向けて
        t = i / 149 * 5; k = min(4, int(t)); u = t - k; p = [T[k][q] * (1 - u) + T[k + 1][q] * u for q in range(3)]; a = i * 2.4; r = .06 + .09 * math.sin(.5 + i / 149 * 2.3)
        ball(l if i % 3 else f, (p[0] + r * math.cos(a) * .7, p[1] + r * math.sin(a) * .7, p[2] + r * math.sin(a + .8)), (r * .95, r * .8, r * .75), (a, a * .7, 0))
    spark([(-.95, 1.6, .05), (.9, 1.75, .05), (.3, 2.0, .04)])
def zabu():                                               # ざぶとんと、木のボタンと、毛糸玉（ボタンは、かざり）
    turf(1.15, .25); cushion((0, .1, .3), 1.75, 1.3, .42, '#dc8f74', '#eeb094'); yarnball((.3, .2, 1.08), .36, '#e8a58a', tail=False); button((-.42, -.1, 1.02), .3)
    for s in (-1, 1): tube([(.3 + s * .5, .1 - s * .1, .92), (.3 - s * .1, .15, 1.2), (.3 - s * .52, .2 + s * .1, 1.62)], .035, wood('#c99a5e', '#e8c48c', 'z')); ball(mat('#c93a56', None, .3), (.3 - s * .53, .2 + s * .1, 1.65), .075)
    spark([(-1.0, 1.4, .05), (1.02, 1.5, .05)])
trophy5.Q.clear(); trophy5.Q.update({'ch12': (nest, 2.7, 2.6), 'p-puku': (zabu, 2.7, 2.6)})
if __name__ == '__main__': trophy5.main(__file__)
