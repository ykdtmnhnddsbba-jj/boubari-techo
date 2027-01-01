/* お正月のイベント（12月31日〜1月3日）。絵は img/ny/（tools/forest-art/ny.py）、見た目は xmas.css の部品（.xs-…）と ny.css。xmas.js のすぐ後に読みこむ
   ・31日の昼＝したく、17時から0時まで＝年こし（鐘をならす）、1日の0時から3日まで＝お年玉・つつみ3つ・年賀状と、1日1回のおみくじ。時刻は、端末の時計
   ・3日までに森に来ていた子は、お年玉とつつみを受け取るまで、あとの日でも、いつでも受け取れる（nyNow の late）。おみくじは3日まで
   ・y は、いつも新しい年の方（2026年12月31日も 2027）
   ・記録は、いまある入れ物だけを使う。S.own＝あけたつつみ、S.flag['ny.eve.年']＝鐘をならした日、['ny.tama.年']＝お年玉、['ny.kuji.日にち']＝おみくじ、S.mail['x年-01-01']＝年賀状（w は 'b'）
   ・お年玉とおみくじの毛糸は、S.flag から毎回計算する（nyYarn。yarnNow から）。2台で受け取っても、1回分
   ・その年さいしょのおみくじは、とくべつな回（magic）。「最凶」が出て、みんなの魔法で「最強」→「最高」にかわる。最高になった日を S.flag['ny.magic.年'] に置く（とちゅうでとじたら、つぎに、はじめから）。もうその日のおみくじを引いていても、1回は出る。毛糸は、その日のおみくじと合わせて1回分
   ・部屋の小物（S.slot）や、かべ紙（S.deco）は、読むだけで、かえない */
const NY_Y=2027,NY_TAMA=100,NY_KUJI=10,nyId=()=>Object.keys(S.mail).find(k=>/^x\d{4}-01-01$/.test(k));      // 年賀状は、つつみをぜんぶあけた時に1通だけ
// つつみ。c:'xmas' は、イベントでもらう物の印（もらうまで、お店に出ない）
const NG3=[
 {box:'m',who:'meri',id:'osechi',n:'毛糸のおせち',k:'s',t:'わたしからは、毛糸のおせちなの@。くろまめも、毛糸なの@。'},
 {box:'p',who:'pocha',id:'fujihat',n:'ふじ山のニットぼうし',k:'H',t:'ぼくからは、ふじ山のぼうし@！ てっぺんのポンポンは、初日の出@！'},
 {box:'b',who:'budou',id:'usukine',n:'おもちつきのうすときね',k:'f',t:'ぼくは、うすときねをえらんだ@！ おもちが、ぼくみたいに、ふわふわ@！'}];
for(const{id,n,k}of NG3){const i={id,n,k,c:'xmas'};ITEMS.push(i);ITEM[id]=i}
PLACE.fujihat=[0,.02,.36,0];PLACE_W.budou.fujihat=[0,-.179,.43,0];
Object.assign(SIZE,{osechi:[2.12,1.74],usukine:[3.34,3.42],'tp-p-xsheep-1':[2.56,2.44]});
const nyYarn=()=>Object.keys(S.flag).reduce((a,k)=>a+(/^ny\.tama\.\d{4}$/.test(k)?NY_TAMA:/^ny\.kuji\.\d{4}-01-0[123]$/.test(k)?NY_KUJI:0),0);

/* ---- 小さな編み図。表目と裏目だけ。＃＝裏目の記号。左から見たとおりに、上から書く。まわりの2目・4だんは、ガーター編み ---- */
{const T=['...........','.....###...','.##.#####..','.#########.','...#######.','...#######.','...#######.','....#...#..','....#...#..','...........'].reverse().map(t=>[...t].reverse().join(''));
 PAT.xsheep={name:'小さなひつじ',col:[134,174,214],on:()=>ymd()>=NY_Y-1+'-12-31',rows:rep(18,i=>{const g=i%2?'p':'k',t=T[i-4];return t?g+g+t.replace(/./g,c=>c==='#'?'p':'k')+g+g:g.repeat(15)}),
 cls:(i,c)=>i>3&&i<14&&T[i-4][c-2]==='#'?'pl':'',goal:{t:'小さなひつじのかざり',s:'上のまん中に、毛糸の輪をつけたところ。そのままなら、コースター。',d:'hang'},
 cast:'15目・18だんの、小さな四角。10cmが11目・16だんの毛糸なら、およそ14cm × 11cmになるよ。計算で作った図で、まだ試し編みはしていないよ。大きさは、毛糸でかわるよ。',
 tips:{2:'図の右と左のはし2目は、どのだんも表目で編むことになるよ。まるまりにくくする、ふちだよ。',5:'まん中の11目は、ここから、すべすべのメリヤス編み。',6:'ここから、ひつじの足。裏のだんだから、逆に編むよ。図の － が、表目。',8:'ここから体。ぽこぽこの目が、もこもこの毛になるよ。',11:'左にのびるのは、ひつじの顔。',12:'顔と体のあいだに、1目だけ、すべすべの目が入るよ。',13:'せなかの、いちばん上。',14:'ひつじは、もうできているよ。1だん、休けい。',15:'上のふち。下のふちと、同じだよ。'},
 fin:'つぎは表のだん。<b>表目で編みながら、ゆるめに伏せ止め</b>をして、糸を切ろう。糸のはしは、ふちの裏にかくしてね。そのままなら、コースター。上のまん中に毛糸を通して輪にすれば、かざりになるよ。'};
 BCAT[0][1].push('p_xsheep');
 const t={id:'tp-p-xsheep',n:'小さなひつじの編み地',k:'s',s:'p_xsheep',u:'枚',g:[1],d:'編むモードで「小さなひつじ」を編む',sr:'patt',c:'tp'};TROPHY.push(t);ITEM[t.id]=t}

