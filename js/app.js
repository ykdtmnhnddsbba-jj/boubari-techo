let S={les:{},at:{},pat:'mery',row:{},done:{}};
try{S=Object.assign(S,JSON.parse(localStorage.getItem('amizu.v1')||'{}'))}catch(e){}
const save=()=>{try{localStorage.setItem('amizu.v1',JSON.stringify(S))}catch(e){}};
const V=document.getElementById('view'),$=s=>V.querySelector(s),on=(s,f)=>V.querySelectorAll(s).forEach(b=>b.addEventListener('click',()=>f(b)));
const PINK=[232,140,145];
const sym=c=>`<svg viewBox="0 0 20 20" role="img" aria-label="${JP[c]}の記号"><path d="${c==='k'?'M10 2V18':'M2 10H18'}" stroke="#20332b" stroke-width="3" stroke-linecap="round"/></svg>`;
const arrow=left=>`<svg class="arrow" viewBox="0 0 300 28" preserveAspectRatio="none" role="img" aria-label="${left?'左から右へ':'右から左へ'}"><g ${left?'':'transform="matrix(-1 0 0 1 300 0)"'}><path d="M10 14H280M266 4L284 14L266 24" fill="none" stroke="#c93a56" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g></svg>`;
const say=(who,t,joy)=>t?`<div class="say ${who}">${chara(who,joy)}<div><small>${NAME[who]}</small><span>${t.replaceAll('@',END[who])}</span></div></div>`:'';
// 編み図。c は右はしが0。cls(row,c) でマスの見た目、btn でタップできる
function grid(rows,{cls=()=>'',btn=false,nums=true,rowCls=()=>'',first=1}={}){
 return`<table class="ch">${rows.map((row,i)=>`<tr class="${rowCls(i)}">${nums?`<th>${isWS(i+first)?i+first:''}</th>`:''}${[...row].map((x,c)=>`<td class="${cls(i,c)}" data-r="${i}" data-c="${c}">${btn?`<button aria-label="${i+first}だんめ、右から${c+1}番目、${JP[x]}の記号">${sym(x)}</button>`:sym(x)}</td>`).reverse().join('')}${nums?`<th>${isWS(i+first)?'':i+first}</th>`:''}</tr>`).reverse().join('')}</table>`}
const cellAt=(row,c)=>$(`td[data-r="${row}"][data-c="${c}"]`);
function putFabric(el,rows,back,col=PINK){const c=fabric(rows,col,back);c.className='fab';c.setAttribute('role','img');c.setAttribute('aria-label',back?'裏から見た編み地':'表から見た編み地');
 const w=document.createElement('div');w.className='fabw';w.append(c);el.replaceChildren(w);return w}
// 編み地の上に、目の場所をしめす光をおく
function glow(w,rows,row,c,wide=1){const nc=rows[0].length,W=nc*44+40,H=rows.length*34+70;let g=w.querySelector('i');if(!g){g=document.createElement('i');w.append(g)}
 g.style.cssText=`left:${(20+(nc-c-wide)*44)/W*100}%;top:${(H-35-(row+1)*34-6)/H*100}%;width:${44*wide/W*100}%;height:${46/H*100}%`}

