# 14章のトロフィー2つ。 python3 trophy14.py ch14 p-shizuku。書き出し方は trophy5.py と同じ。顔のある生き物は入れない
import trophy5
from trophy5 import *
W1, W2 = ('#8a5d3c', '#c08f62'), ('#6f4a30', '#a87a52')
def drop(p, r, c='#9fd0ea'):                               # しずく。上がとがった形
    lathe([(0, -r), (r * .7, -r * .72), (r, 0), (r * .72, r * .7), (r * .3, r * 1.4), (0, r * 2)], mat(c, '#d5eefa', .15, emit=.1), p, n=24)
def wheel():                                               # 川の里の水車。輪が2つ、羽が12まい、下に水の流れ
    turf(1.2, .22); cy, R = 1.42, 1.0; w, w2 = wood(*W1), wood(*W2)
    ring = lambda r, y, t: tube([(r * math.cos(a), y, cy + r * math.sin(a)) for a in np.linspace(0, 6.2832, 49)], t, w)
    for y in (-.2, .2):
        ring(R, y, .06); ring(R * .42, y, .045)
        for i in range(6): a = i * math.pi / 3 + .26; tube([(.1 * math.cos(a), y, cy + .1 * math.sin(a)), (R * math.cos(a), y, cy + R * math.sin(a))], .045, w2)
    for i in range(12): a = i * math.pi / 6; box(w2, (1.03 * R * math.cos(a), 0, cy + 1.03 * R * math.sin(a)), (.3, .5, .05), (0, -a, 0), .015)
    prim('cylinder', w2, (0, -.02, cy), 1, (math.pi / 2, 0, 0), .02, radius=.13, depth=.72)
    for y in (-.42, .42):                                  # 台の足
        for s in (-1, 1): tube([(s * .62, y, .2), (0, y, cy)], .065, w)
    c = mat('#7fbfe0', '#c3e6f5', .12, 3, .2, emit=.08); box(c, (0, -.02, .26), (2.0, .52, .1), bevel=.05)
    for i in range(16): ball(mat('#eaf7fd', None, .3), (-.95 + i * .125, -.28 + .06 * math.sin(i * 2.1), .32), .05 + .02 * (i % 3))
    for x, y, z, r in ((-1.02, -.3, 1.75, .085), (-.78, -.32, 2.25, .07), (1.08, -.3, .95, .08), (.98, -.32, 2.05, .065), (.2, -.34, 2.62, .06)): drop((x, y, z), r)
    spark([(-1.15, 2.4, .05), (1.2, 2.45, .05)])
def cuff(x, y, z, r, h, tilt=0):                           # 輪に編んだ、手首のつつ。上と下がゴム編み、まん中に、しずく
    m, d, k = yarn('#78aacd'), yarn('#4f86ad'), yarn('#a9cde4'); f = lambda a, t, q=1: (x + r * q * math.sin(a) + tilt * t * h, y - r * q * math.cos(a), z + t * h)
    lathe([(r * .9, 0), (r * .93, h), (r * .8, h), (r * .78, h * .5), (r * .78, 0)], m, (x, y, z), n=48) if not tilt else None
    prof = lambda t: .95 if t < .3 or t > .82 else .95 + .07 * math.sin((t - .3) / .52 * math.pi)
    knitted(lambda u, v: f(u * 6.2832, .32 + v * .48, prof(.32 + v * .48)), 30, 9, [m], r=.052)
    for a, b in ((0, .3), (.82, 1.0)):
        for i in range(20): q = i * .31416; tube([f(q, a + (b - a) * t, .96) for t in np.linspace(0, 1, 5)], .058, k)
    for j in range(4):
        for i in range(10): q = (i + (j % 2) / 2) * .62832; ball(d, f(q, .39 + j * .115, prof(.39 + j * .115) + .05), (.05, .05, .085))
def cuffs():                                              # リストウォーマー2つと、輪針
    turf(1.2, .25); cuff(-.52, .1, .24, .44, 1.35); cuff(.52, -.05, .24, .44, 1.35)
    g = mat('#5b8fb0', '#7fb2cf', .3); P = [(-.95, -.62, .5), (-1.25, -.3, 1.1), (-1.05, .5, 1.95), (0, .62, 2.2), (1.05, .5, 1.95), (1.25, -.3, 1.1), (.95, -.62, .5)]
    q = [tuple(sum(c * p[k] for c, p in zip([math.comb(6, i) * t ** i * (1 - t) ** (6 - i) for i in range(7)], P)) for k in range(3)) for t in np.linspace(0, 1, 40)]
    tube(q, .035, g)
    for s in (-1, 1): tube([(s * .95, -.62, .5), (s * .5, -.78, .38), (s * .08, -.9, .33)], .06, wood('#c99a5e', '#e8c48c'), radii=[1, 1, .35])
    drop((0, -.62, .62), .09); spark([(-1.05, 2.05, .05), (1.1, 2.1, .05)])
trophy5.Q.clear(); trophy5.Q.update({'ch14': (wheel, 2.9, 2.9), 'p-shizuku': (cuffs, 2.9, 2.6)})
if __name__ == '__main__': trophy5.main(__file__)
