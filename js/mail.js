/* 3人からの手紙。毎日1通、月曜は、先週のまとめがもう1通とどく。文は mail-text.js と mail-more.js（ぷーは mail-kuma.js）、絵は img/mail/（tools/forest-art/mail.py）
   ・S.mail  … 'd日にち'（毎日の手紙）か 'w日にち'（週の手紙） → '書いた時刻|{中身}'。とどいたときに文を決めて、あとで記録を直しても変えない
   ・S.mopen … 手紙 → はじめて開けた日
   どちらも、どちらかの端末にあれば残す（cloud.js の ANY）。2台で同じ日の手紙ができたら、早く書かれた方が残るので、ふえない
   ・お返事は、同じ S.mail の 'r…'（mail-re.js）。手紙の数や一らんには入らない（mRead が null にする）
   ・何日も来なかったときは、ためずに1通にまとめる。まえの手紙からあとの記録も、その1通に入る */
const MW={p:'pocha',b:'budou',k:'kuma'},mAdd=(d,n)=>{const q=unymd(d);q.setDate(q.getDate()+n);return ymd(q)},mGap=(a,b)=>Math.round((unymd(b)-unymd(a))/864e5),mHash=t=>[...t].reduce((a,c)=>(a*33+c.charCodeAt(0))%99991,7),mDay=d=>'日月火水木金土'[unymd(d).getDay()]+'曜日';
const mRead=id=>{const v=S.mail[id];try{const m=JSON.parse(v.slice(v.indexOf('|')+1));if(!MW[m.w]||!Array.isArray(m.p))return null;return callIn({id,d:id.slice(1),...m,...mShow(m,id)})}catch(e){return null}};
// 読む時の形。追伸は、いちばん後ろにつないで、いっしょに直す
const mShow=(m,id)=>{const L=mGaya([...m.p,...(m.s?[m.s]:[])].map(t=>mTail(String(t),m.w)),m.w,id);return m.s?{p:L.slice(0,-1),s:L[L.length-1]}:{p:L}};
const mAll=()=>Object.keys(S.mail).map(mRead).filter(Boolean).sort((a,b)=>a.d<b.d?-1:a.d>b.d?1:a.id<b.id?-1:1);
const mailNew=()=>mAll().filter(m=>!S.mopen[m.id]);

/* ---- その日にしたこと ---- */
// 章を、ぜんぶ読んだか。T があれば、その日より前に読みおわったか
const mPast=(v,T)=>!!v&&(typeof v!=='string'||v<T),mChap=(c,T='9')=>rep(c[3]-c[2],j=>mPast(S.les[c[2]+j],T)).every(Boolean);
function mFacts(d,st){const les=Object.keys(S.les).filter(i=>S.les[i]===d||S.les[i]===true&&S.at[i]===0&&S.u['at.'+i]&&ymd(new Date(S.u['at.'+i]))===d).map(Number).filter(i=>LESSONS[i]).sort((a,b)=>a-b),P=pjs().map(e=>e[1]);
 return{r:st.day[d]||0,m:st.min[d]||0,les,pat:Object.keys(S.done).filter(k=>S.done[k]===d&&PAT[k]),chap:CHAP.reduce((a,c,i)=>!c[4]&&les.some(l=>l>=c[2]&&l<c[3])&&mChap(c)?i:a,-1),draw:(m=>!!m&&ymd(new Date(m.t))===d)(okMine(S.mine)),fin:P.filter(p=>p.d===d).map(p=>p.n),neu:P.filter(p=>!p.x&&!p.d&&p.a&&ymd(new Date(p.a))===d).map(p=>p.n),tro:TROPHY.filter(t=>[1,2,3].some(r=>S.seen[t.id+'.'+r]===d)).map(t=>t.n)}}
const mDid=f=>!!(f.r||f.m||f.les.length||f.pat.length||f.fin.length);
const mAmt=(r,m)=>[r?r+'だん':'',m?hm(m):''].filter(Boolean).join('と、');
const mWhat=f=>mAmt(f.r,f.m)||(f.les.length?'レッスン「'+LESSONS[f.les[f.les.length-1]].name+'」':f.pat.length?'「'+PAT[f.pat[0]].name+'」':'「'+f.fin[0]+'」');

