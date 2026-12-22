/* トロフィーを飾る部屋（#hall）。部屋の絵は tools/forest-art/hall.py、中身の表は data.js の HALL。
   えらんでいない場所には、持っているトロフィーを自動でかざる。S.hall に残すのは、自分でえらんだ所だけ（'' は「何も置かない」） */
let hR='',hSaid='',hT=0,hPre=0;
const hallOk=(r,t)=>!r.w||t.sr===r.w||(t.m||'').includes(r.w[0]),hallOpen=(r,st)=>!r.u||!!S.flag['hr.'+r.id]||st[r.u]>=r.at,hallWho=r=>r.c&&(r.c[0]==='day'?['meri','pocha','budou'][(dayNo(ymd(),'hall')+HALL.indexOf(r))%3]:r.c[0]);
const hallSlots=r=>{const own=TROPHY.filter(t=>hallOk(r,t)&&tier(t.id)),pick=r.sp.map((_,i)=>S.hall[r.id+'.'+i]),used=new Set(pick.filter(Boolean)),rest=own.filter(t=>!used.has(t.id)&&(!r.f||r.f.includes(t.sr))).sort((a,b)=>r.f?r.f.indexOf(a.sr)-r.f.indexOf(b.sr):(b.sr===r.w)-(a.sr===r.w));
 return pick.map(v=>v===''?'':v&&ITEM[v]&&tier(v)?v:(rest.shift()||{id:''}).id)};
const hallCount=st=>HALL.filter(r=>hallOpen(r,st)).reduce((a,r)=>a+hallSlots(r).filter(Boolean).length,0);
function hallPage(){const st=stats(),H=$id('hall');checkBadges();if(!HALL.some(r=>r.id===hR))hR=HALL[0].id;const r=HALL.find(x=>x.id===hR),open=hallOpen(r,st);if(open&&r.u&&!S.flag['hr.'+r.id])flag('hr.'+r.id);const L=hallSlots(r),n=L.filter(Boolean).length,next=TROPHY.filter(t=>hallOk(r,t)&&(!r.f||r.f.includes(t.sr))&&!tier(t.id)&&t.g.length===1),keep=H.querySelector('.h-t')?.scrollLeft||0;
 H.style.setProperty('--hb',r.bg);
 H.innerHTML=`<div class="h-top"><a class="h-x" href="#room" aria-label="へやにもどる">‹</a><div class="h-t">${HALL.map(q=>`<button data-r="${q.id}" aria-pressed="${q===r}">${hallOpen(q,st)?'':'<i class="key" aria-label="まだ開いていない"></i>'}${q.s}</button>`).join('')}</div></div>
 <div class="h-in">${open?`<img class="h-bg" src="img/hall/${r.id}.webp?v=1" alt="${r.n}" width="1000" height="1500">
 ${r.hot.map(([x,y,w,h],i)=>`<button class="h-hot" data-h="${i}" style="left:${x}%;top:${y}%;width:${w}%;height:${h}%" aria-label="しらべる ${i+1}"></button>`).join('')}
 ${r.sp.map(([x,y,s],i)=>{const id=L[i],t=ITEM[id]||next[L.slice(0,i).filter(v=>!v).length];if(!t)return`<button class="h-s none" data-i="${i}" style="left:${x}%;top:${y}%;width:${s*1.5}%;aspect-ratio:1.6;z-index:${Math.round(y)}" aria-label="トロフィーを置く">＋</button>`;const[w,h]=SIZE[art(t.id)],q=Math.min(1,2.45/h,2.3/w);return`<button class="h-s ${id?'':'yet'}" data-i="${i}" ${id?'':`data-n="${t.id}"`} style="left:${x}%;top:${y}%;width:${(w*q*s).toFixed(1)}%;aspect-ratio:${w}/${h};z-index:${Math.round(y)}" aria-label="${id?t.n:'まだもらっていないトロフィー。もらい方を見る'}"><img src="${pic(t.id)}" alt=""></button>`}).join('')}
 ${r.c?`<div class="h-c" style="left:${r.c[1]}%;top:${r.c[2]}%;width:${r.c[3]}%"><p hidden></p>${chara(hallWho(r))}</div>`:''}`:`<div class="h-lock"><i class="key"></i><h2>${r.n}</h2><p>${r.d}</p><p>あと<strong>${r.at-st[r.u]}</strong>${r.lt}、ひらくよ</p><i class="bar"><i style="width:${Math.min(100,st[r.u]/r.at*100)}%"></i></i></div>`}</div>${open?`<p class="chip h-n"><b>${r.n}</b>${n} / ${r.sp.length}</p>`:''}`;
 {const T=H.querySelector('.h-t'),b=T.querySelector('[aria-pressed=true]'),x=b.offsetLeft-T.offsetLeft;T.scrollLeft=Math.max(Math.min(keep,x-24),x+b.offsetWidth+24-T.clientWidth)}      // えらんだ部屋の札を、いつも見える所に
 const on1=(s,f)=>H.querySelectorAll(s).forEach(b=>b.onclick=()=>f(b));
 on1('[data-r]',b=>{hR=b.dataset.r;hallPage()});on1('[data-h]',b=>{const i=+b.dataset.h,k='h.'+r.id+'.'+i,nw=!S.flag[k];flag(k);hallSay(r,r.hot[i][4]);if(nw)checkBadges()});
 on1('.h-s',b=>{const i=+b.dataset.i,id=L[i];if(b.dataset.n)return trophyDlg(ITEM[b.dataset.n]);if(!id)return hallPick(r,i,'');const t=ITEM[id],k=tier(id);
  say2(`<div class="big-it">${itemPic(t)}</div><h2>${t.n}${t.g.length===3?`（${RANK[k]}）`:''}</h2><p>${t.d}</p>${typeof S.seen[id+'.'+k]==='string'?`<p class="note">${md(S.seen[id+'.'+k])}にもらったよ</p>`:''}<div class="row"><button data-x="">とじる</button><button class="go" data-x="c">かざる物をかえる</button></div>`,()=>hallPick(r,i,id))});
 const c=H.querySelector('.h-c canvas');if(c)c.addEventListener('click',()=>hallSay(r))
 // ほかの部屋へ、すぐうつれるように、ひらいている部屋の絵も先に読んでおく（1回だけ）
 if(!hPre&&!saver()){hPre=1;const bg=H.querySelector('.h-bg'),go=()=>HALL.forEach(q=>{if(q!==r&&hallOpen(q,st))new Image().src=`img/hall/${q.id}.webp?v=1`});if(bg)bg.complete?go():bg.addEventListener('load',go,{once:true})}}
