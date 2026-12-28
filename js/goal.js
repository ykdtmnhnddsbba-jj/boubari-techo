/* 編むモードで、できあがりを見せる。xmas.js の後、app.js の前に読みこむ
   ・始める前＝できあがりの絵、編んでいる途中＝編めただんまでの小さな絵（おすと大きくなる）、編み終わり＝できあがりの絵と3人のお祝い
   ・絵は、ぜんぶ PAT の図から chart.js の fabric でかいた編み地を、切ったり曲げたりして作る。図とちがう模様の絵は使わない。人物の絵（img/）は、上に重ねるだけで、かきかえない
   ・編み地は1つの模様で1回だけ、Worker でかく（一覧の小さい絵と同じ列）。だんを進めた時は、その絵を切って見せるだけ
   ・形のある物は GSHAPE に書く。書いていない模様は、編み地の絵のまま
   ・この端末の amizu.goal＝編み終わったけれど「編めた！」をまだおしていない模様。記録（S）には入れない */
const GSHAPE={
 cap:{t:'小さなぬいぐるみの帽子',s:'てっぺんをしぼって、横をとじると、帽子になるよ。'},
 flag:{t:'三角のかざり',s:'何枚か編んで、向きをさかさにして、ひもにつないだところ。さいごの1目が、下のとがった所。'},
 yozora:{t:'ぬいぐるみのはらまき',s:'左が、編みおわった編み地。横をとじて輪にすると、右のはらまきになるよ。'},
 warm:{t:'ハンドウォーマー 2枚',s:'横をとじて、親指の所だけ、穴をあけておくよ。'},
 fes:{t:'屋根のマフラー',s:'ぶどうくんが、まいたところ。長さは、きみの計算でかわるよ。'},
 mori:{t:'森のかべかざり',s:'上のはしを、木のぼうにつけて、かべにかざったところ。'},
 puku:{t:'ぬいぐるみのざぶとん',s:'ぽちゃまるが、すわってみたところ。コップの下にしいても、いいよ。'},
 nawa:{t:'なわのヘアバンド',s:'はしとはしをかがって、輪にしたところ。まん中の太いなわが、おでこの上に来るよ。'},
 shizuku:{t:'しずくのリストウォーマー 2つ',s:'輪に編んだから、とじ目はないよ。手首に、すぽっとはめてね。'},
 pochi:{t:'ボタンのポーチ',s:'折り目で折って、横をとじて、ボタンでとめたところ。ボタンは、すきな色をえらんでね。'},
 marui:{t:'時計のまるい敷物',s:'まん中をしぼって、はしとはしをつなぐと、まん丸になるよ。コップや、植木ばちの下に。'},
 mitten:{t:'親指つきミトン 2つ',s:'親指が横にあるから、右手にも左手にも、はめられるよ。'},
 doll:{t:'スウェーデンドール',s:'1本のつつに綿をつめて、首と、うでと、足をしぼったところ。色をかえると、ちがう子になるよ。'},
 xtree:{t:'小さなツリーのかざり',s:'上のまん中に、毛糸の輪をつけたところ。そのままなら、コースター。'}};
const GNOTE='できあがりのイメージだよ。毛糸の色や太さで、見た目や大きさはかわるよ。';
// ---- どこまで編んだか ----
// k＝くり返しのおわった回数、n＝図のだん。reps＝たてのくり返しの、ぜんぶの回数。all＝ぜんぶのだん数、d＝編めただん数
function gCount(p,at){const L=p.loop,k=L?Math.floor(at/1000):0,n=L?at%1000||1:at;if(!L)return{n,d:Math.min(n-1,p.rows.length),all:p.rows.length};
 const u=L[1]-L[0]+1,reps=n>L[1]?Math.max(1,k):Math.max(p.loops(),k+1);return{n,reps,d:n-1+(n>L[1]?reps-1:k)*u,all:p.rows.length+(reps-1)*u}}
// ---- 平らな編み地。横やたてにくり返す模様は、図をくり返した大きさにする ----
// くり返しは、3回分だけかいて、まん中の1回分をならべる（どの回も同じ絵なので、かき直したのと同じになる）
const cutRep=(a,s,e,n)=>[...a.slice(0,s),...rep(n,()=>a.slice(s,e+1)).flat(),...a.slice(e+1)];
const gCols=key=>key==='warm'?{s:0,e:3,n:((warm?warmN(warm.g,warm.c).n:22)-2)/4,b:2}:key==='shizuku'?{s:0,e:3,n:10,b:2}:key==='fes'?{s:3,e:8,n:fesR().n,b:1}:null;   // b＝図の中に、もう入っている回数
const gRows=(key,cols,reps)=>{const p=PAT[key],one=q=>{if(!cols)return q;const a=[...q],w=cols.e-cols.s+1;return cutRep([...a.slice(0,cols.e+1),...a.slice(cols.e+1+w*(cols.b-1))],cols.s,cols.e,cols.n).join('')};
 const r=(p.face||p.rows).map(one);return p.loop&&reps?cutRep(r,p.loop[0]-1,p.loop[1]-1,reps):r};
