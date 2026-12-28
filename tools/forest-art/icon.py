# ホーム画面のアイコン。4人の絵を、2人ずつ2だんに並べる。 python3 icon.py → img/icon-192.png icon-512.png（ふつう） icon-mask-512.png（丸に切られてもよい形）
import os
from PIL import Image, ImageDraw, ImageFilter
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../img/'); N = 1024
def make(k):
    """k=4人の大きさ。1 で、まん中の円（直径8割）に顔がおさまる"""
    bg = Image.open(H + 'ui/hero-back.webp').convert('RGB'); s = bg.height; bg = bg.crop((220, s - 640, 860, s)).resize((N, N), Image.LANCZOS).filter(ImageFilter.GaussianBlur(9))
    g = Image.new('RGB', (N, N), '#fff3c9'); m = Image.new('L', (N, N), 0); ImageDraw.Draw(m).ellipse((90, 60, N - 90, N - 120), fill=190); bg.paste(g, (0, 0), m.filter(ImageFilter.GaussianBlur(120)))
    out = bg.convert('RGBA')
    for who, w, cx, by in (('pocha', 400, 352, 560), ('kuma', 318, 688, 572), ('budou', 322, 670, 868), ('meri', 288, 350, 880)):
        i = Image.open(f'{H}{who}_happy.webp' if who in ('pocha', 'kuma') else f'{H}{who}.webp').convert('RGBA'); i = i.crop(i.getchannel('A').point(lambda v: 255 * (v > 30)).getbbox()); w = round(w * k); i = i.resize((w, round(i.height * w / i.width)), Image.LANCZOS)
        x = round(512 + (cx - 512) * k - w / 2); y = round(512 + (by - 512) * k - i.height); a = i.getchannel('A')
        sh = Image.new('L', (N, N), 0); sh.paste(a, (x, y + 10)); out.paste(Image.new('RGBA', (N, N), '#2b3d1f'), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)).point(lambda v: v * .45)); 
        ol = Image.new('L', (N, N), 0); ol.paste(a, (x, y)); out.paste(Image.new('RGBA', (N, N), '#fffdf4'), (0, 0), ol.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1.5))); out.alpha_composite(i, (x, y))
    return out
a = make(1.13)
r = Image.new('L', (N, N), 0); ImageDraw.Draw(r).rounded_rectangle((0, 0, N - 1, N - 1), 220, fill=255); b = a.copy(); b.putalpha(r)
for n in (192, 512): b.resize((n, n), Image.LANCZOS).save(f'{H}icon-{n}.png')
make(.84).convert('RGB').resize((512, 512), Image.LANCZOS).save(H + 'icon-mask-512.png'); a.convert('RGB').resize((180, 180), Image.LANCZOS).save(H + 'icon-apple.png')
