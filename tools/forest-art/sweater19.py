# 19章の「雪の子セーター」のできあがり（オコジョのぬいぐるみに着せたところ）。 ART_S=48 python3 sweater19.py ../../img/sweater19.webp 1000
# js/ch19.js の図と同じ目数・だん数を、1目ずつならべる。身ごろ48目・26だん（輪）、前とうしろ24目・16だん、えり36目・5だん、そで24→16目・18だんを2本。長さは cm（10cmで20目・27だん）
import sys
from doll18 import *
import lib
FU, FD, UP = 24, 26, 42
A, B = 4.75, 3.1
def zr(r): return r * RH if r <= FD else FD * RH + 5.15 * math.sin(min(1, (r - FD) / 16) * 1.32) / math.sin(1.32)
def body(s, r):
    """s＝0〜24が前（左から右へ）、24〜48がうしろ"""
    s %= 48; back = s > 24; q = 48 - s if back else s; t = q / 24 * math.pi; e = max(0, (r - FD) / 16)
    hem = 1 - .1 * sm(5.5, 0, r) if r < 5.5 else 1
    d = B * (1 - e ** 2.6 * .93); a = A * (1 + .02 * e); puff = .97 + .09 * math.sin(math.pi * min(1, r / 28))
    x = -math.copysign(abs(math.cos(t)) ** .88, math.cos(t)) * a * puff * hem; y = d * math.sin(t) ** .9 * puff * hem
    # 肩は、そでの方が少し下がる
    return Vector((x, y if back else -y, zr(r) - .55 * e ** 2 * (x / A) ** 2))
def arm(g):
    """g＝-1（絵の左）か 1。u＝0〜24。わきの下から、前を上がって、肩、うしろを下りる。q＝そでのだん"""
    ax = Vector((g * .74, -.1, -.68)).normalized(); up = Vector((g * .68, 0, .74)).normalized(); fr = Vector((0, -1, 0)); P0 = Vector((g * (A - .15), 0, zr(34) - .55))
    def edge(u):
        u %= 24; f = u <= 12; r = FD + (u if f else 24 - u) / 12 * 15.9; p = body((.02 if g < 0 else 23.98) if f else (47.98 if g < 0 else 24.02), r); p.y += (-.16 if f else .16); return p
    def f(u, q):
        w = lerpk([(0, 24), (3, 24), (13, 16.6), (14, 16), (18, 15.6)], q) * SW / P2 * 1.06; a = u / 24 * P2; c = P0 + ax * (q * RH); t = c + (-up * math.cos(a) + fr * math.sin(a)) * w
        k = sm(0, 6, q); return edge(u).lerp(t, k)
    return f
def neck(u, q):
    """u＝0〜36。うしろ14目、左の横7目、前8目、右の横7目"""
    u %= 36
    if u <= 14: p = body(43 - u, 42)                          # うしろ。絵の左から右へ見て、右へもどる向き
    elif u <= 21: k = (u - 14) / 7; p = body(5 + 3 * k, 42 - 9.8 * k)
    elif u <= 29: p = body(8 + (u - 21), 32.2)
    else: k = (u - 29) / 7; p = body(16 + 3 * k, 32.2 + 9.8 * k)
    a = math.atan2(p.y - .1, p.x); e = Vector((2.75 * math.cos(a), .1 + 2.35 * math.sin(a), zr(42) + .1 + 1.05 * math.sin(a) + .55)); k = q / 5
    out = Vector((math.cos(a), math.sin(a), .35)) * (.35 * math.sin(math.pi * min(1, k * 1.1)))
    return p.lerp(e, .85 * k) + out
def norm(f, s, r, c, lo, hi):
    a = f(s + .2, r) - f(s - .2, r); b = f(s, min(hi, r + .3)) - f(s, max(lo, r - .3)); n = a.cross(b); n = n.normalized() if n.length > 1e-9 else Vector((0, -1, 0)); return n if n.dot(f(s, r) - c(r)) > 0 else -n
def cloth(f, rows, wrap, c, legs, fz, lo, hi, K=1.0):
    """rows＝[(だん, [(まん中の場所, はば, 色, 裏目か), …]), …]"""
    for n, cells in rows:
        r = n - .5
        for s, h, k, pur in cells:
            p = f(s, r); N = norm(f, s, r, c, lo, hi)
            if pur:
                for q in (-.22, .25): legs.append((f(s - h * .95, r + q) - N * .07, f(s + h * .95, r + q) - N * .07, N, .1 * K, k))
            else:
                a, b = max(lo + .02, r - .62), min(hi - .02, r + .62)
                for g in (-1, 1): legs.append((f(s + g * h * .16, a) - N * .02, f(s + g * h * .62, b), N, .122 * K * min(1, .5 + .5 * h), k))
            a = p + N * .08
            for _ in range(2): d = (N + Vector([random.gauss(0, .9) for _ in range(3)])).normalized(); fz.append((k, [a, a + d * .06, a + d * .1 + Vector((random.gauss(0, .04), 0, random.gauss(0, .04)))]))
