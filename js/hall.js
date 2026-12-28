/* トロフィーを飾る部屋（#hall）。部屋の絵は tools/forest-art/hall.py、中身の表は data.js の HALL。
   えらんでいない場所には、持っているトロフィーを自動でかざる。S.hall に残すのは、自分でえらんだ所だけ（'' は「何も置かない」） */
let hR='',hSaid='',hT=0,hPre=0;
const hallOk=(r,t)=>!r.w||t.sr===r.w||(t.m||'').includes(r.w[0]),hallOpen=(r,st)=>!r.u||!!S.flag['hr.'+r.id]||st[r.u]>=r.at,hallWho=r=>r.c&&(r.c[0]==='day'?['meri','pocha','budou','kuma'][(dayNo(ymd(),'hall')+HALL.indexOf(r))%4]:r.c[0]);
const hallSlots=r=>{const own=TROPHY.filter(t=>hallOk(r,t)&&tier(t.id)),pick=r.sp.map((_,i)=>S.hall[r.id+'.'+i]),used=new Set(pick.filter(Boolean)),rest=own.filter(t=>!used.has(t.id)&&(!r.f||r.f.includes(t.sr))).sort((a,b)=>r.f?r.f.indexOf(a.sr)-r.f.indexOf(b.sr):(b.sr===r.w)-(a.sr===r.w));
 return pick.map(v=>v===''?'':v&&ITEM[v]&&tier(v)?v:(rest.shift()||{id:''}).id)};
const hallCount=st=>HALL.filter(r=>hallOpen(r,st)).reduce((a,r)=>a+hallSlots(r).filter(Boolean).length,0);
// 部屋の中身（絵、トロフィー、人。まだの部屋は、かぎの札）。スワイプの時は、となりの部屋もこれで作る
const hallIn=(r,st)=>{const open=hallOpen(r,st),L=open?hallSlots(r):[],next=TROPHY.filter(t=>hallOk(r,t)&&(!r.f||r.f.includes(t.sr))&&!tier(t.id)&&t.g.length===1);
 return`<div class="h-in">${open?`<img class="h-bg" src="img/hall/${r.id}.webp?v=1" alt="${r.n}" width="1000" height="1500">
 ${r.hot.map(([x,y,w,h],i)=>`<button class="h-hot" data-h="${i}" style="left:${x}%;top:${y}%;width:${w}%;height:${h}%" aria-label="しらべる ${i+1}"></button>`).join('')}
 ${r.sp.map(([x,y,s],i)=>{const id=L[i],t=ITEM[id]||next[L.slice(0,i).filter(v=>!v).length];if(!t)return`<button class="h-s none" data-i="${i}" style="left:${x}%;top:${y}%;width:${s*1.5}%;aspect-ratio:1.6;z-index:${Math.round(y)}" aria-label="トロフィーを置く">＋</button>`;const[w,h]=SIZE[art(t.id)],q=Math.min(1,2.45/h,2.3/w);return`<button class="h-s ${id?'':'yet'}" data-i="${i}" ${id?'':`data-n="${t.id}"`} style="left:${x}%;top:${y}%;width:${(w*q*s).toFixed(1)}%;aspect-ratio:${w}/${h};z-index:${Math.round(y)}" aria-label="${id?t.n:'まだもらっていないトロフィー。もらい方を見る'}"><img src="${pic(t.id)}" alt=""></button>`}).join('')}
 ${r.c?`<div class="h-c" style="left:${r.c[1]}%;top:${r.c[2]}%;width:${r.c[3]}%"><p hidden></p>${chara(hallWho(r))}</div>`:''}`:`<div class="h-lock"><i class="key"></i><h2>${r.n}</h2><p>${r.d}</p><p>あと<strong>${r.at-st[r.u]}</strong>${r.lt}、ひらくよ</p><i class="bar"><i style="width:${Math.min(100,st[r.u]/r.at*100)}%"></i></i></div>`}</div>`};
