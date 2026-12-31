/* 編んだ記録・毛糸・実績・ログインボーナス・部屋・お店。設定は data.js。
   毛糸の数は保存しない。記録から毎回計算する（端末どうしで合わせても、二重にふえたり消えたりしない） */
const $id=s=>document.getElementById(s),esc=t=>String(t).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const ymd=(d=new Date())=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'),unymd=s=>new Date(+s.slice(0,4),s.slice(5,7)-1,+s.slice(8));
const tier=id=>S.seen[id+'.3']?3:S.seen[id+'.2']?2:S.seen[id+'.1']?1:0,art=id=>ITEM[id]&&ITEM[id].c==='tp'?id+'-'+(tier(id)||1):id,pic=id=>ITEM[id]&&isWear(ITEM[id])?`img/wear/${id}.webp?v=4`:`img/room/${art(id)}.webp?v=${id.startsWith('tp-')?6:4}`,YARN='<img class="yn" src="img/ui/bead-on.webp?v=1" alt="毛糸">';
// この端末の名前。同じ日に2台で記録しても、足し算できるように分けておく
const DEV=(()=>{try{let d=localStorage.getItem('amizu.dev');if(!d)localStorage.setItem('amizu.dev',d=Math.random().toString(36).slice(2,7));return d}catch(e){return'x'}})();

// ---- 集計 ----
const KNIT={n:'お手本の編み地',t:'b'};                       // 「編むモード」で編んだ分
const proj=id=>id==='_k'?KNIT:S.pj[id];
// 消した作品は、S.pj に「消した印」（del:1。名前とひとことは空）だけ残す。キーごと消すと、ほかの端末やドライブと合わせた時にもどるため。
// 編んだ段と時間（S.log・S.time）はそのままなので、カレンダー、毛糸、部屋、トロフィーはへらない。作品の一覧を使う時は、かならず pjs() を通す
const pjs=()=>Object.entries(S.pj).filter(([,p])=>!p.del),pjName=id=>{const p=proj(id)||KNIT;return p.del?'ほかの編み物':p.n};
function stats(){const day={},pj={},tool={},min={},pmin={},all={};let rows=0,mins=0;
 for(const k in S.time){const[d,p]=k.split('|'),n=S.time[k];if(!n)continue;min[d]=(min[d]||0)+n;pmin[p]=(pmin[p]||0)+n;mins+=n;all[d]=1;const q=proj(p);if(q)tool[q.t]=1}
 for(const k in S.log){const[d,p]=k.split('|'),n=S.log[k];if(!n)continue;all[d]=1;day[d]=(day[d]||0)+n;pj[p]=(pj[p]||0)+n;rows+=n;const q=proj(p);if(q)tool[q.t]=1}
 const st={day,pj,rows,min,pmin,mins,hours:Math.floor(mins/60),days:Object.keys(all).length,best:Math.max(0,...Object.values(day)),both:Object.keys(tool).length,les:Object.keys(S.les).length,pat:Object.keys(S.done).length,fin:pjs().filter(([,p])=>p.d).length,finX:Object.values(S.pj).filter(p=>p.d&&p.del).length,vis:Object.keys(S.vis).length,own:ITEMS.filter(i=>i.c!==0&&owned(i)).length,qn:okQuiz(S.quiz).length};      // qn=「きょうの1問」に答えた数（ぷーのトロフィー）
 st.wear=ITEMS.filter(i=>isWear(i)&&owned(i)).length;st.grad=S.les[10]?1:0;st.bird=S.les[15]?1:0;st.rope=S.les[20]?1:0;CHAP.filter(c=>!c[4]).forEach(([,,a,b],i)=>{st['ch'+(i+1)]=rep(b-a,j=>S.les[a+j]?1:0).reduce((x,y)=>x+y,0)});st.read=st.les+st.pat;st.room=ROOMS.reduce((a,r,i)=>rows>=r.at||S.flag['rm.'+i]?i+1:a,0);
 const P=pjs().map(e=>e[1]),wk={},mo={};for(const d in all){const q=unymd(d);q.setDate(q.getDate()-(q.getDay()+6)%7);const w=ymd(q);wk[w]=(wk[w]||0)+1;mo[d.slice(0,7)]=(mo[d.slice(0,7)]||0)+1}
 const placed=ROOMS.slice(0,st.room).map((R,r)=>R.sp.map((_,s)=>slotOf(r,s))),on3=placed.flat();
 Object.assign(st,{bmin:Math.max(0,...Object.values(min)),wk:Math.max(0,...Object.values(wk)),mo:Math.max(0,...Object.values(mo)),talk:Object.keys(S.talk).length,pjn:P.length,finK:P.filter(p=>p.d&&p.t==='k').length,finB:P.filter(p=>p.d&&p.t==='b').length,
  tps:TROPHY.reduce((a,t)=>a+(t.g.length===3?tier(t.id):0),0),find:new Set(Object.values(S.find)).size,sea:ITEMS.filter(i=>i.sea&&owned(i)).length,
  x_zoro:Object.values(day).some(n=>n>10&&/^(\d)\1+$/.test(n))?1:0,x_long:Object.values(pj).some(n=>n>=200)?1:0,x_trio:['meri','pocha','budou'].every(i=>on3.includes(i))?1:0,x_gold:TROPHY.some(t=>tier(t.id)===3)?1:0,x_full:placed[0]&&placed[0].every((v,s)=>v||ROOMS[0].sp[s][0]==='h')?1:0,
  x_xmas:Object.keys(S.vis).some(d=>d.endsWith('-12-25'))?1:0,x_ny:Object.keys(S.vis).some(d=>d.endsWith('-01-01'))?1:0});

 // 模様ごと（p_名前）、1つの作品で、1週間で、曜日
 for(const k in PAT)st['p_'+k]=S.done[k]?1:0;st.pjl=Math.max(0,...Object.entries(pj).filter(([p])=>p!=='_k').map(e=>e[1]));const wr={};for(const d in day){const q=unymd(d);q.setDate(q.getDate()-(q.getDay()+6)%7);const w=ymd(q);wr[w]=(wr[w]||0)+day[d]}st.wkr=Math.max(0,...Object.values(wr));
 const D=Object.keys(all).sort(),gap=i=>Math.round((unymd(D[i])-unymd(D[i-1]))/864e5),wk1={};st.dow=new Set(D.map(d=>unymd(d).getDay())).size;for(const o of[S.log,S.time])for(const k in o)if(o[k]){const[d,p]=k.split('|');if(proj(p))(wk1[d]=wk1[d]||new Set).add(p)}
 const W1=Object.values(wk1),vis=e=>Object.keys(S.vis).some(d=>d.endsWith(e))?1:0;st.x_back=D.some((_,i)=>i&&gap(i)>=7)?1:0;st.x_two=W1.some(s=>s.size>1)?1:0;st.x_kb=W1.some(s=>new Set([...s].map(p=>proj(p).t)).size>1)?1:0;st.x_same=D.some((d,i)=>i&&gap(i)===1&&day[d]>0&&day[d]===day[D[i-1]])?1:0;st.x_tana=vis('-07-07');st.x_halo=vis('-10-31');
 const lt=Object.keys(S.mopen);st.ltr=lt.length;st.ltw=lt.filter(k=>k[0]==='w').length;      // 開けた手紙と、そのうち、週のまとめ
 st.tpn=TROPHY.filter(t=>t.g.length===1&&tier(t.id)).length;st.set=CASE.filter(([c])=>{const L=TROPHY.filter(t=>t.sr===c);return L.length&&L.every(t=>tier(t.id)===t.g.length)}).length;
 st.wkn=Object.keys(wk).length;const ms=new Set(Object.keys(mo).map(m=>+m.slice(5)));st.mon=ms.size;for(let m=1;m<13;m++)st['m'+m]=ms.has(m)?1:0;
 st.fit=Math.max(0,...WHO_WEAR.map(w=>['H','E','N','GI','B','C'].filter(q=>[...q].some(k=>worn(w,k))).length));      // 数えるのは、はじめからある6か所だけ（手ぶくろと持ち物は、合わせて1つ）。場所をふやしても、実績の条件はかわらない
 st.deco=ITEMS.filter(i=>'rWF'.includes(i.k)&&owned(i)).length;st.x_val=vis('-02-14');st.x_hina=vis('-03-03');st.x_kodo=vis('-05-05');st.x_ten=Object.values(day).includes(10)?1:0;st.x_hr=Object.values(min).includes(60)?1:0;st.x_we=D.some((d,i)=>i&&gap(i)===1&&unymd(d).getDay()===0)?1:0;st.x_tri=['meri','pocha','budou'].every(c=>TROPHY.some(t=>t.sr===c&&tier(t.id)))?1:0;
st.hall=hallCount(st);st.hot=Object.keys(S.flag).filter(k=>k.startsWith('h.')).length;
 for(const f of['hop','early','snow','rainbow'])st['x_'+f]=S.flag[f]?1:0;return st}
const owned=i=>i.c===0||(i.c==='tp'?tier(i.id)>0:(typeof i.c==='number'||i.c==='gift'||i.c==='xmas'?!!S.own[i.id]:!!S.seen[i.c]));
function yarnNow(st=stats()){const P=PAY;let y=P.start+st.vis*P.visit+Math.floor(st.vis/7)*P.week+(st.les*P.les)+st.pat*P.pat+(st.fin+st.finX)*P.fin+BADGES.filter(b=>S.seen[b.id]).length*P.badge+Object.keys(S.find).length*P.find+okQuiz(S.quiz).length*P.quiz+nyYarn();
 for(const t of TROPHY)for(let r=1;r<4;r++)if(S.seen[t.id+'.'+r])y+=P.tp[r];
 for(const d in st.day)y+=Math.min(P.rowMax,st.day[d]*P.row);
 for(const d in st.min)y+=Math.min(P.minMax,Math.floor(st.min[d]/P.min));
 for(const i of ITEMS)if(typeof i.c==='number'&&S.own[i.id])y-=i.c;return Math.max(0,y)}
function addRows(p,n,d=ymd()){const k=d+'|'+p+'|'+DEV,v=Math.max(0,(S.log[k]||0)+n);if(v===(S.log[k]||0))return;S.log[k]=v;save()}

const hm=m=>(m>=60?Math.floor(m/60)+'時間':'')+(m%60||m<60?m%60+'分':'');