/* ---- 手紙を書く ---- */
// 語尾。文のおわりには、かならずつける（「」の中は、人のことばや名前なので、さわらない）。「ね」「よ」などは、語尾の前に出す。
// 手紙を読む時（mRead）にも通すので、前にとどいた手紙も、記録を書きかえずに、新しい形で出る。何度通しても同じ
function mTail(t,w){const E=END[MW[w]];let o='',q=0,b='';
 const y=E.match(/ー*$/)[0];      // 「ぷー」のように、語尾がのばす音でおわる人
 const put=()=>{const m=b.match(/^([\s\S]*?)([ー…]*[。！？]*\s*)$/);let x=m[1],z=m[2];if(y&&z.startsWith(y)&&(x+y).endsWith(E)){x+=y;z=z.slice(y.length)}x=x.replace(new RegExp(E+'(よね|ね|よ|の|ぞ)$'),'$1'+E);
  // 「やったー！」のように、のばす音は、語尾の前に残す
  if(x&&!x.endsWith(E)){const l=z.match(/^ー*/)[0];x+=l+E;z=z.slice(l.length)}o+=x+z;b=''};
 for(let i=0;i<t.length;i++){const c=t[i];if(c==='\n'&&!q){if(b)put();o+=c;continue}b+=c;if(c==='「')q++;else if(c==='」')q=Math.max(0,q-1);else if(!q&&/[。！？]/.test(c)&&!/[。！？]/.test(t[i+1]||''))put()}
 if(b.trim())put();return o}
// 文のおわりの「。」を、文の中身に合わせて、絵文字や「！」「♪」にかえる。手紙を読む時にだけ通す（記録には「。」のまま残す）。同じ手紙は、いつ見ても同じになる。
// 絵文字は、古いAndroidにもある物（Unicode 9 まで）だけ。1通に6つまで、同じ絵文字は1回だけ。さびしい文や、体を心配する文は、にぎやかにしない
const MEMO=[['おめでとう|完成|お祝い','🎉'],['さびし','😢'],['ごめん','💦'],['トロフィー','🏆'],['クリスマス|ツリー','🎄'],['ココア|お茶','🍵'],['クッキー|おやつ|おかし','🍪'],['ねむ|おやすみ|ふとん','💤'],['お手紙|ポスト|ふうとう|切手','💌'],['オーロラ|星','⭐'],['月さま|夜','🌙'],['寒|雪|こたつ','⛄'],['桜|さくら|春','🌸'],['花','🌼'],['雨|かさ','☔'],['ひまわり|夏|暑','🌻'],['落ち葉|秋|もみじ','🍁'],['葉っぱ|芽|森','🌿'],['本を|ノート|レッスン|編み図','📖'],['海|魚','🐟'],['鳥','🐤'],['ペンギン','🐧'],['ぶどう(?!くん)','🍇'],['すごい|えらい|すてき|かっこいい','✨'],['ありがとう|うれし|大すき|だいすき|だいじ','💕'],['歌|曲|音','🎵'],['にこにこ|にっこり|わら','😊'],['楽しみ|わくわく|おもしろ|あそ','😆'],['またぽちゃ|またぶど|またぷ|待って|会お','👋'],['おうえん|がんば|力|だんも','💪'],['毛糸|リボン|マフラー','🎀'],['なやん|まよ|わからな|まちがえ|しっぱい','😅']].map(([k,e])=>[new RegExp(k),e]);
const mGaya=(L,w,id)=>{const used=new Set();let ex=0,near=0,n=0;return L.map(t=>{let q=0,b='',o='';for(let i=0;i<t.length;i++){const c=t[i];b+=c;if(c==='「')q++;else if(c==='」')q=Math.max(0,q-1);if(q||!/[。！？]/.test(c)||/[。！？]/.test(t[i+1]||''))continue;
  n++;const one=c==='。'&&!/[。！？]$/.test(b.slice(0,-1)),low=/さびし|ごめん|心配|いた[いく]|つかれ|むり|かぜ|体|休|気をつけ|だいじょうぶ/.test(b),e=n-near>1&&used.size<6&&(one||c==='！'&&/おめでとう|完成|クリスマス/.test(b))&&MEMO.find(([k,e])=>k.test(b)&&!used.has(e)&&(!low||/[😢💦🍵💤💕🌿💪]/u.test(e)));
  if(e){used.add(e[1]);near=n;o+=(one?b.slice(0,-1):b)+e[1];ex=0}
  else if(one&&!low){const h=mHash(id+b)%10,m=w==='p'?h<4&&ex<2?'！':h<7?'♪':'。':h<3&&ex<1?'！':h<6?'♪':'。';ex=m==='！'?ex+1:0;o+=b.slice(0,-1)+m}
  else{ex=c==='！'?ex+1:0;o+=b}
  if(o.slice(-1)!=='。'&&/\S/.test(t[i+1]||''))o+=' ';b=''}return o+b})};