const GF=new Map(),GW=new Map();
function gFlat(key,at,cb,cap){const p=PAT[key],c=gCols(key),reps=p.loop?gCount(p,at).reps:0;if(cap&&c)c.n=Math.min(c.n,cap[0]);const R=cap&&reps?Math.min(reps,cap[1]):reps;
 const rows=gRows(key,c,R),c3=c&&{...c,n:Math.min(3,c.n)},r3=Math.min(3,R),src=c||R?gRows(key,c3,r3):rows,id=key+'|'+rows.length+'|'+rows.join()+'|'+p.col,old=GF.get(id);if(old)return cb(old);
 if(GW.has(id))return void GW.get(id).push(cb);GW.set(id,[cb]);
 const z=src.length*src[0].length>300?.5:1,w=(src[0].length*44+40)*z,h=(src.length*34+70)*z,sk='goal|'+src.join()+'|'+p.col;
 const put=im=>{const W=(rows[0].length*44+40)*z,H=(rows.length*34+70)*z,q=Math.min(1,1500/Math.max(W,H));let cv=im;
  if(W!==w||H!==h||q<1){cv=newCv(Math.round(W*q),Math.round(H*q));const x=cv.getContext('2d');x.imageSmoothingQuality='high';x.scale(cv.width/W,cv.height/H);
   // [元の場所, 長さ, 置く場所]。左と上から。まん中の1回分を、のこりの回数だけならべる
   const seg=(len,big,a,b,m,n,k)=>{if(n<=3)return[[0,len,0]];const u=(b-a+1)*k,s0=m(b+1+(b-a+1)*2),L=[[0,s0+u,0]];for(let i=1;i<n-2;i++)L.push([s0+u,u,s0+u*i]);L.push([s0+u,len-s0-u,big-(len-s0-u)]);return L};
   const X=c?seg(w,W,c.s,c.e,v=>w-20*z-v*44*z,c.n,44*z):[[0,w,0]],Y=R?seg(h,H,p.loop[0]-1,p.loop[1]-1,v=>h-35*z-v*34*z,R,34*z):[[0,h,0]];
   for(const[sy,sh,dy]of Y)for(const[sx,sw,dx]of X){const a=Math.min(1,w-sx-sw),b=Math.min(1,h-sy-sh);x.drawImage(im,sx,sy,sw+a,sh+b,dx,dy,sw+a,sh+b)}}
  const o={cv,rows,q:cv.width/W*z,qy:cv.height/H*z,col:p.col};if(GF.size>11)GF.delete(GF.keys().next().value);GF.set(id,o);const L=GW.get(id)||[];GW.delete(id);L.forEach(f=>f(o))};
 const have=TH.get(sk);if(have)return put(have);
 THQ.splice(THQ.length?1:0,0,[sk,src,p.col,{width:w,height:h,isConnected:true},put]);if(THQ.length===1)setTimeout(thumbs)}
// ---- 編んでいる途中の絵。d だんめまでは、はっきり。その上は、うすく ----
function gGrow(cv,f,d,big){const N=f.rows.length,nc=f.rows[0].length,s=Math.min(cv.width*.92/f.cv.width,cv.height/f.cv.height),x=cv.getContext('2d'),W=44*f.q*s,H=34*f.qy*s,ox=(cv.width-f.cv.width*s)/2,oy=(cv.height-f.cv.height*s)/2,bot=oy+f.cv.height*s-35*f.qy*s,left=ox+20*f.q*s,y=bot-(d-.36)*H;
 x.clearRect(0,0,cv.width,cv.height);x.imageSmoothingQuality='high';const im=()=>x.drawImage(f.cv,ox,oy,f.cv.width*s,f.cv.height*s);
 if(d>=N)return im();
 x.globalAlpha=.22;x.save();x.beginPath();x.rect(0,0,cv.width,y);x.clip();im();x.restore();x.globalAlpha=1;if(d<1)return;x.save();x.beginPath();x.rect(0,y,cv.width,cv.height);x.clip();im();x.restore();
 // 棒針と、かかっている目。針の先は、つぎのだんを編みはじめる方（表のだんは右、裏のだんは左）
 const row=f.rows[d-1],on=[...row].flatMap((c,i)=>c===' '?[]:[i]),a=left+(nc-1-on[on.length-1])*W,b=left+(nc-on[0])*W,t=Math.max(H*.42,cv.width*.022),e=Math.max(W*.9,cv.width*.05),ny=y-t*.55,rt=RND||(d+1)%2===1,line=(p,q,w,c)=>{x.strokeStyle=c;x.lineWidth=w;x.beginPath();x.moveTo(...p);x.lineTo(...q);x.stroke()};
 x.lineCap='round';const L=Math.max(t,a-e),R=Math.min(cv.width-t,b+e);line([L,ny],[R,ny],t,'#7a4f2b');line([L,ny],[R,ny],t*.62,'#e8c48c');
 x.fillStyle='#c93a56';x.beginPath();x.arc(rt?L:R,ny,t*.85,0,7);x.fill();
 if(big||W>5)for(const i of on){const c=f.col.hue?f.col.pal[f.col.hue[d-1][i]]:f.col,m=left+(nc-i-.5)*W,g=k=>`rgb(${[0,1,2].map(j=>c[j]*k|0)})`;for(const[w,k]of[[W*.34,.62],[W*.24,.98]]){x.strokeStyle=g(k);x.lineWidth=w;x.beginPath();x.moveTo(m-W*.24,y+H*.25);x.bezierCurveTo(m-W*.3,ny-t*1.1,m+W*.3,ny-t*1.1,m+W*.24,y+H*.25);x.stroke()}}}
// ---- 編み地を曲げて、形にする。f(横,たて) が、元の絵の [よこ, たて, 明るさ] を返す。null は、何もない所 ----
function bend(src,w,h,f){const sx=src.getContext('2d',{willReadFrequently:true}),S0=sx.getImageData(0,0,src.width,src.height).data,sw=src.width,sh=src.height,cv=newCv(w,h),x=cv.getContext('2d'),o=x.createImageData(w,h),D=o.data;
 for(let j=0;j<h;j++)for(let i=0;i<w;i++){const m=f(i+.5,j+.5);if(!m)continue;const u=Math.max(0,Math.min(sw-1.01,m[0]-.5)),v=Math.max(0,Math.min(sh-1.01,m[1]-.5)),a=u|0,b=v|0,fx=u-a,fy=v-b,p=(j*w+i)*4;let A=0,r=0,g=0,l=0;
  for(const[q,k]of[[(b*sw+a)*4,(1-fx)*(1-fy)],[(b*sw+a+1)*4,fx*(1-fy)],[((b+1)*sw+a)*4,(1-fx)*fy],[((b+1)*sw+a+1)*4,fx*fy]]){const z=k*S0[q+3];A+=z;r+=z*S0[q];g+=z*S0[q+1];l+=z*S0[q+2]}
  if(A<1)continue;const t=m[2];D[p]=r/A*t;D[p+1]=g/A*t;D[p+2]=l/A*t;D[p+3]=A*(m[3]??1)}
 x.putImageData(o,0,0);return cv}
