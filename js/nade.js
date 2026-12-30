/* 部屋のみんなを、指でなでる。なでている間は、笑顔で頭をゆらして、ハートが出る。
   タップ（おしゃべり、ジャンプ、「！」）は play.js のまま。横へまっすぐ大きく動かした時は、なでずに部屋を動かす。
   決まり: なでなでは記録に残さない（数や実績にすると、作業になるので）。セリフは、責めない、せかさない */
const NADE={pocha:['もこもこ、なでなで、きもちいいぽちゃ〜','えへへ、くすぐったいぽちゃ！','もっと、なでてほしいぽちゃ〜','頭のもこもこが、ふくらんじゃうぽちゃ！','なでなで、だいすきぽちゃ！','その手、あったかいぽちゃ〜'],
 budou:['ふわふわ、つぶれてもすぐもどるぶど〜','なでなで、すきぶど〜！','くすぐったいぶど！ ふふふ','もふもふ、していいぶど！','毛なみが、つやつやになったぶど！','なでられると、まるくなっちゃうぶど〜'],
 meri:['はりは、ねかせてあるめり。安心してなでるめり。','あら、うれしいめり〜','ふふ、てれるめり。','なでるのが、じょうずめり！','ほっぺが、ゆるんでしまうめり〜','先生も、なでなではすきめり。']},
 NADE_ZZ={pocha:'とろ〜ん……。ねむくなってきたぽちゃ……',budou:'ふわぁ……。ここで、おひるねするぶど……',meri:'ほわ〜ん……。針と毛糸のゆめを、見そうめり……'};
// ---- 夜は眠る。なでると起きて、さわらないで3分たつと、また眠る。タップでは、ねごと。大みそかの夜だけは、みんなで夜ふかし ----
const NIGHT=[21,5],AWAKE=180000,awake={},         // NIGHT=眠る時こくと、起きる時こく。awake=この時まで起きている
 NEGOTO={pocha:['すぅ……すぅ……','むにゃ……毛糸の山ぽちゃ……','むにゃ……もう1だんぽちゃ……'],budou:['くぅ……くぅ……','むにゃ……雲の上ぶど……','ふわふわ……まくらぶど……'],meri:['すやすや……','むにゃ……表目、裏目めり……','すぅ……お店は、またあしためり……']},
 OKITA={pocha:['ふわぁ……あ、〔＊|来てくれた〕ぽちゃ！ 会えてうれしいぽちゃ〜','んん……？ なでてくれたぽちゃ？ 起きたぽちゃ！'],budou:['むにゃ……あ、おはようぶど……？ まだ夜ぶど！','ん〜……〔＊の|やさしい〕手だと思ったぶど〜'],meri:['あら……ねむってしまっていためり。','ふわ……いいゆめを見ていためり。来てくれたのめり？']};
const isNight=(d=new Date())=>{const h=d.getHours(),q=(d.getMonth()+1)*100+d.getDate();return(h>=NIGHT[0]||h<NIGHT[1])&&!(q===1231&&h>=NIGHT[0]||q===101&&h<NIGHT[1])};
const asleep=w=>isNight()&&!(performance.now()<awake[w]);
function zzSet(){room.querySelectorAll('.po').forEach(p=>{const c=p.querySelector('.chara'),z=asleep(c.dataset.who);p.classList.toggle('zz',z);if(z)c.dataset.zz=1;else delete c.dataset.zz})}
const wake=w=>{awake[w]=performance.now()+AWAKE;zzSet()},wakeAll=()=>Object.keys(NADE).forEach(wake);
setInterval(()=>{if(page()==='room'&&!edit)zzSet()},1000);
let nd=null,ndEnd=0;                                // nd=いま、さわっている指。ndEnd=なで終わった時こく（そのあとのタップを消す）
function ndHeart(){const n=performance.now();if(n-nd.ht<(still.matches?900:170))return;nd.ht=n;const b=nd.po.getBoundingClientRect(),e=document.createElement('i');e.className='ht';e.innerHTML='<svg viewBox="0 0 32 30"><path d="M16 27C4 19 2 13 2 9a7 7 0 0 1 14-2 7 7 0 0 1 14 2c0 4-2 10-14 18z"/></svg>';
 e.style.cssText=`left:${nd.x-b.left+(Math.random()-.5)*44}px;top:${nd.y-b.top-18}px;--s:${.7+Math.random()*.6};--r:${(Math.random()-.5)*50}deg;--m:${(Math.random()-.5)*50}px`;nd.po.append(e);setTimeout(()=>e.remove(),1300)}
function ndSay(){const n=performance.now();if(n-nd.say<3400)return;nd.say=n;if(nd.zz){nd.zz=0;return talk(nd.w,OKITA[nd.w])}talk(nd.w,++nd.n===4?[NADE_ZZ[nd.w]]:NADE[nd.w])}
function ndStart(){const p=nd.po;nd.on=true;nd.zz=asleep(nd.w);wake(nd.w);p.style.left=getComputedStyle(p).left;p.style.transitionDuration='0s';if(PO[nd.w])PO[nd.w].x=parseFloat(p.style.left);p.classList.add('nade');nd.el.dataset.joy=1}
function ndStop(){if(!nd)return;const{on,drag,el,po,w}=nd;if(on||drag)ndEnd=performance.now();if(on){wake(w);po.classList.remove('nade');el.dataset.joy=0;const m=M.get(el);if(m){m.pet=0;m.till=performance.now()+1600}}nd=null}
room.addEventListener('pointerdown',e=>{const el=e.target.closest('.po .chara');if(!el||!e.isPrimary||e.button)return;ndStop();ndEnd=0;
 nd={el,po:el.parentNode,w:el.dataset.who,id:e.pointerId,x:e.clientX,y:e.clientY,x0:e.clientX,y0:e.clientY,len:0,back:0,far:0,say:-9e9,ht:0,n:0}});
addEventListener('pointermove',e=>{if(!nd||e.pointerId!==nd.id)return;if(!nd.el.isConnected)return ndStop();
 const dx=e.clientX-nd.x,dy=e.clientY-nd.y,ax=e.clientX-nd.x0,ay=e.clientY-nd.y0,rm=room.querySelector('.rm');nd.x=e.clientX;nd.y=e.clientY;
 if(nd.drag){rm.scrollLeft-=dx;return}
 nd.len+=Math.hypot(dx,dy);nd.far=Math.max(nd.far,Math.abs(ax));if(nd.far-Math.abs(ax)>10)nd.back=1;      // back=行ったり来たりした
 if(!nd.on){if(!nd.back&&Math.abs(ax)>70&&Math.abs(ax)>Math.abs(ay)*2){nd.drag=true;rm.scrollLeft-=ax;return}
  if(nd.len<36||!nd.back&&Math.abs(ax)>Math.abs(ay)*2)return;ndStart()}
 const b=nd.el.getBoundingClientRect(),m=M.get(nd.el);if(nd.x<b.left-20||nd.x>b.right+20||nd.y<b.top-30||nd.y>b.bottom+20){if(m)m.pet=0;return}
 if(m){m.pet=1;m.petX=Math.max(-1,Math.min(1,(nd.x-b.left)/b.width*2-1))}ndHeart();ndSay()});
for(const k of['pointerup','pointercancel'])addEventListener(k,e=>{if(nd&&e.pointerId===nd.id)ndStop()});
room.addEventListener('click',e=>{if(ndEnd&&performance.now()-ndEnd<400&&e.target.closest('.po .chara'))e.stopPropagation();ndEnd=0;const c=e.target.closest('.po .chara');if(c&&!asleep(c.dataset.who))wake(c.dataset.who)},true);
