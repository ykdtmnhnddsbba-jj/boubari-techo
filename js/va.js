/* バレンタインのイベント（2月6日〜16日。data.js の SEASONS.valentine と同じ）。絵は img/va/（tools/forest-art/va.py）、見た目は xmas.css の部品（.xs-…）と va.css。ny.js のすぐ後に読みこむ
   ・6日〜13日＝1日に1つ、チョコを作って、箱に入れる。箱のあなは8つで、日にちごとに場所が決まっている。来なかった日の分は、14日にみんながうめてくれる
   ・14日〜16日＝箱をあけて、4人に1つずつチョコをあげる → おかえしのつつみ3つ → 手紙
   ・16日までに森に来ていた子は、おかえしを受け取るまで、あとの日でも、いつでも受け取れる（vaNow の late）
   ・ログインボーナス＝11日間のうち、来た日に1つずつ、ぜんぶで4つ（VA_LG）。1つめは、前からある「ハートのチョコ」。のこりは、次の年にとどく。毛糸はふやさない
   ・記録は、いまある入れ物だけを使う。S.own＝もらった物、S.flag['va.ch.日にち.形.味']＝作ったチョコ、['va.give.年']＝あげた日、S.mail['x年-02-14']＝手紙
   ・部屋の小物（S.slot）や、かべ紙（S.deco）は、読むだけで、かえない */
const VA_Y=2027,vaId=()=>Object.keys(S.mail).find(k=>/^x\d{4}-02-14$/.test(k));      // 手紙は、つつみをぜんぶあけた時に1通だけ
/* ---- 物。sea がある物は、2月6日〜16日だけお店にならぶ。c:'xmas' は、イベントやログインボーナスでもらう物の印（もらうまで、お店に出ない） ---- */
const VG3=[
 {box:'m',who:'meri',id:'va-bara',n:'毛糸のバラのかご',k:'s',t:'わたしからは、毛糸のバラなの@。かれないから、ずっと咲いているの@。'},
 {box:'p',who:'pocha',id:'va-chohat',n:'とろけるチョコのぼうし',k:'H',t:'ぼくからは、チョコのぼうし@！ かぶっても、とけない@！'},
 {box:'b',who:'budou',id:'va-post',n:'ラブレターのポスト',k:'f',t:'ぼくは、ポストをえらんだ@！ うれしいお手紙が、いっぱいとどくように@。'}];
const VA_LG=[['va-badge','ラブレターのバッジ','B'],['va-hoho','ハートチョコのシール','O'],['va-wreath','毛糸のバラのリース','w']];
for(const i of [...VG3.map(({id,n,k})=>({id,n,k,c:'xmas'})),...VA_LG.map(([id,n,k])=>({id,n,k,c:'xmas',sea:'valentine'})),...[
 ['va-dress','いちごチョコのドレス','D',260],['va-dress2','ミルクチョコのドレス','D',260],['va-coat','チョコ職人のふく','D',260],['va-coat2','いちごの職人のふく','D',260],
 ['va-tsu','いちごチョコのつなぎ','D',260],['va-tsu2','ミルクチョコのつなぎ','D',260],
 ['va-hat','チョコ職人のぼうし','H',150],['va-ribbon','ハートのカチューシャ','H',120],['va-neck','ハートチョコの首かざり','N',80],['va-box','チョコの小箱','I',110],['va-wing','ハートのつばさ','C',220],['fx-choco','ふわふわチョコ','A',200],
 ['va-cake','ハートのチョコケーキ','s',80],['va-fondue','チョコのいずみ','f',170],['va-hang','ハートのモビール','h',110],['va-rug','ハートのあみこみラグ','r',170],['wall-va','板チョコのかべ紙','W',190]].map(([id,n,k,c])=>({id,n,k,c,sea:'valentine'}))]){ITEMS.push(i);ITEM[i.id]=i}
