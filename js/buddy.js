/* 「きょう編んだ記録」にいる、ぽちゃまるかぶどうくん。画面を開くたびに、どちらかが来る。
   buddy('種類') で、動きとひとことを出す。@ は語尾になる。{n}=きょうの段、{t}=時間。
   決まり: 取り消した時や、記録のない日に、せめる言葉や残念がる言葉は使わない */
const BUD={
 open:['wave',{a:['きょうは、なに編む@？','ここで、いっしょに数える@','待ってた@！','となりで見ていてもいい@？','1だんずつで、いい@'],p:['毛糸のにおいがする@','頭の上に、毛糸をのせてもいい@'],b:['ふわふわの毛糸、ある@？','きみの編む音、すき@']}],
 openN:['wave',{a:['きょうは、もう{n}だん@！','おかえり@。{n}だんまで来てる@','{n}だん、ちゃんと書いてある@'],p:['つづき、編む@？'],b:['きょうの{n}だん、さわってみたい@']}],
 timing:['wave',{a:['いま、時間をはかってる@','編んでいる@？ しずかにしてる@','タイマー、動いてる@']}],
 a1:['hop',{a:['1だん！','のびた@！','その調子@','いい編み目@','また1だん、ふえた@','すいすい@','{n}だんめ@！','ちくちく、いい音@','毛糸も、よろこんでる@'],p:['にょきっ！ 芽みたい@','ひとつ、大きくなった@'],b:['ふわっ、いま編んだ@？','ぼくも、うでを動かしてみた@']}],
 a5:['jump',{a:['5だんも@！','まとめて5だん@！','いっきに、のびた@！','わあ、早い@！','5だんで、しまもようができそう@','もう{n}だん@！'],p:['ぐんぐん育つ@！'],b:['ふわーっと、のびた@！']}],
 a10:['spin',{a:['10だん！ すごい@！','くるっと回っちゃう@！','10だんも、いっぺんに@！','手が、まほうみたい@','{n}だんまで来た@！','マフラーが、ぐーんとのびた@'],p:['頭のもこもこが、ふくらんだ@！'],b:['うれしくて、ふわふわがふえた@！']}],
 mile:['spin',{a:['きょう{n}だん！ おいわい@！','やった@！ {n}だんこえた@！','{n}だん！ 森のみんなに言ってくる@']}],
 undo:['nod',{a:['はーい、なおした@','数えなおし、だいじ@','これで、ぴったり@','うん、{n}だん@ね','すぐなおせるから、だいじょうぶ@','ほどくのも、編み物のうち@']}],
 start:['hop',{a:['よーい、スタート@！','いってらっしゃい@！','時間は、まかせて@','ゆっくりでいい@','お茶も、用意した@？'],p:['ぼくは、ここで葉っぱをのばしてる@'],b:['ぼくは、ここでころがってる@']}],
 stop:['clap',{a:['{t}、おつかれさま@！','{t}も編んだ@！','手をぶらぶらして、休む@','いい時間だった@','{t}、書いておいた@']}],
 time:['nod',{a:['時間も、書けた@','{t}、メモした@','時計とにらめっこ、できた@','これで、時間もばっちり@']}],
 fin:['spin',{a:['完成@！ おめでとう@！','できたーっ@！','すごい！ 見せて見せて@！','世界に1つの作品@！'],p:['うれしくて、花がさきそう@！'],b:['ぎゅーってしたい@！']}],
 neu:['jump',{a:['新しい作品@！ わくわくする@','なに色で編む@？','はじまり、はじまり@！','できあがりが楽しみ@']}],
 day:['nod',{a:['{d}の記録@','{d}は、{n}だん@','{d}の分も、ここで書ける@']}],
 day0:['nod',{a:['{d}の分も、ここで書ける@','{d}のページ@','この日は、森でおひるねした日@']}],
 tap:['wig',{a:['なあに@？','えへへ@','いっしょに編む@？','くすぐったい@！','ここにいる@','ハイタッチ@！'],p:['もこもこ、さわった@？','ぼくの頭は、毛糸玉3こ分@'],b:['もふっ@','ぼく、かるい@よ','なでなで、すき@']}]};
