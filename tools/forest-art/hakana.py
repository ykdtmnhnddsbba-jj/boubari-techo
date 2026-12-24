# 「月のしずく」の衣装（はかない、すける布とガラスの小物）。
#   ART_S=48 python3 hakana.py all    … 描く（ART_OUT へ）。名前をならべると、それだけ
#   python3 hakana.py post            … うすむらさきの細いふちどりをつけて、img/wear/ へ書き出し、js/chara.js の PLACE に書く数字を出す
# ぽちゃまるの絵（640×640）と同じ場所に、同じ大きさで描く。P(よこpx, たてpx, 手前へ) が、絵の上の場所。
# ドレスとベールは、体の前（-f）と、うしろ（-b）の2枚。何もつかない名前は、お店の絵（2枚を重ねた物）
import math, os, sys
import numpy as np
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.environ.get('ART_OUT', '/tmp/forest-out'); DST = os.path.join(HERE, '../../img/wear')
W = 7.68; PX = 200      # 描く広さ（1 = 絵の100px。左右と上下に64pxずつ広い）と、1あたりの点の数
TAU = math.tau
WHITE, AQUA, LILAC, SAKURA = (.90, .92, .98), (.50, .76, .92), (.66, .62, .91), (.95, .66, .79)
# 色ちがいのドレス: 番号: (上の布, 下の布, リボン)
DRESS = {'2': ((.95, .68, .80), (.98, .80, .74), (.88, .48, .64)), '3': ((.80, .83, .90), (.88, .90, .95), (.60, .64, .78))}

