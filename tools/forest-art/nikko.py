import sys,numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as N
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import spsolve
D='/tmp/sm/'
def eyes(F):
    d=F.sum(2)<230; d=N.binary_closing(d,iterations=3); l,n=N.label(d); s=[(int((l==i).sum()),i) for i in range(1,n+1)]
    r=[]
    for a,i in sorted(s,reverse=True)[:6]:
        y,x=np.where(l==i); h,w=np.ptp(y)+1,np.ptp(x)+1
        if .6<h/w<1.7 and a>.55*h*w: r.append((x.mean(),y.mean(),w,h))
    return sorted(r[:2])
if __name__=='__main__':
    for n in ['kotori','hitsuji','usagi','koneko','hamu']:
        F=np.asarray(Image.open(D+n+'.jpeg').convert('RGB')).astype(float); print(n,[tuple(round(float(v)) for v in e) for e in eyes(F)])
from PIL import ImageDraw
SS=4
M={'hitsuji':(512,515,523,41),'usagi':(512,595,604,43),'koneko':(512,515,532,48),'hamu':(512,479,496,61)}
def stroke(img,pts,ws,col,sheen=0):
    x0=int(min(p[0] for p in pts)-20);y0=int(min(p[1] for p in pts)-20);x1=int(max(p[0] for p in pts)+20);y1=int(max(p[1] for p in pts)+20)
    m=Image.new('L',((x1-x0)*SS,(y1-y0)*SS));d=ImageDraw.Draw(m)
    for (x,y),w in zip(pts,ws):
        X,Y,r=(x-x0)*SS,(y-y0)*SS,w*SS/2;d.ellipse((X-r,Y-r,X+r,Y+r),fill=255)
    a=np.asarray(m.resize((x1-x0,y1-y0),Image.LANCZOS).filter(ImageFilter.GaussianBlur(.8))).astype(float)[...,None]/255
    rg=np.random.default_rng(3);t=N.gaussian_filter(rg.normal(0,1,a.shape[:2]),1.3);t/=t.std();a=a*np.clip(.975+.012*t[...,None],0,1)
    img[y0:y1,x0:x1]=img[y0:y1,x0:x1]*(1-a)+np.array(col)*a
def fill_eye(F,x,y,w,h):
    R=int(max(w,h)*1.7);cx,cy=int(x),int(y);Y,X=np.mgrid[-R:R,-R:R];P=F[cy-R:cy+R,cx-R:cx+R].copy()
    m=(X/(w/2+16))**2+((Y-3)/(h/2+16))**2<1
    idx=-np.ones(m.shape,int);idx[m]=np.arange(m.sum());ys,xs=np.where(m);n=len(ys);A=lil_matrix((n,n));B=np.zeros((n,3));L=np.stack([N.gaussian_filter(P[...,c]*(~m),2.5)/np.maximum(N.gaussian_filter((~m).astype(float),2.5),1e-3) for c in range(3)],2)
    for i,(a,b) in enumerate(zip(ys,xs)):
        A[i,i]=4
        for p,q in((a-1,b),(a+1,b),(a,b-1),(a,b+1)):
            if m[p,q]:A[i,idx[p,q]]=-1
            else:B[i]+=L[p,q]
    A=A.tocsr();S=np.stack([spsolve(A,B[:,c]) for c in range(3)],1)
    # 毛や紙のざらざらは、目の上（おでこ）からうつす
    Q=P.copy();g=N.gaussian_filter(np.random.default_rng(int(x)).normal(0,1,m.shape),1.1);g/=g.std();Q[m]=S+(g*2.0)[m][:,None]
    s=np.clip(N.gaussian_filter(m.astype(float),1.5)*1.0,0,1)[...,None];s[m]=np.maximum(s[m],.5);s[N.binary_erosion(m,iterations=3)]=1
    F[cy-R:cy+R,cx-R:cx+R]=P*(1-s)+Q*s
def smile(n,mouth=True):
    F=np.asarray(Image.open(D+n+'.jpeg').convert('RGB')).astype(float).copy();E=eyes(F);col=(58,36,28)
    for x,y,w,h in E: fill_eye(F,x,y,w,h)
    W=np.mean([e[2] for e in E])
    for k,(x,y,w,h) in enumerate(E):
        s=-1 if k==0 else 1;rx,ry=W*.66,W*.60;t=np.linspace(np.radians(12),np.radians(168),160)
        pts=[(x+rx*np.cos(a),y+W*.20-ry*np.sin(a)+W*.0) for a in t];ws=[W*.205*(.72+.28*np.sin(a)**.8) for a in t];stroke(F,pts,ws,col)
        t=np.linspace(np.radians(70),np.radians(110),40);stroke(F,[(x+rx*np.cos(a),y+W*.17-ry*np.sin(a)) for a in t],[W*.035]*40,(120,88,74))
    if mouth and n in M:
        cx,yj,yb,H=M[n];u=.50*H;d=.62*H;lob=lambda v:yj+(yb-yj)*np.sin(np.clip(abs(v)/u,0,1)*np.pi/2)
        top=[(cx+v,lob(v)) for v in np.linspace(-u,u,60)];U=[(cx+u*np.cos(a)*1.0,yb+d*np.sin(a)**.9) for a in np.linspace(0,np.pi,80)]
        def poly(pts):
            m=Image.new('L',(1024*2,1024*2));ImageDraw.Draw(m).polygon([(a*2,b*2) for a,b in pts],fill=255);return np.asarray(m.resize((1024,1024),Image.LANCZOS).filter(ImageFilter.GaussianBlur(.7))).astype(float)[...,None]/255
        m=poly(top+U);Y,X=np.mgrid[:1024,:1024];tg=(1/(1+np.exp(((((X-cx)/(u*.86))**2+((Y-(yb+d*1.02))/(d*.55))**2)-1)*9)))[...,None]
        red=np.array([190,82,76])*(1-tg)+np.array([240,150,144])*tg;skin=np.median(F[int(yb+d+6):int(yb+d+16),cx-15:cx+15].reshape(-1,3),0)
        lum=np.clip(F/skin,0,1.0);F=F*(1-m)+red*lum**1.1*m
        stroke(F,U,[H*.085]*80,(128,70,48))
    return np.clip(F,0,255)
if __name__=='__main__':
    S=Image.new('RGB',(2000,1260))
    for i,n in enumerate(['kotori','hitsuji','usagi','koneko','hamu']):
        for j,im in enumerate((np.asarray(Image.open(D+n+'.jpeg').convert('RGB')),smile(n,False),smile(n))):
            im=Image.fromarray(im.astype('u1')); im.save(f'/tmp/sm/{n}-{j}.png'); c=(512,470); S.paste(im.crop((262,270,762,790)).resize((400,416),Image.LANCZOS),(i*400,j*420))
    S.save('/tmp/s.png')
