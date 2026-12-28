/* きせかえの「エフェクト」。体のまわりで動く小さな絵（きらきら、ハート、花びら…）。chara.js が、体をかいたすぐあとに、同じ canvas にかく。
   ・だから、DOM は増えず、かく回数も今までと同じ。キャラが出る所には、どこでもつく
   ・顔の前は通らない: のぼる物・ふる物は、体の前では左右のはしだけ。まわる物は、頭のうしろと、おなかの前を通る
   ・動きをへらす設定の時は、止まった絵になる
   FX: [動き方, 数, 大きさ（体の箱が1）, 1まわりの秒数]。絵は img/wear/fx-名前-p.webp（tools/forest-art/fx.py） */
const FX={'fx-kira':['tw',10,.15,2.6],'fx-heart':['up',9,.135,5],'fx-petal':['down',10,.11,6.5],'fx-snow':['down',11,.11,8],'fx-leaf':['down',9,.135,6],'fx-note':['up',8,.15,5.5],'fx-bubble':['up',9,.15,7],
 'fx-hotaru':['ring',8,.2,11],'fx-yarn':['yarn',3,.17,7],'fx-fly':['ring',4,.18,9],'fx-moon':['ring',6,.15,10],'fx-awai':['kie',15,.15,6.5],'fx-kaze':['kaze',8,.15,7.5],'fx-sora':['ring',6,.2,10]},FXT=['#e0607a','#f0b84a','#5fa9b0'];
