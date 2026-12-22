# ぶどうくんの絵の切り抜き。緑の地（1280×1280）の budou-green.png と budou_happy-green.png から、毛先を残して地をぬき、
# ほっぺの赤みを、まわりの毛の色にもどして、img/budou.webp と img/budou_happy.webp を作る。
#   pip install numpy pillow scipy ； python3 cut-budou.py 緑の地の絵があるフォルダー
import os
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as N

SRC = sys.argv[1]
DST = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../img')
CHEEKS = ((467, 440), (826, 437))      # ほっぺのまん中（1280 の絵の上で）
YY, XX = np.mgrid[:1280, :1280]


def cut(F):
    """緑の強さから、すけ具合を決める。ふちに残った緑も取る"""
    ex = F[..., 1] - np.maximum(F[..., 0], F[..., 2])
    lab, _ = N.label(ex < 20)
    body = N.binary_fill_holes(lab == np.argmax(np.bincount(lab.ravel())[1:]) + 1)
    out = ~N.binary_dilation(body, iterations=6)
    inside = N.binary_erosion(body, iterations=6)
    idx = N.distance_transform_edt(~out, return_distances=False, return_indices=True)
    bg = N.gaussian_filter(F, (3, 3, 0))[idx[0], idx[1]]
    al = np.clip(1 - (ex + 4) / ((bg[..., 1] - np.maximum(bg[..., 0], bg[..., 2])) * .9), 0, 1)
    al[out] = 0
    al[inside] = 1
    al = np.where(al < .06, 0, al)
    A = al[..., None]
    C = np.where(A > .02, (F - bg * (1 - A)) / np.maximum(A, .02), 0).clip(0, 255)
    C[..., 1] = np.where(inside, C[..., 1], np.minimum(C[..., 1], np.minimum(C[..., 0], C[..., 2])))
    return C, al


def no_cheeks(C, al):
    """赤みだけを、まわりの毛の色に合わせる。毛の細かいもようは残す。目と口はさわらない"""
    lab, _ = N.label((C.max(2) < 110) | (C[..., 0] - C[..., 1] > 110))
    size = np.bincount(lab.ravel())
    size[0] = 0
    ink = size[lab] > 150
    near = N.binary_dilation(ink, iterations=4)
    fur = ~N.binary_dilation(ink, iterations=9) & (al > .98)

    def mean(m, s):
        return N.gaussian_filter(C * m[..., None], (s, s, 0)) / np.maximum(N.gaussian_filter(m.astype('f4'), s), 1e-4)[..., None]
    local = mean(fur, 9)
    soft = mean(fur, 8)
    pink = soft[..., 0] - soft[..., 1]
    out = C.copy()
    for cx, cy in CHEEKS:
        d = np.hypot(XX - cx, YY - cy)
        want = mean(fur & (d > 88) & (d < 150) & (pink < 17), 32)
        m = (np.clip((92 - d) / 22, 0, 1) * N.gaussian_filter((~near).astype('f4'), 1.5))[..., None]
        out = out * (1 - m) + C * want / np.maximum(local, 1) * m
    return out.clip(0, 255)


def place(C, al):
    """640×640 の、前の絵と同じ場所に置く。2枚の体の場所は同じ"""
    k = 500 / 727
    s = round(1024 * k)
    pre = np.dstack([C * al[..., None], al * 255]).astype('uint8')
    im = Image.merge('RGBA', [c.resize((s, s), Image.LANCZOS) for c in Image.fromarray(pre, 'RGBA').split()])
    q = np.asarray(im).astype('f4')
    q[..., :3] = (q[..., :3] / np.maximum(q[..., 3:], 1) * 255).clip(0, 255)
    c = Image.new('RGBA', (640, 640))
    c.paste(Image.fromarray(q.astype('uint8'), 'RGBA'), (round(320 - 528 * k), round(586 - 880 * k)))
    return c


for n in ('budou', 'budou_happy'):
    C, al = cut(np.asarray(Image.open(f'{SRC}/{n}-green.png').convert('RGB')).astype('f4'))
    place(no_cheeks(C, al), al).save(f'{DST}/{n}.webp', quality=90, method=6)
    print(n)
