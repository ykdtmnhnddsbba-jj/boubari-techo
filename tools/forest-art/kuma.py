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
flip = lambda P: [(('c', 2 * CX - p[1], p[2]) if p[0] == 'c' else (2 * CX - p[0], p[1])) for p in P]

def draw(names):
    import bpy
    import lib as B
    from lib import ball, tube, lathe, mesh, obj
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
    SLV = [('c', 236, 336), (204, 342), (182, 357), ('c', 159, 372), (172, 402), ('c', 196, 434), (209, 404), ('c', 232, 372)]
    # ======== そらの冒険: つなぎ3着 ========
    def fuku(n, shirt, sline, main, seam, cuff, btn, badge):
        begin(); c = Cloth(shirt); [c.line([(100, y), (560, y)], sline, 6) for y in range(334, 520, 17)]; t = c.arr(); body = mask(TOR) & (YY > CHIN + 1); piece(body, t, 0, dome(CX, BR, 16), 6, 4)
        for q, S in ((-1, SLV), (1, flip(SLV))):      # そで。しまは、うでの向きに
            c = Cloth(shirt); [c.line([(CX + q * (60 + k * 17), 300 - 30), (CX + q * (60 + k * 17 - 0) + q * 60, 480)], sline, 6) for k in range(-2, 12)]; m = mask(S) & (YY > CHIN - 1); piece(m, c.arr(), 14, 12 * np.sqrt(np.clip(1 - (((XX - CX) * q - 122) / 60) ** 2, 0, 1)), 8, 4); piece(mask(band([(CX + q * 163, 370), (CX + q * 148, 402), (CX + q * 125, 435)], (12, 12)), raw=True), plain(cuff), 24, 5 * np.sin(YY * .1), 7, 3)
        for q in (-1, 1): piece(mask(band([(CX + q * 84, 340), (CX + q * 72, 372), (CX + q * 55, 408)], (25, 23)), raw=True) & (YY > CHIN + 1), main, 26, dome(CX, BR, 16), 6, 3)      # かたひも
        U = [('c', 187, 446), (228, 446), ('c', 257, 430), (261, 410), ('c', 264, 392), (320, 396), ('c', 376, 392), (379, 410), ('c', 383, 430), (412, 446), ('c', 453, 446), (452, 480), (444, 512), (434, 540), ('c', 427, 571), (384, 577), ('c', 338, 572), (338, 562), (320, 553), (302, 562), ('c', 302, 572), (256, 577), ('c', 213, 571), (206, 540), (196, 512), (188, 480)]
        m = mask(U); legs = 5 * np.clip((YY - 535) / 30, 0, 1) * np.sqrt(np.clip(1 - ((np.abs(XX - CX) - 62) / 52) ** 2, 0, 1)); D = dome(CX, 136, 24); piece(m, main, 20, D + legs, 8, 4)
        cr = lambda P, f=0: [(x, y, 32 + f + 24 * math.sqrt(max(.02, 1 - ((x - CX) / 136) ** 2))) for x, y in P]      # ぬい目
        def stitch(P):
            p = np.array(P, float); L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))]); f = lambda l: (np.interp(l, L, p[:, 0]), np.interp(l, L, p[:, 1])); [cord(cr([f(l), f(l + 5)]), 1.25, seam) for l in np.arange(2, L[-1] - 5, 9)]
        stitch([(272, 402), (320, 405), (368, 402)]); stitch([(269, 408), (264, 432)]); stitch([(371, 408), (376, 432)]); stitch([(320, 500), (320, 545)])
        for q in (-1, 1):
            piece(mask(band([(CX + q * 17, 566), (CX + q * 62, 572), (CX + q * 110, 565)], (18, 18)), raw=True), plain(cuff), 34, dome(CX + q * 62, 56, 12), 8, 3.5); stitch([(CX + q * 118, 470), (CX + q * 96, 492), (CX + q * 88, 500)])
            disc(CX + q * 55, 408, 60, 10, btn, 5, .3); [disc(CX + q * 55 + dx, 408 + dy, 65, 1.5, '#7a5a34', 1.2) for dx in (-3, 3) for dy in (-3, 3)]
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
        for q in (-1, 1): P = [('c', CX + q * 60, 300), (CX + q * 160, 276), (CX + q * 270, 274), (CX + q * 318, 296), (CX + q * 316, 336), (CX + q * 262, 372), (CX + q * 150, 380), ('c', CX + q * 60, 372)]; piece(mask(P), t, 0, 10 * np.sin(np.clip((YY - 270) / 110, 0, 1) * math.pi), 10, 6); [(ball(gloss('#7fb9e2', .4, .15), P3(CX + q * 236 + e * 9, 322 - e * 44, 30), (.14, .06, .44), (0, e * .18, 0)), ball(gloss('#fffdf6', .4, .2), P3(CX + q * 236 + e * 15, 322 - e * 74, 33), (.10, .06, .12))) for e in (-1, 1)]; ball(gloss('#f6cd5a', .3, .2), P3(CX + q * 236, 322, 40), .17)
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
    KSL = [('c', 244, 334), (206, 341), (180, 357), ('c', 153, 379), (158, 408), ('c', 172, 440), (172, 474), (182, 496), (204, 500), (220, 482), ('c', 232, 420)]
    def eri(col, haneri, date):
        top = lambda q, d=0: [(CX + q * (108 - d), 346), (CX + q * (70 - d * .6), 384), (CX + q * (28 - d * .3), 412), (CX - q * (26 + d * .2), 446)]
        for q, f in ((-1, 24), (1, 30)): clip = YY > CHIN + 1; piece(mask(band([(x - q * 7, y - 7) for x, y in top(q)], (15, 12)), raw=True) & clip, plain(haneri), f - 3, dome(CX, BR, 16), 4, 2.4); piece(mask(band([(x - q * 1, y - 1) for x, y in top(q)], (10, 8)), raw=True) & clip, plain(date), f - 1.5, dome(CX, BR, 16), 4, 2.2); piece(mask(band([(x + q * 5, y + 8) for x, y in top(q)], (21, 18)), raw=True) & clip, col, f, dome(CX, BR, 16), 5, 2.8)
    def sleeves(tex, lining):
        for q, S in ((-1, KSL), (1, flip(KSL))): u = (XX - CX) * q; piece(mask(S) & (YY > CHIN - 1), tex, 30, 1.8 * np.sin(u * .22 + YY * .03) * np.clip((YY - 440) / 40, 0, 1) + 14 * np.sqrt(np.clip(1 - ((u - 120) / 62) ** 2, 0, 1)), 9, 4.5, ink=.6); piece(mask(band([(CX + q * 169, 379), (CX + q * 163, 408), (CX + q * 149, 441)], (9, 9)), raw=True), plain(lining), 28, 8 * np.sqrt(np.clip(1 - ((u - 120) / 62) ** 2, 0, 1)), 6, 2.2)
    KB = [('c', 197, 336), ('c', 443, 336), (446, 400), (453, 440), (454, 480), (446, 520), ('c', 436, 574), (380, 582), (320, 584), (260, 582), ('c', 204, 574), (194, 520), (186, 480), (187, 440), (194, 400)]
    def sash(tex, y0=452, y1=488): yy = lambda y: y + 9 * np.sqrt(np.clip(1 - ((XX - CX) / BR) ** 2, 0, 1)); piece((np.abs(XX - CX) < 131) & (YY > yy(y0)) & (YY < yy(y1)), tex, 20, dome(CX, BR, 18), 6, 3, .45)
    def nami():      # 青海波
        begin(); c = Cloth('#f4f8fb'); r = 17
        for j in range(-2, 95):
            for i in range(-2, 26): x, y = i * 2 * r + (j % 2) * r - O, j * r * .5 - O; [c.dot(x, y, r * k, col) for k, col in ((1, '#3f74b4'), (.86, '#eef6fc'), (.66, '#5f97cf'), (.46, '#eef6fc'), (.25, '#5f97cf'))]
        tex = c.arr((CX, 150)); m = mask(KB) & OPEN & (YY > CHIN + 1); lap = 4 * np.clip((XX - (CX - 36)) / 4, 0, 1) * (YY > 480); piece(m, tex, 0, dome(CX, BR, 16) + lap, 8, 4); piece(m & (YY > 566 + 9 * np.sqrt(np.clip(1 - ((XX - CX) / 122) ** 2, 0, 1))), plain('#f2b85c'), 3, dome(CX, BR, 16) + lap, 5, 2)
        eri(Cloth('#2f5c98').arr(), '#fffdf6', '#f2b85c'); o = Cloth('#f2b85c', '#e3a043', 450, 500); o.shippo(10, '#fde7b4', 1.5); sash(o.arr((CX, BR))); twist([(x, 471 + 9 * math.sqrt(max(0, 1 - ((x - CX) / BR) ** 2)), 32 + 16 * math.sqrt(max(0, 1 - ((x - CX) / BR) ** 2))) for x in np.linspace(CX - 126, CX + 126, 40)], 3.8, '#3f8f86', '#bfe3d6', 0); disc(CX, 480, 58, 13, '#fffdf6', 6); disc(CX, 480, 63, 6, '#3f74b4', 4); sleeves(tex, '#f2b85c'); end('ky-nami')
    def hakama(n, tex, col, hak, himo, himo2, lining, date, deco=None):
        begin(); m = mask(KB) & OPEN & (YY > CHIN + 1) & (YY < 500); piece(m, tex, 0, dome(CX, BR, 16), 7, 4); eri(col, '#fffdf6', date)
        H = mask([('c', 187, 456), ('c', 453, 456), (454, 500), ('c', 452, 576), (386, 585), (320, 587), (254, 585), ('c', 188, 576), (186, 500)]); u = (XX - CX) / 22.; k = np.abs(u); pl = k - np.floor(k); yy = lambda y: y + 9 * np.sqrt(np.clip(1 - ((XX - CX) / BR) ** 2, 0, 1)); piece(H & (YY > yy(456)), hak * (1 - .22 * (pl > .90))[..., None], 20, dome(CX, 138, 16) + 5.5 * (1 - pl) * np.clip((YY - 462) / 30, .2, 1), 7, 3)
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
    D = {'so-fuku': sora, 'so-fuku2': wakakusa, 'so-fuku3': yuyake, 'so-hat': hat, 'so-neck': neck, 'so-cuff': cuff, 'so-kaza': kaza, 'so-hoho': hoho, 'so-pera': pera, 'ky-nami': nami, 'ky-hinode': hinode, 'ky-take': take, 'va-tsu': ichigo, 'va-tsu2': miruku, **{f'tiny{k}': (lambda k=k: tiny(k)) for k in range(3)}}
    for n in D:
        if 'all' in names or n in names: D[n]()

DAT = (.5, .5)      # js/chara.js の SPOT.kuma.D
K.FIN = {'so-fuku': (DAT, (.24, .33, .47)), 'so-fuku2': (DAT, (.30, .36, .17)), 'so-fuku3': (DAT, (.29, .25, .44)), 'ky-nami': (DAT, (.17, .26, .42)), 'ky-hinode': (DAT, (.22, .22, .40)), 'ky-take': (DAT, (.27, .24, .15)), 'va-tsu': (DAT, (.46, .20, .24)), 'va-tsu2': (DAT, (.30, .17, .10)),
 **{n: (DAT, (.40, .27, .17)) for n in ('so-hat', 'so-neck', 'so-cuff', 'so-kaza', 'so-hoho', 'so-pera')}}
if __name__ == '__main__':
    if sys.argv[1:2] == ['post']: K.post(sys.argv[2:])
    else: A = sys.argv[1:]; sys.argv = sys.argv[:1]; draw(A)