// ---- 編んだ時間。はかっている途中の物は、この端末だけに置く（画面をとじても続く） ----
const TK='amizu.timer';let tm=null;const tmRead=()=>{try{tm=JSON.parse(localStorage.getItem(TK))}catch(e){}if(!tm||!tm.p||!(tm.t>0))tm=null};tmRead();
const setTm=v=>{tm=v;try{v?localStorage.setItem(TK,JSON.stringify(v)):localStorage.removeItem(TK)}catch(e){}tick()};
function tick(){document.body.classList.toggle('timing',!!tm);const e=$id('tm-n');if(e&&tm){const s=Math.max(0,Math.floor((Date.now()-tm.t)/1000)),p=n=>String(n).padStart(2,'0');e.textContent=(s>=3600?Math.floor(s/3600)+':':'')+p(Math.floor(s/60)%60)+':'+p(s%60)}}
setInterval(tick,1000);
const timeOf=(d,p)=>Object.keys(S.time).reduce((a,k)=>k.startsWith(d+'|'+p+'|')?a+S.time[k]:a,0);
const timeBtns=(p,d)=>tm&&tm.p===p?`<button class="go run" data-ts="${p}">とめる<b id="tm-n"></b></button>`:(d===ymd()?`<button data-ts="${p}">時間をはかる</button>`:'')+`<button data-tm="${p}">時間を入れる</button>`;
const bindTime=d=>{on('[data-ts]',b=>{if(tm)return stopTm();setTm({p:b.dataset.ts,t:Date.now()});buddy('start');draw()});on('[data-tm]',b=>timeDlg(b.dataset.tm,d,0));tick()};
function stopTm(){const m=Math.max(1,Math.round((Date.now()-tm.t)/60000));timeDlg(tm.p,ymd(new Date(tm.t)),m,true)}
// その日の合計を直す窓。はかったときは、はかった分を足した数からはじまる
function timeDlg(p,d,add,timer){const was=timeOf(d,p),k=d+'|'+p+'|'+DEV,rest=was-(S.time[k]||0),long=timer&&add>180;let v=was+(long?60:add);const q=unymd(d);
 say2(`<h2>「${esc(pjName(p))}」の時間</h2>${timer?`<p>${long?'タイマーが'+hm(add)+'も動いていたよ。とめわすれたかな？ 編んだ時間に直してね。':'いま、<b>'+hm(add)+'</b>編んだよ！'}</p>`:''}<p class="note">${d===ymd()?'きょう':q.getMonth()+1+'月'+q.getDate()+'日'}の合計</p><p class="gain" id="tm-v"></p><div class="btns t4">${[-10,-1,1,10,30].map(n=>`<button data-v="${n}">${n>0?'+':'−'}${Math.abs(n)}分</button>`).join('')}</div><div class="row"><button data-x="${timer?'drop':''}">${timer?'記録しない':'やめる'}</button><button class="go" data-x="ok">記録する</button></div>${timer?'<div class="row"><button data-x="">まだ編む</button></div>':''}`,a=>{
  if(a==='ok'){S.time[k]=v-rest;if(!S.time[k]&&!(k in JSON.parse(last).time))delete S.time[k];save()}if(v!==was||timer)buddy(timer?'stop':'time',v>was?{t:hm(v-was)}:{});if(timer)setTm(null);checkBadges();draw()});
 const show=()=>{$id('tm-v').textContent=hm(v)};if($id('tm-v')){show();pop.querySelectorAll('[data-v]').forEach(b=>b.onclick=()=>{v=Math.min(1440,Math.max(rest,v+ +b.dataset.v));show()})}}

// ---- お知らせの窓。1つずつ順番に出す ----
const pop=$id('pop'),popQ=[];
function say2(html,then){popQ.push([html,then]);nextPop()}
function nextPop(){if(pop.open||!popQ.length||cloudDlg.open||$id('sheet').open)return;const[h,f]=popQ.shift();pop.firstElementChild.innerHTML=h;pop.showModal();pop.scrollTop=0;pop.querySelectorAll('[data-x]').forEach(b=>b.onclick=()=>{pop.close();if(b.dataset.x&&f)f(b.dataset.x)})}
pop.addEventListener('close',()=>{const y=room.querySelector('#r-yarn b');if(y)y.textContent=yarnNow()});
pop.addEventListener('close',()=>setTimeout(nextPop,120));cloudDlg.addEventListener('close',()=>setTimeout(nextPop,120));$id('sheet').addEventListener('close',()=>setTimeout(nextPop,120));
// 天井・かべ紙・ゆかの小さい見本は、t- の小さい絵を使う（full は大きく見せる時）
const itemPic=(i,full)=>'WFT'.includes(i.k)?`<span class="sw-pic" style="background-image:url(${pic((full?'':'t-')+i.id)})"></span>`:`<img loading="lazy" src="${pic(i.id)}" alt="">`;

// 実績。新しくとれた物を知らせる
function checkBadges(){const st=stats();checkTrophy(st);const got=BADGES.filter(b=>!S.seen[b.id]&&st[b.k]>=b.g);if(!got.length)return;
 for(const b of got)S.seen[b.id]=ymd();save();const gifts=got.flatMap(b=>ITEMS.filter(i=>i.c===b.id));
 say2(`<p class="pop-s">実績をとったよ！</p>${chara('pocha',1)}<ul class="got">${got.slice(0,6).map(b=>`<li><img src="img/ui/medal-ok.webp?v=1" alt=""><span><b>${b.x?'ひみつの実績：':''}${b.n}</b>${b.d}</span></li>`).join('')}</ul>${got.length>6?`<p>ほかにも、${got.length-6}こ！</p>`:''}<p class="gain">${YARN} 毛糸 +${got.length*PAY.badge}</p>${gifts.map(i=>`<div class="gift">${itemPic(i)}<span>「${i.n}」が部屋にとどいたよ</span></div>`).join('')}${gifts.length?'<p class="note">「もようがえ」で、かざれるよ。</p>':''}<div class="row"><button class="go" data-x="">やったー！</button></div>`)}

// トロフィー。条件をこえていれば、前の分もさかのぼってわたす
function checkTrophy(st){const got=[];let y=0;for(const t of TROPHY){let up=0;for(let r=1;r<4;r++)if(st[t.s]>=t.g[r-1]&&!S.seen[t.id+'.'+r]){S.seen[t.id+'.'+r]=ymd();y+=PAY.tp[r];up=r}if(up)got.push(t)}
 if(!got.length)return;save();const one=got.length===1;
 say2(`<p class="pop-s">トロフィーをもらったよ！</p><ul class="tps ${one?'one':''}">${got.slice(0,6).map(t=>`<li>${itemPic(t)}<b>${t.n}</b><span>${t.g.length===3?`${RANK[tier(t.id)]}・${t.d}が${t.g[tier(t.id)-1]}${t.u}`:t.d}</span></li>`).join('')}</ul>${got.length>6?`<p>ほかにも、${got.length-6}こ！ 「きろく」のコレクションで見られるよ。</p>`:''}<p class="gain">${YARN} 毛糸 +${y}</p><div class="row"><button class="${one?'':'go'}" data-x="">${one?'とじる':'やったー！'}</button>${one?'<button class="go" data-x="show">部屋にかざる</button>':''}</div>${one?'':'<p class="note">「もようがえ」で、部屋にかざれるよ。</p>'}`,()=>show(got[0]))}

// ログインボーナス。つづけた日数ではなく、来た日の合計で数える
function bonus(){const d=ymd();if(!S.vis[d]){S.vis[d]=1;
  const n=Object.keys(S.vis).length,k=(n-1)%7+1,now=new Date(),gifts=ITEMS.filter(i=>i.c==='gift'&&!S.own[i.id]&&inSeason(i.sea,now));gifts.push(...vaGift(now,gifts));for(const i of gifts)S.own[i.id]=1;save();
  say2(`<p class="pop-s">${n===1?'ぽちゃまるの部屋へようこそぽちゃ！':'来てくれて、うれしいぽちゃ！'}</p><h2>ログインボーナス</h2>${chara('pocha',1)}<p class="gain">${YARN} 毛糸 +${PAY.visit+(k===7?PAY.week:0)+(n===1?PAY.start:0)}</p><ol class="stamps">${rep(7,i=>`<li class="${i<k?'on':''}">${i===6?'<b>+'+(PAY.visit+PAY.week)+'</b>':i+1}</li>`).join('')}</ol><p class="note">森に来たのは、ぜんぶで${n}日。お休みしても、スタンプは消えないよ。</p>${gifts.map(i=>`<div class="gift">${itemPic(i)}<span>${SEASONS[i.sea][0]}のプレゼント！<br>「${i.n}」</span></div>`).join('')}${vaRow(now,gifts)}<div class="row"><button class="go" data-x="">うけとる</button></div>${quizOpen()?'<div class="row"><button data-x="q1">きょうの1問に答える</button></div>':''}`,()=>{const go=()=>pop.open||popQ.length?setTimeout(go,150):quizGo();go()})}   // ほかのお知らせを見おわってから、問題へ
 if(!S.seen.budou){S.seen.budou=d;save();say2(`<p class="pop-s">ぽちゃまるのともだちが来たよ！</p><div class="two">${chara('pocha')}${chara('budou',1)}</div><h2>ぶどうくん</h2><p>「ぼくも、編み物をおぼえたいぶど！ いっしょに、やってもいいぶど？」</p><p class="note">これからは、レッスンも部屋も、いっしょだよ。</p><div class="row"><button class="go" data-x="">いっしょにやろう！</button></div>`)}
 // ぷーは、新しい版を開いたら、その日のうちに来る（セリフは kuma.js）
 if(!S.seen.kuma){S.seen.kuma=d;save();kumaCame()}
 checkBadges()}
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&!S.vis[ymd()]){logD=ymd();calM=logD.slice(0,7);bonus();if(!(cur&&page()==='lesson'))draw()}});

// ---- ぽちゃまるの部屋（ホーム） ----
const room=$id('room');let edit=false,poT=0;const PO={pocha:{x:0},budou:{x:0},kuma:{x:0}};      // 部屋を歩く3人
// お店でためしに置いている物。記録には書かない。pv={i:小物, list:[[部屋,場所]…], n:何番めの場所か}
let pv=null;
const pvSpots=i=>{const a=[];ROOMS.slice(0,stats().room).forEach((R,r)=>R.sp.forEach((p,s)=>{if(p[0]===i.k)a.push([r,s])}));return a.sort((x,y)=>(slotOf(...x)?1:0)-(slotOf(...y)?1:0))};
const seen1=(r,s)=>pv&&pv.list.length&&pv.list[pv.n][0]===r&&pv.list[pv.n][1]===s?pv.i.id:slotOf(r,s);
const slotOf=(r,s)=>{const k=r+'.'+s;const v=k in S.slot?S.slot[k]:FIRST[k];return v&&ITEM[v]&&owned(ITEM[v])?v:''};
const isDeco=i=>DECO.some(([k])=>k===i.k);
const deco=k=>{if(pv&&pv.i.k===k)return pv.i.id;const v=S.deco[k];return v==='none'&&CANOFF.includes(k)?'':v&&ITEM[v]&&owned(ITEM[v])?v:DECO.find(d=>d[0]===k)[2]};
const where=id=>{for(let r=0;r<ROOMS.length;r++)for(let s=0;s<ROOMS[r].sp.length;s++)if(slotOf(r,s)===id)return[r,s];return null};
// まちがえても元に戻せるように、かえる前の物をおぼえておく。wearU=きせかえの窓、roomU=もようがえ。{'slot.0.1':前の小物}。窓を開いた時に {} から始める
// 戻す時も、消さずに前の物を書く（2台で合わせる時に、新しい方として伝わる）
let wearU=null,roomU=null;
const setU=(u,box,k,v,old)=>{const q=box+'.'+k;if(u&&!(q in u))u[q]=old;S[box][k]=v};
const undoU=u=>{for(const q in u){const i=q.indexOf('.');S[q.slice(0,i)][q.slice(i+1)]=u[q]}save()};
const setSlot=(r,s,id)=>setU(roomU,'slot',r+'.'+s,id,slotOf(r,s)),setDeco=(k,id)=>setU(roomU,'deco',k,id,deco(k)||'none');
// 前の記録で、手ぶくろの場所に持ち物が入っていたら、先に、持ち物の場所へ移す（chara.js の wearOf）
function setWear(w,k,id){const g=S.wear[w+'.G'],set=(k,id)=>setU(wearU,'wear',w+'.'+k,id,worn(w,k));if('GI'.includes(k)&&ITEM[g]&&ITEM[g].k==='I'){set('I',wearOf(w,'I'));set('G','')}if(id&&'DUZ'.includes(k))for(const x of k==='D'?'UZ':'D')if(canWear(w,x)&&wearOf(w,x))set(x,'');set(k,id)}      // つなぎや着物（D）と、うわぎ・ズボン（U Z）は、あとから着た方だけ
// お店の「ぜんぶはずす」。その子が身につけている物を、どの場所もはずす。持っている物（S.own）は、そのまま
function bareAll(w){for(const[k]of slotsOf(w))if(wearOf(w,k))setWear(w,k,'');save()}
// お店の「ぜんぶ買う」。試着している物のうち、まだ持っていなくて、毛糸とこうかんできる物（実績やプレゼントの物は入らない）
const tryBuy=w=>tryOn&&tryOn.who===w?slotsOf(w).map(([k])=>ITEM[tryOn[k]]).filter(i=>i&&typeof i.c==='number'&&!owned(i)):[],sumOf=L=>L.reduce((a,i)=>a+i.c,0);
// 試着のうち、持っている物を、着た物として記録にのこす
function wearTry(w){for(const[k]of slotsOf(w)){const i=ITEM[tryOn[k]];if(i&&owned(i)){setWear(w,k,i.id);delete tryOn[k]}}if(!'DUZ'.split('').some(x=>tryOn[x]))for(const x of'DUZ')delete tryOn[x]}
function buyAll(){const w=dWho,L=tryBuy(w),y=yarnNow(),t=sumOf(L),ng=slotsOf(w).filter(([k])=>{const i=ITEM[tryOn&&tryOn.who===w&&tryOn[k]];return i&&!owned(i)&&!L.includes(i)}).length;if(!L.length)return;
 say2(`<h2>試着している物を、<wbr>ぜんぶ買う？</h2><p class="gain">ぜんぶで ${YARN}${t}</p><p>${y<t?`いまの毛糸は${y}。<br>あと${t-y}たりないめり。<br>どれかをはずしてみるめり？`:`いまの毛糸は${y}。<br>のこりは${y-t}になるめり。`}</p><ul class="dl buy">${L.map(i=>`<li>${itemPic(i)}<b>${i.n}</b><span>${YARN}${i.c}</span></li>`).join('')}</ul>${ng?'<p class="note">実績やプレゼントでもらう物は、毛糸では買えないよ。</p>':''}<div class="row">${y<t?'<button data-x="">もどる</button>':'<button data-x="">やめる</button><button class="go" data-x="buy">ぜんぶ買う</button>'}</div>`,a=>{
  // 窓が出ている間に、ほかのタブで買った時のため、もう一度たしかめる
  if(a!=='buy'||!tryOn||tryOn.who!==w)return;const N=tryBuy(w);if(!N.length||yarnNow()<sumOf(N)||sumOf(N)>t)return shopPage();for(const i of N)S.own[i.id]=1;wearTry(w);dSel='';save();shopPage();$id('stall').querySelectorAll('.chara').forEach(hop);$id('st-t').innerHTML='<b>店長のメリ</b>ぜんぶ、こうかんしためり。にあうめり！';checkBadges()})}
