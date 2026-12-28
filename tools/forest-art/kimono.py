# お正月の着物とはかま。ぽちゃまる3着、ぶどうくん3着。
#   ART_S=32 ART_SCALE=.75 python3 kimono.py all    … 描く（ART_OUT へ）。名前（ume yuki yagasuri mon matsu ichi）をならべると、それだけ
#   python3 kimono.py post            … 細いふちどりをつけて、img/wear/ へ書き出し、js/chara.js の PLACE に書く数字を出す
# キャラの絵（640×640）と同じ場所に、同じ大きさで描く。布は1まいずつ、形（多角形）・もよう（PIL でかく）・ふくらみ（高さ）で作り、Blender で光をあてる。
# えりは、かならず「右前」＝見る人から見て、アルファベットの y の形（右上から左下へ行くえりが、上）。反対は、なくなった人の着方なので、しない
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.environ.get('ART_OUT', '/tmp/forest-out'); DST = os.path.join(HERE, '../../img/wear')
O = 64; N = 768; Q = 2; PX = 200; W = N / 100      # O=まわりの広さ, Q=1px を何点でつくるか
TAU = math.tau; G = N * Q
YY, XX = np.mgrid[0:G, 0:G] / Q - O      # それぞれの点の、キャラの絵の上の場所
rgb = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], 'f4')

# ---- 形 ----
def curve(pts, n=14):
    """点を、なめらかにつなぐ（とじた線）。('c', x, y) は、かど"""
    P = [(p[1], p[2], 1) if p[0] == 'c' else (*p, 0) for p in pts]; m = len(P); o = []
    for i in range(m):
        a, b, c, d = (np.array(P[(i + k) % m][:2], float) for k in (-1, 0, 1, 2)); cb, cc = P[i][2], P[(i + 1) % m][2]; t1 = np.zeros(2) if cb else (c - a) / 2; t2 = np.zeros(2) if cc else (d - b) / 2
        if cb: t1 = (c - b) * .6
        if cc: t2 = (c - b) * .6
        for t in np.linspace(0, 1, n, endpoint=False): o.append(tuple((2 * t**3 - 3 * t**2 + 1) * b + (t**3 - 2 * t**2 + t) * t1 + (-2 * t**3 + 3 * t**2) * c + (t**3 - t**2) * t2))
    return o
def mask(pts, n=14, raw=False):
    i = Image.new('L', (G, G)); ImageDraw.Draw(i).polygon([((x + O) * Q, (y + O) * Q) for x, y in (pts if raw else curve(pts, n))], fill=255); return np.asarray(i) > 127
