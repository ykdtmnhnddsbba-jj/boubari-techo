/* 娘の呼び方。お話（say）、部屋のおしゃべり（talk）、手紙（mRead）で、決めた「よび名」で呼ぶ。app.js の前に読みこむ
   ・文の中には、名前のかわりに〔 〕を書く。よび名を決めていない時は、| の右（なければ、なにもなし）になるので、どちらでも自然な文にする
       〔の〕編む音    … もりの編む音 ／ 編む音
       〔＊の|その〕手 … もりの手 ／ その手        （＊＝よび名。☆＝よび名の、さいしょの字）
     「きみ」「あなた」とは呼ばない。セリフと手紙のほか（見出し、問題、表、注意書き）は、名前を入れずに「自分の」などで書く
   ・置く所は S.wear['me.call']。きせかえと同じ入れ物なので、2台で変えたら新しい方になり、前の版のタブや端末と合わせても消えない。
     項目がない＝まだ決めていない（手紙の下で、さそう）。''＝よび名なしでいい（もう、さそわない）
   ・手紙の記録には、名前を書かない（〔 〕のまま残す）。読む時にかえるので、前にとどいた手紙も、いまの名前になる
   ・名前は、端末と、本人のGoogleドライブの記録だけに置く。おさそい通知など、外には送らない。画面に出す時は esc() を通す */
const CALL='me.call',CALL_MAX=10;
// 改行、目に見えない文字、向きを変える文字はとる。重ねる記号は1つまで（けい線からはみ出さないように）
const callClean=t=>[...String(t).normalize('NFC').replace(/[\p{C}\p{Z}]+/gu,' ').replace(/([\p{Mn}\p{Me}])[\p{Mn}\p{Me}]+/gu,'$1').trim()].slice(0,CALL_MAX).join('').trim();
const callName=()=>{const v=S.wear&&S.wear[CALL];return typeof v==='string'?callClean(v):''};
const callAsk=()=>!(S.wear&&CALL in S.wear);
function callSave(t){S.wear[CALL]=callClean(t);save();callDraw()}

// 〔 〕を、名前にかえる。HTML に入れる時は yobuH
const callPut=(x,n)=>{const[a,b='']=x.split('|');return!n?b:/[＊☆]/.test(a)?a.replace(/[＊☆]/g,c=>c==='＊'?n:[...n][0]):n+a},CALL_RE=/〔([^〔〕]*)〕/g;
const yobu=(t,n=callName())=>String(t).replace(CALL_RE,(_,x)=>callPut(x,n));
const yobuH=t=>{const n=callName();return String(t).replace(CALL_RE,(_,x)=>esc(callPut(x,n)))};