const mEnd=(t,w)=>mTail(t.replaceAll('@',END[MW[w]]),w);
function mWriter(w,old){const mine=old.filter(m=>m.w===w).reverse(),u={};
 // 同じ文の集まりからは、前に使った文の、つぎの文を使う
 // 文がまだない話（あとから足した季節や章など）は null。その話はしないで、手紙はとどける
 const at=key=>{let L=MAIL;for(const k of key.split('.'))L=L&&L[k];L=(Array.isArray(L)?L:[L]).filter(t=>typeof t==='string'&&t);if(!L.length)return null;const p=mine.find(m=>m.u&&Number.isInteger(m.u[key]));return[L,(p?p.u[key]+1:key==='news.'+w?0:mHash(key+w+ymd()))%L.length,p]};
 return{u,first:!mine.length,
  // その話を、さいごにした日（まだなら ''）。つぎの文が、90日より近くに出ていたら null
  last(key,T){const a=at(key);if(!a)return null;const[,i,p]=a;return mine.some(m=>m.u&&m.u[key]===i&&mGap(m.d,T)<90)?null:p?p.d:''},
  say(key,v={}){const a=at(key);if(!a)return'';const[L,i]=a;u[key]=i;
  return mEnd(L[i],w).replace(/\{(\w)\}/g,(_,k)=>v[k])}}}
const mSea=d=>{const k=+d.slice(5).replace('-','');return k>=1201||k<301?'w':k<601?'s':k<701?'r':k<916?'u':'a'};
// 文のはじめに来たら、「それに、」や「…も、」をとる
const mHead=t=>t.replace(/^(それに|そして|しかも|それから|そうそう)、/,'').replace(/^((?:レッスン|お手本|トロフィー)?の?「[^」]*」)も、/,'$1を、');
function mPack(o){return new Date().toISOString()+'|'+JSON.stringify(o)}
function mTell(W,w,f,st,d){const o=[],s=(k,v)=>{const t=W.say(k,v);if(t)o.push(t);return t},B=(n,a,b)=>n<a?'s':n<b?'m':'l',last=a=>a[a.length-1];
 if(f.r&&f.m)s('both.'+w,{r:f.r,t:hm(f.m)});else if(f.r)s(`rows.${w}.${B(f.r,10,30)}`,{r:f.r});else if(f.m)s(`mins.${w}.${B(f.m,20,60)}`,{t:hm(f.m)});
 if(f.les.length)s(`les.${w}.${f.les.length>1?'n':1}`,{l:LESSONS[last(f.les)].name,n:f.les.length});
 if(f.chap>=0)s(`chap.${f.chap}.${w}`)||s('chap.x.'+w,{c:CHAP[f.chap][0]});
 const pat=f.pat.filter(k=>k!=='mine');if(f.fin.length)s('fin.'+w,{w:f.fin.join('」と「')});if(pat.length)s('pat.'+w,{a:pat.map(k=>PAT[k].name).join('」と「')});if(f.pat.length>pat.length)s('own.knit.'+w);else if(f.draw)s('own.draw.'+w);if(f.neu.length&&o.length<4)s('neu.'+w,{w:f.neu[0]});if(f.tro.length&&o.length<4)s('tro.'+w,{o:f.tro[0]});
 // うれしい発見は、1つだけ
 const before=Object.keys(st.day).filter(k=>k<d).reduce((a,k)=>a+st.day[k],0),v=[5e3,4e3,3e3,2500,2e3,1500,1e3,700,500,300,200,100,50].find(n=>before<n&&before+f.r>=n);const op=ROOMS.filter(R=>before<R.at&&before+f.r>=R.at).pop()||HALL.find(R=>R.u&&S.flag['hr.'+R.id]===d);let run=1;while(mDid(mFacts(mAdd(d,-run),st)))run++;const y=st.day[mAdd(d,-1)]||0;
 if(op)s('open.'+w,{o:op.n});else if(v)s('total.'+w,{v});else if([3,5,7,10,14,20,30,50,100].includes(run))s('streak.'+w,{s:run});else if(y&&f.r>y&&o.length<4)s('up.'+w,{u:f.r-y});
 if(o.length)o[0]=mHead(o[0]);return o}
