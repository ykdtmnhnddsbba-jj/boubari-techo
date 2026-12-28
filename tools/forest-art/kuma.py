# ぷーの衣装と、ぷーの正月の着物。
#   ART_S=32 ART_SCALE=.75 python3 kuma.py all    … 描く（ART_OUT へ）。名前（so-fuku so-fuku2 so-fuku3 so-hat … ky-nami ky-hinode ky-take）をならべると、それだけ
#   python3 kuma.py post                          … 細いふちどりをつけて、img/wear/ へ書き出し、js/chara.js の PLACE に書く数字を出す
# ふくは、ぷーの絵（640×640）と同じ場所に、同じ大きさで描く。もよう（Cloth）と形の作り方は kimono.py と同じ。
# 「そらの冒険」のひとそろい（つなぎ・飛行ぼうし・スカーフ・うでわ・かざぐるま・雲のシール・プロペラのリュック）は、ぼうし〜リュックを、ほかの2人もつけられる。
# ほかのくまのキャラとまぎれないように、赤いみじかいシャツと、はちみつは、ぷーには使わない（ぷーの物を足す時も、まもる）
import math, os, sys
import numpy as np
from kimono import *
import kimono as K
CX = 320
CHIN = 361 - 16 * (np.abs(XX - CX) / 100) ** 1.7      # あごの線。ふくは、これより下
# えりぐり。あごの下に毛（首）が見えるように、丸くあける。これより上は、服をかかない
eri_y = lambda deep=394, wide=78: np.where(np.abs(XX - CX) < wide, 340 + (deep - 340) * np.sqrt(np.clip(1 - ((XX - CX) / wide) ** 2, 0, 1)), 0)
# うで（左がわ）にそった向き。a=かたから手の先へ（手の先は 92 くらい）、b=うでのはば（上がわが −）。q=-1 が左、1 が右
def ude(q, X=None, Y=None):
    X, Y = (XX, YY) if X is None else (X, Y); u, v = (X - CX) * q - 98, Y - 362; return u * .70 + v * .714, -u * .714 + v * .70
ude_p = lambda q, a, b: (CX + q * (98 + a * .70 - b * .714), 362 + a * .714 + b * .70)
flip = lambda P: [(('c', 2 * CX - p[1], p[2]) if p[0] == 'c' else (2 * CX - p[0], p[1])) for p in P]

