/* クリスマスの2日間イベント（12月24日・25日）。絵は img/xmas/（tools/forest-art/xmas.py）、見た目は xmas.css。app.js の前に読みこむ
   ・24日の昼＝したく、17時から25日の朝5時まで＝ツリーに灯り、25日の5時から＝プレゼント3つと、とくべつな手紙。時刻は、端末の時計
   ・25日までに森に来ていた子は、プレゼントをあけるまで、あとの日でも、いつでも受け取れる（xmNow の late）
   ・記録は、いまある入れ物だけを使う。S.own＝あけたプレゼント（1つずつ）、S.flag['xm.eve.年']＝灯りをつけた日、S.mail['x年-12-25']＝手紙（w は 'p'。いつもの手紙と同じ形）
   ・部屋の小物（S.slot）や、かべ紙（S.deco）は、読むだけで、かえない。夜の部屋は、かざりとは別の窓に出す */
const XM_Y=2026,xmId=()=>Object.keys(S.mail).find(k=>/^x\d{4}-12-25$/.test(k));      // 手紙は、プレゼントをぜんぶあけた時に1通だけ
// プレゼント。c:'xmas' の物は、お店には出ない（もらったあとは、出る）
const XG=[
 {box:'m',who:'meri',id:'sori',n:'毛糸をのせたそり',k:'f',t:'わたしからは、毛糸をのせた、木のそりなの@。つぎに編みたい色は、どれ@？'},
 {box:'p',who:'pocha',id:'tonakai',n:'トナカイのつの',k:'H',t:'ぼくからは、トナカイのつの@！ ぼくと、ぶどうくんに、つけてみてほしい@！'},
 {box:'b',who:'budou',id:'okashi',n:'おかしの家',k:'s',t:'ぼくは、おかしの家をえらんだ@！ たべたくなるけど、がまん@…！'}];
for(const{id,n,k}of XG){const i={id,n,k,c:'xmas'};ITEMS.push(i);ITEM[id]=i}
PLACE.tonakai=[0,.035,.40,0];PLACE_W.budou.tonakai=[0,-.108,.46,0];
Object.assign(SIZE,{sori:[3.83,3.2],okashi:[2.11,2.15],'tp-p-xtree-1':[2.36,2.59]});

/* ---- 小さな編み図。表目と裏目だけ。＃＝裏目の記号。まわりの2目・4だんは、ガーター編み ---- */
{const T=['.......','...#...','...#...','..###..','..###..','.#####.','.#####.','...#...','...#...','.......'].reverse();
 PAT.xtree={name:'小さなツリー',col:[104,164,116],on:()=>ymd()>=XM_Y+'-12-24',rows:rep(18,i=>{const g=i%2?'p':'k',t=T[i-4];return t?g+g+t.replace(/./g,c=>c==='#'?'p':'k')+g+g:g.repeat(11)}),
 cls:(i,c)=>i>3&&i<14&&T[i-4][c-2]==='#'?'pl':'',
 cast:'11目・18だんの、小さな四角。10cmが11目・16だんの毛糸なら、およそ10cm × 11cmになるよ。計算で作った図で、まだ試し編みはしていないよ。大きさは、毛糸でかわるよ。',
 tips:{2:'図の右と左のはし2目は、どのだんも表目で編むことになるよ。まるまりにくくする、ふちだよ。',5:'まん中の7目は、ここから、すべすべのメリヤス編み。',6:'ここから木のみき。裏のだんだから、逆に編むよ。図の － が、表目。',8:'ここから葉っぱ。みきより太い、5目分だよ。',10:'葉っぱが、3目分になるよ。',12:'てっぺんは、1目だけ。',14:'木は、もうできているよ。1だん、休けい。',15:'上のふち。下のふちと、同じだよ。'},
 fin:'つぎは表のだん。<b>表目で編みながら、ゆるめに伏せ止め</b>をして、糸を切ろう。糸のはしは、ふちの裏にかくしてね。そのままなら、コースター。上のまん中に毛糸を通して輪にすれば、かざりになるよ。'};
 BCAT[0][1].push('p_xtree');
 const t={id:'tp-p-xtree',n:'小さなツリーの編み地',k:'s',s:'p_xtree',u:'枚',g:[1],d:'編むモードで「小さなツリー」を編む',sr:'patt',c:'tp'};TROPHY.push(t);ITEM[t.id]=t}

/* ---- いまが、イベントのどこか ---- */
const xmAll=()=>XG.every(g=>S.own[g.id]);
function xmNow(d=new Date()){const y=d.getFullYear(),q=(d.getMonth()+1)*100+d.getDate(),h=d.getHours();
 if(y<XM_Y)return null;
 if(q===1224)return{y,ph:h<17?'day':'eve'};
 if(q===1225)return{y,ph:h<5?'eve':'morn'};
 const ly=q>1225?y:y-1,first=Object.keys(S.vis).sort()[0];
 return ly>=XM_Y&&!xmAll()&&first&&first<=ly+'-12-25'?{y:ly,ph:'late'}:null}
