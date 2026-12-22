/* 編んだ記録・毛糸・実績・ログインボーナス・部屋・お店。設定は data.js。
   毛糸の数は保存しない。記録から毎回計算する（端末どうしで合わせても、二重にふえたり消えたりしない） */
const $id=s=>document.getElementById(s),esc=t=>String(t).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const ymd=(d=new Date())=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'),unymd=s=>new Date(+s.slice(0,4),s.slice(5,7)-1,+s.slice(8));
const pic=id=>`img/room/${id}.webp?v=1`,YARN='<img class="yn" src="img/ui/bead-on.webp?v=1" alt="毛糸">';
// この端末の名前。同じ日に2台で記録しても、足し算できるように分けておく
const DEV=(()=>{try{let d=localStorage.getItem('amizu.dev');if(!d)localStorage.setItem('amizu.dev',d=Math.random().toString(36).slice(2,7));return d}catch(e){return'x'}})();

// ---- 集計 ----
const KNIT={n:'お手本の編み地',t:'b'};                       // 「編むモード」で編んだ分
const proj=id=>id==='_k'?KNIT:S.pj[id];
function stats(){const day={},pj={},tool={},min={},pmin={},all={};let rows=0,mins=0;
 for(const k in S.time){const[d,p]=k.split('|'),n=S.time[k];if(!n)continue;min[d]=(min[d]||0)+n;pmin[p]=(pmin[p]||0)+n;mins+=n;all[d]=1;const q=proj(p);if(q)tool[q.t]=1}
 for(const k in S.log){const[d,p]=k.split('|'),n=S.log[k];if(!n)continue;all[d]=1;day[d]=(day[d]||0)+n;pj[p]=(pj[p]||0)+n;rows+=n;const q=proj(p);if(q)tool[q.t]=1}
 const st={day,pj,rows,min,pmin,mins,hours:Math.floor(mins/60),days:Object.keys(all).length,best:Math.max(0,...Object.values(day)),both:Object.keys(tool).length,les:Object.keys(S.les).length,pat:Object.keys(S.done).length,fin:Object.values(S.pj).filter(p=>p.d).length,vis:Object.keys(S.vis).length,own:ITEMS.filter(i=>i.c!==0&&owned(i)).length};
 st.room=ROOMS.filter(r=>rows>=r.at).length;return st}
const owned=i=>i.c===0||(typeof i.c==='number'||i.c==='gift'?!!S.own[i.id]:!!S.seen[i.c]);
function yarnNow(st=stats()){const P=PAY;let y=P.start+st.vis*P.visit+Math.floor(st.vis/7)*P.week+(st.les*P.les)+st.pat*P.pat+st.fin*P.fin+Object.keys(S.seen).length*P.badge;
 for(const d in st.day)y+=Math.min(P.rowMax,st.day[d]*P.row);
 for(const d in st.min)y+=Math.min(P.minMax,Math.floor(st.min[d]/P.min));
 for(const i of ITEMS)if(typeof i.c==='number'&&S.own[i.id])y-=i.c;return Math.max(0,y)}
function addRows(p,n,d=ymd()){const k=d+'|'+p+'|'+DEV,v=Math.max(0,(S.log[k]||0)+n);if(v===(S.log[k]||0))return;S.log[k]=v;save()}

const hm=m=>(m>=60?Math.floor(m/60)+'時間':'')+(m%60||m<60?m%60+'分':'');