let bdEl=null,bdLast=[],bdT=0;
function buddyIn(box){const st=stats(),n=st.day[ymd()]||0;let first=false;
 if(!bdEl){const w=Math.random()<.5?'pocha':'budou';bdEl=document.createElement('div');bdEl.className='bd '+w;bdEl.dataset.w=w;bdEl.innerHTML=`<p hidden aria-hidden="true"></p><div>${chara(w)}</div>`;bdEl.querySelector('canvas').addEventListener('click',()=>buddy('tap'));first=true}
 box.append(bdEl);if(first){const g=()=>{if(!bdEl)return;pop.open||popQ.length?setTimeout(g,400):buddy(tm?'timing':n?'openN':'open',{n})};g()}}
function buddy(k,v={}){if(!bdEl)return;const w=bdEl.dataset.w,[mv,L]=BUD[k],P=[...L.a,...L.a,...(L[w[0]]||[])],it=w==='pocha'&&k==='tap'&&['H','N','B','A','O'].map(q=>worn(w,q)).find(Boolean);if(it)P.push(`「${ITEM[it].n}」、にあう@？`,`「${ITEM[it].n}」、おきにいり@`);
 const ok=P.filter(x=>!/\{(\w)\}/.test(x.replace(/\{(\w)\}/g,(m,q)=>q in v?'':m)));let c=ok.filter(x=>!bdLast.includes(x));if(!c.length)c=ok.filter(x=>x!==bdLast[0]);if(!c.length)c=ok;if(!c.length)return;const s=c[Math.floor(Math.random()*c.length)];bdLast=[s,...bdLast].slice(0,5);
 const p=bdEl.querySelector('p'),d=bdEl.querySelector('div');p.textContent=s.replace(/\{(\w)\}/g,(m,q)=>v[q]).replace(/@/g,END[w]);p.hidden=false;clearTimeout(bdT);bdT=setTimeout(()=>{p.hidden=true},k==='fin'||k==='stop'?5000:3200);
 d.className='';void d.offsetWidth;d.className='m-'+mv;if(mv!=='nod')requestAnimationFrame(()=>hop(d.firstElementChild))}
addEventListener('hashchange',()=>{bdEl=null;clearTimeout(bdT)});

/* 1つの作品が10だんのびるたびの、お祝い。play.js の logPage から fest(作品, 前の段, 今の段) で呼ぶ。
   ・画面の上に重ねるだけで、さわれない（編みながら、つづけてボタンをおせる）。少しすると、ひとりでに消える（50の倍数の段は、セリフが長いので5.5秒、ほかは4秒）
   ・+5や+10で10の倍数をとびこえた時も、1回だけ。へらしてから、また同じ段に来た時は、出ない（さいごにお祝いした段は、この端末の amizu.fest だけに置く。記録には入れない）
   ・実績やトロフィーの窓が出ている時は、とじてから出る */
// ふつうのセリフは、作品ごとに始まりをずらして、順番に出す（2人の数をちがう数にしてあるので、組み合わせもかわる）。
// FEST2 は特別な段。その数の物がなければ、100の倍数は c、50の倍数は l から順番に。{n}＝段、@＝語尾
const FEST={p:['{n}だん、できた@！','やった@！ {n}だん@！','{n}だんも、編めた@！ すごい@！','ぼくの葉っぱも、ばんざい@！','{n}だんめ、とうちゃく@！','その手、かっこいい@！','ぐんぐん、そだってる@！','こつこつ、えらい@！','みんなで、はくしゅ@！','うれしくて、おどっちゃう@！','お茶で、かんぱい@！','ここまで、よく編んだ@！'],
 b:['おめでとう@！','うれしくて、ふわふわ@！','{n}だん、ぱちぱちぱち@！','もふっと、ハイタッチ@！','編み目が、きらきら@！','{n}だん、見せて見せて@！','ぼく、ずっと見てた@！','ころころ、ころがっちゃう@！','すてきな編み目@！','ぎゅーって、したい@！','わーい、{n}だん@！']},