function put(r,s,id){const w=id&&where(id);if(w)setSlot(...w,'');setSlot(r,s,id);save()}
const box=(id,k,x,y,z)=>{const[w,h]=SIZE[art(id)],q=k==='s'?Math.min(.62,1.32/h):k==='f'&&y>85?1.1:k==='w'&&y<19?Math.min(1,2.15/h):1;return`left:${x}%;width:${w*q*10}%;aspect-ratio:${w}/${h};z-index:${z};`+(k==='h'?`top:${y}%;transform:translateX(-50%)`:k==='w'?`top:${y}%;transform:translate(-50%,-50%)`:`bottom:${100-y}%;transform:translateX(-50%)`)};
// 部屋の中身（壁・ゆか・作りつけ・小物）。お店のためし置きでも使う
const roomBg=()=>`background-image:url(${pic(deco('T'))}),linear-gradient(#3a24144d,#3a241400),url(${pic(deco('W'))}),url(${pic(deco('F'))})`;
// 窓：外のけしき → 窓わく → カーテン の順に重ねる。大きさをそろえてあるので、どの組み合わせでもずれない
const at1=(id,x,y,c='')=>{const[w,h]=SIZE[id];return`<img class="fx ${c}" src="${pic(id)}" alt="" style="left:${x}%;width:${w*10}%;aspect-ratio:${w}/${h};top:${y}%;transform:translate(-50%,-50%)">`};
const windowAt=(x,y,sky)=>{const m=deco('M'),c=deco('K'),[w,h,dy,cl]=WIN[m],nw=k=>pv&&pv.i.k===k?'new':'';return`<div class="sky ${sky.t} ${sky.w}" style="left:${x}%;top:${y+dy/.12}%;width:${w*10}%;aspect-ratio:${w}/${h};clip-path:polygon(${cl})"><i></i><img src="${pic('view-'+sky.v)}" alt="">${sky.w==='snow'||sky.w==='rain'?rep(16,i=>`<b style="left:${i*37%100}%;--w:${-(i*.37%3)}s"></b>`).join(''):''}</div>`+at1(m,x,y,nw('M'))+(c?at1(c,x,y,nw('K')):'')};
const lightAt=R=>{const id=deco('L');if(!id||R.out)return'';const[w,h]=SIZE[id];return`<i class="glow" style="left:${R.lx}%;--g:${GLOW[id]}"></i><img class="it ${pv&&pv.i.k==='L'?'new':''}" src="${pic(id)}" alt="${ITEM[id].n}" style="left:${R.lx}%;top:-11%;width:${w*10}%;aspect-ratio:${w}/${h};z-index:4;transform:translateX(-50%)">`};
// けしきが決まっている部屋は、その絵。ほかは、えらんだ天井・かべ紙・ゆか
const bgOf=(R,bg)=>R.b?`background:url(${pic(R.b)}) 0 0/100% 100% no-repeat`:bg;
// 開いてすぐは、画面に見えている絵だけを先に読む。画面の外の部屋の絵は、そのあと（chara.js の picWarm）。早く読む物は、置いたあとで場所をはかって決める
const hold=h=>h.replace(/(<img [^>]*?)src=/g,'$1data-src=').replace('class="bg" style=','class="bg" data-bg='),
 seen0=()=>room.querySelectorAll('[data-src],[data-bg]').forEach(e=>{if(e.getBoundingClientRect().left<innerWidth+20)picNow(e)});
const panels=(st,sky,bg,first)=>ROOMS.slice(0,st.room).map((R,r)=>(first&&r?hold:String)(`<div class="pn"><div class="bg" style="${bgOf(R,bg)}"></div>${R.fix.map(([f,x,y])=>{if(f==='window')return windowAt(x,y,sky);const[w,h]=SIZE['fix-'+f];return`<img class="fx" src="${pic('fix-'+f)}" alt="" style="left:${x}%;width:${w*10}%;aspect-ratio:${w}/${h};${f==='door'?`bottom:${100-y}%;transform:translateX(-50%)`:`top:${y}%;transform:translate(-50%,-50%)`}">`}).join('')}${lightAt(R)}${R.sp.map(([k,x,y],s)=>{const id=seen1(r,s),z=k==='r'?2:k==='w'?1:k==='s'?3:k==='h'?5:Math.round(y);
   if(!edit)return id?`<img class="it ${pv&&id===pv.i.id?'new':''}" src="${pic(id)}" alt="${ITEM[id].n}" style="${box(id,k,x,y,z)}">`:'';
   const e=k==='s'?'width:13%;aspect-ratio:1':k==='r'?'width:44%;aspect-ratio:2.6':k==='h'?'width:15%;aspect-ratio:1':'width:21%;aspect-ratio:1';
   return`<button class="sp ${id?'has':''}" data-s="${r}.${s}" aria-label="${id?ITEM[id].n+'をかえる':'ここに置く'}" style="${id?box(id,k,x,y,z):`left:${x}%;${e};z-index:${z};`+(k==='h'?`top:0;transform:translateX(-50%)`:k==='w'?`top:${y}%;transform:translate(-50%,-50%)`:`bottom:${100-y}%;transform:translateX(-50%)`)}">${id?`<img src="${pic(id)}" alt="">`:'＋'}</button>`}).join('')}<span class="pn-n">${R.n}${edit&&R.b?'<small>（けしきは、このまま）</small>':''}</span></div>`)).join('');
function roomPage(){const st=stats(),keepX=room.querySelector('.rm')?.scrollLeft,bg=roomBg(),next=ROOMS[st.room];for(let i=1;i<st.room;i++)flag('rm.'+i);
 room.className=edit?'edit':'';if(!edit)roomU=null;else if(!roomU)roomU={};const D=ymd(),sky=skyNow(),drop=!edit&&!S.find[D]?todayDrop(D):null,news=!edit&&!S.talk[D];
 room.innerHTML=`<div class="rm" tabindex="0" aria-label="ぽちゃまるの部屋。横に動かせます"><div class="rm-in" data-t="${sky.t}">${panels(st,sky,bg,!warmed)}
  ${next?`<div class="pn lock"><div class="bg" ${next.b&&!warmed?'data-bg':'style'}="${bgOf(next,bg)}"></div><div><b>${next.n}</b>あと<strong>${next.at-st.rows}</strong>だん編むと、ひらくよ<i class="bar"><i style="width:${Math.round((st.rows-ROOMS[st.room-1].at)/(next.at-ROOMS[st.room-1].at)*100)}%"></i></i></div></div>`:''}
  ${drop?`<button class="drop" style="left:${drop.x}px" aria-label="なにか落ちている"><img src="${pic('tr-'+drop.id)}" alt=""></button>`:''}
  ${edit?'':Object.keys(PO).map(w=>`<div class="po ${w}"><p hidden></p>${w==='pocha'&&news?'<button class="bang" aria-label="おしゃべりを聞く">！</button>':''}${chara(w)}</div>`).join('')}</div></div>
  <p class="chip" id="r-yarn">${YARN}<b>${yarnNow(st)}</b></p>
  ${sky.t==='night'?'<div class="dark"></div>':''}
  <div class="rm-b">${edit?''+DECO.map(([k,n])=>`<button data-d="${k}">${n}</button>`).join(''):'<button id="r-edit">もようがえ</button><button id="r-badge">コレクション</button><button id="r-wear">きせかえ</button><button id="r-hall">トロフィー<wbr>の部屋</button>'}</div>${edit?'<div class="rm-t"><button class="go" id="r-ok">できた</button><button id="r-undo">かえずにもどる</button></div><p class="chip tip">＋をおすと、小物をえらべるよ</p>':Object.keys(S.les).length?'':'<p class="chip tip" style="right:auto;padding:4px 8px;word-break:keep-all">「レッスン」から、<wbr>はじめよう！</p>'}`;
 if(!edit){if(sky.w==='snow'||sky.w==='rainbow')flag(sky.w);const h=new Date().getHours();if(h>=5&&h<7)flag('early')}
 const rm=room.querySelector('.rm');if(keepX!=null)rm.scrollLeft=keepX;else{const f=room.querySelector('.pn');rm.scrollLeft=Math.max(0,(f.offsetWidth-rm.clientWidth)*.55)}if(!warmed)seen0();
 const c=(s,f)=>room.querySelectorAll(s).forEach(b=>b.onclick=()=>f(b));
 const end=()=>{edit=false;roomPage();checkBadges()};c('#r-edit',()=>{edit=true;roomU={};roomPage()});c('#r-ok',end);
 c('#r-undo',()=>{const u=roomU;if(!Object.keys(u).some(q=>{const i=q.indexOf('.');return S[q.slice(0,i)][q.slice(i+1)]!==u[q]}))return end();say2('<h2>もようがえの前に、もどす？</h2><p>いま、かえた所が、ぜんぶ前の部屋にもどるよ。</p><div class="row"><button data-x="">やめる</button><button class="go" data-x="u">もどす</button></div>',()=>{undoU(u);end()})});c('#r-badge',()=>location.hash='badge');c('#r-wear',()=>wearSheet());c('#r-hall',()=>location.hash='hall');
 c('[data-s]',b=>pickItem(...b.dataset.s.split('.').map(Number)));c('[data-d]',b=>pickDeco(b.dataset.d));
 c('.drop',()=>pickUp(drop.id));c('.bang',skit);
 if(!edit){walk(true);for(const w in PO)room.querySelector('.po.'+w+' canvas').addEventListener('click',()=>{if(++hops===10){flag('hop');checkBadges()}clearTimeout(hopT);hopT=setTimeout(()=>{hops=0},1500);w==='pocha'&&room.querySelector('.bang')?skit():talk(w)})}xmRoom();nyRoom();vaRoom();zzSet()}