// ---- 編んだ時間。はかっている途中の物は、この端末だけに置く（画面をとじても続く） ----
const TK='amizu.timer';let tm=null;try{tm=JSON.parse(localStorage.getItem(TK))}catch(e){}if(!tm||!tm.p||!(tm.t>0))tm=null;
const setTm=v=>{tm=v;try{v?localStorage.setItem(TK,JSON.stringify(v)):localStorage.removeItem(TK)}catch(e){}tick()};
function tick(){document.body.classList.toggle('timing',!!tm);const e=$id('tm-n');if(e&&tm){const s=Math.max(0,Math.floor((Date.now()-tm.t)/1000)),p=n=>String(n).padStart(2,'0');e.textContent=(s>=3600?Math.floor(s/3600)+':':'')+p(Math.floor(s/60)%60)+':'+p(s%60)}}
setInterval(tick,1000);
const timeOf=(d,p)=>Object.keys(S.time).reduce((a,k)=>k.startsWith(d+'|'+p+'|')?a+S.time[k]:a,0);
const timeBtns=(p,d)=>tm&&tm.p===p?`<button class="go run" data-ts="${p}">とめる<b id="tm-n"></b></button>`:(d===ymd()?`<button data-ts="${p}">時間をはかる</button>`:'')+`<button data-tm="${p}">時間を入れる</button>`;
const bindTime=d=>{on('[data-ts]',b=>{if(tm)return stopTm();setTm({p:b.dataset.ts,t:Date.now()});draw()});on('[data-tm]',b=>timeDlg(b.dataset.tm,d,0));tick()};
function stopTm(){const m=Math.max(1,Math.round((Date.now()-tm.t)/60000));timeDlg(tm.p,ymd(new Date(tm.t)),m,true)}
// その日の合計を直す窓。はかったときは、はかった分を足した数からはじまる
function timeDlg(p,d,add,timer){const was=timeOf(d,p),k=d+'|'+p+'|'+DEV,rest=was-(S.time[k]||0),long=timer&&add>180;let v=was+(long?60:add);const q=unymd(d);
 say2(`<h2>「${esc((proj(p)||KNIT).n)}」の時間</h2>${timer?`<p>${long?'タイマーが'+hm(add)+'も動いていたよ。とめわすれたかな？ 編んだ時間に直してね。':'いま、<b>'+hm(add)+'</b>編んだよ！'}</p>`:''}<p class="note">${d===ymd()?'きょう':q.getMonth()+1+'月'+q.getDate()+'日'}の合計</p><p class="gain" id="tm-v"></p><div class="btns t4">${[-10,-1,1,10,30].map(n=>`<button data-v="${n}">${n>0?'+':'−'}${Math.abs(n)}分</button>`).join('')}</div><div class="row"><button data-x="${timer?'drop':''}">${timer?'記録しない':'やめる'}</button><button class="go" data-x="ok">記録する</button></div>${timer?'<div class="row"><button data-x="">まだ編む</button></div>':''}`,a=>{
  if(a==='ok'){S.time[k]=v-rest;if(!S.time[k]&&!(k in JSON.parse(last).time))delete S.time[k];save()}if(timer)setTm(null);checkBadges();draw()});
 const show=()=>{$id('tm-v').textContent=hm(v)};if($id('tm-v')){show();pop.querySelectorAll('[data-v]').forEach(b=>b.onclick=()=>{v=Math.min(1440,Math.max(rest,v+ +b.dataset.v));show()})}}

// ---- お知らせの窓。1つずつ順番に出す ----
const pop=$id('pop'),popQ=[];
function say2(html,then){popQ.push([html,then]);nextPop()}
function nextPop(){if(pop.open||!popQ.length||cloudDlg.open||$id('sheet').open)return;const[h,f]=popQ.shift();pop.firstElementChild.innerHTML=h;pop.showModal();pop.querySelectorAll('[data-x]').forEach(b=>b.onclick=()=>{pop.close();if(b.dataset.x&&f)f(b.dataset.x)})}
pop.addEventListener('close',()=>{const y=room.querySelector('#r-yarn b');if(y)y.textContent=yarnNow()});
pop.addEventListener('close',()=>setTimeout(nextPop,120));cloudDlg.addEventListener('close',()=>setTimeout(nextPop,120));$id('sheet').addEventListener('close',()=>setTimeout(nextPop,120));
const itemPic=i=>i.k==='W'||i.k==='F'?`<span class="sw-pic" style="background-image:url(${pic(i.id)})"></span>`:`<img src="${pic(i.id)}" alt="">`;

