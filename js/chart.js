// ---- 編み図データ。文字は右の目から左の目の順、表から見た記号。k=表目 p=裏目。1だんめは作り目 ----
const rep=(n,f)=>Array.from({length:n},(_,i)=>f(i));
const PAT={
 mery:{name:'メリヤス編み',col:[232,140,145],rows:rep(10,()=>'k'.repeat(10))},
 gar:{name:'ガーター編み',col:[130,185,165],rows:rep(10,i=>(i%2?'p':'k').repeat(10))},
 rib:{name:'1目ゴム編み',col:[232,188,100],rows:rep(10,()=>'kp'.repeat(5))},
 moss:{name:'かのこ編み',col:[160,155,215],rows:rep(10,i=>(i%2?'pk':'kp').repeat(5))},
 rib2:{name:'2目ゴム編み',col:[215,130,110],rows:rep(10,()=>'kkppkkppkk')},      // 4の倍数＋2目。両はしが、おなじ表目2つになる
 // 絵は左から見たとおりに、上から書く。#=裏目
 key:{name:'かぎの模様',les:10,col:[222,170,80],rows:['.........','...###...','..#...#..','..#...#..','...###...','....#....','....##...','....#....','....###..','....#....','.........','.........'].reverse().map(q=>[...q].reverse().map(c=>c==='#'?'p':'k').join(''))},
 dot:{name:'小さな穴',les:13,col:[120,190,200],rows:rep(12,i=>({2:'kkolkkolkk',6:'kkkkolkkkk',10:'kkolkkolkk'})[i]||'k'.repeat(10))},
 wing:{name:'レースの羽',les:15,col:[235,205,150],rows:rep(14,i=>({2:'kkkkocokkkk',4:'kklokkkorkk',6:'klokkkkkork',8:'kkkkocokkkk',10:'kklokkkorkk',12:'klokkkkkork'})[i]||'k'.repeat(11))}};
// なわ編み。R・L は4マスぶんの記号で、うしろに ~ を3つ足す
PAT.rope={name:'なわの橋',les:19,col:[214,170,120],rows:rep(18,i=>i%6===4?'pppR~~~ppp':'pppkkkkppp')};
PAT.braid={name:'みつあみ',les:20,col:[150,180,120],rows:rep(20,i=>i%4!==2||i<2?'ppkkkkkkpp':i%8===2?'ppL~~~kkpp':'ppkkR~~~pp')};
// 編み方の手順。レッスンと編むモードの両方で使う
const HOW={o:['右の針に、糸を<b>手前から向こうへ</b>1回かける。','そのまま、つぎの目を編む。'],
 l:['左の針の2目に、右の針を<b>左がわから、いっぺんに</b>入れる。','糸をかけて、表目のように編む。2目が1目になる。'],
 r:['1目めを編まずに、表目を編むときのように針を入れて、右の針に<b>うつす</b>。','つぎの目を、表目で編む。','うつした目を、いま編んだ目に<b>かぶせる</b>。2目が1目になる。'],
 c:['左の針の2目に、左上2目一度のように針を入れて、編まずに2目いっしょに右の針へ<b>うつす</b>。','つぎの目を、表目で編む。','うつした2目を、いま編んだ目に<b>かぶせる</b>。3目が1目になる。']};