// 窓の外：時間で空、月で木、日にちで天気がかわる（ほんとうの天気ではない）
const dayNo=(d,q)=>[...d+q].reduce((a,c)=>(a*33+c.charCodeAt(0))%99991,7);
function skyNow(){const n=new Date(),h=n.getHours(),m=n.getMonth()+1,k=dayNo(ymd(n),'w')%10,cold=m===12||m<3;return{t:h<5||h>=18?'night':h<8?'morning':h<16?'day':'evening',v:cold?'snow':m<5?'spring':m<10?'green':'autumn',w:cold?k<4?'snow':'':k<2?'rain':k===2&&h>=8&&h<16?'rainbow':''}}
const flag=k=>{if(!S.flag[k]){S.flag[k]=ymd();save()}};
let hops=0,hopT=0;
// 落とし物：1日1つ。まだ持っていない物から
function todayDrop(d){const got=new Set(Object.values(S.find)),L=TREASURE.filter(t=>!got.has(t.id)),A=L.length?L:TREASURE;return{id:A[dayNo(d,'t')%A.length].id,x:Math.round((innerHeight-90)*.65*(.34+dayNo(d,'x')%30/100))}}
function pickUp(id){const t=TREASURE.find(x=>x.id===id),nw=!Object.values(S.find).includes(id);S.find[ymd()]=id;save();const n=new Set(Object.values(S.find)).size;
 say2(`<p class="pop-s">${nw?'たからものを見つけたよ！':'また見つけたよ！'}</p><div class="big-it"><img src="${pic('tr-'+id)}" alt=""></div><h2>${t.n}</h2><p>${t.d}</p><p class="gain">${YARN} 毛糸 +${PAY.find}</p><p class="note">あつめた数 ${n} / ${TREASURE.length}。「きろく」のコレクションで見られるよ。</p><div class="row"><button class="go" data-x="">やった！</button></div>`);room.querySelector('.drop')?.remove();checkBadges()}
// 日替わりのおしゃべり
function skit(){wakeAll();const d=ymd(),L=SKIT_DAY[d.slice(5)]||skitNext(),W={m:'meri',p:'pocha',b:'budou',k:'kuma'};S.talk[d]=1;save();room.querySelector('.bang')?.remove();
 say2(`<h2>きょうのおしゃべり</h2><div class="skit">${L.map(([w,t])=>say(W[w],t)).join('')}</div><div class="row"><button class="go" data-x="">とじる</button></div>`);checkBadges()}
// 3人は、見えている所を歩く。左・まん中・右に1人ずつ。ときどき、となりどうしが入れかわる
const LANE=['pocha','kuma','budou'];
function walk(first){const rm=room.querySelector('.rm');if(!rm||edit||document.body.dataset.p!=='room')return;const v=rm.clientWidth,max=rm.querySelector('.rm-in').scrollWidth-(rm.querySelector('.lock')?.offsetWidth||0);if(!first&&Math.random()<.18){const i=Math.random()<.5?0:1;[LANE[i],LANE[i+1]]=[LANE[i+1],LANE[i]]}
 LANE.forEach((w,i)=>{const po=room.querySelector('.po.'+w),o=PO[w],at=[.17,.5,.83][i];if(!po)return;if(po.classList.contains('nade')||!first&&asleep(w))return;
  if(first||Math.abs(o.x-(rm.scrollLeft+v*at))>v*.2||Math.random()<.4){const x=Math.min(max-60,rm.scrollLeft+v*(first?at:at-.05+Math.random()*.1));po.style.transitionDuration=first||still.matches?'0s':Math.max(1.2,Math.abs(x-o.x)/70)+'s';po.style.left=x+'px';o.x=x}})}
setInterval(()=>walk(),4200);
const TALK=()=>{const st=stats(),t=st.day[ymd()]||0,mi=st.min[ymd()]||0,n=ROOMS[st.room],L=['ぼくの部屋へ、ようこそぽちゃ！','毛糸の家は、あったかいぽちゃ〜','メリのお店、もう見たぽちゃ？','編み図、いっしょに読めるようになりたいぽちゃ','頭のもこもこは、さわってもいいぽちゃ','指でなでなでしてくれたら、うれしいぽちゃ〜','つかれたら、休むのもだいじぽちゃ'];
 if(t)L.push(`きょうは${t}だんも編んだぽちゃ！ すごいぽちゃ！`,`${t}だん分、部屋があったかくなったぽちゃ`);else L.push('きょう編んだら、「きろく」で教えてほしいぽちゃ');
 if(mi>=10)L.push(`きょうは${hm(mi)}も編んだぽちゃ！ 手をぶらぶらして、休むぽちゃ`);if(S.deco.L&&deco('L'))L.push(`「${ITEM[deco('L')].n}」の光、あったかいぽちゃ〜`);if(tm)L.push('タイマーが動いているぽちゃ。がんばれぽちゃ〜');
 if(n)L.push(`あと${n.at-st.rows}だんで、「${n.n}」がひらくぽちゃ！`);const d=new Date();if(inSeason('xmas',d))L.push('もうすぐクリスマスぽちゃ！ ツリーをかざりたいぽちゃ'.replace('もうすぐ',d.getDate()>=25?'たのしい':'もうすぐ'));if(inSeason('newyear',d))L.push('お正月は、おもちを食べるぽちゃ');else if(inSeason('winter',d))L.push('さむい日は、編み物がはかどるぽちゃ');for(const[k,t]of[['setsubun','鬼は外、福は内ぽちゃ！'],['valentine','チョコの色の毛糸も、おいしそうぽちゃ'],['hina','ひなかざり、きれいぽちゃ〜'],['spring','お花見しながら編みたいぽちゃ'],['kodomo','こいのぼり、空を泳いでるみたいぽちゃ'],['tsuyu','雨の音を聞きながら編むのも、いいぽちゃ'],['tanabata','たんざくに、「編み図が読めますように」って書いたぽちゃ'],['summer','あつい日は、水をのんでから編むぽちゃ'],['autumn','お月見だんご、まんまるぽちゃ'],['halloween','おかしをくれなきゃ、毛糸をころがすぽちゃ！']])if(inSeason(k,d))L.push(t);return L};
const TALK_B=()=>{const st=stats(),t=st.day[ymd()]||0,L=['ぽちゃまるの部屋、だいすきぶど！','ぼくも、マフラーを編めるようになりたいぶど','表目と裏目、たまにまちがえるぶど。でも、やりなおせばいいぶど','メリは、やさしい先生ぶど','ふわふわの毛糸、さわってもいいぶど？','ぼくのこと、指でなでてみてぶど！','編み図の1だんめは、下からぶど。もうおぼえたぶど！'];
 if(t)L.push(`きょうは${t}だんも編んだぶど？ すごいぶど！`,'編んでいる音って、おちつくぶど〜');if(TROPHY.some(t=>tier(t.id)))L.push('トロフィー、ぴかぴかぶど！ 部屋にかざってほしいぶど');if(inSeason('winter',new Date()))L.push('ぼく、ふわふわだから、さむくないぶど');if(S.deco.T&&deco('T'))L.push(`「${ITEM[deco('T')].n}」、ずっと見上げていたいぶど`);if(S.deco.M&&deco('M'))L.push('まどの外、きょうはどんなけしきぶど？');return L};
let said='';function talk(w='pocha',own){const p=room.querySelector('.po.'+w+' p');if(!p)return;room.querySelectorAll('.po p').forEach(x=>x.hidden=true);const L=(own||asleep(w)&&NEGOTO[w]||nyTalk(w)||vaTalk(w)||({budou:TALK_B,meri:TALK_M,kuma:TALK_K}[w]||TALK)()).filter(x=>x!==said);said=L[Math.floor(Math.random()*L.length)];p.textContent=yobu(said);const rm=room.querySelector('.rm'),x=p.parentNode.offsetLeft-rm.scrollLeft+p.parentNode.offsetWidth/2,q=118;p.style.setProperty('--dx',(x<q?q-x:x>rm.clientWidth-q?rm.clientWidth-q-x:0)+'px');p.hidden=false;clearTimeout(poT);poT=setTimeout(()=>{p.hidden=true},5000)}
// 小物をえらぶ
const sheet=$id('sheet');sheet.addEventListener('click',e=>{if(e.target===sheet)sheet.close()});
// もう一度おすと外せることの、ひとこと
const OFF_NOTE='<p class="note off">いまの物をもう一度おすと、はずせるよ。</p>';
// ほかの場所にかざってある物は、絵をうすくして、下に場所を書く（at=場所の言葉。かざっていなければ ''）。えらぶと、ここへ移る
const MOVE_NOTE='<p class="note off">うすい絵は、もうかざってある物。えらぶと、ここへ引っこすよ。</p>';
const pickBtn=(i,cur,at)=>`<button data-i="${i.id}" ${at?'class="put"':''} aria-pressed="${i.id===cur}">${itemPic(i)}<span>${i.n}</span>${at?`<em>${at}</em>`:''}</button>`;
function openSheet(t,items,on,cur,clear,at=()=>''){const A=items.map(i=>i.id===cur?'':at(i));sheet.firstElementChild.innerHTML=`<h2>${t}</h2>${items.length?'':'<p>まだ、ここに置ける小物がないよ。メリのお店で見つけよう。</p>'}${clear?OFF_NOTE:''}${A.some(Boolean)?MOVE_NOTE:''}<div class="grid">${items.map((i,n)=>pickBtn(i,cur,A[n])).join('')}</div><div class="row"><button data-z>とじる</button></div>`;
 sheet.querySelectorAll('[data-i]').forEach(b=>b.onclick=()=>{on(clear&&b.dataset.i===cur?'':b.dataset.i);sheet.close();roomPage()});sheet.querySelector('[data-z]').onclick=()=>sheet.close();if(!sheet.open)sheet.showModal()}
const pickItem=(r,s)=>{const k=ROOMS[r].sp[s][0],c=slotOf(r,s);openSheet({f:'ゆかに置く',w:'かべにかざる',s:'たなに置く',r:'ラグをしく',h:'天井からつるす'}[k],[...ITEMS,...TROPHY].filter(i=>i.k===k&&owned(i)),id=>put(r,s,id),c,!!c,i=>{const w=where(i.id);return w?(w[0]===r?'この部屋':ROOMS[w[0]].n.replace(/(.{4,})(部屋|テラス)$/,'$1<wbr>$2'))+'<wbr>にあるよ':''})};
function pickDeco(k){const c=deco(k),off=CANOFF.includes(k);openSheet(DECO.find(d=>d[0]===k)[1],ITEMS.filter(i=>i.k===k&&owned(i)),id=>{setDeco(k,id||'none');save();toWindow(k)},c,off&&c);
 sheet.querySelector('h2').insertAdjacentHTML('afterend',`<div class="subs">${DECO.map(([q,n])=>`<button data-q="${q}" aria-pressed="${q===k}">${n}</button>`).join('')}</div>`);sheet.querySelectorAll('[data-q]').forEach(b=>b.onclick=()=>pickDeco(b.dataset.q));
 sheet.querySelector('[data-z]').insertAdjacentHTML('beforebegin','<button data-s>お店へ</button>');sheet.querySelector('[data-s]').onclick=()=>{sheet.close();cat=CAT.findIndex(([,f],n)=>n>1&&f({k}));subK=k;dSel='';pv=null;location.hash='shop'}}
// 窓とカーテンをかえたら、窓のある所まで動かす
const toWindow=k=>{if('MK'.includes(k))setTimeout(()=>{const rm=room.querySelector('.rm'),L=[...room.querySelectorAll('.sky')].map(e=>e.closest('.pn').offsetLeft+e.offsetLeft);if(rm&&L.length&&!L.some(x=>x>rm.scrollLeft+60&&x<rm.scrollLeft+rm.clientWidth-60))rm.scrollLeft=L.sort((a,b)=>Math.abs(a-rm.scrollLeft)-Math.abs(b-rm.scrollLeft))[0]-rm.clientWidth/2},80)};
// つける場所（あたま、お友だち…）の並び。きせかえの窓とお店で使う。1行で、横に動かせる。いつも見える所に出したままにする。
// 続きがあるはしは、うすくする（l=左に続き、r=右に続き）。えらんだ物は、まん中へ動かす
function kinds(E,who,k,f){if(E.dataset.w!==who){E.dataset.w=who;E.dataset.on='';E.innerHTML=slotsOf(who).map(([k,n])=>`<button data-k="${k}">${n}</button>`).join('');E.onscroll=()=>{E.classList.toggle('l',E.scrollLeft>4);E.classList.toggle('r',E.scrollLeft<E.scrollWidth-E.clientWidth-4)}}
 E.querySelectorAll('button').forEach(b=>{b.setAttribute('aria-pressed',b.dataset.k===k);b.onclick=()=>f(b.dataset.k)});
 if(E.dataset.on!==k){const b=E.querySelector('[aria-pressed=true]'),first=!E.dataset.on;E.dataset.on=k;if(b)E.scrollTo({left:b.offsetLeft-(E.clientWidth-b.offsetWidth)/2,behavior:first||still.matches?'auto':'smooth'})}E.onscroll()}