// 2026年12月30日より前にとどいた手紙は、記録の中が「きみ」のまま。読む時に、〔 〕の文に直す（記録は書きかえない）。
// 上から順に、合う所を直す。「」の中は、ここにある言い方だけ。さいごに、のこった「きみの」「きみが」などを直す
const CALL_OLD=[
 ['^きみへ','〔＊|森のお友だち〕へ'],
 ['森のともだち、きみへ','〔森のともだち、＊|森のともだち〕へ'],
 ['編み物なかまの、きみへ','〔編み物なかまの、＊|編み物なかま〕へ'],
 ['毛糸なかまの、きみへ','〔毛糸なかまの、＊|毛糸なかま〕へ'],
 ['きみへ(?!」)','〔＊|お友だち〕へ'],
 ['きみの模様」','わたしの模様」'],
 ['きみの編み図」','わたしの編み図」'],
 ['さいしょの字は「き」','さいしょの字は「〔☆|あ〕」'],
 ['きみの「き」','〔＊の|あみ図の森の〕「〔☆|あ〕」'],
 ['きみの手から生','〔＊の|その〕手から生'],
 ['きのうのきみに、','きのうの〔＊|がんばり〕に、'],
 ['すいすい編むきみが','すいすい編む〔＊|すがた〕が'],
 ['ずっと、きみのもの','ずっと、〔＊|自分〕のもの'],
 ['そういうきみを','そういう〔＊|ところ〕を'],
 ['部屋できみを見つけて','部屋で〔＊の|〕すがたを見つけて'],
 ['でも、きみにも、','でも、〔＊にも、|だれにでも、〕'],
 ['きみのぶんのお茶も','〔＊のぶんの|もう1人ぶんの〕お茶も'],
 ['きみのことを、ずっと考えて','〔＊|また会える日〕のことを、ずっと考えて'],
 ['きみのところにも?、','〔＊の|みんなの〕ところに、'],
 ['「きみと、もっと','「〔＊と|いっしょに〕、もっと'],
 ['きょうのきみも、','〔きょうの＊も|きょうも〕、'],
 ['きみのペース','〔＊|自分〕のペース'],
 ['先週のきみを、まるごと','先週の〔＊|がんばり〕を、まるごと'],
 ['きみのことが、たくさん','〔＊の|がんばった〕ことが、たくさん'],
 ['今週のきみにも','今週の〔＊|毎日〕にも'],
 ['森はきみの味方','森は〔＊の|いつも〕味方'],
 ['きょうのきみに、','〔きょうの＊に|きょうも〕、'],
 ['きみの1日が','〔＊の|きょうの〕1日が'],
 ['だん編んだきみに','だん編んだ〔＊に|しるしに〕'],
 ['どの段も、きみの作品','どの段も、〔＊の|だいじな〕作品'],
 ['きみの中で','〔＊の|頭の〕中で'],
 ['おやすみの日のきみも','おやすみの日〔の＊も|も〕'],
 ['ノートに、きみのこと','ノートに、〔＊の|編んだ日の〕こと'],
 ['きみだってわかった','〔＊だって|だれか、ちゃんと〕わかった'],
 ['きみににている','〔＊に|だれかに〕にている'],
 ['きみのおかげで、','〔＊の|がんばりの〕おかげで、'],
 ['きみの編み図を見て','〔＊の|あの〕編み図を見て'],
 ['きみの図を、何度','〔＊の|あの〕図を、何度'],
 ['きみがかいて、きみが編んだ','〔＊がかいて、＊が|自分でかいて、自分で〕編んだ'],
 ['見ても、きみの作品','見ても、〔＊の|世界に1つの〕作品'],
 ['ページに、きみの図','ページに、〔＊の|すてきな〕図'],
 ['きみの分の四角','〔＊の分の|まだなにも編んでいない〕四角'],
 ['きみあての','〔＊|この部屋〕あての'],
 ['森は、きみが編む','森は、〔＊が|自分で〕編む'],
 ['きみの森は、','〔＊の|これから編む〕森は、'],
 ['きみの編み図を、','〔＊の|あの〕編み図を、'],
 ['きみの模様([をに])','〔＊の|あの〕模様$1'],
 ['きみと、ぽちゃまると、メリと、4人で','〔＊と、ぽちゃまると、メリと、4人で|ぽちゃまると、メリと、みんなで〕'],
 ['先週のきみの、','先週〔の＊の、|の〕'],
 ['先週のきみを、7','先週の〔＊|7日間〕を、7'],
 ['先週のきみは、','先週〔の＊は|は〕、'],
 ['ぜんぶが、先週のきみ','ぜんぶが、先週の〔＊|たからもの〕'],
 ['先週のきみと、','先週の〔＊|自分〕と、'],
 ['今週のきみに、','今週の〔＊|自分〕に、'],
 ['きみがわらうと','〔が〕わらってくれると'],
 ['がんばるきみも、ひと休みするきみも','がんばる〔＊|日〕も、ひと休みする〔＊|日〕も'],
 ['きみの所まで','〔＊の|お部屋の〕所まで'],
 ['きみのことばで','〔＊の|自分の〕ことばで'],
 ['きみのことばを','〔＊の|その〕ことばを'],
 ['きみのことばは','〔＊の|あの〕ことばは'],
 ['きみのことを、ずっとおうえん','〔を、〕ずっとおうえん'],
 ['も、もう、きみの物','も、もう、〔＊|自分〕の物'],
 ['雲に、きみの顔','雲に、〔＊の|お友だちの〕顔'],
 ['きみのいる所も','〔＊のいる所|この部屋〕も'],
 ['あと、きみが元気','あと、〔＊が|みんなが〕元気'],
 ['きみがいてくれて、よかった','〔が〕いてくれて、よかった'],
 ['きみに、うたいたい','〔に〕うたいたい'],
 ['「きみの1目','「〔の〕1目'],
].map(([a,b])=>[new RegExp(a,'g'),b]);
function callOld(t){t=String(t);if(!t.includes('きみ'))return t;for(const[a,b]of CALL_OLD)t=t.replace(a,b);let q=0;
 // 「」と〔 〕の外の「きみ」。「しんせきみたい」のような、ちがうことばは、さわらない
 return t.replace(/[「〔]|[」〕]|きみ(?!どり|たい|つ)(からの|から、|なら、|にも(?!ら)|[のがはもをにと]、?)?/g,(m,p,i)=>'「〔'.includes(m)?(q++,m):'」〕'.includes(m)?(q=Math.max(0,q-1),m):q||/[せす]/.test(t[i-1]||'')?m:p?`〔${p}〕`:'〔＊|お友だち〕')}