HOW.R=['右の2目を、編まずに<b>なわ編み針</b>にうつして、<b>手前</b>に休ませる。','左の2目を、先に表目で編む。','休ませた2目を、表目で編む。右の2目が、上（手前）を通る。'];
HOW.L=['右の2目を、編まずに<b>なわ編み針</b>にうつして、<b>向こうがわ</b>に休ませる。','左の2目を、先に表目で編む。','休ませた2目を、表目で編む。左の2目が、上（手前）を通る。'];
// 交差の記号（4章と13章）。[右の目の数, 左の目の数, 右が上か, 下の目が裏目か]。図では「文字＋~」で、使う目の数だけマスをとる。表のだんにだけ書く
const CRX={R:[2,2,1],L:[2,2,0],a:[1,1,1],b:[1,1,0],G:[3,3,1],H:[3,3,0],D:[2,1,1,1],E:[1,2,0,1]},wide=c=>c in CRX?CRX[c][0]+CRX[c][1]:1;
{const N=['','1目','2目','3目'],K=(u,n,w,d='表目')=>[`右の${N[n]}を、編まずに<b>なわ編み針</b>にうつして、<b>${u?'手前':'向こうがわ'}</b>に休ませる。`,`左の${N[w]}を、先に${u?d:'表目'}で編む。`,`休ませた${N[n]}を、${u?'表目':d}で編む。${u?`右の${N[n]}`:`左の${N[w]}`}が、上（手前）を通る。`];
HOW.a=K(1,1,1);HOW.b=K(0,1,1);HOW.G=K(1,3,3);HOW.H=K(0,3,3);HOW.D=K(1,2,1,'<b>裏目</b>');HOW.E=K(0,1,2,'<b>裏目</b>')}
// 交差のだんを編んだ後に、ならんでいる目（k と p だけ）
const crow=row=>row.replace(/[RLabGHDE]~*/g,s=>{const[r,l,u,p]=CRX[s[0]];return u?(p?'p':'k').repeat(l)+'k'.repeat(r):'k'.repeat(l)+(p?'p':'k').repeat(r)});
let RND=false;                              // 輪に編む図（ch5.js の rnd:1）。どのだんも表だけ
const isWS=n=>!RND&&n%2===0;                       // 偶数だん＝裏のだん
// すべり目 v と引き上げ目 t（12章）。文字は目をうつすだん（表のだん）に書く。図では、1つ下のマスから2マス分の高さでかく（下のマスは k）
HOW.v=['糸を、編み地の<b>向こうがわ</b>に置いたままにする。','左の針の目に、右の針を、<b>裏目を編む時の向き</b>で入れる。','編まないで、そのまま右の針へ<b>うつす</b>。','つぎの目を、ふつうに編む。わたる糸は、<b>強く引かない</b>。','つぎの裏のだんでは、うつした目も、ふつうに裏目で編む。'];
HOW.t=['糸を、2本の針の間から、<b>手前</b>に持ってくる。','左の針の目を、裏目を編む時の向きで、編まないで右の針へ<b>うつす</b>。','糸を、右の針の<b>上から向こうがわへ</b>かける。うつした目の上に、糸がのる。','つぎの目を、ふつうに表目で編む。','つぎの裏のだんで、うつした目と、かけた糸を、<b>2本いっしょに裏目</b>で編む。'];
// 引き返し編み（16章）。W＝編まないで、糸を巻くだけの目（ここで引き返す）。z＝そのだんでは編まず、針で待っている目。目はなくなっていないので、マスはうすい灰色でかく。編み地の絵では、どちらもかかない
HOW.W=['糸は、編み地の<b>向こうがわ</b>にある。つぎの目を、<b>裏目を編む時の向き</b>で、編まないで右の針へうつす。','糸を、2本の針の間から<b>手前</b>に持ってくる。','うつした目を、左の針に<b>もどす</b>。これで、目の根もとに糸が巻きついた。','編み地を<b>裏返す</b>。糸は、向こうがわに来ている。','はじめの目を、きゅっと編む。あとは、裏のだんをもどるよ。'];
const flip=c=>c==='k'?'p':c==='p'?'k':c;     // 裏のだんの ○や2目一度は、この森の図では使わない
// 伏せ目 f（19章）。JIS の ●。1目使って、その目はとじてしまうので、つぎのだんでは、マスがない。輪や表のだんでは表目、裏のだんでは裏目で編みながら、かぶせる
HOW.f=['表目を2目編む。','左の針の先で、<b>先に編んだ目</b>をすくって、後の目に<b>かぶせる</b>。1目、とじた。','つぎの目を編んで、また、前の目をかぶせる。●の数だけ、くり返す。','さいごの●をとじると、右の針に1目のこる。それは、つぎの表目の1つめになる。'];
const USE={o:0,l:2,r:2,c:3,m:0,w:0},use=c=>c in USE?USE[c]:1;       // その記号が、下のだんの目をいくつ使うか
// そのだんを編む順に、実際に編む目をならべる
const read=(row,n)=>isWS(n)?[...row.trim()].filter(c=>c!=='z').reverse().map(flip):[...row.trim()].filter(c=>c!=='~'&&c!=='z');
const JP={k:'表目',p:'裏目',o:'かけ目',l:'左上2目一度',r:'右上2目一度',c:'中上3目一度',R:'右上2目交差',L:'左上2目交差',a:'右上1目交差',b:'左上1目交差',G:'右上3目交差',H:'左上3目交差',D:'右上2目と1目の交差',E:'左上2目と1目の交差',v:'すべり目',t:'引き上げ目',W:'糸を巻いて引き返す'},WN=x=>JP[x[0]]+(x[0]==='k'||x[0]==='p'?x[1]:x[1]>1?'を'+x[1]+'回':''),RB={W:'<ruby>糸<rt>いと</rt></ruby>を<ruby>巻<rt>ま</rt></ruby>いて<ruby>引<rt>ひ</rt></ruby>き<ruby>返<rt>かえ</rt></ruby>す',v:'すべり<ruby>目<rt>め</rt></ruby>',t:'<ruby>引<rt>ひ</rt></ruby>き<ruby>上<rt>あ</rt></ruby>げ<ruby>目<rt>め</rt></ruby>',R:'<ruby>右上<rt>みぎうえ</rt></ruby>2目<ruby>交差<rt>こうさ</rt></ruby>',L:'<ruby>左上<rt>ひだりうえ</rt></ruby>2目<ruby>交差<rt>こうさ</rt></ruby>',l:'<ruby>左上<rt>ひだりうえ</rt></ruby>2目<ruby>一度<rt>いちど</rt></ruby>',r:'<ruby>右上<rt>みぎうえ</rt></ruby>2目<ruby>一度<rt>いちど</rt></ruby>',c:'<ruby>中上<rt>なかうえ</rt></ruby>3目<ruby>一度<rt>いちど</rt></ruby>',o:'かけ目',k:'<ruby>表目<rt>おもてめ</rt></ruby>',p:'<ruby>裏目<rt>うらめ</rt></ruby>'};
for(const[c,u,n]of[['a',1,'1目'],['b',0,'1目'],['G',1,'3目'],['H',0,'3目'],['D',1,'2目と1目の'],['E',0,'2目と1目の']])RB[c]=(u?'<ruby>右上<rt>みぎうえ</rt></ruby>':'<ruby>左上<rt>ひだりうえ</rt></ruby>')+n+'<ruby>交差<rt>こうさ</rt></ruby>';
// ねじり増し目 m と、巻き目の印 w（17章）。どちらも、下のだんの目を使わないで、1目ふえる。記号の形は app.js の SYM
HOW.m=['つぎの目との間に、<b>横にわたっている糸</b>がある。左の針を<b>手前から向こうへ</b>入れて、すくい上げる。','すくった糸の、<b>向こうがわ</b>に右の針を入れて、表目を編む。糸がねじれて、穴が目立たない。','つぎの目から、ふつうに編む。これで1目ふえた。'];
HOW.w=['左手の人さし指に、毛糸玉の方の糸をかける。','右の針で、その糸を<b>下からすくって</b>、針に輪をのせる。輪のつけ根がねじれていれば、よい。','きゅっと引いて、となりの目によせる。これで1目。'];
JP.m='ねじり増し目';JP.w='巻き目（★の印）';JP.f='伏せ目';RB.f='<ruby>伏<rt>ふ</rt></ruby>せ<ruby>目<rt>め</rt></ruby>';RB.m='ねじり<ruby>増<rt>ま</rt></ruby>し<ruby>目<rt>め</rt></ruby>';RB.w='<ruby>巻<rt>ま</rt></ruby>き<ruby>目<rt>め</rt></ruby>';
function words(seq){const g=[];for(const c of seq){const l=g[g.length-1];l&&l[0]===c?l[1]++:g.push([c,1])}
 for(const u of[1,2])if(g.length>2*u&&g.length%u===0&&g.every((x,i)=>x[0]===g[i%u][0]&&x[1]===g[i%u][1]))
  return'「'+g.slice(0,u).map(WN).join('、')+'」を'+g.length/u+'回くり返す';
 return g.map(WN).join('、')}