def under(f, rng, r0, r1, m, c, lo, hi, inn=.12):
    """編み目の下の地"""
    vs, fs = [], []; R = np.arange(r0, r1 + .01, .5); n = len(rng)
    for r in R: vs += [tuple(f(s, r) - norm(f, s, max(lo, min(hi, r)), c, lo, hi) * inn) for s in rng]
    for j in range(len(R) - 1): fs += [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for i in range(n - 1)]
    obj(mesh(vs, fs, m, True))
def dots(n, i): return {10: 0, 14: 2, 18: 0, 22: 2}.get(n, 9) == i % 4
def sweater(cols=('#3f9d99', '#fbf1da')):
    M = [yarn(c) for c in cols]; F = [mat(c, None, 1, sheen=.5) for c in ('#86cbc6', '#fffaf0')]; legs, fz = [], []; mid = lambda r: Vector((0, 0, zr(r) - .8 * max(0, (r - 30) / 12)))
    fb = lambda s, r: body(s, r)
    cloth(fb, [(n, [(i + .5, 1, 1 if n <= 6 or dots(n, i) else 0, n <= 6 and i % 4 > 1) for i in range(48)]) for n in range(1, 27)], 1, mid, legs, fz, 0, 42)
    front = lambda n: range(24) if n <= 32 else [i for i in range(24) if not (8 - w(n) <= i < 16 + w(n))]      # n＝27〜42。まん中8目を伏せて、2だんごとに1目を3回
    w = lambda n: 0 if n < 35 else 1 if n < 37 else 2 if n < 39 else 3
    cloth(fb, [(n, [(i + .5, 1, 0, 0) for i in front(n)]) for n in range(27, 43)], 0, mid, legs, fz, 0, 42)
    cloth(fb, [(n, [(24 + i + .5, 1, 0, 0) for i in range(24)]) for n in range(27, 43)], 0, mid, legs, fz, 0, 42)
    under(fb, np.linspace(0, 48, 97), 0, 6, M[1], mid, 0, 42); under(fb, np.linspace(0, 48, 97), 6, 26, M[0], mid, 0, 42)
    for a, b, t in ((0, 24, 32), (24, 48, 42), (0, 5.2, 42), (18.8, 24, 42)): under(fb, np.linspace(a, b, 49), 26, t, M[0], mid, 0, 42)
    for g in (-1, 1):
        f = arm(g); cen = lambda q, f=f: (f(0, q) + f(12, q)) / 2; cnt = lambda q: 24 if q < 4 else 22 if q < 7 else 20 if q < 10 else 18 if q < 13 else 16
        cloth(f, [(q, [((i + .5) * 24 / cnt(q), 24 / cnt(q), 1 if q >= 14 else 0, q >= 15 and i % 4 > 1) for i in range(cnt(q))]) for q in range(1, 19)], 1, cen, legs, fz, 0, 18)
        under(f, np.linspace(0, 24, 49), 0, 13, M[0], cen, 0, 18); under(f, np.linspace(0, 24, 49), 13, 18, M[1], cen, 0, 18)
    nc = lambda q: Vector((0, .1, zr(42) - 1.2 + q * .1))
    cloth(neck, [(q, [(i + .5, 1, 1, q >= 2 and i % 4 > 1) for i in range(36)]) for q in range(1, 6)], 1, nc, legs, fz, 0, 5, .95); under(neck, np.linspace(0, 36, 73), 0, 5, M[1], nc, 0, 5, .08)
    ply(legs, M); [hairs([p for q, p in fz if q == k], F[k], .0045) for k in range(2)]
def fur(L, m, n, l=.32, r=.011, keep=lambda p: True):
    """ぬいぐるみの毛。L=[(まん中, (横, 奥, たて))]"""
    H = []; tot = sum(s[0] * s[2] for _, s in L)
    for c, s in L:
        k = int(n * s[0] * s[2] / tot); c = Vector(c)
        for i in range(k):
            q = 1 - 2 * (i + .5) / k; w = math.sqrt(1 - q * q); d = Vector((w * math.cos(i * 2.39996), w * math.sin(i * 2.39996), q)); p = c + Vector((d.x * s[0], d.y * s[1], d.z * s[2])); N = Vector((d.x / s[0], d.y / s[1], d.z / s[2])).normalized()
            if d.y > .55 or not keep(p): continue
            e = (N + Vector([random.gauss(0, .5) for _ in range(3)])).normalized(); H.append([p - N * .03, p + e * l * .55, p + e * l + Vector((0, 0, -l * .25))])
    hairs(H, m, r)