// ---- 地図（レッスンの一覧） ----
let cur=null;                                  // {l:レッスン, p:ページ, st:ページの中の状態}
function home(){const next=LESSONS.findIndex((_,i)=>!S.les[i]);
 V.innerHTML=(next<0?say('pocha','ぜんぶ読めるようになった@！ ぼく、もう編み図がこわくない@！',1)+say('meri','つぎは「編むモード」で、ほんとうに編んでみる@！',1):next?say('meri','おかえり@！ つぎは「'+LESSONS[next].name+'」に行く@。',1):say('meri','ようこそ、あみ図の森へ@！ わたしはメリ。編み図の読み方を、いっしょに見ていく@。',1)+say('pocha','ぼくは、ぽちゃまる。編み図は1つも読めないんだ@。いっしょにおぼえてほしい@！'))+
 `<ol class="map">${LESSONS.map((l,i)=>`<li class="${S.les[i]?'ok':i===next?'next':''}"><button data-l="${i}"><b>${S.les[i]?'<svg viewBox="0 0 20 20" aria-label="おわった"><path d="M4 11l4 4 8-10" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>':i+1}</b><span>${l.name}<small>${l.sub}</small></span></button></li>`).join('')}</ol>`;
 on('[data-l]',b=>{const i=+b.dataset.l;cur={l:i,p:S.les[i]?0:Math.min(S.at[i]||0,LESSONS[i].pages.length-1),st:null};draw(true)})}