// 手紙1通（mShow のあと）に、名前を入れる。文の中は、2か所の文まで（しつこくならないように）。1つの段落では、さいしょの文だけ。のこりは、名前なしの文になる
function callIn(m,n=callName()){let left=2;
 const f=t=>{t=callOld(t);const i=t.indexOf('〔');if(i<0)return t;if(!n||!left)return yobu(t,'');left--;if(t.includes('☆'))return yobu(t,n);
  let q=0,j=i;for(;j<t.length;j++){const c=t[j];if(c==='「')q++;else if(c==='」')q=Math.max(0,q-1);else if(q<=0&&/[。！？♪\n]|\p{Extended_Pictographic}/u.test(String.fromCodePoint(t.codePointAt(j))))break}
  return yobu(t.slice(0,j),n)+yobu(t.slice(j),'')};
 return{...m,t:yobu(callOld(m.t),n),p:m.p.map(f),...(m.s?{s:f(m.s)}:{})}}

/* ---- 決める画面。手紙ばこ、手紙の下、「きろく」から開く ---- */
function callForm(back){const now=callName();
 mView('m-re m-call',`<h2>なんて呼んでほしい？</h2><p class="m-lead">お話や、お手紙で、その名前で呼ぶよ</p><label class="m-ta"><b>よび名</b><input type="text" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="done" placeholder="もこちゃん"><small></small></label><p class="m-pv" aria-live="polite"></p><div class="row m-b"><button data-b>もどる</button><button class="go" data-ok>これにする</button></div>${now||callAsk()?'<div class="row m-b2"><button data-no>よび名は、なしでいい</button></div>':''}<p class="m-nt">ほんとうの名前じゃなくて、あだ名でもいいよ。入れた文字のまま呼ぶから、「ちゃん」や「さん」をつけてほしいときは、それも入れてね。いつでも、かえられるよ。<br>よび名は、このスマホの記録に入るよ。Googleドライブにつないでいると、自分のドライブにも保存されるよ。ほかの人には見えないよ。</p>`);
 const i=mBox.querySelector('input'),ok=mBox.querySelector('[data-ok]'),up=()=>{const v=callClean(i.value),k=[...i.value.trim()].length;mBox.querySelector('.m-ta small').textContent=k>CALL_MAX?`${CALL_MAX}文字までだよ`:`あと${CALL_MAX-k}文字`;mBox.querySelector('.m-pv').textContent=`${v||'森のお友だち'}へ`;ok.disabled=!v||k>CALL_MAX};
 i.value=now;i.oninput=up;up();mBox.querySelector('[data-b]').onclick=back;
 const done=t=>{callSave(t);back()};ok.onclick=()=>done(i.value);i.onkeydown=e=>{if(e.key==='Enter'&&!e.isComposing&&!ok.disabled){e.preventDefault();done(i.value)}};
 const no=mBox.querySelector('[data-no]');if(no)no.onclick=()=>done('')}
// 手紙ばこの上
const callBar=()=>{const n=callName();return`<button class="m-cb" data-call><span>みんなが呼ぶ、よび名</span><b>${n?esc(n):'なし'}</b><small>${n?'かえる':'きめる'}</small></button>`};
// 手紙の下。まだ決めていない時だけ
const callBox=m=>callAsk()?`<div class="m-my m-ask"><p>${NAME[MW[m.w]]}が、よび名を知りたいみたい。<br>なんて呼んでほしい？</p><button class="m-w" data-call>よび名をきめる</button></div>`:'';
const callBind=back=>mBox.querySelectorAll('[data-call]').forEach(b=>b.onclick=()=>callForm(back));
// 「きろく」のカード（play.js の logPage）
function callCard(){const n=callName();return`<section class="os" id="call-c"><span class="os-p"><img src="img/mail/post.webp?v=1" alt=""></span><div><h3>みんなが呼ぶ、よび名</h3><p>${n?`お話でも、お手紙でも「<b class="call-n">${esc(n)}</b>」って呼んでいるよ。`:'きめると、お話や、お手紙で、その名前で呼んでもらえるよ。あだ名でもいいよ。'}</p></div><button id="call-b" type="button">${n?'かえる':'きめる'}</button></section>`}
function callCardBind(){const b=document.getElementById('call-b');if(b)b.onclick=()=>{callForm(()=>mailD.close());if(!mailD.open)mailD.showModal()}}
function callDraw(){const c=document.getElementById('call-c');if(c){c.outerHTML=callCard();callCardBind()}}