def blur(m, r): return np.asarray(Image.fromarray((np.clip(m, 0, 1) * 255).astype('u1')).filter(ImageFilter.GaussianBlur(r * Q)), 'f4') / 255
def puff(m, r=3): return np.sqrt(np.clip((blur(m, r) - .5) * 2, 0, 1))      # ふちで0、中で1
def band(pts, w):      # 点をつないだ帯。w=はば（はじめ, おわり）
    p = np.array(pts, float); t = np.linspace(0, len(p) - 1, 60); q = np.stack([np.interp(t, range(len(p)), p[:, i]) for i in (0, 1)], 1); k = np.ones(13) / 13; e = np.pad(q, ((6, 6), (0, 0)), 'edge'); s = np.stack([np.convolve(e[:, i], k, 'valid') for i in (0, 1)], 1); s[0], s[-1] = q[0], q[-1]
    d = np.gradient(s, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; n = np.stack([-d[:, 1], d[:, 0]], 1) * np.linspace(*w, 60)[:, None] / 2; return [tuple(v) for v in np.concatenate([s + n, (s - n)[::-1]])]

# ---- もよう。640×640 の絵に、4倍の大きさで描く ----
class Cloth:
    K = 4
    def __init__(s, c, c2=None, y0=300, y1=590):
        g = np.clip((np.arange(N * s.K) / s.K - O - y0) / (y1 - y0), 0, 1)[:, None]; a = rgb(c) + (rgb(c2 or c) - rgb(c)) * (g * g * (3 - 2 * g)); s.i = Image.fromarray(np.broadcast_to(a[:, None], (N * s.K, N * s.K, 3)).astype('u1').copy()); s.d = ImageDraw.Draw(s.i)
    def p(s, x, y): return ((x + O) * s.K, (y + O) * s.K)
    def poly(s, P, c): s.d.polygon([s.p(*q) for q in P], fill=c)
    def line(s, P, c, w): s.d.line([s.p(*q) for q in P], fill=c, width=max(1, round(w * s.K)), joint='curve')
    def dot(s, x, y, r, c, ry=None): a, b = s.p(x, y); r *= s.K; q = (ry or r / s.K) * s.K; s.d.ellipse((a - r, b - q, a + r, b + q), fill=c)
    def ring(s, x, y, r, c, w): a, b = s.p(x, y); r *= s.K; s.d.ellipse((a - r, b - r, a + r, b + r), outline=c, width=round(w * s.K))
    def ume(s, x, y, r, c, eye='#f3cf62', a0=0., edge=None):      # 梅の花。丸い花びら5まい
        for e, col in ((r * .10, edge), (0, c)):
            if col: [s.dot(x + r * .56 * math.sin(a0 + i * TAU / 5), y - r * .56 * math.cos(a0 + i * TAU / 5), r * .45 + e, col) for i in range(5)]; s.dot(x, y, r * .4, col)
        for i in range(10): a = a0 + (i + .5) * TAU / 10; q = r * (.52 if i % 2 else .40); s.line([(x, y), (x + q * math.sin(a), y - q * math.cos(a))], eye, r * .055); s.dot(x + q * math.sin(a), y - q * math.cos(a), r * .075, eye)
        s.dot(x, y, r * .15, eye)
    def yukiwa(s, x, y, r, c, inn=None):      # 雪輪。丸に6つのくぼみ
        f = lambda r: [(x + r * k * math.sin(t), y - r * k * math.cos(t)) for t in np.linspace(0, TAU, 180) for k in (1 - .17 * max(0, math.cos(6 * t)) ** 6,)]
        s.poly(f(r), c); inn and s.poly(f(r * .84), inn)
    def kumo(s, x, y, w, c, h=7):      # かすみ。横長の丸い帯を、ずらして重ねる
        for dx, dy, k in ((0, 0, 1), (.18, -1, .62), (-.16, 1, .66)): a, b = s.p(x + dx * w - w * k / 2, y + dy * h - h / 2); s.d.rounded_rectangle((a, b, a + w * k * s.K, b + h * s.K), h * s.K / 2, fill=c)
    def asanoha(s, r, c, w):      # 麻の葉
        h = r * math.sqrt(3) / 2
        for j in range(-2, int(N / h) + 2):
            for i in range(-1, int(N / r) + 2):
                x, y = i * r + (j % 2) * r / 2 - O, j * h - O
                for T in ([(x, y), (x + r, y), (x + r / 2, y + h)], [(x + r, y), (x + r * 1.5, y + h), (x + r / 2, y + h)]):
                    m = (sum(q[0] for q in T) / 3, sum(q[1] for q in T) / 3); s.line(T + [T[0]], c, w); [s.line([q, m], c, w) for q in T]
    def shippo(s, r, c, w):      # 七宝
        for j in range(int(N / r) + 2):
            for i in range(int(N / r / 2) + 2): s.ring(i * 2 * r + (j % 2) * r - O, j * r - O, r, c, w)
    def ichimatsu(s, k, c):
        for j in range(int(N / k) + 1):
            for i in range(j % 2, int(N / k) + 1, 2): s.poly([(i * k - O, j * k - O), (i * k + k - O, j * k - O), (i * k + k - O, j * k + k - O), (i * k - O, j * k + k - O)], c)
    def yagasuri(s, w, h, c, c2):      # 矢がすり。たての列ごとに、矢羽根のむきがかわる
        for i in range(int(N / w) + 2):
            x = i * w - O; up = i % 2
            for j in range(-1, int(N / h) + 2):
                y = j * h - O + up * h / 2; k = w * .62 * (-1 if up else 1); f = lambda a, b, c: s.poly([(x, y + a), (x + w / 2, y + a + k), (x + w, y + a), (x + w, y + b), (x + w / 2, y + b + k), (x, y + b)], c)
                f(0, h * .52, c); s.line([(x + w / 2, y + k), (x + w / 2, y + h * .52 + k)], c2, .7)
            s.line([(x, -O), (x, N)], c2, .8)
    def matsu(s, x, y, r, c, vein, a0=0):      # 松。半円のおうぎの重なり
        for dx, dy, k in ((-.62, .30, .72), (.62, .30, .72), (0, -.18, .95)):
            a, b = x + dx * r, y + dy * r; k *= r; P = [(a + k * math.cos(t), b - k * .80 * math.sin(t)) for t in np.linspace(0, math.pi, 40)]; s.poly(P + [(a - k * .5, b + k * .18), (a + k * .5, b + k * .18)], c); s.line(P, vein, r * .055)
            for t in np.linspace(.35, math.pi - .35, 7): s.line([(a, b + k * .05), (a + k * .82 * math.cos(t), b - k * .66 * math.sin(t))], vein, r * .05)
    def stripe(s, k, c, w, x0=0):
        for i in range(int(N / k) + 2): s.line([(i * k - O + x0, -O), (i * k - O + x0, N)], c, w)
    def keito(s, x, y, r, c, ink):      # 紋。毛糸玉と、編み針2本
        s.line([(x - r * 1.05, y - r * 1.15), (x + r * .55, y + r * .55)], c, r * .17); s.line([(x + r * 1.05, y - r * 1.15), (x - r * .55, y + r * .55)], c, r * .17); [s.dot(x + q * r * 1.08, y - r * 1.18, r * .20, c) for q in (-1, 1)]; s.dot(x, y + r * .1, r * .82, ink); s.dot(x, y + r * .1, r * .72, c)
        for q in (-.42, 0, .42): s.line([(x + r * (q - .42 + .75 * t) * .9, y + r * .1 + r * (.62 * (1 - 2 * t) + q * .35) * .85) for t in np.linspace(.08, .92, 12)], ink, r * .085)
    def arr(s, wrap=None):
        """wrap=(まん中, 半径): 丸い体にそって、はしのもようをつめる"""
        a = np.asarray(s.i.resize((G, G), Image.BOX), 'f4')
        if wrap: cx, r = wrap; u = np.clip((XX - cx) / r, -.985, .985); xs = cx + r * np.arcsin(u) * .92; a = a[np.arange(G)[:, None], np.clip(((xs + O) * Q).round().astype(int), 0, G - 1)]
        return a

def scatter(seed, n, box, dist):
    g = np.random.default_rng(seed); P = []
    for _ in range(6000):
        p = (g.uniform(box[0], box[2]), g.uniform(box[1], box[3]))
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) > dist for q in P): P.append(p)
        if len(P) >= n: break
    return P