// ---- レッスンの1ページ ----
function lesson(){const L=LESSONS[cur.l],N=L.pages.length;
 if(cur.p>=N)return finish(L);
 const P=L.pages[cur.p];S.at[cur.l]=cur.p;save();
 const st=cur.st=cur.st||{i:P.read?-1:0,miss:0,msg:'',ok:false};
 const top=`<div class="top"><button id="map">地図へ</button><div class="dots" role="img" aria-label="${N}ページのうち${cur.p+1}ページめ">${rep(N,i=>`<i class="${i<=cur.p?'on':''}"></i>`).join('')}</div></div>`;
 const foot=(ok=true,t='つぎへ')=>`<div class="row">${cur.p?'<button id="back">もどる</button>':''}<button class="go" id="next" ${ok?'':'disabled'}>${t}</button></div>`;
 const bind=()=>{on('#map',()=>{cur=null;draw(true)});on('#back',()=>{cur.p--;cur.st=null;draw(true)});on('#next',()=>{cur.p++;cur.st=null;draw(true)})};
 if(P.read)return readPage(P,st,top,foot,bind);
 if(P.ask)return askPage(P,st,top,foot,bind);
 const talk=say(P.po&&!P.touch&&cur.p===0&&cur.l===0||P.flip?'pocha':'meri',P.flip||cur.l===0&&cur.p===0?P.po:P.me)+say(P.flip||cur.l===0&&cur.p===0?'meri':'pocha',P.flip||cur.l===0&&cur.p===0?P.me:P.po);
 let mid='';
 if(P.pair)mid=`<div class="pair"><figure><div id="f"></div><figcaption>編み地</figcaption></figure><figure>${grid(P.pair,{btn:!!P.touch,rowCls:i=>i===P.band?'now':''})}<figcaption>編み図</figcaption></figure></div><p class="note">${P.note}</p>`;
 else if(P.one)mid=`<div class="pair"><figure><div id="f"></div><figcaption>編み地</figcaption></figure><figure><div class="bigsym">${sym(P.one)}</div><figcaption>${RB[P.one]}の記号</figcaption></figure></div>`;
 else if(P.start)mid=grid(P.grid,{cls:(a,c)=>a===0&&c===0?'cur':''})+'<p class="note">光っているマスがスタート。</p>';
 else if(P.walk)mid=grid(rep(4,()=>'kkkkk'))+'<p class="out" id="wt">「歩いてみる」をおしてね</p><div class="row"><button class="go" id="wk">歩いてみる</button></div>';
 else if('band'in P)mid=grid(P.grid,{rowCls:i=>i===P.band?'now':''})+'<p class="note">光っている列が、作り目の1だんめ。</p>';
 else if(P.rule)mid=`<div class="rules">${P.rule.includes('k')?`<div><b>表のだん（1、3、5…）</b>${arrow(false)}右から左へ。<br>記号の<strong>とおり</strong>に編む。</div>`:''}${P.rule.includes('p')?`<div class="ws"><b>裏のだん（2、4、6…）</b>${arrow(true)}左から右へ。<br>記号と<strong>${r('逆','ぎゃく')}</strong>に編む。</div>`:''}</div>`;
 else if(P.flip)mid='<div id="f"></div><p class="out" id="t"></p><div class="row"><button class="go" id="fl">くるっと裏返す</button></div>';
 else if(P.swap)mid=`<table class="sw"><tr><th>編み図の記号</th><th>裏のだんで編む目</th></tr><tr><td>${sym('k')}表目</td><td>${RB.p}</td></tr><tr><td>${sym('p')}裏目</td><td>${RB.k}</td></tr></table>`;
 else if(P.steps){const[n,row]=P.steps,ws=isWS(n),seq=read(row,n),len=row.length,c=k=>ws?len-1-k:k;
  mid=arrow(ws)+grid([row],{first:n,cls:(_,x)=>{const o=ws?len-1-x:x;return o===st.i?'cur':o<st.i?'ok':''}})+`<p class="out">${st.i<len?`記号は${JP[row[c(st.i)]]}。${ws?'裏のだんは逆だから':'表のだんはそのまま'}、<em>${JP[seq[st.i]]}</em>を編む。`:`文章にすると：${words(seq)}`}</p>`+(st.i<len?'<div class="row"><button class="go" id="st">つぎの目</button></div>':'')}
 const wait=P.steps?st.i<P.steps[1].length:P.flip?!st.ok:false;
 V.innerHTML=top+`<h2>${P.h}</h2>`+talk+mid+foot(!wait);bind();
 if(P.pair){const w=putFabric($('#f'),P.pair);if('band'in P)glow(w,P.pair,P.band,0,P.pair[0].length);
  if(P.touch)on('.ch button',b=>{const d=b.parentNode.dataset;V.querySelectorAll('td.cur').forEach(x=>x.classList.remove('cur'));b.parentNode.classList.add('cur');glow(w,P.pair,+d.r,+d.c);V.querySelectorAll('.chara').forEach(hop)})}
 if(P.one)putFabric($('#f'),rep(4,()=>P.one.repeat(4)));
 if(P.flip){const show=()=>{const w=putFabric($('#f'),MIX,st.back);$('#t').innerHTML=st.back?'裏がわ：<b>左</b>の3列が、ぽこぽこの裏目に見える。':'表がわ：<b>右</b>の3列が、Vの形の表目に見える。';w.classList.add('turn')};show();on('#fl',()=>{st.back=!st.back;st.ok=true;$('#next').disabled=false;show()})}
 on('#st',()=>{st.i++;draw()});
 on('#wk',b=>{b.disabled=true;V.querySelectorAll('.ch td').forEach(x=>x.className='');let k=0;const me=cur.st;const go=()=>{if(!cur||cur.st!==me)return;
   if(k>=20){$('#wt').textContent='ゴール！ 下から上へ、ジグザグに進んだね。';b.disabled=false;b.textContent='もう一回歩く';V.querySelectorAll('.chara').forEach(hop);return}
   const row=Math.floor(k/5),ws=row%2===1,c=ws?4-k%5:k%5;V.querySelectorAll('td.cur').forEach(x=>x.className='ok');cellAt(row,c).className='cur';
   $('#wt').textContent=(k%5===0&&k?'くるっと返して、':'')+`${row+1}だんめは${ws?'左から右へ':'右から左へ'}`;const turn=k%5===4;k++;setTimeout(go,turn?900:380)};go()})}
