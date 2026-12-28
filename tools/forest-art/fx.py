# きせかえの「エフェクト」（体のまわりで動く小さな絵）。
#   ART_S=24 python3 fx.py all    … 小さな絵を1つずつ Blender で描く（ART_OUT へ）
#   python3 fx.py post            … 茶色のふちどりをつけて、img/wear/fx-名前.webp（お店の絵）と fx-名前-p.webp（動く小さな絵を横にならべた物。1ます 96）に書き出す
# 動き方と数は js/fx.js の FX
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.environ.get('ART_OUT', '/tmp/forest-out'); DST = os.path.join(HERE, '../../img/wear'); CELL = 96
# エフェクト: 使う小さな絵。gl-=光や、すける物なので、Blender を使わずにここでかく
SETS = {'fx-kira': ['star', 'spark', 'star2'], 'fx-heart': ['heart', 'heart2', 'heart3'], 'fx-petal': ['petal', 'petal2', 'bloom'], 'fx-snow': ['flake', 'flake2', 'gl-puff'], 'fx-leaf': ['leaf', 'leaf2', 'leaf3'],
        'fx-note': ['note', 'note2', 'note3'], 'fx-bubble': ['gl-bub', 'gl-bub2'], 'fx-yarn': ['ball', 'ball2', 'ball3'], 'fx-fly': ['fly', 'fly2'], 'fx-hotaru': ['gl-hota', 'gl-hota2'], 'fx-moon': ['moon', 'star', 'star3'], 'fx-awai': ['gl-awa', 'gl-awa2', 'gl-hana'],
        'fx-kaze': ['waka', 'waka2', 'wahana'], 'fx-sora': ['hiko', 'hiko2', 'kumo'], 'fx-choco': ['cho', 'choh', 'cho2', 'cho3']}      # fx-kaze の絵は wakaba.py、fx-sora の絵は kuma.py の tiny0〜2