// 実績。新しくとれた物を知らせる
function checkBadges(){const st=stats(),got=BADGES.filter(b=>!S.seen[b.id]&&st[b.k]>=b.g);if(!got.length)return;
 for(const b of got)S.seen[b.id]=1;save();const gifts=got.flatMap(b=>ITEMS.filter(i=>i.c===b.id));
 say2(`<p class="pop-s">実績をとったよ！</p>${chara('pocha',1)}<ul class="got">${got.map(b=>`<li><img src="img/ui/medal-ok.webp?v=1" alt=""><span><b>${b.n}</b>${b.d}</span></li>`).join('')}</ul><p class="gain">${YARN} 毛糸 +${got.length*PAY.badge}</p>${gifts.map(i=>`<div class="gift">${itemPic(i)}<span>「${i.n}」が部屋にとどいたよ</span></div>`).join('')}${gifts.length?'<p class="note">「もようがえ」で、かざれるよ。</p>':''}<div class="row"><button class="go" data-x="">やったー！</button></div>`)}

// ログインボーナス。つづけた日数ではなく、来た日の合計で数える
function bonus(){const d=ymd();if(!S.vis[d]){S.vis[d]=1;
  const n=Object.keys(S.vis).length,k=(n-1)%7+1,now=new Date(),gifts=ITEMS.filter(i=>i.c==='gift'&&!S.own[i.id]&&inSeason(i.sea,now));for(const i of gifts)S.own[i.id]=1;save();
  say2(`<p class="pop-s">${n===1?'ぽちゃまるの部屋へようこそぽちゃ！':'来てくれて、うれしいぽちゃ！'}</p><h2>ログインボーナス</h2>${chara('pocha',1)}<p class="gain">${YARN} 毛糸 +${PAY.visit+(k===7?PAY.week:0)+(n===1?PAY.start:0)}</p><ol class="stamps">${rep(7,i=>`<li class="${i<k?'on':''}">${i===6?'<b>+'+(PAY.visit+PAY.week)+'</b>':i+1}</li>`).join('')}</ol><p class="note">森に来たのは、ぜんぶで${n}日。お休みしても、スタンプは消えないよ。</p>${gifts.map(i=>`<div class="gift">${itemPic(i)}<span>${SEASONS[i.sea][0]}のプレゼント！<br>「${i.n}」</span></div>`).join('')}<div class="row"><button class="go" data-x="">うけとる</button></div>`)}
 checkBadges()}
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&!S.vis[ymd()]){bonus();if(!cur)draw()}});

