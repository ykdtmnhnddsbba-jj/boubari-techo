# 18章の「スウェーデンドール」のできあがり。 ART_S=48 python3 doll18.py ../../img/doll18.webp 1000
# js/ch18.js の図と同じ 30目・45だんを、1目ずつならべる。長さは cm（10cmで20目・27だん）。綿の丸みと、首・うで・足をぬった線は、つつの1周の長さをかえずに計算する
import sys
from trophy5 import *
import trophy5, lib
from lib import *
SW, RH, P2 = .5, 10 / 27, math.pi * 2
sm = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(max(0, min(1, (v - a) / (b - a))))
def lerpk(K, v):
    for (a, p), (b, q) in zip(K, K[1:]):
        if v <= b: return p + (q - p) * sm(a, b, v)
    return K[-1][1]
cnt = lambda n: {40: 24, 41: 24, 42: 18, 43: 18, 44: 12, 45: 6}.get(n, 30)
colr = lambda n: 0 if n <= 4 else 1 if n <= 14 else (0 if (n - 15) // 2 % 2 else 2) if n <= 26 else 3 if n <= 34 else 0
# だんごとの、つつの太さ（1＝編んだままの、まわり15cm）。首はしぼる、頭とおなかは綿でのびる、ぼうしは目の数でへる
RAD = [(0, .7), (1.2, .85), (4, .9), (9, .84), (14.5, .97), (20, 1.0), (23.5, .94), (25.6, .70), (26.4, .58), (27.4, .80), (29.5, 1.1), (32, 1.19), (35, 1.15), (37, 1.1), (39, 1.0), (41, .81), (43, .57), (44.3, .34), (45, .14)]
rad = lambda r: lerpk(RAD, r)
def arc(lobes, s):
    """たいらなつつを、線で分けて、それぞれをふくらませた形。lobes＝目の数（手前の半分）。s＝手前の右はしから何目か（0〜15）。(横, 奥行き)"""
    x = -sum(lobes) * SW * 2 / math.pi / 2; a = 0
    for q in lobes:
        w = q * SW * 2 / math.pi
        if s <= a + q or q is lobes[-1] and a + q >= 14.99: t = (s - a) / q * math.pi; return x + w / 2 * (1 - math.cos(t)), w / 2 * math.sin(t)
        x += w; a += q
ZR = [0.]
for i in range(450): r = i / 10; dr = (rad(r + .1) - rad(r)) * 15 / P2; ZR.append(ZR[-1] + math.sqrt(max(.0006, (RH / 10) ** 2 - dr * dr * .9)))
def zz(r): r = max(0, min(44.99, r)) * 10; i = int(r); return ZR[i] + (ZR[i + 1] - ZR[i]) * (r - i)
def surf(s, r):
    s = s % 30; back = s > 15; q = 30 - s if back else s
    x, y = arc([15], q); leg = 1 - sm(11.4, 14.4, r); arm = sm(15.6, 17.6, r) * (1 - sm(22.6, 24.2, r))
    for w, L in ((leg, [7.5, 7.5]), (arm, [3, 9, 3])):
        if w > 0: a, b = arc(L, q); x += (a - x) * w; y += (b - y) * w
    k = rad(r); y *= .9 + .1 * leg
    # 足は、1本ずつ細くする
    c = math.copysign(7.5 * SW / math.pi, x); x = (c * .93 + math.copysign(.17 * (1 - r / 14), c) + (x - c) * k) * leg + x * k * (1 - leg); y *= k
    top = sm(39, 45, r); return Vector((x + .5 * top ** 1.6, (y if back else -y), zz(r) - .22 * top ** 3))
def nrm(s, r):
    a = surf(s + .15, r) - surf(s - .15, r); b = surf(s, min(44.9, r + .15)) - surf(s, max(0, r - .15)); n = a.cross(b)
    return n.normalized() if n.length > 1e-9 else Vector((0, 0, 1))
def ply(legs, m, N=15, R=11):
    """よった毛糸のすじがある、V の半分ずつ。legs=[(下, 上, 外向き, 太さ, 色)]"""
    vs, fs, mi = [], [], []; th = np.arange(N) / N * P2; t = np.linspace(0, 1, R)
    for a, b, n, rr, k in legs:
        d = b - a; L = d.length; d = d / L; e = (n - d * n.dot(d)).normalized(); f = d.cross(e); o = len(vs) * N * R
        pr = np.sin(math.pi * np.clip(t * .94 + .03, 0, 1)) ** .5; g = 1 + .12 * np.cos(3 * th[None] - (t[:, None] * L / rr) * 1.15)
        rad_ = rr * pr[:, None] * g; bow = np.sin(math.pi * t) * rr * .35
        A, D, Eo, F = (np.array(v) for v in (a, d, e, f)); c = A + np.outer(t * L, D) + np.outer(bow, Eo)
        vs.append((c[:, None] + rad_[..., None] * (np.cos(th)[None, :, None] * Eo + np.sin(th)[None, :, None] * F)).reshape(-1, 3))
        for j in range(R - 1):
            for i in range(N): fs.append((o + j * N + i, o + j * N + (i + 1) % N, o + (j + 1) * N + (i + 1) % N, o + (j + 1) * N + i))
        mi += [k] * ((R - 1) * N)
    d = bpy.data.meshes.new('ply'); d.from_pydata(np.concatenate(vs).tolist(), [], fs); [d.materials.append(x) for x in m]; d.polygons.foreach_set('material_index', mi); d.polygons.foreach_set('use_smooth', [True] * len(fs)); d.update(); return obj(d)
def hairs(L, m, r=.006):
    """細い毛を、1つにまとめる。L=[点のならび]"""
    c = bpy.data.curves.new('h', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 1
    for p in L:
        s = c.splines.new('POLY'); s.points.add(len(p) - 1); s.points.foreach_set('co', [x for q in p for x in (*q, 1)]); s.points.foreach_set('radius', [1 - .6 * i / (len(p) - 1) for i in range(len(p))])
    c.materials.append(m); return add(bpy.data.objects.new('h', c))
def strand(pts, r, m, tw=9):
    """よった毛糸1本。2本をねじる"""
    P = [Vector(p) for p in pts]; n = len(P)
    for h in (0, math.pi):
        Q = []
        for i, p in enumerate(P):
            d = (P[min(n - 1, i + 1)] - P[max(0, i - 1)]).normalized(); e = d.cross(Vector((.13, 1, .07))).normalized(); f = d.cross(e); a = i / n * tw * P2 + h; Q.append(p + (e * math.cos(a) + f * math.sin(a)) * r * .5)
        tube(Q, r * .66, m, res=2)
def body(M, F):
    legs, fz = [], []
    for n in range(1, 46):
        c = cnt(n); r = n - .5; rib = n in (36, 37, 38)
        for i in range(c):
            s = (i + .5) / c * 30; h = 15 / c; p = surf(s, r); N = nrm(s, r)
            pur = rib and i % 5 in (3, 4); k = colr(n)
            if pur:                                         # 裏目。よこ向きの山を2つ
                for q in (-.22, .25): a, b = surf(s - h * .95, r + q), surf(s + h * .95, r + q); legs.append((a - N * .07, b - N * .07, N, .1, k))
            else:
                lo, up = max(.02, r - .62), min(44.95, r + .62)
                for g in (-1, 1): legs.append((surf(s + g * h * .16, lo) - N * .02, surf(s + g * h * .62, up) - N * .02 + N * .02, N, .118 * (.72 + .28 * c / 30), k))
            if True:
                a = p + N * .08; d = (N + Vector([random.gauss(0, .9) for _ in range(3)])).normalized(); fz.append((k, [a, a + d * .06, a + d * .1 + Vector((random.gauss(0, .04), 0, random.gauss(0, .04)))]))
    ply(legs, M); [hairs([p for q, p in fz if q == k], F[k], .0045) for k in range(4)]
    # 編み目の下の地
    for k in range(4):
        vs, fs = [], []
        for n in range(1, 46):
            if colr(n) != k: continue
            o = len(vs)
            for r in (n - 1.02, n + .02): vs += [tuple(surf(i * .5, r) - nrm(i * .5, r) * .1) for i in range(60)]
            fs += [(o + i, o + (i + 1) % 60, o + 60 + (i + 1) % 60, o + 60 + i) for i in range(60) if n > 11 or i not in (14, 15, 44, 45)]
        obj(mesh(vs, fs, M[k], True))
def braid(p, m, tie, l=3.3, s=1):
    """三つ編み。6本取り。p＝ぼうしのふちの下"""
    p = Vector(p); n = 70; c = lambda t: p + Vector((s * (.42 * math.sin(t * 1.9)), -.28 * math.sin(math.pi * t * .8), -l * t))
    for j in range(3):
        for q in (-1, 1):
            f = j * P2 / 3; strand([c(t) + Vector((.2 * math.sin(t * 15 + f) + .055 * q, -.13 * math.sin(2 * (t * 15 + f)) - .05 * q, .03 * q)) for t in np.linspace(0, 1, n)], .105, m, 13)
    e = c(1); tube([e + Vector((.17 * math.cos(a), .15 * math.sin(a), z)) for z in (.07, 0, -.07) for a in np.linspace(0, P2, 16)], .06, tie)
    for g in (-1, 1): strand([e + Vector((g * (.12 + .36 * math.sin(math.pi * t)), -.2, .02 + g * .02 + .27 * math.sin(P2 * t))) for t in np.linspace(0, 1, 24)], .055, tie, 5); strand([e + Vector((g * (.05 + .2 * t), -.2 - .03 * t, -.42 * t)) for t in np.linspace(0, 1, 12)], .05, tie, 3)
    for i in range(16): a = i * 2.4; q = .16 * math.sqrt(i / 16); strand([e + Vector((q * math.cos(a) * (1 + t), q * math.sin(a) * (1 + t) * .8, -.05 - .5 * t)) for t in np.linspace(0, 1, 9)], .05, m, 2)
def pom(p, R, c, f):
    p = Vector(p); ball(yarn(c), p, R * .62); L = []
    for i in range(1500):
        q = 1 - 2 * (i + .5) / 1500; k = math.sqrt(1 - q * q); d = (Vector((k * math.cos(i * 2.39996), k * math.sin(i * 2.39996), q)) + Vector([random.gauss(0, .1) for _ in range(3)])).normalized(); l = R * random.uniform(.9, 1.04); L.append([p + d * R * .4, p + d * l * .8, p + d * l])
    hairs(L, yarn(c), .042); hairs([[a[1], a[2] + (a[2] - p) * .06] for a in L[::2]], f, .008)
def button(p, n, R=.36, c='#3a2a26', t='#fff3dc'):
    q = n.to_track_quat('Z', 'X'); m = mat(c, None, .22); o = lathe([(0, .02), (R * .62, .02), (R * .74, .085), (R * .92, .09), (R, .02), (R * .96, -.05), (0, -.05)], m, n=48); o.location = p; o.rotation_euler = q.to_euler()
    H = [q @ Vector((x * R * .27, y * R * .27, .035)) + p for x, y in ((-1, -1), (1, 1), (-1, 1), (1, -1))]; [ball(mat('#1c1210', None, .6), h, .055) for h in H]
    for a, b in ((H[0], H[1]), (H[2], H[3])): tube([a, (a + b) / 2 + n * .035, b], .035, yarn(t))
def on(s, r, d=.12): return surf(s, r) + nrm(s, r) * d
def doll():
    cs = ['#c23f42', '#5c88bf', '#fbf1da', '#fbd9bb']; M = [yarn(c) for c in cs]; F = [mat(c, None, 1, sheen=.5) for c in ('#dd7f7c', '#9dbce2', '#fffaf0', '#ffeede')]
    body(M, F); hair = yarn('#a9683a', '#c07f4a'); red = M[0]; mus = yarn('#efb23f')
    # 足の先のとじ目の内がわ
    for g in (-1, 1): ball(M[0], (g * 1.27, 0, .2), (.62, .66, .14))
    # かお：ボタンの目は31だんめ。まん中の3目をあける。ほっぺと口
    for g in (-1, 1): s = 7.5 + g * 2.55; button(on(s, 30.6, .13), nrm(s, 30.6))
    for g in (-1, 1):
        for j in range(3): a = 7.5 + g * 3.9 + (j - 1) * .5; strand([on(a + .1, 28.9 + .12 * abs(j - 1), .16), on(a, 29.35, .2), on(a - .1, 29.8 - .12 * abs(j - 1), .16)], .065, yarn('#f29a94'), 2)
    strand([on(7.5 + x, 28.95 + .75 * x * x, .17) for x in np.linspace(-.85, .85, 16)], .06, yarn('#b8433f'), 5)
    # 前がみ：ぼうしのふちの下から、左右にわける
    for i in range(20):
        s0 = 2.7 + i * .5; e = (s0 - 5.9) * .3; l = 1.9 - .16 * math.cos(i * 2.1) + .3 * abs(e) - .5 * math.exp(-e * e * 9)
        strand([on(s0 + e * t * t * 1.7, 35.6 - l * t, .13 + .05 * (i % 2) + .12 * math.sin(math.pi * t)) for t in np.linspace(0, 1, 14)], .1, hair, 4)
    for g in (-1, 1):
        s = 7.5 + g * 6.1; p = on(s, 34.2, .2); braid(p, hair, mus, 3.5, g)
        for i in range(5): strand([on(7.5 + g * (4.6 + i * .5), 35.4, .14), on(7.5 + g * (5.2 + i * .28), 34.6, .26), p + Vector((0, -.05 * i, -.15))], .085, hair, 3)
    pom(surf(0, 44.9) + Vector((.1, -.05, .45)), .98, '#fff4dc', F[2])
def show(out, px):
    light(.6, 3.0); doll(); lib.sun((-.7, .5, -.35), .9, '#dfeaff', 30)
    camera((0, -60, 13.55), (0, 0, 8.55), 50, ortho=19.6); lib.sc.camera.data.clip_end = 200; render('doll18', round(px * .62), px, True)
    i = Image.open(f'{lib.OUT}/doll18.png').convert('RGBA'); i.crop(i.getchannel('A').point(lambda v: 255 * (v > 40)).getbbox()).save(out, **({'quality': 86, 'method': 6} if out.endswith('webp') else {})); print('OK', out)
if __name__ == '__main__': show(sys.argv[1], int(sys.argv[2]))
