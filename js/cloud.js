/* 記録を Google ドライブに保存する。ログインと読み書きは、手帖共通の ../portal/lib/techo-google.js
   ・ドライブを読めないときは、書かない（ほかの端末の記録を消さないため）
   ・2つの記録は mergeS で合わせる。クリアしたレッスンと編めた模様は、どちらかにあれば残す
   ・つないだかどうかは localStorage の amizu.cloud に置く。記録には入れない */
const CLIENT_ID='568813131190-9pb3hf0f3g3rbiglkq4nbk88g4eltk9p.apps.googleusercontent.com';   // 手帖共通。公開されても安全
const DRIVE_NAME='boubari-progress.json',CK='amizu.cloud';
const conf=()=>{try{return JSON.parse(localStorage.getItem(CK))||{}}catch(e){return{}}},setConf=o=>{try{localStorage.setItem(CK,JSON.stringify(Object.assign(conf(),o)))}catch(e){}};
const GA=window.TechoGoogle?TechoGoogle.create({site:'boubari',clientId:()=>CLIENT_ID}):null;
let cloudMsg=GA?GA.message():'',cState=conf().linked?'need':'off',syncing=false,again=false,syncT=0;

/* ---- 記録の形と、合わせ方 ---- */
// どちらかにあれば残す: les done（クリア） vis（来た日） own（交換した小物） seen（実績とトロフィー。値はとった日） find（日 → ひろった物） talk（おしゃべりを見た日） flag（ひみつの実績の目じるし） mail mopen（手紙と、開けた日。mail は「書いた時刻|中身」なので、早く書かれた方が残る。お返事も mail の中。mail-re.js）
// 場所ごとに新しい方: at row（つづき） log time（日|作品|端末 → 段数・分） pj（作品。消した物は del:1 の印だけ残る） slot deco（部屋） wear（きせかえ。人.場所 → 小物）
const ANY=['les','done','vis','own','seen','find','talk','flag','mail','mopen'],NEW=['at','row','log','time','pj','slot','deco','wear','hall'];
const blank=()=>({v:2,les:{},at:{},pat:'mery',row:{},done:{},u:{},vis:{},own:{},seen:{},find:{},talk:{},flag:{},mail:{},mopen:{},log:{},time:{},pj:{},slot:{},deco:{},wear:{},hall:{}});
const flat=s=>{const o={pat:s.pat};for(const k of NEW)for(const i in s[k])o[k+'.'+i]=s[k][i];return o};
// 自分でかいた図 mine（{t:時刻, g:120文字}。8章）。形が正しい物の中から、新しくかいた方。どちらから合わせても同じになる
const okMine=m=>m&&typeof m==='object'&&Number.isSafeInteger(m.t)&&typeof m.g==='string'&&/^[kp]{120}$/.test(m.g)?m:null;
const newMine=(a,b)=>{a=okMine(a);b=okMine(b);return!a||!b?a||b:a.t!==b.t?(a.t>b.t?a:b):a.g>b.g?a:b};
// きょうの1問 quiz（日 → 種類.まちがえたか）。日ごとに1つ。両方にある日は、文字の小さい方（どちらから合わせても同じ）。1つもなければ作らない
const okQuiz=q=>q&&typeof q==='object'&&!Array.isArray(q)?Object.entries(q).filter(([d,v])=>/^\d{4}-\d\d-\d\d$/.test(d)&&typeof v==='string'&&/^[a-z]{1,12}\.[01]$/.test(v)):[];
const newQuiz=(a,b)=>{const o={};for(const[d,v]of[...okQuiz(a),...okQuiz(b)].sort((x,y)=>x[0]<y[0]?-1:x[0]>y[0]?1:0))if(!(d in o)||v<o[d])o[d]=v;return Object.keys(o).length?o:null};
// あみ図の森にいた時間 play（'日|端末' → [秒…]。stay.js）。どちらの端末の分も残し、同じ所は大きい方（ふえるだけの数なので）。1つもなければ作らない
const okPlay=p=>p&&typeof p==='object'&&!Array.isArray(p)?Object.entries(p).filter(([k,v])=>/^\d{4}-\d\d-\d\d\|\w{1,12}$/.test(k)&&Array.isArray(v)&&v.length&&v.length<20&&v.every(n=>Number.isSafeInteger(n)&&n>=0)):[];
const newPlay=(a,b)=>{const o={};for(const[k,v]of[...okPlay(a),...okPlay(b)].sort((x,y)=>x[0]<y[0]?-1:x[0]>y[0]?1:0)){const w=o[k]||[];o[k]=Array.from({length:Math.max(v.length,w.length)},(_,i)=>Math.max(v[i]||0,w[i]||0))}return Object.keys(o).length?o:null};
// 変わった所に、変えた時刻をつける（どちらの端末が新しいかを、場所ごとにくらべるため）
function stamp(s,old,now=Date.now()){const a=flat(s),b=flat(old);for(const k in a)if(JSON.stringify(a[k])!==JSON.stringify(b[k]))s.u[k]=Math.max(now,(s.u[k]||0)+1)}      // 時計がずれていても、いま直した方が新しくなるように
function mergeS(L,R){
 const out=blank(),lu=L.u||{},ru=R.u||{},a=flat({...blank(),...L}),b=flat({...blank(),...R});
 for(const s of[R,L])for(const k in s)if(!(k in out))out[k]=s[k];          // 知らない項目（新しい版のもの）は、消さずに残す
 {const m=newMine(L.mine,R.mine);if(m)out.mine=m}
 {const q=newQuiz(L.quiz,R.quiz);if(q)out.quiz=q;else delete out.quiz}
 {const p=newPlay(L.play,R.play);if(p)out.play=p;else delete out.play}
 for(const k of ANY)for(const s of[R,L])for(const i in s[k]||{})if(s[k][i]){const o=out[k][i],n=s[k][i];out[k][i]=typeof o!=='string'?n:typeof n!=='string'?o:o<n?o:n}   // 日づけは、早い方
 for(const k of new Set([...Object.keys(a),...Object.keys(b)])){
  const tl=lu[k]||0,tr=ru[k]||0;let v;
  if(!(k in b))v=a[k];else if(!(k in a))v=b[k];else if(tl!==tr)v=tl>tr?a[k]:b[k];else v=k==='pat'?a[k]:typeof a[k]==='number'&&typeof b[k]==='number'?Math.max(a[k],b[k]):JSON.stringify(a[k])>JSON.stringify(b[k])?a[k]:b[k];
  if(k==='pat')out.pat=v;else{const i=k.indexOf('.');out[k.slice(0,i)][k.slice(i+1)]=v}
  if(tl||tr)out.u[k]=Math.max(tl,tr)}
 // 消した作品（del）は、もう片方があとから直していても、消したまま
 for(const i in out.pj)if(!out.pj[i].del){const d=[L,R].map(s=>(s.pj||{})[i]).find(p=>p&&p.del);if(d)out.pj[i]=d}
 return out}