// 平らな絵の、右から c 目め・下から r だんめの場所（小数でもよい）
const gAt=(f,c,r)=>[f.cv.width-(20+c*44)*f.q,f.cv.height-(35+r*34)*f.qy];
// すきまから向こうが見えないように、うしろに、かげの色をしく
const gBack=(cv,col,k=.5)=>{const o=newCv(cv.width,cv.height),x=o.getContext('2d');x.filter='none';x.drawImage(cv,0,0);x.globalCompositeOperation='source-in';x.fillStyle=`rgb(${[0,1,2].map(i=>col[i]*k|0)})`;x.fillRect(0,0,o.width,o.height);const q=newCv(cv.width,cv.height),y=q.getContext('2d');for(const[a,b]of[[-2,0],[2,0],[0,-2],[0,2],[0,0]])y.drawImage(o,a,b);y.drawImage(cv,0,0);return q};
// 筒。c0 から n 目分が、こちらがわに見える。rib(r)＝そのだんのはば（1が、いちばん広い所）
function tube(f,w,h,c0,n,rib=()=>1){const N=f.rows.length,b=w*.07,R=w/2;return bend(f.cv,w,Math.round(h+b*2),(i,j)=>{const y0=h+b-j,x0=(i-R)/R,r0=(y0+b*Math.sqrt(Math.max(0,1-x0*x0)))/h*N,k=rib(Math.max(0,Math.min(N,r0))),X=x0/k;if(Math.abs(X)>=1)return null;const r=(y0+b*Math.sqrt(1-X*X))/h*N;if(r<0||r>N)return null;
  const u=.6*X+.4*Math.asin(X)/(Math.PI/2),[a,q]=gAt(f,c0+(1-u)/2*n,r);return[a,q,.62+.42*Math.sqrt(1-X*X)]})}
const gStrand=(x,d,w,c='#d9b77a',e='#8a6234')=>{const p=new Path2D(d);x.lineCap='round';x.lineJoin='round';x.strokeStyle=e;x.lineWidth=w;x.stroke(p);x.strokeStyle=c;x.lineWidth=w*.62;x.stroke(p)};
const gStick=(x,a,b,y)=>{gStrand(x,`M${a} ${y}H${b}`,17,'#b07a45','#6d4627');x.strokeStyle='#d5a870';x.lineWidth=3;x.beginPath();x.moveTo(a+4,y-4);x.lineTo(b-4,y-4);x.stroke()};
// ぼうし：てっぺんの丸い所は、だんが上へいくほど、せまくなる
function hat(f,w,h){const N=f.rows.length,n=(f.rows[0].length-2)/2,R=w/2,b=w*.09,dome=.52;return bend(f.cv,w,Math.round(h+b),(i,j)=>{const x=(i-R)/R;if(Math.abs(x)>=1)return null;const y=(h+b-j-b*(1-Math.sqrt(1-x*x)))/h;if(y<0||y>1)return null;
  let k=1,r=y/dome*(N*.56);if(y>dome){const t=(y-dome)/(1-dome);k=Math.sqrt(1-t*t);r=N*(.56+.44*Math.asin(t)/(Math.PI/2))}const X=x/k;if(Math.abs(X)>=1)return null;
  const u=.6*X+.4*Math.asin(X)/(Math.PI/2),[a,q]=gAt(f,1+(1-u)/2*n,Math.min(r,N-.4)),fold=y>.8?1-.2*(y-.8)/.2*(.5+.5*Math.cos(u*n*Math.PI)):1;return[a,q,(.6+.44*Math.sqrt(1-X*X))*fold]})}