def kid():
    """まっ白なオコジョの子"""
    w = mat('#fffdf8', '#f3efe9', .95, 6, .25, sheen=.5, emit=.05); fm = mat('#ffffff', None, 1, sheen=.6, emit=.05); pk = mat('#f4b3b2', None, .9, sheen=.4); bk = mat('#2a2126', None, .18); bt = mat('#3a3036', '#241d22', .95, 6, .3, sheen=.5)
    hc = Vector((0, -.35, zr(42) + 3.75)); hs = (5.0, 4.2, 4.15); P = [(hc, hs)]; ball(w, hc, hs)
    for g in (-1, 1):
        e = hc + Vector((g * 3.4, .5, 3.05)); ball(w, e, (1.35, .8, 1.35)); ball(pk, e + Vector((0, -.55, -.05)), (.8, .4, .82)); P.append((e, (1.35, .8, 1.35)))
        f = arm(g); a, b = (f(0, 18) + f(12, 18)) / 2, (f(0, 14) + f(12, 14)) / 2; p = a + (a - b).normalized() * .5; ball(w, p, (1.2, 1.2, 1.2)); P.append((p, (1.2, 1.2, 1.2)))
        q = Vector((g * 2.1, -1.0, -.75)); ball(w, q, (1.75, 2.1, 1.25)); P.append((q, (1.75, 2.1, 1.25)))
        for i in (-1, 0, 1): ball(pk, q + Vector((i * .62, -2.03 + .1 * abs(i), .2 - .16 * abs(i))), (.23, .12, .25))
    ball(w, (0, 0, .7), (4.0, 2.6, 1.6)); ball(w, (0, 0, zr(42) + .3), (2.5, 2.1, 1.8))
    # しっぽ。先だけ黒い
    T = [Vector((3.2 + 4.3 * math.sin(t * 1.5), 1.6, .3 + 7.2 * t ** 1.5 - 1.1 * math.sin(t * math.pi))) for t in np.linspace(0, 1, 15)]
    for i, p in enumerate(T): r = .95 + .28 * math.sin(i / 14 * math.pi); ball(w if i < 10 else bt, p, r)
    fur([(p, (1.15,) * 3) for p in T[:10]], fm, 5000); fur([(p, (1.05,) * 3) for p in T[10:]], mat('#4a3d44', None, 1, sheen=.5), 3500)
    mz = hc + Vector((0, -3.65, -1.35)); ms = (1.75, 1.1, 1.2); ball(w, mz, ms); P.append((mz, ms))
    face = lambda p: not any((p - q).length < d for q, d in marks); marks = []
    for g in (-1, 1):
        e = hc + Vector((g * 2.0, -3.8, -.3)); ball(bk, e, (.56, .34, .68)); ball(mat('#ffffff', None, .3, emit=1.2), e + Vector((.16, -.29, .22)), .15); marks.append((e, .72))
        c = hc + Vector((g * 3.05, -3.2, -1.5)); ball(mat('#f9c3bf', None, 1, sheen=.4), c, (.72, .2, .46), (0, 0, g * .7)); marks.append((c, .62))
    n = mz + Vector((0, -1.05, .45)); ball(mat('#d98186', None, .4), n, (.42, .25, .3)); marks.append((n, .45))
    for g in (-1, 1): tube([n + Vector((g * .72 * t, -.12 + .1 * t, -.3 - .4 * math.sin(math.pi * (.12 + .68 * t)))) for t in np.linspace(0, 1, 14)], .07, bk)
    marks.append((n + Vector((0, .1, -.6)), .85)); fur(P, fm, 26000, .3, .011, face)
def all_(): sweater(); kid()
def show(out, px):
    light(.62, 2.9); all_(); lib.sun((-.7, .5, -.35), .9, '#dfeaff', 30)
    camera((0, -60, 12.5), (.6, 0, 11.3), 50, ortho=28); lib.sc.camera.data.clip_end = 200; render('sweater19', round(px * .86), px, True)
    i = Image.open(f'{lib.OUT}/sweater19.png').convert('RGBA'); i.crop(i.getchannel('A').point(lambda v: 255 * (v > 40)).getbbox()).save(out, **({'quality': 86, 'method': 6} if out.endswith('webp') else {})); print('OK', out)
if __name__ == '__main__': show(sys.argv[1], int(sys.argv[2]))