/* ---- 同期 ---- */
const LABEL={off:'未接続',need:'つなぎ直す',ok:'接続ずみ',dirty:'保存まち',busy:'保存中…',bad:'エラー'};
function setSync(s){cState=s;if(GA)GA.note(s);const c=document.getElementById('cloud');c.className=s;c.querySelector('b').textContent=LABEL[s];if(cloudDlg.open)cloudPanel()}
async function driveSync(asked){
 if(syncing)return false;syncing=true;again=false;setSync('busy');
 try{
  if(!GA)throw new Error('つなぐための部品を読みこめなかったよ。電波のいい所で、ページを開き直してね。');
  if(!await GA.ensure(asked)){
   if(navigator.onLine===false)throw new Error('いまは電波がないみたい。記録はこの端末に残っているよ。');
   if(asked){setConf({pending:true});await GA.redirect(conf().linked?'':'select_account')}
   const e=new Error('');e.login=true;throw e}
  const before=JSON.stringify(S);
  const id=await GA.syncFile(DRIVE_NAME,conf().file||null,R=>{
   if(typeof R!=='object'||Array.isArray(R)||(Object.keys(R).length&&(!(R.v===1||R.v===2)||typeof R.les!=='object')))throw new Error('ドライブの記録が、読めない形になっているよ。消さないように、保存を止めたよ。');
   keep(mergeS(S,R))},()=>JSON.stringify(S,null,1));
  setConf({linked:true,pending:false,file:id,last:Date.now()});setSync(again?'dirty':'ok');
  if(JSON.stringify(S)!==before)refresh();
  return true
 }catch(e){
  if(e.forget)setConf({file:null});
  const s=!conf().linked?'off':e.login||e.status||e instanceof TypeError?(GA?GA.failState(e):'bad'):navigator.onLine===false?'dirty':'bad';
  if(!e.login)cloudMsg=e.status===403?'Googleドライブに入れなかったよ。おうちの人に、Googleの許可を見てもらってね。':e.status||e instanceof TypeError?'いまは保存できなかったよ。記録はこの端末に残っているよ。':e.message;
  setSync(s);console.warn(e);return false
 }finally{syncing=false;if(again)later()}}