// きせかえの窓
let wWho='pocha',wSlot='H';
function wearSheet(i){if(!sheet.open)wearU={};if(i){wSlot=i.k;wWho=wearer(wWho,i);setWear(wWho,i.k,i.id);save()}
 if(!canWear(wWho,wSlot))wSlot='H';const L=ITEMS.filter(x=>x.k===wSlot&&fits(wWho,x)&&owned(x)),cur=worn(wWho,wSlot);
 if(!sheet.querySelector('.wr')){sheet.className='tall';sheet.firstElementChild.innerHTML='<div class="wr"><div class="wr-c"></div><div class="wr-u"><div class="subs st-k"></div><div class="wr-l"></div></div></div>'}
 const C=sheet.querySelector('.wr-c');if(C.dataset.w!==wWho){C.dataset.w=wWho;C.innerHTML=(WHO_WEAR.length>1?`<div class="st-p">${WHO_WEAR.map(w=>`<button data-w="${w}" aria-pressed="${w===wWho}">${NAME[w]}</button>`).join('')}</div>`:'<h2>きせかえ</h2>')+chara(wWho)}
 const U=sheet.querySelector('.wr-l'),gy=U.dataset.k===wSlot&&U.querySelector('.grid')?.scrollTop||0;U.dataset.k=wSlot;U.innerHTML=`${L.length?`<div class="grid"><p class="note off">${cur?'いまの物をもう一度おすと、はずせるよ。':'おすと、着がえるよ。'}</p>${L.map(x=>`<button data-i="${x.id}" aria-pressed="${x.id===cur}">${itemPic(x)}<span>${x.n}</span></button>`).join('')}<button data-s><img src="img/room/ic-shop.webp?v=1" alt=""><span>お店へ</span></button></div>`:'<p class="note">まだ、ここにつける小物がないよ。メリのお店の「きせかえ」や、実績で手に入るよ。</p><button data-s>お店へ</button>'}<div class="row"><button data-u>着がえずにもどる</button><button class="go" data-z>できた</button></div>`;
 if(gy)U.querySelector('.grid').scrollTop=gy;const b=(q,f)=>sheet.querySelectorAll('button'+q).forEach(e=>e.onclick=()=>f(e));      // 外がわの箱にも data-k と data-w があるので、ボタンだけ
 b('[data-w]',e=>{wWho=e.dataset.w;wearSheet()});b('[data-i]',e=>{const id=e.dataset.i===cur?'':e.dataset.i;setWear(wWho,wSlot,id);save();if(id)hop(sheet.querySelector('.chara'));wearSheet()});b('[data-u]',()=>{undoU(wearU);sheet.close()});b('[data-z]',()=>sheet.close());b('[data-s]',()=>{sheet.close();cat=1;dSlot=wSlot;dWho=wWho;location.hash='shop'});
 if(!sheet.open)sheet.showModal();kinds(sheet.querySelector('.st-k'),wWho,wSlot,k=>{wSlot=k;sheet.querySelector('.wr-l').dataset.k='';wearSheet()})}      // 場所をおしたら、一覧は始めから
sheet.addEventListener('close',()=>{sheet.className='';wearU=null;if(sheet.querySelector('.wr'))sheet.firstElementChild.innerHTML=''});
// 買ったばかりの物を、あいている場所にかざる
function show(i){if(isWear(i)){location.hash='room';const go=()=>pop.open||popQ.length?setTimeout(go,300):wearSheet(i);setTimeout(go,350);return}if(isDeco(i)){setDeco(i.k,i.id);save();toWindow(i.k)}else{const n=stats().room;let to=null;for(let r=0;r<n&&!to;r++)ROOMS[r].sp.forEach((p,s)=>{if(!to&&p[0]===i.k&&!slotOf(r,s))to=[r,s]});if(!to&&i.k==='r')to=[0,0];if(to)put(...to,i.id);else edit=true;
  location.hash='room';if(to)setTimeout(()=>{const p=room.querySelectorAll('.pn')[to[0]],x=ROOMS[to[0]].sp[to[1]][1]/100;if(p)room.querySelector('.rm').scrollLeft=p.offsetLeft+p.offsetWidth*x-room.clientWidth/2;walk(true)},60);return}
 location.hash='room'}

// ---- 編んだ記録 ----
let logD=ymd(),calM=ymd().slice(0,7);
const TOOL={k:'かぎ針',b:'棒針'};
// カレンダーのスタンプ。日づけだけで決まるので、いつ開いても、どの端末でも同じ（記録には入れない）。
// 3日ごとに3人を1回ずつ、順番をまぜて出す。STAMP_K の日からは、ぷー（kuma）が来たので、4日ごとに4人（それより前の日のスタンプは、かわらない）。顔は2種類。絵は tools/forest-art/stamp.py
const STAMP_K='2026-12-29',STAMP_V=1,STAMP3=['012','021','102','120','201','210'];
const stampOf=k=>{const[y,m,d]=k.split('-').map(Number),n=Math.round(Date.UTC(y,m-1,d)/864e5),i=dayNo(Math.floor(n/3)+'','st')%6;if(k>=STAMP_K){const L=['meri','pocha','budou','kuma'],q=Math.floor(n/4);for(let j=3;j;j--){const r=dayNo(q+'','k'+j)%(j+1);[L[j],L[r]]=[L[r],L[j]]}return L[n%4]+'-'+dayNo(k,'f')%2}return['meri','pocha','budou'][STAMP3[i][n%3]]+'-'+dayNo(k,'f')%2};
function logPage(){if(logD>ymd())logD=ymd();const st=stats(),today=logD===ymd(),d=unymd(logD),mine=id=>Object.keys(S.log).reduce((a,k)=>k.startsWith(logD+'|'+id+'|')?a+S.log[k]:a,0),L=pjs().filter(([,p])=>!p.x).sort((a,b)=>(a[1].d?1:0)-(b[1].d?1:0)||b[1].a-a[1].a),on1=L.filter(([,p])=>!p.d);
 const [y,m]=calM.split('-').map(Number),first=new Date(y,m-1,1).getDay(),len=new Date(y,m,0).getDate(),newB=`<div class="row"><button id="l-new" class="${on1.length?'':'go'}">＋ 新しい作品</button></div>`;      // 編んでいる物がない時は、いちばん上に出す
 V.innerHTML=recTabs('log')+`<div class="td"><h2>${today?'きょう':d.getMonth()+1+'月'+d.getDate()+'日に'}<wbr>編んだ記録</h2><p class="num"><b>${st.day[logD]||0}</b>だん<i></i><b>${st.min[logD]||0}</b>分${today?'':' <button id="l-today">きょうにもどる</button>'}</p></div>
 ${on1.map(([id,p])=>`<div class="pj"><p><b>${esc(p.n)}</b><small>${TOOL[p.t]}・ぜんぶで${st.pj[id]||0}だん${st.pmin[id]?'・'+hm(st.pmin[id]):''}</small></p><p class="cnt">${mine(id)}<small>だん</small>${timeOf(logD,id)?`<em>${hm(timeOf(logD,id))}</em>`:''}</p><div class="btns"><button data-a="${id}" data-n="-1" aria-label="${esc(p.n)}を1だんへらす" ${S.log[logD+'|'+id+'|'+DEV]?'':'disabled'}>−1</button><button class="go" data-a="${id}" data-n="1">+1だん</button><button data-a="${id}" data-n="5">+5</button><button data-a="${id}" data-n="10">+10</button></div><div class="btns t2">${timeBtns(id,logD)}</div><div class="pj-l"><button class="lnk" data-e="${id}" aria-label="${esc(p.n)}をなおす・消す">なおす・消す</button><button class="lnk" data-f="${id}">完成した！</button></div></div>`).join('')||say('pocha','いま編んでいる物を、教えてほしい@！ かぎ針でも、棒針でもいい@。')}
 ${on1.length?nextCards(st,1)+nextBadge(st)+newB:newB+nextCards(st,1)+nextBadge(st)}
 ${osasoiCard()}${callCard()}<h2 class="sub">編み物カレンダー</h2><div class="cal-h"><button id="c-p" aria-label="前の月">‹</button><b>${y}年${m}月</b><button id="c-n" aria-label="次の月" ${calM>=ymd().slice(0,7)?'disabled':''}>›</button></div>
 <div class="cal">${['日','月','火','水','木','金','土'].map(x=>`<i>${x}</i>`).join('')}${rep(first,()=>'<s></s>').join('')}${rep(len,i=>{const k=calM+'-'+String(i+1).padStart(2,'0'),n=st.day[k]||0,t=st.min[k]||0,g=n?n<10?1:n<30?2:3:t?t<20?1:t<60?2:3:0;const w=n||t?stampOf(k):'';return`<button data-day="${k}" class="g${g}${k===logD?' cur':''}" ${k>ymd()?'disabled':''} aria-label="${i+1}日${n?' '+n+'だん':''}${t?' '+hm(t):''}${w?`。${NAME[w.slice(0,-2)]}のスタンプ`:' 記録なし'}"><u>${i+1}</u>${w?`<img src="img/stamp/${w}.webp?v=${STAMP_V}" alt="" width="36" height="36">`:''}${n?`<b${n>999?' class="lg"':''}>${n}<small>だん</small></b>`:''}${t?`<em>${hm(t).replace(/([0-9]+)(時間|分)/g,'<span>$1<small>$2</small></span>')}</em>`:''}</button>`}).join('')}</div><p class="note">編んだ日には、森のだれかがスタンプをおすよ。日にちをおすと、その日の記録をつけられるよ。</p>${stayCard()}`;
 buddyIn($('.td'));
 on('[data-a]',b=>{const id=b.dataset.a,bn=st.day[logD]||0,q=+b.dataset.n;addRows(id,q,logD);const s2=stats(),an=s2.day[logD]||0;{const now=logD===ymd();fest(id,st.pj[id]||0,s2.pj[id]||0,now?bn:null,an)}if(an!==bn)buddy(q<0?'undo':today&&[10,30,50,100,200].some(m=>bn<m&&an>=m)?'mile':'a'+q,{n:an});if(+b.dataset.n>0){const o=stats();if(o.room>st.room)say2(`<p class="pop-s">部屋が広がったよ！</p>${chara('pocha',1)}<h2>${ROOMS[o.room-1].n}</h2><p>ぽちゃまるの部屋に、新しい場所がひらいたぽちゃ！</p><div class="row"><button data-x="">とじる</button><button class="go" data-x="go">見に行く</button></div>`,()=>{location.hash='room';setTimeout(()=>{const p=room.querySelectorAll('.pn')[o.room-1];if(p)room.querySelector('.rm').scrollTo({left:p.offsetLeft,behavior:'smooth'})},400)})}checkBadges();logPage()});
 on('[data-e]',b=>editProj(b.dataset.e,logPage));
 on('[data-f]',b=>say2(`<h2>「${esc(S.pj[b.dataset.f].n)}」が完成？</h2>${chara('meri',1)}<p>おめでとうめり！ 完成にすると、毛糸を${PAY.fin}もらえるめり。</p><label class="fld">ひとこと（書かなくてもOK）<input id="p-m" maxlength="40" autocomplete="off" placeholder="ふちの編み方をがんばった"></label><div class="row"><button data-x="">まだ編む</button><button class="go" data-x="go">完成！</button></div>`,()=>{S.pj[b.dataset.f]={...S.pj[b.dataset.f],d:logD,m:$id('p-m').value.trim()};save();buddy('fin');checkBadges();logPage()}));
 bindTime(logD);bindT();osasoiBind();callCardBind();stayBind();on('#l-new',newProj);on('#l-today',()=>{logD=ymd();calM=logD.slice(0,7);logPage()});
 on('[data-day]',b=>{logD=b.dataset.day;logPage();{const q=unymd(logD),n=stats().day[logD]||0;buddy(n?'day':'day0',{n,d:logD===ymd()?'きょう':q.getMonth()+1+'月'+q.getDate()+'日'})}V.scrollIntoView({block:'start'})});const mv=n=>{const q=new Date(y,m-1+n,1);calM=ymd(q).slice(0,7);logPage()};on('#c-p',()=>mv(-1));on('#c-n',()=>mv(1))}
