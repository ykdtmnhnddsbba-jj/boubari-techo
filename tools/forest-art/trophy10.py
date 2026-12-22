# 10章のトロフィー2つ。 python3 trophy10.py ch10 p-fes。書き出し方は trophy5.py と同じ
import trophy5
from trophy5 import *
def scarf(R, z, c, c2, h=.2, tails=()):                    # 首にまいたマフラー。白い点が、屋根の模様のまど
    m, w = yarn(c), yarn(c2); lathe([(R * .9, 0), (R * 1.08, h * .15), (R * 1.12, h * .5), (R * 1.08, h * .85), (R * .9, h)], m, (0, 0, z), n=40)
    knitted(lambda u, v: (R * 1.13 * math.sin((u - .5) * 3.3), -R * 1.13 * math.cos((u - .5) * 3.3), z + h * (.12 + v * .76)), 22, 3, [m], r=.036)
    for x, y, a, l in tails:
        knitted(lambda u, v: (x + (u - .5) * .27 + a * v, y - .05 - .05 * v, z + h * .3 - v * l), 6, 9, [m], r=.036); box(m, (x + a / 2, y - .02, z + h * .3 - l / 2), (.27, .04, l), bevel=.02)
        for k in (.32, .68):
            for dx, dz in ((-.065, -.03), (.065, -.03), (-.03, .03), (.03, .03)): ball(w, (x + dx + a * k, y - .1 - .05 * k, z + h * .3 - k * l + dz), .024)
        [tube([(x + a + dx, y - .1, z + h * .3 - l), (x + a + dx, y - .11, z + h * .3 - l - .07)], .018, w) for dx in (-.1, -.03, .04, .11)]
def sheep():
    base(3, .95, .36); wl, sk, d = yarn('#fff8ec', '#ffffff'), mat('#f0cfae', None, .8), mat('#4a3a34', None, .25)
    ball(wl, (0, .02, .92), (.58, .5, .5))
    for i in range(70):
        q = 1 - 2 * (i + .5) / 70; k = math.sqrt(1 - q * q); ball(wl, (.56 * math.cos(i * 2.4) * k, .02 + .48 * math.sin(i * 2.4) * k, .92 + .5 * q), .125)
    [ball(sk, (s * .24, -.3, .44), (.13, .17, .1)) for s in (-1, 1)]; ball(sk, (0, -.06, 1.66), (.42, .38, .4))
    for i in range(26):
        a = i * 2.4; q = (i + .5) / 26; ball(wl, (.4 * math.sqrt(1 - (1 - q * .75) ** 2 * .99) * math.cos(a) * 1.08, .04 + .36 * math.sqrt(1 - (1 - q * .75) ** 2 * .99) * math.sin(a), 1.7 + .4 * (1 - q * .75)), .12)
    for s in (-1, 1):
        ball(sk, (s * .5, -.02, 1.62), (.17, .07, .09)); ball(d, (s * .155, -.415, 1.68), .05); ball(mat('#f3a58c', None, .95), (s * .27, -.365, 1.55), (.075, .04, .05)); ball(sk, (s * .5, -.32, .92), .1)
    tube([(x, -.462 + .25 * x * x, 1.475 + 3.4 * x * x) for x in np.linspace(-.095, .095, 9)], .016, d); ball(mat('#d98f86', None, .6), (0, -.45, 1.59), (.045, .03, .03))
    scarf(.4, 1.2, '#6e9bc8', '#fff8ec', .2, [(-.17, -.52, -.03, .5), (.17, -.52, .04, .42)])
    b = mat('#46596e', '#5b7088', .7); lathe([(.36, 0), (.36, .035), (.235, .05), (.225, .36), (0, .37)], b, (.04, -.02, 2.02), n=40); lathe([(.24, .05), (.243, .12), (.238, .12)], gold(3), (.04, -.02, 2.02), n=40)
def house():
    turf(1.05, .25); sn = mat('#ffffff', '#e6f0fa', .95, 3, .25, emit=.1); lathe([(0, 0), (.98, 0), (.9, .09), (0, .12)], sn, (0, 0, .22))
    wall, rf, wd = mat('#fbe6c4', '#f4d6a6', .9), mat('#c96a5a', '#d98572', .8), wood('#8a5d3c'); lit = mat('#ffd978', None, .4, emit=1.1)
    lathe([(0, 0), (.52, 0), (.52, .85), (0, .85)], wall, (0, .1, .3), n=40); lathe([(.72, 0), (.7, .06), (.05, .92), (0, .94)], rf, (0, .1, 1.12), n=40); ball(gold(3), (0, .1, 2.1), .075)
    for i in range(3): lathe([(.735 - i * .2, 0), (.75 - i * .2, .05), (.70 - i * .2, .1)], sn, (0, .1, 1.1 + i * .27), n=40)
    [ball(mat('#ffd978', None, .4, emit=1.1), (x, -.44 + z * .13, 1.32 + z), .055) for x, z in ((-.18, 0), (.18, 0), (-.09, .16), (.09, .16))]
    box(wd, (0, -.41, .5), (.26, .06, .36), bevel=.03); ball(gold(3), (.08, -.46, .5), .025)
    scarf(.55, .74, '#6e9bc8', '#fff8ec', .24, [(.36, -.5, .05, .42)])
    yarnball((-.68, -.42, .45), .2, '#6e9bc8', tail=False); spark([(-.9, 1.6, .05), (.92, 1.45, .045), (.6, 1.95, .05)])
trophy5.Q.clear(); trophy5.Q.update({'ch10': (sheep, 2.6, 2.9), 'p-fes': (house, 2.7, 2.6)})
if __name__ == '__main__': trophy5.main(__file__)
