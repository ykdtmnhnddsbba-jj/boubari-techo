/* 森の音楽（BGM）。曲は bgm/ の5つ。どれも tools/bgm/make.py で作ったオリジナル
   ・はじめはオフ。右上の「音楽」をおすと流れる。オンかオフかは、その端末の amizu.bgm に置き、記録（amizu.v1）には入れない
   ・曲のファイルは、流す時にはじめて読む（オフの人は、1つも読まない）
   ・ブラウザは、画面をさわる前に音を出せない。オンの人がつぎに開いた時は、はじめに画面をさわった時から流れる
   ・画面がかくれたら止まり、もどったら続きから。電話やほかのアプリの音で止められた時は、かってに流し直さない
   ・画面をうつっても、曲は切らない。つぎの曲を、その時の画面と、日づけと、時刻でえらぶ。レッスンと編むモードでは、音を小さくする
   app.js の後に読みこむ */
const BGM_K='amizu.bgm',BGM_V=1,BGM_GAP=2500,BGM_N={sanpo:'もりのさんぽ',hitome:'ひと目ずつ',hoshi:'ほしの毛糸',tree:'ツリーのあかり',hatsuhi:'はつひので'};
let bgOn=(()=>{try{return localStorage.getItem(BGM_K)}catch(e){return null}})(),bgA=null,bgHeld=false,bgGapT=0,bgFadeT=0,bgLast='';      // bgOn: null（まださわっていない）'1' '0'
const bgB=document.getElementById('bgm'),bgStudy=()=>['lesson','knit'].includes(page()),bgVol=()=>bgStudy()?.35:.6;
// いまの場面の曲。前のほうから、かわりばんこに流す
function bgList(d=new Date()){const q=(d.getMonth()+1)*100+d.getDate(),h=d.getHours(),n=h<5||h>=18?'hoshi':'sanpo';
 if(q===1224||q===1225)return['tree',bgStudy()?'hitome':n];
 if(q===1231&&h>=17||q>100&&q<104)return['hatsuhi',bgStudy()?'hitome':n];
 return bgStudy()?['hitome',n]:[n,'hitome']}
const bgNext=()=>{const L=bgList();return L[(L.indexOf(bgLast)+1)%L.length]};
function bgDraw(){const on=bgOn==='1'&&!bgHeld;bgB.className=bgOn===null?'new':on?'on':'';bgB.setAttribute('aria-pressed',on);bgB.querySelector('b').textContent=on?'オン':'オフ'}
// 音の大きさを、なめらかにかえる。おわったら then
function bgFade(to,ms,then){clearInterval(bgFadeT);const a=bgA,from=a.volume,t0=performance.now();bgFadeT=setInterval(()=>{const k=Math.min(1,(performance.now()-t0)/ms);a.volume=from+(to-from)*k;if(k===1){clearInterval(bgFadeT);then&&then()}},40)}
const bgWant=()=>bgOn==='1'&&!bgHeld&&!document.hidden;
function bgPlay(){if(!bgWant())return;clearTimeout(bgGapT);
 if(!bgA){bgA=new Audio();bgA.preload='none';
  bgA.addEventListener('ended',()=>{bgA.removeAttribute('src');bgGapT=setTimeout(bgPlay,BGM_GAP)});
  // ほかのアプリや、イヤホンや、通知のボタンで止められた時。自分で止めた時は、先に bgWant() が false になっている
  bgA.addEventListener('pause',()=>{if(bgWant()&&!bgA.ended){bgHeld=true;bgDraw()}});
  bgA.addEventListener('play',()=>{if(bgHeld){bgHeld=false;bgDraw()}})}
 if(!bgA.hasAttribute('src')){bgLast=bgNext();bgA.src=`bgm/${bgLast}.mp3?v=${BGM_V}`;
  if('mediaSession'in navigator&&window.MediaMetadata)navigator.mediaSession.metadata=new MediaMetadata({title:BGM_N[bgLast],artist:'あみ図の森',artwork:[{src:'img/icon-192.png?v=3',sizes:'192x192',type:'image/png'}]})}
 if(bgA.paused)bgA.volume=0;
 bgA.play().then(()=>{if(bgWant())bgFade(bgVol(),900);else bgA.pause()},e=>{
  if(e.name==='NotAllowedError')return bgWait();                       // まださわっていない。つぎにさわった時に
  if(e.name!=='AbortError'){bgA.removeAttribute('src');bgHeld=true;bgDraw()}})}      // 電波がない時など。もう一度おすと、やり直す
function bgStop(ms){clearTimeout(bgGapT);if(!bgA||bgA.paused)return;ms?bgFade(0,ms,()=>{if(!bgWant())bgA.pause()}):(clearInterval(bgFadeT),bgA.pause())}
// はじめに画面をさわった時に流す。音楽ボタンそのものは、下の click にまかせる
let bgW=false;function bgWait(){if(bgW)return;bgW=true;const f=e=>{if(bgB.contains(e.target))return;for(const n of['click','keydown'])removeEventListener(n,f,true);bgW=false;bgPlay()};for(const n of['click','keydown'])addEventListener(n,f,true)}
bgB.onclick=()=>{const was=bgOn==='1'&&!bgHeld;bgHeld=false;bgOn=was?'0':'1';try{localStorage.setItem(BGM_K,bgOn)}catch(e){}bgDraw();was?bgStop(500):bgPlay()};
document.addEventListener('visibilitychange',()=>{if(document.hidden)bgStop();else bgPlay()});addEventListener('pagehide',()=>bgStop());
addEventListener('hashchange',()=>{if(bgA&&!bgA.paused&&bgWant())bgFade(bgVol(),700)});
bgDraw();if(bgOn==='1')bgWait();
