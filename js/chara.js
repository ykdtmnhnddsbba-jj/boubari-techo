// メリ・ぽちゃまる・ぶどうくん。1枚の絵を細かい網目で曲げて動かす（呼吸・ゆれ・手ふり・ジャンプ・まばたき）。
// 絵: img/<名前>.webp（ふつう）と <名前>_happy.webp（うれしい）。2枚は顔だけがちがい、体の位置は同じ。
const NAME={meri:'メリ',pocha:'ぽちゃまる',budou:'ぶどうくん'},END={meri:'めり',pocha:'ぽちゃ',budou:'ぶど'};   // END は語尾。セリフの @ がこれになる
const RIG={                                    // 位置は絵の左上を0、右下を1とした割合
 meri:{L:[.33,.655],R:[.665,.655],y:[.62,.65,.725,.76],reach:.055,neck:.60,eyes:[.41,.54]},
 pocha:{L:[.36,.735],R:[.64,.735],y:[.668,.70,.785,.83],reach:.07,neck:.57,eyes:[.59,.67]},
 budou:{L:[.375,.80],R:[.63,.80],y:[.74,.86,.97,1],reach:.10,neck:.45,eyes:[.255,.315],amp:.4}};
const chara=(who,joy)=>`<canvas class="chara" width="8" height="8" data-who="${who}" data-joy="${joy?1:0}" role="img" aria-label="${NAME[who]}"></canvas>`;
const still=matchMedia('(prefers-reduced-motion: reduce)'),PIC={},M=new WeakMap();
for(const w in RIG)PIC[w]=['','_happy'].map(s=>{const i=new Image();i.src=`img/${w}${s}.webp?v=20261222b`;return i});
// ---- きせかえ。小物を、もとの絵（2枚とも）に重ねてから動かすので、ジャンプやまばたきでも、ずれない ----
// SPOT: つける場所 [よこ, たて, 大きさの倍率]。PLACE: 小物ごとの [よこずれ, たてずれ, はば, かたむき]
const SPOT={pocha:{H:[.5,.13,1],N:[.4935,.70,1],G:[[.307,.713],[.673,.715]],Gs:1,B:[.415,.845,1]}};
const PLACE={'rib-red':[.17,.055,.27,.32],'rib-sky':[.17,.055,.27,.32],star:[.19,.09,.17,.25],beret:[.06,.012,.40,.14],cap:[0,.045,.31,0],crownf:[0,.055,.60,0],pins:[.17,.05,.22,0],grad:[0,.015,.40,-.06],king:[0,.012,.28,0],santa:[.02,.04,.33,.05],
 tie:[0,.055,.19,0],bell:[0,.055,.34,0],'muff-red':[0,.115,.36,0],'muff-rib':[0,.115,.36,0],'muff-rope':[0,.115,.36,0],lace:[0,.05,.35,0],wrist:[0,0,.10,0],'mitt-red':[0,0,.105,0],'mitt-sky':[0,0,.105,0],'b-heart':[0,0,.105,-.12],'b-flower':[0,0,.12,0],'b-meri':[0,0,.13,0],'b-yarn':[0,0,.13,0],'b-key':[0,0,.13,0]};
const WI={},DR={};let tryOn=null;                    // tryOn=お店でためしに着ている小物 {who, 種類:小物のID（''は、はずした所）}
const worn=(w,k)=>{if(tryOn&&tryOn.who===w&&k in tryOn)return tryOn[k];const v=S.wear&&S.wear[w+'.'+k];return v&&ITEM[v]&&owned(ITEM[v])?v:''};
function dress(w){if(!SPOT[w])return'';const ids=['N','G','B','H'].map(k=>worn(w,k)),key=ids.join();if((DR[w]?DR[w].key:',,,')===key)return key;
 const L=ids.filter(Boolean).map(id=>WI[id]||(WI[id]=Object.assign(new Image(),{src:`img/wear/${id}.webp?v=1`})));if(L.some(i=>!i.complete))return DR[w]?DR[w].key:',,,';      // 絵がとどくまで、前の姿のまま
 const P=SPOT[w];const hd=ids[3]&&WI[ids[3]],hp=hd&&PLACE[ids[3]];     // ぼうしの上が切れないように、ジャンプの高さをおさえる
 DR[w]={key,top:hd&&hd.naturalWidth?P.H[1]+hp[1]*P.H[2]-hp[2]*P.H[2]*hd.naturalHeight/hd.naturalWidth/2:1,pic:PIC[w].map(base=>{const c=document.createElement('canvas'),n=c.width=c.height=640,x=c.getContext('2d');x.drawImage(base,0,0,n,n);
  for(const id of ids){const im=WI[id];if(!id||!im.naturalWidth)continue;const k=ITEM[id].k,[dx,dy,wd,rt]=PLACE[id],put=(px,py,q,r,flip)=>{const a=wd*q*n,b=a*im.naturalHeight/im.naturalWidth;x.save();x.translate(px*n,py*n);if(flip)x.scale(-1,1);x.rotate(r);x.drawImage(im,-a/2,-b/2,a,b);x.restore()};
   if(k==='G')P.G.forEach(([px,py],i)=>put(px,py,P.Gs,id==='wrist'?-1.35:-1.3,i===1));else{const[px,py,q]=P[k];put(px+dx*q,py+dy*q,q,rt)}}
  return c})};if(GL)GL.forget(w);return key}