def draw(names):
    from more import plate, soft, star, heart, disc, tube, ball, yarn, mat, onwall, yarnball, _bloom, h_flake, c_fly, cw, slab
    import more as M
    def st(c, n=5, a=1.15, b=.68): return lambda: plate(soft(star(n, a, b), 5), -.34, 0, yarn(c), .18)
    def ht(c): return lambda: plate(heart(1.12, (0, .08)), -.4, 0, yarn(c), .22)
    def pt(c, c2):
        def f(): plate(soft([(0, -1.05), (.55, -.45), (.78, .25), (.5, .9), (.12, 1.0), (0, .72), (-.12, 1.0), (-.5, .9), (-.78, .25), (-.55, -.45)], 6), -.22, 0, mat(c, c2, .8, 1.6, .08, sheen=.4), .1); tube([(0, -.26, -.8), (.02, -.27, .3)], .03, mat(c2))
        return f
    def lf(c, c2):
        def f(): plate(soft([(0, -.85), (.52, -.4), (.62, .15), (.36, .7), (0, 1.12), (-.36, .7), (-.62, .15), (-.52, -.4)], 6), -.2, 0, mat(c, c2, .8, 1.5, .12, sheen=.3), .08); v = mat(c2, None, .8); tube([(0, -.24, -1.2), (0, -.25, .85)], .045, v); [tube([(0, -.25, z), (s * .36, -.25, z + .3)], .03, v) for s in (-1, 1) for z in (-.4, 0, .4)]
        return f
    def n1(c):
        def f(): m = yarn(c); ball(m, (-.3, -.1, -.75), (.42, .26, .32), (0, -.35, 0)); tube([(.08, -.1, -.65), (.08, -.1, .95)], .1, m); tube([(.08, -.1, .95), (.3, -.1, .55), (.68, -.1, .3), (.62, -.1, -.1)], .1, m, radii=[1.3, 1.3, 1, .5])
        return f
    def n2(c):
        def f(): m = yarn(c); [(ball(m, (x - .28, -.1, z), (.36, .24, .28), (0, -.35, 0)), tube([(x + .04, -.1, z + .05), (x + .04, -.1, z + 1.45)], .09, m)) for x, z in ((-.5, -.85), (.62, -.65))]; tube([(-.46, -.1, .62), (.66, -.1, .82)], .16, m); tube([(-.46, -.1, .28), (.66, -.1, .48)], .09, m)
        return f
    def fl(c):
        def f():
            m = mat(c, '#ffffff', .4, 1.2, emit=.04)
            for i in range(6):
                a = i * math.pi / 3; d = (math.cos(a), math.sin(a)); tube([(0, -.1, 0), (d[0], -.1, d[1])], .1, m); ball(m, (d[0] * 1.02, -.1, d[1] * 1.02), .17)
                [tube([(d[0] * .58, -.1, d[1] * .58), (d[0] * .58 + .32 * math.cos(a + s), -.1, d[1] * .58 + .32 * math.sin(a + s))], .07, m) for s in (-.95, .95)]
        return f
    def moon(): o = [(1.05 * math.cos(a), 1.05 * math.sin(a)) for a in np.linspace(.75, 5.53, 40)] + [(.42 + .78 * math.cos(a), .78 * math.sin(a)) for a in np.linspace(5.25, 1.03, 30)]; plate(o, -.34, 0, yarn('#f7d873'), .12)
    def fly(a, b):
        def f():
            up, lo = [(.1, .05), (.5, 1.0), (1.2, 1.2), (1.4, .6), (.9, .02)], [(.1, .02), (.9, -.05), (1.15, -.6), (.75, -1.0), (.3, -.55)]; A, B = mat(a, '#fff3ee', .9, 3, .1, sheen=.4), mat(b, None, .9)
            for s in (-1, 1):
                for P, y in ((up, 0), (lo, .05)):
                    q = soft([(s * x, z) for x, z in P], 6); plate(q, -.16 + y, y, A, .06); cx, cz = np.mean(q, 0); plate([(cx + (x - cx) * .5, cz + (z - cz) * .5) for x, z in q], -.24 + y, -.15 + y, B, .02)
            m = mat('#6a4a3a'); ball(m, (0, -.22, -.05), (.12, .12, .55)); [tube([(s * .03, -.22, .45), (s * .14, -.22, .8), (s * .32, -.22, .98)], .035, m) for s in (-1, 1)]
        return f
    D = {'star': st('#f8cf55'), 'star2': st('#fff3c8'), 'star3': st('#bcd3f5'), 'spark': lambda: plate([(q * math.cos(a), q * math.sin(a)) for i in range(64) for a in (math.pi / 32 * i,) for q in (1.25 * (abs(math.cos(a)) ** .5 + abs(math.sin(a)) ** .5) ** -2 * (1.0),)], -.3, 0, yarn('#fff0b0'), .05), 'heart': ht('#f2849b'), 'heart2': ht('#f9b9c4'), 'heart3': ht('#dc4f68'), 'petal': pt('#f9c6d3', '#ee94ac'), 'petal2': pt('#fde4ea', '#f5b3c4'),
         'bloom': lambda: _bloom((0, 0, 0), '#f7b4c6', 1.0), 'flake': fl('#8cc4e6'), 'flake2': fl('#bfe0f3'), 'leaf': lf('#8dbb5e', '#5c8f3e'), 'leaf2': lf('#e9a24a', '#c26f2c'), 'leaf3': lf('#d96a4a', '#a9402f'),
         'note': n1('#7a63b4'), 'note2': n2('#e2697f'), 'note3': n1('#4f9aa8'), 'ball': lambda: yarnball((0, 0, 0), 1.1, '#e0607a', None, tail=False), 'ball2': lambda: yarnball((0, 0, 0), 1.1, '#f0b84a', None, tail=False, seed=3), 'ball3': lambda: yarnball((0, 0, 0), 1.1, '#5fa9b0', None, tail=False, seed=5),
         'fly': fly('#6a9fe0', '#fff3c8'), 'fly2': fly('#f5a3bd', '#fff3df'), 'moon': moon}
    for n in D:
        if 'all' in names or n in names: onwall('fx-' + n, D[n], 2.9, 2.9)

