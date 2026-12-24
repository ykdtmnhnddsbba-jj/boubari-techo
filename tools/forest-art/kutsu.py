# きせかえの「足」（ぽちゃまるのくつ）。かたほうだけ描く。もう1つは js/chara.js が左右をひっくり返してつける。
#   ART_S=24 python3 kutsu.py all   … 描いて、img/wear/sh-名前.webp まで書き出す（名前をならべると、それだけ）
import sys
import numpy as np
N = sys.argv[1:]; sys.argv = sys.argv[:1]
from more import *
from room import _bloom
import post
def foot(m, sole='#fff3df', top=.05, w=1.0):
    """正面から見た、まるいつま先。sole=底の色"""
    ball(m, (0, -.35, -.32), (w, .9, .62)); ball(m, (0, .1, -.05), (w * .84, .7, .62 + top))
    if sole: s = mat(sole, None, .8); lathe([(0, -.86), (w * 1.0, -.86), (w * 1.07, -.76), (w * 1.05, -.6), (w * .96, -.56), (0, -.56)], s, (0, -.3, 0), n=48)
def f_red():
    m = yarn('#d9485c'); foot(m, '#8a4a3a'); ball(mat('#6e2a34', None, .9), (0, -.42, .3), (.62, .5, .26)); ball(yarn('#fff6ea'), (0, -.3, .42), (.55, .45, .42)); tube([(.86 * math.sin(a), -.3 - .72 * math.cos(a), .2 + .06 * math.cos(a)) for a in np.linspace(-1.5, 1.5, 30)], .11, m); ball(gold(3), (.52, -1.0, .2), .14)
def f_snk():
    m = yarn('#5b9fd6'); foot(m, '#ffffff'); ball(mat('#ffffff', None, .7), (0, -.75, -.5), (.72, .56, .34)); w = yarn('#ffffff'); [tube([(-.36, -1.0 + .22 * i, .0 + .19 * i), (0, -1.08 + .22 * i, .06 + .19 * i), (.36, -1.0 + .22 * i, .0 + .19 * i)], .07, w) for i in range(3)]; [tube([(s * .08, -1.02, .32), (s * .44, -1.05, .5), (s * .5, -1.05, .28), (s * .08, -1.05, .28)], .055, w) for s in (-1, 1)]
def f_naga():
    m = mat('#f7c93c', '#fbd65e', .28, 2); foot(m, '#e0a62a', w=.95); lathe([(.72, -.1), (.74, .5), (.8, 1.0), (.86, 1.08), (.86, 1.2), (.78, 1.24), (.5, 1.2), (0, 1.1)], m, (0, .1, 0), n=48); lathe([(.87, 1.02), (.92, 1.06), (.92, 1.2), (.86, 1.25)], mat('#fff3df', None, .5), (0, .1, 0), n=48); ball(mat('#ffffff', None, .3, emit=.5), (-.42, -1.02, -.1), (.16, .05, .09), (0, .6, 0))
def f_sock():
    M = [yarn('#f2f0e4'), yarn('#ee8ea0')]; ball(M[0], (0, -.3, -.34), (.86, .84, .52)); lathe([(.62, -.4), (.64, .9), (0, .9)], M[0], (0, .1, 0), n=40); knitted(lambda u, v: (.9 * math.sin((u - .5) * 3.1) * math.cos(max(0, .45 - v) * 2.2), -.3 - .92 * math.cos((u - .5) * 3.1) * math.cos(max(0, .45 - v) * 2.2), -.86 + v * .95), 15, 7, M, lambda i, j: 1 if j < 2 or j == 4 else 0, .09); knitted(lambda u, v: (.7 * math.sin((u - .5) * 3.1), -.66 * math.cos((u - .5) * 3.1), .02 + v * .72), 13, 5, M, lambda i, j: j % 2, .09); [tube([(.72 * math.cos(a), .1 + .7 * math.sin(a), z) for a in ring(40)], .13, M[1], True) for z in (.8, 1.0)]
def f_room():
    M = [yarn('#7aa874'), yarn('#fff6e4')]; ball(M[0], (0, -.32, -.32), (.92, .86, .55)); knitted(lambda u, v: (.98 * math.sin((u - .5) * 3.1) * math.cos(v * 1.25), -.32 - .92 * math.cos((u - .5) * 3.1) * math.cos(v * 1.25), -.72 + 1.0 * math.sin(v * 1.25)), 16, 8, M, lambda i, j: 1 if j == 3 and i % 2 else 0, .09); lathe([(0, -.86), (.92, -.86), (.98, -.78), (.95, -.66), (0, -.66)], mat('#c99a62', None, .9), (0, -.3, 0), n=40)
    [ball(M[1], (.72 * math.sin(a), .0 - .62 * math.cos(a), .42), .2) for a in np.linspace(-1.7, 1.7, 13)]; pompom((0, -1.12, .12), .3, '#ee7f92', 110)
def f_moko():
    g = np.random.default_rng(4); m = mat('#c98f5c', '#dcab78', .9, 4, .2, sheen=.4); foot(m, '#fff3df', w=.98); lathe([(.74, -.1), (.76, .62), (0, .62)], m, (0, .1, 0), n=40); w = yarn('#fff8ec'); [ball(w, (.76 * math.sin(a), .1 - .72 * math.cos(a), .72 + .1 * (i % 2)), .25) for i, a in enumerate(np.linspace(-1.75, 1.75, 14))]; [tube([(-.3, -1.02 + i * .1, -.04 + .24 * i), (.3, -.98 + i * .1, .1 + .24 * i)], .06, w) for i in range(2)]; [tube([(.3, -1.02 + i * .1, -.04 + .24 * i), (-.3, -.98 + i * .1, .1 + .24 * i)], .06, w) for i in range(2)]
D = {'red': f_red, 'snk': f_snk, 'naga': f_naga, 'sock': f_sock, 'room': f_room, 'moko': f_moko}
for n in D:
    if 'all' in N or n in N: onwall('wr-sh-' + n, D[n], 2.8, 3.4); print(*post.wear('wr-sh-' + n))