function later(){clearTimeout(syncT);syncT=setTimeout(()=>driveSync(false),2500)}
// app.js の save() から呼ばれる
function cloudSaved(){if(!conf().linked)return;if(syncing){again=true;return}setSync('dirty');later()}
const watch=()=>GA&&GA.boot(()=>!!conf().linked,()=>driveSync(false));

/* ---- つなぐ画面 ---- */
const cloudDlg=document.getElementById('cloud-dlg');
function cloudPanel(){const c=conf(),d=cloudDlg.querySelector('div'),who=c.linked&&localStorage.getItem('techo_gauth_hint');
 d.innerHTML=`<h2>記録をGoogleドライブに保存</h2><p class="out" role="status"></p><p>${c.linked?'レッスン、編んだ記録、部屋の小物が、自動で保存されるよ。':'つなぐと、スマホを変えても、つづきから学べるよ。いまの記録は消えずに、そのまま保存されるよ。'}</p>${c.linked?'<p class="note" id="c-info"></p>':''}<div class="row">${c.linked?`<button class="go" id="c-go">${cState==='need'?'つなぎ直す':'今すぐ保存'}</button>`:'<button class="go" id="c-go">Googleでつなぐ</button>'}</div><div class="row">${c.linked?'<button id="c-off">つなぐのをやめる</button>':''}<button id="c-x">とじる</button></div><p class="note">見られるのは、このサイトが作った記録のファイルだけ。ほかのファイルは見えないよ。</p>`;
 d.querySelector('.out').textContent=cloudMsg||{off:'まだ、つないでいないよ。',need:'もう一度、Googleにログインしてね。記録はこの端末に残っているよ。',ok:'つながってるよ。記録は保存ずみ。',dirty:'保存まち。電波があれば、すぐ保存されるよ。',busy:'保存しているよ…',bad:'保存できなかったよ。記録はこの端末に残っているよ。'}[cState];
 const inf=d.querySelector('#c-info');if(inf)inf.textContent=(who?'つないでいるアカウント：'+who+'\n':'')+(c.last?'前に保存したとき：'+new Date(c.last).toLocaleString('ja-JP',{month:'numeric',day:'numeric',hour:'numeric',minute:'2-digit'}):'');
 const go=d.querySelector('#c-go');go.disabled=cState==='busy';go.onclick=async()=>{cloudMsg='';if(await driveSync(true))watch()};
 const off=d.querySelector('#c-off');if(off)off.onclick=()=>{clearTimeout(syncT);cloudMsg='';setConf({linked:false,pending:false,file:null});setSync('off')};
 d.querySelector('#c-x').onclick=()=>cloudDlg.close()}
