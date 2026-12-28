/* おさそい通知（18・19・20時に、その日の編んだ記録がまだなら、ぽちゃまる、ぶどうくん、ぷーのだれかがさそう）
   サーバーに送るのは、通知の宛先と「きょう記録した」だけ。オンかオフかは端末の amizu.osasoi に置き、記録（amizu.v1）には入れない。
   play.js の logPage が osasoiCard() と osasoiBind() を、app.js の keep が osasoiSaved() を呼ぶ */
const OS_API='https://boubari-osasoi.ykdtm-home.workers.dev',OS_K='amizu.osasoi',OS_BOX='amizu-osasoi';   // sw.js と同じ
const osCan='serviceWorker' in navigator&&'PushManager' in window&&'Notification' in window&&'caches' in window;
const osGet=()=>{try{return JSON.parse(localStorage.getItem(OS_K))||{}}catch(e){return{}}},osSet=o=>{try{localStorage.setItem(OS_K,JSON.stringify(Object.assign(osGet(),o)))}catch(e){}};
const osDemo=typeof DM!=='undefined';   // 見本モード（dev.html）。許可も登録も連絡もしない
let osBusy=false,osMsg='',osSending=false;
const osOn=()=>osCan&&!osDemo&&!!osGet().on&&Notification.permission==='granted';
const osPut=(k,v)=>caches.open(OS_BOX).then(c=>c.put('/'+k,new Response(v)));
const osToday=()=>{const d=ymd();for(const o of[S.log,S.time])for(const k in o)if(o[k]>0&&k.startsWith(d+'|'))return d;return null};
async function osPost(path,endpoint){const r=await fetch(OS_API+path,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({endpoint,day:osToday()})});
 if(!r.ok){const e=new Error('osasoi '+r.status);e.status=r.status;throw e}return r.json()}
const osSub=async()=>{const r=await navigator.serviceWorker.getRegistration('./');return r?r.pushManager.getSubscription():null};

async function osasoiOn(){
 if(osDemo){osMsg='見本モードでは、オンにできません。';return}
 // 許可のお願いは、ボタンをおしたときだけ
 const p=await Notification.requestPermission();
 if(p!=='granted'){osMsg=p==='denied'?'':'「許可」をえらぶと、おさそいがとどくようになるよ。';return}
 let sub=null;
 try{
  await navigator.serviceWorker.register('sw.js',{scope:'./'});const reg=await navigator.serviceWorker.ready;
  const{key}=await(await fetch(OS_API+'/key')).json();
  sub=await reg.pushManager.subscribe({userVisibleOnly:true,applicationServerKey:key});
  if(osToday())await osPut('done',osToday());
  await osPut('hello','hello|'+Date.now());await osPost('/on',sub.endpoint);
  osSet({on:true,sent:osToday()||'',...(osGet().bye===sub.endpoint?{bye:null}:{})});osMsg=''   // 消しそこねた宛先と同じなら、もう消さない
 }catch(e){console.warn(e);if(sub)await sub.unsubscribe().catch(()=>{});
  osMsg=e.status===409?'登録できる台数が、いっぱいになっているよ。おうちの人に伝えてね。':'いまは、つながらなかったよ。電波のいい所で、もう一度おしてね。'}}
async function osasoiOff(){
 osSet({on:false,sent:''});osMsg='';
 try{const sub=await osSub();if(!sub)return;osSet({bye:sub.endpoint});await sub.unsubscribe();await osBye()}catch(e){console.warn(e)}}
// サーバーから宛先を消す。電波がなくて消せなかったら、つぎに開いたときに消す
async function osBye(){const b=osGet().bye;if(!b)return;await osPost('/off',b);osSet({bye:null})}

// きょうの記録があることを、1日1回だけ伝える
async function osasoiSaved(){
 if(!osOn()||osSending)return;const d=osToday();if(!d||osGet().sent===d)return;osSending=true;
 try{await osPut('done',d);const sub=await osSub();if(!sub){osSet({on:false});return}
  const r=await osPost('/done',sub.endpoint);
  if(!r.known){await osPut('hello','again|'+Date.now());await osPost('/on',sub.endpoint)}
  osSet({sent:d})
 }catch(e){console.warn(e)}finally{osSending=false}}

function osasoiCard(){
 const on=osOn(),no=osCan&&Notification.permission==='denied';
 return`<section class="os${on?' on':''}"><span class="os-p"><img src="${picUrl('pocha')}" alt=""><img src="${picUrl('budou')}" alt=""><img src="${picUrl('kuma')}" alt=""></span><div><h3>おさそい通知</h3><p>${!osCan?'このブラウザでは使えないよ。ホーム画面に追加したアプリか、Chromeで開いてね。':no?'スマホの設定で、通知が止まっているよ。サイトの設定で「通知」を許可にすると使えるよ。':on?'18時・19時・20時に、まだ記録がない日だけ、さそいに行くよ。':'オンにすると、まだ編んでいない日の夕方に、森のだれかがさそいに来るよ。'}</p><p class="os-m" role="status">${osMsg}</p></div>${osCan&&!no?`<button id="os-b" type="button" role="switch" aria-checked="${on}" aria-label="おさそい通知" ${osBusy?'disabled':''}><i></i><b>${osBusy?'…':on?'オン':'オフ'}</b></button>`:''}</section>`}
function osasoiBind(){const b=document.getElementById('os-b');if(!b)return;b.onclick=async()=>{if(osBusy)return;const was=osOn();osBusy=true;osMsg='';osDraw();try{await(was?osasoiOff():osasoiOn())}finally{osBusy=false;osDraw()}}}
function osDraw(){const c=document.querySelector('.os');if(!c)return;c.outerHTML=osasoiCard();osasoiBind()}

if(osCan&&!osDemo){
 navigator.serviceWorker.addEventListener('message',e=>{if(e.data&&e.data.osasoi==='log')location.hash='log'});
 const again=()=>{osasoiSaved();osBye().catch(()=>{})};
 addEventListener('online',again);document.addEventListener('visibilitychange',()=>{if(!document.hidden)again()});
 addEventListener('load',()=>{if(osGet().on||osGet().bye)again()})}