def draw(names):
    import bpy
    import lib as B
    from lib import ball, tube, lathe, mesh, obj
    shade = [None]      # 布にかく影（そでのまわりの、胴）
    def under(ms):      # そでが、胴に落とす影。これで、胴とそでが、べつの物に見える
        a = np.maximum(*ms); shade[0] = 1 - .42 * np.clip(blur(a, 7) * 1.5, 0, 1) * np.clip(1 - (YY - 440) / 60, 0, 1)
    def sode(tex, relief=0., cuff=None, long=True, h0=20):
        """うでにそった、筒の形のそで。そで口は、手首でとまる（その先に、手や手ぶくろが見える）"""
        e = 52 if long else 44
        for q in (-1, 1):
            a, b = ude(q); w = 30 + 3 * np.sin(np.clip(a / e, 0, 1) * math.pi); m = (np.abs(b + 1) < w) & (a > -34) & (a < e) & (YY > CHIN - 14) & (YY > eri_y() + 4); R = 17 * np.sqrt(np.clip(1 - ((b + 1) / 36) ** 2, 0, 1))
            piece(m, tex(q, a, b), h0, R + (relief(a, b) if callable(relief) else relief) + 1.6 * np.sin(b * .16 + a * .30) * np.clip((a - e + 26) / 20, 0, 1), 8, 4, ink=.62)
            if cuff: piece((np.abs(b + 1) < 28) & (a > e - 5) & (a < e + (9 if long else 6)), plain(cuff), h0 - 2, R + rib(b, 7, 2.2), 6, 3, ink=.55)
    def maru(c, w=13, deep=394):      # 丸首のえり（リブ編み）。えりぐりのカーブにそった帯
        y, x = eri_y(deep), XX - CX; y2 = eri_y(deep + w, 78 + w * .9); piece((YY > y) & (YY < y2) & (np.abs(x) < 78 + w * .9) & (YY > CHIN - 14), plain(c), 24, dome(CX, BR, 16) + rib(np.arctan2(x, 1.45 * (YY - 330)) * 62, 6.5, 2.4), 6, 3, ink=.55)
    sode_m = lambda long=True: [(np.abs(ude(q)[1] + 1) < 31) & (ude(q)[0] > -34) & (ude(q)[0] < (58 if long else 49)) for q in (-1, 1)]
    P3 = lambda x, y, f=0.: ((x - 320) / 100, -f / 100, (320 - y) / 100)
    mt = {}
    def begin():
        B.reset(4, '#fbf3ea', .74); B.sc.render.engine = 'CYCLES'; mt.clear(); B.sun((.5, .8, -.8), 2.2, '#fff3dc', 9); B.sun((-.7, .5, -.1), .5, '#dfe2ff', 20); B.camera((0, -20, 0), (0, 0, 0), ortho=W)
    def end(n): B.render(n, N * PX / 100, N * PX / 100)
    def clothm(rough=.62):
        if rough in mt: return mt[rough]
        m = bpy.data.materials.new('k'); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; a = t.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'c'
        for s in ('Base Color', 'Emission Color'): t.links.new(a.outputs['Color'], b.inputs[s])
        b.inputs['Roughness'].default_value = rough; b.inputs['Emission Strength'].default_value = .10; b.inputs['Sheen Weight'].default_value = .2; mt[rough] = m; return m
    def gloss(c, rough=.4, emit=.12, metal=0.):
        k = (c, rough, metal)
        if k in mt: return mt[k]
        m = bpy.data.materials.new('g'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = B.lin(c); b.inputs['Emission Color'].default_value = B.lin(c); b.inputs['Emission Strength'].default_value = emit; b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; mt[k] = m; return m
    def piece(m, col, h0=0., h=0., roll=6., r=3., rough=.62, ink=.42):
        """布1まい。m=形, col=もよう, h0=どのくらい手前か, h=ふくらみ・ひだ（px）, roll=ふちの丸み, ink=ふちの線のこさ"""
        if shade[0] is not None: col = col * shade[0][..., None]
        col = col * (1 - ink * (1 - puff(m, 1.5)) ** 1.5)[..., None]; z = h0 + h + roll * puff(m, r); f = m[:-1, :-1] & m[1:, :-1] & m[:-1, 1:] & m[1:, 1:]; used = np.zeros_like(m); used[:-1, :-1] |= f; used[1:, :-1] |= f; used[:-1, 1:] |= f; used[1:, 1:] |= f
        idx = np.full(m.shape, -1); idx[used] = np.arange(used.sum()); j, i = np.nonzero(f); F = np.stack([idx[j, i], idx[j + 1, i], idx[j + 1, i + 1], idx[j, i + 1]], 1)
        z = np.broadcast_to(z, m.shape)[used]; V = np.stack([(XX[used] - 320) / 100, -z / 100, (320 - YY[used]) / 100], 1); d = bpy.data.meshes.new('k'); d.vertices.add(len(V)); d.vertices.foreach_set('co', V.astype('f4').ravel()); d.loops.add(F.size); d.loops.foreach_set('vertex_index', F.astype('i4').ravel()); d.polygons.add(len(F)); d.polygons.foreach_set('loop_start', np.arange(0, F.size, 4, dtype='i4')); d.update(calc_edges=True); d.polygons.foreach_set('use_smooth', np.ones(len(F), bool)); d.materials.append(clothm(rough))
        c = np.ones((len(V), 4), 'f4'); c[:, :3] = (np.broadcast_to(col, (*m.shape, 3))[used] / 255) ** 2.2; d.color_attributes.new('c', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', c.ravel()); return B.add(bpy.data.objects.new('k', d))
    plain = lambda c: np.broadcast_to(rgb(c), (G, G, 3))
    dome = lambda cx, r, k: k * np.sqrt(np.clip(1 - ((XX - cx) / r) ** 2, .02, 1))
    def cord(pts, r, c, f=0., rough=.6): return tube([P3(x, y, z + f) for x, y, z in pts], r / 100, gloss(c, rough, .1))
    def twist(pts, r, c, c2, f, tw=1.1):
        p = np.array(pts, float); t = np.linspace(0, len(p) - 1, 90); p = np.stack([np.interp(t, range(len(p)), p[:, i]) for i in range(3)], 1); L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p[:, :2], axis=0).T))]) / r / tw
        for o, k in ((0, c), (math.pi, c2)): cord([(x + r * .15 * math.sin(l + o), y + r * .6 * math.sin(l + o), z + r * .6 * math.cos(l + o)) for (x, y, z), l in zip(p, L)], r * .72, k, f)
    def disc(x, y, f, r, c, h=4., rough=.35, metal=0.): ball(gloss(c, rough, .1, metal), P3(x, y, f), (r / 100, h / 100, r / 100))
    def ringo(x, y, f, r, w, c, rough=.3, metal=0., ry=None): tube([P3(x + r * math.cos(a), y + (ry or r) * math.sin(a), f) for a in np.linspace(0, TAU, 60, endpoint=False)], w / 100, gloss(c, rough, .08, metal), True)
    def cloudlet(x, y, f, w, c='#ffffff', flat=.5): [ball(gloss(c, .85, .25), P3(x + dx * w, y - dy * w, f), (r * w / 100, r * w * flat / 100, r * w / 100)) for dx, dy, r in ((-.52, 0, .30), (-.16, .20, .36), (.26, .16, .32), (.58, -.02, .25), (.04, -.06, .34), (-.26, -.06, .28), (.34, -.08, .26))]
    BR = 134
    TOR = [('c', 206, 330), ('c', 434, 330), (438, 372), (443, 410), (449, 440), (451, 470), ('c', 448, 500), ('c', 192, 500), (189, 470), (191, 440), (197, 410), (202, 372)]
    # ======== そらの冒険: つなぎ3着 ========
    def fuku(n, shirt, sline, main, seam, cuff, btn, badge):
        begin(); under(sode_m(False)); c = Cloth(shirt); [c.line([(100, y), (560, y)], sline, 6) for y in range(334, 520, 17)]; t = c.arr(); body = mask(TOR) & (YY > CHIN + 1) & (YY > eri_y(394)); piece(body, t, 0, dome(CX, BR, 16), 6, 4)
        maru(shirt if shirt != '#fffaf0' else '#fffdf6', 12, 394)
        for q in (-1, 1): piece(mask(band([(CX + q * 98, 336), (CX + q * 84, 372), (CX + q * 57, 416)], (23, 22)), raw=True) & (YY > CHIN + 1), main, 26, dome(CX, BR, 16), 6, 3)      # かたひも
        U = [('c', 187, 446), (228, 446), ('c', 257, 434), (261, 418), ('c', 264, 402), (320, 407), ('c', 376, 402), (379, 418), ('c', 383, 434), (412, 446), ('c', 453, 446), (452, 480), (446, 508), (437, 534), ('c', 429, 560), (384, 566), ('c', 338, 562), (337, 560), (320, 555), (303, 560), ('c', 302, 562), (256, 566), ('c', 211, 560), (203, 534), (194, 508), (188, 480)]
        m = mask(U); legs = 5 * np.clip((YY - 535) / 30, 0, 1) * np.sqrt(np.clip(1 - ((np.abs(XX - CX) - 62) / 52) ** 2, 0, 1)); D = dome(CX, 136, 24); piece(m, main, 20, D + legs, 8, 4)
        shade[0] = None; k = np.array([rgb(shirt), rgb(sline)]); sode(lambda q, a, b: k[0] * (1 - soft(.36 - np.abs((a / 17) % 1 - .5) * 2)[..., None]) + k[1] * soft(.36 - np.abs((a / 17) % 1 - .5) * 2)[..., None], 0, cuff, False, 24)      # そで。しまは、うでをまく向き
        cr = lambda P, f=0: [(x, y, 32 + f + 24 * math.sqrt(max(.02, 1 - ((x - CX) / 136) ** 2))) for x, y in P]      # ぬい目
        def stitch(P):
            p = np.array(P, float); L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))]); f = lambda l: (np.interp(l, L, p[:, 0]), np.interp(l, L, p[:, 1])); [cord(cr([f(l), f(l + 5)]), 1.25, seam) for l in np.arange(2, L[-1] - 5, 9)]
        stitch([(272, 412), (320, 416), (368, 412)]); stitch([(269, 418), (264, 434)]); stitch([(371, 418), (376, 434)]); stitch([(320, 500), (320, 536)])
        for q in (-1, 1):
            piece(mask(band([(CX + q * 17, 555), (CX + q * 62, 561), (CX + q * 111, 554)], (18, 18)), raw=True), plain(cuff), 34, dome(CX + q * 62, 56, 12), 8, 3.5); stitch([(CX + q * 118, 470), (CX + q * 96, 492), (CX + q * 88, 500)])
            disc(CX + q * 55, 416, 60, 10, btn, 5, .3); [disc(CX + q * 55 + dx, 416 + dy, 65, 1.5, '#7a5a34', 1.2) for dx in (-3, 3) for dy in (-3, 3)]
        pk = mask([('c', 276, 446), ('c', 364, 446), ('c', 362, 490), (350, 508), (320, 512), (290, 508), ('c', 278, 490)]); piece(pk, main * .96, 32, D, 7, 3); stitch([(284, 455), (320, 456), (356, 455)]); badge(320, 482, 66); end(n)
    def b_cloud(x, y, f): cloudlet(x, y + 2, f, 34); disc(x + 17, y - 11, f - 4, 9, '#f7cf5e', 4)
    def b_plane(x, y, f, c='#fffdf6', c2='#d9e6ef'):      # 紙ひこうき
        for P, k, d in (([(-26, 2), (28, -16), (-4, 10)], c, 0), ([(-4, 10), (28, -16), (4, 18)], c2, 1), ([(-14, 6), (28, -16), (-10, 20)], '#b9ccd9', -2)): obj(mesh([P3(x + a, y + b, f + d) for a, b in P], [(0, 1, 2)], gloss(k, .8, .3)))
    def b_star(x, y, f):
        obj(mesh([P3(x, y, f + 5)] + [P3(x + r * math.sin(a), y - r * math.cos(a), f) for a, r in ((i * TAU / 10, 19 if i % 2 == 0 else 9) for i in range(10))], [(0, 1 + i, 1 + (i + 1) % 10) for i in range(10)], gloss('#ffe08a', .45, .3))); [cloudlet(x + q * 21, y + 13, f + 3, 15, '#fff4ec') for q in (-1, 1)]
    def sora():
        c = Cloth('#6fa9d8', '#5a93c8', 390, 580); g = np.random.default_rng(1); [c.line([(x, y), (x + 7, y - 7)], '#7cb4e0', .8) for x, y in zip(g.uniform(170, 470, 900), g.uniform(330, 590, 900))]; fuku('so-fuku', '#fffaf0', '#8fb6d9', c.arr(), '#f7e6b0', '#dcecf7', '#f1c75c', b_cloud)
    def wakakusa():
        c = Cloth('#93b85c', '#78a24a', 390, 580); [c.ring(x, y, 5.5, '#aecb78', 1.4) if (i % 2) else c.dot(x, y, 2.4, '#d9e8a8') for i, (x, y) in enumerate(scatter(4, 70, (180, 390, 462, 580), 24))]; fuku('so-fuku2', '#fff8e6', '#c9d9a0', c.arr(), '#fff3c4', '#f3ead0', '#c98a4e', b_plane)
    def yuyake():
        c = Cloth('#5d62a8', '#ee9f7c', 420, 585); [c.dot(x, y, r, '#ffeebf') for (x, y), r in zip(scatter(7, 46, (186, 340, 458, 500), 19), [1.4, 2.0, 1.1] * 20)]; [c.kumo(x, y, w, '#f9c4a4', 7) for x, y, w in ((226, 536, 50), (404, 528, 60), (262, 560, 40), (380, 558, 44))]; fuku('so-fuku3', '#f3ecfb', '#b9b0de', c.arr(), '#ffe3b0', '#f6cdb6', '#f3cf6a', b_star)
    # バレンタイン（va.js）の、おそろい
    def b_heart(x, y, f, c='#e2566f'): obj(mesh([P3(x, y + 1, f + 6)] + [P3(x + 1.15 * 16 * math.sin(a) ** 3, y - 1.15 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)), f) for a in (i * TAU / 40 for i in range(40))], [(0, 1 + i, 1 + (i + 1) % 40) for i in range(40)], gloss(c, .3, .25)))
    def heart2(c, x, y, r, k): c.poly([(x + r * math.sin(a) ** 3, y - r / 16 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))) for a in (i * TAU / 30 for i in range(30))], k)
    def ichigo():
        c = Cloth('#ee8fa2', '#dd6e88', 390, 580); [heart2(c, x, y, 6.5, '#ffd9df') if i % 2 else c.dot(x, y, 2.4, '#fff1ea') for i, (x, y) in enumerate(scatter(5, 74, (180, 390, 462, 580), 24))]; fuku('va-tsu', '#fff8f2', '#f3b5c0', c.arr(), '#fff0e2', '#fde3e2', '#7a4632', lambda x, y, f: b_heart(x, y, f, '#7a4632'))
    def miruku():
        c = Cloth('#8a5638', '#6f4229', 390, 580)
        for x in range(168, 480, 26): c.line([(x, 370), (x, 600)], '#5f3722', 2.4); c.line([(x + 2.4, 370), (x + 2.4, 600)], '#a87350', 1.4)
        for y in range(372, 600, 26): c.line([(160, y), (480, y)], '#5f3722', 2.4); c.line([(160, y + 2.4), (480, y + 2.4)], '#a87350', 1.4)
        fuku('va-tsu2', '#fff6e4', '#d9b48c', c.arr(), '#f7ddb4', '#f3dcc0', '#f2c1ca', b_heart)
    # ======== ふだん着: うわぎ7まい（ut-…）と、ズボン6本（pt-…）。べつべつに着られる ========
    # えりは、あごの下までかく（顔は、js/chara.js の chin が、上からもう一度かく）。すそは、ズボンの上に出る
    TOP = [('c', 206, 322), ('c', 434, 322), (440, 372), (444, 410), (449, 440), (456, 472), ('c', 455, 506), (390, 513), (320, 515), (250, 513), ('c', 185, 506), (184, 472), (191, 440), (196, 410), (200, 372)]
    WEAVE = np.random.default_rng(5).normal(size=(G, G)).astype('f4'); mix = lambda a, b, t: np.asarray(a, 'f4') * (1 - t[..., None]) + np.asarray(b, 'f4') * t[..., None]
    soft = lambda v, w=.12: np.clip(v / w + .5, 0, 1)      # もようのふちを、なめらかに
    rib = lambda u, k=8., h=2.4: h * np.sqrt(np.abs(np.sin(math.pi * u / k)))
    def ami(u, v, k=9., h=2.2): f = np.abs(u / k % 1 - .5) * 2; return h * np.sqrt(np.abs(np.sin(math.pi * (v / (k * .72) + f * .9)))) * np.sqrt(np.clip(1.05 - f, 0, 1))      # メリヤス編みの目
    def top(n, tex, relief=None, long=True, neck=None, cuff=None, hem=None, front=None, deep=394, neckw=13, tail=None):
        """tex(u, v) … 布の色。relief(u, v) … 編み目などの、でこぼこ。neck cuff hem … えり・そで口・すその色（リブ編み）"""
        begin(); under(sode_m(long)); R = relief or (lambda u, v: 0); yy = lambda y: y + 9 * np.sqrt(np.clip(1 - ((XX - CX) / BR) ** 2, 0, 1)); m = mask(TOP) & (YY > eri_y(deep)); u, v = XX - CX, YY - 330
        if front: front(m)
        else: piece(m & ((YY < yy(494)) if hem else True), tex(u, v), 0, dome(CX, BR, 16) + R(u, v), 6, 4)
        if hem: piece(m & (YY > yy(491)), plain(hem), 5, dome(CX, BR, 15) + rib(u), 5, 3)
        shade[0] = None; sode(lambda q, a, b: tex(a, b + 300), R if relief else 0, cuff, long)
        if neck: maru(neck, neckw, deep)
        tail and tail(); end(n)
    def bshima():
        f = lambda u, v: mix(rgb('#fffaf0'), rgb('#3f6794'), soft(.42 - np.abs((v / 21) % 1 - .5) * 2 + .0)); top('ut-shima', f, None, True, '#fffaf0', '#fffaf0')
    def parka():
        T = lambda u, v: np.broadcast_to(rgb('#6fae9f') + WEAVE[..., None] * 5, (G, G, 3))
        def tail():
            for q in (-1, 1): piece(mask(band([(CX + q * 104, 330), (CX + q * 92, 366), (CX + q * 60, 396), (CX + q * 8, 411)], (50, 26)), raw=True) & (YY > eri_y()), T(0, 0) * 1.05, 26 + (q > 0) * 3, dome(CX, BR, 16), 12, 7)      # おろしたフード。えりぐりのまわりに
            for q in (-1, 1): ringo(CX + q * 30, 404, 66, 4, 1.6, '#f3ead2'); cord([(CX + q * 30, 404, 66), (CX + q * 33, 420, 62), (CX + q * 31, 438, 58)], 2.6, '#fff6e2'); ball(gloss('#fff6e2', .7, .15), P3(CX + q * 31, 441, 58), (.045, .04, .06))
            piece(mask([('c', 268, 446), ('c', 372, 446), ('c', 402, 486), ('c', 396, 500), ('c', 244, 500), ('c', 238, 486)]), T(0, 0) * .97, 12, dome(CX, BR, 18), 7, 3)
        top('ut-parka', T, None, True, None, '#5b9a8b', '#5b9a8b', tail=tail)
    def nawa():      # なわ編みのセーター。なわは、2本のたばが、かわるがわる上になる
        def rel(u, v):
            h = ami(u, v, 8, 1.6)
            for c in (-74, 0, 74):
                t = v * TAU / 46; b = np.clip((20 - np.abs(u - c)) * .5, 0, 1); z = np.zeros_like(u)
                for o in (0, math.pi): z = np.maximum(z, 8.5 * np.sqrt(np.clip(1 - ((u - c - 9 * np.sin(t + o)) / 7.5) ** 2, 0, 1)) * (.75 + .25 * np.cos(t + o)))
                h = h * (1 - b) + z * b
            return h
        top('ut-nawa', lambda u, v: np.broadcast_to(rgb('#f6ead2'), (G, G, 3)), rel, True, '#ecd9b6', '#ecd9b6', '#ecd9b6', neckw=16)
    def yuki():      # 雪もようのセーター
        D = ['..x..x..', '...xx...', 'x.xxxx.x', '.xx..xx.', '.xx..xx.', 'x.xxxx.x', '...xx...', '..x..x..']; P = np.array([[c == 'x' for c in r] for r in D], 'f4')
        def f(u, v):
            i, j = np.floor(u / 7.5).astype(int), np.floor(v / 7.5).astype(int); a = np.where((j >= 8) & (j < 16), P[np.clip(j - 8, 0, 7), i % 8], 0); a = np.where((j == 6) | (j == 17), (i % 2 == 0) * 1., a); a = np.where((j == 5) | (j == 18), 1., a); a = np.where((j > 38) & (j < 47), P[np.clip(j - 39, 0, 7), i % 8], a); return mix(rgb('#5f7fb0'), rgb('#fffaf0'), a.astype('f4'))
        top('ut-yuki', f, lambda u, v: ami(u, v, 7.5, 1.7), True, '#fffaf0', '#fffaf0', '#fffaf0', neckw=15)
    def ging(a, b, k): return lambda u, v: mix(rgb(a), rgb(b), (soft(np.sin(u * math.pi / k), .3) + soft(np.sin(v * math.pi / k), .3)) / 2)
    def check():      # えりつきの、チェックのシャツ
        t = ging('#f4f9fb', '#5b8fc0', 13)
        def tail():
            piece(mask([('c', 311, 402), ('c', 329, 402), ('c', 329, 514), ('c', 311, 514)]), t(XX, YY - 330) * .97, 10, dome(CX, BR, 16), 3, 2); [disc(CX, y, 32 + 16, 5.2, '#fffdf6', 3) for y in (418, 446, 474, 500)]
            for q in (-1, 1): piece(mask([('c', CX + q * 2, 404), (CX + q * 44, 386), (CX + q * 72, 360), ('c', CX + q * 84, 328), ('c', CX + q * 112, 334), (CX + q * 98, 376), ('c', CX + q * 62, 424), (CX + q * 30, 412)]), plain('#fbfdfd'), 30, dome(CX, BR, 14), 6, 3)
            piece(mask([('c', 356, 416), ('c', 398, 416), ('c', 398, 448), ('c', 377, 460), ('c', 356, 448)]), t(XX + 6, YY - 324), 10, dome(CX, BR, 16), 5, 3)
        top('ut-check', t, None, False, None, '#fbfdfd', deep=402, tail=tail)
    def cardi():      # ふじ色のカーディガン。中は白いシャツ
        col, r = '#b9a3da', '#a68dcc'
        def front(m):
            piece(m & (np.abs(XX - CX) < 84), plain('#fffaf2'), 0, dome(CX, BR, 14), 4, 3)
            E = lambda y: np.interp(y, [330, 376, 432, 460, 520], [104, 82, 24, 3, 3])
            for q in (-1, 1):
                d = (XX - CX) * q; piece(m & (d > E(YY)), np.broadcast_to(rgb(col), (G, G, 3)), 8 + (q > 0) * 3, dome(CX, BR, 16) + ami(XX - CX, YY, 8, 1.8), 6, 4); piece(m & (d > E(YY) - (0 if q < 0 else 12)) & (d < E(YY) + 11), plain(r), 14 + (q > 0) * 5, dome(CX, BR, 16) + rib(YY, 7, 1.6), 5, 3)
        top('ut-cardi', lambda u, v: np.broadcast_to(rgb(col), (G, G, 3)), lambda u, v: ami(u, v, 8, 1.8), True, '#fffdf8', r, r, front, tail=lambda: [disc(CX + 1, y, 60, 6.4, '#fff3c8', 4) for y in (466, 485, 504)])
    def hoshi():
        P = scatter(9, 60, (180, 330, 460, 520), 20)
        def f(u, v):
            c = Cloth('#39457c', '#5a5f9c', 340, 515); [c.dot(x, y, r, '#fdeebb') for (x, y), r in zip(P, [1.7, 2.4, 1.2] * 20) if math.hypot(x - 320, y - 440) > 46]; return c.arr()
        T = f(0, 0); top('ut-hoshi', lambda u, v: T, None, False, '#6a74b4', '#6a74b4', tail=lambda: obj(mesh([P3(320, 440, 50)] + [P3(320 + r * math.sin(a), 440 - r * math.cos(a), 43) for a, r in ((i * TAU / 10, 34 if i % 2 == 0 else 16) for i in range(10))], [(0, 1 + i, 1 + (i + 1) % 10) for i in range(10)], gloss('#ffd968', .55, .25))))
    LEG = [(454, 486), (449, 508), (442, 534)]
    def pants(n, tex, relief=None, long=True, waist=None, cuff=None, deco=None, h=568):
        begin(); R = relief(XX - CX, YY - 460) if relief else 0; b = h if long else 562; lo = [('c', 432 if long else 440, b - 7), (386, b), ('c', 336, b - 6), (334, b - 5), (320, 556), (306, b - 5), ('c', 304, b - 6), (254, b), ('c', 208 if long else 200, b - 7)]
        m = mask([('c', 188, 462), (320, 470), ('c', 452, 462)] + LEG + lo + [(640 - x, y) for x, y in LEG[::-1]]); legs = 6 * np.clip((YY - 530) / 30, 0, 1) * np.sqrt(np.clip(1 - ((np.abs(XX - CX) - 62) / 54) ** 2, 0, 1)); D = dome(CX, 136, 20); piece(m, tex(XX - CX, YY - 460), 0, D + legs + R, 8, 4)
        yy = lambda y: y + 8 * np.sqrt(np.clip(1 - ((XX - CX) / 134) ** 2, 0, 1)); piece((np.abs(XX - CX) < 132) & (YY > yy(456)) & (YY < yy(474)), plain(waist), 10, dome(CX, 136, 20) + (rib(XX) if not deco else 0), 5, 3)
        for q in (-1, 1):
            if cuff: piece(mask(band([(CX + q * 15, b - 8), (CX + q * 62, b - 3), (CX + q * (112 if long else 121), b - 10)], (17, 17)), raw=True), cuff if isinstance(cuff, np.ndarray) else plain(cuff), 14, dome(CX + q * 62, 58, 14), 7, 3.5)
        cr = lambda P, f=0: [(x, y, 13 + f + 20 * math.sqrt(max(.02, 1 - ((x - CX) / 136) ** 2))) for x, y in P]
        def stitch(P, c, r=1.2):
            p = np.array(P, float); L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))]); f = lambda l: (np.interp(l, L, p[:, 0]), np.interp(l, L, p[:, 1])); [cord(cr([f(l), f(l + 5)]), r, c) for l in np.arange(2, L[-1] - 5, 9)]
        deco and deco(stitch, cr); end(n)
    def pocke(st, c): [st([(CX + q * 118, 484), (CX + q * 100, 506), (CX + q * 84, 512)], c) for q in (-1, 1)]; st([(320, 480), (320, 538)], c)
    def denim():
        g = np.random.default_rng(1); c = Cloth('#54789f', '#44688f', 460, 585); [c.line([(x, y), (x + 6, y - 6)], k, .8) for x, y, k in zip(g.uniform(170, 470, 1300), g.uniform(440, 595, 1300), ['#6288b0', '#4a6d95'] * 650)]; t = c.arr()
        pants('pt-denim', lambda u, v: t, None, True, '#44678e', '#a9c4dc', lambda st, cr: (pocke(st, '#f0c878'), disc(320, 473, 44, 7, '#e2b35c', 4, .3, .6)))
    def hanzu(): pants('pt-han', lambda u, v: np.broadcast_to(rgb('#d9bd92') + WEAVE[..., None] * 3, (G, G, 3)), None, False, '#8a6242', '#cfae80', lambda st, cr: (pocke(st, '#a98658'), ringo(320, 473, 46, 11, 2.6, '#e2b850', .3, .7, 8)))
    def cordu(): pants('pt-cord', lambda u, v: np.broadcast_to(rgb('#7a5a48'), (G, G, 3)), lambda u, v: rib(u, 7, 3.4), True, '#6a4c3c', None, lambda st, cr: disc(320, 473, 44, 6.5, '#c9a27a', 4), 569)
    def tartan():
        def f(u, v):
            t = np.broadcast_to(rgb('#4d7a5c'), (G, G, 3))
            for w, c, k, o in ((38, '#2f5448', .30, 0), (38, '#f3e6b8', .07, .5), (38, '#c96a5c', .06, .2)): t = mix(t, rgb(c), .62 * soft(k - np.abs((u / w + o) % 1 - .5) * 2 + 0, .06)); t = mix(t, rgb(c), .62 * soft(k - np.abs((v / w + o) % 1 - .5) * 2, .06))
            return t
        pants('pt-check', f, None, True, '#2f5448', None, None, 569)
    def sweat(): pants('pt-sweat', lambda u, v: mix(rgb('#b9bdc6') + WEAVE[..., None] * 6, rgb('#5f86b4'), soft(np.abs(np.abs(u) - 116) * -1 + 4, 1.)), None, True, '#a9aeb9', '#a9aeb9', lambda st, cr: [cord([(CX + q * 4, 476, 48), (CX + q * 13, 492, 46), (CX + q * 10, 512, 46)], 2.4, '#fffaf0') for q in (-1, 1)])
    def mint(): pants('pt-shima', lambda u, v: mix(rgb('#f6fbf4'), rgb('#7fc1ab'), soft(np.sin(u * math.pi / 8), .3)), None, False, '#69ad97', '#fffaf0', lambda st, cr: disc(320, 473, 44, 6.5, '#fffdf6', 4))
    # ======== せなかの物の、前に見える所（…-k）。ふくの上、マフラーの下 ========
    def himo_pera():      # リュックの肩ひも
        begin(); t = Cloth('#b07a4c', '#96623a', 330, 480).arr()
        for q in (-1, 1): P = [(CX + q * 96, 334), (CX + q * 87, 380), (CX + q * 88, 424), (CX + q * 108, 454), (CX + q * 133, 467)]; piece(mask(band(P, (19, 17)), raw=True) & (YY > CHIN - 12), t, 30, dome(CX, BR, 16), 6, 3); ringo(CX + q * 86, 398, 68, 9, 2.2, '#e0b04c', .3, .7, 7)
        end('so-pera-k')
    def himo_cape(n, c, c2):      # マントの、えりと、とめ具
        begin(); piece((YY > eri_y(393, 92)) & (YY < eri_y(406, 108)) & (np.abs(XX - CX) < 108) & (YY > CHIN - 12), Cloth(c).arr(), 30, dome(CX, BR, 18), 7, 3.5); ball(gloss(c2, .3, .2, .6), P3(CX, 400, 78), (.13, .06, .13)); [ball(gloss(c2, .3, .2, .6), P3(CX + q * 17, 399, 74), (.06, .04, .06)) for q in (-1, 1)]; end(n)
    # ======== 手ぶくろ（mitt-…-k）。ぷーの手の形。js/chara.js の FIT が、うわぎの上にかくので、手首のゴム編みが、そで口の外にかぶさる ========
    def mitt(n, tex, cuff, thumb=True, deco=None):
        begin()
        for q in (-1, 1):
            a, b = ude(q); w = 41 * np.sqrt(np.clip(1 - np.clip((a - 82) / 36, 0, 1) ** 2, 0, 1)) + 5 * np.clip((a - 58) / 16, 0, 1) - 5; m = (np.abs(b) < w) & (a > 56) & (a < 118); D = 20 * np.sqrt(np.clip(1 - (b / 46) ** 2, 0, 1)) * np.sqrt(np.clip(1 - np.clip((a - 82) / 40, 0, 1) ** 2, .05, 1))
            piece((np.abs(b) < 36 - 2 * np.clip((a - 40) / 20, 0, 1)) & (a > 40) & (a < 61), plain(cuff), 6, 19 * np.sqrt(np.clip(1 - (b / 40) ** 2, 0, 1)) + rib(b, 7, 2.6), 6, 3, ink=.55); piece(m, tex(a, b), 0, D + ami(b, a, 7, 1.7), 8, 4, ink=.6)
            if thumb:      # 親指。体の前がわに
                x, y = a - 78, b - 22; t = .5; u, v = x * math.cos(t) + y * math.sin(t), -x * math.sin(t) + y * math.cos(t); piece((u / 21) ** 2 + (v / 11.5) ** 2 < 1, tex(a * 0 + 200, b * 0 + 200) * .97, 27, ami(v, u, 6, 1.4), 9, 4.5, ink=.6)
            deco and deco(q)
        end(n)
    hrt = lambda x, y, r: ((x / r) ** 2 + (y / r) ** 2 * 1.0 - .55) ** 3 - (x / r) ** 2 * (y / r) ** 3 < 0
    def t_red(a, b): return mix(rgb('#d95765'), rgb('#fff3dc'), 1. * hrt(b + 8, 88 - a, 15))
    def yoko(c, w, ch):      # 白い線2本と、あいだの四角
        def f(a, b): on = (np.abs(a - 74) < 2.6) | (np.abs(a - 100) < 2.6) | (np.abs(a - 87) < 7) & (np.floor((b + 100) / 6.5) % 2 == 0); return mix(rgb(c), rgb(w), 1. * on)
        return f
    def t_yuki(a, b):
        x, y = b + 7, a - 89; r = np.hypot(x, y); t = np.arctan2(y, x); k = np.abs((t / (math.pi / 3) + .5) % 1 - .5) * (math.pi / 3) * r; return mix(rgb('#b8424c'), rgb('#fffaf0'), 1. * ((r < 16) & (k < 2.1) | (np.abs(a - 66) < 1.8) | (r > 9) & (r < 13) & (k > 2) & (k < 4.6)))
    def t_ichi(a, b): return rgb('#dd5a6c') * np.ones((G, G, 1), 'f4')
    def d_ichi(q): [ball(gloss('#ffe39a', .5, .2), P3(*ude_p(q, a, b), 33 - abs(b) * .22), (.022, .03, .036)) for a, b in ((70, -22), (70, -5), (81, -14), (81, -30), (92, -22), (92, -4), (103, -12), (102, 8))]
    def d_neko(q):
        c = gloss('#e79a9c', .75, .15); x, y = ude_p(q, 80, 0); ball(c, P3(x, y, 28), (.13, .07, .11)); [ball(c, P3(*ude_p(q, a, b), 25 - abs(b) * .1), (.055, .06, .06)) for a, b in ((94, -22), (103, -8), (103, 8), (94, 22))]
    # ======== くつ（kt-…）。人と同じで、すその下。すそから先が見えるので、かざりは、つま先（y 572 より下）に ========
    def shoe(q, tex, top=None, sole=None, toe=(53, 28), relief=0., shaft=47, h=14, rough=.62):
        """top=つつの上の高さ（なければ、足の甲だけ）。tex(x, y) は、足のまん中を 0 にした場所"""
        x = XX - (CX + q * 61); X = x * q; ty = 580; rf = relief(X, YY) if callable(relief) else relief
        if top: piece((np.abs(x + q * -1) < shaft + 2.5 * np.clip((YY - top) / 30, 0, 1)) & (YY > top - 5 * np.clip(1 - (x / shaft) ** 2, 0, 1) * 0) & (YY < 582), tex(X, YY), 10, 24 * np.sqrt(np.clip(1 - (x / (shaft + 6)) ** 2, 0, 1)) + rf, 7, 3.5, rough, .6)
        n = ((np.abs(x - q * 2) / toe[0]) ** 2.5 + (np.abs(YY - ty) / toe[1]) ** 2.5); m = (n < 1) & (YY < 601)
        if sole: piece((((np.abs(x - q * 2) / (toe[0] + 3)) ** 3 + (np.abs(YY - ty - 5) / (toe[1] + 1)) ** 3) < 1) & (YY > 588) & (YY < 607), plain(sole), 30, 12 * np.sqrt(np.clip(1 - (x / 60) ** 2, 0, 1)), 5, 2.5, .5, .55)
        piece(m, tex(X, YY), 34, h * 2 * np.sqrt(np.clip(1 - n, 0, 1)) + rf, 7, 3.5, rough, .6)
    def pon(x, y, f, r, c):      # ポンポン
        k = gloss(c, .95, .2); ball(k, P3(x, y, f), r / 100); n = 60
        for i in range(n): z = 1 - 2 * (i + .5) / n; t = i * 2.39996; h = math.sqrt(1 - z * z); ball(k, P3(x + r * h * math.cos(t), y + r * z, f + r * h * math.sin(t)), r * .24 / 100)
    def fluff(q, y, r, c, n=15, half=48, f=34, bend=4):
        g = np.random.default_rng(3 + (q > 0)); k = gloss(c, .95, .2)
        for t in np.linspace(-1, 1, n): [ball(k, P3(CX + q * 61 + half * t + g.normal() * 1.5, y + bend * (1 - t * t) + g.normal() * 2.2, f * math.sqrt(max(.05, 1 - t * t * .8)) + g.normal() * 2), g.uniform(.8, 1.15) * r / 100) for _ in range(3)]
    flat = lambda c: (lambda x, y: np.broadcast_to(rgb(c) + WEAVE[..., None] * 3, (G, G, 3)))
    both = lambda n, f: (begin(), [f(q) for q in (-1, 1)], end(n))
    def k_nawa():      # 毛糸のブーツ。なわ編みと、ポンポン
        def rel(x, y):
            h = ami(x, y, 7, 1.5); t = y * TAU / 30; b = np.clip((13 - np.abs(x)) * .6, 0, 1) * (y < 562); z = np.zeros_like(x)
            for o in (0, math.pi): z = np.maximum(z, 7 * np.sqrt(np.clip(1 - ((x - 6 * np.sin(t + o)) / 5.5) ** 2, 0, 1)) * (.75 + .25 * np.cos(t + o)))
            return h * (1 - b) + z * b
        def f(q):
            shoe(q, flat('#d07f90'), 532, '#8a5a48', relief=rel); x = CX + q * 61; piece((np.abs(XX - x) < 51) & (YY > 524) & (YY < 539), plain('#fff3e2'), 22, 24 * np.sqrt(np.clip(1 - ((XX - x) / 56) ** 2, 0, 1)) + rib(XX - x, 7, 2.6), 6, 3, ink=.55)
            for dx, y in ((-14, 580), (14, 583)): cord([(x + dx * .1, 552, 58), (x + dx * .7, 564, 70), (x + dx, y - 3, 74)], 1.8, '#fff3e2'); pon(x + dx, y, 76, 7.5, '#fff3e2')
        both('kt-nawa', f)
    def k_moko():      # もこもこブーツ
        def f(q): shoe(q, flat('#a87a55'), 534, '#e8d6b4'); fluff(q, 531, 8, '#fff6e6'); cr = CX + q * 61; [cord([(cr + d, y, 38 + 20 * (1 - (d / 52) ** 2)) for d in np.linspace(-46, 46, 14)], 1.1, '#c99c74') for y in (553,)]; pon(cr, 580, 74, 10, '#fff6e6')
        both('kt-moko', f)
    def k_usagi():      # うさぎの、もこもこルームシューズ
        def f(q):
            x = CX + q * 61; shoe(q, flat('#fbeee6'), None, '#e9b7ba', (54, 30), rough=.9, h=16); fluff(q, 560, 7, '#fffaf4', 15, 46, 40, -3)
            for e in (-1, 1): ball(gloss('#fffaf4', .9, .2), P3(x + e * 33, 574, 72), (.09, .06, .20), (0, -e * .5, 0)); ball(gloss('#f2b3b8', .8, .2), P3(x + e * 33, 575, 78), (.045, .03, .135), (0, -e * .5, 0)); disc(x + e * 13, 579, 77, 3.8, '#4a3226', 2.4); disc(x + e * 19, 588, 74, 4.6, '#f6b7ba', 1.5, .8)
            disc(x, 585, 79, 3, '#e58d95', 2)
        both('kt-usagi', f)
    def k_yuki():      # 雪の日のブーツ
        def f(q):
            x = CX + q * 61; shoe(q, flat('#7fa9d6'), 532, '#fdf8ee', relief=lambda u, y: 3.4 * np.abs(np.sin((y - 532) * math.pi / 15)) * (y < 562)); fluff(q, 529, 7.5, '#ffffff')
            for i in range(3): t = i * math.pi / 3 + math.pi / 2; cord([(x - 11 * math.cos(t), 583 - 12 * math.sin(t), 77), (x + 11 * math.cos(t), 583 + 12 * math.sin(t), 77)], 1.7, '#ffffff', 0, .5)
        both('kt-yuki', f)
    def k_kaeru():      # カエルの長ぐつ
        def f(q):
            x = CX + q * 61; shoe(q, flat('#7fb35c'), 534, '#4f8445', rough=.25); piece((np.abs(XX - x) < 50) & (YY > 528) & (YY < 538), plain('#4f8445'), 22, 24 * np.sqrt(np.clip(1 - ((XX - x) / 56) ** 2, 0, 1)), 5, 3, .3)
            for e in (-1, 1): ball(gloss('#8fc268', .3, .15), P3(x + e * 20, 579, 68), (.11, .10, .11)); ball(gloss('#ffffff', .25, .3), P3(x + e * 20, 579, 76), (.073, .06, .073)); ball(gloss('#33241c', .2, .02), P3(x + e * 19, 580, 81), (.042, .03, .046)); disc(x + e * 33, 591, 70, 5, '#f2a9a0', 1.6, .8)
            cord([(x + 13 * math.sin(t), 591 + 5 * math.cos(t), 78) for t in np.linspace(-1.3, 1.3, 12)], 1.7, '#3f6a37')
        both('kt-kaeru', f)
    def k_suni():      # そら色のスニーカー
        def f(q):
            x = CX + q * 61; shoe(q, flat('#6fb3c4'), 548, '#fffaf0'); piece((((XX - x - q * 2) / 38) ** 2 + ((YY - 592) / 15) ** 2 < 1) & (YY < 601), plain('#fffaf0'), 50, 12 * np.sqrt(np.clip(1 - ((XX - x) / 38) ** 2, 0, 1)), 5, 3)
            for y in (558, 566, 574): cord([(x - 13, y, 72), (x, y + 1.5, 76), (x + 13, y, 72)], 2.2, '#fffaf0')
            for e in (-1, 1): ringo(x + e * 9, 549, 62, 7, 2.1, '#fffaf0', ry=5); cord([(x, 551, 64), (x + e * 6, 558, 66)], 2, '#fffaf0')
        both('kt-suni', f)
    # ======== ほかの2人もつけられる小物（まん中に大きく描く） ========
    def hat():      # 飛行ぼうし。茶色の革に、ふわふわのふちと、ゴーグル
        begin(); br = Cloth('#b07a4c', '#96623a', 180, 330).arr(); m = mask([('c', 176, 330), (172, 280), (196, 214), (252, 170), (320, 156), (388, 170), (444, 214), (468, 280), ('c', 464, 330), (392, 316), (320, 312), (248, 316)]); piece(m, br, 0, dome(CX, 152, 46), 10, 5)
        for q in (-1, 1): cord([(CX + q * (44 + 14 * math.sin(t * 3)), 318 - 150 * t, 50 - 22 * t * t) for t in np.linspace(0, 1, 20)], 1.8, '#7a4e2c')
        g = np.random.default_rng(3); fu = gloss('#fbeed4', .95, .2)
        for t in np.linspace(-1, 1, 25): x = CX + 146 * math.sin(t * 1.5); y = 330 - 20 * math.cos(t * 1.5); f = 52 * math.cos(t * 1.4) + 6; [ball(fu, P3(x + g.normal() * 4, y + g.normal() * 6, f + g.normal() * 3), g.uniform(.10, .15)) for _ in range(5)]
        cord([(CX + 149 * math.sin(t), 258 - 14 * math.cos(t), 52 * math.cos(t) + 2) for t in np.linspace(-1.5, 1.5, 40)], 8, '#5d4030')
        for q in (-1, 1):
            x = CX + q * 45; ball(gloss('#8fd0e6', .08, .35), P3(x, 238, 62), (.36, .12, .33)); ringo(x, 238, 66, 37, 6.5, '#e0b04c', .28, .7, 34); ball(gloss('#ffffff', .1, 1.0), P3(x - 13, 224, 76), (.09, .02, .06), (0, .6, 0)); cord([(x + q * 8 - 14, 250, 74), (x + q * 8 + 2, 236, 76)], 1.6, '#ffffff', 0, .2)
        cord([(CX - 9, 238, 68), (CX + 9, 238, 68)], 5, '#e0b04c', 0, .3); end('so-hat')
    def neck():      # 風になびくスカーフ
        begin(); c = Cloth('#7fb9e2', '#5f9fd4', 260, 420); [c.dot(x, y, 4.2, '#fffdf6') for x, y in scatter(2, 90, (150, 240, 520, 460), 19)]; t = c.arr(); w = mask([('c', 196, 272), (250, 296), (320, 304), (390, 296), ('c', 444, 272), (446, 292), (438, 310), (392, 334), (320, 344), (248, 334), (202, 310), (194, 292)]); piece(w, t, 0, dome(CX, 126, 26) + 3 * np.sin(YY * .32 + np.abs(XX - CX) * .03), 9, 4)
        for P in ([('c', 356, 330), ('c', 388, 324), (426, 352), (464, 356), ('c', 500, 340), (497, 366), ('c', 486, 386), (440, 392), (398, 374)], [('c', 346, 334), ('c', 376, 334), (392, 370), (396, 404), ('c', 414, 440), (386, 442), ('c', 358, 432), (356, 390)]): piece(mask(P), t, 14, 4 * np.sin(XX * .09 + YY * .05), 7, 3)
        ball(gloss('#6fabdb', .7, .12), P3(364, 330, 36), (.22, .16, .19)); end('so-neck')
    def cuff():      # 雲のうでわ
        begin(); [ball(gloss('#ffffff', .9, .28), P3(CX + 92 * math.sin(a), 320 + 12 * math.cos(a) + (i % 2) * 8 - 4, 46 * math.cos(a)), .30) for i, a in enumerate(np.linspace(-1.55, 1.55, 13))]; [ball(gloss('#d5e8f7', .9, .2), P3(CX + 88 * math.sin(a), 346 + 10 * math.cos(a), 40 * math.cos(a)), .2) for a in np.linspace(-1.45, 1.45, 13)]; ball(gloss('#f6cd5a', .35, .25), P3(CX, 330, 78), (.2, .1, .2)); end('so-cuff')
    def kaza():      # かざぐるま
        begin(); tube([P3(CX, 250, -6), P3(CX + 4, 560, -6)], .055, gloss('#c79a62', .7, .08))
        for i, (c, c2) in enumerate((('#7fb9e2', '#cfe6f6'), ('#f6cd5a', '#fdeeb8'), ('#93b85c', '#dcebb4'), ('#b3a5dc', '#e6def6'))):
            a = i * math.pi / 2 + .2; R = lambda u, v, f: P3(CX + (u * math.cos(a) - v * math.sin(a)) * 118, 236 + (u * math.sin(a) + v * math.cos(a)) * 118, f); V = []; F = []; n = 14
            for j in range(n + 1):
                t = j / n; V += [R(.04 + .96 * t, .02, 4 + 20 * math.sin(t * 2.6)), R(.04 + .90 * t - .12 * t * t, .92 * math.sin(min(1, t * 1.1) * 2.2) ** .9 * (1 - .2 * t), 6 + 34 * math.sin(t * 2.4))]
                if j: F.append((2 * j - 2, 2 * j, 2 * j + 1, 2 * j - 1))
            o = obj(mesh(V, F, gloss(c, .7, .15), True)); o.modifiers.new('s', 'SOLIDIFY').thickness = .015; cord([tuple([(V[2 * j + 1][0]) * 100 + 320, 320 - V[2 * j + 1][2] * 100, -V[2 * j + 1][1] * 100 + 1]) for j in range(n + 1)], 2.2, c2)
        ball(gloss('#fffdf6', .4, .2), P3(CX, 236, 44), (.17, .12, .17)); ball(gloss('#e88f72', .4, .2), P3(CX, 236, 54), .07); end('so-kaza')
    def hoho(): begin(); cloudlet(CX, 324, 0, 120, '#ffffff', .3); cloudlet(CX, 336, -22, 128, '#b9d9ef', .2); [ball(gloss('#5c84a8', .5, .1), P3(CX + q * 24, 322, 42), (.07, .03, .08)) for q in (-1, 1)]; cord([(CX + 13 * math.sin(t), 334 + 7 * math.cos(t), 44) for t in np.linspace(-1.3, 1.3, 12)], 2.4, '#5c84a8'); end('so-hoho')
    def pera():      # プロペラのリュック。体のうしろから、プロペラのついた、つばさが見える
        begin(); w = Cloth('#fff6e2', '#f3e2c0', 250, 420); [w.line([(-60, y), (700, y)], '#6fa9d8', 9) for y in (322, 352)]; t = w.arr()
        for q in (-1, 1): P = [('c', CX + q * 61, 300), (CX + q * 160, 276), (CX + q * 270, 274), (CX + q * 318, 296), (CX + q * 316, 336), (CX + q * 262, 372), (CX + q * 150, 380), ('c', CX + q * 61, 372)]; piece(mask(P), t, 0, 10 * np.sin(np.clip((YY - 270) / 110, 0, 1) * math.pi), 10, 6); [(ball(gloss('#7fb9e2', .4, .15), P3(CX + q * 236 + e * 9, 322 - e * 44, 30), (.14, .06, .44), (0, e * .18, 0)), ball(gloss('#fffdf6', .4, .2), P3(CX + q * 236 + e * 15, 322 - e * 74, 33), (.10, .06, .12))) for e in (-1, 1)]; ball(gloss('#f6cd5a', .3, .2), P3(CX + q * 236, 322, 40), .17)
        box = mask([('c', 232, 250), (320, 236), ('c', 408, 250), (416, 340), ('c', 408, 430), (320, 440), ('c', 232, 430), (224, 340)]); piece(box, Cloth('#b07a4c', '#96623a', 240, 440).arr(), 20, dome(CX, 100, 24), 10, 5); end('so-pera')
    def tiny(k):      # エフェクト「空のさんぽ」（fx-sora）の、小さな絵。fx.py post で書き出す
        begin()
        if k == 2: cloudlet(CX, 326, 0, 200, '#ffffff', .3); cloudlet(CX, 346, -30, 212, '#bcdcf1', .2)
        else: b_plane2(('#ffffff', '#fff2c4')[k], ('#cfe4f2', '#f3d27a')[k], ('#9dbfd6', '#d9a94a')[k])
        B.render('fx-' + ('hiko', 'hiko2', 'kumo')[k], 384, 384)
    def b_plane2(c, c2, c3):
        for P, k, d in (([(-260, 20), (270, -160), (-40, 90)], c, 0), ([(-40, 90), (270, -160), (40, 180)], c2, 8), ([(-130, 60), (270, -160), (-90, 190)], c3, -20)): obj(mesh([P3(CX + a, 310 + b, d) for a, b in P], [(0, 1, 2)], gloss(k, .8, .35)))
    # ======== 正月の着物 ========
    OPEN = YY > np.interp(np.abs(XX - CX), [0, 24, 70, 104, 130], [428, 414, 384, 358, 338])
    KSL = [('c', 244, 334), (208, 340), (186, 353), ('c', 165, 371), (171, 402), ('c', 186, 432), (184, 470), (192, 494), (210, 498), (223, 480), ('c', 232, 420)]
    def eri(col, haneri, date):
        top = lambda q, d=0: [(CX + q * (108 - d), 346), (CX + q * (70 - d * .6), 384), (CX + q * (28 - d * .3), 412), (CX - q * (26 + d * .2), 446)]
        for q, f in ((-1, 24), (1, 30)): clip = YY > CHIN + 1; piece(mask(band([(x - q * 7, y - 7) for x, y in top(q)], (15, 12)), raw=True) & clip, plain(haneri), f - 3, dome(CX, BR, 16), 4, 2.4); piece(mask(band([(x - q * 1, y - 1) for x, y in top(q)], (10, 8)), raw=True) & clip, plain(date), f - 1.5, dome(CX, BR, 16), 4, 2.2); piece(mask(band([(x + q * 5, y + 8) for x, y in top(q)], (21, 18)), raw=True) & clip, col, f, dome(CX, BR, 16), 5, 2.8)
    def sleeves(tex, lining):
        for q, S in ((-1, KSL), (1, flip(KSL))): u = (XX - CX) * q; piece(mask(S) & (YY > CHIN - 1), tex, 30, 1.8 * np.sin(u * .22 + YY * .03) * np.clip((YY - 440) / 40, 0, 1) + 14 * np.sqrt(np.clip(1 - ((u - 120) / 62) ** 2, 0, 1)), 9, 4.5, ink=.6); piece(mask(band([(CX + q * 157, 371), (CX + q * 150, 402), (CX + q * 135, 433)], (9, 9)), raw=True), plain(lining), 28, 8 * np.sqrt(np.clip(1 - ((u - 120) / 62) ** 2, 0, 1)), 6, 2.2)
    KB = [('c', 197, 336), ('c', 443, 336), (446, 400), (453, 440), (454, 480), (446, 520), ('c', 437, 562), (380, 569), (320, 571), (260, 569), ('c', 203, 562), (194, 520), (186, 480), (187, 440), (194, 400)]
    def sash(tex, y0=452, y1=488): yy = lambda y: y + 9 * np.sqrt(np.clip(1 - ((XX - CX) / BR) ** 2, 0, 1)); piece((np.abs(XX - CX) < 131) & (YY > yy(y0)) & (YY < yy(y1)), tex, 20, dome(CX, BR, 18), 6, 3, .45)
    def nami():      # 青海波
        begin(); c = Cloth('#f4f8fb'); r = 17
        for j in range(-2, 95):
            for i in range(-2, 26): x, y = i * 2 * r + (j % 2) * r - O, j * r * .5 - O; [c.dot(x, y, r * k, col) for k, col in ((1, '#3f74b4'), (.86, '#eef6fc'), (.66, '#5f97cf'), (.46, '#eef6fc'), (.25, '#5f97cf'))]
        tex = c.arr((CX, 150)); m = mask(KB) & OPEN & (YY > CHIN + 1); lap = 4 * np.clip((XX - (CX - 36)) / 4, 0, 1) * (YY > 480); piece(m, tex, 0, dome(CX, BR, 16) + lap, 8, 4); piece(m & (YY > 553 + 9 * np.sqrt(np.clip(1 - ((XX - CX) / 122) ** 2, 0, 1))), plain('#f2b85c'), 3, dome(CX, BR, 16) + lap, 5, 2)
        eri(Cloth('#2f5c98').arr(), '#fffdf6', '#f2b85c'); o = Cloth('#f2b85c', '#e3a043', 450, 500); o.shippo(10, '#fde7b4', 1.5); sash(o.arr((CX, BR))); twist([(x, 471 + 9 * math.sqrt(max(0, 1 - ((x - CX) / BR) ** 2)), 32 + 16 * math.sqrt(max(0, 1 - ((x - CX) / BR) ** 2))) for x in np.linspace(CX - 126, CX + 126, 40)], 3.8, '#3f8f86', '#bfe3d6', 0); disc(CX, 480, 58, 13, '#fffdf6', 6); disc(CX, 480, 63, 6, '#3f74b4', 4); sleeves(tex, '#f2b85c'); end('ky-nami')
    def hakama(n, tex, col, hak, himo, himo2, lining, date, deco=None):
        begin(); m = mask(KB) & OPEN & (YY > CHIN + 1) & (YY < 500); piece(m, tex, 0, dome(CX, BR, 16), 7, 4); eri(col, '#fffdf6', date)
        H = mask([('c', 187, 456), ('c', 453, 456), (454, 500), ('c', 451, 563), (386, 571), (320, 573), (254, 571), ('c', 189, 563), (186, 500)]); u = (XX - CX) / 22.; k = np.abs(u); pl = k - np.floor(k); yy = lambda y: y + 9 * np.sqrt(np.clip(1 - ((XX - CX) / BR) ** 2, 0, 1)); piece(H & (YY > yy(456)), hak * (1 - .22 * (pl > .90))[..., None], 20, dome(CX, 138, 16) + 5.5 * (1 - pl) * np.clip((YY - 462) / 30, .2, 1), 7, 3)
        piece((np.abs(XX - CX) < 132) & (YY > yy(452)) & (YY < yy(472)), himo, 30, dome(CX, BR, 17), 6, 3); [piece(mask([(('c', *p)) for p in P]), himo2, f, 0, 6, 3) for P, f in (([(CX - 9, 452), (CX + 9, 452), (CX + 10, 520), (CX - 10, 520)], 50), ([(CX - 36, 460), (CX + 36, 460), (CX + 36, 479), (CX - 36, 479)], 56))]
        sleeves(tex, lining); deco and deco(); end(n)
    def hinode():      # 初日の出。朝やけの空と、金の太陽と、雲
        c = Cloth('#4d5fa6', '#f7b98c', 350, 490); [(c.dot(x, y, r + 4, '#fbe2a8'), c.dot(x, y, r, '#f2a33c')) for x, y, r in ((178, 424, 19), (462, 424, 19))]; [c.kumo(x, y, w, k, 7) for x, y, w, k in ((206, 452, 60, '#fffaf0'), (430, 456, 60, '#fffaf0'), (250, 420, 46, '#f9d3b8'), (392, 424, 46, '#f9d3b8'), (188, 384, 34, '#8f9bd0'), (450, 384, 34, '#8f9bd0'), (188, 480, 50, '#fff0dc'), (456, 484, 50, '#fff0dc'))]
        h = Cloth('#3d4a86', '#5a66a8', 456, 585); [h.dot(x, y, r, '#f6dc94') for (x, y), r in zip(scatter(6, 40, (190, 500, 450, 580), 20), [1.6, 1.1, 2.1] * 20)]; hakama('ky-hinode', c.arr(), Cloth('#37457f').arr(), h.arr(), Cloth('#e9b94a').arr(), Cloth('#f7dc92').arr(), '#f2a33c', '#f2a33c')
    def take():      # 竹に、すずめ色のはかま
        c = Cloth('#e9f2d6', '#d3e6b8', 340, 500)
        for x in range(150, 500, 34):
            c.line([(x, 320), (x, 600)], '#8fb767', 7); c.line([(x - 1.6, 320), (x - 1.6, 600)], '#b9d592', 1.6); [c.line([(x - 5, y), (x + 5, y)], '#e9f2d6', 2.2) for y in range(336 + x % 3 * 13, 600, 44)]
            for y in range(350 + x % 5 * 9, 600, 58): [c.poly([(x + 3, y), (x + 3 + 18 * math.cos(a) - 3 * math.sin(a), y + 18 * math.sin(a) * .5 - 3), (x + 3 + 26 * math.cos(a), y + 26 * math.sin(a)), (x + 3 + 14 * math.cos(a) + 3 * math.sin(a), y + 14 * math.sin(a) + 4)], '#5c9450') for a in (.5, 1.0)]
        h = Cloth('#7d5a3e', '#906a48', 456, 585); h.stripe(11, '#a98560', 2.6, 2); hakama('ky-take', c.arr(), Cloth('#4f8450').arr(), h.arr(), Cloth('#5c9450').arr(), Cloth('#a9c97e').arr(), '#f3e2a0', '#f3e2a0')
    D = {'so-pera-k': himo_pera, 'cape-k': lambda: himo_cape('cape-k', '#c94f4a', '#e9b94a'), 'nightcape-k': lambda: himo_cape('nightcape-k', '#3d466f', '#f3d57a'),
         'mitt-red-k': lambda: mitt('mitt-red-k', t_red, '#fff3dc'), 'mitt-sky-k': lambda: mitt('mitt-sky-k', yoko('#5b83a8', '#fff3dc', 0), '#fff3dc'), 'mitt-berry-k': lambda: mitt('mitt-berry-k', t_ichi, '#86ab58', deco=d_ichi), 'mitt-nordic-k': lambda: mitt('mitt-nordic-k', t_yuki, '#fff3dc'), 'mitt-cat-k': lambda: mitt('mitt-cat-k', lambda a, b: np.broadcast_to(rgb('#f6e8cb'), (G, G, 3)), '#c08a58', False, d_neko),
         'kt-nawa': k_nawa, 'kt-moko': k_moko, 'kt-usagi': k_usagi, 'kt-yuki': k_yuki, 'kt-kaeru': k_kaeru, 'kt-suni': k_suni, 'ut-shima': bshima, 'ut-parka': parka, 'ut-nawa': nawa, 'ut-yuki': yuki, 'ut-check': check, 'ut-cardi': cardi, 'ut-hoshi': hoshi, 'pt-denim': denim, 'pt-han': hanzu, 'pt-cord': cordu, 'pt-check': tartan, 'pt-sweat': sweat, 'pt-shima': mint, 'so-fuku': sora, 'so-fuku2': wakakusa, 'so-fuku3': yuyake, 'so-hat': hat, 'so-neck': neck, 'so-cuff': cuff, 'so-kaza': kaza, 'so-hoho': hoho, 'so-pera': pera, 'ky-nami': nami, 'ky-hinode': hinode, 'ky-take': take, 'va-tsu': ichigo, 'va-tsu2': miruku, **{f'tiny{k}': (lambda k=k: tiny(k)) for k in range(3)}}
    for n in D:
        if 'all' in names or n in names: D[n]()