// ---- 編み地の絵 ----
const newCv=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
function fabric(rows,col,back,tint){            // tint=裏目の所だけ、ちがう色にする
 rows=rows.map(r=>r.replace(/[Wz]/g,' '));if(back)rows=rows.map(r=>[...r].reverse().map(flip).join(''));
 const W=44,H=34,R=8.5,nr=rows.length,nc=rows[0].length,w=nc*W+40,h=nr*H+70,cv=newCv(w,h);
 const cx=cv.getContext('2d'),im=cx.createImageData(w,h),d=im.data,z=new Float32Array(w*h).fill(-1e9),b=[],m1=nc*150;
 for(let y=-9;y<10;y++)for(let x=-9;x<10;x++){const q=x*x+y*y;if(q<=R*R){const e=Math.sqrt(R*R-q);b.push([x,y,e,Math.max(0,Math.min(1,.45+.55*(-.35*x-.5*y+.78*e)/R))])}}
 // 速くかくための表（かき上がりは同じ）。玉の1点ごとの [ずれ, 高さ, 明るさ, 糸の目の番号] と、糸の目の明るさ。sin は同じ値を何度も使うので、先に1回だけ計算する
 const K=b.length,bi=new Int32Array(K),be=new Float64Array(K),bl=new Float64Array(K),bs=new Int32Array(K),tw=new Float64Array(m1*33);
 b.forEach(([x,y,e,l],i)=>{bi[i]=y*w+x;be[i]=e;bl[i]=l;bs[i]=x+y+16});for(let n=0;n<m1;n++)for(let i=0;i<33;i++)tw[n*33+i]=.9+.1*Math.sin((i-16)*.45+n*.32);
 // 上のだんの記号が、この目をどこへ引っぱるか（かけ目の下は目がいなくなって、穴があく）
 const pull=rows.map((_,r)=>{const m=Array(nc).fill(0),up=Array(nc).fill(0),R1=rows[r+1];if(R1&&/[olrc]/.test(R1)){let j=rows[r].search(/\S/);[...R1].forEach((x,i)=>{if(x===' ')return;while(rows[r][j]===' ')j++;const n=use(x);for(let q=0;q<n&&j<nc;q++,j++){m[nc-1-j]=(j-i)*W;up[nc-1-j]=x==='l'&&q===1||x==='r'&&q===0||x==='c'&&q===1?6:0}})}return[m,up]});
 const holes=rows.flatMap((row,r)=>[...row].flatMap((x,i)=>x==='o'?[[20+(nc-i-.5)*W,h-35-(r+.5)*H+H*.25]]:[]));   // かけ目の穴を、まるく広げる
 // すべり目・引き上げ目：lift＝つぎのだんまで、のびる目。own＝そのだんで、うしろにかくれる糸（v は横にわたる、t は目の上にのる）
 const VT=rows.some(r=>/[vt]/.test(r)),vt=(r,c)=>{const x=rows[r]&&rows[r][nc-1-c];return x==='v'||x==='t'?x:''};
 // なわ編み：交差のだんの前後で、右と左の束がななめに動く。目の数が多いほど、長くななめになる
 const CR=[];rows.forEach((row,r)=>[...row].forEach((x,i)=>{if(x in CRX)CR.push([r,nc-1-i,...CRX[x]])}));   // [だん, いちばん右の列, 右の目の数, 左の目の数, 右が上か]
 const cross=(c,r,v)=>{let X=0,Z=0;for(const[q,a,nr,nl,rt]of CR){if(c>a||c<=a-nr-nl)continue;const u=[0,0,1.1,1.3,1.7,1.9,2.1][nr+nl],e=Math.max(0,Math.min(1,(v-q+u)/(2*u))),S=e*e*(3-2*e),right=r<q?c>a-nr:c<=a-nl;X+=(right?-nl:nr)*W*(r<q?S:S-1);Z+=(right===!!rt?1:-1)*Math.min(1,6*S*(1-S))*15}return[X,Z]};
 rows.forEach((row,r)=>{const s=[...crow(row)].reverse().map(c=>c==='p'?-1:1),N=nc*150,[pm,pu]=pull[r];
  for(let n=0;n<N;n++){const t=n/150,c=Math.floor(t),f=t-c;if(row[nc-1-c]===' ')continue;const a=2*Math.PI*f,o=Math.min(Math.max(c+(f>.5?1:-1),0),nc-1),m=Math.min(1,.5+Math.min(f,1-f)/.24),g=s[c]*m+s[o]*(1-m);
   const hd=(1-Math.cos(a))/2;let X=Math.round(20+t*W+W*.2*Math.sin(2*a)*(pm[c]?1-.5*hd:1)+pm[c]*hd**1.3),Y=Math.round(h-35-(r+.5)*H+H*.86*Math.cos(a));let Z=-7*g*Math.cos(2*a)+pu[c]*hd;
   if(CR.length){const v=(h-35-Y)/H,A=cross(c,r,v),B=o===c?A:cross(o,r,v),D=A[0]*m+B[0]*(1-m);X=Math.round(X+D);Z+=A[1]*m+B[1]*(1-m)-(Math.abs(A[0]-B[0])>W?22*(1-m):0)}
   if(VT){const up=vt(r+1,c),own=vt(r,c),x0=20+(c+.5)*W;if(up){Y-=Math.round(H*hd**.8);X=Math.round(x0+(X-x0)*(1+(up==='t'?.34:.12)*Math.sin(Math.PI*hd)));Z+=(up==='t'?22:17)*Math.sqrt(hd)}
    if(own==='v'){Y=Math.round(h-35-(r+.5)*H+H*.86*(1-.5*hd));Z=-20}else if(own==='t'){X=Math.round(x0+(X-x0)*(1+.55*Math.sin(Math.PI*hd)));Z-=8*hd}}
   for(const[hx,hy]of holes){const dx=X-hx,dy=Y-hy,q=Math.hypot(dx,dy)||1;if(q<44){const k=(19+q*25/44)/q;X=Math.round(hx+dx*k);Y=Math.round(hy+dy*k)}}
   const q=tint&&s[c]<0?tint:col.hue?col.pal[col.hue[r][back?c:nc-1-c]]:col,q0=q[0],q1=q[1],q2=q[2],zk=1+Z*.018,T=n*33,O=Y*w+X,edge=X<8||Y<8||X>=w-8||Y>=h-8;
   for(let j=0;j<K;j++){if(edge){const px=X+b[j][0],py=Y+b[j][1];if(px<0||py<0||px>=w||py>=h)continue}const i=O+bi[j],Q=Z+be[j];if(Q<=z[i])continue;z[i]=Q;
    const k=bl[j]*tw[T+bs[j]]*zk,p=i*4;d[p]=q0*k;d[p+1]=q1*k;d[p+2]=q2*k;d[p+3]=255}}});
 // すべり目・引き上げ目のまわりは、うしろを糸が通るので、向こうが見えない。かげの色でうめる
 if(VT)for(let r=1;r<nr;r++)for(let c=0;c<nc;c++)if(vt(r,c)){const x0=20+(c-.6)*W,x1=20+(c+1.6)*W,y0=h-35-(r+1.6)*H,y1=h-35-(r-1.2)*H;for(let y=Math.max(0,y0|0);y<y1&&y<h;y++)for(let x=Math.max(0,x0|0);x<x1&&x<w;x++){const i=y*w+x;if(z[i]<-1e8){z[i]=-1e7;d[i*4]=col[0]*.5;d[i*4+1]=col[1]*.44;d[i*4+2]=col[2]*.42;d[i*4+3]=255}}}
 // なわのすきまは、うしろの毛糸のかげで暗く見える
 for(const[q,a,nr,nl]of CR){const x0=20+(a-nr-nl+.8)*W,x1=20+(a+1.2)*W,y0=h-35-(q+1.9)*H,y1=h-35-(q-1.9)*H;for(let y=y0|0;y<y1;y++)for(let x=x0|0;x<x1;x++){const i=y*w+x;if(z[i]<-1e8){d[i*4]=col[0]*.42;d[i*4+1]=col[1]*.38;d[i*4+2]=col[2]*.36;d[i*4+3]=255}}}
 cx.putImageData(im,0,0);return cv}