// つぎにとれそうな実績を1つ見せる
function nextBadge(st){const L=BADGES.filter(b=>!b.x&&!S.seen[b.id]&&['rows','hours','days','best','bmin','fin','wk','mo','finK','finB'].includes(b.k)).map(b=>[st[b.k]/b.g,b]).sort((a,b)=>b[0]-a[0]||a[1].g-b[1].g)[0];if(!L)return'';const b=L[1];return`<div class="nx-b"><small>つぎの実績</small><b>${b.n}</b><span>${b.d}</span><i class="bar"><i style="width:${L[0]*100}%"></i></i><small>${st[b.k]} / ${b.g}</small></div>`}
function newProj(){say2(`<h2>新しい作品</h2><label class="fld">なにを編む？<input id="p-n" maxlength="16" placeholder="マフラー" autocomplete="off"></label><div class="sug">${['マフラー','ぼうし','コースター','あみぐるみ','バッグ'].map(x=>`<button data-g>${x}</button>`).join('')}</div><fieldset><legend>つかう針</legend><label><input type="radio" name="p-t" value="k" checked>かぎ針</label><label><input type="radio" name="p-t" value="b">棒針</label></fieldset><div class="row"><button data-x="">やめる</button><button class="go" data-x="go">はじめる</button></div>`,()=>{
  const n=$id('p-n').value.trim()||'作品'+(pjs().length+1);S.pj[Date.now().toString(36)+DEV]={n,t:pop.querySelector('[name=p-t]:checked').value,a:Date.now()};save();buddy('neu');logPage()});
 pop.querySelectorAll('[data-g]').forEach(b=>b.onclick=()=>{$id('p-n').value=b.textContent})}

// ---- ふりかえり ----
const REC=[['log','きょう'],['memo','ふりかえり'],['works','作品'],['badge','コレクション']],recTabs=p=>`<div class="rec">${REC.map(([h,n])=>`<a href="#${h}" ${h===p?'aria-current="page"':''}>${n}</a>`).join('')}</div>`;
const md=k=>{const d=unymd(k);return d.getMonth()+1+'月'+d.getDate()+'日'},big=m=>hm(m).replace(/(時間|分)/g,'<small>$1</small>');
const MCOL=['#7fa8c9','#d98ba0','#8fb573','#e9a2b8','#6fae8e','#8b8fc7','#4f9a98','#e2b13c','#c98a4b','#cf6a4a','#a8703f','#c9404c'];      // 月ごとの毛糸の色
const gotOn=k=>[...TROPHY.flatMap(t=>[1,2,3].filter(r=>S.seen[t.id+'.'+r]===k).map(r=>t.n+(t.g.length===3?`（${RANK[r]}）`:''))),...BADGES.filter(b=>S.seen[b.id]===k).map(b=>'実績「'+b.n+'」')];
function dayInfo(k){const a={};for(const[o,f]of[[S.log,'r'],[S.time,'m']])for(const i in o){const[d,p]=i.split('|');if(d===k&&o[i])(a[p]=a[p]||{r:0,m:0})[f]+=o[i]}return a}
function dayDlg(k){const a=dayInfo(k),f=pjs().map(e=>e[1]).filter(p=>p.d===k);
 say2(`<h2>${md(k)}</h2><ul class="dl">${Object.entries(a).map(([p,v])=>`<li><b>${esc(pjName(p))}</b><span>${[v.r?v.r+'だん':'',v.m?hm(v.m):''].filter(Boolean).join('・')}</span></li>`).join('')}${f.map(p=>`<li><b>「${esc(p.n)}」が完成！</b></li>`).join('')}${gotOn(k).map(x=>`<li><span>${x}</span></li>`).join('')}</ul><div class="row"><button data-x="">とじる</button></div>`)}
const redraw=f=>{const y=scrollY;f();scrollTo(0,y)};
let gM=false;
function memoPage(){const st=stats(),D=[...new Set([...Object.keys(st.day),...Object.keys(st.min)])].sort(),t=ymd(),[y,m]=calM.split('-').map(Number);
 if(!D.length){V.innerHTML=recTabs('memo')+say('budou','まだ、記録がないぶど。「きょう」で編んだ段や時間を入れると、ここにマフラーがのびていくぶど！');return}
 // マフラー：1日が1本のしま。編んだ分だけ太くなる
 let pm='';const scarf=D.map(k=>{const n=st.day[k]||0,w=Math.round(12+Math.min(90,n||(st.min[k]||0)/2)*.6),mo=k.slice(0,7),h=mo!==pm;pm=mo;return`<button data-d="${k}" style="width:${w}px;--c:${MCOL[+k.slice(5,7)-1]}" aria-label="${md(k)} ${n}だん ${st.min[k]||0}分">${h?`<i>${+k.slice(5,7)}月</i>`:''}</button>`}).join('');
 // 月のまとめ
 const M=D.filter(k=>k.startsWith(calM)),sum=o=>M.reduce((a,k)=>a+(o[k]||0),0),r=sum(st.day),mi=sum(st.min),best=[...M].sort((a,b)=>(st.day[b]||0)-(st.day[a]||0)||(st.min[b]||0)-(st.min[a]||0))[0],F=pjs().map(e=>e[1]).filter(p=>p.d&&p.d.startsWith(calM)),G=Object.entries(S.seen).filter(([k,v])=>typeof v==='string'&&v.startsWith(calM)&&k.startsWith('tp-')).length;
 // 週のグラフ
 const mon=unymd(t);mon.setDate(mon.getDate()-(mon.getDay()+6)%7);const W=rep(8,i=>{const s=new Date(mon);s.setDate(s.getDate()-(7-i)*7);let v=0;for(let j=0;j<7;j++){const q=new Date(s);q.setDate(q.getDate()+j);v+=(gM?st.min:st.day)[ymd(q)]||0}return{l:s.getMonth()+1+'/'+s.getDate(),v}}),mx=Math.max(...W.map(w=>w.v)),f=v=>gM?hm(v):v+'だん';
 const bars=W.map((w,i)=>`<button data-w="${i}" aria-label="${w.l}からの週 ${f(w.v)}"><span>${w.v&&(w.v===mx||i===7)?f(w.v):''}</span><i style="height:${w.v?Math.max(3,w.v/mx*100):0}px"></i><small>${i===7?'今週':w.l}</small></button>`).join('');
 // あゆみ：記録から節目をひろう
 const A=[[D[0],'はじめて記録をつけた']],R=[50,100,300,500,1000,2000,3000,5000,10000],H=[1,5,10,30,50,100,200,300];let c=0,cm=0;
 for(const k of D){const a=c,b=cm;c+=st.day[k]||0;cm+=st.min[k]||0;for(const n of R)if(a<n&&c>=n)A.push([k,`ぜんぶで<b>${n}だん</b>になった`]);for(const n of H)if(b<n*60&&cm>=n*60)A.push([k,`編んだ時間が<b>${n}時間</b>になった`]);for(const q of ROOMS)if(a<q.at&&c>=q.at)A.push([k,`「${q.n}」がひらいた`])}
 for(const[,p]of pjs())if(p.d)A.push([p.d,`「<b>${esc(p.n)}</b>」が完成した`]);for(const k in S.seen)if(typeof S.seen[k]==='string'&&k.startsWith('tp-')&&ITEM[k.slice(0,-2)])A.push([S.seen[k],`${ITEM[k.slice(0,-2)].n}${ITEM[k.slice(0,-2)].g.length===3?`（${RANK[k.slice(-1)]}）`:''}をもらった`]);
 A.sort((a,b)=>a[0]<b[0]?1:a[0]>b[0]?-1:0);
 V.innerHTML=recTabs('memo')+`<h2>これまでに編んだ</h2><p class="num"><b>${st.rows.toLocaleString()}</b>だん</p><p class="num sm"><b>${big(st.mins)}</b></p><dl class="sum"><div><dt>編んだ日</dt><dd>${st.days}<small>日</small></dd></div><div><dt>完成</dt><dd>${st.fin}<small>作品</small></dd></div><div><dt>トロフィー</dt><dd>${TROPHY.filter(x=>tier(x.id)).length}<small>こ</small></dd></div></dl>
 <h2 class="sub">わたしのマフラー</h2><p>編んだ日が1本のしまになって、のびていくよ。たくさん編んだ日ほど、太いしまになる。</p><div class="scarf"><div>${scarf}</div></div><p class="note">しまをおすと、その日の記録が見られるよ。</p>
 <h2 class="sub">月のまとめ</h2><div class="cal-h"><button id="c-p" aria-label="前の月">‹</button><b>${y}年${m}月</b><button id="c-n" aria-label="次の月" ${calM>=t.slice(0,7)?'disabled':''}>›</button></div>
 ${M.length?`<div class="mon" style="--c:${MCOL[m-1]}"><dl class="sum"><div><dt>段</dt><dd>${r}<small>だん</small></dd></div><div><dt>時間</dt><dd class="hm">${big(mi)}</dd></div><div><dt>編んだ日</dt><dd>${M.length}<small>日</small></dd></div></dl></div>${say(['meri','pocha','budou','kuma'][m%4],`いちばん編んだのは${md(best)}。${st.day[best]?st.day[best]+'だん':hm(st.min[best])}@！${F.length?` 「${F.map(p=>esc(p.n)).join('」「')}」も完成した@！`:''}${G?` トロフィーも${G}こもらった@。`:''}`,1)}`:'<p class="out">この月の記録は、ないよ。</p>'}
 <h2 class="sub">週ごとのグラフ</h2><div class="cats two2"><button data-g="0" aria-pressed="${!gM}">だん</button><button data-g="1" aria-pressed="${gM}">時間</button></div><div class="bars" role="group" aria-label="8週間のグラフ">${bars}</div><p class="note" id="g-t">ぼうをおすと、数がわかるよ。</p><details><summary>数字で見る</summary><table>${W.map(w=>`<tr><th>${w.l}からの週</th><td>${f(w.v)}</td></tr>`).join('')}</table></details>
 <h2 class="sub">あゆみ</h2><ol class="ayumi">${A.slice(0,40).map(([k,x])=>`<li><small>${unymd(k).getFullYear()!==new Date().getFullYear()?unymd(k).getFullYear()+'年':''}${md(k)}</small><span>${x}</span></li>`).join('')}</ol>`;
 const sc=$('.scarf');sc.scrollLeft=sc.scrollWidth;on('[data-d]',b=>dayDlg(b.dataset.d));on('[data-g]',b=>{gM=b.dataset.g==='1';redraw(memoPage)});on('[data-w]',b=>{const w=W[+b.dataset.w];$id('g-t').textContent=`${w.l}からの1週間：${f(w.v)}`});
 const mv=n=>{calM=ymd(new Date(y,m-1+n,1)).slice(0,7);redraw(memoPage)};on('#c-p',()=>mv(-1));on('#c-n',()=>mv(1))}

