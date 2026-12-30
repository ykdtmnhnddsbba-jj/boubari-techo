const KEY='amizu.v1';let S=blank();
let disk=null;                                 // この画面がさいごに見た、端末の記録（文字のまま）。ちがっていたら、ほかのタブかアプリが保存した
try{disk=localStorage.getItem(KEY);S=Object.assign(S,JSON.parse(disk||'{}'),{v:2})}catch(e){}
stayIn();let last=JSON.stringify(S);
// ほかのタブが保存した記録。なければ null
const others=()=>{try{const t=localStorage.getItem(KEY);if(!t||t===disk)return null;const R=JSON.parse(t);disk=t;return R&&typeof R==='object'&&!Array.isArray(R)?R:null}catch(e){return null}};
// 書く前に、ほかのタブの分と合わせる（上書きして消さないように。合わせ方は、ドライブの時と同じ mergeS）
const keep=s=>{const R=others();S=R?mergeS(s,R):s;last=JSON.stringify(S);try{localStorage.setItem(KEY,last);disk=last}catch(e){}osasoiSaved()};
const save=()=>{if(JSON.stringify(S)===last)return;stamp(S,JSON.parse(last));stayIn();keep(S);cloudSaved()};
// ほかのタブが保存したら、この画面にも取りこむ（読むだけで、書かない）。見えていない時は、つぎに見えた時に
function absorb(){if(document.hidden)return;const was=last,run=JSON.stringify(tm);tmRead();save();const R=others();if(R){S=mergeS(S,R);last=JSON.stringify(S)}if(last!==was||JSON.stringify(tm)!==run)refresh()}
addEventListener('storage',e=>{if(e.key===KEY||e.key===TK)absorb()});document.addEventListener('visibilitychange',absorb);addEventListener('pageshow',e=>{if(e.persisted)absorb()});
// ドライブの記録と合わせたあとの描き直し。レッスンの途中では、画面を動かさない
const refresh=()=>{quilt();if(!(cur&&page()==='lesson'))draw();checkBadges()};
const V=document.getElementById('view'),$=s=>V.querySelector(s),on=(s,f)=>V.querySelectorAll(s).forEach(b=>b.addEventListener('click',()=>f(b)));
const wb=t=>t.replace(/(.)編み$/,'$1<wbr>編み').replace('ドウォ','ド<wbr>ウォ').replace(/の(マフ|かべ|ヘア|ポーチ)/,'の<wbr>$1').replace(/な(ツリー|ひつじ)/,'な<wbr>$1').replace('時計のまるい','時計の<wbr>まるい<wbr>').replace('つきミトン','つき<wbr>ミトン').replace('のリスト','の<wbr>リスト<wbr>').replace('りざぶ','り<wbr>ざぶ').replace('子セーター','子<wbr>セーター').replace('スウェーデンド','スウェーデン<wbr>ド');
const PINK=[232,140,145];
// 記号の形は JIS。長い線の目が、上にかさなる
const SYM={k:'M10 2V18',p:'M2 10H18',o:'M10 3.5a6.5 6.5 0 1 0 .01 0Z',l:'M17 3 3 17M10 10l7 7',r:'M3 3 17 17M10 10l-7 7',c:'M10 2V18M10 8 3 17M10 8l7 9',R:'M4 3 76 13M4 7.5 76 17.5M4 13 31 9.2M4 17.5 31 13.7M49 6.8 76 3M49 11.3 76 7.5',v:'M3.5 3.5 10 16.5 16.5 3.5',t:'M4 17V9.5a6 6 0 0 1 12 0V17',W:'M17 5H8.5a5 5 0 0 0 0 10H16M12 11l4.5 4-4.5 4',L:'M76 3 4 13M76 7.5 4 17.5M76 13 49 9.2M76 17.5 49 13.7M31 6.8 4 3M31 11.3 4 7.5'};
// 13章の交差。右はし・左はしの目の数だけ線をひく。上を通る線は切れない。下の目が裏目なら、下の線の上のはしに、短い横線
for(const c of'abGHDE'){const[r,l,u,p]=CRX[c],w=20*(r+l),o=u?r:l,n=u?l:r,X=q=>+(u?q:w-q).toFixed(1),y=(m,i)=>m===1?[3,17]:m===3?[4+i*6,28-(2-i)*6]:[3+i*4.5,17.5-(m-1-i)*4.5],g=u&&r+l===2?.09:n===3?.11:.13,P=(a,b,t)=>+(a+(b-a)*t).toFixed(1);   // 3目の交差は、線が多いので、たてを広くとる
 SYM[c]=rep(o,i=>{const[a,b]=y(o,i);return`M${X(4)} ${a} ${X(w-4)} ${b}`}).join('')+rep(n,i=>{const[a,b]=y(n,n-1-i).map((v,j,q)=>q[1-j]);return[[0,.5-g],[.5+g,1]].map(([s,e])=>`M${X(P(4,w-4,s))} ${P(a,b,s)} ${X(P(4,w-4,e))} ${P(a,b,e)}`).join('')}).join('')+(p?`M${X(w-7.4)} 3H${X(w-.6)}`:'')}
