# 「わかばの森」の衣装（葉っぱと、つると、朝つゆ）。ぶどうくんの体に合わせて描く。
#   ART_S=48 python3 wakaba.py all    … 描く（ART_OUT へ）。名前をならべると、それだけ
#   python3 wakaba.py post            … 深い緑の細いふちどりをつけて、img/wear/ へ書き出し、js/chara.js の PLACE_W に書く数字を出す
# ぶどうくんの絵（640×640）と同じ場所に、同じ大きさで描く。P(よこpx, たてpx, 手前へ) が、絵の上の場所。
# ふくは、体のりんかく（HW）にそって葉っぱをならべるので、ぶどうくんだけ。顔のある物は、ここでは作らない
import math, os, sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.environ.get('ART_OUT', '/tmp/forest-out'); DST = os.path.join(HERE, '../../img/wear')
W = 7.68; PX = 200; TAU = math.tau
# ぶどうくんの体のりんかく: たてpx → 左はし, 右はし
HW = np.array([(210, 146, 493), (230, 137, 501), (250, 129, 508), (270, 122, 518), (290, 117, 526), (310, 112, 532), (330, 105, 538), (350, 99, 542), (370, 96, 545), (390, 93, 550), (410, 90, 553), (430, 89, 556), (450, 86, 557), (490, 84, 559)], float)