// ---- 作品 ----
const hue=id=>[...id].reduce((a,c)=>(a*31+c.charCodeAt(0))%360,7);
const hsl=h=>{const f=n=>{const k=(n+h/30)%12;return Math.round(255*(.68-.26*Math.max(-1,Math.min(k-3,9-k,1))))};return[f(0),f(8),f(4)]};
function worksPage(){const st=stats(),L=pjs().sort((a,b)=>(a[1].x?1:0)-(b[1].x?1:0)||(b[1].d||'9').localeCompare(a[1].d||'9')||b[1].a-a[1].a),has=o=>Object.keys(o).filter(k=>o[k]);
 V.innerHTML=recTabs('works')+`<h2>作品</h2>`+(L.length?`<ul class="works">${L.map(([id,p])=>{const D=[...new Set([...has(S.log),...has(S.time)].filter(k=>k.split('|')[1]===id).map(k=>k.slice(0,10)))].sort();
  return`<li class="${p.d?'ok':''} ${p.x?'off':''}"><div class="sw2" data-k="${id}"></div><div><b>${esc(p.n)}</b><small>${TOOL[p.t]}・${p.d?(D[0]&&D[0]<p.d?md(D[0])+'〜':'')+md(p.d)+'に完成':p.x?'お休み中':'編んでいるところ'}</small><p><span>${st.pj[id]||0}だん</span>${st.pmin[id]?'・<span>'+hm(st.pmin[id])+'</span>':''}${D.length?`・<span>${D.length}日</span>`:''}</p>${p.m?`<q>${esc(p.m)}</q>`:''}<button class="lnk" data-e="${id}" aria-label="${esc(p.n)}をなおす・消す">なおす・消す</button></div></li>`}).join('')}</ul>`:say('pocha','まだ、作品がないぽちゃ。「きょう」から、新しい作品をはじめるぽちゃ！'));
 // かぎ針は、わに編んだ編み地。棒針は、編み図から描いた編み地
 V.querySelectorAll('.sw2').forEach(e=>{const id=e.dataset.k,h=hue(id),P=Object.values(PAT);if(S.pj[id].t==='b')e.append(thumb(P[h%P.length].face||P[h%P.length].rows,hsl(h)));else e.innerHTML=`<img src="img/room/rug-round.webp?v=1" alt="" style="filter:hue-rotate(${h}deg)">`;if(S.pj[id].d)e.insertAdjacentHTML('beforeend','<img class="md" src="img/ui/medal-ok.webp?v=1" alt="完成">')});
 on('[data-e]',b=>editProj(b.dataset.e,worksPage))}
// 作品をなおす窓。「きょう」と「作品」の両方から開く。then＝終わったあとに、かき直す画面
function editProj(id,then){const p=S.pj[id];if(!p||p.del)return;
 say2(`<h2>作品をなおす</h2><label class="fld">名前<input id="e-n" maxlength="16" autocomplete="off" value="${esc(p.n)}"></label><label class="fld">ひとこと<input id="e-m" maxlength="40" autocomplete="off" value="${esc(p.m||'')}"></label><div class="row"><button data-x="">やめる</button><button class="go" data-x="ok">決定</button></div>${p.d?'<div class="row"><button data-x="un">まだ編む</button></div>':''}${p.d&&!p.x?'':`<div class="row"><button data-x="hide">${p.x?'お休みをやめる':'お休みにする'}</button></div><p class="note">${p.x?'お休みをやめると、また「きょう」に出てくるよ。':'お休みにすると、「きょう」に出なくなるよ。「作品」には残るから、いつでも、つづきを編めるよ。'}</p>`}<button class="lnk del" data-x="del">この作品を消す</button>`,a=>{
  if(a==='del')return delProj(id,then);const c=S.pj[id];if(!c||c.del)return then();      // 開いている間に、ほかの端末で消していたら、もどさない
  const q={...c,n:$id('e-n').value.trim()||c.n,m:$id('e-m').value.trim()};if(a==='un')delete q.d;if(a==='hide')q.x=c.x?0:1;S.pj[id]=q;save();then()})}
// 作品を完全に消す。消す前に、1回たしかめる
function delProj(id,then){const p=S.pj[id],st=stats(),r=st.pj[id]||0,m=st.pmin[id]||0,run=tm&&tm.p===id;
 popQ.unshift([`<h2>「${esc(p.n)}」を<wbr>消す？</h2>${chara('meri')}<p>消すと、<b>もとにもどせない</b>めり。</p>${r||m?`<p>この作品で編んだ<b>${[r?r+'だん':'',m?hm(m):''].filter(Boolean).join('と、')}</b>は、カレンダーに残るめり。毛糸も、トロフィーも、へらないめり。</p>`:''}${run?'<p>いま、時間をはかっているめり。消すと、タイマーもとまるめり。</p>':''}<div class="row"><button class="go" data-x="">やめる</button><button class="del" data-x="ok" disabled>消す</button></div>`,()=>{
  const c=S.pj[id];if(tm&&tm.p===id)setTm(null);if(c&&!c.del){S.pj[id]={n:'',t:c.t,a:c.a,x:1,del:1,...(c.d?{d:c.d}:{})};save()}then()}]);nextPop();      // ほかのお知らせが待っていても、先に出す
 // 前の窓のボタンを二重におしても、消えないように、少し待ってからおせるようにする
 const b=pop.querySelector('.del[data-x=ok]');setTimeout(()=>{if(b)b.disabled=false},700)}

// ---- トロフィーと実績 ----
let bCat=0,cSr='',bAll=false;
// もうすぐ取れるトロフィー：近い順に2つと、まだ編んでいない模様を1つ
function nextTrophy(st,n=2){const L=TROPHY.map(t=>[t,t.g[tier(t.id)]]).filter(([t,g])=>g>1&&st[t.s]<g).map(([t,g])=>({t,g,v:st[t.s]})).sort((a,b)=>b.v/b.g-a.v/a.g||a.g-b.g),seen={},A=L.filter(x=>!seen[x.t.s]&&(seen[x.t.s]=1)).slice(0,n);
 const p=TROPHY.find(t=>t.sr==='patt'&&!tier(t.id)&&pats().some(([k])=>'p_'+k===t.s));if(p)A.push({t:p,g:1,v:0});return A}
const nextCards=(st,n)=>{const A=nextTrophy(st,n);return A.length?`<ul class="nxt">${A.map(({t,g,v})=>`<li><button data-t="${t.id}">${itemPic(t)}<span><b>${t.n}${t.g.length>1?`（${RANK[tier(t.id)+1]}）`:''}</b>${t.sr==='patt'||t.sr==='month'?t.d:`あと<strong>${g-v}</strong>${t.u}<i class="bar"><i style="width:${v/g*100}%"></i></i><small>${t.d}${t.g.length>1?` ${g}${t.u}`:''}</small>`}</span></button></li>`).join('')}</ul>`:''};
const bindT=()=>on('[data-t]',b=>trophyDlg(ITEM[b.dataset.t]));
function badgePage(){checkBadges();
 // 実績は数が多いので、同じ種類の「つぎの1つ」より先は、ボタンをおすまでしまっておく
 const bL=BADGES.filter(b=>bCat===4?b.x:BCAT[bCat][1].includes(b.k)).sort((a,b)=>BCAT[bCat][1].indexOf(a.k)-BCAT[bCat][1].indexOf(b.k)||a.g-b.g),far=bCat===4?[]:bL.filter((b,i)=>!S.seen[b.id]&&bL.slice(0,i).some(a=>a.k===b.k&&!S.seen[a.id]));
 const st=stats(),has=c=>TROPHY.filter(t=>t.sr===c&&tier(t.id)).length,all=c=>TROPHY.filter(t=>t.sr===c).length,full=c=>TROPHY.every(t=>t.sr!==c||tier(t.id)===t.g.length);if(!cSr)cSr=(CASE.find(([c])=>c!=='knit'&&has(c)&&has(c)<all(c))||CASE[0])[0];const[sr,,cd]=CASE.find(c=>c[0]===cSr);
 V.innerHTML=recTabs('badge')+`<h2>トロフィー</h2><p>${TROPHY.filter(t=>tier(t.id)).length} / ${TROPHY.length} こ。部屋にもかざれるよ。</p><div class="row"><button id="b-hall">トロフィーの部屋を見る</button></div>${nextCards(st)?'<h3>もうすぐ、もらえる</h3>'+nextCards(st):''}
 <div class="cats srs">${CASE.map(([c,n])=>`<button data-sr="${c}" aria-pressed="${c===cSr}">${n}<small>${full(c)?'そろった！':has(c)+' / '+all(c)}</small></button>`).join('')}</div><p class="note">${cd}</p><ul class="case">${TROPHY.filter(t=>t.sr===sr).map(t=>{const r=tier(t.id),g=t.g[r];return`<li><button data-t="${t.id}" class="${r?'on':''}">${itemPic(t)}</button><b>${r||t.sr!=='story'?t.n:'？？？'}</b>${t.g.length===3?`<span class="rk">${[1,2,3].map(q=>`<i class="r${q} ${r>=q?'on':''}">${RANK[q]}</i>`).join('')}</span>`:''}${g?t.sr==='patt'||t.sr==='month'?`<small>${t.d}</small>`:`<i class="bar"><i style="width:${Math.min(100,st[t.s]/g*100)}%"></i></i><small>${t.g.length===3?RANK[r+1]+'まで':'あと'+(g-Math.min(st[t.s],g))+t.u+'。'} ${Math.min(st[t.s],g)} / ${g}${t.g.length===3?t.u:''}</small>`:`<small>${t.g.length===3?'ぜんぶとった！':t.d}</small>`}</li>`}).join('')}</ul>
 <h2 class="sub">たからもの</h2><p>${st.find} / ${TREASURE.length} 種類。1日に1つ、ぽちゃまるの部屋に落ちているよ。</p><ul class="tr">${TREASURE.map(t=>{const h=Object.values(S.find).includes(t.id);return`<li><button data-f="${t.id}" ${h?'':'disabled'} aria-label="${h?t.n:'まだ見つけていない'}">${h?`<img src="${pic('tr-'+t.id)}" alt="">`:'？'}</button></li>`}).join('')}</ul>
 <h2 class="sub">実績</h2><p>${BADGES.filter(b=>S.seen[b.id]).length} / ${BADGES.length} こ。1つとるごとに、毛糸を${PAY.badge}もらえるよ。</p><div class="cats">${BCAT.map(([n],j)=>`<button data-bc="${j}" aria-pressed="${j===bCat}">${n}</button>`).join('')}</div>${far.length?`<button id="b-far">${bAll?'先の実績をしまう':`もっと先の実績も見る（${far.length}こ）`}</button>`:''}<ul class="bdg">${bL.filter(b=>bAll||!far.includes(b)).map(b=>{const g=S.seen[b.id],i=ITEMS.find(x=>x.c===b.id),hid=b.x&&!g;return`<li class="${g?'on':''}"><img src="img/ui/medal${g?'-ok':''}.webp?v=1" alt="${g?'とった':'まだ'}"><span><b>${hid?'？？？':b.n}</b>${hid?'とったときに、わかるよ。':b.d}${i?`<em>ごほうび：${i.n}</em>`:''}${g?typeof g==='string'?`<small>${md(g)}</small>`:'':hid?'':`<i class="bar"><i style="width:${Math.min(100,st[b.k]/b.g*100)}%"></i></i><small>${Math.min(st[b.k],b.g)} / ${b.g}</small>`}</span></li>`}).join('')}</ul>`;
 on('#b-far',()=>{bAll=!bAll;redraw(badgePage)});
 on('[data-bc]',b=>{bCat=+b.dataset.bc;redraw(badgePage)});on('[data-f]',b=>{const t=TREASURE.find(x=>x.id===b.dataset.f),w=Object.keys(S.find).filter(k=>S.find[k]===t.id).sort()[0];say2(`<div class="big-it"><img src="${pic('tr-'+t.id)}" alt=""></div><h2>${t.n}</h2><p>${t.d}</p><p class="note">${md(w)}に見つけたよ。</p><div class="row"><button data-x="">とじる</button></div>`)});
 on('[data-sr]',b=>{cSr=b.dataset.sr;redraw(badgePage)});on('#b-hall',()=>location.hash='hall');bindT()}