// 近況のかわりに、ときどきする話。もう見た部屋、読みおわった章、いまの季節の品。しばらくしていない話から選ぶ
const MTOP={r:{attic:4,terrace:5,garden:6},c:{ch7:7,ch8:8,ch9:9,ch10:10,ch11:11,ch12:12,ch13:13,ch14:14,ch15:15,ch16:16,ch17:17,ch18:18,ch19:19,ch20:20,ch21:21}};
function mTopic(W,w,T){const D=unymd(T),K=[],v={};
 for(const k in SEASONS)if(inSeason(k,D))K.push(`sit.${k}.${w}`);
 const own=ITEMS.filter(i=>i.sea&&inSeason(i.sea,D)&&owned(i));if(own.length){v.i=own[mHash(T+w)%own.length].n;K.push('sown.'+w)}
 for(const k in MTOP.r)if(mPast(S.flag['rm.'+MTOP.r[k]],T))K.push(`top.${k}.${w}`);
 for(const R of HALL)if(R.u&&mPast(S.flag['hr.'+R.id],T))K.push(`top.${R.id}.${w}`);
 for(const k in MTOP.c)if(CHAP[MTOP.c[k]]&&mChap(CHAP[MTOP.c[k]],T))K.push(`top.${k}.${w}`);
 {const m=okMine(S.mine);if(m&&ymd(new Date(m.t))<T)K.push('top.mine.'+w)}
 const c=K.map(k=>[W.last(k,T),k]).filter(x=>x[0]!==null).sort((a,b)=>a[0]<b[0]?-1:a[0]>b[0]?1:0)[0];return c?W.say(c[1],v):''}
const mKuma=T=>!!S.seen.kuma&&S.seen.kuma<T,mLast=(L,w)=>L.reduce((a,m)=>m.w===w?m.d:a,'');
function mNext(T,L,not,turn){const[x,y]=Object.keys(MW).filter(w=>w!==not).sort((p,q)=>mLast(L,p)<mLast(L,q)?-1:mLast(L,p)>mLast(L,q)?1:0);return turn||!mLast(L,x)||mHash(T+'w')%5<3?x:y}
function mDaily(T,old,st,start){const Y=mAdd(T,-1),daily=old.filter(m=>m.id[0]==='d'),prev=daily[daily.length-1];
 if(start===T&&!mDid(mFacts(Y,st)))return{w:'p',k:'h',n:-1,t:MAIL.to.p[0],p:[MAIL.first.p,...MAIL.welcome].map(t=>mEnd(t,'p')),c:mSea(T),u:{}};
 // だれが書くか。だいたい、かわりばんこ。同じ人が3回つづくことはない
 // ぷーが来た日のつぎの日からは、3人で。前の手紙と、ちがう人。しばらく書いていない人が、書きやすい（まだ書いていない人が、さき）
 const a=prev?prev.w:mHash(T)%2?'p':'b',b=daily.length>1?daily[daily.length-2].w:'',w=prev&&mKuma(T)?mNext(T,daily,a):prev&&(a===b||mHash(T+'w')%5)?(a==='p'?'b':'p'):a,W=mWriter(w,old),s=(k,v)=>W.say(k,v),n=daily.filter(m=>m.w===w).length;
 // 前の手紙からあとの日で、何かした日
 const vis=Object.keys(S.vis).filter(d=>d<T).sort().pop()||start;let from=prev&&prev.d<T?prev.d:vis<Y?vis:Y;if(from<start)from=start;if(mGap(from,T)>60)from=mAdd(T,-60);const act=[];for(let d=from;d<T;d=mAdd(d,1)){const f=mFacts(d,st);if(mDid(f))act.push([d,f])}
 const hit=act.find(x=>x[0]===Y),lastAct=act.filter(x=>x[0]!==Y).pop(),g=mGap(vis,T)-1,also=lastAct?[s('also.'+w,{d:mGap(lastAct[0],T)>6?unymd(lastAct[0]).getMonth()+1+'月'+unymd(lastAct[0]).getDate()+'日':mDay(lastAct[0]),x:mWhat(lastAct[1])})]:[];
 const q=hit?'done':g<1?'came':g<2?'one':g<14?'away':'long',late=prev&&prev.d===Y&&['came','one','away','long'].includes(prev.q)&&(f=>f.r||f.m)(mFacts(mAdd(Y,-1),st));
 const P=[W.first?s('first.'+w):s('hi.'+w),[...(hit?mTell(W,w,hit[1],st,Y):[s(q+'.'+w,{g})]),...also,...(late?[s('late.'+w)]:[])].filter(Boolean).join('\n')];
 const re=mReTell(W,w,old);if(re)P.splice(1,0,re.t);
 P.push(n%3===2&&mTopic(W,w,T)||s('news.'+w));const sp=MAIL.day[T.slice(5)];
 P.push((sp&&sp[w]?mEnd(sp[w],w):n%2?s('care.'+w):s(`sea.${mSea(T)}.${w}`))+'\n'+(hit?s('bye.'+w):s('glad.'+w)));
 const o={w,k:'d',q,n,t:s('to.'+w)||'〔＊|森のお友だち〕へ',p:P.map(t=>t.trim()).filter(Boolean),c:mSea(T),u:W.u};if(n%2===(w==='p'?1:0))o.s=s('ps.'+w);if(sp)o.x=1;if(re){if(re.re)o.re=re.re;if(re.ro)o.ro=re.ro}return o}