// 一覧に並べる小さな編み地。1枚 0.2秒ほどかかるので、かいた絵は取っておき、まだの物は1枚ずつ後からかく（画面が止まらない）
const TH=new Map(),THQ=[];
// 見えていない編み地（へやを開いた時の、ブランケットなど）は、近くまで来てからかく。開くのがおそくならないように
const THO=new IntersectionObserver(L=>{for(const e of L)if(e.isIntersecting){THO.unobserve(e.target);THQ.push(e.target.job);if(THQ.length===1)setTimeout(thumbs)}},{rootMargin:'300px'});
function thumb(rows,col){if(rows.pie)return pieThumb(rows,col);const key=rows.join()+'|'+col,cv=document.createElement('canvas');cv.width=280;cv.height=Math.round(280*(rows.length*34+70)/(rows[0].length*44+40));
 const put=src=>cv.getContext('2d').drawImage(src,0,0),old=TH.get(key);if(old){put(old);return cv}
 cv.job=[key,rows,col,cv,put];THO.observe(cv);return cv}
// かくのは、画面とは別の所（Worker）。かいている間も、画面は止まらない。Worker が使えない端末では、これまでどおり画面の側でかく
const small=(rows,col,w,h)=>{const s=newCv(w,h),x=s.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(fabric(rows,col),0,0,w,h);return s};
let THW=null;try{if(window.Worker&&window.OffscreenCanvas&&OffscreenCanvas.prototype.transferToImageBitmap){const u=URL.createObjectURL(new Blob([`const newCv=(w,h)=>new OffscreenCanvas(w,h),flip=${flip},USE=${JSON.stringify(USE)},use=${use},CRX=${JSON.stringify(CRX)},crow=${crow},small=${small};${fabric}
onmessage=e=>{const b=small(...e.data).transferToImageBitmap();postMessage(b,[b])}`],{type:'text/javascript'}));THW=new Worker(u)}}catch(e){THW=null}
if(THW){THW.onmessage=e=>thumbs(e.data);THW.onerror=THW.onmessageerror=()=>{THW=null;if(THQ.length)setTimeout(thumbs)}}
function thumbs(bmp){if(!THQ.length)return;const[key,rows,col,cv,put]=THQ[0];
 try{if(!TH.has(key)&&(bmp||cv.isConnected)){if(!bmp&&THW){THW.postMessage([rows,Object.assign([...col],{hue:col.hue,pal:col.pal}),cv.width,cv.height]);return}
   if(TH.size>59)TH.delete(TH.keys().next().value);let s=bmp;if(bmp){s=newCv(cv.width,cv.height);s.getContext('2d').drawImage(bmp,0,0);bmp.close()}TH.set(key,s||small(rows,col,cv.width,cv.height))}
  if(cv.isConnected)put(TH.get(key))}catch(e){if(THW)THW=null;else THQ.shift();if(THQ.length)setTimeout(thumbs);return}
 THQ.shift();if(THQ.length)setTimeout(thumbs)}
