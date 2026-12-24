# ぶどうくんの頭にのる「お友だち」。Gemini で作った、緑一色の地の絵（名前.jpeg か .png）から地をぬいて、img/wear/tm-名前.webp に書き出す。元絵はリポジトリに入れていない
#   pip install numpy pillow scipy ； python3 tomo.py 元絵のフォルダー
import glob, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as N
DST = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../img/wear')
for f in sorted(glob.glob(sys.argv[1] + '/*.jp*g') + glob.glob(sys.argv[1] + '/*.png')):
    F = np.asarray(Image.open(f).convert('RGB')).astype(float); bg = np.median(F[:20].reshape(-1, 3), 0); key = lambda c: c[..., 1] - np.maximum(c[..., 0], c[..., 2]); ex = key(F) / key(bg)
    lab, _ = N.label(ex < .35); body = N.binary_fill_holes(lab == np.argmax(np.bincount(lab.ravel())[1:]) + 1); inside = N.binary_erosion(body, iterations=5)
    al = np.clip((1 - ex - .06) / .88, 0, 1); al[~N.binary_dilation(body, iterations=5)] = 0; al[inside] = 1; A = al[..., None]
    C = np.clip((F - bg * (1 - A)) / np.maximum(A, .05), 0, 255); C[..., 1] = np.where(inside, C[..., 1], np.minimum(C[..., 1], (C[..., 0] + C[..., 2]) / 2))      # ふちにのこった緑を取る
    near = N.distance_transform_edt(al < .5, return_distances=False, return_indices=True); C = np.where(A < .5, C[near[0], near[1]], C)      # うすい所は、となりの毛の色にする
    i = Image.fromarray(np.dstack([C, al * 255]).astype('u1')); i = i.crop(Image.fromarray((al > .1).astype('u1') * 255).getbbox()); p = np.asarray(i).astype(float); p[..., :3] *= p[..., 3:] / 255      # すけた所の色がまざらないように、かけてから小さくする
    k = 300 / max(i.size); size = (round(i.width * k), round(i.height * k)); L = [np.asarray(Image.fromarray(p[..., c].astype('f4')).resize(size, Image.LANCZOS)) for c in range(4)]; a = np.clip(L[3], 0, 255); o = np.dstack([np.clip(L[c] / np.maximum(a / 255, .02), 0, 255) for c in range(3)] + [a]).astype('u1')
    n = os.path.splitext(os.path.basename(f))[0]; e = (o[..., 3] > 20) & (o[..., 3] < 250); g = o[..., 1].astype(int) - np.maximum(o[..., 0], o[..., 2]); Image.fromarray(o).save(f'{DST}/tm-{n}.webp', quality=90, method=6); print(n, size, 'ふちの緑（最大）', g[e].max())