function trophyDlg(t){const r=tier(t.id),st=stats(),nx=t.g[r];say2(`<div class="big-it ${r?'':'shade'}">${itemPic(t)}</div><h2>${r||t.sr!=='story'?t.n:'？？？'}${r&&t.g.length===3?`（${RANK[r]}）`:''}</h2><ul class="dl">${t.g.map((g,j)=>{const w=S.seen[t.id+'.'+(j+1)];return`<li>${t.g.length===3?`<b>${RANK[j+1]}</b><span>${t.d} ${g}${t.u}</span>`:`<span>${t.d}</span>`}<span>${w?md(w)+(t.g.length===3?'':'にもらったよ'):'まだ'}</span></li>`}).join('')}</ul>${nx>1&&st[t.s]<nx?`<p class="note">いま${st[t.s]}${t.u}。あと${nx-st[t.s]}${t.u}！</p>`:''}<div class="row"><button data-x="">とじる</button>${r?'<button class="go" data-x="show">部屋にかざる</button>':t.sr==='patt'?'<button class="go" data-x="knit">編みに行く</button>':''}</div>`,a=>{if(a==='knit'){const k=t.s.slice(2);if(pats().some(p=>p[0]===k)){S.pat=k;save()}location.hash='knit'}else show(t)})}

// ---- メリのお店 ----
const CAT=[['季節',i=>i.sea],['きせかえ',isWear],['おく',i=>i.k==='f'&&!i.sea],['かざる',i=>'wshL'.includes(i.k)&&!i.sea],['もよう',i=>'rWFT'.includes(i.k)&&!i.sea],['まど',i=>'MK'.includes(i.k)&&!i.sea]];let cat=0;
const SUB={3:[['','ぜんぶ'],['w','かべ'],['s','たな'],['h','天井'],['L','ライト']],4:[['','ぜんぶ'],['r','ラグ'],['W','かべ紙'],['F','ゆか'],['T','天井']],5:[['','ぜんぶ'],['M','まど'],['K','カーテン']]};let subK='';      // たなの中の、しぼりこみ
const HELLO=['いらっしゃいめり！ ゆっくり見ていってめり。','編んだ毛糸と、こうかんするめり。','きょうのおすすめは、ぜんぶめり！'];
// 上の絵（#stall）は、出したままにする。ふだんはメリ、着る物をおすと着る子、部屋の物をおすと今の部屋に置いた様子。
// ためすだけでは、毛糸も記録もかわらない（tryOn と pv は、お店を出ると消える）
let dWho='pocha',dSlot='H',dSel='';
const bdOf=i=>typeof i.c==='string'&&i.c!=='gift'&&BADGES.find(x=>x.id===i.c);
function shopPage(){if(!canWear(dWho,dSlot))dSlot='H';const st=stats(),y=yarnNow(st),now=new Date(),dr=cat===1;
 const L=ITEMS.filter(i=>i.c!==0&&(i.c!=='xmas'||owned(i))&&(dr?i.k===dSlot&&fits(dWho,i):CAT[cat][1](i))&&(!SUB[cat]||!subK||i.k===subK)&&(!i.sea||inSeason(i.sea,now)||owned(i))),on1=dr?worn(dWho,dSlot):dSel;
 $id('st-c').innerHTML=CAT.map(([n],k)=>`<button data-c="${k}" aria-pressed="${k===cat}">${n}</button>`).join('');
 V.innerHTML=`${SUB[cat]?`<div class="subs">${SUB[cat].map(([k,n])=>`<button data-sub="${k}" aria-pressed="${k===subK}">${n}</button>`).join('')}</div>`:''}<div class="grid shop">${L.map(i=>{const o=owned(i);return`<button data-b="${i.id}" class="${o?'own':bdOf(i)?'lk':''}" aria-pressed="${i.id===on1}">${itemPic(i)}<span>${i.n}</span><em>${o?'もっているよ':bdOf(i)?'実績でもらえる':i.c==='gift'?'プレゼント':YARN+i.c}</em></button>`}).join('')}</div>${cat?'':'<p class="note">季節の小物は、次の年も、また同じ季節にならぶよ。</p>'}`;
 $id('st-c').querySelectorAll('button').forEach(b=>b.onclick=()=>{cat=+b.dataset.c;subK='';if(cat===1||dSel&&isWear(ITEM[dSel]))dSel='';if(!dSel)pv=null;shopPage();const t=$id('stall').offsetTop;if(scrollY>t)scrollTo(0,t)});
 const K=$id('st-k');K.hidden=!dr;if(dr)kinds(K,dWho,dSlot,k=>{scrollTo(0,Math.min(scrollY,-parseFloat(getComputedStyle($id('stall')).top)||0));dSlot=k;dSel='';shopPage()});
 on('[data-sub]',b=>{subK=b.dataset.sub;shopPage()});on('[data-b]',b=>tryIt(ITEM[b.dataset.b]));stage(st,y)}
function tryIt(i){const id=i.id;
 if(isWear(i)){dWho=wearer(dWho,i);const off=worn(dWho,i.k)===id&&(dSel===id||wearOf(dWho,i.k)===id);if(cat)cat=1;dSlot=i.k;pv=null;if(!tryOn||tryOn.who!==dWho)tryOn={who:dWho};      // 着ている物をもう一度おすと、ぬぐ。ためしに着た物なら、もとの服にもどる
  if(off){delete tryOn[i.k];if(wearOf(dWho,i.k)===id){setWear(dWho,i.k,'');save()}}else{tryOn[i.k]=id;if('DUZ'.includes(i.k))for(const x of i.k==='D'?'UZ':'D')tryOn[x]=''}if(off&&'DUZ'.includes(i.k)&&!'DUZ'.split('').some(x=>tryOn[x]))for(const x of'DUZ')delete tryOn[x];dSel=off?'':id}
 else{dSel=id;const w=where(id);pv={i,list:isDeco(i)?[]:w?[w]:pvSpots(i),n:0}}
 shopPage();if(isWear(i)&&dSel)hop($id('stall').querySelector('.st-w .chara'))}
function stage(st,y){const A=$id('stall'),q=s=>A.querySelector(s),i=ITEM[dSel],mode=cat===1||i&&isWear(i)?'w':i?'r':'m';A.dataset.m=mode;
 q('#st-y').innerHTML=YARN+`<b>${y}</b>`;
 if(mode==='w'){const w=q('.st-w');if(w.dataset.who!==dWho){w.dataset.who=dWho;w.innerHTML=(WHO_WEAR.length>1?`<div class="st-p">${WHO_WEAR.map(x=>`<button data-w="${x}" aria-pressed="${x===dWho}">${NAME[x]}</button>`).join('')}</div>`:'')+chara(dWho)+'<button class="st-0">ぜんぶ<br>はずす</button><button class="st-0 st-a">ぜんぶ<br>買う</button>';
   w.querySelector('.st-a').onclick=buyAll;
   w.querySelector('.st-0').onclick=()=>{bareAll(dWho);tryOn=null;dSel='';shopPage();hop(w.querySelector('.chara'));q('#st-t').innerHTML='<b>店長のメリ</b>ぜんぶはずしためり。また着られるめり。'};
   w.querySelectorAll('[data-w]').forEach(b=>b.onclick=()=>{cat=1;dWho=b.dataset.w;tryOn=null;dSel='';shopPage()})}
  w.querySelector('.st-a').hidden=!tryBuy(dWho).length;w.querySelector('.st-0').disabled=!slotsOf(dWho).some(([k])=>worn(dWho,k))}
 const at=pv&&pv.list[pv.n];
 // 部屋がまるごと入る引き。部屋の外がわは、同じ壁とゆかをつづけて見せる
 if(mode==='r'){const e=q('.st-r'),W=e.clientWidth,h=e.clientHeight,k=i.k,up='TLhMK'.includes(k),u=h/(up?'MK'.includes(k)?8.3:7:12),oy=up?2.368*u:0,pw=u*10,all=pw*st.room,sp=at&&ROOMS[at[0]].sp[at[1]],      // 天井と窓の物は、上の方を大きく見せる。u=部屋の1マス
   x=at?(at[0]+sp[1]/100)*pw:k==='L'?ROOMS[0].lx/100*pw:'MK'.includes(k)?ROOMS[0].fix[0][1]/100*pw:pw/2,c=at?(at[0]+.5)*pw:pw/2,X0=all<=W?(W-all)/2:Math.min(0,Math.max(W-all,W/2-(up?x:(x+c)/2))),X=at&&(k==='w'&&sp[2]<30||k==='h')?Math.min(X0,W-158-x):X0,bg=roomBg();      // 右上のボタンに、かくれないように
  let y=0;if(at){const[iw,ih]=SIZE[art(i.id)],q1=k==='s'?Math.min(.62,1.32/ih):k==='w'&&sp[2]<19?Math.min(1,2.15/ih):1;y=12*u*sp[2]/100-ih*q1*u*(k==='w'?.5:1)}
  e.innerHTML=`<div class="st-bg" style="${bg};top:${oy-2.368*u}px;height:${15.789*u}px;background-size:${pw}px 19.63%,${pw}px 3.2%,${pw}px 59.53%,${pw}px 38.39%;background-position:${X}px -.79%,${X}px 19.5%,${X}px 15.2%,${X}px 105.83%"></div><div class="rm-in" style="height:${12*u}px;transform:translate(${X}px,${oy}px)">${panels(st,skyNow(),bg)}</div>${at&&k!=='h'?`<i class="here" style="left:${X+x}px;top:${Math.max(30,y)}px"></i>`:''}`}
 else q('.st-r').innerHTML='';
 // メリのひとことと、ボタン
 const o=i&&owned(i),b=i&&bdOf(i),wr=i&&isWear(i),can=i&&!o&&typeof i.c==='number'&&y>=i.c,tk=i&&'AOIP'.includes(i.k),now=o&&(wr?wearOf(dWho,i.k)===i.id:at?slotOf(...at)===i.id:S.deco[i.k]===i.id);
 q('#st-t').innerHTML=!i?`<b>店長のメリ</b>${mode==='w'?'小物をおすと、着てみられるめり。':HELLO[new Date().getDate()%3]}`:`<b>${i.n}</b>${o?now?wr?tk?'つけているめり。もう一度おすと、はずれるめり。':'着ているめり。もう一度おすと、ぬげるめり。':'いま、かざってあるめり。':wr?`もっているめり。${tk?'つけて':'着て'}みるめり？`:'もっているめり。ここに置くめり？':b?`実績「${b.n}」でもらえるめり。<small>${b.d}</small>`:i.c==='gift'?'この季節に来ると、もらえるめり。':can?`毛糸${i.c}と、こうかんめり。`:`毛糸${i.c}。あと${i.c-y}で、こうかんできるめり。`}`;
 const B=[];if(!wr&&at&&pv.list.length>1)B.push('<button data-z="next">べつの場所</button>');if(can)B.push('<button class="go" data-z="buy">こうかん</button>');else if(o&&wr){if(!now)B.push('<button class="go" data-z="on">'+(tk?'つける':'着る')+'</button>')}else if(o&&!now)B.push('<button class="go" data-z="put">かざる</button>');
 q('.st-b').innerHTML=B.join('');
 const put1=()=>{if(wr){setWear(dWho,i.k,i.id);if(tryOn)for(const x of'DUZ'.includes(i.k)?i.k==='D'?'DUZ':'D'+i.k:i.k)delete tryOn[x];save()}else if(at)put(...at,i.id);else{setDeco(i.k,i.id);save()}};
 A.querySelectorAll('[data-z]').forEach(e=>e.onclick=()=>{const z=e.dataset.z;
  if(z==='next')pv.n=(pv.n+1)%pv.list.length;
  else if(z==='buy')return say2(`<div class="big-it">${itemPic(i,1)}</div><h2>${i.n}</h2><p>毛糸${i.c}と、こうかんするめり？ のこりは${y-i.c}になるめり。</p><div class="row"><button data-x="">やめる</button><button class="go" data-x="buy">こうかん</button></div>`,()=>{if(owned(i)||yarnNow()<i.c)return;S.own[i.id]=1;if(wr||at&&!slotOf(...at))put1();else save();shopPage();A.querySelectorAll('.chara').forEach(hop);checkBadges()});
  else{put1();checkBadges()}shopPage();if(z==='on')hop(q('.st-w .chara'))})}