def draw(names):
    import bpy
    import lib as B
    from lib import ball, tube
    P3 = lambda x, y, f=0.: ((x - 320) / 100, -f / 100, (320 - y) / 100)
    mt = {}
    def begin():
        B.reset(4, '#fbf3ea', .74); B.sc.render.engine = 'CYCLES'; mt.clear(); B.sun((.5, .8, -.8), 2.2, '#fff3dc', 9); B.sun((-.7, .5, -.1), .5, '#dfe2ff', 20); B.camera((0, -20, 0), (0, 0, 0), ortho=W)
    def end(n): B.render('ky-' + n, N * PX / 100, N * PX / 100)
    def clothm(rough=.62):
        if rough in mt: return mt[rough]
        m = bpy.data.materials.new('k'); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; a = t.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'c'
        for s in ('Base Color', 'Emission Color'): t.links.new(a.outputs['Color'], b.inputs[s])
        b.inputs['Roughness'].default_value = rough; b.inputs['Emission Strength'].default_value = .10; b.inputs['Sheen Weight'].default_value = .2; mt[rough] = m; return m
    def gloss(c, rough=.4, emit=.12):
        k = (c, rough)
        if k in mt: return mt[k]
        m = bpy.data.materials.new('g'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = B.lin(c); b.inputs['Emission Color'].default_value = B.lin(c); b.inputs['Emission Strength'].default_value = emit; b.inputs['Roughness'].default_value = rough; mt[k] = m; return m
    def piece(m, col, h0=0., h=0., roll=6., r=3., rough=.62, ink=.42):
        """布1まい。m=形, col=もよう, h0=どのくらい手前か, h=ふくらみ・ひだ（px）, roll=ふちの丸み, ink=ふちの線のこさ"""
        col = col * (1 - ink * (1 - puff(m, 1.5)) ** 1.5)[..., None]; z = h0 + h + roll * puff(m, r); f = m[:-1, :-1] & m[1:, :-1] & m[:-1, 1:] & m[1:, 1:]; used = np.zeros_like(m); used[:-1, :-1] |= f; used[1:, :-1] |= f; used[:-1, 1:] |= f; used[1:, 1:] |= f
        idx = np.full(m.shape, -1); idx[used] = np.arange(used.sum()); j, i = np.nonzero(f); F = np.stack([idx[j, i], idx[j + 1, i], idx[j + 1, i + 1], idx[j, i + 1]], 1)
        z = np.broadcast_to(z, m.shape)[used]; V = np.stack([(XX[used] - 320) / 100, -z / 100, (320 - YY[used]) / 100], 1); d = bpy.data.meshes.new('k'); d.vertices.add(len(V)); d.vertices.foreach_set('co', V.astype('f4').ravel()); d.loops.add(F.size); d.loops.foreach_set('vertex_index', F.astype('i4').ravel()); d.polygons.add(len(F)); d.polygons.foreach_set('loop_start', np.arange(0, F.size, 4, dtype='i4')); d.update(calc_edges=True); d.polygons.foreach_set('use_smooth', np.ones(len(F), bool)); d.materials.append(clothm(rough))
        c = np.ones((len(V), 4), 'f4'); c[:, :3] = (np.broadcast_to(col, (*m.shape, 3))[used] / 255) ** 2.2; d.color_attributes.new('c', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', c.ravel()); return B.add(bpy.data.objects.new('k', d))
    plain = lambda c: np.broadcast_to(rgb(c), (G, G, 3))
    dome = lambda cx, r, k: k * np.sqrt(np.clip(1 - ((XX - cx) / r) ** 2, .02, 1))      # 丸い体のふくらみ
    def cord(pts, r, c, f=0.): return tube([P3(x, y, z + f) for x, y, z in pts], r / 100, gloss(c, .6, .1))
    def twist(pts, r, c, c2, f, tw=1.1):      # 2本よりのひも。pts は (よこ, たて, 手前)
        p = np.array(pts, float); t = np.linspace(0, len(p) - 1, 90); p = np.stack([np.interp(t, range(len(p)), p[:, i]) for i in range(3)], 1); L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p[:, :2], axis=0).T))]) / r / tw
        for o, k in ((0, c), (math.pi, c2)): cord([(x + r * .15 * math.sin(l + o), y + r * .6 * math.sin(l + o), z + r * .6 * math.cos(l + o)) for (x, y, z), l in zip(p, L)], r * .72, k, f)
    def flower(x, y, f, r, c, eye='#f3cf62', a0=0.):      # つまみ細工みたいな、梅の花
        for i in range(5): a = a0 + i * TAU / 5; ball(gloss(c, .7, .1), P3(x + r * .56 * math.sin(a), y - r * .56 * math.cos(a), f), (r * .0046, r * .0026, r * .0046))
        ball(gloss(eye, .35, .2), P3(x, y, f + r * .30), r * .0024)
    def pom(x, y, f, r, c): ball(gloss(c, .95, .15), P3(x, y, f), r / 100)

    # ======== ぽちゃまる。体のまん中 = 316 ========
    CX = 316
    BODY = [('c', 216, 449), (212, 480), (212, 520), (212, 560), ('c', 211, 588), (258, 597), (316, 599), (374, 597), ('c', 421, 588), (420, 560), (420, 520), (420, 480), ('c', 416, 449), (366, 470), (316, 482), (266, 470)]
    LSL = [('c', 240, 445), (222, 437), ('c', 203, 435), (198, 464), ('c', 193, 495), (183, 530), (177, 562), (181, 577), (196, 583), (216, 581), (230, 572), (239, 540), ('c', 247, 500)]      # ふりそで。手は、そで口から出る
    SHORT = [('c', 240, 445), (222, 437), ('c', 203, 435), (198, 464), ('c', 193, 495), (185, 520), (184, 538), (198, 546), (218, 545), (232, 536), ('c', 247, 500)]
    flip = lambda P: [(('c', 2 * CX - p[1], p[2]) if p[0] == 'c' else (2 * CX - p[0], p[1])) for p in P]
    OPEN = YY > np.interp(np.abs(XX - CX), [0, 30, 72, 104, 125], [502, 487, 462, 441, 430])      # えりの内がわは、あける
    def eri_p(col, haneri, date=None):
        """えり。下（見る人の左上→右下）、上（右上→左下）の順"""
        top = lambda q, d=0: [(CX + q * (104 - d), 441), (CX + q * (72 - d * .6), 466), (CX + q * (30 - d * .3), 489), (CX - q * (22 + d * .2), 516)]
        piece(mask(band(top(-1, 9), (13, 9)), raw=True), plain(haneri), 17, 0, 3, 2); piece(mask(band(top(1, 9), (13, 9)), raw=True), plain(haneri), 21, 0, 3, 2)
        if date: piece(mask(band(top(-1, 2), (8, 6)), raw=True), plain(date), 19, 0, 3, 2); piece(mask(band(top(1, 2), (8, 6)), raw=True), plain(date), 23, 0, 3, 2)
        for q, f in ((-1, 20), (1, 25)): piece(mask(band([(x + q * 3, y + 6) for x, y in top(q)], (17, 14)), raw=True), col, f, 0, 4, 2.4)
    def sleeves(shape, tex, lining, low):
        for q, S in ((-1, shape), (1, flip(shape))):
            m = mask(S); fold = 1.7 * np.sin((XX - CX) * q * .30 + (YY - 440) * .035) * np.clip((YY - 470) / 60, 0, 1); cuff = band([(CX + q * 113, 437), (CX + q * 118, 464), (CX + q * 123, 494)], (10, 10))
            piece(m, tex, 24, fold + 5 * np.clip(1 - np.abs((XX - CX) * q - 105) / 30, 0, 1), 8, 4, ink=.62); piece(mask(cuff, raw=True) & (YY < 496), plain(lining), 20, 0, 6, 2)
    def furisode(n, tex, eri, haneri, date, obi, age, jime, jime2, lining, fl, fl2):
        begin(); m = mask(BODY) & OPEN; wrapx = 316 - 38 + (YY - 520) * .10      # 前の合わせ目
        lap = 3.2 * np.clip((XX - wrapx) / 3, 0, 1) * (YY > 520); folds = (1.5 * np.sin((XX - CX) * .13 + 1) * np.clip((YY - 540) / 40, 0, 1)); piece(m, tex, 0, dome(CX, 122, 14) + lap + folds, 7, 4)
        piece(m & (YY > 588 + 7 * (1 - ((XX - CX) / 118) ** 2) - 5), plain(lining), 2, dome(CX, 122, 14), 5, 2)      # すその、ふき
        eri_p(eri, haneri, date)
        y0 = lambda y: y + 9 * np.sqrt(np.clip(1 - ((XX - CX) / 122) ** 2, 0, 1))
        inn = mask([('c', 203, 440), ('c', 429, 440), ('c', 429, 600), ('c', 203, 600)]) & (np.abs(XX - CX) < 113)
        piece(inn & (YY > y0(494)) & (YY < y0(506)), plain(age), 22, dome(CX, 122, 14) + 1.2 * np.sin(XX * .5 + 2 * np.sin(XX * .11)), 6, 2.2)      # おびあげ
        piece(inn & (YY > y0(502)) & (YY < y0(538)), obi, 26, dome(CX, 122, 14), 6, 2.5, .45)
        twist([(x, 520 + 9 * math.sqrt(max(0, 1 - ((x - CX) / 122) ** 2)), 34 + 14 * math.sqrt(max(0, 1 - ((x - CX) / 122) ** 2))) for x in np.linspace(CX - 111, CX + 111, 40)], 3.4, jime, jime2, 0)
        flower(CX, 529, 56, 14, fl); flower(CX - 17, 533, 52, 8.5, fl2, a0=.4); flower(CX + 17, 533, 52, 8.5, fl2, a0=-.4)
        sleeves(LSL, tex, lining, 0); end(n)
    def ume():
        c = Cloth('#d8384a', '#f7b7a6', 470, 596); g = np.random.default_rng(3)
        for x, y, w in ((214, 562, 70), (300, 580, 90), (408, 560, 76), (196, 520, 40), (438, 516, 40), (350, 552, 50)): c.kumo(x, y, w, '#f6dd9a', 6)
        for i, (x, y) in enumerate(scatter(8, 60, (176, 440, 458, 600), 23)): c.ume(x, y, [12.5, 9, 7][i % 3] * (.8 if y < 500 else 1.08), ['#fff6ee', '#ffd3d8', '#fff6ee', '#f6c84e'][i % 4], '#e2a02c' if i % 4 != 3 else '#c23a48', g.uniform(0, 1))
        for x, y in scatter(5, 110, (176, 440, 458, 600), 10): c.dot(x, y, 1.1, '#fbe3a4')
        o = Cloth('#e3b54a', '#d29a34', 500, 545); o.shippo(9, '#fbeab4', 1.3); [o.ume(x, 524 + (i % 2) * 8, 8, '#fff4dc' if i % 2 else '#d8485a') for i, x in enumerate(range(214, 430, 24))]
        furisode('ume', c.arr(), Cloth('#c42c42').arr(), '#fffaf2', '#f2c14e', o.arr((CX, 122)), '#fbe6e2', '#3f9a78', '#8fd0a8', '#fbe9d8', '#fff6ee', '#f28a98')
    def yuki():
        c = Cloth('#ebe7fa', '#9cc0ea', 470, 590); g = np.random.default_rng(4)
        for i, (x, y) in enumerate(scatter(12, 26, (180, 452, 454, 604), 37)): c.yukiwa(x, y, [19, 14, 16][i % 3] * (.75 if y < 505 else 1), ['#ffffff', '#b9acE6', '#ffffff'][i % 3], ['#c9def6', '#ddd5f5', '#f4d5e6'][i % 3])
        for i, (x, y) in enumerate(scatter(9, 46, (178, 440, 456, 600), 26)): c.ume(x, y, [8.5, 6][i % 2], ['#ffffff', '#f6d3e2', '#ffffff'][i % 3], '#e7cf8a', g.uniform(0, 1), '#c3bde6')
        for x, y in scatter(5, 130, (176, 440, 458, 600), 9): c.dot(x, y, 1.1, '#ffffff')
        o = Cloth('#c3bbe8', '#a9a4dc', 500, 545); o.shippo(9, '#efeafc', 1.3); [o.yukiwa(x, 528, 9, '#fbfaff', '#dfeefb') for x in range(196, 440, 30)]
        furisode('yuki', c.arr(), Cloth('#b7abe4').arr(), '#ffffff', '#a8d6ee', o.arr((CX, 122)), '#d9ecf8', '#8ab8dc', '#f4f8ff', '#ffffff', '#ffffff', '#f3cfe0')
    def yagasuri():
        begin(); c = Cloth('#fbf6fb'); c.yagasuri(17, 40, '#9a6cb4', '#e9dcf0'); tex = c.arr(); m = mask(BODY) & OPEN; piece(m & (YY < 540), tex, 0, dome(CX, 122, 14), 7, 4); eri_p(tex, '#fffdf6', '#f0b9c6')
        # はかま。前のひだと、すその梅
        h = Cloth('#7c2447', '#94335a', 500, 596); [h.ume(x, y, r, k, '#f0c65e', a) for x, y, r, k, a in ((236, 572, 12, '#fff2ee', .2), (256, 585, 8, '#f5b6c4', .7), (222, 588, 8, '#f5b6c4', 0), (398, 576, 11, '#fff2ee', .5), (378, 588, 7.5, '#f5b6c4', .1), (414, 590, 7, '#f0c65e', .3))]; [h.dot(x, y, 1.3, '#f0c65e') for x, y in ((246, 560), (268, 574), (226, 556), (386, 566), (410, 560), (366, 578), (402, 592))]
        top = lambda y: y + 9 * np.sqrt(np.clip(1 - ((XX - CX) / 122) ** 2, 0, 1)); H = mask([('c', 208, 500), ('c', 424, 500), (429, 550), ('c', 438, 590), (376, 599), (316, 601), (256, 599), ('c', 194, 590), (203, 550)])
        u = (XX - CX) / (1 + .12 * np.clip((YY - 510) / 80, 0, 1)) / 21.; pl = (u - np.floor(u)); pl = np.where(u > 0, 1 - pl, pl); piece(H & (YY > top(503)), h.arr() * (1 - .20 * (pl < .12))[..., None], 24, dome(CX, 126, 14) + 5.5 * pl * np.clip((YY - 510) / 22, .25, 1), 6, 2.5)
        piece(H & (YY > top(500)) & (YY < top(515)), plain('#8f2f55'), 32, dome(CX, 122, 14), 5, 2.2)
        # むすんだリボン（見る人の左）
        bx, by = 272, 518
        for q, a in ((-1, 0), (1, 0)): piece(mask([('c', bx, by - 4), (bx + q * 12, by - 13), (bx + q * 28, by - 13), (bx + q * 31, by), (bx + q * 27, by + 9), (bx + q * 12, by + 7), ('c', bx, by + 4)]), plain('#a83c66'), 48, 2 * np.sin((YY - by) * .5), 8, 3)
        for q, l in ((-1, 50), (1, 40)): piece(mask([('c', bx - 3, by), ('c', bx + 4, by), (bx + q * 7 + 6, by + l * .6), ('c', bx + q * 10 + 8, by + l), ('c', bx + q * 10 - 1, by + l - 5), ('c', bx + q * 10 - 9, by + l), (bx + q * 7 - 6, by + l * .6)]), plain('#a83c66'), 44, 1.5 * np.sin((XX - bx) * .6), 5, 2.4)
        ball(gloss('#b84a72', .6, .1), P3(bx, by, 60), (.065, .05, .075)); sleeves(SHORT, tex, '#f0b9c6', 0); end('yagasuri')

    # ======== ぶどうくん。体のまん中 = 322。左右の足は手なので、そでを通す ========
    BX = 322; BR = 246
    HW = np.array([(250, 125, 513), (280, 119, 522), (300, 114, 530), (340, 103, 540), (380, 94, 547), (420, 89, 555), (460, 85, 558), (500, 84, 558), (540, 90, 554)], float)
    Lx = lambda y, o=6: float(np.interp(y, HW[:, 0], HW[:, 1])) - o; Rx = lambda y, o=6: float(np.interp(y, HW[:, 0], HW[:, 2])) + o
    KATA = YY > 262 + 15 * np.clip((np.abs(XX - BX) - 168) / 30, 0, 2) ** 2      # かたの、丸み
    TOR = [('c', Lx(284), 284), (Lx(340), 340), (Lx(400), 400), ('c', Lx(470), 470), ('c', 238, 500), ('c', 404, 500), ('c', Rx(470), 470), (Rx(400), 400), (Rx(340), 340), ('c', Rx(284), 284), (440, 300), (BX, 306), (200, 300)]
    SL = [('c', Lx(286, 3), 286), (Lx(340, 6), 340), (Lx(400, 9), 400), (Lx(470, 12), 470), ('c', Lx(520, 13), 527), (110, 546), (170, 549), ('c', 236, 538), (238, 500), (229, 440), (209, 380), (186, 330), ('c', 160, 294)]
    SR = [('c', Rx(286, 3), 286), (Rx(340, 6), 340), (Rx(400, 9), 400), (Rx(470, 12), 470), ('c', Rx(520, 13), 527), (532, 546), (472, 549), ('c', 407, 538), (405, 500), (414, 440), (434, 380), (457, 330), ('c', 483, 294)]
    LEG = [('c', 226, 430), ('c', 418, 430), (424, 500), ('c', 434, 585), (380, 598), (322, 601), (264, 598), ('c', 210, 585), (220, 500)]
    def btop(q, d=0): return [(BX + q * (199 - d), 280), (BX + q * (150 - d * .8), 316), (BX + q * (80 - d * .5), 356), (BX + q * (12 - d * .3), 398), (BX - q * (62 + d * .2), 468)]
    def beri(col, haneri, w=26, date=None):
        clip = (XX > np.interp(YY, HW[:, 0], HW[:, 1]) - 4) & (XX < np.interp(YY, HW[:, 0], HW[:, 2]) + 4) & (YY < 452) & KATA
        for q, f in ((-1, 26), (1, 32)):
            piece(mask(band([(x - q * 8, y - 9) for x, y in btop(q)], (18, 15)), raw=True) & clip, plain(haneri), f - 3, dome(BX, BR, 20), 4, 2.5)
            if date: piece(mask(band([(x - q * 2, y - 1) for x, y in btop(q)], (12, 10)), raw=True) & clip, plain(date), f - 1.5, dome(BX, BR, 20), 4, 2.2)
            piece(mask(band([(x + q * 5, y + 10) for x, y in btop(q)], (w, w - 3)), raw=True) & clip, col, f, dome(BX, BR, 20), 5, 3)
    def neck(m): return m & (YY > np.interp(np.abs(XX - BX), [0, 12, 80, 150, 199, 230], [405, 400, 358, 318, 284, 266]))      # えりの内がわは、あける
    def bsl(tex, lining, f=24):
        for q, S in ((-1, SL), (1, SR)):
            u = (XX - BX) * q; fold = 3 * np.sin(u * .085 + (YY - 330) * .012) * np.clip((YY - 380) / 110, 0, 1); m = mask(S); piece(m, tex, f, fold + 16 * np.sqrt(np.clip(1 - ((u - 158) / 95) ** 2, 0, 1)), 9, 5, ink=.55); piece(mask(band([(BX + q * (244 if q < 0 else 240), 526), (BX + q * 205, 545), (BX + q * 150, 548), (BX + q * 87, 538)], (11, 10)), raw=True), plain(lining), f - 4, 14 * np.sqrt(np.clip(1 - ((u - 158) / 95) ** 2, 0, 1)), 7, 2.5)
    def hakama(tex, himo, himo2, f=34, pleat=24.):
        m = mask(LEG); u = (XX - BX) / (1 + .14 * np.clip((YY - 440) / 150, 0, 1)); k = np.abs(u) / pleat; pl = k - np.floor(k); piece(m, tex * (1 - .22 * (pl > .90))[..., None], f, 14 * np.sqrt(np.clip(1 - (u / 125) ** 2, 0, 1)) + 7 * (1 - pl) * np.clip((YY - 445) / 40, .2, 1) - 6 * np.clip(1 - np.abs(u) / 4, 0, 1) * np.clip((YY - 520) / 40, 0, 1), 7, 3)
        piece(mask(band([(222, 438), (BX, 444), (422, 438)], (20, 20)), raw=True), himo, f + 12, 14 * np.sqrt(np.clip(1 - ((XX - BX) / 125) ** 2, 0, 1)), 6, 3)
        # 十文字の、ひも
        piece(mask([('c', BX - 9, 424), ('c', BX + 9, 424), ('c', BX + 10, 500), ('c', BX - 10, 500)]), himo2, f + 30, 0, 6, 3); piece(mask([('c', BX - 40, 434), ('c', BX + 40, 434), ('c', BX + 40, 453), ('c', BX - 40, 453)]), himo2, f + 36, 0, 6, 3)
    def torso(tex, f=0, m=None): piece(neck(mask(TOR)) if m is None else m, tex, f, dome(BX, BR, 20), 8, 5)
    def mon():
        begin(); inner = Cloth('#4a4a58').arr(); torso(inner, 0); beri(inner, '#fffdf6')
        k = Cloth('#f1efe9'); k.stripe(12, '#8d8f9c', 4.2, 2); k.stripe(12, '#5f6170', 1.1, 8); hakama(k.arr(), Cloth('#dcdad6').arr(), Cloth('#fbfaf6').arr())
        # はおり。前があいて、中の着物が見える
        c = Cloth('#25242f', '#1d1c27'); [c.keito(x, y, 15, '#fffdf4', '#25242f') for x, y in ((178, 366), (466, 366), (142, 452), (502, 452))]; tex = c.arr()
        yy = np.interp(YY, [270, 300, 360, 440, 540], [150, 118, 84, 72, 74])      # 前のはしの場所
        for q in (-1, 1):
            u = (XX - BX) * q; m = mask([('c', 60, 262), ('c', 590, 262), ('c', 590, 545), ('c', 60, 545)]) & (u > yy) & (XX > np.interp(YY, HW[:, 0], HW[:, 1]) - 5) & (XX < np.interp(YY, HW[:, 0], HW[:, 2]) + 5) & (YY > 286 - 30 * np.clip((u - 150) / 60, 0, 1)) & (u < 215) & KATA; piece(m, tex, 42, dome(BX, BR, 20), 8, 4)
            piece(m & (u < yy + 21), Cloth('#34333f').arr(), 47, dome(BX, BR, 20), 6, 3)
        bsl(tex, '#fffdf6', 44)
        for q in (-1, 1): twist([(BX + q * 82, 402, 80), (BX + q * 50, 414, 88), (BX + q * 20, 419, 92)], 4.6, '#fffdf6', '#e9e2d2', 0); pom(BX + q * 18, 420, 98, 12.5, '#fffefa'); cord([(BX + q * 6, 424, 92), (BX + q * 12, 446, 98), (BX + q * 17, 470, 98)], 3.2, '#fffdf6')
        end('mon')
    def matsu():
        begin(); c = Cloth('#2f7355', '#24604a', 300, 560); c.asanoha(34, '#5fa57f', 1.5)
        for i, (x, y) in enumerate(((176, 372), (470, 368), (128, 440), (516, 446), (196, 470), (450, 476), (140, 516), (500, 520), (250, 420), (398, 424))): c.matsu(x, y, 25 if i < 2 else 21, ['#f0cf72', '#cfe6b4', '#fbf3dc'][i % 3], '#2f7355')
        tex = c.arr((BX, BR)); torso(tex); beri(Cloth('#285f49').arr(), '#fffdf6', date='#e6b84e')
        k = Cloth('#d9b25a', '#c4943e', 440, 595); k.stripe(12, '#f3dc97', 3.4, 2); k.stripe(12, '#a9772c', 1.0, 8); hakama(k.arr(), Cloth('#c99a42').arr(), Cloth('#e8c878').arr()); bsl(tex, '#e6b84e'); end('matsu')
    def ichi():
        begin(); c = Cloth('#f4f1ea'); c.ichimatsu(26, '#3c4f8f'); g = np.random.default_rng(1)
        for j in range(0, int(N / 26) + 1):
            for i in range(0, int(N / 26) + 1):
                if (i + j) % 2 == 0 and (i // 2 + j) % 3 == 0: c.ume(i * 26 + 13 - O, j * 26 + 13 - O, 9, '#e58a9c' if (i + j) % 4 else '#e9b94a', '#fff3cf')
        tex = c.arr((BX, BR)); torso(tex); leg = mask([('c', 224, 430), ('c', 420, 430), (424, 500), ('c', 418, 586), (372, 597), (322, 600), (272, 597), ('c', 226, 586), (220, 500)]); lap = 5 * np.clip((XX - (BX - 34)) / 4, 0, 1); d2 = 18 * np.sqrt(np.clip(1 - ((XX - BX) / 118) ** 2, 0, 1))
        piece(leg, tex, 6, d2 + lap, 8, 4); piece(leg & (YY > 582 + 9 * np.sqrt(np.clip(1 - ((XX - BX) / 118) ** 2, 0, 1))), plain('#e58a9c'), 9, d2, 5, 2); beri(Cloth('#31427c').arr(), '#fffdf6', date='#e58a9c')
        o = Cloth('#e9b94a', '#d79f33', 430, 480); o.shippo(10, '#fbe7ad', 1.5); y0 = lambda y: y + 8 * np.sqrt(np.clip(1 - ((XX - BX) / 118) ** 2, 0, 1)); piece((np.abs(XX - BX) < 106) & (YY > y0(432)) & (YY < y0(474)), o.arr((BX, 118)), 38, d2, 6, 3, .45)
        twist([(x, 453 + 8 * math.sqrt(max(0, 1 - ((x - BX) / 118) ** 2)), 44 + 18 * math.sqrt(max(0, 1 - ((x - BX) / 118) ** 2))) for x in np.linspace(BX - 104, BX + 104, 40)], 4., '#c8485c', '#f3a3ae', 0); flower(BX, 462, 72, 15, '#fff6ee'); bsl(tex, '#e58a9c'); end('ichi')
    D = {'ume': ume, 'yuki': yuki, 'yagasuri': yagasuri, 'mon': mon, 'matsu': matsu, 'ichi': ichi}
    for n in D:
        if 'all' in names or n in names: D[n]()

# ---- 仕上げ ----
# 書き出す名前: (つける場所 [よこ, たて]（js/chara.js の SPOT の D と同じ）, ふちの色)
FIN = {'ky-ume': ((.4935, .70), (.45, .16, .20)), 'ky-yuki': ((.4935, .70), (.44, .43, .64)), 'ky-yagasuri': ((.4935, .70), (.34, .16, .30)), 'ky-mon': ((.5, .5), (.16, .15, .20)), 'ky-matsu': ((.5, .5), (.14, .26, .20)), 'ky-ichi': ((.5, .5), (.20, .22, .38))}
def line(i, c, a=.80, w=5):
    A = i.getchannel('A'); s = A.point(lambda v: min(255, max(0, v - 10) * 9)); e = np.asarray(s.filter(ImageFilter.MaxFilter(w)).filter(ImageFilter.GaussianBlur(.8)), 'f4') / 255 * a
    f = np.asarray(i, 'f4') / 255; al = f[..., 3]; o = al + e * (1 - al); r = (f[..., :3] * al[..., None] + np.array(c) * (e * (1 - al))[..., None]) / np.maximum(o, 1e-4)[..., None]; return Image.fromarray((np.clip(np.dstack([r, o]), 0, 1) * 255).astype('u1'))
def post(names):
    for n, (at, c) in FIN.items():
        if (names and n not in names) or not os.path.exists(f'{SRC}/{n}.png'): continue
        i = Image.open(f'{SRC}/{n}.png').convert('RGBA'); b = i.getchannel('A').point(lambda v: 255 * (v > 12)).getbbox(); u = i.width / W; m = round(5 * u / 100); b = (max(0, b[0] - m), max(0, b[1] - m), min(i.width, b[2] + m), min(i.height, b[3] + m)); q = 1.25 * 100 / u
        o = line(Image.fromarray(np.asarray(i.crop(b).convert('RGBa').resize((round((b[2] - b[0]) * q), round((b[3] - b[1]) * q)), Image.LANCZOS)), 'RGBa').convert('RGBA'), c); o.save(f'{DST}/{n}.webp', quality=86, method=6)
        w = (b[2] - b[0]) * 100 / u / 640; cx, cy = ((b[0] + b[2]) / 2 * 100 / u - O) / 640, ((b[1] + b[3]) / 2 * 100 / u - O) / 640; print(o.size, os.path.getsize(f'{DST}/{n}.webp') // 1024, f"'{n}':[{cx - at[0]:.4f},{cy - at[1]:.4f},{w:.4f},0]")
if __name__ == '__main__':
    if sys.argv[1:2] == ['post']: post(sys.argv[2:])
    else: A = sys.argv[1:]; sys.argv = sys.argv[:1]; draw(A)
