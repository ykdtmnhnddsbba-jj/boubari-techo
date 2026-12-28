# 編み物カレンダーのスタンプ。人物の絵（img/名前.webp と 名前_happy.webp）から、かき直さずに作る。
#   python3 tools/forest-art/stamp.py     → img/stamp/名前-0.webp（ふつう）と 名前-1.webp（うれしい）
# 人物の絵を変えたら作り直して、js/play.js の STAMP_V を上げる
import math, os
from PIL import Image, ImageDraw, ImageFilter
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'img')
N, OUT = 960, 144                      # かく大きさと、書き出す大きさ
# 名前: (地の色, ふちの色, 絵の中の切りとる所 [左, 上, はば]。0〜1の割合)
WHO = {'meri': ('#fff0c9', '#d98a3d', (.16, .07, .68)),
       'pocha': ('#ffe3e6', '#4f9a52', (.10, .05, .80)),
       'budou': ('#fff3c4', '#8a74c4', (.17, .10, .66)),
       'kuma': ('#dcefff', '#4f8fc4', (.17, .06, .66))}

def flower(r, wave, n=14):             # 花びらのような、なみなみの丸
    p = []
    for i in range(720):
        a = i / 720 * 2 * math.pi
        q = r + wave * abs(math.sin(a * n / 2)) - wave
        p.append((N / 2 + q * math.cos(a), N / 2 + q * math.sin(a)))
    return p

def mask(draw):
    m = Image.new('L', (N, N), 0); draw(ImageDraw.Draw(m)); return m

for w, (bg, rim, (x, y, s)) in WHO.items():
    for j, f in enumerate(['', '_happy']):
        im = Image.new('RGBA', (N, N), rim + '00')
        im.paste(rim, (0, 0), mask(lambda d: d.polygon(flower(474, 46), fill=255)))
        c = N / 2
        im.paste('#fffdf6', (0, 0), mask(lambda d: d.ellipse((c - 410, c - 410, c + 410, c + 410), fill=255)))
        inner = mask(lambda d: d.ellipse((c - 384, c - 384, c + 384, c + 384), fill=255))
        im.paste(bg, (0, 0), inner)
        a = Image.open(f'{R}/{w}{f}.webp').convert('RGBA'); W = a.width
        a = a.crop([round(v * W) for v in (x, y, x + s, y + s)]).resize((768, 768), Image.LANCZOS)
        who = Image.new('RGBA', (N, N)); who.paste(a, (96, 96))
        cut = Image.new('RGBA', (N, N)); cut.paste(who, (0, 0), inner)
        im.alpha_composite(cut)
        im = im.resize((OUT, OUT), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1, 60, 2))
        im.save(f'{R}/stamp/{w}-{j}.webp', quality=88, method=6)