// ---- ぽちゃまるの部屋（ホーム） ----
const room=$id('room');let edit=false,poX=.5,poT=0;
const slotOf=(r,s)=>{const k=r+'.'+s;const v=k in S.slot?S.slot[k]:FIRST[k];return v&&ITEM[v]&&owned(ITEM[v])?v:''};
const deco=k=>{const v=S.deco[k];return v&&owned(ITEM[v])?v:k==='W'?'wall-wood':'floor-wood'};
const where=id=>{for(let r=0;r<ROOMS.length;r++)for(let s=0;s<ROOMS[r].sp.length;s++)if(slotOf(r,s)===id)return[r,s];return null};
function put(r,s,id){const w=id&&where(id);if(w)S.slot[w[0]+'.'+w[1]]='';S.slot[r+'.'+s]=id;save()}
const box=(id,k,x,y,z)=>{const[w,h]=SIZE[id],q=k==='s'?Math.min(.62,1.32/h):k==='f'&&y>85?1.1:k==='w'&&y<19?Math.min(1,2.15/h):1;return`left:${x}%;width:${w*q*10}%;aspect-ratio:${w}/${h};z-index:${z};`+(k==='w'?`top:${y}%;transform:translate(-50%,-50%)`:`bottom:${100-y}%;transform:translateX(-50%)`)};
function roomPage(){const st=stats(),keepX=room.querySelector('.rm')?.scrollLeft,W=deco('W'),F=deco('F'),bg=`background-image:url(${pic(W)}),url(${pic(F)})`,next=ROOMS[st.room];
 room.className=edit?'edit':'';
 room.innerHTML=`<div class="rm" tabindex="0" aria-label="ぽちゃまるの部屋。横に動かせます"><div class="rm-in">${ROOMS.slice(0,st.room).map((R,r)=>`<div class="pn" style="${bg}">${R.fix.map(([f,x,y])=>{const[w,h]=SIZE['fix-'+f];return`<img class="fx" src="${pic('fix-'+f)}" alt="" style="left:${x}%;width:${w*10}%;aspect-ratio:${w}/${h};${f==='door'?`bottom:${100-y}%;transform:translateX(-50%)`:`top:${y}%;transform:translate(-50%,-50%)`}">`}).join('')}${R.sp.map(([k,x,y],s)=>{const id=slotOf(r,s),z=k==='r'?2:k==='w'?1:k==='s'?3:Math.round(y);
   if(!edit)return id?`<img class="it" src="${pic(id)}" alt="${ITEM[id].n}" style="${box(id,k,x,y,z)}">`:'';
   const e=k==='s'?'width:13%;aspect-ratio:1':k==='r'?'width:44%;aspect-ratio:2.6':'width:21%;aspect-ratio:1';
   return`<button class="sp ${id?'has':''}" data-s="${r}.${s}" aria-label="${id?ITEM[id].n+'をかえる':'ここに置く'}" style="${id?box(id,k,x,y,z):`left:${x}%;${e};z-index:${z};`+(k==='w'?`top:${y}%;transform:translate(-50%,-50%)`:`bottom:${100-y}%;transform:translateX(-50%)`)}">${id?`<img src="${pic(id)}" alt="">`:'＋'}</button>`}).join('')}<span class="pn-n">${R.n}</span></div>`).join('')}
  ${next?`<div class="pn lock" style="${bg}"><div><b>${next.n}</b>あと<strong>${next.at-st.rows}</strong>だん編むと、ひらくよ<i class="bar"><i style="width:${Math.round((st.rows-ROOMS[st.room-1].at)/(next.at-ROOMS[st.room-1].at)*100)}%"></i></i></div></div>`:''}
  ${edit?'':`<div id="po"><p id="po-t" hidden></p>${chara('pocha')}</div>`}</div></div>
  <p class="chip" id="r-yarn">${YARN}<b>${yarnNow(st)}</b></p>
  <div class="rm-b">${edit?'<button data-d="W">かべ</button><button data-d="F">ゆか</button><button class="go" id="r-ok">できた</button>':'<button id="r-edit">もようがえ</button><button id="r-badge">実績</button>'}</div>${edit?'<p class="chip tip">＋をおすと、小物をえらべるよ</p>':''}`;
 const rm=room.querySelector('.rm');if(keepX!=null)rm.scrollLeft=keepX;else{const f=room.querySelector('.pn');rm.scrollLeft=Math.max(0,(f.offsetWidth-rm.clientWidth)*.55)}
 const c=(s,f)=>room.querySelectorAll(s).forEach(b=>b.onclick=()=>f(b));
 c('#r-edit',()=>{edit=true;roomPage()});c('#r-ok',()=>{edit=false;roomPage();checkBadges()});c('#r-badge',()=>location.hash='badge');
 c('[data-s]',b=>pickItem(...b.dataset.s.split('.').map(Number)));c('[data-d]',b=>pickDeco(b.dataset.d));
 const po=$id('po');if(po){walk(true);po.querySelector('canvas').addEventListener('click',()=>talk())}}
// ぽちゃまるは、見えている所を歩く
function walk(first){const po=$id('po'),rm=room.querySelector('.rm');if(!po||!rm||document.body.dataset.p!=='room')return;const v=rm.clientWidth,max=rm.querySelector('.rm-in').scrollWidth-(rm.querySelector('.lock')?.offsetWidth||0);
 if(first||Math.abs(poX-(rm.scrollLeft+v/2))>v*.36||Math.random()<.5){const x=Math.min(max-70,rm.scrollLeft+v*(first?.42:.24+Math.random()*.52));po.style.transitionDuration=first||still.matches?'0s':Math.max(1.2,Math.abs(x-poX)/70)+'s';po.style.left=x+'px';poX=x}}
