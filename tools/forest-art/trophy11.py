# 11章のトロフィー2つ。 python3 trophy11.py ch11 p-mori。書き出し方は trophy5.py と同じ
import trophy5
from trophy5 import *
def granny():                                             # まるいめがねの、クモのおばあさん。銀色の糸玉を持つ
    base(3, .95, .36); f, l, d = yarn('#a795cc', '#bcaedd'), yarn('#8773b0'), mat('#4a3a34', None, .25); si = mat('#dfe6ee', '#ffffff', .3, 3, .1, emit=.12)
    for s in (-1, 1):
        for i, (x, y, h) in enumerate(((.86, -.4, .68), (1.0, .0, .88), (.84, .4, 1.06))): tube([(s * .36, y * .4, .92), (s * x * .82, y * .8, h + .42), (s * x, y, .72), (s * (x - .06), y - .03, .44)], .07, l); ball(yarn('#f1d58a'), (s * (x - .06), y - .05, .43), .1)
    ball(f, (0, .12, 1.0), (.56, .52, .52)); ball(f, (0, -.12, 1.55), (.5, .44, .43))
    for i in range(44):
        a = i * 2.4; q = (i + .5) / 44; k = math.sqrt(1 - (1 - q * .55) ** 2 * .995); ball(si, (.47 * k * math.cos(a) * 1.05, -.08 + .42 * k * math.sin(a), 1.6 + .42 * (1 - q * .55)), .095)
    ball(si, (0, .08, 2.12), .18)
    for s in (-1, 1):
        ball(d, (s * .17, -.545, 1.56), .05); tube([(s * .17 + .14 * math.cos(t), -.6 + .02 * abs(math.cos(t)), 1.56 + .14 * math.sin(t)) for t in np.linspace(0, 6.2832, 28)], .02, gold(3)); ball(mat('#f3a58c', None, .95), (s * .32, -.46, 1.4), (.075, .04, .05))
    tube([(-.035, -.6, 1.58), (0, -.61, 1.6), (.035, -.6, 1.58)], .018, gold(3)); tube([(x, -.572 + .25 * x * x, 1.36 + 3 * x * x) for x in np.linspace(-.09, .09, 9)], .016, d)
    lathe([(.4, 0), (.6, -.1), (.63, -.3), (.56, -.33), (.42, -.12)], yarn('#cf7f8f', '#e6a3af'), (0, .04, 1.27), n=40)
    yarnball((0, -.66, .72), .24, '#dfe6ee', tail=False); [tube([(s * .3, -.4, 1.0), (s * .36, -.62, .92), (s * .2, -.74, .8)], .065, l) for s in (-1, 1)]
    spark([(-.95, 1.85, .05), (.95, 1.7, .05), (.62, 2.2, .04)])
def tapestry():                                           # 枝につるした、森の木のかべかざり
    turf(1.05, .25); w = wood('#8a5d3c', '#b98458', 'z'); g, p, t, o = yarn('#c9d6e4'), yarn('#6fa364'), yarn('#a5754d'), mat('#ffe08a', None, .4, emit=.9)
    for s in (-1, 1): tube([(s * .86, .1, .22), (s * .86, .1, 2.2)], .07, w); ball(w, (s * .86, .1, 2.22), .1)
    tube([(-1.0, .02, 2.05), (0, .0, 2.08), (1.0, .02, 2.05)], .075, w)
    box(g, (0, .02, 1.22), (1.36, .05, 1.52), bevel=.03); knitted(lambda u, v: ((u - .5) * 1.34, -.03, .48 + v * 1.5), 26, 26, [g], r=.034)
    for i in range(11): x = -.62 + i * .124; tube([(x - .03, -.05, 1.9), (x - .02, -.09, 2.07), (x + .02, .02, 2.17), (x + .05, .1, 2.05)], .02, mat('#ffffff', None, .5))
    knitted(lambda u, v: ((u - .5) * .2, -.08, .74 + v * .42), 4, 8, [t], r=.036)
    for i in range(60):
        q = math.sqrt((i + .5) / 60); a = i * 2.4; ball(p, (.4 * q * math.cos(a), -.09 - .05 * (1 - q * q), 1.36 + .31 * q * math.sin(a)), .075)
    [ball(o, (x, -.09, z), .045) for x, z in ((-.5, 1.72), (.5, 1.72), (-.53, 1.42), (.53, 1.42), (-.42, 1.0), (.42, 1.0), (-.52, .8), (.52, .8))]
    [ball(mat('#ffffff', None, .6), (-.5 + i * .2, -.08, z), .026) for i in range(6) for z in (.62, 1.86)]
    yarnball((.55, -.6, .45), .2, '#dfe6ee', tail=False); spark([(-1.05, 1.6, .05), (1.08, 1.3, .045)])
trophy5.Q.clear(); trophy5.Q.update({'ch11': (granny, 2.7, 2.8), 'p-mori': (tapestry, 2.7, 2.9)})
if __name__ == '__main__': trophy5.main(__file__)