const look=w=>DR[w]?DR[w].pic:PIC[w];
const ready=w=>PIC[w].every(i=>i.complete&&i.naturalWidth);

// ---- WebGL。使えない端末では、曲げずに絵をそのまま動かす ----
const GL=(()=>{const cv=document.createElement('canvas');cv.width=cv.height=512;
 const g=cv.getContext('webgl',{alpha:true,premultipliedAlpha:true,antialias:false});if(!g)return null;
 const vs=`attribute vec2 p;varying vec2 v;uniform vec4 b,arm,yy;uniform vec3 k;uniform float neck,reach;uniform vec2 wave;
 void turn(inout vec2 q,vec2 o,float s,float a){float w=smoothstep(0.,reach,(q.x-o.x)*s)*smoothstep(yy.x,yy.y,q.y)*(1.-smoothstep(yy.z,yy.w,q.y));a*=w;vec2 d=q-o;q=o+vec2(d.x*cos(a)-d.y*sin(a),d.x*sin(a)+d.y*cos(a));}
 void main(){v=p;vec2 q=p;turn(q,arm.xy,-1.,wave.x);turn(q,arm.zw,1.,wave.y);
  float up=clamp((.92-q.y)/.82,0.,1.),h=smoothstep(neck+.06,neck-.25,q.y);
  q.x+=b.x*up*up+b.y*h*(.4+.6*up);q.y+=b.y*(q.x-.5)*h*.5;
  q=vec2(.5+(q.x-.5)*k.x,.92+(q.y-.92)*k.y-k.z);
  gl_Position=vec4(q.x*2.-1.,1.-q.y*2.,0.,1.);}`;
 const fs=`precision mediump float;varying vec2 v;uniform sampler2D a,c;uniform float joy,blink;uniform vec2 eyes;
 void main(){float e=smoothstep(eyes.x-.02,eyes.x,v.y)*(1.-smoothstep(eyes.y,eyes.y+.02,v.y));gl_FragColor=mix(texture2D(a,v),texture2D(c,v),max(joy,blink*e));}`;
 const P=g.createProgram();for(const[t,s]of[[g.VERTEX_SHADER,vs],[g.FRAGMENT_SHADER,fs]]){const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS)){console.warn(g.getShaderInfoLog(o));return null}g.attachShader(P,o)}
 g.linkProgram(P);if(!g.getProgramParameter(P,g.LINK_STATUS))return null;g.useProgram(P);
 const n=36,a=[];for(let y=0;y<n;y++)for(let x=0;x<n;x++){const q=(i,j)=>a.push((x+i)/n,(y+j)/n);q(0,0);q(1,0);q(0,1);q(0,1);q(1,0);q(1,1)}
 g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array(a),g.STATIC_DRAW);const l=g.getAttribLocation(P,'p');g.enableVertexAttribArray(l);g.vertexAttribPointer(l,2,g.FLOAT,false,0,0);
 g.enable(g.BLEND);g.blendFunc(g.ONE,g.ONE_MINUS_SRC_ALPHA);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);
 const u=Object.fromEntries(['b','arm','yy','k','neck','reach','wave','a','c','joy','blink','eyes'].map(x=>[x,g.getUniformLocation(P,x)])),T={};let dead=false;
 cv.addEventListener('webglcontextlost',()=>{dead=true});
 const load=w=>T[w]=look(w).map(i=>{const t=g.createTexture();g.bindTexture(g.TEXTURE_2D,t);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,i);for(const[k,v]of[[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE],[g.TEXTURE_MIN_FILTER,g.LINEAR]])g.texParameteri(g.TEXTURE_2D,k,v);return t});
 return{cv,forget(w){if(T[w])T[w].forEach(t=>g.deleteTexture(t));T[w]=null},draw(w,s,m){if(dead)return false;const r=RIG[w];try{const t=T[w]||load(w);t.forEach((x,i)=>{g.activeTexture(g.TEXTURE0+i);g.bindTexture(g.TEXTURE_2D,x)})}catch(e){dead=true;return false}
  g.viewport(0,512-s,s,s);g.clearColor(0,0,0,0);g.clear(g.COLOR_BUFFER_BIT);
  g.uniform1i(u.a,0);g.uniform1i(u.c,1);g.uniform4f(u.b,m.sway,m.head,0,0);g.uniform4f(u.arm,...r.L,...r.R);g.uniform4f(u.yy,...r.y);g.uniform3f(u.k,m.sx,m.sy,m.up);
  g.uniform1f(u.neck,r.neck);g.uniform1f(u.reach,r.reach);g.uniform2f(u.wave,m.wave,-m.wave);g.uniform1f(u.joy,m.joy);g.uniform1f(u.blink,m.blink);g.uniform2f(u.eyes,...r.eyes);
  g.drawArrays(g.TRIANGLES,0,n*n*6);return true}}})();