def draw(names):
    import bpy
    import lib as B
    from lib import mesh, obj, tube, ball
    V3 = lambda *a: np.array(a, float)
    P = lambda x, y, f=0.: V3((x - 320) / 100, -f, (320 - y) / 100)
    C = lambda h: np.array(B.lin(h)[:3])
    nrm = lambda v: v / max(1e-9, np.linalg.norm(v))
    def begin(sky=.70):
        B.reset(4, '#f4f7e6', sky); B.sc.render.engine = 'CYCLES'; B.sc.cycles.transparent_max_bounces = 16
        B.sun((.5, .8, -.8), 2.3, '#fff3d6', 10); B.sun((-.7, .5, -.1), .5, '#d9efe0', 20); B.camera((0, -20, 0), (0, 0, 0), ortho=W)
    def end(n): B.render('mr-' + n, W * PX, W * PX)
    _q = {}
    def leafm(rough=.55, emit=.10):
        k = ('leaf', rough, emit)
        if k in _q and _q[k][0] is B.sc: return _q[k][1]
        m = bpy.data.materials.new('leaf'); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; a = t.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'c'
        for s in ('Base Color', 'Emission Color'): t.links.new(a.outputs['Color'], b.inputs[s])
        b.inputs['Roughness'].default_value = rough; b.inputs['Emission Strength'].default_value = emit; b.inputs['Sheen Weight'].default_value = .25; _q[k] = (B.sc, m); return m
    def gloss(c, rough=.2, emit=.2, alpha=1.):
        m = bpy.data.materials.new('g'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; c = tuple(C(c)); b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = rough
        b.inputs['Emission Color'].default_value = (*c, 1); b.inputs['Emission Strength'].default_value = emit; b.inputs['Alpha'].default_value = alpha; b.inputs['Coat Weight'].default_value = .5; return m
    def sheet(X, K, m=None):
        """X[i,j]=場所, K[i,j]=色 の布を1まい"""
        nu, nv = X.shape[:2]; i = (np.arange(nu - 1)[:, None] * nv + np.arange(nv - 1)).ravel(); d = mesh(X.reshape(-1, 3), np.stack([i, i + nv, i + nv + 1, i + 1], 1), m or leafm(), True)
        q = d.color_attributes.new('c', 'FLOAT_COLOR', 'POINT'); q.data.foreach_set('color', np.concatenate([np.clip(K, 0, 1), np.ones((nu, nv, 1))], -1).reshape(-1).astype('f4')); return obj(d)
    FORM = {'oval': lambda v: np.sin(np.pi * v ** .82) ** .85, 'long': lambda v: np.sin(np.pi * v ** .7) ** .9, 'round': lambda v: np.sin(np.pi * np.clip(v, 0, 1) ** 1.05) ** .55}
    def leaf(p, d, n, L, w, c0, c1, vein='#e4f2a8', form='oval', cup=.18, droop=.12, twist=0., nv=5, wav=0.):
        """葉っぱ1まい。p=つけ根, d=のびる向き, n=おもての向き, w=はばの半分。c0=つけ根の色, c1=先の色"""
        d = nrm(d); s = nrm(np.cross(d, n)); n = np.cross(s, d); s, n = s * math.cos(twist) + n * math.sin(twist), n * math.cos(twist) - s * math.sin(twist)
        U, V = np.meshgrid(np.linspace(-1, 1, 41), np.linspace(.0, 1, 56), indexing='ij'); f = np.clip(FORM[form](V), 0, 1); a = np.abs(U)
        h = cup * w * (a ** 1.5) * f - droop * L * V ** 2 + wav * w * a * np.sin(V * 22) * f
        X = np.asarray(p) + V[..., None] * L * d + (U * f * w)[..., None] * s + h[..., None] * n
        K = C(c0) + (C(c1) - C(c0)) * V[..., None]; K = K * (1 - .30 * np.clip((a - .72) / .28, 0, 1))[..., None] * (.93 + .14 * (U > 0))[..., None]
        ph = (V * (nv + 1) - a * .9) % 1; side = (nv > 0) * np.clip(1 - np.abs(ph - .5) / .10, 0, 1) * (a < .82) * (V > .08) * (V < .9) * .40
        mid = np.clip(1.6 - a * f * w * 100 / 2.0, 0, 1) * (V < .93); g = np.maximum(side, mid * .9)[..., None]; return sheet(X, K * (1 - g) + C(vein) * g)
    def lobed(p, d, n, r, c0, c1, vein='#d8ecb0', kind='ivy', cup=.12):
        """つたの葉。まん中から、5つの先へ"""
        d = nrm(d); s = nrm(np.cross(d, n)); n = np.cross(s, d); T, R = np.meshgrid(np.linspace(0, TAU, 181), np.linspace(0, 1, 26), indexing='ij')
        tips = [(0, 1.05), (.95, .82), (-.95, .82), (2.0, .62), (-2.0, .62)]; w = lambda a: (a + np.pi) % TAU - np.pi
        o = np.maximum.reduce([.56 + 0 * T] + [q * np.clip(1 - np.abs(w(T - a)) / 1.05, 0, 1) ** .62 for a, q in tips]); o = np.where(np.abs(w(T - np.pi)) < .35, np.minimum(o, .30 + .3 * np.abs(w(T - np.pi))), o)
        x, z = np.sin(T) * o * R * r, np.cos(T) * o * R * r; h = cup * r * R ** 2 * np.cos(5 * T) * .4 - .25 * r * R ** 2
        X = np.asarray(p) + z[..., None] * d + x[..., None] * s + h[..., None] * n; K = C(c0) + (C(c1) - C(c0)) * R[..., None]; g = np.zeros_like(R)
        for a, q in tips: g = np.maximum(g, np.clip(1.4 - np.abs(np.sin(w(T - a))) * o * R * r * 100 / 1.2, 0, 1) * (np.cos(w(T - a)) > 0) * (R * o < q * .85))
        K = K * (1 - .28 * np.clip((R - .8) / .2, 0, 1))[..., None]; g = (g * .85)[..., None]; return sheet(X, K * (1 - g) + C(vein) * g)
    def clover(p, n, r, c0, c1, a0=0., k=4):
        """クローバー。ハートの葉が k まい、白い輪のもよう"""
        up = nrm(np.cross(np.cross(n, V3(0, 0, 1)), n)); sd = nrm(np.cross(up, n))
        for i in range(k):
            a = a0 + TAU * (i + .5) / k; d = up * math.cos(a) + sd * math.sin(a); s = nrm(np.cross(d, n)); U, V = np.meshgrid(np.linspace(-1, 1, 41), np.linspace(0, 1, 36), indexing='ij'); q = np.abs(U)
            f = np.sin(np.pi / 2 * np.clip(V * 1.25, 0, 1)) ** 1.1; e = 1 - .20 * np.exp(-(U / .22) ** 2) - .22 * q ** 4      # 先のくぼみと、丸み
            X = np.asarray(p) + (V * e * r)[..., None] * d + (U * f * r * (.52 if k == 4 else .60) * np.sqrt(np.clip(1 - .28 * V ** 6, 0, 1)))[..., None] * s + (.10 * r * q - .10 * r * V ** 2)[..., None] * n
            K = C(c0) + (C(c1) - C(c0)) * V[..., None]; b = np.clip(1 - np.abs(V - .52 + .14 * q) / .07, 0, 1) * .55; b = np.maximum(b, np.clip(1 - q / .05, 0, 1) * .5 * (V < .8)); K = K * (1 - .26 * np.clip((np.maximum(V, q) - .86) / .14, 0, 1))[..., None]; b = b[..., None]; sheet(X, K * (1 - b) + C('#eef8cf') * b)
    def daisy(p, r=.12, c='#fffdf4', seed=0, n=6, eye='#f7d35c'):
        g = np.random.default_rng(seed); m = gloss(c, .7, .12); a0 = g.uniform(0, TAU)
        for i in range(n): a = a0 + i * TAU / n; ball(m, (p[0] + r * .62 * math.cos(a), p[1] + g.uniform(-.01, .01), p[2] + r * .62 * math.sin(a)), (r * .46, r * .2, r * .31), (0, -a, 0))
        ball(gloss(eye, .5, .25), (p[0], p[1] - r * .16, p[2]), r * .27)
    def shiro(p, r=.16, seed=0):      # 白つめ草の花。小さな花びらの玉
        m, m2 = gloss('#fffef6', .7, .12), gloss('#e3efc0', .7, .1)
        for i in range(46): z = 1 - 2 * (i + .5) / 46; a = i * 2.39996; q = math.sqrt(1 - z * z); d = V3(q * math.cos(a), q * math.sin(a), z); ball(m if z > -.45 else m2, tuple(np.asarray(p) + d * r * .72), (r * .20, r * .20, r * .40), tuple(__import__('mathutils').Vector(tuple(d)).to_track_quat('Z', 'Y').to_euler()))
    def dew(p, s=.06, c='#bfeee0'):      # 朝つゆ。丸いガラスの玉
        ball(gloss(c, .08, .45, .80), p, s); ball(gloss('#ffffff', .1, 1.2), (p[0] - s * .34, p[1] - s * .9, p[2] + s * .36), (s * .24, s * .08, s * .30), (0, .5, 0)); ball(gloss('#ffffff', .1, .9), (p[0] + s * .36, p[1] - s * .9, p[2] - s * .40), s * .11)
    def vine(pts, r=.03, c='#7d9a4a', c2='#9dba62', tw=22):      # 2本よりの、つる
        pts = np.asarray(pts, float); t = np.linspace(0, 1, len(pts)); [tube([tuple(q + V3(0, -math.cos(tw * u * TAU / 2 + o), math.sin(tw * u * TAU / 2 + o)) * r * .7) for q, u in zip(pts, t)], r, gloss(k, .6, .08)) for o, k in ((0, c), (math.pi, c2))]
    def curl(p, s=1, r=.10, turns=1.6, m=None, th=.016):      # くるんとした、つるの先
        T = np.linspace(0, 1, 50); tube([(p[0] + s * (r * 2.0 * t + r * (1 - .75 * t) * math.sin(t * turns * TAU) * t ** .3), p[1], p[2] + r * (1 - .75 * t) * math.cos(t * turns * TAU) - r + .9 * r * t) for t in T], th, m or gloss('#9dc25a', .5, .1), radii=np.linspace(1.2, .5, 50))
    rad = lambda y: ((np.interp(y, HW[:, 0], HW[:, 2]) - np.interp(y, HW[:, 0], HW[:, 1])) / 200, (np.interp(y, HW[:, 0], HW[:, 2]) + np.interp(y, HW[:, 0], HW[:, 1])) / 2)
    def on(T, y, k=1.):      # 体のおもての場所と、外むき
        r, cx = rad(y); return P(cx, y) + V3(r * k * math.sin(T), -.62 * r * k * math.cos(T), 0), nrm(V3(math.sin(T) * .62, -math.cos(T), 0))
    rise = lambda T, h=34: -h * (1 - math.cos(T)) if abs(T) < math.pi / 2 else -h      # えりは、横ほど上がる
    def spots(n, of, g, span=1.62):      # 前のほうが広くあかないように、よこの長さでならべる
        for i in range(-1, n + 1):
            u = ((i + .5 + of) / n - .5) * 2
            if abs(u) <= 1.02: yield i, float(np.clip(.45 * u * span + .55 * math.asin(max(-1, min(1, u))), -1.62, 1.62))
    # ---- ふく ----
    def fuku(no):
        begin(); g = np.random.default_rng(11)
        # 下じき。葉のすきまから、体が見えないように
        U, V = np.meshgrid(np.linspace(-.5, .5, 160), np.linspace(0, 1, 24), indexing='ij'); X = np.zeros((*U.shape, 3))
        for i in range(160):
            for j in range(24): X[i, j] = on(U[i, 0] * math.pi, 306 + rise(U[i, 0] * math.pi) + 128 * V[0, j], 1.0)[0]
        sheet(X, np.broadcast_to(C({'': '#4f8a3a', '2': '#2c5a40', '3': '#4e9468'}[no]), X.shape).copy())
        def row(y, n, L, w, cols, off=0., k=1.02, out=.30, form='oval', span=1.64, **o):
            for i, T in spots(n, off, g):
                p, nn = on(T, y + rise(T), k); c = cols[int(g.integers(len(cols)))]; j = g.uniform(-.13, .13); tan = V3(math.cos(T), .62 * math.sin(T), 0)
                leaf(p, V3(0, 0, -1) + nn * out + tan * (j + .10 * math.sin(T)), nn + V3(0, 0, .25), L * g.uniform(.93, 1.07), w, *c, form=form, twist=g.uniform(-.22, .22), **o)
        if no == '':
            A = [('#6fae3e', '#a9d65c'), ('#5a9c3c', '#8cc650'), ('#86bf48', '#c6e57a')]
            row(388, 11, 1.04, .33, [('#437f38', '#6fae48'), ('#4d8d3a', '#7fbb4c')], 0, 1.02, .34); row(350, 11, .92, .32, A[:2], .5, 1.04, .34); row(314, 11, .80, .29, [A[0], A[2]], 0, 1.05, .36)
            row(300, 17, .38, .15, [A[2], ('#9ccf58', '#d9f09a')], .5, 1.06, .75)
        elif no == '2':
            D = [('#23503c', '#3f7f58'), ('#2b5e41', '#4d9063'), ('#1f4a42', '#3a7a68')]
            for y, n, r, of in ((412, 9, .50, 0), (386, 9, .50, .5), (360, 9, .48, 0), (336, 9, .46, .5), (314, 9, .40, 0)):
                for i, T in spots(n, of, g):
                    p, nn = on(T, y + rise(T), 1.05); c = D[int(g.integers(3))]; tan = V3(math.cos(T), .62 * math.sin(T), 0); lobed(p + nn * (.02 + (420 - y) * .0012), V3(0, 0, -1) + nn * .30 + tan * g.uniform(-.22, .22), nn + V3(0, 0, .3), r * g.uniform(.94, 1.08), *c)
            row(302, 19, .36, .10, [('#4f8f57', '#9ccb8a')], .5, 1.07, .8, form='long', nv=3)      # えりは、こまかい葉
        else:
            M = [('#4fa878', '#8fdcae'), ('#5bb584', '#a5e6bd'), ('#46a06f', '#7fd0a0')]
            for y, n, r, of in ((430, 11, .32, 0), (400, 11, .32, .5), (370, 11, .32, 0), (340, 11, .31, .5), (314, 11, .28, 0)):
                for i, T in spots(n, of, g):
                    p, nn = on(T, y + rise(T), 1.06); clover(p + nn * (.03 + (428 - y) * .001), nn + V3(0, 0, .18), r * g.uniform(.95, 1.08), *M[int(g.integers(3))], a0=g.uniform(-.5, .5), k=4 if (i * 7 + y) % 5 == 0 else 3)
        # えりの、つると花
        Ts = np.linspace(-1.50, 1.50, 90); vine([on(t, 298 + rise(t), 1.09 - .06 * abs(t / 1.5) ** 3)[0] for t in Ts], .030, *{'': ('#8a7a42', '#a9984f'), '2': ('#6b4f35', '#8b6b48'), '3': ('#8fc79a', '#c9ecc6')}[no])
        at = lambda T, y, f=.10, k=1.10: tuple(on(T, y + rise(T), k)[0] + on(T, y)[1] * f)
        if no == '':
            [daisy(at(T, y), r, seed=i) for i, (T, y, r) in enumerate(((-.62, 305, .15), (-.44, 317, .11), (.62, 305, .15), (.80, 315, .11), (-1.12, 306, .11), (1.16, 304, .11)))]
            [dew(at(T, y, .16, 1.14), s) for T, y, s in ((-.95, 372, .055), (.28, 398, .06), (-.22, 352, .045), (.92, 420, .055), (-.55, 446, .06), (1.2, 372, .045))]
        elif no == '2':
            for i, (T, y, s) in enumerate(((-.58, 312, .17), (-.36, 320, .12), (.60, 310, .13))):      # 赤いきのこの、かざり
                p = V3(*at(T, y, .16)); B.lathe([(0, -1.0), (.34, -1.0), (.27, -.2), (0, .0)], gloss('#fff2d8', .7, .12), tuple(p), s); B.lathe([(0, -.22), (.95, -.18), (1.0, .05), (.80, .48), (.42, .78), (0, .88)], gloss('#d8443c', .35, .12), tuple(p), s); [ball(gloss('#fff8ea', .6, .2), tuple(p + s * V3(a, -math.sqrt(max(.02, .92 - a * a - z * z * .6)), z)), s * q) for a, z, q in ((-.35, .30, .15), (.28, .42, .13), (.02, .10, .12), (.62, .12, .11), (-.68, .05, .10))]
            [ball(gloss('#f0b04c', .3, .15), at(T, y, .16), s) for T, y, s in ((.40, 316, .062), (.78, 316, .055), (.50, 328, .055), (-.95, 308, .055), (1.12, 306, .06), (-1.15, 303, .045))]
            [dew(at(T, y, .20, 1.14), s, '#c8f0ea') for T, y, s in ((-.85, 392, .055), (.20, 372, .055), (.88, 430, .05), (-.25, 440, .055))]
        else:
            [shiro(at(T, y, .12), r, i) for i, (T, y, r) in enumerate(((-.64, 306, .19), (.64, 306, .19), (-1.14, 303, .14), (1.16, 303, .14), (-.40, 320, .12), (.42, 320, .12)))]
            [dew(at(T, y, .20, 1.14), s, '#d3f5ee') for T, y, s in ((-.75, 392, .05), (.12, 362, .05), (.85, 402, .055), (-.2, 432, .05))]
        end('fuku' + no)
    # ---- 葉っぱのとんがりぼうし。1まいの大きな葉を、くるっと巻いた形 ----
    HATDY = 60      # 絵の上が切れないように、下へずらして描く分（post でもどす）
    def hat():
        begin(); g = np.random.default_rng(5); c0 = P(320, 132 + HATDY); U, V = np.meshgrid(np.linspace(-1.75, 1.75, 260), np.linspace(0, 1, 90), indexing='ij')
        def surf(U, V):
            r = 1.36 * (1 - V) ** .80 * (1 - .10 * np.sin(V * np.pi)) + .035; cx = .06 * V + .62 * np.clip(V - .52, 0, 1) ** 1.6 * 2.0; cz = 1.80 * V - 1.35 * np.clip(V - .60, 0, 1) ** 2 * 1.4
            return np.stack([c0[0] + cx + r * np.sin(U), c0[1] - .75 * r * np.cos(U), c0[2] + cz - .16 * np.sin(U) ** 2 * (1 - V)], -1)
        X = surf(U, V); K = C('#5fa53c') + (C('#b6dc64') - C('#5fa53c')) * (V ** .8)[..., None]
        q = ((U / 1.75) * 5.5) % 1; ln = np.clip(1 - np.abs(q - .5) * np.clip(1.25 - V, .15, 2) / .055, 0, 1) * .55 * (V < .97); cr = np.clip(1 - np.abs(((V * 9 - np.abs(q - .5) * 1.2) % 1) - .5) / .10, 0, 1) * .22; b = np.maximum(ln, cr)[..., None]
        sheet(X, K * (1 - b) + C('#e6f3a6') * b)
        U2 = np.linspace(0, 1, 90); e = lambda v: surf(np.float64(.50 - 1.0 * v ** 1.1), np.float64(v)) + V3(0, -.03, 0); tube([tuple(e(v)) for v in U2 * .96], .030, gloss('#dcefa0', .5, .12), radii=np.linspace(1.5, .6, 90))      # 巻いた葉の、合わせ目
        # つばの葉。横ほど下がり、目には、かからない
        for ring, (k, L, w, cs, of) in enumerate(((1.0, .66, .30, [('#3f7f36', '#6cab46'), ('#4a8b3a', '#7cb94c')], 0), (.97, .50, .25, [('#6cae40', '#a5d35c'), ('#7dba48', '#bfe274')], .5))):
            n = 15
            for i in range(n):
                T = ((i + .5 + of) / n - .5) * 3.5
                if abs(T) > 1.76: continue
                s = math.sin(T); p = c0 + V3(1.36 * k * s, -.98 * k * math.cos(T) - ring * .06, -.13 * s * s + .02 + ring * .05); d = V3(s * 1.0 + g.uniform(-.1, .1), -.50 * math.cos(T), -.10 - .62 * s * s); c = cs[int(g.integers(2))]
                leaf(p - nrm(d) * .12, d, V3(s * .35, -.8, .75), L * (.55 + .45 * s * s) * g.uniform(.94, 1.06), w, *c, droop=.10, twist=g.uniform(-.15, .15))
        vine([c0 + V3(1.33 * math.sin(t), -1.12 * math.cos(t) - .05, .06 - .14 * math.sin(t) ** 2) for t in np.linspace(-1.6, 1.6, 80)], .034, '#8a7a42', '#a9984f')
        o = c0 + V3(-.72, -1.15, .16); [leaf(o, V3(a, -.1, b), V3(0, -1, .1), l, .13, '#8cc650', '#d3ec90') for a, b, l in ((-1, .55, .46), (-.35, 1, .44), (.9, .75, .42))]
        [daisy(tuple(o + V3(*q)), r, seed=i) for i, (q, r) in enumerate((((0, -.12, 0), .23), ((.32, -.10, -.03), .155), ((-.27, -.10, -.10), .135)))]
        curl(o + V3(.42, -.1, .16), 1, .11); [dew(tuple(surf(np.float64(u), np.float64(v)) + V3(0, -.05, 0)), s) for u, v, s in ((.65, .22, .06), (.15, .40, .05), (.85, .42, .045))]; tip = surf(np.float64(0), np.float64(.985)); dew((tip[0] + .04, tip[1] - .02, tip[2] - .10), .085)
        end('hat')
    # ---- シダのつばさ ----
    def wing():
        begin(); g = np.random.default_rng(3)
        FR = [(64, 3.75, .22, 0), (41, 3.85, .10, 1), (18, 3.60, -.06, 2), (-5, 3.25, -.22, 1)]      # 向き（度）, 長さ, そり, 色
        CO = [('#1f5a48', '#3f8f6c'), ('#286a4e', '#55a577'), ('#33785a', '#6fba88')]      # かさやふくと見分けがつくように、青みの緑
        for q in (-1, 1):
            for j, (a, L, bend, ci) in enumerate(FR):
                y0 = .10 + (abs(j - 2)) * .10; base = V3(.25, y0, -.85); th = math.radians(a); c0, c1 = CO[ci]
                def R(t): u = th - bend * t * 1.1 - .55 * max(0, t - .72) ** 1.3 * 3; return u
                pts = [base]; N = 70
                for i in range(N): u = R(i / N); pts.append(pts[-1] + V3(math.cos(u), 0, math.sin(u)) * L / N)
                pts = np.array(pts); M = lambda p: V3(q * p[0], p[1], p[2]); tube([tuple(M(p) + V3(0, -.05, 0)) for p in pts], .034, gloss('#a8d59a', .5, .1), radii=np.linspace(1.5, .35, len(pts)))
                n = 21
                for i in range(n):
                    t = .24 + .74 * i / (n - 1); k = t * N; p = pts[int(k)]; u = R(t); l = .66 * (math.sin(math.pi * min(1, (t - .10) / .92) ** .72) ** .85) + .05
                    for sd in (-1, 1): v = u + sd * (1.08 - .30 * t); leaf(M(p) + V3(0, .01 * sd, 0), V3(q * math.cos(v), -.06, math.sin(v)), V3(q * sd * .12, -1, .15), l, .115 * (.6 + .5 * l), c0, c1, form='long', nv=0, cup=.25, droop=.10, vein='#86c79a')
                p = M(pts[-1]); curl_m = gloss('#b9d873', .5, .1); T = np.linspace(0, 1, 30); e = R(1.); tube([tuple(p + V3(q * (.10 * (1 - t) * math.cos(e - t * 7) - .10 * math.cos(e)), -.03, .10 * (1 - t) * math.sin(e - t * 7) - .10 * math.sin(e))) for t in T], .022, curl_m)
                for t, s in ((.55, .07), (.82, .055)): p = M(pts[int(t * N)]); dew((p[0], p[1] - .14, p[2]), s)
        end('wing')
    # ---- 朝つゆの首かざり ----
    def neck():
        begin(); cu = lambda t, d=0.: on(t, 300 + 34 * math.cos(t) + rise(t, 24) + d, 1.12)[0]
        Ts = np.linspace(-1.42, 1.42, 90); vine([cu(t) for t in Ts], .026, '#a08a4a', '#cdb469')
        for i, t in enumerate(np.linspace(-1.3, 1.3, 13)):
            if abs(t) < .2: continue
            p = cu(t); s = 1 if t > 0 else -1; leaf(p + V3(0, -.04, 0), V3(s * .55, -.1, -.8 if i % 2 else .7), V3(math.sin(t) * .3, -1, .15), .30, .095, '#7dba48', '#cdea88', nv=3)
        for t in (-1.02, -.60, .60, 1.02): p = cu(t); tube([tuple(p), (p[0], p[1] - .05, p[2] - .13)], .010, gloss('#cdb469', .4, .1)); dew((p[0], p[1] - .08, p[2] - .22), .10)
        p = cu(0.); c = (p[0], p[1] - .15, p[2] - .37); tube([tuple(p), (p[0], c[1], c[2] + .24)], .014, gloss('#cdb469', .4, .1))      # まん中の、ふたばの入った大きなつゆ
        [leaf(V3(c[0], c[1] - .26, c[2] - .10), V3(s * .8, 0, .62), V3(0, -1, .2), .20, .075, '#5f9f3a', '#a9d65c', nv=2) for s in (-1, 1)]; tube([(c[0], c[1] - .27, c[2] - .18), (c[0], c[1] - .27, c[2] - .09)], .014, gloss('#7dba48', .4, .1))
        ball(gloss('#c4f0e4', .06, .35, .55), c, .245); ball(gloss('#ffffff', .1, 1.2), (c[0] - .09, c[1] - .30, c[2] + .10), (.045, .02, .065), (0, .5, 0)); tube([(c[0] + .245 * math.cos(a), c[1], c[2] + .245 * math.sin(a)) for a in np.linspace(0, TAU, 50)], .020, gloss('#d9c07a', .3, .15), True)
        for s in (-1, 1): leaf(V3(c[0], c[1] - .05, c[2] + .27), V3(s, 0, .30), V3(0, -1, .2), .26, .09, '#8cc650', '#d3ec90', nv=3)
        end('neck')
    def cuff():      # 手の先を上にして描く
        begin(); g = np.random.default_rng(8); r = lambda t, z, k=1.: V3(1.45 * k * math.sin(t), -.75 * k * math.cos(t), z - .18 * math.cos(t)); Ts = np.linspace(-1.62, 1.62, 80)
        [vine([r(t, z + .10 * math.sin(3 * t + o)) for t in Ts], .060, '#7d9a4a', '#a9c46a', 12) for z, o in ((.14, 0), (-.16, 2))]
        for i, t in enumerate(np.linspace(-1.45, 1.45, 9)):
            a = g.uniform(-.5, .5) + (0 if i % 2 else math.pi); lobed(r(t, -.02, 1.05) + V3(0, -.08 - .05 * (i % 2), -.20 if i % 2 == 0 else .12), V3(math.sin(a), 0, math.cos(a)), V3(math.sin(t) * .6, -1, .1), g.uniform(.46, .56), *[('#3f8548', '#7cbf62'), ('#5a9c3c', '#a0d060'), ('#2f7048', '#5fa86a')][i % 3])
        daisy(tuple(r(.05, .0, 1.2) + V3(0, -.25, .02)), .30, seed=3); dew(tuple(r(-.75, -.30, 1.2) + V3(0, -.2, 0)), .11); dew(tuple(r(.85, .22, 1.2) + V3(0, -.2, 0)), .09); end('cuff')
    # ---- ふきの葉のかさ。手の場所は (505, 552) ----
    def kasa():
        begin(); c = P(566, 214, 1.0); tl = -.30; ex, ez = V3(math.cos(tl), 0, math.sin(tl)), V3(-math.sin(tl), 0, math.cos(tl)); T, R = np.meshgrid(np.linspace(-np.pi, np.pi, 361), np.linspace(0, 1, 60), indexing='ij')
        # 少し下から見た、丸い葉。つけ根のところに、切れこみ
        no = .60 * np.exp(-((np.abs(T) - np.pi) / .20) ** 2); o = (1 - no) * (1 + .030 * np.cos(T * 15)); x = 1.22 * o * R * np.sin(T); z = .96 * o * R * np.cos(T) + .10 * R ** 2; y = -.55 * R ** 1.8 * np.cos(T) * .4 - .10 * R * np.cos(T * 15) * R ** 3 * .5
        X = c + x[..., None] * ex + z[..., None] * ez + y[..., None] * V3(0, 1, 0); K = C('#8fca58') + (C('#4f9a42') - C('#8fca58')) * (R ** 1.2)[..., None]; g = np.zeros_like(R)
        for i in range(11):
            a = (i - 5) * .52; d = np.abs(np.angle(np.exp(1j * (T - a)))); g = np.maximum(g, np.clip(1.5 - np.sin(np.clip(d, 0, 1.5)) * R * 128 / (2.6 * (1.25 - R)), 0, 1) * (d < 1.2) * (R < .93))
            for e in (-1, 1): d2 = np.abs(np.angle(np.exp(1j * (T - a - e * .17 * np.clip((R - .55) / .4, 0, 1))))); g = np.maximum(g, .7 * np.clip(1.3 - np.sin(np.clip(d2, 0, 1.5)) * R * 128 / 1.3, 0, 1) * (d2 < 1) * (R > .55) * (R < .95))
        K = K * (1 - .22 * np.clip((R - .92) / .08, 0, 1))[..., None]; g = (g * .85)[..., None]; sheet(X, K * (1 - g) + C('#e2f2ac') * g)
        q = [P(505, 578, 1.2), P(508, 520, 1.2), P(520, 440, 1.2), P(541, 350, 1.2), P(560, 270, 1.15), c + V3(0, -.06, 0)]; t = np.linspace(0, 5, 60); q = np.array(q); pts = np.stack([np.interp(t, range(6), q[:, i]) for i in range(3)], 1); k = np.ones(9) / 9; pts[4:-4] = np.stack([np.convolve(pts[:, i], k, 'valid') for i in range(3)], 1); tube([tuple(p) for p in pts], .062, gloss('#a5cc68', .5, .1), radii=np.linspace(1.15, .8, 60))
        for a, r, s in ((-.9, .62, .10), (.5, .70, .075), (1.5, .55, .06), (-.2, .45, .055), (-1.9, .72, .065)): dew(tuple(c + ex * 1.28 * r * math.sin(a) + ez * .98 * r * math.cos(a) + V3(0, -.42, 0)), s)
        end('kasa')
    def hoho():      # ふたばのシール
        begin(); [leaf(V3(0, 0, -.10), V3(s * .92, 0, .62), V3(0, -1, .1), 1.25, .42, '#5f9f3a', '#a9d65c', nv=3, droop=.02) for s in (-1, 1)]; tube([(0, -.05, -.9), (.02, -.05, -.5), (0, -.05, -.06)], .085, gloss('#7dba48', .5, .1)); dew((.62, -.35, .42), .15); end('hoho')
    # エフェクト「森のそよ風」の、小さな葉と花。このあと python3 fx.py post fx-kaze
    def tiny(k):
        begin()
        if k == 2: daisy((0, 0, 0), 2.1, seed=2)
        else: leaf(V3(-.2, 0, -2.0), V3(.1, 0, 1), V3(.15, -1, .1), 4.2, 1.25, *(('#5fa53c', '#b6dc64') if k == 0 else ('#2f7a55', '#7cc796')), nv=5, droop=.03); tube([(-.42, 0, -2.7), (-.2, -.03, -1.9)], .10, gloss('#a5cc68', .5, .1))
        B.render('fx-' + ('waka', 'waka2', 'wahana')[k], W * PX / 2, W * PX / 2)
    D = {'fuku': lambda: fuku(''), 'fuku2': lambda: fuku('2'), 'fuku3': lambda: fuku('3'), 'hat': hat, 'wing': wing, 'neck': neck, 'cuff': cuff, 'kasa': kasa, 'hoho': hoho, **{f'tiny{k}': lambda k=k: tiny(k) for k in range(3)}}
    for n in D:
        if 'all' in names or n in names: D[n]()

# ---- 仕上げ ----
# 書き出す名前: (元の絵, 1pxを何pxで書くか, ぶどうくんのつける場所 [よこ, たて, 倍率]（js/chara.js の SPOT と同じ）, 上へもどす分)
FIN = {'mr-fuku': ('fuku', 1.25, (.5, .5, 1), 0), 'mr-fuku2': ('fuku2', 1.25, (.5, .5, 1), 0), 'mr-fuku3': ('fuku3', 1.25, (.5, .5, 1), 0), 'mr-hat': ('hat', 1.25, (.5, .19, 1), 60), 'mr-wing': ('wing', 1., (.5, .50, 1.32), 0),
       'mr-neck': ('neck', 1.25, (.503, .435, 1.92), 0), 'mr-kasa': ('kasa', 1.25, (.80, .62, 1.6), 0), 'mr-cuff': ('cuff', .8, None, 0), 'mr-hoho': ('hoho', 1.0, None, 0)}
def line(i, a=.80, w=5):
    from PIL import ImageFilter
    A = i.getchannel('A'); s = A.point(lambda v: min(255, max(0, v - 10) * 9)); e = np.asarray(s.filter(ImageFilter.MaxFilter(w)).filter(ImageFilter.GaussianBlur(.8)), 'f4') / 255 * a
    f = np.asarray(i, 'f4') / 255; al = f[..., 3]; o = al + e * (1 - al); c = (f[..., :3] * al[..., None] + np.array([.22, .33, .20]) * (e * (1 - al))[..., None]) / np.maximum(o, 1e-4)[..., None]; return Image.fromarray((np.clip(np.dstack([c, o]), 0, 1) * 255).astype('u1'))
def post(names):
    for n, (src, k, at, dy) in FIN.items():
        if names and n not in names: continue
        i = Image.open(f'{SRC}/mr-{src}.png').convert('RGBA'); b = i.getchannel('A').point(lambda v: 255 * (v > 12)).getbbox(); u = i.width / W; m = round(5 * u / 100); b = (max(0, b[0] - m), max(0, b[1] - m), min(i.width, b[2] + m), min(i.height, b[3] + m)); q = k * 100 / u
        o = line(Image.fromarray(np.asarray(i.crop(b).convert('RGBa').resize((round((b[2] - b[0]) * q), round((b[3] - b[1]) * q)), Image.LANCZOS)), 'RGBa').convert('RGBA')); o.save(f'{DST}/{n}.webp', quality=84, method=6)
        w = (b[2] - b[0]) * 100 / u / 640; cx, cy = ((b[0] + b[2]) / 2 * 100 / u - 64) / 640, ((b[1] + b[3]) / 2 * 100 / u - 64 - dy) / 640
        print(n, o.size, os.path.getsize(f'{DST}/{n}.webp') // 1024, f"'{n}':[{(cx - at[0]) / at[2]:.4f},{(cy - at[1]) / at[2]:.4f},{w / at[2]:.4f},0]" if at else '')
if __name__ == '__main__':
    if sys.argv[1:2] == ['post']: post(sys.argv[2:])
    else: N = sys.argv[1:]; sys.argv = sys.argv[:1]; draw(N)