// 17章。m は JIS のねじり目と同じ形、w は、この森の図だけの印（★）
SYM.m='M3.2 16.6C7.4 16.6 14.8 11.8 14.4 6.6 14 1.4 6 1.4 5.6 6.6 5.2 11.8 12.6 16.6 16.8 16.6';SYM.w='M10 2.6 12.2 7.6 17.6 8.1 13.5 11.7 14.7 17 10 14.2 5.3 17 6.5 11.7 2.4 8.1 7.8 7.6Z';
SYM.f='M10 5a5 5 0 1 0 .01 0ZM10 7.4a2.6 2.6 0 1 0 .01 0ZM10 10h.01';   // 19章の伏せ目（●）。太い線で、中までぬりつぶれる
const sym=c=>`<svg viewBox="0 0 ${20*wide(c)} ${wide(c)===6?32:20}" ${c in CRX?`class="x4 cx${wide(c)}"`:''} role="img" aria-label="${JP[c]}の記号"><path fill="none" stroke-linejoin="round" d="${SYM[c]}" stroke="#20332b" stroke-width="${c in CRX?2.3:3}" stroke-linecap="round"/></svg>`;
// すべり目・引き上げ目は、下のだんの目から上へのびる。図の中では2マス分の高さ
const TALL={v:'M3.5 5 10 35 16.5 5',t:'M4 35V13a6 6 0 0 1 12 0V35'},symT=c=>`<svg viewBox="0 0 20 40" class="tall" role="img" aria-label="${JP[c]}の記号"><path fill="none" stroke-linejoin="round" d="${TALL[c]}" stroke="#20332b" stroke-width="3" stroke-linecap="round"/></svg>`;
const arrow=left=>`<svg class="arrow" viewBox="0 0 300 28" preserveAspectRatio="none" role="img" aria-label="${left?'左から右へ':'右から左へ'}"><g ${left?'':'transform="matrix(-1 0 0 1 300 0)"'}><path d="M10 14H280M266 4L284 14L266 24" fill="none" stroke="#c93a56" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g></svg>`;
// 語尾は、前の1字と後ろの「！」までを離さない（「ぽ／ちゃ」と切れないように）
const tail=(t,w)=>yobuH(t.replace(/([^<>\s〕]?)@([！？。、…ー]*)/g,(_,a,b)=>`<span class="nb">${a}${END[w]}${b}</span>`));      // 〔 〕は、よび名（mail-name.js）
const say=(who,t,joy)=>t?`<div class="say ${who}">${chara(who,joy)}<div><small>${NAME[who]}</small><span>${tail(t,who)}</span></div></div>`:'';
// 編み図。c は右はしが0。cls(row,c) でマスの見た目、btn でタップできる
function grid(rows,{cls=()=>'',btn=false,nums=true,rowCls=()=>'',first=1,cols=false,blank='',rep:rp,nos,hue,hs}={}){const nc=rows[0].length,no=i=>nos?nos[i]:i+first,up=(i,c)=>i>0&&c in TALL,dn=(i,c)=>rows[i+1]&&rows[i+1][c]in TALL,ic=(x,i,c)=>dn(i,c)||x===blank?'':up(i,x)?symT(x):sym(x);
 return`<table class="ch${nc>18?' wide':''}">${rp?`<tr class="rp"><th></th>${nc-1-rp[1]?`<td colspan="${nc-1-rp[1]}"></td>`:''}<td class="on" colspan="${rp[1]-rp[0]+1}">${rp[2]}</td>${rp[0]?`<td colspan="${rp[0]}"></td>`:''}<th></th></tr>`:''}${rows.map((row,i)=>`<tr class="${rowCls(i)}">${nums?`<th>${isWS(no(i))?no(i):''}</th>`:''}${[...row].map((x,c)=>x==='~'?'':x===' '?'<td class="no"></td>':x==='z'?'<td class="wz"></td>':`<td ${x in CRX?`colspan="${wide(x)}"`:''} class="${hue?'h'+hue[i][c]+' ':''}${up(i,x)?'up ':dn(i,c)?'dn ':''}${x==='W'?'wt ':''}${cls(i,c)}${rp&&c===rp[0]?' rr':''}${rp&&c===rp[1]?' rl':''}" data-r="${i}" data-c="${c}">${btn?`<button aria-label="${no(i)}だんめ、右から${c+1}番目、${hue?HUE[hue[i][c]][0]+'のマス'+(hs?'、'+JP[x]+'の記号':''):dn(i,c)?JP[rows[i+1][c]]+'の記号の、下の半分':JP[x]+'の記号'}">${hue&&!hs?'':ic(x,i,c)}</button>`:hue&&!hs?'':ic(x,i,c)}</td>`).reverse().join('')}${nums?`<th>${isWS(no(i))?'':no(i)}</th>`:''}</tr>`).reverse().join('')}${cols?`<tr class="cn"><th></th>${rep(nc,i=>`<th>${nc-i}</th>`).join('')}<th></th></tr>`:''}</table>${blank?`<p class="leg"><i></i>＝${sym(blank)}<small>${JP[blank]}</small></p>`:''}${hue?hueLeg(hue):''}`}
const cellAt=(row,c)=>$(`td[data-r="${row}"][data-c="${c}"]`);
// 同じ編み地をもう一度出す時（答えをおした時、もどった時）は、前にかいた絵を使う
const FB=new Map();
function putFabric(el,rows,back,col=PINK,tint){const key=JSON.stringify([rows,[...col],col.hue,col.pal,!!back,tint]);let c=FB.get(key);if(!c||c.isConnected){c=fabric(rows,col,back,tint);if(FB.size>7)FB.delete(FB.keys().next().value);FB.set(key,c)}c.className='fab';c.setAttribute('role','img');c.setAttribute('aria-label',back?'裏から見た編み地':'表から見た編み地');
 const w=document.createElement('div');w.className='fabw';w.append(c);el.replaceChildren(w);return w}