/* ---- いまが、イベントのどこか ---- */
const nyTama=y=>!!S.flag['ny.tama.'+y],nyAll=y=>nyTama(y)&&NG3.every(g=>S.own[g.id]),nyDrawn=(d=ymd())=>!!S.flag['ny.kuji.'+d],nyMagic=y=>S.flag['ny.magic.'+y]||'';
function nyNow(d=new Date()){const y=d.getFullYear(),q=(d.getMonth()+1)*100+d.getDate();
 if(q===1231)return y+1<NY_Y?null:{y:y+1,ph:d.getHours()<17?'day':'eve'};
 if(y<NY_Y)return null;
 if(q<104)return{y,ph:q===101?'new':'san'};
 const first=Object.keys(S.vis).sort()[0];
 return!nyAll(y)&&first&&first<=y+'-01-03'?{y,ph:'late'}:null}
const nyKey=n=>n?n.y+n.ph+(n.ph==='late'?'':ymd()):'',nyFes=n=>n.ph==='new'||n.ph==='san',nyRang=n=>!!S.flag['ny.eve.'+n.y],nyNew=n=>n.ph==='eve'?!nyRang(n):n.ph==='day'?false:!nyAll(n.y)||nyFes(n)&&(!nyDrawn()||!nyMagic(n.y));

/* ---- 毎日のおみくじ（さいしょの1回の「最凶→最強→最高」は、下の magic）。どれも、いい結果だけ。がっかりする物や、こわい物は入れない。日にちで決まるので、2台で引いても同じ。3日つづけて、ちがう物が出る ---- */
const KUJI=[
 ['もこもこ大吉','すきな物が、もこもこふえていく年。気になる毛糸に、さわってみよう。','クリーム色','#fff1d0','メリヤス編み'],
 ['ふわふわ大吉','やさしい気もちが、まわりに広がるよ。だれかと、いっしょにわらえそう。','うすむらさき','#c9b8ea','ガーター編み'],
 ['にっこり大吉','まちがえても、にっこり。ほどいた分だけ、手がおぼえているよ。','さくら色','#f8c3d0','1目ゴム編み'],
 ['ぽかぽか大吉','あたたかい物に、えんがあるよ。のみ物をよういして、ゆっくり編もう。','みかん色','#f5a552','2目ゴム編み'],
 ['きらきら大吉','「できた！」が、いっぱい見つかる年。小さな「できた」も、数えてみよう。','たまご色','#ffe08a','かのこ編み'],
 ['のびのび大吉','自分のペースが、いちばんの近道。1だんでも、ちゃんとのびているよ。','若葉色','#a9d18a','メリヤス編み'],
 ['ひらめき大吉','いいことを思いつく年。色のくみ合わせを、ためしてみよう。','空色','#a8d3ea','ガーター編み'],
 ['なかよし大吉','編み物の話を、だれかにしてみよう。楽しいことが、2倍になるよ。','赤','#e2606c','1目ゴム編み']];
const nyKuji=(d=ymd())=>KUJI[(+d.slice(0,4)*3+ +d.slice(8))%KUJI.length];