// 人物の絵がとどいてから、かく
const gWho=(w,cb)=>{need(w);let t=0;const go=()=>ready(w)?cb(PIC[w][1]):t++<200&&setTimeout(go,60);go()};
// できあがりの絵。[横, たて, かき方(canvasの2d, 平らな編み地, おわったら)]
const GDRAW={
 cap:[640,750,(x,f,ok)=>gWho('budou',im=>{x.drawImage(im,20,160,600,600);const a=gBack(hat(f,262,264),f.col);x.drawImage(a,189,26);ok()})],
 flag:[700,400,(x,f,ok)=>{gStrand(x,'M14 60Q350 150 686 60',11,'#f6ead0','#a98a5b');[[118,.13,[222,112,122]],[350,0,f.col],[582,-.13,[118,172,205]]].forEach(([c,r,col])=>{const w=214,h=w*f.cv.height/f.cv.width,t=bend(f.cv,w,Math.round(h),(i,j)=>[f.cv.width*(1-i/w),f.cv.height*(1-j/h),1]),y=t.getContext('2d'),d=y.getImageData(0,0,t.width,t.height);for(let i=0;i<d.data.length;i+=4)for(let q=0;q<3;q++)d.data[i+q]*=col[q]/f.col[q];y.putImageData(d,0,0);x.save();x.translate(c,c===350?98:76);x.rotate(r);x.drawImage(t,-w/2,-10);
   for(const e of[-80,-40,0,40,80])gStrand(x,`M${e} -8V16`,8,'#f6ead0','#a98a5b');x.restore()});ok()}],
 yozora:[700,330,(x,f,ok)=>{const w=348,h=w*f.cv.height/f.cv.width;x.drawImage(f.cv,6,(330-h)/2,w,h);x.strokeStyle='#c93a56';x.lineWidth=9;x.lineCap=x.lineJoin='round';x.beginPath();x.moveTo(384,165);x.lineTo(436,165);x.moveTo(418,147);x.lineTo(437,165);x.lineTo(418,183);x.stroke();
   const q=(f.rows[0].length-2)/2,tw=170,th=268,t=tube(f,tw,th,1,q),b=tw*.07;x.save();x.translate(494,(330-t.height)/2);x.fillStyle='#2b3466';x.beginPath();x.ellipse(tw/2,b+1,tw/2-1,b,0,0,7);x.fill();x.drawImage(gBack(t,[74,88,158]),0,0);x.restore();ok()}],
 warm:[760,440,(x,f,ok)=>gWho('pocha',im=>{const n=(f.rows[0].length-2)/2,w=206,h=392,rib=r=>.86+.14*Math.max(0,Math.min(1,(r-5)/3))*Math.max(0,Math.min(1,(21-r)/3)),t=tube(f,w,h,1,n,rib),b=w*.07,g=k=>`rgb(${f.col.map(c=>Math.min(255,c*k)|0)})`,one=newCv(w,t.height),y=one.getContext('2d'),at=r=>h+b-r/24*h,cy=(at(10)+at(18))/2,ry=(at(10)-at(18))/2-4;
   // 上の口から、中の編み地が見える
   y.fillStyle=g(.7);y.beginPath();y.ellipse(w/2,b+3,w/2*.85,b,0,0,7);y.fill();y.fillStyle=g(.5);y.beginPath();y.ellipse(w/2,b+6,w/2*.76,b*.66,0,0,7);y.fill();y.drawImage(gBack(t,f.col,.6),0,0);
   // 親指の穴。しるしをつける10だんめと18だんめの間。横のはしにあく
   y.globalCompositeOperation='source-atop';y.beginPath();y.ellipse(w-2,cy,26,ry,0,0,7);y.fillStyle=g(.42);y.fill();y.lineWidth=10;y.strokeStyle=g(.72);y.stroke();y.lineWidth=6;y.strokeStyle=g(1.12);y.stroke();
   x.drawImage(im,205,75,350,350);x.drawImage(one,14,12);x.save();x.translate(746,12);x.scale(-1,1);x.drawImage(one,0,0);x.restore();ok()})],
 fes:[640,640,(x,f,ok)=>gWho('budou',im=>{x.drawImage(im,0,0,640,640);const N=f.rows.length,nc=f.rows[0].length,Tw=158,st=Tw/nc,rw=st*34/44;
   // たれている所。up＝さいごのだんが下（反対のはし）
   const end=(len,up)=>{const h=Math.round(len*rw);return gBack(bend(f.cv,Tw,h,(i,j)=>{const a=(Tw-i)/st,r=(h-j)/rw,X=i/Tw*2-1;return[...(up?gAt(f,nc-a,N-r):gAt(f,a,r)),.8+.24*Math.sqrt(1-X*X)]}),f.col,.4)},put=(c,X,Y,r)=>{x.save();x.translate(X,Y);x.rotate(r);x.shadowColor='#3a2c5a66';x.shadowBlur=8;x.shadowOffsetY=3;x.drawImage(c,-Tw/2,0);x.restore()};
   put(end(25,true),412,318,-.12);put(end(33,false),338,322,.06);
   const w=398,h=84,c=30,ring=bend(f.cv,w,h+c,(i,j)=>{const X=i/w*2-1,z=Math.sqrt(Math.max(0,1-X*X)),y=j-c*z,k=Math.min(1,.62+.6*Math.sqrt(z)*.7),e=(y/h-.5)/k+.5;if(e<0||e>1)return null;const m=4+i/rw%(N-8),q=Math.sin(Math.PI*e);return[...gAt(f,1+e*(nc-2)*.62,m),.58+.46*q*(1-.35*X*X)]});
   x.save();x.shadowColor='#3a2c5a66';x.shadowBlur=8;x.shadowOffsetY=3;x.drawImage(gBack(ring,f.col,.4),122,260);x.restore();ok()})],
 mori:[560,790,(x,f,ok)=>{const w=440,h=w*f.cv.height/f.cv.width;gStrand(x,'M40 96L280 14L520 96',9,'#f6ead0','#a98a5b');x.drawImage(f.cv,60,104,w,h);gStick(x,26,534,102);for(let i=0;i<9;i++)gStrand(x,`M${84+i*49} 90V130`,8,'#eceef4','#8f95a6');ok()}],
 // ざぶとん：平らな編み地を、ななめ上から見た形に。上のはし（むこう）ほど、せまい
 puku:[640,600,(x,f,ok)=>gWho('pocha',im=>{const w=600,h=300,t=bend(f.cv,w,h,(i,j)=>{const v=j/h,k=.76+.24*v,X=(i/w*2-1)/k;if(Math.abs(X)>=1)return null;return[(X+1)/2*f.cv.width,v*(1.24-.24*v)*f.cv.height,1.1+.14*v]}),b=gBack(t,f.col,.55);x.save();x.shadowColor='#4a342055';x.shadowBlur=14;x.shadowOffsetY=8;x.drawImage(b,20,282);x.restore();for(let i=16;i>0;i-=4)x.drawImage(b,20,266+i);x.drawImage(t,20,266);x.save();x.globalAlpha=.28;x.fillStyle='#3a2415';x.filter='blur(10px)';x.beginPath();x.ellipse(320,432,150,34,0,0,7);x.fill();x.restore();x.drawImage(im,120,40,400,400);ok()})],
 // ヘアバンド：輪を、ななめ上から見た形。編み地のたて（だん）が、輪のまわりになる。むこうがわは、うちがわ（裏）が見えるので、暗く、模様は出さない
 nawa:[700,430,(x,f,ok)=>{const N=f.rows.length,nc=f.rows[0].length,w=600,h=172,d=74,ring=k=>bend(f.cv,w,h+d*2,(i,j)=>{const X=i/w*2-1,z=Math.sqrt(Math.max(0,1-X*X)),v=(j-d-k*d*z)/h;if(v<0||v>1)return null;const r=N*(.5+.5*Math.asin(X)*2/Math.PI)*.62+N*.19,e=Math.sin(Math.PI*v);return k>0?[...gAt(f,v*nc,r),.56+.3*z+.2*e]:[...gAt(f,.4,r),.5+.1*z]}),bk=gBack(ring(-1),f.col,.42),fr=gBack(ring(1),f.col,.42);x.save();x.globalAlpha=.25;x.fillStyle='#3a2415';x.filter='blur(12px)';x.beginPath();x.ellipse(350,352,290,58,0,0,7);x.fill();x.restore();x.drawImage(bk,50,40);x.drawImage(fr,50,40);ok()}],
 // 輪に編んだつつを2つ。上の口から、中が見える
 shizuku:[760,440,(x,f,ok)=>gWho('budou',im=>{const N=f.rows.length,w=196,h=330,rib=r=>.88+.12*Math.max(0,Math.min(1,(r-9)/3))*Math.max(0,Math.min(1,(26-r)/3)),t=tube(f,w,h,0,20,rib),b=w*.07,g=k=>`rgb(${f.col.map(c=>Math.min(255,c*k)|0)})`,one=newCv(w,t.height),y=one.getContext('2d');
   y.fillStyle=g(.7);y.beginPath();y.ellipse(w/2,b+3,w/2*.87,b,0,0,7);y.fill();y.fillStyle=g(.5);y.beginPath();y.ellipse(w/2,b+6,w/2*.78,b*.66,0,0,7);y.fill();y.drawImage(gBack(t,f.col,.6),0,0);
   x.drawImage(im,205,75,350,350);x.drawImage(one,18,60);x.drawImage(one,546,60);ok()})],
 // ポーチ：1〜17だんめが前がわ、33〜44だんめがふた。どちらも、折ると上下がさかさまになるので、絵を半回転させて重ねる
 pochi:[680,560,(x,f,ok)=>gWho('pocha',im=>{const nc=17,W=430,part=(a,b)=>{const y1=gAt(f,0,a)[1],y0=gAt(f,0,b)[1],x0=gAt(f,nc,0)[0],w=gAt(f,0,0)[0]-x0,m=8*f.q,s=W/(w+m*2),c=newCv(W,Math.round((y1-y0)*s)),y=c.getContext('2d');y.imageSmoothingQuality='high';y.translate(c.width,c.height);y.rotate(Math.PI);y.drawImage(f.cv,x0-m,y0,w+m*2,y1-y0,0,0,c.width,c.height);return gBack(c,f.col,.55)},fr=part(0,16.6),fl=part(32,44.4),lt=newCv(fl.width,fl.height),z=lt.getContext('2d'),X=125,Y=540-fr.height;
   z.drawImage(fl,0,0);z.globalCompositeOperation='source-atop';z.fillStyle='#fff6d838';z.fillRect(0,0,lt.width,lt.height);      // ふたは、手前にあるので、少し明るく
   x.drawImage(im,170,0,340,340);x.save();x.shadowColor='#4a342066';x.shadowBlur=14;x.shadowOffsetY=7;x.drawImage(fr,X,Y);x.shadowColor='#2a1c10b0';x.shadowBlur=12;x.shadowOffsetY=6;x.drawImage(lt,X,Y-6);x.restore();
   const bx=X+W/2,by=Y-6+fl.height*(8.5/12.4);x.save();x.shadowColor='#4a342088';x.shadowBlur=6;x.shadowOffsetY=4;x.fillStyle='#b98450';x.strokeStyle='#6d4627';x.lineWidth=4;x.beginPath();x.arc(bx,by,30,0,7);x.fill();x.restore();x.lineWidth=4;x.strokeStyle='#6d4627';x.beginPath();x.arc(bx,by,30,0,7);x.stroke();x.lineWidth=2.5;x.strokeStyle='#e0b27c';x.beginPath();x.arc(bx,by,22,0,7);x.stroke();
   gStrand(x,`M${bx-8} ${by}H${bx+8}`,7,'#f6ead0','#8a6234');ok()})],
 // 丸い敷物：1時間分の編み地を、12こ、まわりにならべる
 marui:[640,640,(x,f,ok)=>gWho('pocha',im=>{x.save();x.shadowColor='#4a342066';x.shadowBlur=14;x.shadowOffsetY=6;x.drawImage(gBack(pieArt(f,540),f.col,.62),16,14);x.restore();x.drawImage(im,400,400,236,236);ok()})],
 // ミトン2つ。正面から見た編み地を、少しふくらんで見えるように、はしを暗くする。もう片方は、うら返した向き
 mitten:[760,560,(x,f,ok)=>gWho('pocha',im=>{const N=f.rows.length,nc=f.rows[0].length,h=500,w=Math.round(h*f.cv.width/f.cv.height),t=bend(f.cv,w,h,(i,j)=>{const u0=i/w*f.cv.width,v=j/h*f.cv.height,c0=(f.cv.width-u0)/f.q/44-20/44,z=(f.cv.height-v)/f.qy/34-35/34,D=c0<6.5?[3,3,39.5,43]:[16,9,46,58.6];let c=c0,u=u0;
   // 指先と親指の先は、しぼって丸くなるので、図のへり方（かど）を、丸い形に合わせる。[まん中の目, 半分のはば, 丸くなりはじめ, てっぺん]
   if(z>D[2]){const e=(z-D[2])/(D[3]-D[2]);if(e>=1)return null;const y=D[1]*Math.sqrt(1-e*e);if(Math.abs(c0-D[0])>y)return null;const n=[...f.rows[Math.min(N-1,Math.floor(z))]].filter((s,k)=>s!==' '&&(c0<6.5?k<6:k>6)).length/2||1;c=D[0]+(c0-D[0])*Math.min(1,n/y);u=f.cv.width-(20+c*44)*f.q}
   const r=Math.max(0,Math.min(N-1,Math.floor(z))),q=[...f.rows[r]],th=c<6.5,on=q.flatMap((s,k)=>s===' '||(th?k>6:k<7)?[]:[k]);if(!on.length)return[u,v,1];const m=(on[0]+on[on.length-1]+1)/2,k=Math.max(3,(on[on.length-1]+1-on[0])/2),X=Math.max(-1,Math.min(1,(c-m)/k));return[u,v,.66+.4*Math.sqrt(1-X*X*.92)]}),one=gBack(t,f.col,.5);
   x.drawImage(im,215,150,330,330);x.save();x.shadowColor='#3a2c5a55';x.shadowBlur=10;x.shadowOffsetY=5;x.save();x.translate(150,290);x.rotate(-.07);x.drawImage(one,-w/2,-h/2);x.restore();x.translate(610,290);x.rotate(.07);x.scale(-1,1);x.drawImage(one,-w/2,-h/2);x.restore();ok()})],
 // 人形：正面から見た編み地を、綿をつめて、しぼった形に曲げる。うで・足・首のさかいめは、暗くへこませる。かおは、あとからぬう糸なので、上にかく
 doll:[640,760,(x,f,ok)=>gWho('pocha',im=>{const w=330,h=690,cx=w/2,sm=(a,b,v)=>{const t=Math.max(0,Math.min(1,(v-a)/(b-a)));return t*t*(3-2*t)};
   // 足の下からの高さ → だん。頭は丸くふくらむので、少し広く見せる
   const K=[[0,0],[56,4],[196,14],[352,26],[492,34],[545,38.5],[690,45]],row=y=>{let i=1;while(i<K.length-1&&y>K[i][0])i++;const[a,p]=K[i-1],[b,q]=K[i];return p+(q-p)*(y-a)/(b-a)};
   const W=[[0,.72],[14,.86],[60,.8],[150,.86],[196,.88],[250,1],[310,.95],[340,.72],[352,.5],[366,.72],[400,.94],[440,1],[492,.95],[515,.98],[548,.9],[600,.56],[650,.27],[680,.12],[690,.03]].map(([y,k])=>[y,k*cx*.96]),half=y=>{let i=1;while(i<W.length-1&&y>W[i][0])i++;const[a,p]=W[i-1],[b,q]=W[i];return p+(q-p)*sm(a,b,y)};
   const t=bend(f.cv,w,h,(i,j)=>{const y=h-j,r=row(y),H=half(y),X=(i-cx)/H;if(Math.abs(X)>=1)return null;let s=Math.sqrt(1-X*X),n=1;
    if(y<172){const g=172-y,p=Math.abs(X),gap=y<150?.035+.05*(1-y/150):0;if(p<gap)return null;const l=Math.min(1,Math.abs((p-gap)/(1-gap)*2-1)),q=Math.sqrt(1-l*l),k=sm(0,30,g);if(y<26&&1-(y/26)**2>0&&l>Math.sqrt(1-(1-y/26)**2)+.02)return null;s=s*(1-k)+q*k}
    if(y>232&&y<326){const d=Math.abs(Math.abs(X)-.62)*H;n=1-.5*Math.exp(-d*d/28)*sm(232,244,y)*(1-sm(314,326,y))}
    n*=1-.42*Math.exp(-((y-352)**2)/70);
    const R=[...f.rows[Math.max(0,Math.min(44,Math.floor(r)))]].filter(c=>c!==' ').length/2,u=.62*X+.38*Math.asin(X)/(Math.PI/2),[a,b]=gAt(f,7.5-u*(R-.12),Math.min(r,44.6));return[a,b,(.58+.46*s)*n]}),b=gBack(t,f.col.pal.a,.5);
   x.drawImage(im,330,400,310,310);x.save();x.shadowColor='#3a2c5a66';x.shadowBlur=14;x.shadowOffsetY=6;x.drawImage(b,40,40);x.restore();
   const X0=40+cx,Y=v=>40+h-v;for(const k of[-1,1]){x.fillStyle='#ef9d94aa';x.beginPath();x.ellipse(X0+k*82,Y(404),19,11,0,0,7);x.fill();gStrand(x,`M${X0+k*42} ${Y(452)}V${Y(424)}`,14,'#4d3a30','#2c1f19')}gStrand(x,`M${X0-20} ${Y(402)}Q${X0} ${Y(386)} ${X0+20} ${Y(402)}`,8,'#a8434d','#7c2c36');ok()})],
 xtree:[480,650,(x,f,ok)=>{const w=390,h=w*f.cv.height/f.cv.width;gStrand(x,'M240 140C180 60 200 14 240 14S300 60 240 140',12,'#f6ead0','#a98a5b');x.drawImage(f.cv,45,116,w,h);gStrand(x,'M228 134V152M252 134V152',9,'#f6ead0','#a98a5b');ok()}]};