function hallPick(r,i,cur){const L=TROPHY.filter(t=>hallOk(r,t)&&tier(t.id)),now=hallSlots(r);
 sheet.firstElementChild.innerHTML=`<h2>かざるトロフィー</h2>${L.length?'':'<p>この部屋にかざれるトロフィーは、まだないよ。編んで集めよう。</p>'}${cur?OFF_NOTE:''}<div class="grid">${L.map(t=>`<button data-i="${t.id}" aria-pressed="${t.id===cur}">${itemPic(t)}<span>${t.n}</span></button>`).join('')}</div><div class="row"><button data-z>とじる</button></div>`;
 sheet.querySelectorAll('[data-i]').forEach(b=>b.onclick=()=>{const v=b.dataset.i===cur?'':b.dataset.i,j=now.indexOf(v);now.forEach((x,q)=>{if(x)S.hall[r.id+'.'+q]=x});if(v&&j>=0&&j!==i)S.hall[r.id+'.'+j]=cur;S.hall[r.id+'.'+i]=v;save();sheet.close();hallPage()});
 sheet.querySelector('[data-z]').onclick=()=>sheet.close();sheet.showModal()}
// この部屋の人のおしゃべり。かざってあるトロフィーのことも話す
function hallSay(r,t){const p=$id('hall').querySelector('.h-c p');if(!p){if(t)say2(`<p>${t.replace(/@/g,'')}</p><div class="row"><button class="go" data-x="">とじる</button></div>`);return}const w=hallWho(r);
 if(!t){const L=[...r.talk,...hallSlots(r).filter(Boolean).map(id=>`「${ITEM[id].n}」、${['見るたびに、うれしい@','がんばったしるし@','いい場所にかざってくれた@'][dayNo(ymd(),id)%3]}！`)].filter(x=>x!==hSaid);t=L[Math.floor(Math.random()*L.length)]}hSaid=t;p.textContent=t.replace(/@/g,END[w]);p.hidden=false;clearTimeout(hT);hT=setTimeout(()=>{p.hidden=true},6000)}
