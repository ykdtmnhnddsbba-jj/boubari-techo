# 手紙のお返事でえらぶ「気持ちスタンプ」。フェルトの丸いワッペン。 ART_S=20 python3 reply.py all（または名前）→ python3 reply.py post! で img/mail/re-名前.webp
# 名前は js/mail-re.js の RE と同じ。公開した名前は変えない（お返事の記録に残る）
import sys
from mail import *
from room import _mitt, stitches as _vst
from ui import even
F = -.2                                                     # 表の面
def wappen(c, c2, rim, n=16):
    stage2(330, 330, 3.0, 2.7)
    slab([((1.36 + .07 * math.cos(n * a)) * math.cos(a), (1.36 + .07 * math.cos(n * a)) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 240, endpoint=False)], 0, .12, felt(rim, rim), .05)
    slab([(1.17 * math.cos(a), 1.17 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 90, endpoint=False)], -.1, .02, felt(c, c2), .05)
    y = yarn('#fffaf0')
    for i in range(28): a = i * 2 * math.pi / 28; tube([(1.05 * math.cos(a + t), -.13 + abs(t) * .3, 1.05 * math.sin(a + t)) for t in (-.06, 0, .06)], .022, y)
def heart(p, s, m, t=.16):
    slab([(p[0] + s * .058 * 16 * math.sin(a) ** 3, p[2] + s * .058 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))) for a in np.linspace(0, 2 * math.pi, 80, endpoint=False)], p[1] - t, p[1], m, .08 * s)
def star(p, r, m, q=.52, t=.16, k=5, a0=math.pi / 2): slab(soft([(p[0] + (r if i % 2 == 0 else r * q) * math.cos(a0 + i * math.pi / k), p[2] + (r if i % 2 == 0 else r * q) * math.sin(a0 + i * math.pi / k)) for i in range(2 * k)], 6), p[1] - t, p[1], m, .06)
INK = '#5a3a30'
def eye(x, z, y=F - .2, s=1): ball(mat(INK, None, .25), (x, y, z), (.06 * s, .04, .08 * s))
def smile(x, z, w=.16, y=F - .2, d=.1, r=.026): tube([(x + w * t, y, z - d * (1 - t * t)) for t in np.linspace(-1, 1, 16)], r, mat(INK, None, .5))
def cheek(x, z, y=F - .17): ball(mat('#f29a9a', None, .9), (x, y, z), (.1, .03, .07))
def ure():
    wappen('#cfe9f3', '#e2f3f8', '#5fa9c4'); y = yarn('#f6b93b')
    for i in range(14): a = i * math.pi / 7; ball(y, (.7 * math.cos(a), F, .7 * math.sin(a)), (.2, .08, .1), (0, -a, 0))
    ball(yarn('#ffd766'), (0, F, 0), (.56, .16, .56)); [eye(s * .2, .08) for s in (-1, 1)]; [cheek(s * .33, -.1) for s in (-1, 1)]; smile(0, -.08, .15)
def ari():
    wappen('#fdeccb', '#fff5de', '#e08a9b'); g = mat('#4f8a45', '#8dbb5e', .7, 2)
    for x, z, dx in ((0, .3, 0), (-.44, .08, -.2), (.44, .08, .2)): tube([(dx * .1, F, -.75), (dx * .8, F, -.3), (x, F, z)], .035, g)
    for a, l in ((2.3, .6), (.85, .6), (2.75, .45), (.4, .45)): leaf((0, -.42), a, l, g, F)
    daisy((0, F - .1, .38), .42, '#f2788c'); daisy((-.5, F - .08, .08), .33, '#ffb14e'); daisy((.5, F - .08, .08), .33, '#b495e0')
    b = yarn('#e8637c'); [ball(b, (s * .2, F - .12, -.52), (.2, .08, .12), (0, s * .4, 0)) for s in (-1, 1)]; ball(b, (0, F - .16, -.52), (.09, .08, .09)); [tube([(0, F - .1, -.54), (s * .1, F - .1, -.72), (s * .22, F - .1, -.86)], .045, b) for s in (-1, 1)]
def suki():
    wappen('#ffe0e4', '#fff0f0', '#d94f69'); heart((0, F, .06), .82, yarn('#e2475f', '#f0667a'), .2); heart((.62, F - .22, .62), .22, yarn('#ff9fae'), .1); heart((-.7, F - .05, -.5), .17, yarn('#ff9fae'), .1)
    ball(mat('#ffffff', None, .3), (-.38, F - .24, .38), (.11, .03, .07), (0, .6, 0))