FUKU.pocha.push('va-dress','va-dress2');FUKU.budou.push('va-coat','va-coat2');FUKU.kuma.push('va-tsu','va-tsu2');LAY.push('va-dress','va-dress2');ONTOP.push('va-ribbon');FX['fx-choco']=['down',10,.125,7];
Object.assign(PLACE,{'va-dress':[.0018,.1301,.5828,0],'va-dress2':[.0018,.1301,.5828,0],'va-coat':[.0027,.1047,.8055,0],'va-coat2':[.0027,.1047,.8055,0],
 'va-tsu':[0.0000,0.2016,0.4958,0],'va-tsu2':[0.0000,0.2016,0.4958,0],
 'va-chohat':[0,.0,.36,0],'va-hat':[0,-.01,.40,0],'va-ribbon':[0,.03,.42,0],'va-neck':[0,.075,.32,0],'va-box':[.0,.04,.16,.08],'va-wing':[0,-.125,.92,0],'va-badge':[0,0,.12,-.1],'va-hoho':[0,.006,.062,.1]});
Object.assign(PLACE_W.budou,{'va-chohat':[0,-.157,.42,0],'va-hat':[0,-.137,.50,0],'va-ribbon':[0,-.095,.46,0],'va-neck':[0,.055,.34,0],'va-wing':[0,.0,.80,0]});PLACE_W.kuma['va-wing']=[0,-.09,.86,0];
Object.assign(SIZE,{'va-bara':[2.05,2.11],'va-post':[2.73,3.7],'va-cake':[2.37,1.9],'va-fondue':[2.5,3.84],'va-wreath':[2.73,2.48],'va-hang':[2.36,2.18],'va-rug':[5.66,1.47],'tp-p-xheart-1':[2.56,2.44]});

/* ---- 小さな編み図。表目と裏目だけ。＃＝裏目の記号。上から書く（左右は同じ形）。まわりの2目・4だんは、ガーター編み ---- */
{const T=['...........','..##...##..','.####.####.','.#########.','.#########.','.#########.','..#######..','..#######..','...#####...','...#####...','....###....','....###....','.....#.....','...........'].reverse();
 PAT.xheart={name:'小さなハート',col:[232,150,168],on:()=>ymd()>=VA_Y+'-02-06',rows:rep(22,i=>{const g=i%2?'p':'k',t=T[i-4];return t?g+g+t.replace(/./g,c=>c==='#'?'p':'k')+g+g:g.repeat(15)}),
 cls:(i,c)=>i>3&&i<18&&T[i-4][c-2]==='#'?'pl':'',goal:{t:'小さなハートのかざり',s:'上のまん中に、毛糸の輪をつけたところ。そのままなら、コースター。',d:'hang'},
 cast:'15目・22だんの、小さな四角。10cmが11目・16だんの毛糸なら、およそ14cm × 14cmになるよ。計算で作った図で、まだ試し編みはしていないよ。大きさは、毛糸でかわるよ。',
 tips:{2:'図の右と左のはし2目は、どのだんも表目で編むことになるよ。まるまりにくくする、ふちだよ。',5:'まん中の11目は、ここから、すべすべのメリヤス編み。',6:'ここから、ハートの下のとがった所。裏のだんだから、逆に編むよ。図の － が、表目。',7:'ぽこぽこの目が、3つにふえるよ。',9:'5つにふえるよ。ハートは、右も左も、同じ形。',13:'いちばん広い所。ぽこぽこが9つ。',16:'まん中に1目だけ、すべすべの目が入るよ。ハートのくぼみだよ。',17:'ハートの、いちばん上。',18:'ハートは、もうできているよ。1だん、休けい。',19:'上のふち。下のふちと、同じだよ。'},
 fin:'つぎは表のだん。<b>表目で編みながら、ゆるめに伏せ止め</b>をして、糸を切ろう。糸のはしは、ふちの裏にかくしてね。そのままなら、コースター。上のまん中に毛糸を通して輪にすれば、かざりになるよ。'};
 BCAT[0][1].push('p_xheart');
 const t={id:'tp-p-xheart',n:'小さなハートの編み地',k:'s',s:'p_xheart',u:'枚',g:[1],d:'編むモードで「小さなハート」を編む',sr:'patt',c:'tp'};TROPHY.push(t);ITEM[t.id]=t}

/* ---- いまが、イベントのどこか ---- */
const vaGave=y=>!!S.flag['va.give.'+y],vaGot=()=>VG3.every(g=>S.own[g.id]);
function vaNow(d=new Date()){const y=d.getFullYear(),q=(d.getMonth()+1)*100+d.getDate();
 if(y<VA_Y)return null;
 if(q>205&&q<217)return{y,ph:q<214?'make':'day'};
 if(vaGot())return null;
 const first=Object.keys(S.vis).sort()[0],Y=q>216?y:y-1;return Y>=VA_Y&&first&&first<=Y+'-02-16'?{y:Y,ph:'late'}:null}