DAT = (.5, .5)      # js/chara.js の SPOT.kuma.D
K.FIN = {**{n: (DAT, (.30, .27, .27)) for n in ('so-pera-k', 'cape-k', 'nightcape-k', 'mitt-red-k', 'mitt-sky-k', 'mitt-berry-k', 'mitt-nordic-k', 'mitt-cat-k', 'kt-nawa', 'kt-moko', 'kt-usagi', 'kt-yuki', 'kt-kaeru', 'kt-suni', 'ut-shima', 'ut-parka', 'ut-nawa', 'ut-yuki', 'ut-check', 'ut-cardi', 'ut-hoshi', 'pt-denim', 'pt-han', 'pt-cord', 'pt-check', 'pt-sweat', 'pt-shima')}, 'so-fuku': (DAT, (.24, .33, .47)), 'so-fuku2': (DAT, (.30, .36, .17)), 'so-fuku3': (DAT, (.29, .25, .44)), 'ky-nami': (DAT, (.17, .26, .42)), 'ky-hinode': (DAT, (.22, .22, .40)), 'ky-take': (DAT, (.27, .24, .15)), 'va-tsu': (DAT, (.46, .20, .24)), 'va-tsu2': (DAT, (.30, .17, .10)),
 **{n: (DAT, (.40, .27, .17)) for n in ('so-hat', 'so-neck', 'so-cuff', 'so-kaza', 'so-hoho', 'so-pera')}}
if __name__ == '__main__':
    if sys.argv[1:2] == ['post']: K.post(sys.argv[2:])
    else: A = sys.argv[1:]; sys.argv = sys.argv[:1]; draw(A)