// 編み地の上に、目の場所をしめす光をおく
function glow(w,rows,row,c,wide=1){const nc=rows[0].length,W=nc*44+40,H=rows.length*34+70;let g=w.querySelector('i');if(!g){g=document.createElement('i');w.append(g)}
 g.style.cssText=`left:${(20+(nc-c-wide)*44)/W*100}%;top:${(H-35-(row+1)*34-6)/H*100}%;width:${44*wide/W*100}%;height:${46/H*100}%`}

// ---- 地図（レッスンの一覧） ----
let chap=-1;                                    // 見ている章。-1 は「つぎのレッスンがある章」
const WHO={m:'meri',p:'pocha',b:'budou',k:'kuma'},tale=L=>`<div class="tale">${L.map(([w,t],i)=>say(WHO[w],t,i===L.length-1)).join('')}</div>`;
// レッスンのページで話す人と、その言葉。ku＝ぷー、bu＝ぶどうくん、po＝ぽちゃまる。asks＝問題を、メリでなく、なかまが聞く時。glad＝正解した時に、よろこぶ人
const pal=P=>P.ku?'kuma':P.bu?'budou':'pocha',palT=P=>P.ku||P.bu||P.po,asks=P=>P.ku||P.bu||'',glad=P=>asks(P)?pal(P):['pocha','kuma','budou'][(cur.quiz?+cur.quiz.slice(-2):cur.p)%3];
let cur=null;                                  // {l:レッスン, p:ページ, st:ページの中の状態}
function home(){const next=LESSONS.findIndex((_,i)=>!S.les[i]),end=LESSONS.length;let q=chap;if(q<0)q=next<0?CHAP.length-1:CHAP.findIndex(c=>next<c[3]);const[cn,cs,a,b0]=CHAP[q],z=Math.min(b0,end);
 const go=next<0?'':`<div class="row"><button class="go" data-l="${next}">${S.at[next]?'つづきを読む':next?'つぎの話へ':'1話めをはじめる'}</button></div>`;      // 地図まで下がらなくても、読みはじめられるように
 V.innerHTML=(next<0?say('pocha','森のお話、ぜんぶ読めた@！ すきなお話を、もう1回読むのも楽しい@！',1)+say('meri','いまあるお話は、ぜんぶ読めたの@。「編むモード」で、すきな物をゆっくり編む@！',1):next?say('meri','〔、〕おかえり@！ つぎは「'+LESSONS[next].name+'」に行く@。',1)+go+(next%2?say('kuma','うたいながら行く@♪'):say('budou','ぼくも行く@！')):say('meri','ようこそ、あみ図の森へ@！ わたしはメリ。編み図の読み方を、いっしょに見ていく@。',1)+go+say('pocha','ぼくは、ぽちゃまる。編み図は1つも読めないんだ@。いっしょにおぼえてほしい@！')+say('budou','ぼくも、はじめて@。ともだちのぽちゃまると、いっしょに来た@！')+say('kuma','ぼくは、空を見ながら歩いていたら、ここに着いた@。なかまに入れて@！'))+
 quizCard()+(Object.values(S.les).some(Boolean)?'<div class="row"><button id="bk">編み方さがし<small>どこで学んだか、ここでわかる</small></button></div>':'')+`<div class="chaps">${CHAP.map((c,i)=>`<button data-ch="${i}" aria-pressed="${i===q}"><small>${c[4]||CHAP.slice(0,i+1).filter(x=>!x[4]).length+'章'}</small>${c[0].replace(/編み$/,'<span class="nb">編み</span>')}</button>`).join('')}</div><p class="chap-s">${cs}　<b>${LESSONS.slice(a,z).filter((_,i)=>S.les[a+i]).length} / ${z-a} クリア</b></p><ol class="map${b0-a===1?' mini':''}">${LESSONS.slice(a,z).map((l,j)=>[l,a+j,j]).map(([l,i,j])=>`<li class="${S.les[i]?'ok':i===next?'next':''}" style="top:${10+j*80/Math.max(4,b0-a-1)}%"><button data-l="${i}"><i class="spot"><img src="img/ui/stop${i%5+1}.webp?v=1" alt="" width="300" height="300"><b>${S.les[i]?'<em>おわった</em>':i+1}</b></i><span>${l.name}<small>${l.sub}</small></span></button></li>`).join('')}</ol>`;
 on('[data-q1]',quizGo);on('#bk',()=>{location.hash='book'});on('[data-ch]',b=>{chap=+b.dataset.ch;draw()});on('[data-l]',b=>{const i=+b.dataset.l;cur={l:i,p:S.les[i]?0:Math.min(S.at[i]||0,LESSONS[i].pages.length-1),st:null,toc:!!S.les[i]};draw(true)})}

// ---- 終わったレッスンの、ページの一覧（好きなページにとぶ） ----
// 地図から、終わったレッスンを開いた時と、読んでいる時の「ページをえらぶ」から。cur.toc で出す。cur.seen は、さっきまで見ていたページ
const pgKind=P=>P.tale?'お話':P.ask?'問題':P.read||P.cread?'読む練習':P.make||P.draw||P.calc?'やってみる':'説明',
 pgName=P=>P.read?`${P.read[0]}だんめ${P.part?'の、'+P.part:''}を読もう`:P.cread?`${P.cread[0]}だんめの色を読もう`:P.h||P.ask;