const vaKey=n=>n?n.y+n.ph+(n.ph==='late'?'':ymd()):'';

/* ---- チョコ。形6つ×味3つ。img/va/choco.webp は、よこが形、たてが味 ---- */
const VK=[['heart','ハート'],['star','星'],['ball','まんまる'],['hana','お花'],['kuma','くま'],['ita','板チョコ']],VF=['ミルク','いちご','ホワイト'],VH=[[23.3,27.3],[40.5,30],[59.5,30],[76.7,27.3],[31,45.2],[50,47.8],[69,45.2],[50,65.6]];      // VH=箱のあなの場所（％）
const vaCh=y=>{const m={};for(const k of Object.keys(S.flag).sort()){const q=/^va\.ch\.(\d{4})-02-(\d\d)\.([0-5])\.([0-2])$/.exec(k);if(q&&+q[1]===y&&!m[+q[2]-6])m[+q[2]-6]=[+q[3],+q[4]]}return m},      // 2台で同じ日に作っても、1つ
 vaTook=()=>vaCh(+ymd().slice(0,4))[+ymd().slice(8)-6],vaNew=n=>n.ph==='make'?!vaTook():n.ph==='day'?!vaGave(n.y)||!vaGot():true,
 vaPic=([k,f],c='',st='')=>`<i class="va-ch ${c}" style="background-position:${k*20}% ${f*50}%;${st}" role="img" aria-label="${VF[f]}の${VK[k][1]}チョコ"></i>`,
 vaFill=(y,i)=>[(i*5+y+2)%6,(i*2+y)%3],                                      // 来なかった日の分に、みんなが入れるチョコ
 vaImg=n=>`img/va/${n}.webp?v=1`,
 vaBox=(y,full,tap,gone=[])=>{const m=vaCh(y);return`<div class="va-bx"><img src="${vaImg('hako')}" alt="" width="620" height="582">${VH.map(([x,t],i)=>{const c=m[i]||full&&vaFill(y,i),p=`left:${x}%;top:${t}%`;return!c||gone.includes(i)?'':tap?`<button data-h="${i}" style="${p}">${vaPic(c)}</button>`:vaPic(c,full?'':i===+ymd().slice(8)-6?'nw':'',p)}).join('')}</div>`};

/* ---- ログインボーナス（play.js の bonus から）。来た日に1つずつ。g＝その日にもうもらった物 ---- */
const vaOn=d=>d.getFullYear()>=VA_Y&&inSeason('valentine',d),vaGift=(d,g)=>{if(!vaOn(d)||g.some(i=>i.sea==='valentine'))return[];const i=VA_LG.map(([id])=>ITEM[id]).find(i=>!S.own[i.id]);return i?[i]:[]},
 vaRow=(d,g)=>{if(!vaOn(d)||!g.some(i=>i.sea==='valentine'))return'';const L=['choco',...VA_LG.map(x=>x[0])],n=L.filter(id=>S.own[id]).length;
  return`<ol class="va-lg" aria-label="バレンタインのプレゼント、4つのうち${n}つ">${L.map(id=>S.own[id]?`<li class="on${g.some(i=>i.id===id)?' nw':''}"><img src="${pic(id)}" alt=""></li>`:'<li>？</li>').join('')}</ol><p class="note">${n<4?'16日まで、来た日に1つずつとどくよ。<br>のこりは、また来年ね。':'4つ、ぜんぶそろったよ！'}</p>`};

/* ---- 手紙。文は、書いた時に決めて、あとで記録がふえても変えない ---- */
function vaMail(y){if(vaId())return;const n=Object.keys(vaCh(y)).length;
 S.mail[`x${y}-02-14`]=mPack({w:'p',k:'d',q:'va',n:0,x:1,c:'w',u:{},t:'〔＊|森のお友だち〕へ',p:[
  'ハッピーバレンタイン@！ これは、みんなからのお手紙@。ぼくが、代表で書いてる@。',
  (n>1?`〔が〕作ってくれたチョコは、${n}つ@！ 1つずつ形がちがって、食べるのが、もったいなかった@。`:'〔が〕くれたチョコ、食べるのが、もったいなかった@。')+'\nぶどうくんは、「ふわふわの味がするぶど」って言ってた@。\n'+PU.n+'は、「1つぶで、空まで飛べそう'+PU.e+'！」って、ぴょんぴょんしてた@。',
  'メリが、「チョコも編み地も、作った人の気もちが入るめり」って教えてくれた@。\nだから、〔の〕編んだ物を見ると、あったかくなるんだ@。',
  'いつも、いっしょに編んでくれて、ありがとう@！\nみんな、〔が〕だいすき@！'].map(t=>mEnd(t,'p')),s:mEnd('ほっぺに、チョコがついてるって、メリに言われた@。どこ@？','p')});save()}

