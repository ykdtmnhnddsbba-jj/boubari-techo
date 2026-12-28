# 18章のトロフィー2つ。 python3 trophy18.py ch18 p-doll。書き出し方は trophy5.py と同じ
import trophy5
from trophy5 import *
def house():                                               # 編み人形の家。まどに、あかり。屋根に雪
    turf(1.25, .2); w = mat('#f3e2c4', '#fff3dc', .9, 3, .3); t = wood('#8a5d3c', '#b98458', 'z'); sn = mat('#ffffff', '#e8f1f8', .9, 3, .25, emit=.08); g = mat('#ffd874', '#fff0b4', .6, 2, .1, emit=1.6); rf = yarn('#c65a58')
    box(w, (0, .1, .85), (1.5, 1.1, 1.3), bevel=.06)
    for s in (-1, 1): box(t, (s * .74, -.45, .85), (.12, .12, 1.32), bevel=.03)
    # とんがり屋根。毛糸で編んだように
    roof = lambda u, v: (1.12 * (1 - v) ** .9 * math.sin((u - .5) * 3.3), .05 - 1.0 * (1 - v) ** .9 * math.cos((u - .5) * 3.3), 1.45 + v * 1.55)
    knitted(roof, 24, 17, [rf, yarn('#f3e6cc')], lambda i, j: (j // 3) % 2, .062); lathe([(1.08, 1.42), (.55, 2.25), (0, 2.98)], rf, (0, .05, 0), n=40)
    ball(sn, (0, .05, 3.02), (.17, .17, .13))
    for i in range(15): q = (i / 14 - .5) * 3.1; ball(sn, (1.14 * math.sin(q), .05 - 1.02 * math.cos(q), 1.45), (.13, .1, .085 + .03 * (i % 3)))
    # とびらと、あかりのついたまど
    box(t, (-.33, -.47, .6), (.46, .08, .8), bevel=.05); ball(gold(3), (-.18, -.54, .6), .035)
    box(t, (.36, -.46, .88), (.56, .07, .56), bevel=.04); box(g, (.36, -.49, .88), (.44, .06, .44), bevel=.02); box(t, (.36, -.53, .88), (.04, .03, .46), bevel=.01); box(t, (.36, -.53, .88), (.46, .03, .04), bevel=.01)
    for x, y, r in ((-1.0, -.35, .2), (1.02, -.3, .24), (.9, -.62, .13)): ball(sn, (x, y, .24), (r, r, r * .6))
    spark([(-1.12, 2.4, .05), (1.1, 2.5, .05), (1.15, 1.6, .04)])
def doll():                                                # 編み人形。できあがりの絵（doll18.py）と同じ子
    import doll18, bpy
    from mathutils import Matrix
    turf(.85, .2); old = set(bpy.data.objects); doll18.doll(); bpy.context.view_layer.update(); k = Matrix.Translation((0, 0, .2)) @ Matrix.Scale(.158, 4)
    for o in set(bpy.data.objects) - old: o.matrix_world = k @ o.matrix_world
    spark([(-.82, 2.6, .05), (.84, 2.45, .045), (-.84, 1.0, .04)])
trophy5.Q.clear(); trophy5.Q.update({'ch18': (house, 3.0, 3.6), 'p-doll': (doll, 2.0, 3.3)})
if __name__ == '__main__': trophy5.main(__file__)