// 先週（月〜日）のまとめ。書くのは、その日の手紙と、ちがう人
// 思わぬことで手紙が書けなかった日の、短い手紙。記録のことは書かない
function mPlain(T,old){const D=old.filter(m=>m.id[0]==='d'),l=D[D.length-1],w=l&&mKuma(T)?mNext(T,D,l.w):l&&l.w==='p'?'b':'p';return{w,k:'d',q:'plain',n:0,t:'〔＊|森のお友だち〕へ',p:(w==='k'?['やっほー@！ きょうは、短いお手紙@。','いつも森に来てくれて、ありがとう@。木の上から、〔に〕手をふっている@！']:w==='p'?['元気@？ きょうは、短いお手紙@！','いつも森に来てくれて、ありがとう@。〔を、〕ずっとおうえんしている@！']:['こんにちは。きょうは、短いお手紙@。','いつも、ありがとう@。〔＊|自分〕のペースで、ゆっくりで、だいじょうぶ@。']).map(t=>mEnd(t,w)),c:mSea(T),u:{}}}
const mTry=(f,g)=>{try{const m=f();const X=/undefined|NaN|[{}]/;if(m&&(!m.p.length||X.test(m.p.join()+m.t)&&!X.test(Object.values(S.pj).map(p=>p.n).join())))throw new Error('手紙の文が、おかしい');return m}catch(e){console.warn('手紙',e);return g()}};
function mWeekly(M,old,st,start,w){const A=mAdd(M,-7),D=[0,1,2,3,4,5,6].map(i=>mAdd(A,i)),F=D.map(d=>mFacts(d,st)),sum=(L,k)=>L.reduce((a,f)=>a+f[k],0),r=sum(F,'r'),m=sum(F,'m'),les=F.flatMap(f=>f.les),fin=F.flatMap(f=>f.fin),days=F.filter(mDid).length,v=D.filter(d=>S.vis[d]).length;if(!days&&!v)return null;
 const W=mWriter(w,old),s=(k,x)=>W.say(k,x),o=[];if(start>=A)o.push(s('wk.firstweek.'+w));
 if(!days)o.push(s('wk.none.'+w,{v}));else{if(r||m)o.push(s('wk.sum.'+w,{d:days,x:mAmt(r,m)}));
  const best=F.map((f,i)=>[f.r*2+f.m,i]).sort((a,b)=>b[0]-a[0])[0];if(days>1&&best[0])o.push(s('wk.best.'+w,{b:mDay(D[best[1]]),x:mAmt(F[best[1]].r,F[best[1]].m)}));
  if(les.length)o.push(s('wk.les.'+w,{n:les.length}));if(fin.length)o.push(s('wk.fin.'+w,{w:fin.slice(0,3).join('」と「')}));
  const pt=F.flatMap(f=>f.pat);if(pt.length)o.push(s('wk.pat.'+w,{a:pt.slice(0,3).map(k=>PAT[k].name).join('」と「')}));const pr=sum(D.map(d=>mFacts(mAdd(d,-7),st)),'r');if(pr&&r>pr)o.push(s('wk.up.'+w,{u:r-pr}));if(o[0])o[0]=mHead(o[0])}
 return{w,k:'w',n:0,t:s('to.'+w)||'〔＊|森のお友だち〕へ',p:[s('wk.hi.'+w),o.filter(Boolean).join('\n'),s('wk.news.'+w),s('wk.bye.'+w)].filter(Boolean),c:mSea(M),u:W.u,z:[days,r,m,les.length]}}