// 模様の側に goal:{t:'できあがりの名前', s:'ひとこと', d:'hang'} と書いてもよい。d:'hang' は、上のまん中に輪をつけた形（小さなツリーと同じ）。書かなければ編み地の絵のまま
for(const[k,{goal:g}]of Object.entries(PAT))if(g){GSHAPE[k]=g;if(g.d==='hang'){const q=PAT[k].rows,h=390*(q.length*34+70)/(q[0].length*44+40);GDRAW[k]=[480,Math.round(h)+130,GDRAW.xtree[2]]}}
// ---- 引き返し編みの丸（16章）。模様に pie:1、rows に pie の印。図の3〜10だんめ（1時間分）の編み地を、12こ、まわりにならべる ----
// 灰色のマスは編まないので、その分だけ、外がわより中心のだんが少ない。2だん1組の山は、待っている目の手前で細くなって消える
// 裏がわから見た向き（時計回り）でかく。ガーター編みは、表も裏も同じ見た目。d＝編めただん数（作り目から）。その先は、うすく
function pieArt(f,size,d=98,rest=false){const N=8,R=size/2,sc=(R-2)/(N+.5),W=f.rows,len=[0,1,2,3].map(i=>[...W[2+i*2]].filter(c=>c==='k').length);
 return bend(f.cv,size,size,(i,j)=>{const x=i-R,y=j-R,s=N+.5-Math.hypot(x,y)/sc;if(s<0||s>N)return null;const t=((Math.atan2(x,-y)/(2*Math.PI)+1)%1)*12,h=Math.floor(t),w=len.map(n=>n===N?1:Math.max(0,Math.min(1,n+.5-s))),all=w[0]+w[1]+w[2]+w[3];let g=(t-h)*all,k=0;while(k<3&&g>=w[k])g-=w[k++];
  const q=Math.min(.999,g/w[k]),r=2+k*2+q*2,[a,b]=gAt(f,Math.min(s,len[k]-.05),r);return[a,b,1.18,(2+h*8+r-2<d)===!rest?1:0]})}