setInterval(()=>walk(),4200);
const TALK=()=>{const st=stats(),t=st.day[ymd()]||0,mi=st.min[ymd()]||0,n=ROOMS[st.room],L=['ぼくの部屋へ、ようこそぽちゃ！','毛糸の家は、あったかいぽちゃ〜','メリのお店、もう見たぽちゃ？','編み図、いっしょに読めるようになりたいぽちゃ','頭のもこもこは、さわってもいいぽちゃ','つかれたら、休むのもだいじぽちゃ'];
 if(t)L.push(`きょうは${t}だんも編んだぽちゃ！ すごいぽちゃ！`,`${t}だん分、部屋があったかくなったぽちゃ`);else L.push('きょう編んだら、「きろく」で教えてほしいぽちゃ');
 if(mi>=10)L.push(`きょうは${hm(mi)}も編んだぽちゃ！ 手をぶらぶらして、休むぽちゃ`);if(tm)L.push('タイマーが動いているぽちゃ。がんばれぽちゃ〜');
 if(n)L.push(`あと${n.at-st.rows}だんで、「${n.n}」がひらくぽちゃ！`);const d=new Date();if(inSeason('xmas',d))L.push('もうすぐクリスマスぽちゃ！ ツリーをかざりたいぽちゃ'.replace('もうすぐ',d.getDate()>=25?'たのしい':'もうすぐ'));if(inSeason('newyear',d))L.push('お正月は、おもちを食べるぽちゃ');else if(inSeason('winter',d))L.push('さむい日は、編み物がはかどるぽちゃ');return L};
let said='';function talk(t){const p=$id('po-t');if(!p)return;const L=TALK().filter(x=>x!==said);said=t||L[Math.floor(Math.random()*L.length)];p.textContent=said;p.hidden=false;clearTimeout(poT);poT=setTimeout(()=>{p.hidden=true},5000)}
// 小物をえらぶ
const sheet=$id('sheet');sheet.addEventListener('click',e=>{if(e.target===sheet)sheet.close()});
function openSheet(t,items,on,cur,clear){sheet.firstElementChild.innerHTML=`<h2>${t}</h2>${items.length?'':'<p>まだ、ここに置ける小物がないよ。メリのお店で見つけよう。</p>'}<div class="grid">${items.map(i=>`<button data-i="${i.id}" aria-pressed="${i.id===cur}">${itemPic(i)}<span>${i.n}</span></button>`).join('')}</div><div class="row">${clear?'<button data-i="">かたづける</button>':''}<button data-z>とじる</button></div>`;
 sheet.querySelectorAll('[data-i]').forEach(b=>b.onclick=()=>{on(b.dataset.i);sheet.close();roomPage()});sheet.querySelector('[data-z]').onclick=()=>sheet.close();sheet.showModal()}
const pickItem=(r,s)=>{const k=ROOMS[r].sp[s][0],c=slotOf(r,s);openSheet({f:'ゆかに置く',w:'かべにかざる',s:'たなに置く',r:'ラグをしく'}[k],ITEMS.filter(i=>i.k===k&&owned(i)),id=>put(r,s,id),c,!!c)};
const pickDeco=k=>openSheet(k==='W'?'かべ紙':'ゆか',ITEMS.filter(i=>i.k===k&&owned(i)),id=>{S.deco[k]=id;save()},deco(k));
// 買ったばかりの物を、あいている場所にかざる
function show(i){if(i.k==='W'||i.k==='F'){S.deco[i.k]=i.id;save()}else{const n=stats().room;let to=null;for(let r=0;r<n&&!to;r++)ROOMS[r].sp.forEach((p,s)=>{if(!to&&p[0]===i.k&&!slotOf(r,s))to=[r,s]});if(!to&&i.k==='r')to=[0,0];if(to)put(...to,i.id);else edit=true;
  location.hash='room';if(to)setTimeout(()=>{const p=room.querySelectorAll('.pn')[to[0]],x=ROOMS[to[0]].sp[to[1]][1]/100;if(p)room.querySelector('.rm').scrollLeft=p.offsetLeft+p.offsetWidth*x-room.clientWidth/2;walk(true)},60);return}
 location.hash='room'}

