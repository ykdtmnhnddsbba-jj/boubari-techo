/* 手紙での、よび名。「きみへ」の所と、文の中の自然な所だけを、決めた名前にかえる。app.js の前に読みこむ
   ・置く所は S.wear['me.call']。きせかえと同じ入れ物なので、2台で変えたら新しい方になり、前の版のタブや端末と合わせても消えない。
     項目がない＝まだ決めていない（手紙の下で、さそう）。''＝「きみ」のままでいい（もう、さそわない）
   ・手紙の記録には、名前を書かない（「きみ」のまま残す）。読む時（mRead）にかえるので、前にとどいた手紙も、名前を変えたあとの手紙も、いまの名前になる
   ・名前は、端末と、本人のGoogleドライブの記録だけに置く。おさそい通知など、外には送らない。画面に出す時は esc() を通す */
const CALL='me.call',CALL_MAX=10;
// 改行、目に見えない文字、向きを変える文字はとる。重ねる記号は1つまで（けい線からはみ出さないように）
const callClean=t=>[...String(t).normalize('NFC').replace(/[\p{C}\p{Z}]+/gu,' ').replace(/([\p{Mn}\p{Me}])[\p{Mn}\p{Me}]+/gu,'$1').trim()].slice(0,CALL_MAX).join('').trim();
const callName=()=>{const v=S.wear&&S.wear[CALL];return typeof v==='string'?callClean(v):''};
const callAsk=()=>!(S.wear&&CALL in S.wear);
function callSave(t){S.wear[CALL]=callClean(t);save();callDraw()}

// 手紙1通（mShow のあと）に、名前を入れる。文の中は、2か所の文まで（しつこくならないように）。1つの段落では、さいしょの文だけ。
// 「きみの模様」などの「」の中と、「しんせきみたい」のような、ちがうことばは、さわらない
function callIn(m,n=callName()){
 if(!n)return m;let left=2;
 const f=t=>{t=String(t);if(!left)return t;
  // 「さいしょの字は「き」。きみの「き」」の文は、名前のさいしょの字に
  const z=t.replace(/(さいしょの字は「)き(」[^「」]{0,4}?)きみの「き」/,(_,a,b)=>a+[...n][0]+b+n+'の「'+[...n][0]+'」');if(z!==t){left--;return z}
  let q=0,o='',hit=0;
  for(let i=0;i<t.length;i++){const c=t[i];if(c==='「')q++;else if(c==='」')q=Math.max(0,q-1);
   if(!q&&t.startsWith('きみ',i)&&t[i-1]!=='せ'&&t[i-1]!=='す'&&!t.startsWith('たい',i+2)){o+=n;hit=1;i++;continue}
   o+=c;if(hit&&!q&&/[。！？♪\n]|\p{Extended_Pictographic}/u.test(String.fromCodePoint(t.codePointAt(i)))){o+=t.slice(i+1);break}}
  if(hit)left--;return o};
 // 絵文字は2文字分のことがあるので、上の o+=c と slice で、そのままつながる
 return{...m,t:String(m.t).replace(new RegExp(`きみへ(?=(?:${Object.values(END).join('|')})?$)`),()=>n+'へ'),p:m.p.map(f),...(m.s?{s:f(m.s)}:{})}}

/* ---- 決める画面。手紙ばこ、手紙の下、「きろく」から開く ---- */
function callForm(back){const now=callName();
 mView('m-re m-call',`<h2>なんて呼んでほしい？</h2><p class="m-lead">お手紙の「きみへ」を、よび名にかえるよ</p><label class="m-ta"><b>よび名</b><input type="text" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="done" placeholder="もこちゃん"><small></small></label><p class="m-pv" aria-live="polite"></p><div class="row m-b"><button data-b>もどる</button><button class="go" data-ok>これにする</button></div>${now||callAsk()?'<div class="row m-b2"><button data-no>「きみ」のままでいい</button></div>':''}<p class="m-nt">ほんとうの名前じゃなくて、あだ名でもいいよ。入れた文字のまま呼ぶから、「ちゃん」や「さん」をつけてほしいときは、それも入れてね。いつでも、かえられるよ。<br>よび名は、このスマホの記録に入るよ。Googleドライブにつないでいると、自分のドライブにも保存されるよ。ほかの人には見えないよ。</p>`);
 const i=mBox.querySelector('input'),ok=mBox.querySelector('[data-ok]'),up=()=>{const v=callClean(i.value),k=[...i.value.trim()].length;mBox.querySelector('.m-ta small').textContent=k>CALL_MAX?`${CALL_MAX}文字までだよ`:`あと${CALL_MAX-k}文字`;mBox.querySelector('.m-pv').textContent=`${v||'きみ'}へ`;ok.disabled=!v||k>CALL_MAX};
 i.value=now;i.oninput=up;up();mBox.querySelector('[data-b]').onclick=back;
 const done=t=>{callSave(t);back()};ok.onclick=()=>done(i.value);i.onkeydown=e=>{if(e.key==='Enter'&&!e.isComposing&&!ok.disabled){e.preventDefault();done(i.value)}};
 const no=mBox.querySelector('[data-no]');if(no)no.onclick=()=>done('')}
// 手紙ばこの上
const callBar=()=>{const n=callName();return`<button class="m-cb" data-call><span>お手紙でのよび名</span><b>${n?esc(n):'きみ'}</b><small>${n?'かえる':'きめる'}</small></button>`};
// 手紙の下。まだ決めていない時だけ
const callBox=m=>callAsk()?`<div class="m-my m-ask"><p>${NAME[MW[m.w]]}が、よび名を知りたいみたい。<br>なんて呼んでほしい？</p><button class="m-w" data-call>よび名をきめる</button></div>`:'';
const callBind=back=>mBox.querySelectorAll('[data-call]').forEach(b=>b.onclick=()=>callForm(back));
// 「きろく」のカード（play.js の logPage）
function callCard(){const n=callName();return`<section class="os" id="call-c"><span class="os-p"><img src="img/mail/post.webp?v=1" alt=""></span><div><h3>お手紙でのよび名</h3><p>${n?`いまは「<b class="call-n">${esc(n)}</b>」って呼んでいるよ。`:'きめると、お手紙で「きみ」のかわりに呼んでもらえるよ。あだ名でもいいよ。'}</p></div><button id="call-b" type="button">${n?'かえる':'きめる'}</button></section>`}
function callCardBind(){const b=document.getElementById('call-b');if(b)b.onclick=()=>{callForm(()=>mailD.close());if(!mailD.open)mailD.showModal()}}
function callDraw(){const c=document.getElementById('call-c');if(c){c.outerHTML=callCard();callCardBind()}}
