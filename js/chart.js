// ---- 編み図データ。文字は右の目から左の目の順、表から見た記号。k=表目 p=裏目。1だんめは作り目 ----
const rep=(n,f)=>Array.from({length:n},(_,i)=>f(i));
const PAT={
 mery:{name:'メリヤス編み',col:[232,140,145],rows:rep(10,()=>'k'.repeat(10))},
 gar:{name:'ガーター編み',col:[130,185,165],rows:rep(10,i=>(i%2?'p':'k').repeat(10))},
 rib:{name:'1目ゴム編み',col:[232,188,100],rows:rep(10,()=>'kp'.repeat(5))},
 moss:{name:'かのこ編み',col:[160,155,215],rows:rep(10,i=>(i%2?'pk':'kp').repeat(5))},
 // 絵は左から見たとおりに、上から書く。#=裏目
 key:{name:'かぎの模様',les:10,col:[222,170,80],rows:['.........','...###...','..#...#..','..#...#..','...###...','....#....','....##...','....#....','....###..','....#....','.........','.........'].reverse().map(q=>[...q].reverse().map(c=>c==='#'?'p':'k').join(''))},
 dot:{name:'小さな穴',les:13,col:[120,190,200],rows:rep(12,i=>({2:'kkolkkolkk',6:'kkkkolkkkk',10:'kkolkkolkk'})[i]||'k'.repeat(10))},
 wing:{name:'レースの羽',les:15,col:[235,205,150],rows:rep(14,i=>({2:'kkkkocokkkk',4:'kklokkkorkk',6:'klokkkkkork',8:'kkkkocokkkk',10:'kklokkkorkk',12:'klokkkkkork'})[i]||'k'.repeat(11))}};
// 編み方の手順。レッスンと編むモードの両方で使う
const HOW={o:['右の針に、糸を<b>手前から向こうへ</b>1回かける。','そのまま、つぎの目を編む。'],
 l:['左の針の2目に、右の針を<b>左がわから、いっぺんに</b>入れる。','糸をかけて、表目のように編む。2目が1目になる。'],
 r:['1目めを編まずに、表目を編むときのように針を入れて、右の針に<b>うつす</b>。','つぎの目を、表目で編む。','うつした目を、いま編んだ目に<b>かぶせる</b>。2目が1目になる。'],
 c:['左の針の2目に、左上2目一度のように針を入れて、編まずに2目いっしょに右の針へ<b>うつす</b>。','つぎの目を、表目で編む。','うつした2目を、いま編んだ目に<b>かぶせる</b>。3目が1目になる。']};
const isWS=n=>n%2===0;                       // 偶数だん＝裏のだん
const flip=c=>c==='k'?'p':c==='p'?'k':c;     // 裏のだんの ○や2目一度は、この森の図では使わない
const USE={o:0,l:2,r:2,c:3},use=c=>c in USE?USE[c]:1;       // その記号が、下のだんの目をいくつ使うか
// そのだんを編む順に、実際に編む目をならべる
const read=(row,n)=>isWS(n)?[...row].reverse().map(flip):[...row];
const JP={k:'表目',p:'裏目',o:'かけ目',l:'左上2目一度',r:'右上2目一度',c:'中上3目一度'},WN=x=>JP[x[0]]+(x[0]==='k'||x[0]==='p'?x[1]:x[1]>1?'を'+x[1]+'回':''),RB={l:'<ruby>左上<rt>ひだりうえ</rt></ruby>2目<ruby>一度<rt>いちど</rt></ruby>',r:'<ruby>右上<rt>みぎうえ</rt></ruby>2目<ruby>一度<rt>いちど</rt></ruby>',c:'<ruby>中上<rt>なかうえ</rt></ruby>3目<ruby>一度<rt>いちど</rt></ruby>',o:'かけ目',k:'<ruby>表目<rt>おもてめ</rt></ruby>',p:'<ruby>裏目<rt>うらめ</rt></ruby>'};
function words(seq){const g=[];for(const c of seq){const l=g[g.length-1];l&&l[0]===c?l[1]++:g.push([c,1])}
 for(const u of[1,2])if(g.length>2*u&&g.length%u===0&&g.every((x,i)=>x[0]===g[i%u][0]&&x[1]===g[i%u][1]))
  return'「'+g.slice(0,u).map(WN).join('、')+'」を'+g.length/u+'回くり返す';
 return g.map(WN).join('、')}