/* ---- 部屋の入り口。11日間は、メリも遊びに来て、上にかざりがならぶ ---- */
document.body.insertAdjacentHTML('beforeend','<button id="va" type="button" hidden><img alt="" width="150" height="130"><span></span></button><dialog id="vad" aria-label="バレンタインの部屋"><div></div></dialog>');
const vaB=$id('va'),vaD=$id('vad');let vaSeen='',vaT=0,vaPh='',vaBusy=false;
vaB.onclick=()=>vaOpen();
// 11日間の、部屋でのひとこと（play.js の talk から）。ほかの日は null
const VA_TALK={make:{meri:['チョコづくりは、1日1つめり。あわてなくて、いいめり。','「小さなハート」の編み図、編むモードに入れておいためり。','チョコをとかす時は、お湯の湯気で、ゆっくりめり。'],pocha:['チョコのにおいが、するぽちゃ〜！','ボウルをなめたら、メリに見つかったぽちゃ…。','ハートの箱、もうすぐいっぱいになるぽちゃ？'],kuma:['チョコのにおいで、おなかの、たいこが鳴る@♪','ぼくは、味見の係@。…まだ、よばれてない@。','どんぐりチョコも、作りたい@！'].map(t=>t.replaceAll('@',PU.e)),budou:['チョコの色の毛糸で、なにを編むぶど？','ぼくのふわふわに、チョコがくっついたぶど…。','あみあみの形のチョコも、作ってみたいぶど。']},
 day:{meri:['もらったチョコ、だいじに食べるめり。','ハートは、目を1つずつふやすと、できるめり。','「ありがとう」を言える日めり。'],pocha:['ハッピーバレンタインぽちゃ！','チョコ、あと1つだけ…。あと1つだけぽちゃ…！','〔に〕もらったチョコ、いちばんおいしいぽちゃ！'],kuma:['ハッピーバレンタイン@！ お祝いの歌、うたう@♪','チョコ、空を見ながら食べると、もっとおいしい@！','〔の〕チョコ、ほっぺが、とんでいきそう@！'].map(t=>t.replaceAll('@',PU.e)),budou:['チョコの箱、宝物にするぶど！','あまい物を食べると、ふわふわがふえるぶど。','ぽちゃまるのほっぺに、チョコがついてるぶど。']}};
const vaTalk=w=>{const n=vaNow();return!n||n.ph==='late'?null:VA_TALK[n.ph][w]};
function vaRoom(){const n=vaNow(),q=room.querySelector('.rm');vaPh=vaKey(n);vaB.hidden=!n;if(!n)return;
 const i=vaB.querySelector('img');if(!i.src)i.src=vaImg('icon');vaB.querySelector('span').textContent=n.ph==='make'?'チョコづくり':'バレンタイン';const nw=vaNew(n);vaB.classList.toggle('on',nw);if(edit)return;
 if(n.ph!=='late'){room.querySelectorAll('.pn:not(.lock)').forEach((p,k)=>p.insertAdjacentHTML('beforeend',`<img class="xm-l" ${k?'loading="lazy"':''} src="${vaImg('garland')}" alt="">`));
  if(!q.querySelector('.po.meri')){q.querySelector('.rm-in').insertAdjacentHTML('beforeend',`<div class="po meri"><p hidden></p>${chara('meri')}</div>`);xmWalk(true);q.querySelector('.po.meri canvas').addEventListener('click',()=>talk('meri'))}}
 // 1日に1回だけ、自動で開く。ほかのお知らせ、ドライブの記録、クリスマスとお正月の窓が終わるのを待ってから
 if(nw&&vaSeen!==vaPh){clearTimeout(vaT);const t0=Date.now(),go=()=>{if(page()!=='room'||edit)return;const x=xmNow(),y=nyNow();if(document.querySelector('dialog[open]')||popQ.length||document.hidden||x&&xmNew(x)&&xmSeen!==x.y+x.ph||y&&nyNew(y)&&nySeen!==nyKey(y)||conf().linked&&cState!=='ok'&&Date.now()-t0<9000){vaT=setTimeout(go,500);return}const m=vaNow();if(m&&vaNew(m)&&vaSeen!==vaKey(m))vaOpen()};vaT=setTimeout(go,1900)}}