// ---- 編んだ記録 ----
let logD=ymd(),calM=ymd().slice(0,7);
const TOOL={k:'かぎ針',b:'棒針'};
function logPage(){if(logD>ymd())logD=ymd();const st=stats(),today=logD===ymd(),d=unymd(logD),mine=id=>Object.keys(S.log).reduce((a,k)=>k.startsWith(logD+'|'+id+'|')?a+S.log[k]:a,0),L=Object.entries(S.pj).filter(([,p])=>!p.x).sort((a,b)=>(a[1].d?1:0)-(b[1].d?1:0)||b[1].a-a[1].a),on1=L.filter(([,p])=>!p.d),fin=L.filter(([,p])=>p.d);
 const [y,m]=calM.split('-').map(Number),first=new Date(y,m-1,1).getDay(),len=new Date(y,m,0).getDate();
 V.innerHTML=`<h2>${today?'きょう':d.getMonth()+1+'月'+d.getDate()+'日に'}編んだ記録</h2><p class="num"><b>${st.day[logD]||0}</b>だん<i></i><b>${st.min[logD]||0}</b>分${today?'':' <button id="l-today">きょうにもどる</button>'}</p>
 ${on1.map(([id,p])=>`<div class="pj"><p><b>${esc(p.n)}</b><small>${TOOL[p.t]}・ぜんぶで${st.pj[id]||0}だん${st.pmin[id]?'・'+hm(st.pmin[id]):''}</small></p><p class="cnt">${mine(id)}<small>だん</small>${timeOf(logD,id)?`<em>${hm(timeOf(logD,id))}</em>`:''}</p><div class="btns"><button data-a="${id}" data-n="-1" aria-label="${esc(p.n)}を1だんへらす" ${S.log[logD+'|'+id+'|'+DEV]?'':'disabled'}>−1</button><button class="go" data-a="${id}" data-n="1">+1だん</button><button data-a="${id}" data-n="5">+5</button><button data-a="${id}" data-n="10">+10</button></div><div class="btns t2">${timeBtns(id,logD)}</div><button class="lnk" data-f="${id}">完成した！</button></div>`).join('')||say('pocha','いま編んでいる物を、教えてほしい@！ かぎ針でも、棒針でもいい@。')}
 <div class="row"><button id="l-new" class="${on1.length?'':'go'}">＋ 新しい作品</button></div>
 <h2 class="sub">編み物カレンダー</h2><div class="cal-h"><button id="c-p" aria-label="前の月">‹</button><b>${y}年${m}月</b><button id="c-n" aria-label="次の月" ${calM>=ymd().slice(0,7)?'disabled':''}>›</button></div>
 <div class="cal">${['日','月','火','水','木','金','土'].map(x=>`<i>${x}</i>`).join('')}${rep(first,()=>'<s></s>').join('')}${rep(len,i=>{const k=calM+'-'+String(i+1).padStart(2,'0'),n=st.day[k]||0,t=st.min[k]||0,g=n?n<10?1:n<30?2:3:t?t<20?1:t<60?2:3:0;return`<button data-day="${k}" class="g${g}${k===logD?' cur':''}" ${k>ymd()?'disabled':''} aria-label="${i+1}日 ${n}だん ${t}分">${i+1}${n?`<b>${n}</b>`:t?`<b class="mi">${t<100?t+'分':Math.floor(t/60)+'時間'}</b>`:''}</button>`}).join('')}</div><p class="note">日にちをおすと、その日の記録をつけられるよ。</p>
 <dl class="sum"><div><dt>ぜんぶで</dt><dd>${st.rows}<small>だん</small></dd></div><div><dt>編んだ時間</dt><dd class="hm">${hm(st.mins).replace(/(時間|分)/g,'<small>$1</small>')}</dd></div><div><dt>編んだ日</dt><dd>${st.days}<small>日</small></dd></div><div><dt>完成</dt><dd>${st.fin}<small>作品</small></dd></div></dl>
 <div class="row"><button id="l-badge">実績を見る</button></div>${fin.length?`<h2 class="sub">完成した作品</h2><ul class="fin">${fin.map(([id,p])=>`<li><img src="img/ui/medal-ok.webp?v=1" alt=""><b>${esc(p.n)}</b><small>${TOOL[p.t]}・${st.pj[id]||0}だん・${st.pmin[id]?hm(st.pmin[id])+'・':''}${unymd(p.d).getMonth()+1}月${unymd(p.d).getDate()}日</small></li>`).join('')}</ul>`:''}`;
 on('[data-a]',b=>{addRows(b.dataset.a,+b.dataset.n,logD);if(+b.dataset.n>0){const o=stats();if(o.room>st.room)say2(`<p class="pop-s">部屋が広がったよ！</p>${chara('pocha',1)}<h2>${ROOMS[o.room-1].n}</h2><p>ぽちゃまるの部屋に、新しい場所がひらいたぽちゃ！</p><div class="row"><button data-x="">とじる</button><button class="go" data-x="go">見に行く</button></div>`,()=>{location.hash='room';setTimeout(()=>{const p=room.querySelectorAll('.pn')[o.room-1];if(p)room.querySelector('.rm').scrollTo({left:p.offsetLeft,behavior:'smooth'})},400)})}checkBadges();logPage()});
 on('[data-f]',b=>say2(`<h2>「${esc(S.pj[b.dataset.f].n)}」が完成？</h2>${chara('meri',1)}<p>おめでとうめり！ 完成にすると、毛糸を${PAY.fin}もらえるめり。</p><div class="row"><button data-x="">まだ編む</button><button class="go" data-x="go">完成！</button></div>`,()=>{S.pj[b.dataset.f]={...S.pj[b.dataset.f],d:logD};save();checkBadges();logPage()}));
 bindTime(logD);on('#l-new',newProj);on('#l-today',()=>{logD=ymd();calM=logD.slice(0,7);logPage()});on('#l-badge',()=>location.hash='badge');
 on('[data-day]',b=>{logD=b.dataset.day;logPage();V.scrollIntoView({block:'start'})});const mv=n=>{const q=new Date(y,m-1+n,1);calM=ymd(q).slice(0,7);logPage()};on('#c-p',()=>mv(-1));on('#c-n',()=>mv(1))}
