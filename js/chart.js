// ---- 編み図データ。文字は右の目から左の目の順、表から見た記号。k=表目 p=裏目。1だんめは作り目 ----
const rep=(n,f)=>Array.from({length:n},(_,i)=>f(i));
const PAT={
 mery:{name:'メリヤス編み',col:[232,140,145],rows:rep(10,()=>'k'.repeat(10))},
 gar:{name:'ガーター編み',col:[130,185,165],rows:rep(10,i=>(i%2?'p':'k').repeat(10))},
 rib:{name:'1目ゴム編み',col:[232,188,100],rows:rep(10,()=>'kp'.repeat(5))},
 moss:{name:'かのこ編み',col:[160,155,215],rows:rep(10,i=>(i%2?'pk':'kp').repeat(5))},
 // 絵は左から見たとおりに、上から書く。#=裏目
 key:{name:'かぎの模様',les:10,col:[222,170,80],rows:['.........','...###...','..#...#..','..#...#..','...###...','....#....','....##...','....#....','....###..','....#....','.........','.........'].reverse().map(q=>[...q].reverse().map(c=>c==='#'?'p':'k').join(''))}};
const isWS=n=>n%2===0;                       // 偶数だん＝裏のだん
const flip=c=>c==='k'?'p':'k';
// そのだんを編む順に、実際に編む目をならべる
const read=(row,n)=>isWS(n)?[...row].reverse().map(flip):[...row];
const JP={k:'表目',p:'裏目'},RB={k:'<ruby>表目<rt>おもてめ</rt></ruby>',p:'<ruby>裏目<rt>うらめ</rt></ruby>'};
function words(seq){const g=[];for(const c of seq){const l=g[g.length-1];l&&l[0]===c?l[1]++:g.push([c,1])}
 for(const u of[1,2])if(g.length>2*u&&g.length%u===0&&g.every((x,i)=>x[0]===g[i%u][0]&&x[1]===g[i%u][1]))
  return'「'+g.slice(0,u).map(x=>JP[x[0]]+x[1]).join('、')+'」を'+g.length/u+'回くり返す';
 return g.map(x=>JP[x[0]]+x[1]).join('、')}
// ---- 編み地の絵 ----
function fabric(rows,col,back,tint){            // tint=裏目の所だけ、ちがう色にする
 if(back)rows=rows.map(r=>[...r].reverse().map(flip).join(''));
 const W=44,H=34,R=8.5,nr=rows.length,nc=rows[0].length,w=nc*W+40,h=nr*H+70,cv=document.createElement('canvas');cv.width=w;cv.height=h;
 const cx=cv.getContext('2d'),im=cx.createImageData(w,h),d=im.data,z=new Float32Array(w*h).fill(-1e9),b=[];
 for(let y=-9;y<10;y++)for(let x=-9;x<10;x++){const q=x*x+y*y;if(q<=R*R){const e=Math.sqrt(R*R-q);b.push([x,y,e,Math.max(0,Math.min(1,.45+.55*(-.35*x-.5*y+.78*e)/R))])}}
 rows.forEach((row,r)=>{const s=[...row].reverse().map(c=>c==='k'?1:-1),N=nc*150;
  for(let n=0;n<N;n++){const t=n/150,c=Math.floor(t),f=t-c,a=2*Math.PI*f,o=Math.min(Math.max(c+(f>.5?1:-1),0),nc-1),m=Math.min(1,.5+Math.min(f,1-f)/.24),g=s[c]*m+s[o]*(1-m);
   const X=Math.round(20+t*W+W*.2*Math.sin(2*a)),Y=Math.round(h-35-(r+.5)*H+H*.86*Math.cos(a)),Z=-7*g*Math.cos(2*a);
   for(const[x,y,e,l]of b){const px=X+x,py=Y+y;if(px<0||py<0||px>=w||py>=h)continue;const i=py*w+px;if(Z+e<=z[i])continue;z[i]=Z+e;
    const k=l*(.9+.1*Math.sin((x+y)*.45+n*.32))*(1+Z*.018),q=tint&&s[c]<0?tint:col;d[i*4]=q[0]*k;d[i*4+1]=q[1]*k;d[i*4+2]=q[2]*k;d[i*4+3]=255}}});
 cx.putImageData(im,0,0);return cv}