const xmLit=n=>!!S.flag['xm.eve.'+n.y],xmNew=n=>n.ph==='eve'?!xmLit(n):n.ph==='morn'||n.ph==='late'?!xmAll():false;

/* ---- とくべつな手紙。文は、書いた時に決めて、あとで記録がふえても変えない ---- */
function xmMail(y){if(xmId())return;const st=stats(),L=[st.les?`レッスンを${st.les}話`:'',st.rows?`編んだだんは、${st.rows}だん`:''].filter(Boolean);
 S.mail[`x${y}-12-25`]=mPack({w:'p',k:'d',q:'xmas',n:0,x:1,c:'w',u:{},t:'だいすきな、〔＊|お友だち〕へ',p:[
  'メリークリスマス@！ これは、メリと、ぶどうくんと、'+PU.n+'と、ぼくからのお手紙@。じゃんけんで勝ったから、ぼくが書いている@！',
  (L.length?`〔が〕森に来てから、${L.join('。')}@。ぼくたちは、その1つ1つが、うれしかった@。`:'〔が〕森に来てくれた日のこと、ぼくたちは、ずっとおぼえている@。')+'\n〔が〕来てくれることが、いちばんのプレゼント@。',
  'ぶどうくんは、「まちがえても、いっしょならわらっちゃうぶど。〔が〕いてくれて、よかったぶど！」って言っている@。\nメリは、「編み図が読めると、あたたかい物を自分の手で作れるめり。それは、なくならないプレゼントめり」って言っている@。\n'+PU.n+'は、「きらきらの歌を作った'+PU.e+'！ 〔に〕うたいたい'+PU.e+'！」って言っている@。',
  'きょうは、あったかくして、おいしい物をいっぱい食べて@。編むのは、編みたくなった時でいい@。\nこれからも、みんなでいっしょに編もう@！'].map(t=>mEnd(t,'p')),s:mEnd('〔が〕つけてくれたツリーの灯り、いまもきらきらしている@。','p')});save()}

/* ---- 部屋の入り口。24日と25日は、メリも遊びに来て、上に灯りがならぶ ---- */
document.body.insertAdjacentHTML('beforeend','<button id="xm" type="button" hidden><img alt="" width="122" height="170"><span>クリスマス</span></button><dialog id="xmas" aria-label="クリスマスの部屋"><div></div></dialog>');
const xmB=$id('xm'),xmD=$id('xmas'),xmImg=n=>`img/xmas/${n}.webp?v=1`;let xmSeen='',xmT=0,xmPh='';
xmB.onclick=()=>xmOpen();
const TALK_M=()=>['ぽちゃまるの部屋に、おじゃましているめり。','ココアのにおいがするめり。あたたまるめり。','ツリーのかざり、みんなで編んだめり。','指で、なでてもいいめり。はりは、ねかせてあるめり。','「小さなツリー」の編み図、編むモードに入れておいためり。'];
function xmRoom(){const n=xmNow(),q=room.querySelector('.rm');xmPh=n?n.y+n.ph:'';xmB.hidden=!n;if(!n)return;
 const i=xmB.querySelector('img');if(!i.src)i.src=xmImg('icon');const nw=xmNew(n);xmB.classList.toggle('on',nw);if(edit)return;
 if(n.ph!=='late'){room.querySelectorAll('.pn:not(.lock)').forEach((p,k)=>p.insertAdjacentHTML('beforeend',`<img class="xm-l" ${k?'loading="lazy"':''} src="${xmImg('lights')}" alt="">`));
  q.querySelector('.rm-in').insertAdjacentHTML('beforeend',`<div class="po meri"><p hidden></p>${chara('meri')}</div>`);const m=q.querySelector('.po.meri');xmWalk(true);m.querySelector('canvas').addEventListener('click',()=>talk('meri'))}
 // 1回だけ、自動で開く。ほかのお知らせと、ドライブの記録がとどくのを待ってから
 if(nw&&xmSeen!==xmPh){clearTimeout(xmT);const t0=Date.now(),go=()=>{if(page()!=='room'||edit)return;if(document.querySelector('dialog[open]')||popQ.length||document.hidden||conf().linked&&cState!=='ok'&&Date.now()-t0<9000){xmT=setTimeout(go,500);return}const m=xmNow();if(m&&xmNew(m))xmOpen()};xmT=setTimeout(go,1600)}}