function newProj(){say2(`<h2>新しい作品</h2><label class="fld">なにを編む？<input id="p-n" maxlength="16" placeholder="マフラー" autocomplete="off"></label><div class="sug">${['マフラー','ぼうし','コースター','あみぐるみ','バッグ'].map(x=>`<button data-g>${x}</button>`).join('')}</div><fieldset><legend>つかう針</legend><label><input type="radio" name="p-t" value="k" checked>かぎ針</label><label><input type="radio" name="p-t" value="b">棒針</label></fieldset><div class="row"><button data-x="">やめる</button><button class="go" data-x="go">はじめる</button></div>`,()=>{
  const n=$id('p-n').value.trim()||'作品'+(Object.keys(S.pj).length+1);S.pj[Date.now().toString(36)+DEV]={n,t:pop.querySelector('[name=p-t]:checked').value,a:Date.now()};save();logPage()});
 pop.querySelectorAll('[data-g]').forEach(b=>b.onclick=()=>{$id('p-n').value=b.textContent})}

// ---- 実績 ----
function badgePage(){const st=stats();V.innerHTML=`<h2>実績</h2><p>${Object.keys(S.seen).length} / ${BADGES.length} こ。1つとるごとに、毛糸を${PAY.badge}もらえるよ。</p><ul class="bdg">${BADGES.map(b=>{const g=S.seen[b.id],i=ITEMS.find(x=>x.c===b.id);return`<li class="${g?'on':''}"><img src="img/ui/medal${g?'-ok':''}.webp?v=1" alt="${g?'とった':'まだ'}"><span><b>${b.n}</b>${b.d}${i?`<em>ごほうび：${i.n}</em>`:''}${g?'':`<i class="bar"><i style="width:${Math.min(100,st[b.k]/b.g*100)}%"></i></i><small>${Math.min(st[b.k],b.g)} / ${b.g}</small>`}</span></li>`}).join('')}</ul>`}