// きょうの分がまだなら、書いてポストに入れる
function mailMake(T=ymd(),st=stats()){if(S.mail['d'+T])return 0;const start=Object.keys(S.vis).sort()[0]||T,old=mAll();let n=1;
 const d=mTry(()=>mDaily(T,old,st,start),()=>mPlain(T,old));S.mail['d'+T]=mPack(d);
 // 月曜に来られなかった週は、その週にはじめて来た日にとどく
 const M=mAdd(T,-(unymd(T).getDay()+6)%7),w='w'+M;if(!S.mail[w]&&start<M&&!Object.keys(S.vis).some(x=>x>=M&&x<T)){const k=mTry(()=>mWeekly(M,old,st,start,mKuma(T)?mNext(T,old.filter(m=>m.id[0]==='w'),d.w,1):d.w==='p'?'b':'p'),()=>null);if(k){S.mail[w]=mPack(k);n++}}
 save();return n}
// ドライブにつないでいるときは、ほかの端末の記録がとどくのを少し待つ（編んだのに「さびしかった」と書かないため）
let mWait=0;function mailCheck(){clearTimeout(mWait);if(S.mail['d'+ymd()])return mailMark();const t0=Date.now(),go=()=>{if(conf().linked&&cState!=='ok'&&Date.now()-t0<9000){mWait=setTimeout(go,300);return}mailMake();mailMark()};go()}

