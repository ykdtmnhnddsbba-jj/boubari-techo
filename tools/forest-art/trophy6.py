# 6章のトロフィー2つ。 python3 trophy6.py ch6 p-flag。書き出し方は trophy5.py と同じ
import trophy5
from trophy5 import *
C6 = ['#cf5a6e', '#7fbcd6', '#fff1da', '#8fb573', '#b9a3dd']
def moonsweater():
    base(3, .95, .36); y = mat('#f6cf62', '#ffe9a0', .6, 3, .12, emit=.12); R = .88; z0 = 1.3; ball(y, (0, 0, z0), R)
    f = lambda u, v: (R * 1.05 * math.cos(-1.35 + v * 1.42) * math.sin((u - .5) * 3.3), -R * 1.05 * math.cos(-1.35 + v * 1.42) * math.cos((u - .5) * 3.3), z0 + R * 1.05 * math.sin(-1.35 + v * 1.42))
    def col(i, j):
        k, q = divmod(i, 8); t = (j % 7) / 6; return (k * 2 + (0 if abs(q - 3.5) < 3.9 * (1 - t) + .2 else 1) + (j // 7) * 3) % 5
    lathe([(R * 1.02 * math.cos(a), z0 + R * 1.02 * math.sin(a)) for a in np.linspace(-1.5, .06, 14)], yarn('#fff1da')); knitted(f, 32, 14, [yarn(c) for c in C6], col, .055); ring((0, 0, z0 + .07), R * 1.03, .07, yarn('#fff1da'), 'z')
    d = mat('#5a3a1c', None, .3); [ball(d, (s * .25, -.76, z0 + .42), .055) for s in (-1, 1)]; tube([(-.09, -.82, z0 + .3), (0, -.84, z0 + .25), (.09, -.82, z0 + .3)], .022, d); [ball(mat('#f0a49a', None, .95), (s * .44, -.69, z0 + .32), (.09, .04, .06)) for s in (-1, 1)]
def bunting():
    turf(1.2, .25); w = wood('#8a5d3c', '#b98458', 'z'); [(tube([(s * 1.08, .05, .2), (s * 1.08, .05, 2.05)], .07, w), ball(G3(), (s * 1.08, .05, 2.12), .11)) for s in (-1, 1)]
    P = lambda t: (1.05 * t, 0, 1.88 - .22 * (1 - t * t)); cord([P(t) for t in np.linspace(-1, 1, 60)], .035, ['#fff1da', '#e8c48c'], 6)
    for n, t in enumerate((-.66, 0, .66)):
        x, _, z = P(t); L = []; m = [yarn(c) for c in ('#cf5a6e', '#eec05c', '#7fbcd6')]
        for j in range(9):
            q = 9 - j
            for i in range(q): 
                for s in (-1, 1): L.append(((x + (i - (q - 1) / 2) * .072 + s * .018, -.06, z - .06 - j * .085), (s * .5, 0, 1), .06, .034, n))
        stitches(L, m)
    yarnball((-.45, -.5, .45), .2, '#8fb573', tail=False); needle2((.2, -.55, .32), (.75, -.4, .62), '#cf5a6e', r=.035)
trophy5.Q.clear(); trophy5.Q.update({'ch6': (moonsweater, 2.4, 2.6), 'p-flag': (bunting, 2.8, 2.6)})
if __name__ == '__main__': trophy5.main(__file__)
