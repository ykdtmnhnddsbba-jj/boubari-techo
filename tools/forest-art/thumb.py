# 天井・かべ紙・ゆかの小さい見本（img/room/t-*.webp）を作る。もとの絵を足したり直したりしたら、これも動かす
# リポジトリの一番上で: python3 tools/forest-art/thumb.py
import glob
from PIL import Image
for k in ('wall', 'floor', 'ceil'):
    for f in sorted(glob.glob(f'img/room/{k}-*.webp')):
        m = Image.open(f).convert('RGB')
        w, h = m.size
        t = min(w, h * 66 / 54)                    # お店の見本の形（66:54）に、まん中をのこして切る
        u = t * 54 / 66
        m = m.crop((int((w - t) / 2), int((h - u) / 2), int((w + t) / 2), int((h + u) / 2)))
        m.resize((240, 196), Image.LANCZOS).save(f.replace('img/room/', 'img/room/t-'), quality=78, method=6)