const pieFlat=cb=>gFlat('marui',1,cb,[2,1]);
// size＝大きさ、d＝編めただん数。針もかく
function pieDraw(cv,f,d,big){const x=cv.getContext('2d'),w=cv.width,s=Math.round(w*.88),o=w/2;x.clearRect(0,0,w,cv.height);const at=[(w-s)/2,(cv.height-s)/2];x.drawImage(gBack(pieArt(f,s,d),f.col,.62),...at);if(d>=98)return;x.globalAlpha=.25;x.drawImage(pieArt(f,s,d,true),...at);x.globalAlpha=1;if(d<1)return;
 const a=Math.max(0,d-2)/8*Math.PI/6-Math.PI/2,L=[s*.03,s*.54].map(r=>[o+r*Math.cos(a),cv.height/2+r*Math.sin(a)]),t=w*(big?.022:.04);x.lineCap='round';for(const[k,c]of[[1,'#7a4f2b'],[.6,'#e8c48c']]){x.strokeStyle=c;x.lineWidth=t*k;x.beginPath();x.moveTo(...L[0]);x.lineTo(...L[1]);x.stroke()}x.fillStyle='#c93a56';x.beginPath();x.arc(...L[1],t*.85,0,7);x.fill()}
// レッスンの絵。n＝何時間分
function piePut(el,n){const cv=newCv(560,560);cv.className='fab pie';cv.setAttribute('role','img');cv.setAttribute('aria-label',n===12?'12こならんで、丸くなった編み地':`丸の12分の${n}まで編んだところ`);el.replaceChildren(cv);pieFlat(f=>pieDraw(cv,f,n===12?98:2+n*8,true))}
let PTH=null;
function pieThumb(rows,col){const cv=newCv(280,280);const put=()=>cv.getContext('2d').drawImage(PTH,0,0);if(PTH)put();else pieFlat(f=>{if(!PTH){PTH=newCv(280,280);PTH.getContext('2d').drawImage(gBack(pieArt(f,264),f.col,.62),8,8)}put()});return cv}
const GD=new Map();
// できあがりの絵を el に出す。場所の大きさは、先に決めておく（絵がとどいた時に、画面が動かないように）
function gDone(el,key){const p=PAT[key],D=GDRAW[key],nr=p.rows.length,nc=p.rows[0].length,[w,h]=D||[nc*44+40,nr*34+70],cv=newCv(Math.min(w,800),Math.round(h*Math.min(1,800/w)));cv.className='g-cv';cv.setAttribute('role','img');cv.setAttribute('aria-label',`「${p.name}」のできあがりの絵`);cv.style.setProperty('--r',w/h);el.replaceChildren(cv);
 // きみの目の数や回数が多い時も、できあがりの絵は、模様が見える大きさまで（見本の数）にする
 gFlat(key,1,f=>{const old=GD.get(key);if(old&&old.f===f)return cv.getContext('2d').drawImage(old.cv,0,0);
  if(!D)return cv.getContext('2d').drawImage(f.cv,0,0,cv.width,cv.height);
  const o=newCv(w,h),x=o.getContext('2d');x.imageSmoothingQuality='high';D[2](x,f,()=>{GD.set(key,{f,cv:o});cv.getContext('2d').drawImage(o,0,0)})},p.loop?[2,p.pie?1:12]:[5,0])}
