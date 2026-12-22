# 描いた絵の仕上げ。水彩の人物になじむように筆あとをつけ、光の帯をたし、軽い WebP にする。 python3 post.py [名前…]
import os, sys
import numpy as np
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.environ.get('ART_OUT', '/tmp/forest-out'); DST = os.path.join(HERE, '../../img/ui'); os.makedirs(DST, exist_ok=True)
def boxm(a, r):
    k = 2 * r + 1; p = np.pad(a, ((r + 1, r), (r + 1, r)) + ((0, 0),) * (a.ndim - 2), 'edge').cumsum(0, dtype='f8').cumsum(1); return ((p[k:, k:] - p[:-k, k:] - p[k:, :-k] + p[:-k, :-k]) / k / k).astype('f4')
def brush(a, r=2):
    """Kuwahara フィルター。4方向のうち、いちばん平らな所の色をとる"""
    g = a[..., :3].mean(-1); m = boxm(a, r); v = boxm(g * g, r) - boxm(g, r) ** 2; best = None
    for dy, dx in ((-r, -r), (-r, r), (r, -r), (r, r)):
        M = np.roll(m, (dy, dx), (0, 1)); V = np.roll(v, (dy, dx), (0, 1))
        if best is None: best, bv = M.copy(), V.copy()
        else: k = V < bv; best[k] = M[k]; bv = np.minimum(bv, V)
    return best