def wara():
    wappen('#d9efcf', '#ebf7e2', '#e79a2f'); ball(yarn('#ffcf4d', '#ffdc72'), (0, F, 0), (.82, .2, .82)); k = mat(INK, None, .5)
    for s in (-1, 1): tube([(s * .34 + .15 * t, F - .2, .2 + .13 * (1 - t * t)) for t in np.linspace(-1, 1, 14)], .04, k); cheek(s * .55, -.06, F - .19)
    slab([(.36 * math.cos(a), -.12 + .4 * math.sin(a)) for a in np.linspace(math.pi, 2 * math.pi, 30)], F - .24, F - .15, mat('#a5363f', None, .6), .03); ball(mat('#f58a90', None, .6), (0, F - .24, -.38), (.17, .03, .09))
def bik():
    wappen('#e3dbf6', '#f0ebfb', '#7a62bd'); star((0, F, 0), 1.0, yarn('#ffcf3f', '#ffdd6a'), .66, .12, 9); m = yarn('#e2475f')
    tube([(0, F - .22, .5), (0, F - .22, -.08)], .13, m, radii=[1.25, .7]); ball(m, (0, F - .22, .52), .16); ball(m, (0, F - .22, -.42), .15)
def gan():
    wappen('#ffe3b8', '#fff0d3', '#c1523f'); needle2((.72, F - .1, .78), (-.4, F - .05, -.5), '#4f9a98', r=.06); needle2((-.72, F - .1, .78), (.4, F - .05, -.5), '#e8a13f', r=.06)
    yarnball((0, F - .35, -.16), .56, '#d9506a', '#e8708a', tail=False, seed=3); star((0, F - .3, .72), .2, yarn('#ffd34d'), .5, .1)
def muz():
    wappen('#d3ebe6', '#e6f5f1', '#4f9a98'); y = yarn('#e8923f', '#f0a860')
    tube([(p[0], F - .1, p[1]) for p in (lambda P: [tuple(.5 * (2 * np.array(P[i]) + (np.array(P[i + 1]) - P[i - 1]) * t + (2 * np.array(P[i - 1]) - 5 * np.array(P[i]) + 4 * np.array(P[i + 1]) - P[i + 2]) * t * t + (3 * np.array(P[i]) - P[i - 1] - 3 * np.array(P[i + 1]) + P[i + 2]) * t ** 3)) for i in range(1, len(P) - 2) for t in np.linspace(0, 1, 8, endpoint=False)])([(-.4, .1), (-.38, .4), (-.22, .66), (.04, .74), (.3, .62), (.38, .36), (.24, .1), (.04, -.08), (0, -.32), (0, -.5)])], .11, y)
    ball(y, (0, F - .1, -.62), .14); [tube([(x + .1 * math.cos(a) * (1 + a / 14), F - .02, z + .1 * math.sin(a) * (1 + a / 14)) for a in np.linspace(0, 11, 60)], .03, yarn('#c98ad0')) for x, z in ((-.66, -.32), (.68, -.2))]
def tuk():
    wappen('#55619c', '#6c79b6', '#f0cf73'); o = [(.7 * math.cos(a), .7 * math.sin(a)) for a in np.linspace(.75, 2 * math.pi - .75, 50)] + [(.36 + .5 * math.cos(a), .5 * math.sin(a)) for a in np.linspace(2 * math.pi - 1.263, 1.263, 40)][1:-1]
    slab([(x * 1.02 - .16, z * 1.02 - .06) for x, z in o], F - .16, F, yarn('#ffdf7e', '#ffeaa8'), .05); k = mat(INK, None, .5); tube([(-.62 + .1 * t, F - .18, .04 - .06 * (1 - t * t)) for t in np.linspace(-1, 1, 12)], .028, k); cheek(-.6, -.14)
    for x, z, s in ((.3, .02, .32), (.55, .34, .42), (.26, .68, .3)): text('z', yarn('#fff6dc'), (x, F, z), s * 1.5, .05, .03)
    [star((x, F, z), .1, yarn('#fff1b8'), .5, .06) for x, z in ((-.2, .82), (.66, -.42))]