function tocPage(L){const N=L.pages.length,row=(i,k,t,c)=>`<li><button data-pg="${i}" ${cur.seen===i?'aria-current="true"':''}><i>${i<N?i+1:'★'}</i><span><small>${k}${cur.seen===i?'<em>さっき見たページ</em>':''}</small><b>${t}</b></span>${c?sym(c):''}</button></li>`;
 V.innerHTML=`<div class="top"><button id="map">${bkBack()?'もどる':'地図へ'}</button></div><h2>${L.name}</h2><p class="note">終わったレッスンだから、どのページからでも読めるよ。</p><div class="row"><button class="go" data-pg="0">さいしょから読む</button></div><ol class="toc">${L.pages.map((P,i)=>row(i,pgKind(P),pgName(P),P.one||P.cell)).join('')}${L.end?row(N,'お話','クリアのあとのお話'):''}</ol>`;
 on('#map',()=>{if(bkBack())return bkHome();cur=null;draw(true)});on('[data-pg]',b=>{cur.p=+b.dataset.pg;cur.toc=false;cur.st=null;draw(true)})}
// 一覧を開いて、さっき見ていたページが見える所まで動かす
function tocOpen(){cur.seen=cur.p;cur.toc=true;cur.st=null;draw(true);const e=$('.toc [aria-current]');if(e&&e.getBoundingClientRect().bottom>innerHeight-110)e.scrollIntoView({block:'center'})}

// ---- レッスンの1ページ ----
function lesson(){if(cur.quiz)return quizPage();const L=LESSONS[cur.l],N=L.pages.length;
 if(cur.toc)return tocPage(L);
 if(cur.p>=N)return finish(L);
 const P=L.pages[cur.p];RND=!!P.rnd;if(!S.les[cur.l])S.at[cur.l]=cur.p;save();      // 終わった話を見返しても、記録は動かさない
 const st=cur.st=cur.st||{i:P.read||P.cread?-1:0,miss:0,msg:'',ok:false};
 const top=`<div class="top"><button id="map">${bkBack()?'もどる':'地図へ'}</button>${S.les[cur.l]?`<button id="toc"><b>${cur.p+1} / ${N}</b> <span class="nb">ページをえらぶ</span></button>`:`<div class="dots" role="img" aria-label="${N}ページのうち${cur.p+1}ページめ">${rep(N,i=>`<i class="${i<=cur.p?'on':''}"></i>`).join('')}</div>`}</div>`;
 const foot=(ok=true,t='つぎへ')=>`<div class="row">${cur.p?'<button id="back">もどる</button>':''}<button class="go" id="next" ${ok?'':'disabled'}>${t}</button></div>`;
 const bind=()=>{on('#map',()=>{if(bkBack())return bkHome();cur=null;draw(true)});on('#toc',tocOpen);on('#back',()=>{cur.p--;cur.st=null;draw(true)});on('#next',()=>{cur.p++;cur.st=null;draw(true)})};
 if(P.tale){V.innerHTML=top+`<h2>${P.h}</h2>`+tale(P.tale)+foot();return bind()}
 if(P.calc)return(P.calc===3?ownPage:P.calc===2?fesPage:calcPage)(P,st,top,foot,bind);
 if(P.make)return makePage(P,st,top,foot,bind);
 if(P.draw)return drawPage(P,st,top,foot,bind);
 if(P.cread)return colorPage(P,st,top,foot,bind);
 if(P.read)return readPage(P,st,top,foot,bind);
 if(P.ask)return askPage(P,st,top,foot,bind);
 const yf='q'in P?P.q:P.flip||cur.l===0&&cur.p===0,yo=()=>say(pal(P),palT(P)),talk=yf?yo()+say('meri',P.me):say('meri',P.me)+yo();
 let mid='';
 if(P.pair)mid=`<div class="pair"><figure><div id="f"></div><figcaption>編み地</figcaption></figure><figure>${grid(P.pair,{hue:P.hue,btn:!!P.touch,rowCls:i=>i===P.band?'now':''})}<figcaption>編み図</figcaption></figure></div><p class="note">${P.note}</p>`;
 else if(P.one)mid=`<div class="pair"><figure><div id="f"></div><figcaption>編み地</figcaption></figure><figure><div class="bigsym">${sym(P.one)}</div><figcaption>${RB[P.one]}の記号</figcaption></figure></div>${P.how?`<ol class="how">${P.how.map(x=>`<li>${x}</li>`).join('')}</ol>`:''}${P.note?`<p class="note">${P.note}</p>`:''}`;
 else if(P.html)mid=P.html+(P.note?`<p class="note">${P.note}</p>`:'');
 else if(P.box||P.pie)mid='<div id="f"></div>'+(P.note?`<p class="note">${P.note}</p>`:'');
 else if(P.grid1)mid=grid(P.grid1.rows,P.grid1)+(P.note?`<p class="note">${P.note}</p>`:'');
 else if(P.fab)mid='<div id="f"></div>'+(P.note?`<p class="note">${P.note}</p>`:'');
 else if(P.tbl)mid=`<table class="sw tb">${P.tbl.map((q,i)=>`<tr>${q.map(x=>i?`<td>${x}</td>`:`<th>${x}</th>`).join('')}</tr>`).join('')}</table>`;
 else if(P.tbl2)mid=`<div class="pair">${P.tbl2.map(c=>`<figure><div class="bigsym">${sym(c)}</div><figcaption>${RB[c]}</figcaption></figure>`).join('')}</div>`;
 else if(P.start)mid=grid(P.grid,{cls:(a,c)=>a===0&&c===0?'cur':''})+'<p class="note">光っているマスがスタート。</p>';
 else if(P.walk)mid=grid(rep(4,()=>'kkkkk'))+'<p class="out" id="wt">「歩いてみる」をおしてね</p><div class="row"><button class="go" id="wk">歩いてみる</button></div>';
 else if('band'in P)mid=grid(P.grid,{rowCls:i=>i===P.band?'now':''})+'<p class="note">光っている列が、作り目の1だんめ。</p>';
 else if(P.rule)mid=`<div class="rules">${P.rule.includes('k')?`<div><b>表のだん（1、3、5…）</b>${arrow(false)}右から左へ。<br>記号の<strong>とおり</strong>に編む。</div>`:''}${P.rule.includes('p')?`<div class="ws"><b>裏のだん（2、4、6…）</b>${arrow(true)}左から右へ。<br>記号と<strong>${r('逆','ぎゃく')}</strong>に編む。</div>`:''}</div>`;
 else if(P.flip)mid='<div id="f"></div><p class="out" id="t"></p><div class="row"><button class="go" id="fl">くるっと裏返す</button></div>';
 else if(P.swap)mid=`<table class="sw"><tr><th>編み図の記号</th><th>裏のだんで編む目</th></tr><tr><td>${sym('k')}表目</td><td>${RB.p}</td></tr><tr><td>${sym('p')}裏目</td><td>${RB.k}</td></tr></table>`;
 else if(P.steps){const[n,row]=P.steps,ws=isWS(n),seq=read(row,n),len=row.length,c=k=>ws?len-1-k:k;
  mid=arrow(ws)+grid([row],{first:n,cls:(_,x)=>{const o=ws?len-1-x:x;return o===st.i?'cur':o<st.i?'ok':''}})+`<p class="out">${st.i<len?`記号は${JP[row[c(st.i)]]}。${ws?'裏のだんは逆だから':'表のだんはそのまま'}、<em>${JP[seq[st.i]]}</em>を編む。`:`文章にすると：${words(seq)}`}</p>`+(st.i<len?'<div class="row"><button class="go" id="st">つぎの目</button></div>':'')}
 if(P.note&&(P.tbl||P.rule))mid+=`<p class="note">${P.note}</p>`;
 const wait=P.steps?st.i<P.steps[1].length:P.flip?!st.ok:false;
 V.innerHTML=top+`<h2>${P.h}</h2>`+talk+mid+foot(!wait);bind();
 if(P.pair){const w=putFabric($('#f'),P.pair,false,P.col);if('band'in P)glow(w,P.pair,P.band,0,P.pair[0].length);
  if(P.touch)on('.ch button',b=>{const d=b.parentNode.dataset;V.querySelectorAll('td.cur').forEach(x=>x.classList.remove('cur'));b.parentNode.classList.add('cur');glow(w,P.pair,+d.r,+d.c);V.querySelectorAll('.chara').forEach(hop)})}
 if(P.box)gaugeBox(putFabric($('#f'),P.rows),P.rows,P.box);
 if(P.pie)piePut($('#f'),P.pie);
 if(P.fab)putFabric($('#f'),P.fab,false,P.col?P.col:P.tint?[190,150,110]:PINK,P.tint);
 if(P.one){const w=putFabric($('#f'),P.rows||rep(4,()=>P.one.repeat(4)));if(P.at)glow(w,P.rows,...P.at)}
 if(P.flip){const show=()=>{const w=putFabric($('#f'),P.rows||MIX,st.back);$('#t').innerHTML=P.ft?P.ft[st.back?1:0]:st.back?'裏がわ：<b>左</b>の3列が、ぽこぽこの裏目に見える。':'表がわ：<b>右</b>の3列が、Vの形の表目に見える。';w.classList.add('turn')};show();on('#fl',()=>{st.back=!st.back;st.ok=true;$('#next').disabled=false;show()})}
 on('#st',()=>{st.i++;draw()});
 on('#wk',b=>{b.disabled=true;V.querySelectorAll('.ch td').forEach(x=>x.className='');let k=0;const me=cur.st;const go=()=>{if(!cur||cur.st!==me||!$('#wt'))return;
   if(k>=20){$('#wt').textContent='ゴール！ 下から上へ、ジグザグに進んだね。';b.disabled=false;b.textContent='もう一回歩く';V.querySelectorAll('.chara').forEach(hop);return}
   const row=Math.floor(k/5),ws=row%2===1,c=ws?4-k%5:k%5;V.querySelectorAll('td.cur').forEach(x=>x.className='ok');cellAt(row,c).className='cur';
   $('#wt').textContent=(k%5===0&&k?'くるっと返して、':'')+`${row+1}だんめは${ws?'左から右へ':'右から左へ'}`;const turn=k%5===4;k++;setTimeout(go,turn?900:380)};go()})}