document.getElementById('cloud').onclick=()=>{cloudPanel();cloudDlg.showModal()};
cloudDlg.addEventListener('close',()=>{cloudMsg=''});
cloudDlg.addEventListener('click',e=>{if(e.target===cloudDlg)cloudDlg.close()});
// Google の画面から「戻る」で帰ってきたとき、止まったままにしない
addEventListener('pageshow',e=>{if(e.persisted){syncing=false;setSync(conf().linked?'need':'off');if(conf().linked)driveSync(false)}});
// app.js の最後で呼ぶ
function cloudStart(){
 const back=conf().pending;if(back)setConf({pending:false});setSync(conf().linked?'need':'off');
 if(back&&GA&&GA.token()){cloudPanel();cloudDlg.showModal();driveSync(false).then(ok=>ok&&watch())}
 else{if(cloudMsg){cloudPanel();cloudDlg.showModal()}if(conf().linked){if(GA)watch();else setSync('bad')}}}

// ---- ホーム画面に追加。ボタンはいつも出す。ホームから開いているときは、追加ずみだと伝えて、アイコンを新しくするやり方を出す ----
const a2=document.getElementById('a2hs'),alone=matchMedia('(display-mode:standalone)');let a2Ev=null;
addEventListener('beforeinstallprompt',e=>{e.preventDefault();a2Ev=e});
addEventListener('appinstalled',()=>{a2Ev=null});
// アイコンを消す前に、記録がドライブにあることを確かめる。保存ずみでなければ、消すやり方は出さない
function a2Done(){const ok=conf().linked&&cState==='ok',url=location.origin+location.pathname;
 say2(`<img class="a2-i" src="img/icon-192.png?v=3" alt="" width="72" height="72"><h2>もう追加してあるよ</h2><p><b>アイコンの絵を新しくしたいとき</b><br>おうちの人といっしょにやってね。</p>${ok?'<ol class="a2-l"><li>このボタンをおす<br><button id="a2-c">アドレスをコピー</button></li><li>ホーム画面のアイコンを長おしして、「アンインストール」か「削除（さくじょ）」をえらぶ</li><li>Chrome を開いて、上のらんにアドレスをはりつけて開く</li><li>「ホームに追加」をおす</li></ol><p class="note">記録は、Googleドライブに保存ずみだよ。おさそい通知が来なくなったら、「きろく」でもう一度オンにしてね。</p>':'<p class="out">さきに、記録をGoogleドライブに保存してね。この窓をとじて、右上の「Googleドライブ」をおしてね。「保存ずみ」になったら、もう一度このボタンをおすと、やり方が出るよ。</p>'}<div class="row"><button class="go" data-x="">わかった</button></div>`);
 const c=document.getElementById('a2-c');if(c)c.onclick=async()=>{try{await navigator.clipboard.writeText(url);c.textContent='コピーしたよ'}catch(e){c.textContent=url}}}
a2.onclick=async()=>{if(alone.matches||navigator.standalone===true)return a2Done();
 if(a2Ev){const e=a2Ev;a2Ev=null;e.prompt();await e.userChoice;return}
 const u=navigator.userAgent,inApp=/\bLine\/|FBAN|FBAV|Instagram|; wv\)/.test(u),ios=/iPhone|iPad/.test(u);
 say2(`<img class="a2-i" src="img/icon-192.png?v=3" alt="" width="96" height="96"><h2>ホーム画面に追加</h2>${inApp?'<p>いまは、ほかのアプリの中で開いているよ。右上のメニューから「ほかのブラウザで開く」をえらんで、Chrome で開いてから、もう一度おしてね。</p>':ios?'<ol class="a2-l"><li>画面の「共有」（四角から矢印が出ているマーク）をおす</li><li>「ホーム画面に追加」をえらぶ</li></ol>':'<ol class="a2-l"><li>Chrome の右上の「︙」をおす</li><li>「ホーム画面に追加」をえらぶ</li><li>「インストール」か「追加」をおす</li></ol><p class="note">もうホーム画面にあるときは、そのアイコンから開けるよ。</p>'}<div class="row"><button class="go" data-x="">わかった</button></div>`)};
