# きせかえの「ほっぺ」（シールとペイント）。かたほうだけ描く。もう1つは js/chara.js が左右をひっくり返してつける。
#   ART_S=24 python3 hoho.py all   … 描いて、img/wear/ck-名前.webp まで書き出す（名前をならべると、それだけ）
import os, sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); N = sys.argv[1:]; sys.argv = sys.argv[:1]
from more import *
from room import _bloom
import post
def seal(o, c, k=1.2, inner=None):
    """白いふちのついたシール。o=形、c=色、k=ふちの大きさ"""
    cx, cz = 0, 0; plate([(x * k, z * k) for x, z in o], -.12, 0, mat('#fffdf5', None, .6), .05); plate(o, -.34, -.1, yarn(c), .14)
def shine(x, z, s=1): ball(mat('#ffffff', None, .4, emit=.3), (x, -.44, z), (.13 * s, .04, .08 * s), (0, .7, 0))
def c_heart(): seal(heart(1.05, (0, .1)), '#ee6f8a', 1.24); shine(-.5, .48)
def c_star(): seal(soft(star(5, 1.12, .66), 5), '#f8c93e', 1.24); shine(-.18, .5)
def c_flower():
    for i in range(5): a = i * TAU / 5 + math.pi / 2; ball(yarn('#ffffff'), (.62 * math.cos(a), -.1, .62 * math.sin(a)), (.5, .16, .5)); ball(yarn('#f796b0'), (.62 * math.cos(a), -.2, .62 * math.sin(a)), (.4, .16, .4))
    ball(yarn('#ffd34d'), (0, -.36, 0), (.32, .14, .32))
def c_guru():
    m = yarn('#ef7f8f'); tube([((.08 + .088 * t) * math.cos(t + 2.2), -.1, (.08 + .088 * t) * math.sin(t + 2.2)) for t in np.linspace(0, 3.6 * math.pi, 90)], .135, m)
def c_paw():
    m = yarn('#8a5a44'); plate(soft([(0, .12), (.46, -.12), (.62, -.6), (.3, -.82), (0, -.7), (-.3, -.82), (-.62, -.6), (-.46, -.12)], 6), -.28, 0, m, .14); [ball(m, (x, -.12, z), (.2, .13, .27), (0, r, 0)) for x, z, r in ((-.76, .1, -.35), (-.29, .56, -.12), (.29, .56, .12), (.76, .1, .35))]
def c_niji():
    [tube([(r * math.cos(a), -.1 - .02 * i, r * math.sin(a) - .3) for a in np.linspace(.0, math.pi, 40)], .125, yarn(c)) for i, (r, c) in enumerate(((1.18, '#f07a86'), (.95, '#f8c04e'), (.72, '#8fc96a'), (.49, '#72b4e0')))]
    w = yarn('#ffffff'); [ball(w, (s * .84 + x, -.34, -.38 + z), (r, r * .6, r)) for s in (-1, 1) for x, z, r in ((-.24, -.02, .24), (.03, .1, .29), (.28, -.03, .23))]
def c_ichigo():
    o = soft([(0, -1.05), (.62, -.45), (.86, .2), (.6, .62), (0, .66), (-.6, .62), (-.86, .2), (-.62, -.45)], 6); plate([(x * 1.2, z * 1.16) for x, z in o], -.12, 0, mat('#fffdf5', None, .6), .05); plate(o, -.36, -.1, yarn('#e8485c'), .16)
    [ball(mat('#ffe39a', None, .5), (x, -.38, z), (.06, .04, .1)) for x, z in ((-.42, .14), (0, .22), (.42, .14), (-.24, -.2), (.24, -.2), (0, -.56))]; g = yarn('#6fae4c'); [ball(g, (.36 * math.sin(a), -.36, .72 + .1 * math.cos(a)), (.3, .08, .13), (0, a * .6 + (math.pi if a < 0 else 0), 0)) for a in (-1.5, -.7, .7, 1.5)]; tube([(0, -.36, .7), (.05, -.36, 1.05)], .075, g)
def c_keito(): yarnball((0, -.1, 0), 1.0, '#7fc0dc', None, tail=False); tube([(.7, -.2, -.72), (1.0, -.2, -.98), (1.35, -.2, -.86), (1.5, -.2, -1.02)], .075, yarn('#7fc0dc'))
D = {'heart': c_heart, 'star': c_star, 'flower': c_flower, 'guru': c_guru, 'paw': c_paw, 'niji': c_niji, 'ichigo': c_ichigo, 'keito': c_keito}
def rose():
    """ほんのりピンク。ふちどりのない、ぼかした色"""
    k = 300; y, x = np.mgrid[0:k, 0:k] / (k - 1) * 2 - 1; r = np.hypot(x, y * 1.3); a = np.clip((1 - r) / .75, 0, 1) ** 1.2 * .78; i = Image.fromarray((np.dstack([np.full_like(a, 246), np.full_like(a, 118), np.full_like(a, 134), a * 255])).astype('u1')); i = i.crop((0, 32, k, k - 32)); i.save(f'{HERE}/../../img/wear/ck-rose.webp', quality=88, method=6)
for n in D:
    if 'all' in N or n in N: onwall('wr-ck-' + n, D[n], 3.2, 3.2); print(*post.wear('wr-ck-' + n))
if 'all' in N or 'rose' in N: rose()