// まちがえた時は、答えを言わないで、hint（考える手がかり）だけを出す。why は正解の後。きょうの1問は、hint がないので why のまま
function askPage(P,st,top,foot,bind){
 const g=P.html?P.html:P.box?'<div id="f"></div>':P.charts||!P.cell&&!P.grid?'':P.cell?`<div class="bigsym">${sym(P.cell)}</div>`:grid(P.grid,{first:P.first||1,nums:P.nums!==false,cols:P.cols,blank:P.blank,rep:P.rep,nos:P.nos,hue:P.hue,hs:P.hs,btn:!!P.tap&&!st.ok,cls:(a,c)=>P.mark&&P.mark[0]===a&&P.mark[1]===c?'cur':st.ok&&P.tap&&st.hit&&st.hit[0]===a&&st.hit[1]===c?'ok':''});
 V.innerHTML=top+`<h2>${P.ask}</h2>`+say(st.ok?glad(P):!st.msg&&asks(P)?pal(P):'meri',st.ok?(asks(P)?'そうだったんだ@！ ':'せいかい@！ ')+P.why:st.msg||asks(P)||'まちがえても、だいじょうぶ@。ゆっくり考えて@。',st.ok)+g+(P.charts?`<div class="charts">${P.charts.map((c,i)=>`<button data-o="${i}" aria-label="${i+1}つめの編み図" ${st.ok?'disabled':''} class="${st.ok&&i===P.ans?'hit':''}">${grid(c)}</button>`).join('')}</div>`:'')+(P.opts?`<div class="opts">${P.opts.map((o,i)=>`<button data-o="${i}" ${st.ok?'disabled':''} class="${st.ok&&i===P.ans?'hit':''}">${o}</button>`).join('')}</div>`:'')+foot(st.ok);bind();if(P.box)gaugeBox(putFabric($('#f'),P.rows),P.rows,P.box);
 const judge=(ok,hit)=>{if(ok){st.ok=true;st.hit=hit}else{st.miss++;st.msg='おしい@！ '+(P.hint||(cur.quiz?P.why:'図と問題を、もう一度ゆっくり見てみて@。'))+' もう一回やってみて@。'}draw()};
 on('[data-o]',b=>judge(+b.dataset.o===P.ans));on('.ch button',b=>{const d=b.parentNode.dataset;let c=+d.c;if(b.offsetWidth<20&&!P.tap(+d.r,c))c=[c-1,c+1].find(q=>P.tap(+d.r,q))??c;judge(P.tap(+d.r,c),[+d.r,c])})}      // マスが指より細い図は、となりをおしても当たりにする