function hallPage(){const st=stats(),H=$id('hall');checkBadges();if(!HALL.some(r=>r.id===hR))hR=HALL[0].id;const r=HALL.find(x=>x.id===hR),open=hallOpen(r,st);if(open&&r.u&&!S.flag['hr.'+r.id])flag('hr.'+r.id);const L=hallSlots(r),n=L.filter(Boolean).length,keep=H.querySelector('.h-t')?.scrollLeft||0;
 H.style.setProperty('--hb',r.bg);
 H.innerHTML=`<div class="h-top"><a class="h-x" href="#room" aria-label="へやにもどる">‹</a><div class="h-t">${HALL.map(q=>`<button data-r="${q.id}" aria-pressed="${q===r}">${hallOpen(q,st)?'':'<i class="key" aria-label="まだ開いていない"></i>'}${q.s}</button>`).join('')}</div></div>
 ${hallIn(r,st)}${open?`<p class="chip h-n"><b>${r.n}</b>${n} / ${r.sp.length}</p>`:''}`;
 {const T=H.querySelector('.h-t'),b=T.querySelector('[aria-pressed=true]'),x=b.offsetLeft-T.offsetLeft;T.scrollLeft=Math.max(Math.min(keep,x-24),x+b.offsetWidth+24-T.clientWidth)}      // えらんだ部屋の札を、いつも見える所に
 const on1=(s,f)=>H.querySelectorAll(s).forEach(b=>b.onclick=()=>f(b));
 on1('[data-r]',b=>{hR=b.dataset.r;hallPage()});on1('[data-h]',b=>{const i=+b.dataset.h,k='h.'+r.id+'.'+i,nw=!S.flag[k];flag(k);hallSay(r,r.hot[i][4]);if(nw)checkBadges()});
 on1('.h-s',b=>{const i=+b.dataset.i,id=L[i];if(b.dataset.n)return trophyDlg(ITEM[b.dataset.n]);if(!id)return hallPick(r,i,'');const t=ITEM[id],k=tier(id);
  say2(`<div class="big-it">${itemPic(t)}</div><h2>${t.n}${t.g.length===3?`（${RANK[k]}）`:''}</h2><p>${t.d}</p>${typeof S.seen[id+'.'+k]==='string'?`<p class="note">${md(S.seen[id+'.'+k])}にもらったよ</p>`:''}<div class="row"><button data-x="">とじる</button><button class="go" data-x="c">かざる物をかえる</button></div>`,()=>hallPick(r,i,id))});
 const c=H.querySelector('.h-c canvas');if(c)c.addEventListener('click',()=>hallSay(r))
 // ほかの部屋へ、すぐうつれるように、ひらいている部屋の絵も先に読んでおく（1回だけ）
 if(!hPre&&!saver()){hPre=1;const bg=H.querySelector('.h-bg'),go=()=>HALL.forEach(q=>{if(q!==r&&hallOpen(q,st))new Image().src=`img/hall/${q.id}.webp?v=1`});if(bg)bg.complete?go():bg.addEventListener('load',go,{once:true})}}
function hallPick(r,i,cur){const L=TROPHY.filter(t=>hallOk(r,t)&&tier(t.id)),now=hallSlots(r);
 sheet.firstElementChild.innerHTML=`<h2>かざるトロフィー</h2>${L.length?'':'<p>この部屋にかざれるトロフィーは、まだないよ。編んで集めよう。</p>'}${cur?OFF_NOTE:''}${L.some(t=>t.id!==cur&&now.includes(t.id))?MOVE_NOTE:''}<div class="grid">${L.map(t=>pickBtn(t,cur,t.id!==cur&&now.includes(t.id)?'この部屋<wbr>にあるよ':'')).join('')}</div><div class="row"><button data-z>とじる</button></div>`;
 sheet.querySelectorAll('[data-i]').forEach(b=>b.onclick=()=>{const v=b.dataset.i===cur?'':b.dataset.i,j=now.indexOf(v);now.forEach((x,q)=>{if(x)S.hall[r.id+'.'+q]=x});if(v&&j>=0&&j!==i)S.hall[r.id+'.'+j]=cur;S.hall[r.id+'.'+i]=v;save();sheet.close();hallPage()});
 sheet.querySelector('[data-z]').onclick=()=>sheet.close();sheet.showModal()}
// この部屋の人のおしゃべり。かざってあるトロフィーのことも話す
function hallSay(r,t){const p=$id('hall').querySelector('.h-c p');if(!p){if(t)say2(`<p>${t.replace(/@/g,'')}</p><div class="row"><button class="go" data-x="">とじる</button></div>`);return}const w=hallWho(r);
 if(!t){const L=[...r.talk,...hallSlots(r).filter(Boolean).map(id=>`「${ITEM[id].n}」、${['見るたびに、うれしい@','がんばったしるし@','いい場所にかざってくれた@'][dayNo(ymd(),id)%3]}！`)].filter(x=>x!==hSaid);t=L[Math.floor(Math.random()*L.length)]}hSaid=t;p.textContent=t.replace(/@/g,END[w]);p.hidden=false;clearTimeout(hT);hT=setTimeout(()=>{p.hidden=true},6000)}