def bloom(a, s=.18, t=.72):
    h, w = a.shape[:2]; b = Image.fromarray((np.clip((a - t) / (1 - t), 0, 1) * 255).astype('u1')).resize((w // 4, h // 4)).filter(ImageFilter.GaussianBlur(w / 160)).resize((w, h), 2); return 1 - (1 - a) * (1 - np.asarray(b, 'f4') / 255 * s)
def rays(a, o, n, s, seed=2):
    """木のあいだからさす光"""
    h, w = a.shape[:2]; y, x = np.mgrid[0:h // 2, 0:w // 2] * 2.0; t = np.arctan2(x - o[0] * w, y - o[1] * h); g = np.random.default_rng(seed); v = 0
    for _ in range(n): c = g.uniform(-.2, .95); v = v + g.uniform(.4, 1) * np.exp(-((t - c) / g.uniform(.012, .045)) ** 2)
    v = v * np.clip(1 - (y - o[1] * h) / h * .85, 0, 1) ** 1.2 * s; v = np.asarray(Image.fromarray((np.clip(v, 0, 1) * 255).astype('u1')).filter(ImageFilter.GaussianBlur(4)).resize((w, h), 2), 'f4')[..., None] / 255
    return 1 - (1 - a) * (1 - v * np.array([1, .95, .72], 'f4'))
def save(a, n, q, size=None):
    i = Image.fromarray((np.clip(a, 0, 1) * 255).astype('u1')) if isinstance(a, np.ndarray) else a
    if size: i = i.resize(size, Image.LANCZOS)
    i.save(f'{DST}/{n}.webp', quality=q, method=6); print(n, i.size, os.path.getsize(f'{DST}/{n}.webp') // 1024, 'KB')
def load(n, m='RGB'): return np.asarray(Image.open(f'{SRC}/{n}.png').convert(m), 'f4') / 255
def premul(n, r):
    a = load(n, 'RGBA').copy(); a[..., :3] *= a[..., 3:]; b = brush(a, r); b[..., :3] /= np.maximum(b[..., 3:], 1e-3); return b
def pale(i):
    """字が読みやすいように、吹き出しの地を明るくする"""
    a = np.asarray(i, 'f4').copy(); a[..., :3] = 255 - (255 - a[..., :3]) * .66; return Image.fromarray(a.astype('u1'))
SPR = {'sign': 900, 'sprig': 260, 'stop1': 300, 'stop2': 300, 'stop3': 300, 'stop4': 300, 'stop5': 300, 'peg': 60, 'bead-on': 64, 'bead-off': 64, 'medal': 130, 'medal-ok': 130, 'tail-cream': 90, 'tail-mint': 90}
def one(n):
    if n == 'hero-back': a = load(n); save(bloom(rays(brush(a, 2) * .75 + a * .25, (.12, -.35), 9, .34), .22), n, 80)
    elif n == 'hero-front': save(premul(n, 1), n, 80)
    elif n == 'woods': a = load(n); a = rays(brush(a, 3), (.1, -.2), 8, .22, 5); save(a * np.array([.86, .92, .9], 'f4'), n, 68, (720, 1280))
    elif n == 'trail': a = load(n); save(bloom(brush(a, 2) * .8 + a * .2, .1), n, 72, (800, 1511))
    elif n in SPR:
        i = Image.open(f'{SRC}/{n}.png'); b = i.getchannel('A').point(lambda v: 255 * (v > 6)).getbbox()
        if n.startswith('stop'): k = max(b[2] - b[0], b[3] - b[1]) + 8; x = (b[0] + b[2] - k) // 2; b = (x, b[3] + 4 - k, x + k, b[3] + 4)
        i = pale(i.crop(b)) if n.startswith('tail') else i.crop(b); save(i, n, 88, (SPR[n], round(i.height * SPR[n] / i.width)))
    elif n == 'frame':
        i = Image.open(f'{SRC}/{n}.png'); save(i, n, 88, (400, 400)); t = i.crop((150, 0, 450, 64)); save(t, 'rope', 88, (200, 43))
    else:
        i = Image.open(f'{SRC}/{n}.png')
        if n.startswith('bub'): i = pale(i)
        save(i, n, 88, (i.width * 2 // 3, i.height * 2 // 3))
def room(n):
    """部屋の絵。img/room/ へ。大きさ（何マス分か）を js/size.js に書く"""
    i = Image.open(f'{SRC}/{n}.png').convert('RGBA'); out = os.path.join(HERE, '../../img/room'); os.makedirs(out, exist_ok=True); s = None
    if n.startswith(('it-', 'fix-', 'rug-', 'tr-')):
        import trophy, season as R; key = n[3:]; px = 130 if key in R.FL and R.FL[key][1] < 2.4 else 100; k = float(os.environ.get('ART_SCALE', '1'))
        b = i.getchannel('A').point(lambda v: 255 * (v > 40)).getbbox(); i = i.crop(b); s = [round(i.width / px / k, 2), round(i.height / px / k, 2)]; m = min(1, 420 / max(i.size)); i = i.resize((round(i.width * m), round(i.height * m)), Image.LANCZOS)
    elif n.startswith('ic-') or n.startswith('view-'): i = i.crop(i.getchannel('A').point(lambda v: 255 * (v > 40)).getbbox()); i.thumbnail((420, 420) if n.startswith('view-') else (150, 150), Image.LANCZOS)
    elif n.startswith('wall-'): i = i.crop((0, 0, i.width, round(i.height * .611))).convert('RGB')
    elif n.startswith('floor-'): i = i.crop((0, round(i.height * .607), i.width, i.height)).convert('RGB')
    elif n.startswith('scene-'): i = i.convert('RGB')
    elif n.startswith('ceil-'): i = i.transpose(Image.FLIP_TOP_BOTTOM).convert('RGB')      # 下のはしが、壁とのさかい
    elif n.startswith(('win-', 'cur-')): import season as R; s = [R.WINW, R.WINH] if n[0] == 'w' else [R.CURW, R.CURH]      # 重ねるので、切り抜かない
    name = n[3:] if n.startswith('it-') else n; i.save(f'{out}/{name}.webp', quality=66 if name in ('wall-aran', 'wall-lace', 'floor-leaves', 'ceil-knit') else 84, method=6); return name, s
def hall(n):
    """トロフィーを飾る部屋。img/hall/ へ"""
    a = load(n); a = bloom(brush(a, 1) * .45 + a * .55, .14); out = os.path.join(HERE, '../../img/hall'); os.makedirs(out, exist_ok=True); i = Image.fromarray((np.clip(a, 0, 1) * 255).astype('u1')).resize((1000, 1500), Image.LANCZOS); f = f'{out}/{n[5:]}.webp'; i.save(f, quality=78, method=6); print(n, i.size, os.path.getsize(f) // 1024, 'KB')
def wear(n):
    """身につける小物。水彩の人物に合わせて、茶色のふちどりをつける。img/wear/ へ"""
    i = Image.open(f'{SRC}/{n}.png').convert('RGBA'); i = i.crop(i.getchannel('A').point(lambda v: 255 * (v > 40)).getbbox()); i.thumbnail((300, 300), Image.LANCZOS)
    c = Image.new('RGBA', (i.width + 12, i.height + 12)); c.paste(i, (6, 6)); a = c.getchannel('A'); f = np.asarray(c).astype('f4') / 255; f[..., :3] = brush(f[..., :3], 1) * .45 + f[..., :3] * .55
    e = np.asarray(a.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(.8))).astype('f4') / 255 * .85; A = f[..., 3]; o = A + e * (1 - A); rgb = (f[..., :3] * A[..., None] + np.array([.40, .27, .17]) * (e * (1 - A))[..., None]) / np.maximum(o, 1e-4)[..., None]
    q = Image.fromarray((np.dstack([np.clip(rgb, 0, 1), o]) * 255).astype('u1')); out = os.path.join(HERE, '../../img/wear'); os.makedirs(out, exist_ok=True); q.save(f'{out}/{n[3:]}.webp', quality=86, method=6); return n[3:], q.size
if __name__ == '__main__' and 'hall' in sys.argv:
    [hall(f[:-4]) for f in sorted(os.listdir(SRC)) if f.startswith('hall-') and f.endswith('.png')]; sys.exit()
if __name__ == '__main__' and 'wear' in sys.argv:
    for f in sorted(os.listdir(SRC)):
        if f.startswith('wr-'): print(*wear(f[:-4]))
    sys.exit()
if __name__ == '__main__' and 'room' in sys.argv:
    import json; sys.argv = ['x']; L = [f[:-4] for f in sorted(os.listdir(SRC)) if f.startswith(('it-', 'fix-', 'rug-', 'tr-', 'view-', 'wall-', 'floor-', 'ic-', 'shop-', 'ceil-', 'win-', 'cur-', 'scene-'))]
    P = os.path.join(HERE, '../../js/size.js'); old = open(P).read(); Z = json.loads(old[old.index('{'):old.rindex('}') + 1]); Z.update(room(n) for n in L); open(P, 'w').write('// tools/forest-art/post.py room が書く。絵の大きさ [よこ, たて]（部屋のはばが10）\nconst SIZE=' + json.dumps({k: v for k, v in Z.items() if v}, separators=(',', ':')) + ';\n'); print(len(L), 'まい（ほかは前のまま）')
elif __name__ == '__main__':
    for n in sys.argv[1:] or [f[:-4] for f in sorted(os.listdir(SRC)) if f[:-4] not in ('v', 't1')]: one(n)