// ボタンは名前の文字だけ（記号をつけると、見くらべるだけで答えられる）。まちがえても、答えは言わない。どこを見ればいいか（quiz.js の QSYM の3つめ）だけを言う
const sideHint=n=>RND?'輪に編む時は、いつも編み地の表を見ているの@。表を見る時は、どっちのはしから読む@？':`${n}は、奇数@？ 偶数@？ 表のだんか裏のだんかがわかると、はじまるはしもわかる@。`;
function readPage(P,st,top,foot,bind){const[n,row]=P.read,ws=isWS(n),seq=read(row,n),len=seq.length,ord=c=>ws?len-1-c:[...row].slice(0,c).filter(x=>x!=='~'&&x!=='z').length,fin=st.i>=len;
 V.innerHTML=top+`<h2>${n}だんめ${P.part?'の、'+P.part:''}を読もう</h2>`+say(fin?glad(P):!st.msg&&asks(P)?pal(P):'meri',st.msg||asks(P)||'どっちのはしから編む@？ 編みはじめのマスをタップして@。',fin)+
 grid([row],{first:n,btn:st.i<0,nums:false,cls:(_,c)=>ord(c)===st.i?'cur':ord(c)<st.i?'ok':''}).replace('class="ch"','class="ch big"')+
 `<p class="out">${fin?'文章にすると：'+words(seq):st.i>0?seq.slice(0,st.i).map(c=>JP[c]).join('・'):'編んだ目が、ここにならぶよ'}</p>`+
 (fin?'':`<div class="row keys">${['k','p',...(P.keys||'')].map(k=>`<button data-k="${k}" ${st.i<0?'disabled':''}><span>${RB[k]}</span></button>`).join('')}</div>`)+foot(fin);bind();
 on('.ch button',b=>{const o=ord(+b.parentNode.dataset.c);if(o===0){st.i=0;st.msg=`そのとおり@！ ${RND?'輪の図は、記号のとおり':n+'だんめは'+(ws?'裏':'表')+'のだんなの'}@。1目ずつ、どう編む@？`}else{st.miss++;st.msg=sideHint(n)}draw()});
 on('[data-k]',b=>{if(b.dataset.k===seq[st.i]){st.i++;st.msg=st.i<len?'うん、いいかんじ@。つぎの目は@？':st.miss?'さいごまで読めた@！':'まよわず読めた@！ すごい@！'}else{st.miss++;const x=seq[st.i];st.msg=P.keys&&!(ws&&'kp'.includes(x))?`光っているマスを、よく見てみて@。${QSYM[x][2]}`:`${RND?'輪の図は、いつも表を見て編むの':`いまは、${ws?'裏':'表'}のだんなの`}@。その時、光っているマスの記号は、どう読むんだった@？`}draw()})}
function finish(L){const re=!!S.les[cur.l];if(!re){S.les[cur.l]=ymd();S.at[cur.l]=0}chap=-1;save();quilt();checkBadges();const last=cur.l===LESSONS.length-1;
 V.innerHTML=`<h2>「${L.name}」クリア！</h2>`+(L.end?tale(L.end):`<div class="tale">`+say(cur.l%2?'budou':'pocha',cur.l%2?'ぼくも読めた@！ いっしょだと、たのしい@！':'やった@！ 道が1本のびた@！',1)+say('meri','〔、〕すごい@！ このちょうし@。つかれたら、また明日でもいい@。',1)+say('kuma',KLES[cur.l%KLES.length],1)+'</div>')+`${re?'<div class="row"><button id="toc">ページをえらぶ</button></div>':''}${L.pat&&!last?`<div class="row"><button id="try">${PAT[L.pat].name}を編んでみる</button></div>`:''}<div class="row"><button id="map">${bkBack()?'もどる':'地図へ'}</button><button class="go" id="nx">${last?'編む<wbr>モードへ':'つぎの話へ'}</button></div>`;
 on('#toc',tocOpen);on('#map',()=>{if(bkBack())return bkHome();cur=null;draw(true)});on('#try',()=>{S.pat=L.pat;save();cur=null;location.hash='knit'});on('#nx',()=>{if(last){if(L.pat)S.pat=L.pat;save();cur=null;location.hash='knit'}else{cur={l:cur.l+1,p:0,st:null};draw(true)}})}