function askPage(P,st,top,foot,bind){
 const g=P.cell?`<div class="bigsym">${sym(P.cell)}</div>`:grid(P.grid,{btn:!!P.tap&&!st.ok,cls:(a,c)=>P.mark&&P.mark[0]===a&&P.mark[1]===c?'cur':st.ok&&P.tap&&st.hit&&st.hit[0]===a&&st.hit[1]===c?'ok':''});
 V.innerHTML=top+`<h2>${P.ask}</h2>`+say(st.ok?'pocha':'meri',st.ok?'せいかい@！ '+P.why:st.msg||'まちがえても、だいじょうぶ@。ゆっくり考えて@。',st.ok)+g+(P.opts?`<div class="opts">${P.opts.map((o,i)=>`<button data-o="${i}" ${st.ok?'disabled':''} class="${st.ok&&i===P.ans?'hit':''}">${o}</button>`).join('')}</div>`:'')+foot(st.ok);bind();
 const judge=(ok,hit)=>{if(ok){st.ok=true;st.hit=hit}else{st.miss++;st.msg='おしい@！ '+P.why+' もう一回やってみて@。'}draw()};
 on('[data-o]',b=>judge(+b.dataset.o===P.ans));on('.ch button',b=>{const d=b.parentNode.dataset;judge(P.tap(+d.r,+d.c),[+d.r,+d.c])})}
function readPage(P,st,top,foot,bind){const[n,row]=P.read,ws=isWS(n),seq=read(row,n),len=row.length,ord=c=>ws?len-1-c:c,fin=st.i>=len;
 V.innerHTML=top+`<h2>${n}だんめを読もう</h2>`+say(fin?'pocha':'meri',st.msg||'どっちのはしから編む@？ 編みはじめのマスをタップして@。',fin)+
 grid([row],{first:n,btn:st.i<0,nums:false,cls:(_,c)=>ord(c)===st.i?'cur':ord(c)<st.i?'ok':''}).replace('class="ch"','class="ch big"')+
 `<p class="out">${fin?'文章にすると：'+words(seq):st.i>0?seq.slice(0,st.i).map(c=>JP[c]).join('・'):'編んだ目が、ここにならぶよ'}</p>`+
 (fin?'':`<div class="row"><button data-k="k" ${st.i<0?'disabled':''}>${RB.k}</button><button data-k="p" ${st.i<0?'disabled':''}>${RB.p}</button></div>`)+foot(fin);bind();
 on('.ch button',b=>{const o=ord(+b.parentNode.dataset.c);if(o===0){st.i=0;st.msg=`そのとおり@！ ${n}だんめは${ws?'裏':'表'}のだんなの@。1目ずつ、どう編む@？`}else{st.miss++;st.msg=`${n}は${ws?'偶数だから裏のだん。左はし':'奇数だから表のだん。右はし'}からはじめる@。`}draw()});
 on('[data-k]',b=>{if(b.dataset.k===seq[st.i]){st.i++;st.msg=st.i<len?'うん、いいかんじ@。つぎの目は@？':st.miss?'さいごまで読めた@！':'まよわず読めた@！ すごい@！'}else{st.miss++;const c=JP[flip(seq[st.i])];st.msg=ws?`記号は${c}だけど、裏のだんは逆に編む@。だから${JP[seq[st.i]]}なの@。`:`表のだんは、記号のとおりに編む@。記号は${JP[seq[st.i]]}なの@。`}draw()})}
function finish(L){S.les[cur.l]=true;S.at[cur.l]=0;save();const last=cur.l===LESSONS.length-1;
 V.innerHTML=`<h2>「${L.name}」クリア！</h2>`+say('pocha','やった@！ 道が1本のびた@！',1)+say('meri',last?'もう、裏のだんもこわくない@。つぎは、ほんとうに編んでみる@！':'すごい@！ このちょうし@。つかれたら、また明日でもいい@。',1)+`<div class="row"><button id="map">地図へ</button><button class="go" id="nx">${last?'編むモードへ':'つぎへ進む'}</button></div>`;
 on('#map',()=>{cur=null;draw(true)});on('#nx',()=>{if(last){cur=null;location.hash='knit'}else{cur={l:cur.l+1,p:0,st:null};draw(true)}})}

