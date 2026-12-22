# ぶどうくんの元の絵（地がうす灰色）から、毛先を残して切り抜く。笑った目も、もとの目の色で作る。元の絵を budou-original.jpeg、出す先を /tmp/bud として動かす
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as N
i=Image.open('budou-original.jpeg').convert('RGB');A=np.asarray(i).astype(float)
bg=np.array([227,225,230.]);D=np.abs(N.gaussian_filter(A,(1.2,1.2,0))-bg).max(2)
ring=N.binary_closing(D>7,iterations=9);L,n=N.label(~ring);out=L==L[5,5];core=~out;core=N.binary_fill_holes(core);L,n=N.label(core);core=L==np.argmax(np.bincount(L.ravel())[1:])+1
core=N.binary_opening(core,iterations=6);print(core.sum(),[ (s.start,s.stop) for s in N.find_objects(core.astype(int))[0]])
ins=N.distance_transform_edt(core);D2=np.abs(N.gaussian_filter(A,(.8,.8,0))-bg).max(2);free=(~core)|((ins<16)&(D2<6.5));L,n=N.label(free);core=~(L==L[5,5]);core=N.binary_opening(core,iterations=2);L,n=N.label(core);core=N.binary_fill_holes(L==np.argmax(np.bincount(L.ravel())[1:])+1);cl=N.binary_fill_holes(N.binary_closing(core,iterations=22));core[:640]=cl[:640];print(core.sum())
# ふちの外の毛: 地より明るい分だけ、すけた白で残す
soft=np.clip((N.gaussian_filter(core.astype(float),1.2)-.15)/.7,0,1);dist=N.distance_transform_edt(~core)
hair=np.clip((A.min(2)-226)/20,0,1)*np.clip(1-dist/26,0,1)*(dist>0);a=np.maximum(soft,hair)
C=A.copy();h=(hair>soft);C[h]=np.array([246,241,250]);
o=np.dstack([C,a*255]).clip(0,255).astype('uint8');Image.fromarray(o,'RGBA').save('/tmp/bud/full.png')
def place(im):
    k=500/727;w=round(1024*k);im=im.resize((w,w),Image.LANCZOS);c=Image.new('RGBA',(640,640));c.paste(im,(round(320-528*k),round(586-880*k)));return c
o=Image.fromarray(o,'RGBA');place(o).save('/tmp/bud/budou.png')
# うれしい目: もとの目の点を、弓なりに曲げて使う
B=np.asarray(o).copy()
for x0,x1,y0,y1 in ((420,480,262,318),(556,616,258,312)):
    src=B[y0:y1,x0:x1].copy();fur=B[y0+75:y1+75,(470 if x0<500 else 500):(530 if x0<500 else 560),:3] if False else B[y0-70:y1-70,x0:x1].copy()
    m=np.zeros((y1-y0,x1-x0));m[6:-6,5:-5]=1;m=N.gaussian_filter(m,3)[...,None];tone=N.gaussian_filter(np.concatenate([src[:2,:,:3],src[-2:,:,:3]]).astype(float).mean((0,1)),0)
    f=fur[...,:3].astype(float);f=f-f.mean((0,1))+tone;B[y0:y1,x0:x1,:3]=(src[...,:3]*(1-m)+f*m).clip(0,255)
    cx=(x0+x1)/2;cy=290 if x0<500 else 288;ink=np.array([30,28,32.])
    yy,xx=np.mgrid[y0-6:y1+6,x0-6:x1+6];t=(xx-cx)/25;yc=cy-9+15*t**2;d=np.hypot((np.abs(t)-1).clip(0)*25,(yy-yc)/np.sqrt(1+(30*t/25)**2));al=np.clip(4.8-d,0,1)[...,None]
    tex=N.zoom(src[20:40,18:42,:3].astype(float),(yy.shape[0]/20,yy.shape[1]/24,1),order=1);tex=np.minimum(tex,70)
    s=np.s_[y0-6:y1+6,x0-6:x1+6];B[s][...,:3]=(B[s][...,:3]*(1-al)+tex*al).clip(0,255)
place(Image.fromarray(B,'RGBA')).save('/tmp/bud/budou_happy.png')
s=Image.new('RGB',(1300,640),'#3a7a4a');[s.paste(p,(k*650,0),p) for k,p in enumerate([Image.open('/tmp/bud/budou.png'),Image.open('/tmp/bud/budou_happy.png')])];s.save('/tmp/m1.png');f=Image.open('full.png');g=Image.new('RGB',(1500,500),'#3a7a4a')
for k,(x,y) in enumerate(((180,560),(560,680),(500,140))):p=f.crop((x,y,x+240,y+240)).resize((500,500));g.paste(p,(k*500,0),p)
g.save('/tmp/m2.png')
