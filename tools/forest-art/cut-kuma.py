# ぷー（クマ）の絵の切り抜きと、笑顔。白い地（1024×1024）の元絵から、毛先を残して地をぬき、img/kuma.webp と img/kuma_happy.webp を作る。
# 笑顔は、元絵の目を閉じて、口をひらくだけ（体と毛は同じ）。元絵はリポジトリに入れていない（プロジェクトのファイル design/ぷー/）
#   pip install numpy pillow scipy opencv-python-headless ； python3 cut-kuma.py 元絵.jpeg
import os, sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as N
DST = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../img')
F = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype('f4')
EYES = ((404, 395), (617, 395))
K, OX, OY = .632, -3.9, -4.3           # 640 の絵の、置く場所


def cut(F):
    near = N.gaussian_filter(F.min(2), .7) > 236
    lab, _ = N.label(near)
    out = lab == lab[2, 2]
    body = N.binary_fill_holes(N.binary_opening(~out, iterations=2))
    lab, n = N.label(body)
    body = lab == np.argmax(np.bincount(lab.ravel())[1:]) + 1
    inside = N.binary_erosion(body, iterations=3)
    idx = N.distance_transform_edt(~inside, return_distances=False, return_indices=True)
    G = F[idx[0], idx[1]]
    d = 255 - G
    al = ((255 - F) * d).sum(2) / np.maximum((d * d).sum(2), 1)
    al = np.clip((al - .04) / .8, 0, 1)
    al[~N.binary_dilation(body, iterations=3)] = 0
    al[inside] = 1
    A = al[..., None]
    C = np.where(inside[..., None], F, np.clip((F - 255 * (1 - A)) / np.maximum(A, .15), 0, 255))
    return np.where(inside[..., None], F, np.minimum(C, G + 25)), al


def happy(F):
    m = np.zeros(F.shape[:2], 'u1')
    for x, y in EYES: cv2.ellipse(m, (x, y), (32, 34), 0, 0, 360, 255, -1)
    u = F.astype('u1')
    base = cv2.inpaint(u, m, 9, cv2.INPAINT_TELEA).astype('f4')
    base = np.where(m[..., None] > 0, N.gaussian_filter(base, (4, 4, 0)), base)
    s = N.gaussian_filter((m > 0).astype('f4'), 2)[..., None]
    fur = F[290:370, 440:520] - N.gaussian_filter(F[290:370, 440:520], (6, 6, 0))      # 毛のもようを、ひたいから借りる
    tex = np.zeros_like(F)
    for x, y in EYES: tex[y - 40:y + 40, x - 40:x + 40] = fur
    out = F * (1 - s) + (base + tex * .9) * s
    q = 4
    im = Image.fromarray(out.clip(0, 255).astype('u1')).resize((1024 * q, 1024 * q), Image.BICUBIC)
    L = Image.new('RGBA', im.size); d = ImageDraw.Draw(L)
    ink = (62, 36, 26, 255)
    def stroke(P, w):
        for (x, y), k in zip(P, np.linspace(0, 1, len(P))):
            r = w * (.55 + .45 * np.sin(np.pi * k)) * q / 2; d.ellipse((x * q - r, y * q - r, x * q + r, y * q + r), fill=ink)
    for x, y in EYES:
        t = np.linspace(np.pi * 1.06, np.pi * 1.94, 400); stroke([(x + 27 * np.cos(a), y + 13 + 25 * np.sin(a)) for a in t], 8.5)
    # 口。上は、もとの口の線のまま。その下を、まるくひらく
    a = np.linspace(0, np.pi, 60)
    top = [(512 - 31 + 0, 470)] + [(496.5 - 15.5 * np.cos(v), 463 + 7 * np.sin(v)) for v in a] + [(527.5 - 15.5 * np.cos(v), 463 + 7 * np.sin(v)) for v in a]
    low = [(512 + 31 * np.cos(v), 465 + 39 * np.sin(v) ** .8) for v in a]
    M = Image.new('L', im.size); ImageDraw.Draw(M).polygon([(x * q, y * q) for x, y in top[1:] + low], fill=255)
    c = Image.new('RGBA', im.size, (150, 48, 44, 255)); e = ImageDraw.Draw(c); e.ellipse((490 * q, 483 * q, 534 * q, 520 * q), fill=(240, 138, 134, 255)); c = c.filter(ImageFilter.GaussianBlur(3 * q / 2))
    L.paste(c, (0, 0), M); d = ImageDraw.Draw(L); stroke(low, 5); 
    im = im.convert('RGBA'); im.alpha_composite(L); H = np.asarray(im.convert('RGB').resize((1024, 1024), Image.LANCZOS)).astype('f4')
    # もとの口の線を、上に重ねる
    k = np.zeros(F.shape[:2]); k[440:474, 455:570] = 1; ln = (np.clip((190 - F.max(2)) / 80, 0, 1) * k)[..., None]
    return H * (1 - ln) + F * ln


def place(C, al):
    pre = np.dstack([C * al[..., None], al * 255]).clip(0, 255).astype('u1')
    s = round(1024 * K); im = Image.merge('RGBA', [c.resize((s, s), Image.LANCZOS) for c in Image.fromarray(pre).split()])
    q = np.asarray(im).astype('f4'); q[..., :3] = (q[..., :3] / np.maximum(q[..., 3:], 1) * 255).clip(0, 255)
    c = Image.new('RGBA', (640, 640)); c.paste(Image.fromarray(q.astype('u1')), (round(OX), round(OY))); return c


C, al = cut(F); H = happy(F); w = al >= 1
for n, X in (('kuma', C), ('kuma_happy', np.where(w[..., None], H, C))):
    i = place(X, al); i.save(f'{DST}/{n}.webp', quality=90, method=6); print(n, i.getchannel('A').getbbox(), os.path.getsize(f'{DST}/{n}.webp') // 1024, 'KB')