/* ---- 年賀状。文は、書いた時に決めて、あとで記録がふえても変えない ---- */
function nyMail(y){if(nyId())return;const st=stats(),L=[st.les?`レッスンを${st.les}話読んで`:'',st.rows?`${st.rows}だん編んで`:''].filter(Boolean);
 S.mail[`x${y}-01-01`]=mPack({w:'b',k:'d',q:'ny',n:0,x:1,c:'w',u:{},t:'〔＊|森のお友だち〕へ',p:[
  'あけまして、おめでとう@！ これは、メリと、ぽちゃまると、'+PU.n+'と、ぼくからの年賀状@。'+(xmId()?'クリスマスは、ぽちゃまるが書いたから、こんどは、ぼくの番@！':'ぼくが、代表で書いている@！'),
  (L.length?`〔が〕森に来てから、${L.join('、')}くれた@。ぼくは、となりで見ていて、ずっとわくわくしていた@。`:'〔が〕森に来てくれて、ぼくは、とてもうれしかった@。')+'\nいっしょにおぼえると、むずかしい図も、こわくない@。',
  (y===2027?'ことしは、ひつじ年@。ひつじさんの毛は、毛糸になる@。だから、編み物の年だと思う@！\n':'')+'メリは、「〔の〕1目1目を、ことしも、おうえんしているめり」って言っている@。\nぽちゃまるは、「おもちを食べて、もこもこになって、待ってるぽちゃ！」って言っている@。\n'+PU.n+'は、「はじめてのお正月、わくわくする'+PU.e+'！」って、うたっている@。',
  'お正月は、ゆっくり休むのも、だいじ@。編みたくなったら、いつでも森に来て@。\nことしも、よろしくおねがいします@！'].map(t=>mEnd(t,'b')),s:mEnd('年賀状のひつじさんは、メリが「似ているめり」って、ほめてくれた@。','b')});save()}

/* ---- 部屋の入り口。4日間は、メリも遊びに来て、上にかざりがならぶ ---- */
document.body.insertAdjacentHTML('beforeend','<button id="ny" type="button" hidden><img alt="" width="149" height="150"><span></span></button><dialog id="nyd" aria-label="お正月の部屋"><div></div></dialog>');
const nyB=$id('ny'),nyD=$id('nyd'),nyImg=n=>`img/ny/${n}.webp?v=1`;let nySeen='',nyT=0,nyPh='';
nyB.onclick=()=>nyOpen();
// 4日間の、部屋でのひとこと（play.js の talk から）。ほかの日は null
const NY_TALK={eve:{meri:['年こしは、ぽちゃまるの部屋でするめり。','ことし編んだ物を、見なおしていためり。どれも、いい目めり。','「小さなひつじ」の編み図、編むモードに入れておいためり。'],pocha:['大そうじ、おわったぽちゃ！ 毛糸が、たなの下から3つも出てきたぽちゃ！','ことしも、あと少しぽちゃ。いっぱいあそんだぽちゃ！','ねむくなったら、先にねてもいいぽちゃ。'],budou:['夜ふかしのれんしゅうを、昼からしているぶど。','ことしは、〔に〕会えた年ぶど。いい年ぶど！','鐘の音、おなかにひびくぶど〜']},
 new:{meri:['ことしの1目めは、なに色にするめり？','「小さなひつじ」、すきな色で編んでほしいめり。','おもちは、よくかんで食べるめり。'],pocha:['おもち、のびるぽちゃ〜！ 編み地みたいに、のびるぽちゃ！','おみくじは、3日まで、毎日ひけるぽちゃ！','お正月の部屋、きらきらしてうれしいぽちゃ！'],budou:['初ゆめは、毛糸の雲にのるゆめだったぶど。','かがみもちの上のみかん、まんまるぶど。','ことしも、いっしょに編むぶど！']}};
const nyTalk=w=>{const n=nyNow();return!n||n.ph==='late'?null:NY_TALK[nyFes(n)?'new':'eve'][w]};
function nyRoom(){const n=nyNow(),q=room.querySelector('.rm');nyPh=nyKey(n);nyB.hidden=!n;if(!n)return;
 const i=nyB.querySelector('img');if(!i.src)i.src=nyImg('icon');nyB.querySelector('span').textContent=n.ph==='day'||n.ph==='eve'?'年こし':'お正月';const nw=nyNew(n);nyB.classList.toggle('on',nw);if(edit)return;
 if(n.ph!=='late'){room.querySelectorAll('.pn:not(.lock)').forEach((p,k)=>p.insertAdjacentHTML('beforeend',`<img class="xm-l" ${k?'loading="lazy"':''} src="${nyImg('garland')}" alt="">`));
  if(!q.querySelector('.po.meri')){q.querySelector('.rm-in').insertAdjacentHTML('beforeend',`<div class="po meri"><p hidden></p>${chara('meri')}</div>`);xmWalk(true);q.querySelector('.po.meri canvas').addEventListener('click',()=>talk('meri'))}}
 // 1日に1回だけ、自動で開く。ほかのお知らせ、ドライブの記録、クリスマスの窓が終わるのを待ってから
 if(nw&&nySeen!==nyPh){clearTimeout(nyT);const t0=Date.now(),go=()=>{if(page()!=='room'||edit)return;const x=xmNow();if(document.querySelector('dialog[open]')||popQ.length||document.hidden||x&&xmNew(x)&&xmSeen!==x.y+x.ph||conf().linked&&cState!=='ok'&&Date.now()-t0<9000){nyT=setTimeout(go,500);return}const m=nyNow();if(m&&nyNew(m)&&nySeen!==nyKey(m))nyOpen()};nyT=setTimeout(go,1900)}}