// ---- 編むモード ----
// les のある模様は、そのレッスンをクリアしたらふえる
const pats=()=>Object.entries(PAT).filter(([k,v])=>(!v.on||v.on()||S.done[k])&&v.les==null||S.les[v.les]||S.done[k]);
let hint=false,tapT=0;
// 「編めた」を二重に押しても、2つ進まないように。前に進んでから0.6秒の間は、うけつけない
const twice=()=>{const t=Date.now();if(t-tapT<600&&t>=tapT)return true;tapT=t;return false};
// secs のある模様（17章のミトン）は、図をいくつかに分けて、いま編む所だけを出す。ほかの図は、たたんでおく。a・b＝はじめとおわりのだん
// s.rnd＝輪に編む所か（19章のセーターのように、輪と、行ったり来たりが、まざる物）。図の番号の場所がかわる
const secGrid=(p,n)=>{const g=s=>{const was=RND;if('rnd'in s)RND=s.rnd;const h=`<p class="big g-h">${s.t}</p><p class="note">${s.s}</p>`+grid(s.rows,{first:s.a,rep:s.rep,hue:s.hue,hs:s.hs,rowCls:i=>i+s.a===n?'now':i+s.a<n?'done':'dim'});RND=was;return h},c=n>1&&p.secs.find(s=>n>=s.a&&n<=s.b);
 return c?g(c)+`<details class="hw"><summary><span>ほかの所の図も見る</span></summary>${p.secs.filter(s=>s!==c).map(g).join('')}</details>`:p.secs.map(g).join('')};
// loop=[はじめのだん, おわりのだん] の模様は、その間のだんを何回でもくり返す。S.row には「おわった回数×1000＋図のだん」を入れる
function knit(){if(!pats().some(([k])=>k===S.pat))S.pat='mery';const p=PAT[S.pat],at=S.row[S.pat]||1,LP=p.loop,k=LP?Math.floor(at/1000):0,n=LP?at%1000||1:at;RND=p.rndAt?p.rndAt(n):!!p.rnd;const ws=isWS(n),end=n>p.rows.length,
  more=LP?(n>LP[1]?Math.max(0,k-1):k)*(LP[1]-LP[0]+1):0,N=p.rows.length+more,lpEnd=LP&&n===LP[1],full=lpEnd&&k+1>=p.loops(),pend=end&&gPend(S.pat),win=end&&!pend,
  // 1だんめは、図より上に「作り目ができた」を出す（できあがりの絵で、ボタンが下へ行かないように）
  row=`<div class="row"><button id="prev" ${n===1?'disabled':''}>1だん<wbr>もどる</button>${pend&&p.two?'':end?`<button class="go" id="fin">${win?'もう一度編む':'編めた！'}</button>`:lpEnd?'':`<button class="go" id="nx" style="flex:2">${n===1?'作り目ができた':'このだん、編めた'}</button>`}</div>`;
 V.innerHTML=`<h2>編むモード</h2><div class="pick">${pats().map(([k,v])=>`<button data-p="${k}" aria-pressed="${k===S.pat}"><i></i><span>${wb(v.name)}</span></button>`).join('')}</div>`+
 (n===1||win?'':gMini(S.pat,gCount(p,at)))+(end?`<p class="big">${N}だん編めた！</p>${win?gWin(S.pat,p.two)+row:''}<p>${win?'<b>しあげのしかた：</b>':''}${p.fin||r('伏せ止め','ふせどめ')+'（目がほどけないように、とじるやり方）をして、糸を切ろう。'}</p>`:n===1?`<p class="big">1だんめ：作り目</p><p>毛糸の${r('帯','おび')}（まいてある紙）に「${p.needle||'棒針15号'}」が入っている毛糸をえらんで、${p.sts?p.sts():p.rows[0].length+'目'}作ろう。${p.rnd?'ふちがねじれていないか、たしかめてね。つぎの2だんめで、輪になるよ。':'つぎの2だんめは、裏のだんからはじまるよ。'}</p>${p.cast?`<p>${p.cast}</p>`:''}`:`<p class="big">${n}だんめ${RND?'（輪に編む）':`：${ws?'裏':'表'}のだん`}</p>${more?`<p class="note">図の${n}だんめ。はじめから数えると、${n+more}だんめだよ。</p>`:''}<p>${p.hue&&!p.hs?(ws?'左から右へ、ぜんぶ<b>裏目</b>':'右から左へ、ぜんぶ<b>表目</b>')+'で編む。色は、見えたとおり。':ws?`左から右へ。記号と<b>逆</b>に編む。${p.hs?'色は、マスの色。':''}`:`${RND?'いつも表を見て、':''}右から左へ。記号の<b>とおり</b>に編む。${p.hs?'色は、マスの色。':''}`}</p>`)+(n===1?gStart(S.pat)+row+'<p class="big g-h">編み図</p>':'')+
 (p.hue&&!end?hueNote(p,n):'')+(pend&&p.two?`<p class="big">いま編めたのは、どっち？</p><div class="row"><button id="again">1${p.rnd?'つ':'枚'}め。つぎは、2${p.rnd?'つ':'枚'}めを編む</button></div><div class="row"><button class="go" id="fin">2${p.rnd?'つめ。2つ':'枚め。2枚'}そろった！</button></div>`:'')+(p.mem&&!end&&n>1?`<p class="note">${p.mem(n,k)}</p>`:'')+(p.tips&&p.tips[n]?`<p class="out">${p.tips[n]}</p>`:'')+(end||n===1?'':arrow(ws)+(p.big?bigRow(p,n)+'<p class="big">図のぜんぶ</p>':''))+(p.secs?secGrid(p,n):grid(p.rows,{cls:p.cls,hue:p.hue,rep:p.rep,rowCls:i=>i+1===n?'now':i+1<n?'done':'dim'}))+
 (end||n===1?'':hint?`<p class="out">${p.hint?p.hint(n):words(read(p.rows[n-1],n))}</p>`:'<div class="row"><button id="hint">文章のヒントを見る</button></div>')+
 (end||n===1?'':[...new Set(p.rows[n-1])].filter(c=>HOW[c]).map(c=>`<details class="hw"><summary>${sym(c)}<span>${RB[c]}の編み方</span></summary><ol>${HOW[c].map(x=>`<li>${x}</li>`).join('')}</ol>${bkSym(c)}</details>`).join(''))+
 `${n===1||win?'':row}${lpEnd?`<div class="row"><button class="${full?'':'go'}" id="lp">編めた。${LP[0]}だんめにもどって、もう1回</button></div><div class="row"><button class="${full?'go':''}" id="nx">${LP[1]===p.rows.length?'編めた。しあげに進む':'編めた。さいごのふちに進む'}</button></div>`:''}<div class="btns t2">${timeBtns('_k',ymd())}</div>`;bindTime(ymd());bkBind('knit');gBind(S.pat,at);if(p.big)bigBind(n);
 // はじめから編む時は、10目ずつの目じるしも、はじめに戻す（前に編んだ時の場所を残さない）
 const go=v=>{const e=(LP?v%1000:v)>p.rows.length;if(!e||!end)gMark(S.pat,e);S.row[S.pat]=v;hint=false;if(p.big&&v===1)ginSet(1,0);save();draw();document.querySelectorAll('header .chara').forEach(hop);
  // 長い図でも、つぎに見る所（題と案内、または、いまの段）を画面に出す
  const w=V.querySelector('tr.now'),q=w&&w.getBoundingClientRect();if(!w||v===1||p.big||PAT[S.pat].tips?.[LP?v%1000:v])V.querySelector('.big').scrollIntoView();else if(q.top<60||q.bottom>innerHeight-140)w.scrollIntoView({block:'center'})};
 V.querySelectorAll('[data-p] i').forEach(e=>{const v=PAT[e.parentNode.dataset.p];e.append(thumb(v.face||v.rows,v.col))});
 on('[data-p]',b=>{S.pat=b.dataset.p;hint=false;save();draw();if(PAT[S.pat].big&&S.row[S.pat]>1)bigSee()});on('#hint',()=>{hint=true;draw()});on('#prev',()=>{addRows('_k',-1);go(k&&(n===LP[0]||n===LP[1]+1)?(k-1)*1000+LP[1]:at-1)});on('#nx,[data-nx]',()=>{if(twice())return;addRows('_k',1);go(lpEnd?(k+1)*1000+n+1:at+1);checkBadges()});on('#lp',()=>{if(twice())return;addRows('_k',1);go((k+1)*1000+LP[0]);checkBadges()});
 on('#again',()=>go(1));on('#fin',()=>{if(!pend)return go(1);gMark(S.pat,false);if(!S.done[S.pat])S.done[S.pat]=ymd();save();quilt();gParty=S.pat;go(at);gParty='';checkBadges()})}