/* ---- 部屋のポスト ---- */
document.body.insertAdjacentHTML('beforeend','<button id="post" type="button"><img src="img/mail/post.webp?v=1" alt="" width="200" height="244"><b></b><span>てがみ</span></button><dialog id="mail"><div></div></dialog>');
const postB=$id('post'),mailD=$id('mail'),mBox=mailD.firstElementChild;
// まだ開けていない手紙の絵は、先に読んでおく。ふうとうは、ぜんぶの絵がそろってから出す（ふたのない封筒が、見えないように）
const mPics={},mLoad=m=>['env-in-'+m.w,'env-front-'+m.w,'env-flap-'+m.w,'env-flapin-'+m.w,mSeal(m),mStamp(m),'orn-'+m.w,'sea-'+m.c].map(n=>{if(!mPics[n]){mPics[n]=new Image();mPics[n].src=`img/mail/${n}.webp?v=1`}return mPics[n].decode().catch(()=>{})});
function mailMark(){whenWarm(()=>mailNew().slice(-2).forEach(mLoad));const n=mailNew().length,i=postB.querySelector('img'),s=`img/mail/post${n?'-on':''}.webp?v=1`;if(i.getAttribute('src')!==s)i.src=s;postB.classList.toggle('on',!!n);postB.querySelector('b').textContent=n||'';postB.setAttribute('aria-label',n?`手紙が${n}通とどいているよ`:'手紙ばこ')}
postB.onclick=()=>{const L=mailNew();L.length===1?mailEnv(L[0]):mailList();if(!mailD.open)mailD.showModal()};
mailD.addEventListener('close',()=>{mBox.innerHTML='';mailMark();checkBadges();setTimeout(nextPop,120)});
const mDate=(d,y)=>{const q=unymd(d);return(y?q.getFullYear()+'年':'')+(q.getMonth()+1)+'月'+q.getDate()+'日'},mImg=(n,c='')=>`<img class="${c}" src="img/mail/${n}.webp?v=1" alt="">`,mSeal=m=>'seal-'+m.w+(m.k==='w'?'g':''),mStamp=m=>`stamp-${m.w}${m.k==='w'||m.k==='h'||m.x?1:0}`;
const mView=(c,h)=>{mBox.className=c;mBox.innerHTML=h;mailD.scrollTop=0;mBox.querySelectorAll('[data-m]').forEach(b=>b.onclick=()=>{const k=b.dataset.m;if(k==='x')mailD.close();else if(k==='list')mailList();else{const m=mRead(k);if(m)S.mopen[k]?mailPaper(m):mailEnv(m)}})};
function mailList(){const L=mAll().reverse(),RS={};for(const r of mReAll())RS[r.id]=r;const N=L.filter(m=>!S.mopen[m.id]).length;let mo='';
 mView('m-list',`<h2>手紙ばこ</h2><p class="m-lead">${N?`あたらしい手紙が${N}通とどいているよ`:L.length?'とどいた手紙は、いつでも読みかえせるよ':'まだ、手紙はないよ'}</p>${callBar()}<ul>${L.map(m=>{const t=m.d.slice(0,7),h=t!==mo?`<li class="mo">${+t.slice(0,4)}年${+t.slice(5)}月</li>`:'';mo=t;const nw=!S.mopen[m.id];return h+`<li><button class="${m.w}${nw?' new':''}" data-m="${m.id}">${mImg(mStamp(m),'st')}<span><small>${mDate(m.d)}（${mDay(m.d)[0]}）</small><b>${NAME[MW[m.w]]}より</b><em>${m.k==='w'?'1週間のお手紙':m.k==='h'?'ようこそのお手紙':nw?'まだ、あけていないよ':esc([...m.p[0]].slice(0,24).join(''))+'…'}</em></span>${nw?mImg(mSeal(m),'se'):RS[m.id]?`<span class="my">${RS[m.id].s?mReImg(RS[m.id].s):''}<small>お返事したよ</small></span>`:''}</button></li>`}).join('')}</ul><div class="row m-b"><button data-m="x">とじる</button></div>`);callBind(mailList)}
let mBusy=0;
// 手紙の字は、ふうとうか手紙を開いた時に、書いた人の分だけ読む（最初の表示を軽くするため）。とどくまでは、いつもの丸い字で読める。読めなかったら、つぎに開いた時にもう一度
const mFonts={},mFont=m=>{const[q,f]={p:['Yusei+Magic','400 18px "Yusei Magic"'],b:['Yomogi','400 19px "Yomogi"'],k:['Kiwi+Maru','400 17px "Kiwi Maru"']}[m.w];if(mFonts[m.w])return;const l=mFonts[m.w]=document.createElement('link');l.rel='stylesheet';l.href=`https://fonts.googleapis.com/css2?family=${q}&display=swap`;
 l.onload=()=>document.fonts.load(f,mDate(m.d,1)+mDay(m.d)+NAME[MW[m.w]]+'より（）追伸'+m.t+m.p.join('')+(m.s||'')).then(mRule).catch(()=>{});l.onerror=()=>{l.remove();delete mFonts[m.w]};document.head.append(l)};
// けい線を、字のすぐ下に合わせる。字の高さは、フォントでちがうので、1行めの字の下を、はかって決める
function mRule(){const t=mBox.querySelector('.m-t'),f=t&&t.querySelector('p');if(!f)return;const i=document.createElement('i');i.style.cssText='display:inline-block;width:0;height:0';f.prepend(i);const y=i.offsetTop+i.offsetHeight;i.remove();t.style.setProperty('--base',y+'px')}
document.fonts.addEventListener('loadingdone',mRule);addEventListener('resize',mRule);
function mailEnv(m){mFont(m);mView('m-env '+m.w,`<p class="m-lead">${m.k==='w'?'1週間の、とくべつなお手紙':m.q==='ny'?'みんなからの、年賀状だよ':m.q==='va'?'みんなからの、バレンタインのお手紙だよ':'お手紙がとどいたよ'}</p><button class="env" aria-label="${NAME[MW[m.w]]}からの手紙を開ける">${mImg('env-in-'+m.w,'e-in')}<i class="e-let"></i>${mImg('env-front-'+m.w,'e-fr')}<i class="e-fl">${mImg('env-flap-'+m.w)}${mImg('env-flapin-'+m.w)}</i>${mImg(mSeal(m),'e-se')}</button><p class="m-from">${mDate(m.d)}　${NAME[MW[m.w]]}より</p><p class="m-tap">ふうとうをおして、あけてね</p><div class="row m-b"><button data-m="x">あとで読む</button></div>`);
 const env=mBox.querySelector('.env');env.classList.add('wait');Promise.race([Promise.all(mLoad(m)),new Promise(f=>setTimeout(f,6000))]).then(()=>env.classList.remove('wait'));
 env.onclick=e=>{if(mBusy||env.classList.contains('wait'))return;mBusy=1;S.mopen[m.id]=ymd();save();mailMark();const b=e.currentTarget;mBox.classList.add('go');setTimeout(()=>{mBusy=0;if(mailD.open&&b.isConnected)mailPaper(m,true)},still.matches?0:1900)}}