// メリは、まん中の人と右の人のあいだの、少し後ろ
function xmWalk(first){const m=room.querySelector('.po.meri'),q=room.querySelector('.rm');if(!m||m.classList.contains('nade')||!first&&asleep('meri'))return;const x=q.scrollLeft+q.clientWidth*.665,o=parseFloat(m.style.left)||0;if(first||Math.abs(x-o)>q.clientWidth*.3){m.style.transitionDuration=first||still.matches?'0s':'';m.style.left=x+'px'}}
setInterval(()=>{if(page()==='room')xmWalk()},4200);
// 開いたまま、17時や朝5時をまたいだ時
setInterval(()=>{if(document.hidden||page()!=='room'||edit||document.querySelector('dialog[open]'))return;const n=xmNow();if((n?n.y+n.ph:'')!==xmPh)roomPage()},20000);

/* ---- クリスマスの部屋（大きな窓） ---- */
function xmOpen(){const n=xmNow();if(!n||xmD.open)return;clearTimeout(xmT);xmSeen=n.y+n.ph;const ph=n.ph,gifts=(ph==='morn'||ph==='late')&&!xmAll(),was=xmLit(n);let lit=was&&ph!=='day',L=[],at=0,busy=false;
 const sky={t:ph==='day'?'day':ph==='morn'&&was?'morning':'night',v:'snow',w:'snow'};
 xmD.firstElementChild.innerHTML=`<div class="xs"><div class="rm-in" data-t="${sky.t}"><div class="pn"><div class="bg" style="${roomBg()}"></div>${windowAt(30,27,sky)}</div></div><div class="xs-dk"></div><div class="xs-tr"><img src="${xmImg('tree-off')}" alt="クリスマスツリー" width="516" height="720"><img class="on" src="${xmImg('tree-on')}" alt="" width="516" height="720">${rep(14,i=>{const y=12+i*6%76;return`<i style="left:${50+(i*37%19-9)/9*y*.46}%;top:${y}%;--w:${-(i*.43%2.6)}s"></i>`}).join('')}</div>
  ${gifts?`<div class="xs-g">${XG.map((g,i)=>`<button data-g="${i}" class="${S.own[g.id]?'ok':''}" disabled aria-label="${NAME[g.who]}からのプレゼント"><img src="${xmImg((S.own[g.id]?'open-':'box-')+g.box)}" alt=""></button>`).join('')}</div>`:''}
  <div class="xs-c">${['meri','pocha','budou','kuma'].map(w=>chara(w)).join('')}</div><button class="xs-x" data-x aria-label="へやにもどる">とじる</button></div><div class="xs-t" tabindex="-1" autofocus><div aria-live="polite"><small></small><p></p></div><div class="row"></div></div>`;
 const E=xmD.firstElementChild,X=E.querySelector('.xs'),q=s=>E.querySelector(s),one=w=>E.querySelector(`.xs-c [data-who=${w}]`),cheer=()=>E.querySelectorAll('.xs-c .chara').forEach(hop);
 const light=()=>{lit=true;X.classList.add('lit')};if(lit)light();if(gifts)X.classList.add('gf');X.classList.add('xs-'+sky.t);
 // 1つずつのセリフ。[だれ, 文, ボタン, おした時にすること]
 const say1=(w,t)=>{const b=q('.xs-t>div');b.className=w;b.querySelector('small').textContent=NAME[w];b.querySelector('p').innerHTML=tail(t,w);const c=one(w);if(c)hop(c)};
 const btns=B=>{const r=q('.xs-t .row');r.innerHTML=B.map(([t,,c],i)=>`<button data-b="${i}" class="${c||''}">${t}</button>`).join('');r.querySelectorAll('button').forEach(b=>b.onclick=()=>B[+b.dataset.b][1]())};
 const run=(S1,then)=>{L=S1;at=0;const step=()=>{const[w,t,b,f]=L[at];say1(w,t);btns([[b||'つぎへ',()=>{if(busy)return;const go=()=>{busy=false;if(!xmD.open)return;if(++at<L.length)step();else then()};if(f){busy=true;f(go)}else go()},'go']])};step()};
 const close=()=>xmD.close(),knitGo=()=>{S.pat='xtree';save();close();cur=null;location.hash='knit'},K=['「小さなツリー」を見る',knitGo];
 const turnOn=go=>{q('.xs-t .row').innerHTML='';S.flag['xm.eve.'+n.y]=ymd();save();xmB.classList.remove('on');light();cheer();setTimeout(go,still.matches?300:1900)};
 E.querySelector('[data-x]').onclick=close;
 const END=()=>{const id=xmId();if(id&&(ph==='morn'||ph==='late')){say1('pocha',S.mopen[id]?'お手紙は、手紙ばこで、いつでも読める@！':'もう1つ、ある@！ みんなで書いた、とくべつなお手紙@！');btns([['へやにもどる',close],['手紙をあける',()=>{const m=mRead(id);if(m){S.mopen[id]?mailPaper(m):mailEnv(m);if(!mailD.open)mailD.showModal()}close()},'go']])}else btns([['へやにもどる',close],[...K,'go']])};
 // プレゼント。すきな順にあける。あけた分から記録するので、とちゅうでとじても、のこりは、つぎにあけられる
 const boxes=()=>{const left=XG.filter(g=>!S.own[g.id]);if(!left.length){xmMail(n.y);mailMark();X.classList.remove('gf');q('.xs-g').remove();return run([['meri','3つとも、〔の〕部屋にとどけておいたの@。そりと、おかしの家は「もようがえ」、つのは「きせかえ」で、使える@。']],END)}
  say1('meri',left.length===3?'すきな箱から、あけてみるの@。':`あと${left.length}つなの@。つぎは、どれにする@？`);btns([]);E.querySelectorAll('[data-g]').forEach(b=>{b.disabled=!!S.own[XG[+b.dataset.g].id];b.onclick=()=>openBox(b)})};
 const openBox=b=>{if(busy)return;busy=true;const g=XG[+b.dataset.g];E.querySelectorAll('[data-g]').forEach(x=>{x.disabled=true});S.own[g.id]=1;save();b.classList.add('go');
  setTimeout(()=>{busy=false;if(!b.isConnected)return;b.classList.remove('go');b.classList.add('ok');b.querySelector('img').src=xmImg('open-'+g.box);X.insertAdjacentHTML('beforeend',`<div class="xs-i"><img src="${pic(g.id)}" alt=""><b>${g.n}</b></div>`);say1(g.who,g.t);cheer();btns([['やったー！',()=>{q('.xs-i').remove();boxes()},'go']])},still.matches?200:900)};
 const late=ph==='late',G0=['budou','ツリーの下を、見て@！ プレゼントが、3つもある@！'],G1=['meri','3つとも、〔＊の|プレゼント〕なの@。'];
 if(ph==='day')run([['pocha','きょうは、クリスマスイブ@！ みんなで、ツリーをかざった@！'],['budou','てっぺんの星は、ぼくがつけた@。せのびを、いっぱいした@！'],['kuma','ぼくは、下でささえる係@。ついでに、おうえんの歌もうたった@♪'],['meri','夕方の5時になったら、灯りをつけるの@。そのスイッチは、〔に〕おねがいしたい@。'],['meri','待っているあいだに、小さな編み図はどう@？ 表目と裏目だけで、ツリーがうかびあがるの@。']],END);
 else if(ph==='eve'&&!was)run([['pocha','待ってた@！ ツリーのかざり、みんなでがんばった@！'],['budou','てっぺんの星は、ぼくがつけた@。せのびを、いっぱいした@！'],['kuma','ぼくは、下でささえる係@。ついでに、おうえんの歌もうたった@♪'],['meri','あとは、灯りをつけるだけ。それは、〔に〕おねがいしたいの@。','灯りをつける',turnOn],['pocha','わあ…！ きらきら@ー！'],['budou','毛糸まで、光って見える@…！ ずっと見ていたい@。'],['kuma','お星さまが、森におりてきた@！'],['meri','メリークリスマス。〔が、〕ともしてくれた光なの@。'],['pocha','あしたの朝も、来てほしい@。なにかが、とどく気がする@！'],['meri','小さな編み図も、1つかいておいたの@。編むのは、いつでもいい@。']],END);
 else if(ph==='eve')run([['budou','まだ、見ていたい@。灯りって、あったかい@。'],['pocha','あしたの朝も、来てほしい@。なにかが、とどく気がする@！']],END);
 else if(gifts){const P=[];if(!was)P.push(['pocha',late?'おかえり@！ 〔の〕クリスマス、ちゃんと、とってある@！':'メリークリスマス@！ 〔を、〕待ってた@！'],['meri','ツリーの灯りは、まだつけていないの@。〔に、〕つけてほしかった@。','灯りをつける',turnOn],['pocha','わあ…！ きらきら@ー！'],G0,G1);else P.push(['pocha',late?'おかえり@！ プレゼントは、ちゃんと、とってある@！':'おはよう@！ メリークリスマス@！'],G0,G1);
  XG.some(g=>S.own[g.id])&&was?boxes():run(P,boxes)}
 else if(!was)run([['pocha','メリークリスマス@！ ことしも、ツリーをかざった@！'],['meri','灯りは、〔に〕つけてほしいの@。','灯りをつける',turnOn],['budou','わあ…！ ことしも、きらきら@！']],END);
 else run([['budou','メリークリスマス@！ きょうは、ずっといっしょ@！']],END);
 xmD.showModal()}
xmD.addEventListener('close',()=>{xmD.firstElementChild.innerHTML='';if(xmAll())xmMail(new Date().getFullYear()-(new Date().getMonth()<11?1:0));mailMark();if(!mailD.open)checkBadges();if(page()==='room'&&!edit)roomPage();setTimeout(nextPop,120)});