function quilt(){document.getElementById('quilt').replaceChildren(...pats().map(([k,v])=>{const l=document.createElement('li');l.innerHTML='<b>'+wb(v.name)+'</b>';l.prepend(S.done[k]?thumb(v.face||v.rows,v.col):document.createElement('span'));return l}))}
const page=()=>{const h=location.hash.slice(1);return['lesson','knit','log','memo','works','shop','badge','hall','book'].includes(h)?h:'room'};
function draw(top){RND=false;const p=page(),B=document.body;if(cur&&cur.from===p)cur=null;if(p!=='shop'){pv=tryOn=null;dSel='';document.querySelector('.st-r').innerHTML=''}B.dataset.p=p;B.classList.toggle('in-les',p==='lesson'&&!!cur);
 for(const a of document.querySelectorAll('nav a')){const t=a.hash.slice(1);(t===p||a.closest('#menu')&&(t==='lesson'&&['knit','book'].includes(p)||t==='log'&&['memo','works','badge'].includes(p)||t==='room'&&p==='hall'))?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current')}
 if(p==='room'||p==='hall')V.innerHTML='';if(p!=='room')room.innerHTML='';if(p!=='hall')document.getElementById('hall').innerHTML='';
 ({room:roomPage,lesson:cur?lesson:home,knit,log:logPage,memo:memoPage,works:worksPage,shop:shopPage,badge:badgePage,hall:hallPage,book:bookPage})[p]();
 if(top===true){if(p==='lesson'&&cur)document.querySelector('#signs').scrollIntoView({block:'start'});else scrollTo(0,0)}}
// 森にただよう光のつぶ
document.querySelector('.motes').innerHTML=rep(14,i=>`<i style="left:${(i*37+9)%100}%;top:${20+i*23%62}%;--d:${7+i%5*1.7}s;--w:${-i*1.3}s;--s:${3+i%4*1.5}px"></i>`).join('');
document.getElementById('duo').innerHTML=['meri','pocha','budou','kuma'].map(w=>chara(w)).join('');
document.querySelectorAll('#stall .who').forEach(e=>{e.innerHTML=chara('meri')});
// レッスンの途中で、下の「レッスン」をおすと地図へ（読んだページは S.at に残っている）
document.querySelector('#menu a[href="#lesson"]').addEventListener('click',()=>{if(page()==='lesson'&&cur){cur=null;draw(true)}});
addEventListener('hashchange',()=>{logD=ymd();calM=logD.slice(0,7);if(sheet.open)sheet.close();edit=edit&&page()==='room';draw(true)});quilt();draw();cloudStart();stayStart();bonus();