const fxR=(i,k)=>{const v=Math.sin(i*127.1+k*311.7)*43758.5453;return v-Math.floor(v)};      // いつも同じ、ばらばらの数（0〜1）
// x=canvas, im=小さな絵のならび, X Y=canvas の左上の場所, u=体の箱の大きさ（px）, t=秒, al=こさ, few=小さい時は数をへらす
function fxDraw(x,id,im,X,Y,u,t,al,few){const[mo,n0,s0,T]=FX[id],n=mo==='yarn'?n0:few?Math.ceil(n0*.6):n0,sz=few?s0*1.25:s0,c=im.naturalHeight,kinds=im.naturalWidth/c;
 const at=front=>x.globalCompositeOperation=front?'source-over':'destination-over';
 const put=(k,px,py,s,rot,a,sx=1)=>{if(a<=.01)return;x.globalAlpha=Math.min(1,a)*al;x.setTransform(Math.cos(rot)*u*s*sx,Math.sin(rot)*u*s*sx,-Math.sin(rot)*u*s,Math.cos(rot)*u*s,(px-X)*u,(py-Y)*u);x.drawImage(im,k%kinds*c,0,c,c,-.5,-.5,1,1)};
 x.save();
 for(let i=0;i<n;i++){const L=t/(T*(.85+fxR(i,1)*.3))+i/n+fxR(i,2)*.3,q=L-Math.floor(L),j=i+Math.floor(L)*17,front=i%2===0,sd=i%4<2?-1:1,big=.8+fxR(j,3)*.4;
  if(mo==='tw'){const a=(i+fxR(j,4)*.8)/n*Math.PI*2,r=.40+fxR(j,5)*.1,p=Math.sin(Math.PI*q);at(true);put(i,.5+Math.cos(a)*r*1.02,Math.min(.89,.50+Math.sin(a)*r*.98),sz*big*(.25+.75*p),(fxR(j,6)-.5)*.7+q*.5,p*1.5)}
  else if(mo==='up'||mo==='down'){const y=mo==='up'?.93-q*.95:-.02+q*.95,lane=front?.36+fxR(j,4)*.13:fxR(j,4)*.46,sw=Math.sin(q*Math.PI*(mo==='up'?3:4)+i*2)*(mo==='up'?.025:.04),fade=Math.min(1,q*6,(1-q)*5),r=id==='fx-bubble'?0:mo==='up'?Math.sin(q*9+i)*.25:fxR(j,5)*6.3+q*(sd*2.6);
   at(front);put(i,.5+sd*lane+sw,y,sz*big*(mo==='up'?.65+q*.4:1),r,fade,id==='fx-petal'||id==='fx-leaf'?.55+.45*Math.abs(Math.cos(q*8+i)):1)}
  else if(mo==='kie'){const lane=front?.33+fxR(j,4)*.15:fxR(j,4)*.46;      // ゆっくりのぼりながら、小さくなって、消えていく
   at(front);put(j,.5+sd*(lane+q*.03)+Math.sin(q*5+i*2)*.02,.93-Math.pow(q,.85)*(.55+fxR(j,5)*.4),sz*big*(1.1-q*.65),j%3===2?fxR(j,6)*6.3+q*2.2:0,Math.min(1,q*7)*Math.pow(1-q,.5)*(.85+.15*Math.sin(t*3+i*2)))}
  else if(mo==='ring'){const f=id==='fx-hotaru',a=(i/n+t/T)*Math.PI*2+(f?fxR(i,7)*.7:0),z=Math.sin(a),w=f?Math.sin(t*.9+i*2.1)*.045:Math.sin(a*3+i)*.025,rx=f?.40+fxR(i,4)*.1:.485;
   at(z>0);const s=sz*(1+z*.16)*(f?.75+fxR(i,3)*.5:id==='fx-moon'&&i%3?.72:1);
   put(i,.5+Math.cos(a)*rx,.43+z*.40+w,s,id==='fx-fly'?Math.sin(t*1.7+i)*.18-Math.sin(a)*.35:f?0:Math.sin(t*1.3+i)*.22,f?.35+.65*(.5+.5*Math.sin(t*1.9+i*1.7)):1,id==='fx-fly'?.3+.7*Math.abs(Math.sin(t*5.5+i*1.3)):1)}
  else if(mo==='kaze'){const st=i%2,k=i>>1,a0=(t/T+st/2)*Math.PI*2+Math.sin(t*.5+st*2)*.25,pt=b=>[.5+Math.cos(b)*.485,.52+Math.sin(b)*.30+Math.sin(b*2+st*2+t*.6)*.035];      // 風のすじが2本。葉っぱが、ならんで流れていく。体の前は、おなかの所を通る
   if(!k){x.setTransform(u,0,0,u,-X*u,-Y*u);x.lineCap='round';x.strokeStyle='#a5d99a';for(let g=0;g<16;g++){const b=a0+.15-g*.115,[x0,y0]=pt(b-.12),[x1,y1]=pt(b);x.lineWidth=.011*Math.sin(Math.PI*(g+1)/17);x.globalAlpha=al*.75;at(Math.sin(b)>0);x.beginPath();x.moveTo(x0,y0+.02);x.lineTo(x1,y1+.02);x.stroke()}}
   const a=a0-k*(few?.62:.46)-fxR(i,2)*.12,[px,py]=pt(a);at(Math.sin(a)>0);put(i%4===2?2:k%2,px,py+Math.sin(t*2.1+i*1.7)*.022,sz*(1+Math.sin(a)*.16)*(i%4===2?.7:1),a*1.6+Math.sin(t*1.8+i)*.5,1,i%4===2?1:.55+.45*Math.abs(Math.cos(t*1.3+i)))}
  else{const a=(i/n+t/T)*Math.PI*2,at1=b=>[.5+Math.cos(b)*.47,.80+Math.sin(b)*.095];      // 毛糸玉。うしろに糸をひいて、こしのまわりを回る
   x.setTransform(u,0,0,u,-X*u,-Y*u);x.lineWidth=.017;x.lineCap='round';x.strokeStyle=FXT[i];
   for(let g=9;g>=0;g--){const b=a-.12-g*.13,[x0,y0]=at1(b-.13),[x1,y1]=at1(b);x.globalAlpha=al*(1-g/10);at(Math.sin(b)>0);x.beginPath();x.moveTo(x0,y0+.03+Math.sin(b*9)*.012);x.lineTo(x1,y1+.03+Math.sin((b+.13)*9)*.012);x.stroke()}
   const[px,py]=at1(a);at(Math.sin(a)>0);put(i,px,py-Math.abs(Math.sin(t*3+i))*.025,sz*(1+Math.sin(a)*.14),a*2.2,1)}}
 x.restore()}