// 開いたまま、0時をまたいだ時
setInterval(()=>{if(document.hidden||page()!=='room'||edit||vaKey(vaNow())===vaPh)return;if(vaD.open)return vaBusy||/late$/.test(vaSeen)?0:vaD.close();if(document.querySelector('dialog[open]'))return;roomPage();if(!S.vis[ymd()]){logD=ymd();calM=logD.slice(0,7);bonus();roomPage()}},10000);

/* ---- バレンタインの部屋（大きな窓） ---- */
function vaOpen(){const n=vaNow();if(!n||vaD.open)return;clearTimeout(vaT);vaSeen=vaKey(n);vaBusy=false;const ph=n.ph,D=ymd(),dd=+D.slice(8),sky=skyNow();
 vaD.firstElementChild.innerHTML=`<div class="xs"><div class="rm-in" data-t="${sky.t}"><div class="pn"><div class="bg" style="${roomBg()}"></div>${windowAt(30,27,sky)}</div></div><img class="ny-g" src="${vaImg('garland')}" alt=""><div class="xs-dk"></div><div class="va-c"><img src="${vaImg('dai')}" alt="チョコづくりの台" width="640" height="466"></div><div class="xs-g" hidden></div>
  <div class="xs-c">${['meri','pocha','budou','kuma'].map(w=>chara(w)).join('')}</div><button class="xs-x" data-x aria-label="へやにもどる">とじる</button></div><div class="xs-t" tabindex="-1" autofocus><div aria-live="polite"><small></small><p></p></div><div class="row"></div></div>`;
 const E=vaD.firstElementChild,X=E.querySelector('.xs'),q=s=>E.querySelector(s),cheer=()=>E.querySelectorAll('.xs-c .chara').forEach(hop),quick=still.matches;X.classList.add('xs-'+sky.t);if(sky.t==='night')X.classList.add('lit');
 const say1=(w,t)=>{const b=q('.xs-t>div');b.className=w;b.querySelector('small').textContent=NAME[w];b.querySelector('p').innerHTML=tail(t,w);const c=q(`.xs-c [data-who=${w}]`);if(c)hop(c)};
 const btns=(B,c='')=>{const r=q('.xs-t .row');r.className='row '+c;r.innerHTML=B.map(([t,,c],i)=>`<button data-b="${i}" class="${c||''}">${t}</button>`).join('');r.querySelectorAll('button').forEach(b=>b.onclick=()=>B[+b.dataset.b][1]())};
 // 1つずつのセリフ。[だれ, 文, ボタン, おした時にすること（終わったら go を呼ぶ）]
 const run=(L,then)=>{let at=0;const step=()=>{if(at>=L.length)return then();const[w,t,b,f]=L[at];say1(w,t);btns([[b||'つぎへ',()=>{if(vaBusy)return;const go=()=>{vaBusy=false;if(!vaD.open||!X.isConnected)return;at++;step()};if(f){vaBusy=true;f(go)}else go()},'go']])};step()};
 // まん中に出る札。おすと消える
 const card=(html,b,then,c='')=>{X.insertAdjacentHTML('beforeend',`<div class="xs-i ${c}">${html}</div>`);btns([[b,()=>{q('.xs-i').remove();then()},'go']])};
 const wait=(f,t)=>setTimeout(()=>{if(vaD.open&&X.isConnected)f();else vaBusy=false},quick?200:t);
 const close=()=>vaD.close(),K=['「小さなハート」を見る',()=>{S.pat='xheart';save();close();cur=null;location.hash='knit'},'go'],B0=['へやにもどる',close];
 E.querySelector('[data-x]').onclick=close;
 // チョコづくり。味 → 形 → まぜる → できあがり
 const boxCard=(b,then)=>card(vaBox(n.y),b,then,'va-in'),left=14-dd,made=()=>{const c=Object.keys(vaCh(n.y)).length;say1('meri',left>1?`14日になったら、箱をあけるの@。あと${left}日なの@。`:'あしたは、いよいよ14日なの@。みんなで、待っているの@。');btns([['箱を見る',()=>{say1('pocha',c>=dd-5?'毎日、作ってる@！ すごい@！':'あいている所は、みんなでうめておく@。だから、だいじょうぶ@！');boxCard('とじる',made)}],K])};
 const cook=(k,f)=>{vaBusy=true;btns([]);say1('budou','まぜまぜ、まぜまぜ…@！');q('.va-c').classList.add('go');wait(()=>{q('.va-c').classList.remove('go');if(ymd()!==D){vaBusy=false;return close()}S.flag[`va.ch.${D}.${k}.${f}`]=D;save();vaB.classList.remove('on');vaBusy=false;cheer();
   say1('pocha',['ハートの形、〔＊の|やさしい〕気もちみたい@！','きらきらの、お星さま@！','まんまる@！ ぶどうくんみたい@！','お花がさいた@！ 食べちゃうのが、もったいない@！','くまさんが、こっちを見てる@！','パキッて、いい音がしそう@！'][k]);
   card(vaPic([k,f],'big')+`<b>${VF[f]}の${VK[k][1]}チョコ</b>`,'箱に入れる',()=>{say1('budou','箱に、入れておいた@！');boxCard('できた！',made)})},1700)};
 const kata=f=>{say1('meri','つぎは、形をえらぶの@。');btns(VK.map(([,t],k)=>[vaPic([k,f])+t,()=>cook(k,f)]),'va-k')},aji=()=>{say1('meri','きょうのチョコは、どの味にするの@？');btns(VF.map((t,f)=>[vaPic([0,f])+t,()=>kata(f)]),'va-k')};
 // さいごのあいさつ。手紙がまだなら、手紙
 const END=()=>{const id=vaId();if(id&&!S.mopen[id]){say1('pocha','もう1つ、ある@！ みんなからの、お手紙@！');return btns([B0,['手紙を見る',()=>{const m=mRead(id);if(m){mailEnv(m);if(!mailD.open)mailD.showModal()}close()},'go']])}
  say1('meri',ph==='late'?'また、いっしょに編むの@。':'チョコみたいなハートを、毛糸でも編めるの@。編むモードで、待っているの@。');btns([B0,K])};
 // おかえし。すきな順にあける。あけた分から記録するので、とちゅうでとじても、のこりは、つぎにあけられる
 const boxes=()=>{const L=VG3.filter(g=>!S.own[g.id]),G=q('.xs-g');if(!L.length){vaMail(n.y);mailMark();X.classList.remove('gf');G.hidden=true;G.innerHTML='';return run([['meri','3つとも、〔の〕部屋にとどけておいたの@。バラとポストは「もようがえ」、ぼうしは「きせかえ」で、使えるの@。']],END)}
  if(G.hidden){G.hidden=false;X.classList.add('gf');G.innerHTML=VG3.map((g,i)=>`<button data-g="${i}" class="${S.own[g.id]?'ok':''}" aria-label="${NAME[g.who]}からのつつみ"><img src="${vaImg('gi-'+g.box)}" alt=""></button>`).join('')}
  say1('budou',L.length===3?'すきなふくろから、あけてみて@！':`あと${L.length}つ@。つぎは、どれにする@？`);btns([]);E.querySelectorAll('[data-g]').forEach(b=>{b.disabled=!!S.own[VG3[+b.dataset.g].id];b.onclick=()=>openBox(b)})};
 const openBox=b=>{if(vaBusy)return;vaBusy=true;const g=VG3[+b.dataset.g];E.querySelectorAll('[data-g]').forEach(x=>{x.disabled=true});S.own[g.id]=1;save();b.classList.add('go');
  wait(()=>{vaBusy=false;b.classList.remove('go');b.classList.add('ok');say1(g.who,g.t);cheer();card(`<img src="${pic(g.id)}" alt=""><b>${g.n}</b>`,'やったー！',boxes)},900)};
 const gifts=()=>vaGot()?END():run([['budou','みんなから、おかえしがある@！ 毛糸で編んだ、プレゼントのふくろ@！'],['kuma','リボンは、ぼくがむすんだ@！ ちょっと、まがった@。']],boxes);
 // 箱から1つえらんで、4人に1つずつあげる
 const give=()=>{const gone=[],R=[['meri','メリに、1つあげよう。箱のチョコをおしてね。',c=>`${VF[c[1]]}の${VK[c[0]][1]}チョコなの@！ うれしくて、せなかの針まで、ふわふわになったの@。`],['pocha','つぎは、ぽちゃまるに、どれをあげる？',c=>`わーい、${VK[c[0]][1]}のチョコ@！ ${['あまくて、とろける@！','いちごのにおいがする@！','ミルクたっぷり@！'][c[1]]}`],['budou','ぶどうくんには、どれにする？',c=>`${VK[c[0]][1]}のチョコ、ぼくに@？ ありがとう@！ だいじに、ちょっとずつ食べる@。`],['kuma',`さいごは、${PU.n}。どれがいいかな？`,c=>`${VK[c[0]][1]}のチョコ@！ ${['空まで、とんでいく味@！','ほっぺが、もっと赤くなる@！','雲みたいに、ふわっととける@！'][c[1]]}`]];
  const m=i=>vaCh(n.y)[i]||vaFill(n.y,i);
  const turn=k=>{const o=q('.va-in');if(o)o.remove();if(k>=R.length){S.flag['va.give.'+n.y]=D;save();vaB.classList.toggle('on',vaNew(n));cheer();return run([['pocha','のこりは、みんなで、なかよく食べる@！ 〔＊の|作った人の〕分も、ちゃんとある@！']],gifts)}
   const[w,t,f]=R[k],b=q('.xs-t>div');b.className='';b.querySelector('small').textContent='チョコをあげよう';b.querySelector('p').textContent=t;btns([]);
   X.insertAdjacentHTML('beforeend',`<div class="xs-i va-in">${vaBox(n.y,true,true,gone)}</div>`);E.querySelectorAll('[data-h]').forEach(h=>h.onclick=()=>{if(vaBusy)return;vaBusy=true;const i=+h.dataset.h;gone.push(i);h.classList.add('go');wait(()=>{vaBusy=false;q('.va-in').remove();say1(w,f(m(i)));const c=q(`.xs-c [data-who=${w}]`),B=c.parentNode;X.insertAdjacentHTML('beforeend',`<div class="va-h" style="left:${B.offsetLeft+c.offsetLeft+c.offsetWidth/2}px;bottom:${X.clientHeight-B.offsetTop-c.offsetTop}px">${vaPic(m(i))}</div>`);btns([['つぎへ',()=>{q('.va-h').remove();turn(k+1)},'go']])},650)})};
  turn(0)};
 if(ph==='make'){if(vaTook())made();
  else{const had=Object.keys(vaCh(n.y)).length;run(had?[[['pocha','きょうも、チョコづくりの時間@！'],['budou','エプロンをつけて、待ってた@！'],['kuma','チョコのにおいで、おひるねから、起きた@！']][dd%3]]:[['pocha',dd<13?'もうすぐ、バレンタイン@！ いっしょに、チョコを作ろう@！':'あしたは、バレンタイン@！ いっしょに、チョコを作ろう@！'],['meri','1日に1つ作って、ハートの箱に入れるの@。来られない日の分は、わたしたちが作っておくの@。']],aji)}}
 else if(ph==='late')run([['pocha','おかえり@！ バレンタインのおくりもの、ちゃんと、とってある@！']],boxes);
 else if(!vaGave(n.y)){const c=Object.keys(vaCh(n.y)).length;run([['pocha',dd===14?'ハッピーバレンタイン@！':'待ってた@！ ハッピーバレンタイン@！'],['meri',c>7?'箱が、いっぱいになったの@。ぜんぶ、〔が〕作ったチョコなの@！':c?`〔の〕チョコが${c}つと、わたしたちのチョコで、箱がいっぱいになったの@。`:'わたしたちで、チョコを作っておいたの@。〔から、〕みんなにくばってほしいの@。','箱をあける']],give)}
 else gifts();
 vaD.showModal()}
vaD.addEventListener('close',()=>{vaBusy=false;vaD.firstElementChild.innerHTML='';const n=vaNow();if(n&&n.ph!=='make'&&vaGave(n.y)&&vaGot())vaMail(n.y);mailMark();if(!mailD.open)checkBadges();if(page()==='room'&&!edit){roomPage();if(!S.vis[ymd()]){logD=ymd();calM=logD.slice(0,7);bonus();roomPage()}}setTimeout(nextPop,120)});
