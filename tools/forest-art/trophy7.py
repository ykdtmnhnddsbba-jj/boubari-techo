# 7章のトロフィー2つ。 python3 trophy7.py ch7 p-yozora。書き出し方は trophy5.py と同じ
import trophy5
from trophy5 import *
NIGHT, WHITE = '#4a589e', '#fff6e0'
def starshape(m, at, R, r, d):
    x, y, z = at; P = []
    for i in range(10):
        a = math.pi / 2 + i * math.pi / 5; q = R if i % 2 == 0 else r; P.append((x + q * math.cos(a), z + q * math.sin(a)))
    for i in range(10):                                   # 中心から角へ、太さのちがう管を重ねて、ふっくらした星にする
        if i % 2 == 0:
            for t in np.linspace(0, .86, 9): ball(m, (x + (P[i][0] - x) * t, y, z + (P[i][1] - z) * t), (r * (1.02 - .86 * t), d * (1 - .6 * t), r * (1.02 - .86 * t)))
def shooting():
    base(3, .95, .36); y = mat('#f8d568', '#ffeeb0', .5, 3, .1, emit=.15); z = 1.55
    starshape(y, (0, 0, z), .92, .44, .4); d = mat('#4a3a34', None, .25)
    [ball(d, (s * .19, -.42, z + .06), .06) for s in (-1, 1)]; tube([(-.09, -.44, z - .07), (0, -.46, z - .12), (.09, -.44, z - .07)], .022, d); [ball(mat('#f0a49a', None, .95), (s * .33, -.37, z - .06), (.085, .04, .06)) for s in (-1, 1)]
    c = mat('#ffffff', '#e6f0fa', .95, 3, .25, emit=.12); [ball(c, q, k) for q, k in (((-.42, .05, .55), .3), ((.42, .05, .55), .3), ((0, .1, .66), .38), ((-.16, -.2, .5), .24), ((.2, -.22, .48), .22))]   # 雲にのっている
    M = [yarn(NIGHT), yarn(WHITE)]                        # しましまの、えりまき
    knitted(lambda u, v: (.5 * math.sin((u - .5) * 3.3), -.46 * math.cos((u - .5) * 3.3), z - .42 + v * .2), 20, 4, M, lambda i, j: (i // 3) % 2, .06)
    knitted(lambda u, v: (.2 + u * .24, -.5 - .03 * v, z - .98 + v * .56), 4, 9, M, lambda i, j: (j // 2) % 2, .055)
def basket():
    turf(1.1, .25); w = [yarn('#c99a62'), yarn('#a87646')]
    lathe([(0, .2), (.78, .2), (.9, .85), (0, .85)], w[1], n=40)
    knitted(lambda u, v: ((.8 + .12 * v) * math.sin((u - .5) * 3.3), -(.8 + .12 * v) * math.cos((u - .5) * 3.3), .26 + v * .6), 26, 8, w, lambda i, j: (i // 2 + j) % 2, .06)
    ring((0, 0, .88), .92, .08, w[0], 'z')
    yarnball((-.36, -.1, 1.12), .42, NIGHT, tail=False); yarnball((.4, -.12, 1.1), .38, WHITE, tail=False); yarnball((.02, .35, 1.3), .4, '#eec05c', tail=False)
    needle2((-.1, .1, 1.2), (.62, .05, 2.2), '#cf5a6e', r=.045); needle2((.12, .1, 1.2), (-.6, .05, 2.2), '#cf5a6e', r=.045)
trophy5.Q.clear(); trophy5.Q.update({'ch7': (shooting, 2.6, 2.8), 'p-yozora': (basket, 2.7, 2.6)})
if __name__ == '__main__': trophy5.main(__file__)
