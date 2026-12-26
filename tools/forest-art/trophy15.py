# 15章のトロフィー2つ。 python3 trophy15.py ch15 p-pochi。書き出し方は trophy5.py と同じ。顔のある生き物は入れない
import trophy5
from trophy5 import *
def btn(at, r, c=('#a8703f', '#d29c62'), holes=4, flat=False, tilt=0):
    """木のボタン。flat＝ねかせて置く"""
    x, y, z = at; w, d = wood(*c), mat('#4a2f1c', None, .6); R = (0, 0, 0) if flat else (math.pi / 2 - tilt, 0, 0)
    q = Euler(R).to_matrix(); f = lambda a, k, b: tuple(Vector(at) + q @ Vector((k * math.cos(a), k * math.sin(a), b)))
    lathe([(0, .3 * r), (r * .84, .3 * r), (r, .36 * r), (r * 1.02, .1 * r), (r * .94, 0), (0, 0)], w, at, n=48, r=R)
    tube([f(a, r * .92, .36 * r) for a in np.linspace(0, 6.2832, 48)], r * .09, w)
    n = holes; [ball(d, f(math.pi / n + i * 2 * math.pi / n if n == 4 else i * math.pi, r * .3, .3 * r), (r * .12, r * .12, r * .05) if flat else (r * .12, r * .05, r * .12)) for i in range(n)]
def shop():                                               # ビーバー親方のボタン工房。作業台の上に、大きなボタンと、つみ重ねたボタン
    turf(1.2, .22); w, w2 = wood('#8a5d3c', '#c08f62'), wood('#6f4a30', '#a87a52', 'z')
    box(w, (0, .05, .86), (2.1, .95, .14), bevel=.05); [tube([(x, y, .24), (x, y, .82)], .09, w2) for x in (-.88, .88) for y in (-.28, .4)]
    box(w, (0, .3, .5), (1.8, .1, .1), bevel=.03)
    btn((0, .2, 1.62), .68, tilt=.12)
    C = [('#c8596a', '#e58f94'), ('#5b8fb0', '#8fc0dc'), ('#d9a13c', '#f3cf7a'), ('#7f9f55', '#b0cc84'), ('#8d79b8', '#b9a7dc')]
    for x, k in ((-.8, 5), (.8, 3)):                        # つみ重ねたボタン
        for i in range(k): btn((x + .03 * math.sin(i * 2.3), -.05, .95 + i * .1), .22 - .012 * i, C[(i + (x > 0) * 2) % 5], 2, flat=True)
    btn((.42, -.36, 1.1), .17, C[0], 2, tilt=.3); btn((-.36, -.36, 1.1), .16, C[3], 4, tilt=.3)
    s = wood('#d8b07a', '#f0d6a4')                         # 木のけずりくず
    for i in range(9):
        a, x, y = i * 1.7, -.75 + i * .19, -.72 - .1 * math.sin(i * 2); tube([(x + .09 * math.cos(a + t) * (1 - t * .1), y + .05 * math.sin(a + t), .36 + .025 * t) for t in np.linspace(0, 5, 18)], .022, s)
    spark([(-1.05, 2.05, .05), (1.08, 1.85, .055), (.75, 2.35, .04)])
def pouch():                                              # あかりの種のポーチ。水玉の編み地、三角のふた、木のボタン。手前に、光る種
    turf(1.15, .25); m, k, d = yarn('#96be8c'), yarn('#a9cf9c'), yarn('#6f9a62'); W, H, z0 = .92, 1.3, .42
    fat = lambda u, v: .3 * (math.sin(math.pi * min(1, max(0, u))) * math.sin(math.pi * min(1, max(.04, v * .86 + .1)))) ** .6
    front = lambda u, v: ((u - .5) * 2 * W * (1 - .05 * math.sin(math.pi * v)), -.06 - fat(u, v), z0 + v * H)
    knitted(front, 17, 14, [m], r=.055); knitted(lambda u, v: (front(u, v)[0], .06 + fat(u, v) * .8, front(u, v)[2]), 17, 14, [m], r=.055)
    lathe([(0, -.62), (.5, -.52), (.8, 0), (.5, .52), (0, .6)], m, (0, 0, z0 + H * .48), (1.02, .22, 1), n=40)
    for j, v in enumerate((.12, .3, .48)):
        for i in range(4 - j % 2): u = (.14 if j % 2 == 0 else .26) + i * .24; p = front(u, v); ball(yarn('#fff3c4'), (p[0], p[1] - .06, p[2]), (.075, .04, .05))
    tube([front(u, 0) for u in np.linspace(0, 1, 20)], .06, d)
    # ふた。上から、先が細くなる
    def lid(u, v): t = 1 - v; w = 1 if t < .25 else 1 - (t - .25) / .75 * .5; q = .5 + (u - .5) * w; p = front(q, 1 - t * .62); return (p[0] * 1.02, p[1] - .1, p[2] + .05)
    knitted(lid, 15, 10, [k], r=.056); tube([lid(0, v) for v in np.linspace(1, 0, 14)] + [lid(u, 0) for u in np.linspace(0, 1, 10)] + [lid(1, v) for v in np.linspace(0, 1, 14)], .055, d)
    tube([(x, -.0, z0 + H + .05) for x in np.linspace(-W, W, 12)], .1, k)
    p = lid(.5, .28); btn((p[0], p[1] - .06, p[2]), .2, tilt=0)
    g = mat('#ffe58a', '#fff6cf', .3, emit=1.1)            # あかりの種
    for x, y, r in ((-.72, -.72, .1), (-.42, -.86, .085), (-.05, -.8, .1), (.36, -.88, .085), (.68, -.7, .1), (.15, -.95, .07)): ball(g, (x, y, .38), (r, r, r * 1.25))
    spark([(-1.05, 1.5, .055), (1.08, 1.75, .05), (.6, 2.1, .045), (-.5, 2.05, .04)])
trophy5.Q.clear(); trophy5.Q.update({'ch15': (shop, 2.9, 2.7), 'p-pochi': (pouch, 2.7, 2.5)})
if __name__ == '__main__': trophy5.main(__file__)