function mailPaper(m,fresh){mFont(m);const X='\\p{Extended_Pictographic}',nb=t=>esc(t).replace(new RegExp(END[MW[m.w]]+`(?:[ー…。！？♪]|${X})+`,'gu'),'<span>$&</span>').replace(new RegExp(X,'gu'),'<i>$&</i>'),nx=mailNew()[0],w=MW[m.w],q=unymd(m.d);
 mView('m-pap '+m.w+(fresh?' in':''),`<article class="${m.k==='w'?'wk':''}">${mImg('orn-'+m.w,'orn')}<div class="m-st">${mImg(mStamp(m))}<svg viewBox="0 0 120 60" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="2"><circle cx="30" cy="30" r="26"/><circle cx="30" cy="30" r="20" stroke-width="1"/><path d="M58 18q8-6 15 0t15 0 15 0 15 0M60 30q8-6 15 0t15 0 15 0 13 0M58 42q8-6 15 0t15 0 15 0 15 0"/></g><text x="30" y="27" text-anchor="middle">あみ図</text><text x="30" y="40" text-anchor="middle">${q.getMonth()+1}.${q.getDate()}</text></svg></div>
 <p class="m-d">${mDate(m.d,1)}（${mDay(m.d)[0]}）</p><h2>${esc(m.t)}</h2>${m.q==='ny'?'<img class="m-ny" src="img/ny/nenga.webp?v=1" alt="初日の出とふじ山と、毛糸のひつじ" width="720" height="352">':m.q==='va'?'<img class="m-va" src="img/va/tegami.webp?v=1" alt="ハートの箱に入ったチョコと、お手紙" width="720" height="352">':''}<div class="m-t">${m.p.map(t=>`<p>${nb(t).replaceAll('\n','<br>')}</p>`).join('')}${m.s?`<p class="m-ps"><b>追伸</b>${nb(m.s)}</p>`:''}</div><div class="m-sg">${mImg('sea-'+m.c,'sea')}<p>${NAME[w]}より</p>${chara(w,fresh)}</div></article>${callBox(m)}${mReBox(m)}<div class="row m-b"><button data-m="list">手紙ばこ</button>${nx?`<button class="go" data-m="${nx.id}">もう1通あける</button>`:'<button class="go" data-m="x">とじる</button>'}</div>`);mReBind(m);callBind(()=>mailPaper(mRead(m.id)));mRule()}

document.addEventListener('visibilitychange',()=>{if(!document.hidden)mailCheck()});setInterval(()=>{if(!document.hidden&&!S.mail['d'+ymd()])mailCheck()},60000);
// 見本モード（dev.html）では、前にとどいた手紙も作っておく。きょうの分だけ、まだ開けていない
if(typeof DM!=='undefined'){const st=stats();for(const d of Object.keys(S.vis).sort().filter(d=>d<ymd()).slice(-45)){mailMake(d,st);const L=mAll(),m=L[L.length-1],i=L.length;if(m&&i%3===0)S.mail[`r${m.id}|${i}mihon`]=new Date(unymd(d).getTime()+64e6).toISOString()+'|'+JSON.stringify({s:Object.keys(RE)[i/3%12],...(i%2?{x:'つづきが、たのしみ！'}:{})})}for(const m of mAll())S.mopen[m.id]=ymd();save()}
mailMark();mailCheck();
