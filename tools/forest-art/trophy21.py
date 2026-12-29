# 21章のトロフィー。 python3 trophy21.py ch21。書き出し方は trophy5.py と同じ
import trophy5
from trophy5 import *
def popup():                                               # ひらいた本から、雪の山と、太い毛糸のセーターが、とびだす
    turf(1.3, .2); cv = mat('#5f7fae', '#4a6590', .7, 3, .2); pg = mat('#fff8e8', '#f4e8cf', .9, 4, .15); sn = mat('#ffffff', '#e8f1f8', .9, 3, .25, emit=.08)
    for g in (-1, 1):
        box(cv, (g * .56, -.05, .28), (1.16, 1.4, .07), bevel=.03)
        for i in range(5): box(pg, (g * (.54 - i * .008), -.05, .34 + i * .035), (1.04 - i * .03, 1.28, .034), bevel=.012)
        # 編み図のマス（どの本の図でもない、かざりの線）
        ink = mat('#b9a98a', None, .8)
        for i in range(5): box(ink, (g * .52, -.6 + i * .09, .505), (.66, .012, .008), bevel=.002)
        for i in range(8): box(ink, (g * .52 - .33 + i * .094, -.42, .505), (.012, .36, .008), bevel=.002)
    tube([(0, -.72, .4), (0, .62, .4)], .05, cv)
    for x, y, h, w in ((-.72, .42, .95, .42), (.76, .44, .8, .38), (.3, .52, 1.15, .46), (-.28, .54, 1.05, .44)):
        lathe([(0, 0), (w, 0), (w * .62, h * .42), (w * .3, h * .76), (.05, h), (0, h)], mat('#a9c6df', '#8fb0ce', .9, 3, .2), (x, y, .45), n=7); lathe([(0, h * .6), (w * .47, h * .56), (w * .32, h * .78), (.07, h * 1.03), (0, h * 1.04)], sn, (x, y, .455), n=7)
    M = [yarn('#c2a98c'), yarn('#fff3dc')]; z0 = .62
    knitted(lambda u, v: ((u - .5) * 1.0, -.22 - .15 * math.sin(math.pi * u), z0 + v * 1.12), 13, 14, M, lambda i, j: 1 if j < 2 else 0, .058); box(M[0], (0, -.18, z0 + .56), (.98, .2, 1.1), bevel=.08)
    for g in (-1, 1):
        A, B = Vector((g * .42, -.2, z0 + .93)), Vector((g * .88, -.24, z0 + .32)); tube([A, B], .17, M[0]); d = (B - A).normalized()
        for k in range(8): c = A + d * (.12 + k * .085); tube([c + Vector((.17 * math.cos(t) * -d.z * 1.05, -.18 * math.sin(t), .17 * math.cos(t) * d.x * 1.05)) for t in np.linspace(0, 6.3, 18)], .04, M[1] if k > 6 else M[0])
        tube([B, B + d * .13], .15, M[1])
    for k in range(3): tube([(.27 * math.cos(t), -.2 + .16 * math.sin(t), z0 + 1.13 + k * .055) for t in np.linspace(0, 6.3, 30)], .042, M[1])
    yarnball((.95, -.75, .4), .2, '#eec05c', tail=False)
    spark([(-1.1, 1.9, .05), (1.1, 1.8, .05), (.0, 2.35, .04)])
trophy5.Q.clear(); trophy5.Q.update({'ch21': (popup, 2.9, 2.9)})
if __name__ == '__main__': trophy5.main(__file__)