def glow(n):
    """光とシャボン玉。ふちどりは、つけない"""
    k = CELL * 4; y, x = np.mgrid[0:k, 0:k] / (k - 1) * 2 - 1; r = np.hypot(x, y); o = np.zeros((k, k, 4)); lay = lambda c, a: o.__setitem__(slice(None), np.dstack([o[..., :3] * (1 - a[..., None]) + np.array(c) * a[..., None], o[..., 3] + a * (1 - o[..., 3])]))
    if 'puff' in n: lay((1, 1, 1), np.clip((.62 - r) / .2, 0, 1) * .96)
    elif 'awa' in n: lay((.72, .66, .98) if n[-1] == '2' else (.52, .76, .98), np.clip(1 - r, 0, 1) ** 1.3 * .85); lay((1, 1, 1), np.clip((.34 - r) / .16, 0, 1) * .96); lay((1, 1, 1), np.clip(1 - np.abs(x * y) * 260 - r * 1.15, 0, 1) * .8)
    elif 'hana' in n:      # すける花びら
        w = .52 * np.sin(np.clip((y + .92) / 1.84, 0, 1) * math.pi) ** .7 * (1 - .25 * y); e = np.clip((w - np.abs(x)) / .03, 0, 1) * (np.abs(y) < .92) * np.clip((np.hypot(x, y + 1.0) - .22) / .03, 0, 1); lay((.95, .74, .88), e * (.42 + .3 * np.clip(y * .5 + .5, 0, 1))); lay((1, .97, 1), e * np.clip(1 - (np.abs(x + .12) + np.abs(y * .5)) * 2.4, 0, 1) * .7); lay((.72, .56, .82), e * np.clip((np.abs(x) - w + .09) / .06, 0, 1) * .7)
    elif 'hota' in n: g = (.80, .95, .25) if n[-1] != '2' else (1, .86, .30); lay(g, np.clip(1 - r, 0, 1) ** 1.6 * .75); lay((1, 1, .82), np.clip((.27 - r) / .1, 0, 1))
    else:
        a = np.arctan2(y, x) + (1.5 if n[-1] == '2' else 0); e = np.clip((.93 - r) / .03, 0, 1); lay((.86, .95, 1), e * (.16 + .30 * np.clip(r, 0, 1) ** 4))
        rim = e * np.clip((r - .66) / .24, 0, 1) ** 1.5 * .85; c = np.dstack([.72 + .24 * np.cos(a * 2 + p) for p in (0, 2.1, 4.2)]); o[..., :3] = o[..., :3] * (1 - rim[..., None]) + c * rim[..., None]; o[..., 3] += rim * (1 - o[..., 3])
        lay((.42, .60, .78), e * np.clip((r - .86) / .04, 0, 1) * .55); lay((1, 1, 1), np.clip(1.15 - ((x + .42) * .8 + (y + .45) * .6) ** 2 / .012 - ((x + .42) * .6 - (y + .45) * .8) ** 2 / .05, 0, 1) * .95); lay((1, 1, 1), np.clip((.09 - np.hypot(x - .45, y - .48)) / .03, 0, 1) * .8)
    rgb = o[..., :3] / np.maximum(o[..., 3:], 1e-4); return Image.fromarray((np.clip(np.dstack([rgb, o[..., 3]]), 0, 1) * 255).astype('u1')).resize((CELL * 2, CELL * 2), Image.LANCZOS)
def sprite(n):
    """1つの小さな絵。CELL の2倍の大きさの四角にする"""
    if n.startswith('gl-'): return glow(n)
    i = Image.open(f'{SRC}/fx-{n}.png').convert('RGBA'); i = i.crop(i.getchannel('A').point(lambda v: 255 * (v > 40)).getbbox()); k = CELL * 2; i.thumbnail((k - 22, k - 22), Image.LANCZOS); c = Image.new('RGBA', (k, k)); c.paste(i, ((k - i.width) // 2, (k - i.height) // 2))
    e = c.getchannel('A').filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(1.2)).point(lambda v: int(v * .85)); b = Image.new('RGBA', (k, k), (110, 72, 46, 0)); b.putalpha(e); b.alpha_composite(c); return b
def post(names=()):
    for f, L in SETS.items():
        if names and f not in names: continue
        P = [sprite(n) for n in L]; s = Image.new('RGBA', (CELL * len(P), CELL)); [s.paste(p.resize((CELL, CELL), Image.LANCZOS), (i * CELL, 0)) for i, p in enumerate(P)]; s.save(f'{DST}/{f}-p.webp', quality=84, method=6)
        # お店の絵。大きい1つのまわりに、小さいのをちらす
        c = Image.new('RGBA', (300, 300)); dark = f == 'fx-hotaru'
        if dark: d = Image.new('RGBA', (1200, 1200)); ImageDraw.Draw(d).ellipse((40, 40, 1160, 1160), fill=(47, 66, 88, 255), outline=(110, 72, 46, 255), width=16); c = d.resize((300, 300), Image.LANCZOS)
        for i, (x, y, w, a) in enumerate(((.62, .30, .30, -14), (.24, .22, .26, 16), (.82, .60, .27, 20), (.18, .60, .30, -18), (.46, .84, .24, 10), (.48, .54, .44, 0))):
            q = round(300 * w * (1.0 if not dark else 1.05)); p = P[(5 - i) % len(P)].rotate(a, Image.BICUBIC, True); q = round(q * p.width / CELL / 2); p = p.resize((q, q), Image.LANCZOS); c.alpha_composite(p, (round(300 * x - q / 2), round(300 * y - q / 2)))
        c.save(f'{DST}/{f}.webp', quality=86, method=6); print(f, [os.path.getsize(f'{DST}/{f}{e}.webp') for e in ('', '-p')])
if __name__ == '__main__':
    if sys.argv[1:2] == ['post']: post(sys.argv[2:])
    else: N = sys.argv[1:]; sys.argv = sys.argv[:1]; draw(N)