// ミトンの、編んでいる途中。face（正面から見た編み地）を、手（1〜58だんめ）、親指（59〜72だんめ）の順に、はっきりさせる
function gMit(cv,f,d,big){const x=cv.getContext('2d'),N=f.rows.length,nc=f.rows[0].length,s=Math.min(cv.width*.92/f.cv.width,cv.height*.97/f.cv.height),W=44*f.q*s,H=34*f.qy*s,ox=(cv.width-f.cv.width*s)/2,oy=(cv.height-f.cv.height*s)/2,bot=oy+f.cv.height*s-35*f.qy*s,right=ox+f.cv.width*s-20*f.q*s,h=Math.min(d,N),t=Math.max(0,d-N),ho=M17.hold-1,Y=r=>bot-(r-.36)*H,X=c=>right-c*W;
 const im=(a,...q)=>{x.save();x.globalAlpha=a;x.beginPath();for(const r of q)x.rect(...r);x.clip();x.drawImage(f.cv,ox,oy,f.cv.width*s,f.cv.height*s);x.restore()};x.clearRect(0,0,cv.width,cv.height);x.imageSmoothingQuality='high';
 // はっきり見せる所：手は左、親指は右（すきまの 6.5目めで分ける）。まちは、手といっしょに編む
 const mx=X(6.5),yh=Y(h),yt=Y(t?ho+t:Math.min(h,ho)),all=t>=M17.th-N;if(all)return im(1,[0,0,cv.width,cv.height]);
 im(.22,[0,0,mx,yh],[mx,0,cv.width-mx,yt]);if(d<1)return;im(1,[0,yh,mx,cv.height],[mx,yt,cv.width-mx,cv.height]);
 // 針。いま編んでいる所の、いちばん上に
 const r=t?ho+t:h,row=f.rows[r-1],on=[...row].flatMap((c,i)=>c===' '||(t?i>6:r>ho&&i<7)?[]:[i]);if(!on.length)return;const a=X(on[on.length-1]+1),b=X(on[0]),k=Math.max(H*.42,cv.width*.022),e=Math.max(W*.9,cv.width*.05),ny=Y(r)-k*.55,L=Math.max(k,a-e),Q=Math.min(cv.width-k,b+e);
 x.lineCap='round';for(const[w,c]of[[k,'#7a4f2b'],[k*.62,'#e8c48c']]){x.strokeStyle=c;x.lineWidth=w;x.beginPath();x.moveTo(L,ny);x.lineTo(Q,ny);x.stroke()}}