// 左右のスワイプで、となりの部屋へ（ならびは上の札と同じ。はしの部屋では、少しだけ動いてもどる）
// 上の札は自分で横に動くので、のぞく。画面のはし（HE）から始まった指は、Android の「もどる」なので、さわらない
{const H=$id('hall'),HE=24;let g=null,busy=false,end=-1e4;
 const put=(q,x)=>{q.cur.style.translate=x+'px';for(const d in q.pn)q.pn[d].style.translate=x+d*q.w+'px'};
 const side=(q,d)=>{const r=HALL[HALL.findIndex(x=>x.id===hR)+d];if(!r||q.pn[d])return r;const e=document.createElement('div');e.className='h-pn';e.inert=true;e.style.setProperty('--hb',r.bg);e.innerHTML=hallIn(r,stats());H.append(e);q.pn[d]=e;return r};
 const done=q=>{for(const d in q.pn)q.pn[d].remove();q.cur.style.translate=q.cur.style.transition=''};
 // d=行く向き（1=右の部屋、-1=左の部屋、0=もとにもどる）
 const finish=(q,d)=>{if(!q.on)return;if(!q.cur.isConnected)return done(q);busy=true;const ms=still.matches?0:220;
  for(const e of[q.cur,...Object.values(q.pn)])e.style.transition=`translate ${ms}ms ease-out`;put(q,-d*q.w);
  setTimeout(()=>{busy=false;if(!d||!q.cur.isConnected)return done(q);
   // 新しい部屋の絵が出るまで、動かしてきた絵を上にのせておく（ちらつかないように）
   const p=q.pn[d];hR=HALL[HALL.findIndex(x=>x.id===hR)+d].id;hallPage();const bg=H.querySelector('.h-bg');if(!bg||!p.querySelector('.h-bg')?.complete)return;H.append(p);const off=()=>requestAnimationFrame(()=>requestAnimationFrame(()=>p.remove()));bg.decode().then(off,off)},ms)};
 H.addEventListener('pointerdown',e=>{if(!e.isPrimary){if(g)finish(g,0);g=null;return}
  g=null;const w=H.clientWidth;if(busy||e.pointerType==='mouse'||e.target.closest('.h-top')||e.clientX<HE||e.clientX>w-HE||(window.visualViewport&&visualViewport.scale>1.01))return;
  g={id:e.pointerId,x:e.clientX,y:e.clientY,w,on:false,pn:{},cur:H.querySelector('.h-in'),tr:[[e.timeStamp,0]]}});
 H.addEventListener('pointermove',e=>{const q=g;if(!q||e.pointerId!==q.id)return;let x=e.clientX-q.x;
  if(!q.on){const y=Math.abs(e.clientY-q.y);if(Math.max(Math.abs(x),y)<10)return;if(y>Math.abs(x)||!q.cur.isConnected){g=null;return}H.querySelectorAll('.h-pn').forEach(e=>e.remove());q.on=true;q.x+=Math.sign(x)*10;x=e.clientX-q.x}
  if(!q.cur.isConnected){done(q);g=null;return}
  q.dx=x;q.tr.push([e.timeStamp,x]);if(q.tr.length>12)q.tr.shift();put(q,x&&!side(q,x<0?1:-1)?x*.25:x)});
 H.addEventListener('pointerup',e=>{const q=g;if(!q||e.pointerId!==q.id)return;g=null;if(!q.on)return;end=e.timeStamp;
  const t=q.tr.find(a=>e.timeStamp-a[0]<100),v=t&&e.timeStamp>t[0]?(q.dx-t[1])/(e.timeStamp-t[0]):0,s=Math.sign(q.dx),far=Math.abs(q.dx)>q.w*.25&&v*s>-.2,fast=Math.abs(q.dx)>24&&v*s>.3;
  finish(q,s&&(far||fast)&&side(q,-s)?-s:0)});
 H.addEventListener('pointercancel',e=>{const q=g;if(!q||e.pointerId!==q.id)return;g=null;finish(q,0)});
 H.addEventListener('click',e=>{if(e.timeStamp-end<300){e.stopPropagation();e.preventDefault()}},true);   // スワイプのおわりを、おしたことにしない
 // 指2本で大きくしている間は、ふつうに動かして見られるように
 if(window.visualViewport)visualViewport.addEventListener('resize',()=>{H.style.touchAction=visualViewport.scale>1.01?'auto':''})}