// 開いたまま、17時や0時をまたいだ時。0時には、その日のログインボーナスも出す。4日からあと（late）は、ぜんぶ受け取るとイベントが終わるので、窓は自分でとじるまで、そのまま
setInterval(()=>{if(document.hidden||page()!=='room'||edit||nyKey(nyNow())===nyPh)return;if(nyD.open)return nyBusy||/late$/.test(nySeen)?0:nyD.close();if(document.querySelector('dialog[open]'))return;roomPage();if(!S.vis[ymd()]){logD=ymd();calM=logD.slice(0,7);bonus();roomPage()}},10000);

/* ---- お正月の部屋（大きな窓） ---- */
let nyBusy=false;
function nyOpen(){const n=nyNow();if(!n||nyD.open)return;clearTimeout(nyT);nySeen=nyKey(n);nyBusy=false;const ph=n.ph,D=ymd(),h=new Date().getHours(),old=ph==='day'||ph==='eve',fes=nyFes(n);
 const sky=ph==='late'?skyNow():{t:old?ph==='day'?'day':'night':h<5||h>=18?'night':h<8?'morning':'day',v:'snow',w:''};
 nyD.firstElementChild.innerHTML=`<div class="xs"><div class="rm-in" data-t="${sky.t}"><div class="pn"><div class="bg" style="${roomBg()}"></div>${windowAt(30,27,sky)}</div></div><img class="ny-g" src="${nyImg('garland')}" alt=""><div class="xs-dk"></div>${old?`<div class="ny-c kn"><img src="${nyImg('kane-dai')}" alt="鐘つき堂" width="474" height="620"><img class="bl" src="${nyImg('kane')}" alt="鐘" width="474" height="620"><b aria-hidden="true">ゴーン…</b></div>`:`<div class="ny-c"><img src="${nyImg('kazari')}" alt="毛糸のかがみもちと、かどまつと、金のびょうぶ" width="635" height="640"></div>`}<div class="xs-g" hidden></div>
  <div class="xs-c">${['meri','pocha','budou','kuma'].map(w=>chara(w)).join('')}</div><button class="xs-x" data-x aria-label="へやにもどる">とじる</button></div><div class="xs-t" tabindex="-1" autofocus><div aria-live="polite"><small></small><p></p></div><div class="row"></div></div>`;
 const E=nyD.firstElementChild,X=E.querySelector('.xs'),q=s=>E.querySelector(s),cheer=()=>E.querySelectorAll('.xs-c .chara').forEach(hop),quick=still.matches;X.classList.add('xs-'+sky.t);if(sky.t==='night')X.classList.add('lit');
 const say1=(w,t)=>{const b=q('.xs-t>div');b.className=w;b.querySelector('small').textContent=NAME[w]||'みんな';b.querySelector('p').innerHTML=tail(t,w);if(w==='all')return cheer();const c=q(`.xs-c [data-who=${w}]`);if(c)hop(c)};
 const btns=B=>{const r=q('.xs-t .row');r.innerHTML=B.map(([t,,c],i)=>`<button data-b="${i}" class="${c||''}">${t}</button>`).join('');r.querySelectorAll('button').forEach(b=>b.onclick=()=>B[+b.dataset.b][1]())};
 // 1つずつのセリフ。[だれ, 文, ボタン, おした時にすること（終わったら go を呼ぶ）]
 const run=(L,then)=>{let at=0;const step=()=>{if(at>=L.length)return then();const[w,t,b,f]=L[at];say1(w,t);btns([[b||'つぎへ',()=>{if(nyBusy)return;const go=()=>{nyBusy=false;if(!nyD.open||!X.isConnected)return;at++;step()};if(f){nyBusy=true;f(go)}else go()},'go']])};step()};
 // まん中に出る札。おすと消える
 const card=(html,b,then,c='')=>{X.insertAdjacentHTML('beforeend',`<div class="xs-i ${c}">${html}</div>`);btns([[b,()=>{q('.xs-i').remove();then()},'go']])};
 const wait=(f,t)=>setTimeout(()=>{if(nyD.open&&X.isConnected)f();else nyBusy=false},quick?200:t);
 const close=()=>nyD.close(),knitGo=()=>{S.pat='xsheep';save();close();cur=null;location.hash='knit'},K=['「小さなひつじ」を見る',knitGo,'go'],B0=['へやにもどる',close];
 E.querySelector('[data-x]').onclick=close;
 // 鐘
 const ring=go=>{q('.xs-t .row').innerHTML='';if(!S.flag['ny.eve.'+n.y]){S.flag['ny.eve.'+n.y]=D;save()}nyB.classList.remove('on');const c=q('.kn');c.classList.remove('go');void c.offsetWidth;c.classList.add('go');cheer();wait(go,2300)};
 const again=()=>{if(nyBusy)return;nyBusy=true;ring(()=>{nyBusy=false;say1('pocha','ゴーン…@！ なんかい聞いても、いい音@！');eveEnd()})},eveEnd=()=>btns([['もう1回ならす',again],[...B0,'go']]);
 // おみくじ
 const kujiCard=then=>{const[t,m,c,x,k]=nyKuji(D);card(`<small>${+D.slice(5,7)}月${+D.slice(8)}日のおみくじ</small><b>${t}</b><p>${m}</p><dl><dt>ラッキーな色</dt><dd><i style="background:${x}"></i>${c}</dd><dt>ラッキーな編み方</dt><dd>${k}</dd></dl>`,'わかった！',then,'kj')};
 const draw1=go=>{q('.xs-t .row').innerHTML='';S.flag['ny.kuji.'+D]=D;save();nyB.classList.toggle('on',nyNew(n));X.insertAdjacentHTML('beforeend',`<img class="ny-k" src="${nyImg('kuji')}" alt="おみくじの箱" width="192" height="330">`);wait(()=>{q('.ny-k').remove();cheer();say1('meri',`きょうは「${nyKuji(D)[0]}」なの@！ 毛糸も、${NY_KUJI}こ、どうぞなの@。`);kujiCard(go)},1500)};
 // その年さいしょのおみくじ。最凶 → みんなの魔法 → 最強 → もう1回 → 最高 → みんなで、おいわい。go は、ぜんぶ終わった時に呼ぶ
 const magic=go=>{const WHO=['meri','pocha','budou','kuma'],COL={meri:'#ffd76a',pocha:'#9be07a',budou:'#cdb0ff',kuma:'#ffe95c',me:'#ff9fc0'},first=!nyDrawn(D),at=e=>{const a=e.getBoundingClientRect(),b=X.getBoundingClientRect();return[a.left-b.left+a.width/2,a.top-b.top,a.height]},rnd=Math.random;
  q('.xs-t .row').innerHTML='';if(first){S.flag['ny.kuji.'+D]=D;save()}
  q('.xs-c').insertAdjacentHTML('beforebegin','<div class="mg-bk"></div>');X.insertAdjacentHTML('beforeend',`<img class="ny-k" src="${nyImg('kuji')}" alt="おみくじの箱" width="192" height="330">`);
  // キャラの頭の上の、ふきだし
  const bub=(w,t)=>{const c=q(`.xs-c [data-who=${w}]`),[x,y]=at(c);X.querySelector(`.mg-b[data-w=${w}]`)?.remove();X.insertAdjacentHTML('beforeend',`<span class="mg-b" data-w="${w}" aria-hidden="true" style="left:${x}px;top:${y-(WHO.indexOf(w)%2?0:27)}px">${t}</span>`);hop(c)};
  // 魔法のつぶ。w から、おみくじの紙へとぶ。'me' は、画面の下（読んでいる子の方）から
  const beam=w=>{if(quick)return;const[sx,sy,sh]=at(q('.mg-s')),[x,y]=w==='me'?[X.clientWidth/2,X.clientHeight]:(([a,b,h])=>[a,b+h*.4])(at(q(`.xs-c [data-who=${w}]`)));X.insertAdjacentHTML('beforeend',`<div class="mg-f">${rep(10,i=>`<i style="left:${x}px;top:${y}px;--c:${COL[w]};--x:${sx-x+(rnd()-.5)*50}px;--y:${sy+sh/2-y+(rnd()-.5)*70}px;--b:${(rnd()-.5)*120}px;--d:${i*50}ms"></i>`).join('')}</div>`);const f=X.lastElementChild;setTimeout(()=>f.remove(),1700)};
  const slip=(k,t,y,s)=>{X.classList.remove('mg1','mg2','mg3');X.classList.add('mg'+k);let e=q('.mg-s');if(!e){X.insertAdjacentHTML('beforeend','<div class="mg-s" role="img"><div></div></div>');e=q('.mg-s')}e.setAttribute('aria-label',`おみくじ「${t}」`);e.firstElementChild.innerHTML=`<small>${s}</small>${[...t].map(c=>`<b>${c}</b>`).join('')}<em>${y}</em>`};
  // 紙が光って、つぎの字にかわる
  const turn=(k,t,y,s,then)=>{X.insertAdjacentHTML('beforeend','<div class="mg-l"></div>');q('.mg-s').classList.add('go');wait(()=>{slip(k,t,y,s);cheer()},620);wait(()=>{q('.mg-l').remove();q('.mg-s').classList.remove('go');X.querySelectorAll('.mg-b').forEach(b=>b.remove());then()},1500)};
  const cast1=nx=>{q('.xs-t .row').innerHTML='';beam('me');[['meri','もこもこ、くるりん@！'],['pocha','ぽちゃぽちゃ、ぽーん@！'],['budou','ふわふわ、ふわりん@！'],['kuma','そらそら、きらりん@！']].forEach(([w,t],i)=>wait(()=>{say1(w,t);bub(w,t.replace(/、.*/,'！'));beam(w)},200+i*900));wait(()=>turn(2,'最強','さいきょう','みんなの魔法で',nx),4100)};
  const cast2=nx=>{q('.xs-t .row').innerHTML='';say1('all','最高に、なあれーー！！');WHO.forEach(w=>bub(w,'なあれ！'));for(let i=0;i<3;i++)wait(()=>{cheer();[...WHO,'me'].forEach(beam)},i*600);wait(()=>turn(3,'最高','さいこう','もっと魔法で',()=>{S.flag['ny.magic.'+n.y]=nyMagic(n.y)||D;save();nyB.classList.toggle('on',nyNew(n));nx()}),2300)};
  // 紙ふぶきと、かわるがわるの、わーわー。とじるか、さいごの札を見おわるまで
  let tm=0;const YAY=['わー！','やったー！','最高！','ばんざーい！','わーい！','いえーい！'],shout=()=>{if(!nyD.open||!X.isConnected||!X.classList.contains('mg3'))return clearInterval(tm);const w=WHO[Math.floor(rnd()*4)];bub(w,YAY[Math.floor(rnd()*YAY.length)])};
  const party=()=>{const C=['#e2606c','#ffd34d','#6fc3e8','#8fd07a','#c9a4f5','#ff9fc0'];X.insertAdjacentHTML('beforeend',`<div class="mg-p" aria-hidden="true">${rep(44,i=>`<i style="left:${(i*37+rnd()*20)%100}%;background:${C[i%6]};--d:${-rnd()*4}s;--t:${2.6+rnd()*2}s;--x:${(rnd()-.5)*90}px${i%3?'':';border-radius:50%'}"></i>`).join('')}</div><p class="mg-n">${callName()?`<span>${yobuH('〔＊の〕')}</span>`:''}<span>今年の運勢は</span><span>最高！</span></p>`);WHO.forEach((w,i)=>bub(w,YAY[i]));tm=setInterval(shout,quick?1800:700)};
  const clear=()=>{clearInterval(tm);X.classList.remove('mg1','mg2','mg3');X.querySelectorAll('.mg-bk,.mg-s,.mg-p,.mg-n,.mg-b,.mg-f,.mg-l').forEach(e=>e.remove())};
  const last=()=>{clearInterval(tm);X.querySelectorAll('.mg-n,.mg-b').forEach(e=>e.remove());q('.mg-s').remove();card(`<small>${n.y}年の、とくべつなおみくじ</small><b>${yobuH('〔＊の|〕')}今年の運勢は<br><span class="mg-t">最高！</span></b><p>うまくいかない日があっても、だいじょうぶ。みんなの魔法で、なんどでも「最高」にかえられるよ。</p><dl><dt>ラッキーな色</dt><dd><i style="background:conic-gradient(#f58a8a,#ffd76a,#9be07a,#7cc8f0,#c9a4f5,#f58a8a)"></i>にじ色</dd><dt>ラッキーな編み方</dt><dd>ぜんぶ！</dd></dl>`,'わーい！',()=>{clear();go()},'kj mk')};
  wait(()=>{q('.ny-k').remove();slip(1,'最凶','さいきょう','おみくじ');nyBusy=false;run([
   ['pocha',`えっ、「${r('最凶','さいきょう')}」@！？ そんなの、入れてない@！ おみくじの箱、ねぼけてる@！`],
   ['budou','だいじょうぶ@！ こんなの、みんなの魔法で、ちょちょいのちょい@！'],
   ['kuma',`あっ、いいこと思いついた@！ 「さいきょう」は、「${r('最強','さいきょう')}」とも書ける@！`],
   ['meri','それなの@！ 字を、ぽんっと、かえちゃうの@！ 〔＊も、|〕いっしょに、おねがいなの@！','魔法をかける！',cast1],
   ['pocha','「最強」になった@ーー！ むずかしい編み図も、どんとこい@！'],
   ['budou','つよい@！ かっこいい@！ でも……もう1こ、上がある気がする@。'],
   ['kuma','ある@！ 空のてっぺん、「最高」@！'],
   ['meri','こんどは、〔＊と4人で|みんなで〕、力をぜんぶ合わせるの@！ じゅんびは、いい@？','せーの！',cast2]],()=>{party();run([
   ['all','〔＊の|〕今年の運勢は、最高ーーー！！','わーい！'],
   ['pocha','やったやったー@！ 〔＊、|〕おめでとう@ーー！ うれしくて、もこもこが止まらない@！'],
   ['budou','わっしょい、わっしょい@！ 今年は、編む物ぜんぶ、かわいくできちゃう@！'],
   ['kuma','空のてっぺんまで、とどけたい@！ 〔＊も、|〕いっしょに、さけぶ@！ せーの@！','最高ーー！',nx=>{q('.xs-t .row').innerHTML='';say1('all','最高ーーー！！ わーーーい！！');WHO.forEach(w=>bub(w,'最高ー！'));[...WHO,'me'].forEach(beam);wait(nx,1500)}],
   ['meri','みんなでかえた「最高」だから、1年じゅう、きえないの@。'+(first?`毛糸も、${NY_KUJI}こ、どうぞなの@。`:'')]],last)})},1500)};
 const kuji=()=>!fes?END():!nyMagic(n.y)?run([['meri',nyDrawn(D)?'もう1つ、とくべつなおみくじが、とどいたの@。1年に1回だけの、おみくじなの@。':'つぎは、おみくじなの@。1年に1回だけの、とくべつなおみくじなの@。','おみくじを引く',magic]],END):nyDrawn(D)?END():run([['meri',ph==='new'?'つぎは、おみくじなの@。いいことしか、入っていないの@。':'きょうのおみくじ、まだなの@。どれも、いいことだけなの@。','おみくじを引く',draw1]],END);
 // さいごのあいさつ。年賀状がまだなら、年賀状
 const END=()=>{const id=nyId();if(id&&!S.mopen[id]){say1('budou','もう1つ、ある@！ みんなからの、年賀状@！');return btns([B0,['年賀状を見る',()=>{const m=mRead(id);if(m){mailEnv(m);if(!mailD.open)mailD.showModal()}close()},'go']])}
  if(fes){say1('pocha',D.endsWith('-03')?'お正月の部屋は、きょうまで@！ いっぱいあそべて、うれしかった@！':'あしたも、おみくじがひける@！ 来られなくても、だいじょうぶ@。');return btns([nyMagic(n.y)===D?['もう1回見る',()=>{if(nyBusy)return;nyBusy=true;magic(()=>{nyBusy=false;END()})}]:['おみくじを見る',()=>kujiCard(END)],K])}
  if(ph==='late')say1('pocha','ことしも、いっしょに編もう@！');btns([B0,K])};
 // つつみ。すきな順にあける。あけた分から記録するので、とちゅうでとじても、のこりは、つぎにあけられる
 const boxes=()=>{const left=NG3.filter(g=>!S.own[g.id]),G=q('.xs-g');if(!left.length){nyMail(n.y);mailMark();X.classList.remove('gf');G.hidden=true;G.innerHTML='';return run([['meri','3つとも、〔の〕部屋にとどけておいたの@。おせちと、うすは「もようがえ」、ぼうしは「きせかえ」で、使えるの@。']],kuji)}
  if(G.hidden){G.hidden=false;X.classList.add('gf');G.innerHTML=NG3.map((g,i)=>`<button data-g="${i}" class="${S.own[g.id]?'ok':''}" aria-label="${NAME[g.who]}からのつつみ"><img src="${nyImg((S.own[g.id]?'fo-':'fk-')+g.box)}" alt=""></button>`).join('')}
  say1('budou',left.length===3?'すきなつつみから、あけてみて@！':`あと${left.length}つ@。つぎは、どれにする@？`);btns([]);E.querySelectorAll('[data-g]').forEach(b=>{b.disabled=!!S.own[NG3[+b.dataset.g].id];b.onclick=()=>openBox(b)})};
 const openBox=b=>{if(nyBusy)return;nyBusy=true;const g=NG3[+b.dataset.g];E.querySelectorAll('[data-g]').forEach(x=>{x.disabled=true});S.own[g.id]=1;save();b.classList.add('go');
  wait(()=>{nyBusy=false;b.classList.remove('go');b.classList.add('ok');b.querySelector('img').src=nyImg('fo-'+g.box);say1(g.who,g.t);cheer();card(`<img src="${pic(g.id)}" alt=""><b>${g.n}</b>`,'やったー！',boxes)},900)};
 const tama=go=>{q('.xs-t .row').innerHTML='';S.flag['ny.tama.'+n.y]=D;save();cheer();say1('pocha','毛糸のお年玉@！ お店で、すきな物にかえられる@！');card(`<img src="${nyImg('tama')}" alt="お年玉ぶくろ"><b>お年玉　毛糸 +${NY_TAMA}</b>`,'ありがとう！',go)};
 if(ph==='day')run([['pocha','きょうは、大みそか@！ みんなで、大そうじをした@！'],['budou','毛糸を巻きなおしていたら、ぼくまで、ぐるぐる巻きになった@。'],['kuma','ぼくは、屋根の係@。空を見ていたら、まだ半分@。'],['meri','夕方の5時になったら、鐘をならして、1年をおわるの@。そのやくは、〔に〕おねがいしたいの@。'],['meri','待っているあいだに、小さな編み図はどう@？ 来年の「ひつじ」が、うかびあがるの@。']],()=>btns([B0,K]));
 else if(ph==='eve'){const st=stats(),Y=n.y-1+'-',r1=Object.keys(st.day).filter(d=>d.startsWith(Y)).reduce((a,d)=>a+st.day[d],0),l1=Object.values(S.les).filter(v=>v&&(typeof v!=='string'||v.startsWith(Y))).length,A=[l1?`レッスンを${l1}話`:'',r1?`編んだだんは、${r1}だん`:''].filter(Boolean);
  if(nyRang(n)){say1('budou','ことしも、もうすぐおわる@。〔＊と|いっしょに〕いると、あったかい@。');eveEnd()}
  else run([['pocha','待ってた@！ ことしも、あと少し@！'],['meri',A.length?`ことし、〔は、〕${A.join('、')}なの@。1目ずつ、よくがんばったの@。`:'ことし、〔が〕森に来てくれて、とてもうれしかったの@。'],['budou',`1年のさいごに、「${r('除夜','じょや')}の${r('鐘','かね')}」をならす@。〔に、〕ならしてほしい@！`,'鐘をならす',ring],['pocha','ゴーン…@！ おなかまで、ひびいた@！'],['budou','いい音@。ことしのことを、ぜんぶ思い出した@。'],['kuma','空のむこうまで、とどいた@！'],['meri','来年も、いっしょに編むの@。よいお年をなの@。'],['pocha','あしたの朝も、来てほしい@！ みんなで、したくをして待ってる@！']],eveEnd)}
 else{const day=D.slice(8),late=ph==='late',H=[];
  if(!nyAll(n.y)){if(late)H.push(['pocha','おかえり@！ お正月のおくりもの、ちゃんと、とってある@！']);else H.push(['pocha',ph==='new'&&h<5?'あっ、年があけた@！ あけまして、おめでとう@！':'あけまして、おめでとう@！'],['budou','ことしも、よろしくおねがいします@！'],['kuma',n.y===2027?'ぼくは、はじめてのお正月@！ うれしくて、3回も早起きした@！':'初日の出、木の上から見た@！ まんまるだった@！']);
   if(n.y===2027)H.push(['meri','ことしは、ひつじ年なの@。ひつじの毛は毛糸になるから、編み物にぴったりの年なの@。']);if(!nyTama(n.y))H.push(['meri','これは、みんなからのお年玉なの@。','うけとる',tama]);
   const left=NG3.some(g=>!S.own[g.id]);if(left)H.push(['budou','ふろしきのつつみも、ある@！ ぜんぶ、〔＊の|あけていい〕@！']);run(H,left?boxes:kuji)}
  else run(nyDrawn(D)?[]:day==='01'?[['pocha','あけまして、おめでとう@！ ことしも、よろしく@！']]:day==='02'?[['pocha','書きぞめをした@！ ぼくは「もこもこ」って書いた@！'],['budou','ぼくは「ふわふわ」って書いた@。すみまで、ふわふわになった@。'],['kuma','ぼくは「そら」@。大きく書いたら、紙からはみ出した@！']]:[['budou','こまを回していたら、ぼくも、いっしょに回っていた@。'],['pocha','どっちが、こまか、わからなかった@！'],['kuma','ぼくは、毛糸で、たこあげをした@！ 木より高く、あがった@！']],kuji)}
 nyD.showModal()}
nyD.addEventListener('close',()=>{nyBusy=false;nyD.firstElementChild.innerHTML='';if(nyNow()&&NG3.every(g=>S.own[g.id])){const n=nyNow();if(n.ph!=='day'&&n.ph!=='eve')nyMail(n.y)}mailMark();if(!mailD.open)checkBadges();if(page()==='room'&&!edit){roomPage();if(!S.vis[ymd()]){logD=ymd();calM=logD.slice(0,7);bonus();roomPage()}}setTimeout(nextPop,120)});