def draw(names):
    import bpy
    import lib as B
    from lib import mesh, obj, tube, ball
    P = lambda x, y, f=0.: ((x - 320) / 100, -f, (320 - y) / 100)
    def begin(sky=.62):
        B.reset(4, '#e9ecff', sky); B.sc.render.engine = 'CYCLES'; B.sc.cycles.transparent_max_bounces = 24
        B.sun((.45, .8, -.75), 1.35, '#fff6ea', 12); B.sun((-.7, .5, -.2), .45, '#cfd6ff', 20); B.camera((0, -20, 0), (0, 0, 0), ortho=W)
    def end(n): B.render('hk-' + n, W * PX, W * PX)
    def sheer(lo=1., glow=.12, edge=.75):
        """すける布・うすい羽。頂点の色 c の RGB=色、A=布のこさ。面がななめになる所（ひだ）は、布が重なって見えるので、こくなる"""
        m = bpy.data.materials.new('sheer'); m.use_nodes = True; t = m.node_tree; N = t.nodes; L = t.links; N.clear()
        a = N.new('ShaderNodeVertexColor'); a.layer_name = 'c'; o = N.new('ShaderNodeOutputMaterial'); f = N.new('ShaderNodeLayerWeight'); f.inputs[0].default_value = .5
        M = lambda op, x, y: (lambda q: ([L.new(v, q.inputs[i]) if hasattr(v, 'links') else setattr(q.inputs[i], 'default_value', v) for i, v in enumerate((x, y))], setattr(q, 'operation', op), q.outputs[0])[-1])(N.new('ShaderNodeMath'))
        fac = M('MINIMUM', M('ADD', M('MULTIPLY', a.outputs['Alpha'], lo), M('MULTIPLY', M('POWER', f.outputs['Facing'], 2.2), M('MULTIPLY', a.outputs['Alpha'], edge * 2))), .97)
        d = N.new('ShaderNodeBsdfDiffuse'); tr = N.new('ShaderNodeBsdfTranslucent'); e = N.new('ShaderNodeEmission'); e.inputs[1].default_value = glow
        for s in (d, tr, e): L.new(a.outputs['Color'], s.inputs[0])
        x = N.new('ShaderNodeMixShader'); x.inputs[0].default_value = .45; L.new(d.outputs[0], x.inputs[1]); L.new(tr.outputs[0], x.inputs[2]); s = N.new('ShaderNodeAddShader'); L.new(x.outputs[0], s.inputs[0]); L.new(e.outputs[0], s.inputs[1])
        q = N.new('ShaderNodeMixShader'); L.new(fac, q.inputs[0]); L.new(N.new('ShaderNodeBsdfTransparent').outputs[0], q.inputs[1]); L.new(s.outputs[0], q.inputs[2]); L.new(q.outputs[0], o.inputs[0]); return m
    def cloth(f, col, nu, nv, m, u=(0, 1), v=(0, 1)):
        """f(u, v) → x, y, z と col(u, v) → r, g, b, a（どれも numpy の配列）で、布を1まい作る"""
        U, V = np.meshgrid(np.linspace(*u, nu), np.linspace(*v, nv), indexing='ij'); X = np.stack([np.broadcast_to(np.asarray(a, float), U.shape) for a in f(U, V)], -1).reshape(-1, 3); C = np.stack([np.broadcast_to(np.asarray(a, float), U.shape) for a in col(U, V)], -1).reshape(-1, 4)
        i = (np.arange(nu - 1)[:, None] * nv + np.arange(nv - 1)).ravel(); d = mesh(X, np.stack([i, i + nv, i + nv + 1, i + 1], 1), m, True); q = d.color_attributes.new('c', 'FLOAT_COLOR', 'POINT'); q.data.foreach_set('color', C.astype('f4').ravel()); return obj(d)
    mix = lambda a, b, t: tuple(a[i] + (b[i] - a[i]) * t for i in range(3))
    def gloss(c, rough=.12, emit=.25, metal=0, alpha=1.):
        m = bpy.data.materials.new('g'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
        b.inputs['Emission Color'].default_value = (*c, 1); b.inputs['Emission Strength'].default_value = emit; b.inputs['Alpha'].default_value = alpha; b.inputs['Coat Weight'].default_value = .6; return m
    def drop(p, s=.1, c=(.55, .80, .96), k=1.):
        """しずく。とがった方が上。ふちがこく、まん中がすけるガラス"""
        n = 28; t = np.linspace(0, math.pi, 22); cl = lambda U, V: (lambda r, z: (p[0] + r * np.cos(U), p[1] + r * np.sin(U), p[2] + z))(s * np.sin(V) * np.sin(V / 2) ** 1.3 * .92, s * 1.45 * np.cos(V))
        cloth(cl, lambda U, V: (*mix(c, WHITE, np.clip(np.cos(V) * .5 + .2, 0, .7)), .62 * k), n * 2, 22, sheer(1, .35, .9), (0, TAU), (1e-3, math.pi - 1e-3))
        ball(gloss((1, 1, 1), .1, 1.), (p[0] - s * .3, p[1] - s * .95, p[2] - s * .35), (s * .17, s * .05, s * .27), (0, .3, 0))
    def floret(p, r=.12, c=WHITE, n=5, seed=0, tilt=0):
        g = np.random.default_rng(seed); m = gloss(c, .7, .10); a0 = g.uniform(0, TAU)
        for i in range(n): a = a0 + i * TAU / n; ball(m, (p[0] + r * .6 * math.cos(a), p[1] + g.uniform(-.02, .02), p[2] + r * .6 * math.sin(a)), (r * .52, r * .2, r * .40), (0, -a, 0))
        ball(gloss((.99, .93, .70), .5, .3), (p[0], p[1] - r * .2, p[2]), r * .2)
    silver = lambda: gloss((.60, .64, .82), .25, .16, .5)
    SN = np.sin
    # ---- ドレス。CX=体のまん中 ----
    CX = -.03
    def skirt(top, hem, r0, r1, col, a, folds, amp, seed, m, u, pts=9, dip=.16, stars=0, nv=90):
        """すそへ広がる、ひだのスカート。top, hem=たてpx。u=前（-.5〜.5 が手前半分）"""
        g = np.random.default_rng(seed); ph = g.uniform(0, TAU, 4); zt, zh = (320 - top) / 100, (320 - hem) / 100
        def f(U, V):
            T = U * math.pi; w = V ** 1.15; r = r0 + (r1 - r0) * (.45 * V + .55 * np.sin(V * math.pi / 2)) ** .9; k = amp * w * (SN(folds * T + ph[0]) + .45 * SN(folds * 1.73 * T + ph[1]) + .25 * SN(folds * 2.9 * T + ph[2] + V * 2))
            r = r + k; z = zt + (zh - zt) * V - dip * V ** 3 * np.abs(np.cos(pts * T / 2 + ph[3])) ** 1.6 - .10 * np.cos(T) * w - .07 * w * SN(folds * T + ph[0])
            return CX + r * SN(T), -.62 * r * np.cos(T), z
        def c(U, V):
            x = a * (.55 + .45 * V) + .30 * np.clip((V - .965) / .012, 0, 1)      # すそは、巻きぬいで、こい線
            if stars:      # すそのししゅう。小さな点が、下ほど多い
                su, sv = U * stars, V * 16; iu, iv = np.floor(su), np.floor(sv); h = np.modf(np.abs(SN(iu * 12.98 + iv * 78.2 + seed) * 43758.5))[0]; r = np.hypot((su - iu - .5) * 1.0, (sv - iv - .5) * 1.0); x = x + .55 * (h < np.clip(V * 1.0 - .28, 0, .6)) * np.clip((.24 - r) / .06, 0, 1)
            T = U * math.pi; fo = np.clip(-SN(folds * T + ph[0]) * .5 - .2 * SN(folds * 1.73 * T + ph[1]), 0, 1) * V; x = x + .26 * fo
            return (*mix(mix(col[0], col[1], np.clip(V * 1.15 - .1, 0, 1)), mix(col[1], (.40, .38, .66), .4), fo * .45), np.clip(x, 0, 1))
        cloth(f, c, 900, nv, m, u); return f
    def frill(z0, h, r0, r1, col, a, folds, amp, m, u=(-.56, .56), ry=.62, sweet=.0, seed=1):
        ph = np.random.default_rng(seed).uniform(0, TAU, 3)
        def f(U, V):
            T = U * math.pi; r = r0 + (r1 - r0) * V + amp * V * (SN(folds * T + ph[0]) + .4 * SN(folds * 2.1 * T + ph[1])); return CX + r * SN(T), -ry * r * np.cos(T) - .05, (320 - z0) / 100 - h * V - sweet * np.cos(T) ** 2 - .035 * V * SN(folds * T + ph[0] + 1)
        cloth(f, lambda U, V: (*mix(col[0], col[1], V), a + .4 * np.clip((V - .93) / .02, 0, 1)), 700, 30, m, u); return f
    def dress(back, no='', LILAC=LILAC, AQUA=AQUA, RIB=(.55, .52, .88)):      # no, 色: 色ちがい
        begin(); m = sheer(1, .16); u = (.5, 1.5) if back else (-.5, .5)
        inner = skirt(498, 592, .86, 1.72, (LILAC, AQUA), .40, 11, .15, 2, m, u, 7, .10)
        skirt(496, 566, .87, 1.62, (WHITE, LILAC), .36, 13, .15, 5, m, u, 9, .16, 46)
        if back: end(f'dress{no}-b'); return
        skirt(494, 534, .88, 1.40, (WHITE, mix(WHITE, LILAC, .3)), .46, 12, .13, 9, m, u, 8, .18)
        # 身ごろ
        bod = lambda U, V: (lambda T: (CX + (.86 + .03 * V - .05 * np.sin(V * math.pi)) * SN(T), -.60 * np.cos(T), (320 - 463) / 100 - .10 * np.cos(T) ** 2 - .27 * V + .02 * V * np.cos(T)))(U * math.pi)
        cloth(bod, lambda U, V: (*mix(WHITE, mix(WHITE, LILAC, .4), V), .62 + .16 * (np.abs(SN(U * 26)) < .22)), 500, 24, m, (-.5, .5))
        # むねのフリル2だん、こしのリボン
        frill(462, .20, .88, 1.10, (WHITE, mix(WHITE, LILAC, .5)), .52, 17, .035, m, (-.56, .56), sweet=.10); frill(460, .11, .87, 1.00, (WHITE, WHITE), .62, 21, .03, m, (-.56, .56), sweet=.10, seed=4)
        s = silver(); T = np.linspace(-.5, .5, 60) * math.pi; tube([(CX + .89 * math.sin(t), -.66 * math.cos(t) - .03, (320 - 496) / 100 - .09 * math.cos(t)) for t in T], .028, gloss(RIB, .4, .15))
        T = np.linspace(-.53, .53, 34) * math.pi; [ball(gloss((.95, .97, 1), .15, .35), (CX + .90 * math.sin(t), -.62 * math.cos(t) - .12, (320 - 461) / 100 - .10 * math.cos(t) ** 2), .024) for t in T]
        # こしのまん中の、小さなリボンと花
        bx = lambda sgn: (lambda U, V: (CX + sgn * (.05 + .34 * U), -.86 - .05 * SN(U * 3), -1.86 + (V - .5) * (.05 + .27 * np.sin(np.clip(U * .93 + .03, 0, 1) * math.pi) ** .75) + .06 * U))
        [cloth(bx(q), lambda U, V: (*mix(LILAC, WHITE, U * .7), .70 + .28 * ((np.abs(V - .5) > .44) | (U > .96))), 40, 40, m) for q in (-1, 1)]
        tail = lambda sgn, l: (lambda U, V: (CX + sgn * (.03 + .10 * V + .05 * SN(V * 5)) + (U - .5) * (.07 + .07 * V), -1.0 - .25 * V, -1.90 - l * V + .05 * np.abs(U - .5) * V))
        [cloth(tail(q, l), lambda U, V: (*mix(LILAC, AQUA, V), .5 + .35 * (np.abs(U - .5) > .44)), 24, 50, m) for q, l in ((-1, .56), (1, .68))]
        floret((CX, -1.0, -1.86), .10, WHITE, 5, 3)
        # すそのしずく
        [drop((float(x), float(y) - .1, float(z) - .10), .062) for u_ in np.linspace(-.44, .44, 8) for x, y, z in [inner(np.float64(u_), np.float64(1.))]]
        end(f'dress{no}-f')
    # ---- かすみ草のベール ----
    def veil(back):
        begin(); m = sheer(1, .16); g = np.random.default_rng(6); ph = g.uniform(0, TAU, 5)
        if back:      # 頭のうしろから、足もとまで。左右に広がる
            def f(U, V):
                x = (U - .5) * 2; w = 2.42 - .22 * np.sin(np.clip((V - .15) / .85, 0, 1) * math.pi) ** 2 + .62 * V ** 3; k = .05 + .09 * V
                return .02 + x * w * (1 - .10 * (1 - V) ** 3), 1.2 + k * 2.2 * SN(x * 17 + ph[0]) + k * SN(x * 31 + ph[1]), 2.74 - 5.15 * V - .95 * (1 - V) ** 1.4 * np.abs(x) ** 2.7 * 1.6 + .30 * V * np.abs(x) ** 2 - .20 * V ** 4 * np.abs(np.cos(x * 4.5 * math.pi / 2)) ** 1.5 + .55 * V ** 4 * np.abs(x) ** 3
            def c(U, V):
                e = np.minimum(np.minimum(U, 1 - U) * 5.2, 1 - V); su, sv = U * 26, V * 26; iu, iv = np.floor(su), np.floor(sv); h = np.modf(np.abs(SN(iu * 12.98 + iv * 78.2) * 43758.5))[0]; r = np.hypot(su - iu - .5, sv - iv - .5)
                return (*mix(WHITE, mix(AQUA, LILAC, .5), np.clip(V * 1.2 - .35, 0, .7)), np.clip(.34 + .16 * np.clip(SN(U * 34 + ph[0]) , 0, 1) + .42 * (e < .022) + .5 * (h < .16) * np.clip((.17 - r) / .05, 0, 1), 0, 1))
            cloth(f, c, 900, 300, m); end('veil-b'); return
        for q in (-1, 1):      # 顔の横に、ふわっとかかる所
            def f(U, V, q=q):
                T = V * 1.62; R = 1 + .03 * SN(U * 22 + ph[3]) * V; inn = .30 + .44 * V ** 1.0; w = inn + (1.10 - inn) * U; ang = math.pi / 2 - T
                return .02 + q * ((2.33 - .20 * V ** 2) * SN(T) ** .9 * R * (.45 + .55 * w) + .06 * V * U), -1.2 - .10 * V * SN(U * 26 + ph[4]) - .05 * V * SN(U * 47), .74 + 1.88 * np.cos(T) * (.96 + .05 * U) - .85 * np.clip(V - .8, 0, 1) - .9 * V ** 5 * (1 - .4 * U)
            cloth(f, lambda U, V: (*mix(WHITE, mix(AQUA, LILAC, .5), np.clip(V * 1.1 - .3, 0, .8)), np.clip((.36 * np.clip(V * 5, 0, 1) + .22 * np.clip(SN(U * 24 + V * 3), 0, 1) + .35 * (U < .022)) * np.clip((.92 - V) / .6, 0, 1), 0, 1)), 320, 160, m, (0, 1), (.13, 1))
        arc = lambda a, k=1.: (.02 + 1.80 * k * math.cos(a), -1.5, 1.18 * k * math.sin(a) + 1.06)
        vine = gloss((.66, .78, .76), .6, .15); tube([arc(a, 1 + .012 * math.sin(a * 23)) for a in np.linspace(.20, math.pi - .20, 90)], .026, vine); tube([arc(a, 1 + .02 * math.cos(a * 17)) for a in np.linspace(.20, math.pi - .20, 90)], .018, silver())
        lf = sheer(1, .2)
        for a in np.linspace(.24, math.pi - .24, 26):      # うすい銀の葉
            d = a + g.uniform(-.6, .6) + (math.pi if g.random() < .35 else 0); p = arc(a); l = g.uniform(.20, .30); dx, dz = math.cos(d), math.sin(d)
            cloth(lambda U, V: (p[0] + dx * l * V - dz * (U - .5) * .17 * np.sin(V * math.pi) ** .8, -1.5 - .05 * SN(U * math.pi), p[2] + dz * l * V + dx * (U - .5) * .17 * np.sin(V * math.pi) ** .8), lambda U, V: (*mix((.66, .82, .82), WHITE, V * .6), .72 + .25 * (np.abs(U - .5) < .05)), 16, 24, lf)
        for i in range(84):      # かすみ草。小さな白い花を、たくさん
            a = g.uniform(.22, math.pi - .22); k = 1 + g.normal(0, .075); p = arc(a, k); floret((p[0], -1.62 - g.uniform(0, .1), p[2]), g.uniform(.06, .105), [WHITE, (.80, .84, .98), WHITE, (.74, .68, .95)][i % 4], 5, i)
        for i, a in enumerate(np.linspace(.42, math.pi - .42, 7)):      # 少し大きい花
            p = arc(a, 1.01); floret((p[0], -1.8, p[2]), [.14, .17, .16, .21][min(i, 6 - i)], [(.70, .66, .94), (.62, .80, .95), (.92, .76, .87), (.70, .66, .94)][min(i, 6 - i)], 6, i + 90); floret((p[0], -1.87, p[2]), [.085, .10, .095, .125][min(i, 6 - i)], WHITE, 6, i + 40)
        for a, l in ((.30, .34), (.62, .24), (math.pi - .62, .24), (math.pi - .30, .34)): p = arc(a); tube([(p[0], -1.75, p[2]), (p[0], -1.75, p[2] - l)], .009, silver()); drop((p[0], -1.75, p[2] - l - .09), .062)
        end('veil-f')
    # ---- うすばねの羽 ----
    def wings():
        begin(); m = sheer(1, .2, .25); v = gloss((.62, .66, .90), .4, .25); from room import soft
        UP = [(.35, -1.50), (1.1, -.55), (2.2, .35), (3.05, .72), (3.42, .45), (3.30, -.25), (2.75, -.95), (1.7, -1.42)]; LO = [(.35, -1.60), (1.5, -1.40), (2.45, -1.42), (2.78, -1.85), (2.42, -2.28), (2.05, -2.42), (1.98, -2.75), (1.80, -2.92), (1.62, -2.66), (1.25, -2.30), (.7, -1.95)]
        for q in (-1, 1):
            for O, y, c0, c1, base, nv in ((UP, .1, WHITE, AQUA, (.35, -1.50), 7), (LO, .2, WHITE, LILAC, (.35, -1.62), 6)):
                o = np.array(soft(O, 14)); n = len(o); b = np.array(base)
                def f(U, V): i = np.clip((U * n).astype(int), 0, n) % n; e = o[i]; return q * (b[0] + (e[..., 0] - b[0]) * V), y + .02 * SN(U * 40), b[1] + (e[..., 1] - b[1]) * V
                def c(U, V):
                    ir = np.clip(V * 1.15 - .15, 0, 1); k = mix(c0, c1, ir); pk = .55 * np.clip(SN(U * 9 + V * 5), 0, 1) * ir; k = mix(k, SAKURA, pk); su, sv = U * 60, V * 14; iu, iv = np.floor(su), np.floor(sv); h = np.modf(np.abs(SN(iu * 12.98 + iv * 78.2) * 43758.5))[0]; r = np.hypot((su - iu - .5), sv - iv - .5)
                    return (*k, np.clip(.36 + .20 * V ** 4 + .5 * (h < .3) * (V > .72) * np.clip((.3 - r) / .08, 0, 1), 0, 1))
                cloth(f, c, n + 1, 80, m); tube([(q * x, y - .02, z) for x, z in o], .020, v, True)
                idx = np.linspace(.12, .88, nv) * n
                for j, i in enumerate(idx):      # 羽のすじ。先で2つに分かれる
                    e = o[int(i)]; pt = lambda t, w=0.: b + (e - b) * t + np.array([-(e - b)[1], (e - b)[0]]) * (.05 * math.sin(t * math.pi) + w)
                    tube([(q * pt(t)[0], y - .03, pt(t)[1]) for t in np.linspace(0, .62, 16)], .013, v, radii=np.linspace(1.4, .8, 16))
                    for di in (-1, 1):
                        e2 = o[int(np.clip(i + di * n * .038, 0, n - 1))]; a0 = pt(.62); tube([(q * (a0 + (e2 - a0) * t)[0], y - .03, (a0 + (e2 - a0) * t)[1]) for t in np.linspace(0, 1, 8)], .010, v)
            [drop((q * x, 0, z), s) for x, z, s in ((1.80, -3.02, .07), (2.42, -2.40, .05))]
        end('wings')
    def necklace():
        begin(); s = silver(); c = lambda t, d=0.: (CX + .84 * math.sin(t), -.7 * math.cos(t) - .2, (320 - 468) / 100 - (.24 + d) * math.cos(t) ** 1.0)
        T = np.linspace(-1.5, 1.5, 47); [ball(s, c(t), .017) for t in T]; tube([c(t) for t in T], .008, s)
        [ball(gloss((.93, .95, 1), .12, .35), c(t), .034) for t in np.linspace(-1.25, 1.25, 11) if abs(t) > .2]
        for t, l in ((-.95, .05), (-.55, .10), (.55, .10), (.95, .05)): p = c(t); tube([p, (p[0], p[1], p[2] - l)], .008, s); drop((p[0], p[1] - .03, p[2] - l - .07), .055)
        p = c(0); mo = [(.155 * math.cos(a), .155 * math.sin(a)) for a in np.linspace(.85, 5.43, 40)] + [(.060 + .118 * math.cos(a), .118 * math.sin(a)) for a in np.linspace(5.15, 1.13, 30)]; import more as M
        M.plate([(p[0] + x * math.cos(.5) - z * math.sin(.5), p[2] - .17 + x * math.sin(.5) + z * math.cos(.5)) for x, z in mo], p[1] - .08, p[1] - .02, gloss((.93, .86, .56), .35, .2), .02); drop((p[0] + .045, p[1] - .06, p[2] - .19), .055); end('neck')
    def cuff():      # 手の先を上にして描く
        begin(); m = sheer(1, .18)
        for z0, h, r1, a, sd in ((.10, .62, 1.55, .42, 2), (.16, .36, 1.32, .55, 3)):
            ph = np.random.default_rng(sd).uniform(0, TAU, 3)
            def f(U, V): T = U * math.pi; r = .92 + (r1 - .92) * V + .10 * V * (SN(10 * T + ph[0]) + .4 * SN(21 * T + ph[1])); return r * SN(T), -.5 * r * np.cos(T), z0 - h * V - .10 * np.cos(T) - .05 * V * SN(10 * T + ph[0])
            cloth(f, lambda U, V: (*mix(WHITE, LILAC, V * .8), a + .4 * (V > .94)), 500, 40, m, (-.54, .54))
        T = np.linspace(-1.6, 1.6, 40); tube([(.95 * math.sin(t), -.55 * math.cos(t) - .05, .14 - .10 * math.cos(t)) for t in T], .075, gloss((.55, .52, .88), .4, .15)); [ball(gloss((.95, .97, 1), .15, .4), (.97 * math.sin(t), -.62 * math.cos(t) - .1, .14 - .10 * math.cos(t)), .07) for t in np.linspace(-1.4, 1.4, 11)]
        floret((0, -.8, .06), .30, WHITE, 5, 2); drop((0, -.9, -.42), .15); end('cuff')
    def suzuran():      # ガラスのすずらん。まん中が、手でにぎる所
        begin(); st = gloss((.62, .80, .74), .35, .15); C = lambda t: np.array([-.10 + .25 * t + 1.55 * t ** 2.0, 0, -.95 + 2.75 * t - .95 * t ** 3.4]); tube([tuple(C(t)) for t in np.linspace(0, 1, 40)], .035, st, radii=np.linspace(1.3, .5, 40)); lf = sheer(1, .15, .5)
        for sg, l, b in ((-1, 1.75, .55), (1, 1.15, .42)):
            cloth(lambda U, V: (sg * (b * V ** 1.6 * 1.1) - .06 + (U - .5) * .42 * np.sin(np.clip(V * 1.02 + .02, 0, 1) * math.pi) ** .7, .1 - .12 * SN(U * math.pi), -.85 + l * V - .25 * V ** 4), lambda U, V: (*mix((.36, .66, .62), (.62, .84, .92), V), .66 + .25 * ((np.abs(U - .5) < .03) | (np.abs(U - .5) > .47))), 40, 60, lf)
        gl = sheer(1, .5, .7)
        for i, t in enumerate((.56, .73, .88, 1.0)):
            p = C(t); s = [.33, .30, .26, .21][i]; q = p + np.array([.17 - .05 * i, -.15, -.16]); tube([tuple(p), tuple(p + (q - p) * .5 + np.array([.03, 0, .07])), tuple(q)], .016, st, kind='POLY')
            def f(U, V): r = s * (np.sin(np.clip(V, 0, .62) / .62 * math.pi / 2) * .92 + .32 * np.clip(V - .72, 0, 1) ** 1.1 / .28 * (.7 + .3 * np.cos(6 * U))); return q[0] + r * np.cos(U), q[1] + r * np.sin(U), q[2] - s * 1.65 * V + .10 * s * np.cos(6 * U) * np.clip(V - .8, 0, 1) * 4
            cloth(f, lambda U, V: (*mix(WHITE, (.50, .56, .95), V), .50 + .35 * (V > .95)), 120, 40, gl, (0, TAU), (.02, 1)); ball(gloss((1, .95, .72), .4, 2.2), (q[0], q[1], q[2] - s * 1.0), s * .26); ball(gloss((1, 1, 1), .1, 1.), (q[0] - s * .42, q[1] - s * .95, q[2] - s * .62), (s * .09, s * .05, s * .24), (0, .2, 0))
        end('suzuran')
    def tear():
        begin(); drop((0, 0, 0), .62, (.46, .74, .97), 1.25)
        for x, z, r in ((-.80, .52, .30), (.74, -.60, .20)): import more as M; M.plate([(x + r * math.cos(a) * k, z + r * math.sin(a) * k) for i in range(8) for a in (i * TAU / 8,) for k in ((1 if i % 2 == 0 else .30),)], -.2, -.1, gloss((.90, .92, 1), .4, .5), .01)
        end('tear')
    D = {'dress-f': lambda: dress(0), 'dress-b': lambda: dress(1), **{f'dress{n}-{e}': lambda n=n, e=e, c=c: dress(e == 'b', n, *c) for n, c in DRESS.items() for e in 'fb'}, 'veil-f': lambda: veil(0), 'veil-b': lambda: veil(1), 'wings': wings, 'neck': necklace, 'cuff': cuff, 'suzuran': suzuran, 'tear': tear}
    for n in D:
        if 'all' in names or n in names: D[n]()

# ---- 仕上げ ----
# 書き出す名前: (元の絵, 絵の1辺が640のときの1pxを何pxで書くか, つける場所 [よこ, たて])。場所が None の物は、大きさを PLACE で決める
FIN = {**{'sz-dress' + n: ((f'dress{n}-f', f'dress{n}-b'), 1.25, (.4935, .70)) for n in ('', '2', '3')}, 'sz-veil': (('veil-f', 'veil-b'), 1.05, (.5, .13)), 'sz-hane': (('wings',), 1., (.494, .74)), 'sz-neck': (('neck',), 1.5, (.4935, .70)), 'sz-cuff': (('cuff',), .9, None), 'sz-suzuran': (('suzuran',), 1.0, None), 'sz-tear': (('tear',), 1.2, None)}
def line(i, a=.62, w=5, t=10):
    """うすむらさきの、細いふちどり。すける所も、形のはしだけ。t=これよりうすい所には、つけない"""
    A = i.getchannel('A'); s = A.point(lambda v: min(255, max(0, v - t) * 9)); e = np.asarray(s.filter(ImageFilter.MaxFilter(w)).filter(ImageFilter.GaussianBlur(.8)), 'f4') / 255; k = np.asarray(s.filter(ImageFilter.MinFilter(3)), 'f4') / 255; e = np.clip(e - k, 0, 1) * a
    f = np.asarray(i, 'f4') / 255; al = f[..., 3]; o = al + e * (1 - al); c = (f[..., :3] * al[..., None] + np.array([.44, .43, .64]) * (e * (1 - al))[..., None]) / np.maximum(o, 1e-4)[..., None]; return Image.fromarray((np.clip(np.dstack([c, o]), 0, 1) * 255).astype('u1'))
def post(names):
    for n, (src, k, at) in FIN.items():
        if names and n not in names: continue
        L = [Image.open(f'{SRC}/hk-{s}.png').convert('RGBA') for s in src]; bb = [i.getchannel('A').point(lambda v: 255 * (v > 12)).getbbox() for i in L]; m = 6; b = (min(q[0] for q in bb) - m, min(q[1] for q in bb) - m, max(q[2] for q in bb) + m, max(q[3] for q in bb) + m); u = L[0].width / W; q = k * 100 / u
        O = [line(Image.fromarray(np.asarray(i.crop(b).convert('RGBa').resize((round((b[2] - b[0]) * q), round((b[3] - b[1]) * q)), Image.LANCZOS)), 'RGBa').convert('RGBA'), t=150 if s == 'veil-f' else 10) for i, s in zip(L, src)]
        full = O[0] if len(O) == 1 else Image.alpha_composite(O[1], O[0]); th = full.copy(); th.thumbnail((312, 312), Image.LANCZOS) if len(O) > 1 else None; th.save(f'{DST}/{n}.webp', quality=88, method=6)
        if len(O) > 1: [i.save(f'{DST}/{n}-{e}.webp', quality=78, method=6) for i, e in zip(O, 'fb')]
        w = (b[2] - b[0]) * 100 / u / 640; cx, cy = ((b[0] + b[2]) / 2 * 100 / u - 64) / 640, ((b[1] + b[3]) / 2 * 100 / u - 64) / 640
        print(n, full.size, [os.path.getsize(f'{DST}/{f}') // 1024 for f in sorted(os.listdir(DST)) if f.startswith(n + '.') or f.startswith(n + '-')], f"'{n}':[{cx - at[0]:.4f},{cy - at[1]:.4f},{w:.4f},0]" if at else f'中心 {cx:.3f},{cy:.3f} はば {w:.3f}')
if __name__ == '__main__':
    if sys.argv[1:2] == ['post']: post(sys.argv[2:])
    else: N = sys.argv[1:]; sys.argv = sys.argv[:1]; draw(N)