// ---- 編み地の絵 ----
function fabric(rows,col,back,tint){            // tint=裏目の所だけ、ちがう色にする
 if(back)rows=rows.map(r=>[...r].reverse().map(flip).join(''));
 const W=44,H=34,R=8.5,nr=rows.length,nc=rows[0].length,w=nc*W+40,h=nr*H+70,cv=document.createElement('canvas');cv.width=w;cv.height=h;
 const cx=cv.getContext('2d'),im=cx.createImageData(w,h),d=im.data,z=new Float32Array(w*h).fill(-1e9),b=[];
 for(let y=-9;y<10;y++)for(let x=-9;x<10;x++){const q=x*x+y*y;if(q<=R*R){const e=Math.sqrt(R*R-q);b.push([x,y,e,Math.max(0,Math.min(1,.45+.55*(-.35*x-.5*y+.78*e)/R))])}}
 // 上のだんの記号が、この目をどこへ引っぱるか（かけ目の下は目がいなくなって、穴があく）
 const pull=rows.map((_,r)=>{const m=Array(nc).fill(0),up=Array(nc).fill(0),R1=rows[r+1];if(R1&&/[olrc]/.test(R1)){let j=0;[...R1].forEach((x,i)=>{const n=use(x);for(let q=0;q<n&&j<nc;q++,j++){m[nc-1-j]=(j-i)*W;up[nc-1-j]=x==='l'&&q===1||x==='r'&&q===0||x==='c'&&q===1?6:0}})}return[m,up]});
 const holes=rows.flatMap((row,r)=>[...row].flatMap((x,i)=>x==='o'?[[20+(nc-i-.5)*W,h-35-(r+.5)*H+H*.25]]:[]));   // かけ目の穴を、まるく広げる
 rows.forEach((row,r)=>{const s=[...row].reverse().map(c=>c==='p'?-1:1),N=nc*150,[pm,pu]=pull[r];
  for(let n=0;n<N;n++){const t=n/150,c=Math.floor(t),f=t-c,a=2*Math.PI*f,o=Math.min(Math.max(c+(f>.5?1:-1),0),nc-1),m=Math.min(1,.5+Math.min(f,1-f)/.24),g=s[c]*m+s[o]*(1-m);
   const hd=(1-Math.cos(a))/2;let X=Math.round(20+t*W+W*.2*Math.sin(2*a)*(pm[c]?1-.5*hd:1)+pm[c]*hd**1.3),Y=Math.round(h-35-(r+.5)*H+H*.86*Math.cos(a));const Z=-7*g*Math.cos(2*a)+pu[c]*hd;
   for(const[hx,hy]of holes){const dx=X-hx,dy=Y-hy,q=Math.hypot(dx,dy)||1;if(q<44){const k=(19+q*25/44)/q;X=Math.round(hx+dx*k);Y=Math.round(hy+dy*k)}}
   for(const[x,y,e,l]of b){const px=X+x,py=Y+y;if(px<0||py<0||px>=w||py>=h)continue;const i=py*w+px;if(Z+e<=z[i])continue;z[i]=Z+e;
    const k=l*(.9+.1*Math.sin((x+y)*.45+n*.32))*(1+Z*.018),q=tint&&s[c]<0?tint:col;d[i*4]=q[0]*k;d[i*4+1]=q[1]*k;d[i*4+2]=q[2]*k;d[i*4+3]=255}}});
 cx.putImageData(im,0,0);return cv}