// ---- メリのお店 ----
const CAT=[['季節',i=>i.sea],['ゆか',i=>i.k==='f'&&!i.sea],['かべ',i=>i.k==='w'&&!i.sea],['たな',i=>i.k==='s'&&!i.sea],['もよう',i=>'rWF'.includes(i.k)]];let cat=0;
const HELLO=['いらっしゃいめり！ ゆっくり見ていってめり。','編んだ毛糸と、こうかんするめり。','きょうのおすすめは、ぜんぶめり！'];
function shopPage(){const st=stats(),y=yarnNow(st),now=new Date(),seas=Object.values(SEASONS).filter((s,j)=>inSeason(Object.keys(SEASONS)[j],now)).map(s=>s[0]);
 const L=ITEMS.filter(i=>i.c!==0&&CAT[cat][1](i)&&(!i.sea||inSeason(i.sea,now)||owned(i)));
 $id('stall-t').textContent=HELLO[new Date().getDate()%3];
 V.innerHTML=`<p class="have">${YARN} もっている毛糸 <b>${y}</b></p><div class="cats">${CAT.map(([n],k)=>`<button data-c="${k}" aria-pressed="${k===cat}">${n}</button>`).join('')}</div>${cat?'':`<p class="note">${seas.length?`いまは「${seas.join('」「')}」の小物があるよ。`:'いまは、季節の小物はお休み。'}次の年も、また同じ季節にならぶよ。</p>`}
 <div class="grid shop">${L.map(i=>{const o=owned(i),b=typeof i.c==='string'&&i.c!=='gift'&&BADGES.find(x=>x.id===i.c);return`<button data-b="${i.id}" class="${o?'own':b?'lk':''}">${itemPic(i)}<span>${i.n}</span><em>${o?'もっているよ':b?'実績「'+b.n+'」':i.c==='gift'?'プレゼント':YARN+i.c}</em></button>`}).join('')}</div>`;
 on('[data-c]',b=>{cat=+b.dataset.c;shopPage()});
 on('[data-b]',b=>{const i=ITEM[b.dataset.b],o=owned(i),bd=typeof i.c==='string'&&BADGES.find(x=>x.id===i.c),can=typeof i.c==='number'&&y>=i.c;
  say2(`<div class="big-it">${itemPic(i)}</div><h2>${i.n}</h2><p>${o?'もっているよ。部屋にかざれるめり！':bd?`お店では売っていないめり。実績「${bd.n}」（${bd.d}）でもらえるめり。`:i.c==='gift'?'この季節に森へ来ると、もらえるめり。':can?`毛糸${i.c}と、こうかんするめり？ のこりは${y-i.c}になるめり。`:`毛糸が、あと${i.c-y}たりないめり。編んだ記録をつけると、たまるめり！`}</p><div class="row"><button data-x="">とじる</button>${o?'<button class="go" data-x="show">部屋にかざる</button>':can?'<button class="go" data-x="buy">こうかんする</button>':''}</div>`,a=>{
   if(a==='show')return show(i);if(owned(i)||yarnNow()<i.c)return;S.own[i.id]=1;save();shopPage();document.querySelectorAll('#stall .chara').forEach(hop);
   say2(`<p class="pop-s">ありがとうめり！</p><div class="big-it">${itemPic(i)}</div><h2>「${i.n}」を手に入れた！</h2><div class="row"><button data-x="">とじる</button><button class="go" data-x="show">部屋にかざる</button></div>`,()=>show(i));checkBadges()})})}