function gNow(cv,key,at,d,big){if(PAT[key].pie)return pieFlat(f=>pieDraw(cv,f,d,big));const run=f=>(key==='mitten'?gMit:gGrow)(cv,f,d,big);gFlat(key,at,run)}
// ---- 編むモードの部品 ----
let gWait=(()=>{try{return JSON.parse(localStorage.getItem('amizu.goal'))||{}}catch(e){}return{}})(),gParty='';
const gMark=(k,v)=>{if(!!gWait[k]===v)return;v?gWait[k]=1:delete gWait[k];try{localStorage.setItem('amizu.goal',JSON.stringify(gWait))}catch(e){}};
// 編み終わったけれど、「編めた！」が、まだ
const gPend=k=>!S.done[k]||!!gWait[k];
const gName=k=>GSHAPE[k]?GSHAPE[k].t:'できあがりの編み地';
const gStart=k=>`<figure class="g-card"><figcaption>これを編むよ<b>${gName(k)}</b></figcaption><div data-gd></div><p>${GSHAPE[k]?GSHAPE[k].s+'<br>':''}${GNOTE}</p></figure>`;
const gMini=(k,c)=>`<button class="g-mini" id="gm" aria-label="編めた所の絵を、大きく見る。あと${c.all-c.d}だん"><canvas width="192" height="192"></canvas><span>${c.d<c.all?`あと${c.all-c.d}だん`:'大きく見る'}</span></button>`;
const gWin=(k,two)=>`<div class="g-win${gParty===k?' new':''}"><div class="g-pop" aria-hidden="true">${rep(16,i=>`<u style="left:${(i*41+7)%100}%;--d:${(i*7%10)/10}s;--c:${['#e88c91','#f0c05a','#8fc3a0','#8fb4dc','#b9a2dd'][i%5]}"></u>`).join('')}</div><figure class="g-card"><figcaption>${two?(RND?'2つそろった！':'2枚そろった！'):'かんせい！'}<b>${gName(k)}</b></figcaption><div data-gd></div><p>${GNOTE}</p></figure>${tale([['p','やった@！<br>すごい@！'],['b','図が、ほんものになった@！'],['k','ばんざい@！ お祝いに、うたう@♪'],['m','さいごまで、よくがんばったの@。おめでとうなの@！']])}</div>`;
function gBind(k,at){const e=$('[data-gd]');if(e)gDone(e,k);const b=$('#gm');if(!b)return;const c=gCount(PAT[k],at);gNow(b.firstChild,k,at,c.d);b.addEventListener('click',()=>gOpen(k,at,c))}
const gDlg=document.createElement('dialog');gDlg.id='goal';gDlg.innerHTML='<div></div>';document.body.append(gDlg);gDlg.addEventListener('click',e=>{if(e.target===gDlg||e.target.closest('[data-x]'))gDlg.close()});addEventListener('hashchange',()=>{if(gDlg.open)gDlg.close()});
function gOpen(k,at,c){const p=PAT[k],full=c.d>=c.all;gDlg.firstChild.innerHTML=`<h2>${full?'さいごのだんまで、編めた！':`${c.d}だん、編めたよ`}</h2><canvas class="g-cv g-grow" width="720" height="720" role="img" aria-label="編めた所までの絵"></canvas><p class="note">${full?'しあげをしたら、できあがり。':`はっきり見える所が、編めた所。うすい所は、これから編む所。${p.loop?p.sts?'きみの計算では、':'見本の長さまで、':''}あと<b>${c.all-c.d}だん</b>。`}</p>${GSHAPE[k]?`<h2>できあがると、こうなるよ</h2><div data-gd></div><p class="note">${GSHAPE[k].s}</p>`:''}<p class="note">${GNOTE}</p><div class="row"><button class="go" data-x>とじる</button></div>`;
 gNow(gDlg.querySelector('.g-grow'),k,at,c.d,true);const e=gDlg.querySelector('[data-gd]');if(e)gDone(e,k);gDlg.showModal();gDlg.scrollTop=0}