// ---- 動き。画面にいる全員を1つのループで描く ----
function hop(el){const m=M.get(el);if(m)m.hop=performance.now()}
function animate(t){
 for(const el of document.querySelectorAll('.chara')){const w=el.dataset.who;if(!ready(w))continue;const dk=dress(w);
  let m=M.get(el);if(!m){m={s:{meri:0,pocha:1.7,budou:3.1}[w],hop:el.dataset.joy==='1'?t:-9e9,next:t+1200+Math.random()*2500,joy:el.dataset.joy==='1'?1:0,x:el.getContext('2d')};M.set(el,m);el.addEventListener('click',()=>hop(el))}
  const box=el.getBoundingClientRect();if(!box.width||box.bottom<0||box.top>innerHeight)continue;
  const s=Math.min(512,Math.max(16,Math.round(box.width*Math.min(devicePixelRatio||1,2)))),same=el.width===s;if(!same)el.width=el.height=s;
  if(still.matches&&same&&m.drawn&&m.dk===dk&&t-m.hop>2000&&m.joy===(el.dataset.joy==='1'?1:0))continue;
  const h=(t-m.hop)/1000,glad=h<1.6||el.dataset.joy==='1',mv=still.matches?0:1,a=t/1000+m.s;
  m.joy+=((glad?1:0)-m.joy)*.35;if(Math.abs(m.joy-(glad?1:0))<.02||!mv)m.joy=glad?1:0;
  const live=h<1.2?1-h/1.2:0,J=mv*Math.abs(Math.sin(h/1.2*Math.PI*3))*live,sq=mv*Math.cos(h/1.2*Math.PI*6)*.07*live,b=mv*Math.sin(a*2.1);
  if(t>m.next+150)m.next=t+(Math.random()<.2?220:1800+Math.random()*3200);
  const f={sway:mv*Math.sin(a*1.05)*.016,head:mv*(Math.sin(a*1.05-.7)*.022+Math.sin(a*2.1)*.004),sx:1-b*.007+sq*.8,sy:1+b*.013-sq,up:Math.min(J*.075,DR[w]?Math.max(.012,DR[w].top-.012):1),joy:m.joy,blink:mv&&t>m.next?1:0,wave:(RIG[w].amp||1)*mv*(glad?.16+Math.sin(t/95)*.24:b*.05)};
  m.x.clearRect(0,0,s,s);
  if(GL&&GL.draw(w,s,f))m.x.drawImage(GL.cv,0,0,s,s,0,0,s,s);
  else{m.x.save();m.x.translate(s*.5,s*(.92-f.up));m.x.rotate(f.sway*1.5);m.x.scale(f.sx,f.sy);m.x.drawImage(look(w)[glad?1:0],-s*.5,-s*.92,s,s);m.x.restore()}
  m.drawn=true;m.dk=dk}
 requestAnimationFrame(animate)}
requestAnimationFrame(animate);