// ---- 編むモード ----
let hint=false;
function knit(){const p=PAT[S.pat],n=S.row[S.pat]||1,N=p.rows.length,ws=isWS(n),end=n>N;
 V.innerHTML=`<h2>編むモード</h2><div class="pick">${Object.entries(PAT).map(([k,v])=>`<button data-p="${k}" aria-pressed="${k===S.pat}">${v.name}</button>`).join('')}</div>`+
 (end?`<p class="big">10だん編めた！</p><p>${r('伏せ止め','ふせどめ')}（目がほどけないように、とじるやり方）をして、糸を切ろう。</p>`:n===1?`<p class="big">1だんめ：作り目</p><p>毛糸の${r('帯','おび')}（まいてある紙）に「棒針15号」が入っている毛糸をえらんで、10目作ろう。つぎの2だんめは、裏のだんからはじまるよ。</p>`:`<p class="big">${n}だんめ：${ws?'裏':'表'}のだん</p><p>${ws?'左から右へ。記号と<b>逆</b>に編む。':'右から左へ。記号の<b>とおり</b>に編む。'}</p>`)+
 (end||n===1?'':arrow(ws))+grid(p.rows,{rowCls:i=>i+1===n?'now':i+1<n?'done':'dim'})+
 (end||n===1?'':hint?`<p class="out">${words(read(p.rows[n-1],n))}</p>`:'<div class="row"><button id="hint">文章のヒントを見る</button></div>')+
 `<div class="row"><button id="prev" ${n===1?'disabled':''}>1だんもどる</button>${end?`<button class="go" id="fin">${S.done[S.pat]?'もう一度編む':'編めた！'}</button>`:`<button class="go" id="nx" style="flex:2">${n===1?'作り目ができた':'このだん、編めた'}</button>`}</div>`;
 const go=v=>{S.row[S.pat]=v;hint=false;save();draw();document.querySelectorAll('header .chara').forEach(hop)};
 on('[data-p]',b=>{S.pat=b.dataset.p;hint=false;save();draw()});on('#hint',()=>{hint=true;draw()});on('#prev',()=>go(n-1));on('#nx',()=>go(n+1));
 on('#fin',()=>{if(S.done[S.pat])return go(1);S.done[S.pat]=true;save();quilt();go(n)})}
function quilt(){document.getElementById('quilt').replaceChildren(...Object.entries(PAT).map(([k,v])=>{const l=document.createElement('li');l.append(S.done[k]?fabric(v.rows,v.col):document.createElement('span'),v.name);return l}))}
function draw(top){const k=location.hash==='#knit';for(const[i,a]of[['n-lesson',!k],['n-knit',k]]){const e=document.getElementById(i);a?e.setAttribute('aria-current','page'):e.removeAttribute('aria-current')}
 k?knit():cur?lesson():home();if(top===true)document.querySelector('nav').scrollIntoView({block:'start'})}
const tree=(x,y,s,c)=>`<path d="M${x} ${y-150*s}c${34*s} ${40*s} ${52*s} ${84*s} ${50*s} ${118*s}h${-100*s}c${-2*s}-${34*s} ${16*s}-${78*s} ${50*s}-${118*s}Z" fill="${c}"/><rect x="${x-6*s}" y="${y-34*s}" width="${12*s}" height="${36*s}" fill="#6b4a33"/>`;
document.getElementById('scene').innerHTML='<circle cx="650" cy="60" r="34" fill="#ffd166"/>'+[40,130,250,370,480,590,720,790].map((x,i)=>tree(x,205,.8+i%3*.12,'#9ccbae')).join('')+'<path d="M0 190Q200 160 420 192T800 180V260H0Z" fill="#6aa886"/>'+[[60,1],[180,.8],[610,.95],[745,1.15]].map(([x,s])=>tree(x,232,s,'#2f6b50')).join('')+'<path d="M0 222Q300 196 520 222T800 214V260H0Z" fill="#1d4b3b"/>';
document.getElementById('duo').innerHTML=chara('meri')+chara('pocha');
addEventListener('hashchange',()=>draw(true));quilt();draw();