def sab():
    wappen('#dbe6ee', '#ebf2f7', '#7d9cc0'); w = yarn('#fbfdff', '#eef4fa')
    for x, z, r in ((-.42, .2, .34), (0, .38, .44), (.42, .2, .34), (0, .08, .4), (-.2, .1, .3), (.24, .1, .3)): ball(w, (x, F, z), (r, .2, r))
    [eye(s * .19, .2, F - .22) for s in (-1, 1)]; tube([(.1 * t, F - .23, .02 + .05 * (1 - t * t)) for t in np.linspace(-1, 1, 12)], .024, mat(INK, None, .5)); [cheek(s * .34, .06, F - .2) for s in (-1, 1)]; d = mat('#5fa9e0', '#8cc6f0', .2, 2)
    for x, z in ((-.42, -.42), (0, -.58), (.42, -.42)): lathe([(0, -.13), (.09, -.1), (.12, -.02), (.08, .1), (0, .24)], d, (x, F - .05, z), 1)
def oen():
    wappen('#fff0c2', '#fff7dd', '#4f9a52'); c = ('#e2475f', '#ff8a9a'), ('#3f8fc4', '#86c2e8'); rnd = random.Random(2)
    for s, (a, b) in zip((-1, 1), c):
        tube([(s * .16, F, -.8), (s * .4, F - .05, -.1)], .06, wood('#c99a5f', '#e6c08a', 'z'))
        for i in range(110):
            t = rnd.uniform(0, 6.283); u = rnd.uniform(-1, 1); q = math.sqrt(1 - u * u); p = Vector((s * .43, F - .12, .24)); v = Vector((q * math.cos(t), -abs(u) * .6, q * math.sin(t))); tube([p, p + v * .3, p + v * .43 + Vector((0, 0, -.05))], .035, yarn(a if i % 3 else b))
def mata():
    wappen('#d6ecfa', '#e8f5fc', '#e07a4f'); o = lib.sc.collection.objects; b = set(o)
    _mitt('#e8637c', '#fff3df', 'heart'); r = Euler((0, .28, 0)).to_matrix().to_4x4()
    M = Matrix.Translation((-.06, F - .12, -.02)) @ r @ Matrix.Scale(.62, 4)
    for q in set(o) - b: q.matrix_world = M @ Matrix.LocRotScale(q.location, q.rotation_euler, q.scale)
    k = yarn('#f0a23f')
    for s, z in ((-1, .5), (1, .62)): [tube([(s * (R * math.cos(t)), F, z - .3 + R * math.sin(t)) for t in np.linspace(.35, .95, 10)], .035, k) for R in (.78, .93)]
def yomi():
    wappen('#e6d9f4', '#f3ebfb', '#8a74c4'); flat([(x, z - .08) for x, z in rr(1.36, .92, .08)], F, mat('#fff6e2', '#fffbf0', .9, 4, .1), .1, .03); y = yarn('#e3b877'); tube([(-.66, F - .03, .36), (0, F - .05, -.14), (.66, F - .03, .36)], .028, y); [tube([(s * .66, F - .03, -.52), (s * .2, F - .04, -.06)], .02, y) for s in (-1, 1)]
    heart((0, F - .04, -.08), .24, yarn('#e2475f'), .1); g = yarn('#4f9a52'); ball(felt('#7cc06a', '#94d182'), (.6, F - .12, .46), (.3, .1, .3)); tube([(.46, F - .25, .46), (.57, F - .26, .34), (.76, F - .25, .6)], .05, yarn('#fffdf5'))
K = dict(ure=ure, ari=ari, suki=suki, wara=wara, bik=bik, gan=gan, muz=muz, tuk=tuk, sab=sab, oen=oen, mata=mata, yomi=yomi)
if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['post!']:
        t = 0
        for n in K:
            i = Image.open(f'{OUT}/re-{n}.png').convert('RGBA'); i = i.crop(i.getchannel('A').point(lambda v: 255 * (v > 30)).getbbox()).resize((176, 176), Image.LANCZOS); f = os.path.join(HERE, f'../../img/mail/re-{n}.webp'); i.save(f, quality=84, method=6); t += os.path.getsize(f)
        print('合計', t // 1024, 'KB'); sys.exit()
    for n in [n for n in K if 'all' in a or n in a]: K[n](); render('re-' + n, 330, 330)