FEST2={50:{p:'50だん@！ 花がさいちゃいそう@！',b:'50だん@！ ふわふわが、2ばいになった@！'},
 100:{p:'100だん@！ 森いちばんの、がんばりやさん@！',b:'100だん@！ うれしくて、なみだが出そう@！'},
 200:{p:'200だん@！ ぼくの葉っぱの数より、多いかも@！',b:'200だん@！ お空に、とんでっちゃう@！'},
 300:{p:'300だん@！ もう、編み物の名人@！',b:'300だん@！ 名人さん、あくしゅして@！'},
 500:{p:'500だん@！ 森じゅうに、じまんしてくる@！',b:'500だん@！ 森のみんなで、おまつり@！'},
 1000:{p:'1000だん@！ これは、森のでんせつ@！',b:'1000だん@！ ずーっと、ころがっちゃう@！'},
 l:{p:['{n}だん@！ また大きなふしめ@！','{n}だん@！ 元気が、もりもりわいてくる@！'],b:['{n}だん@！ とくべつに、もふもふしていい@！','{n}だん@！ ふわふわダンス、おどる@！']},
 c:{p:['{n}だん@！ 花火を、あげたい気分@！','{n}だん@！ 頭のもこもこが、はじけそう@！'],b:['{n}だん@！ まほうの手@！','{n}だん@！ ずっと、となりで見ていたい@！']}},
FK='amizu.fest',
 festSay=(w,n,id)=>{const k=w[0],q=FEST2[n]||(n%100?n%50?null:FEST2.l:FEST2.c),L=[].concat((q||FEST)[k]);return L[(q?Math.floor(n/100):n/10+hue(id))%L.length].replace(/\{n\}/g,n).replace(/@/g,END[w])};
let fsEl=null,fsT=0;
const festOff=()=>{clearTimeout(fsT);if(fsEl)fsEl.remove();fsEl=null};
function fest(id,was,now){const n=Math.floor(now/10)*10;if(now<=was||n<=was||!n)return;
 let o={};try{o=JSON.parse(localStorage.getItem(FK))||{}}catch(e){}if(o[id]>=n)return;o[id]=n;try{localStorage.setItem(FK,JSON.stringify(o))}catch(e){}
 festOff();const go=()=>{if(page()!=='log'||!S.pj[id]||S.pj[id].del)return;if(pop.open||popQ.length||cloudDlg.open){fsT=setTimeout(go,300);return}
  const sp=n%50===0,t=w=>`<div class="${w}"><p>${festSay(w,n,id).split(/(?<=[ 、])/).map(x=>`<span>${x}</span>`).join('')}</p>${chara(w,1)}</div>`;
  fsEl=document.createElement('div');fsEl.className=sp?'fest fs-l':'fest';fsEl.innerHTML=`<div class="fs-p" aria-hidden="true">${rep(36,i=>`<u class="k${i%3}" style="left:${(i*37+5)%100}%;--d:${(i*7%12)/10}s;--r:${i%2?'':'-'}${220+i*13%200}deg;--c:${['#e88c91','#f0c05a','#8fc3a0','#8fb4dc','#b9a2dd'][i%5]}"></u>`).join('')}</div><div class="fs-b"><p class="fs-t" role="status"><b>${n}だん！</b><span>「${esc(S.pj[id].n)}」</span></p><div class="fs-c">${t('pocha')}${t('budou')}</div></div>`;
  document.body.append(fsEl);const me=fsEl;[900,1900].forEach(ms=>setTimeout(()=>{if(fsEl===me)me.querySelectorAll('.chara').forEach(hop)},ms));fsT=setTimeout(festOff,sp?5500:4000)};
 fsT=setTimeout(go,60)}
addEventListener('hashchange',festOff);
