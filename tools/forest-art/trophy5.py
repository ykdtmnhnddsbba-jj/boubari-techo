# 5章のトロフィー2つ。 python3 trophy5.py ch5 p-cap（ART_S・ART_SCALE は room.py と同じ）。img/room/ に書き出し、大きさを表示する（js/ch5.js の SIZE に書く）
import os, sys
from trophy import *
from PIL import Image
def hat(at, s, c, c2, pom='#fff6e4'):
    """しぼり止めの、小さな帽子。下がゴム編み、てっぺんにポンポン。s=頭の半径"""
    x, y, z = at; M = [yarn(c)]; w = yarn(c2)
    lathe([(s * .98, 0), (s * .99, s * .3), (s * .84, s * .68), (s * .5, s * .98), (0, s * 1.08)], M[0], at, n=40)
    dome = lambda u, v: (x + s * 1.03 * math.cos(v * 1.42) ** .8 * math.sin((u - .5) * 3.2), y - s * 1.03 * math.cos(v * 1.42) ** .8 * math.cos((u - .5) * 3.2), z + s * 1.1 * math.sin(v * 1.42))
    knitted(dome, 18, 10, M, r=.07 * s)
    knitted(lambda u, v: (x + s * 1.06 * math.sin((u - .5) * 3.2), y - s * 1.06 * math.cos((u - .5) * 3.2), z - s * .2 + v * s * .42), 22, 3, [w], r=.075 * s, rib=True); lathe([(0, -s * .2), (s * 1.02, -s * .2), (s * 1.02, s * .2), (0, s * .2)], w, at, n=40)
    p = yarn(pom); ball(p, (x, y, z + s * 1.28), .22 * s)
    for i in range(50): q = 1 - 2 * (i + .5) / 50; k = math.sqrt(1 - q * q); ball(p, (x + .22 * s * math.cos(i * 2.4) * k, y + .22 * s * math.sin(i * 2.4) * k, z + s * 1.28 + .22 * s * q), .09 * s)
def cloudkid():
    base(3, .95, .36); m = mat('#ffffff', '#e6f0fa', .95, 3, .25, emit=.12)
    [ball(m, (x, y, z), r) for x, y, z, r in ((0, 0, 1.12, .62), (-.62, .02, .86, .38), (.62, .02, .86, .38), (-.34, -.12, .74, .42), (.34, -.12, .74, .42), (0, -.1, .72, .42), (-.42, .05, 1.2, .42), (.42, .05, 1.2, .42))]
    d = mat('#4a3a34', None, .25); [ball(d, (s * .22, -.6, 1.14), .06) for s in (-1, 1)]; tube([(-.09, -.625, 1.0), (0, -.64, .95), (.09, -.625, 1.0)], .022, d); [ball(mat('#f3b0b4', None, .95), (s * .4, -.52, 1.0), (.1, .04, .065)) for s in (-1, 1)]
    hat((0, 0, 1.5), .56, '#86aed6', '#fff1da')
def hattree():
    turf(1.05, .25); w = wood('#8a5d3c', '#b98458', 'z'); tube([(0, .1, .2), (0, .1, 1.85)], .1, w)
    for s, z in ((-1, 1.0), (1, 1.2)): tube([(0, .1, z - .3), (s * .5, .05, z - .15), (s * .74, 0, z + .12)], .065, w)
    hat((-.74, 0, 1.18), .4, '#e58f94', '#fff1da'); hat((.74, 0, 1.38), .4, '#8fb573', '#fff1da', '#eec05c'); hat((0, .05, 1.95), .46, '#86aed6', '#fff1da'); yarnball((.5, -.55, .46), .2, '#eec05c', tail=False)
Q = {'ch5': (cloudkid, 2.6, 2.7), 'p-cap': (hattree, 2.7, 2.9)}
def main(me):
    src = os.environ.get('ART_OUT', '/tmp/forest-out'); k = float(os.environ.get('ART_SCALE', '1')); out = os.path.join(os.path.dirname(os.path.abspath(me)), '../../img/room')
    for a in sys.argv[1:]:
        f, w, h = Q[a]; n = f'it-tp-{a}-1'; sprite(n, f, w, h, 100); i = Image.open(f'{src}/{n}.png').convert('RGBA'); i = i.crop(i.getchannel('A').point(lambda v: 255 * (v > 40)).getbbox()); s = [round(v / 100 / k, 2) for v in i.size]; q = min(1, 420 / max(i.size))
        i.resize((round(i.width * q), round(i.height * q)), Image.LANCZOS).save(f'{out}/tp-{a}-1.webp', quality=84, method=6); print('SIZE', f'tp-{a}-1', s, flush=True)
if __name__ == '__main__': main(__file__)
