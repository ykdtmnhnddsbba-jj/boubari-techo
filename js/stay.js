/* あみ図の森にいた時間（このサイトを開いて使っていた時間）。編んだ時間（S.time）とは別の物で、毛糸・実績・トロフィー・手紙・通知には使わない
   ・画面が見えていて、さいごにさわってから STAY_LIM 分までを数える。別のアプリ、画面オフ、しまったタブは数えない
   ・数えた分は、20秒ごとと、画面がかくれる時に、端末の amizu.play に足す。{t:どこまで数えたか, d:{日:[ミリ秒…]}}
     t より前は数えないので、タブをいくつ開いていても、同じ時間を2回は足さない
   ・S.play … '日|端末' → [秒…]（順番は STAY）。ほかの記録を保存する時に、いっしょに入れる（これだけで保存や同期はしない）
     端末ごとに分かれていて、ふえるだけなので、合わせる時は大きい方（cloud.js の newPlay）。はじめて数えるまで項目はない
   app.js が stayIn()（S に入れる）と stayStart() を、play.js の logPage が stayCard() と stayBind() を呼ぶ */
const STAY_K='amizu.play',STAY=[['レッスン',5],['編むモード',15],['へや',3],['おみせ',3],['きろく',3]];      // 名前と、さわらなくても数える分。順番は変えない（足すのは後ろに）
const STAY_TICK=20000,stayCat=()=>({lesson:0,book:0,knit:1,shop:3,log:4,memo:4,works:4,badge:4})[page()]??2;
let sOn=false,sMark=0,sTouch=0,sCat=2,sMem=null;
function stayRead(){try{const o=JSON.parse(localStorage.getItem(STAY_K));if(o&&o.d&&typeof o.d==='object')return sMem=o}catch(e){}return sMem||{t:0,d:{}}}
// a から b までを足す。日をまたいだら、0時で分ける
function stayAdd(a,b,now){if(b<=a)return;const L=stayRead();if(L.t<=now+60000)a=Math.max(a,L.t||0);      // t がずっと先なら、時計を直した後なので、気にしない
 if(b<=a)return;
 L.t=b;while(a<b){const q=new Date(a),d=ymd(q),e=Math.min(b,+new Date(q.getFullYear(),q.getMonth(),q.getDate()+1));
  if(!Array.isArray(L.d[d]))L.d[d]=((okPlay(S.play).find(([k])=>k===d+'|'+DEV)||[])[1]||[]).map(s=>s*1000);
  const A=L.d[d];while(A.length<STAY.length)A.push(0);A[sCat]=(A[sCat]||0)+e-a;a=e}
 sMem=L;try{localStorage.setItem(STAY_K,JSON.stringify(L))}catch(e){}}
// いままでの分を足す。1分より長くあいていたら、端末が眠っていたので、そのあいだは数えない
function stayCount(){const now=Date.now();if(!sOn)return;const lim=sTouch+STAY[sCat][1]*60000;stayAdd(sMark,Math.min(now,lim,now-sMark>60000?sMark+STAY_TICK:now),now);sMark=now;sCat=stayCat()}
const stayMine=()=>{const o={},D=stayRead().d;for(const d in D)if(Array.isArray(D[d]))o[d+'|'+DEV]=D[d].map(n=>Math.floor(n/1000));return o};
function stayIn(){const p=newPlay(S.play,stayMine());if(p)S.play=p}
function stayStart(){if(parent!==window)return;                 // Googleのログインを取り直す、見えない枠の中では数えない
 const show=()=>{sOn=!document.hidden;sMark=sTouch=Date.now();sCat=stayCat();if(sOn)stayDraw()},hide=()=>{stayCount();sOn=false},touch=()=>{const t=Date.now();if(t>sTouch+STAY[sCat][1]*60000)stayCount();sTouch=t};
 show();setInterval(stayCount,STAY_TICK);
 document.addEventListener('visibilitychange',()=>document.hidden?hide():show());addEventListener('pagehide',hide);addEventListener('pageshow',e=>{if(e.persisted)show()});
 for(const e of['pointerdown','keydown','wheel'])addEventListener(e,touch,{capture:true,passive:true});
 addEventListener('hashchange',()=>{touch();stayCount()})}

// ---- 「きろく」に出す所 ----
let sWeek=false,sDay='';
const sMon=d=>{const q=unymd(d);q.setDate(q.getDate()-(q.getDay()+6)%7);return ymd(q)},sPlus=(d,n)=>{const q=unymd(d);q.setDate(q.getDate()+n);return ymd(q)};
// 分にする時は、内わけをたすと合計になるように、はしたの大きい物から1分ずつ配る
function sSplit(A,m){const t=A.reduce((a,b)=>a+b,0);if(!t)return A.map(()=>0);const x=A.map(s=>s/t*m),o=x.map(Math.floor);let r=m-o.reduce((a,b)=>a+b,0);
 for(const i of x.map((_,i)=>i).sort((a,b)=>x[b]-o[b]-x[a]+o[a]||a-b))if(r-->0)o[i]++;return o}
