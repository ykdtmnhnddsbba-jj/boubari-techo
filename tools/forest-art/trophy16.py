# 16章のトロフィー2つ。 python3 trophy16.py ch16 p-marui。書き出し方は trophy5.py と同じ。顔のある生き物は入れない
import trophy5
from trophy5 import *
def seed(p, r):                                            # あかりの種。上がとがった、光る粒
    lathe([(0, -r), (r * .75, -r * .7), (r, 0), (r * .7, r * .75), (r * .25, r * 1.4), (0, r * 1.9)], mat('#ffd76a', '#fff3b8', .2, emit=1.6), p, n=28); lamp((p[0], p[1] - .5, p[2] + .1), 6, '#ffcf70')
def tower():                                               # 12時の時計台。まわりを、つづら折りの道がのぼる
    turf(1.15, .3); s1, s2, w = mat('#cfc3ad', '#a99c86', .9, 3, .35), mat('#e9ddc4', '#cdbf9f', .9, 3, .3), wood('#7a5233', '#b98a58')
    lathe([(0, 0), (.6, 0), (.5, .5), (.45, 1.75), (.6, 1.85), (.6, 1.95), (0, 1.95)], s1, (0, .1, .2), n=8)
    for i in range(3):                                     # 折り返しながらのぼる道
        z = .42 + i * .36; d = 1 if i % 2 else -1; tube([(d * x, -.42 + .1 * (x / .5) ** 2 - .02 * i, z + .3 * (x + .5)) for x in np.linspace(-.5, .5, 9)], .055, s2)
    disc(0, 1.62, .41, -.62, -.4, w, .03); disc(0, 1.62, .34, -.68, -.5, mat('#fffaf0', '#f6ecd6', .5), .02)
    k = mat('#6d4930', None, .5)
    for i in range(12): a = i * math.pi / 6; ball(k, (.27 * math.sin(a), -.7, 1.62 + .27 * math.cos(a)), .034 if i % 3 == 0 else .02)
    r = mat('#c93a56', None, .4); tube([(-.012, -.72, 1.62), (-.012, -.72, 1.85)], .022, r); tube([(.014, -.73, 1.62), (.014, -.73, 1.77)], .032, r); ball(r, (0, -.73, 1.62), .042)   # 12時
    for q in range(4): a = q * math.pi / 2 + math.pi / 4; tube([(.4 * math.cos(a), .1 + .4 * math.sin(a), 2.1), (.4 * math.cos(a), .1 + .4 * math.sin(a), 2.62)], .05, w)
    lathe([(0, 0), (.3, 0), (.33, .04), (.3, .08), (0, .08)], yarn('#eebf5c'), (0, .05, 2.13)); seed((0, .02, 2.36), .15)
    lathe([(.7, 0), (.66, .05), (.36, .34), (.08, .66), (0, .7)], mat('#b8546a', '#d9808f', .7, 3, .3), (0, .1, 2.6), n=8); ball(gold(3), (0, .1, 3.36), .07)
    spark([(-.85, 2.5, .05), (.9, 2.35, .045), (-.7, 3.0, .035), (.72, 2.95, .04)])
def mat12():                                               # 丸い敷物。中心から、12の1時間分。短い山は、とちゅうで消える
    turf(1.2, .22); cz, R = 1.42, 1.08; A, B = yarn('#efc068'), yarn('#d99a3c')
    disc(0, cz, R * .98, -.1, .06, B, .03)
    for h in range(12):
        for i, n in enumerate((6, 4, 2, 8)):
            a = math.pi / 2 - (h + (i + .5) / 4) * math.pi / 6; r0 = R * (1 - n / 8) + .07
            P = [(r * math.cos(a), -.15, cz + r * math.sin(a)) for r in np.linspace(r0, R, max(3, n + 2))]; tube(P, .062, B if n == 8 else A, radii=[.55] + [1] * (len(P) - 1))
            for p in P[::1]: ball(B if n == 8 else A, p, (.062, .05, .062))
    ball(A, (0, -.15, cz), .11)
    needle2((-1.2, -.42, .3), (.5, -.5, .42)); yarnball((.88, -.5, .5), .26, '#efc068', tail=False); spark([(-1.12, 2.45, .05), (1.15, 2.4, .05)])
trophy5.Q.clear(); trophy5.Q.update({'ch16': (tower, 2.6, 3.6), 'p-marui': (mat12, 2.9, 2.9)})
if __name__ == '__main__': trophy5.main(__file__)