const sHm=(m,s)=>m||!s?hm(m):'1分より短い';
function stayCard(){stayCount();const by={};for(const[k,A]of okPlay(newPlay(S.play,stayMine()))){const d=k.slice(0,10),o=by[d]=by[d]||STAY.map(()=>0);A.forEach((s,i)=>{if(i<o.length)o[i]+=s})}
 const t=ymd(),D=Object.keys(by).sort(),first=D[0]||t;if(!sDay||sDay>t)sDay=t;
 const sec=d=>(by[d]||[]).reduce((a,b)=>a+b,0),min=d=>Math.floor(sec(d)/60),wk=d=>rep(7,i=>sPlus(sMon(d),i)),tot=(L,f)=>L.reduce((a,d)=>a+f(d),0);
 const L=sWeek?wk(sDay):[sDay],m=tot(L,min),s=tot(L,sec),A=STAY.map((_,i)=>tot(L,d=>by[d]?by[d][i]:0)),M=sSplit(A,m),mx=Math.max(1,...A),W=L.map(min),wx=Math.max(1,...W),w0=sMon(t);
 const name=sWeek?(L[0]===w0?'今週':L[0]===sPlus(w0,-7)?'先週':`${md(L[0])}〜${md(L[6])}`):sDay===t?'きょう':sDay===sPlus(t,-1)?'きのう':md(sDay)+'（'+'日月火水木金土'[unymd(sDay).getDay()]+'）';
 return`<section class="stay" id="stay"><h2 class="sub">あみ図の森にいた時間</h2><dl class="sum"><div><dt>きょう</dt><dd class="hm">${big(min(t))}</dd></div><div><dt>今週</dt><dd class="hm">${big(tot(wk(t),min))}</dd></div></dl>
 <div class="cats two2"><button data-sw="0" aria-pressed="${!sWeek}">1日</button><button data-sw="1" aria-pressed="${sWeek}">1週間</button></div>
 <div class="cal-h"><button data-sn="-1" aria-label="前の${sWeek?'週':'日'}" ${(sWeek?L[0]>sMon(first):sDay>first)?'':'disabled'}>‹</button><b>${name}</b><button data-sn="1" aria-label="次の${sWeek?'週':'日'}" ${(sWeek?L[0]<w0:sDay<t)?'':'disabled'}>›</button></div>
 <p class="st-n" role="status">${s?sHm(m,s):sDay===t||sWeek&&L[0]===w0?'まだ、これから':'開いていないよ'}</p>
 ${sWeek&&s?`<div class="bars w7">${L.map((d,i)=>`<div aria-label="${md(d)} ${sHm(W[i],sec(d))}"><span>${W[i]?big(W[i]):''}</span><i style="height:${W[i]?Math.max(3,W[i]/wx*90):0}px"></i><small>${'月火水木金土日'[i]}</small></div>`).join('')}</div>`:''}
 ${s?`<ul class="st-l">${STAY.map(([n],i)=>A[i]?`<li><b>${n}</b><i><i style="width:${A[i]/mx*100}%"></i></i><span>${sHm(M[i],A[i])}</span></li>`:'').join('')}</ul>`:''}
 <p class="note">このサイトの画面を開いて、使っていた時間だよ。編んだ「じかん」とは、べつの数。長くさわっていない時間は、入らないよ。${D.length?`${unymd(first).getFullYear()===new Date().getFullYear()?'':unymd(first).getFullYear()+'年'}${md(first)}から数えているよ。`:''}</p></section>`}
function stayDraw(){const e=$id('stay');if(e){e.outerHTML=stayCard();stayBind()}}
function stayBind(){const e=$id('stay');if(!e)return;
 e.querySelectorAll('[data-sw]').forEach(b=>b.onclick=()=>{sWeek=b.dataset.sw==='1';stayDraw();$id('stay').querySelector(`[data-sw="${b.dataset.sw}"]`).focus({preventScroll:true})});
 e.querySelectorAll('[data-sn]').forEach(b=>b.onclick=()=>{const n=+b.dataset.sn,t=ymd();sDay=sPlus(sWeek?sMon(sDay):sDay,sWeek?n*7:n);if(sDay>t||sWeek&&sMon(sDay)===sMon(t))sDay=t;stayDraw();const q=$id('stay').querySelector(`[data-sn="${n}"]`);if(!q.disabled)q.focus({preventScroll:true})})}
