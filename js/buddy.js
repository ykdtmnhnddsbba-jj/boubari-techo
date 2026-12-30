/* 「きょう編んだ記録」にいる、ぽちゃまるか、ぶどうくんか、ぷー。画面を開くたびに、だれか1人が来る（p・b・k は、その人だけの言葉。k は kuma.js で足す）。
   buddy('種類') で、動きとひとことを出す。@ は語尾になる。{n}=きょうの段、{t}=時間。
   決まり: 取り消した時や、記録のない日に、せめる言葉や残念がる言葉は使わない */
const BUD={
 open:['wave',{a:['きょうは、なに編む@？','ここで、いっしょに数える@','待ってた@！','となりで見ていてもいい@？','1だんずつで、いい@'],p:['毛糸のにおいがする@','頭の上に、毛糸をのせてもいい@'],b:['ふわふわの毛糸、ある@？','〔の〕編む音、すき@']}],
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
 if(!bdEl){const w=['pocha','budou','kuma'][Math.floor(Math.random()*3)];bdEl=document.createElement('div');bdEl.className='bd '+w;bdEl.dataset.w=w;bdEl.innerHTML=`<p hidden aria-hidden="true"></p><div>${chara(w)}</div>`;bdEl.querySelector('canvas').addEventListener('click',()=>buddy('tap'));first=true}
 box.append(bdEl);if(first){const g=()=>{if(!bdEl)return;pop.open||popQ.length?setTimeout(g,400):buddy(tm?'timing':n?'openN':'open',{n})};g()}}
function buddy(k,v={}){if(!bdEl)return;const w=bdEl.dataset.w,[mv,L]=BUD[k],P=[...L.a,...L.a,...(L[w[0]]||[])],it=w!=='budou'&&k==='tap'&&['H','N','B','A','O'].map(q=>worn(w,q)).find(Boolean);if(it)P.push(`「${ITEM[it].n}」、にあう@？`,`「${ITEM[it].n}」、おきにいり@`);
 const ok=P.filter(x=>!/\{(\w)\}/.test(x.replace(/\{(\w)\}/g,(m,q)=>q in v?'':m)));let c=ok.filter(x=>!bdLast.includes(x));if(!c.length)c=ok.filter(x=>x!==bdLast[0]);if(!c.length)c=ok;if(!c.length)return;const s=c[Math.floor(Math.random()*c.length)];bdLast=[s,...bdLast].slice(0,5);
 const p=bdEl.querySelector('p'),d=bdEl.querySelector('div');p.textContent=yobu(s.replace(/\{(\w)\}/g,(m,q)=>v[q]).replace(/@/g,END[w]));p.hidden=false;clearTimeout(bdT);bdT=setTimeout(()=>{p.hidden=true},k==='fin'||k==='stop'?5000:3200);
 d.className='';void d.offsetWidth;d.className='m-'+mv;if(mv!=='nod')requestAnimationFrame(()=>hop(d.firstElementChild))}
addEventListener('hashchange',()=>{bdEl=null;clearTimeout(bdT)});

/* 10だんごとのお祝い。2種類ある。play.js の logPage から fest(作品, 作品の前の段, 今の段, きょうの前の段, 今の段) で呼ぶ。
   ・「ぜんぶで」＝その作品の、はじめからの段。「きょうだけで」＝きょう編んだ、ぜんぶの作品（編むモードもふくむ。「きろく」の上に出る数と同じ）。ほかの日の記録を直した時は、きょうの分は null で、出ない
   ・1回おして両方が10の倍数をこえたら、1つの窓にまとめる
   ・画面の上に重ねるだけで、さわれない（編みながら、つづけてボタンをおせる）。ひとりでに消える（ふつうは4秒。まとめた時と50の倍数は、読む物が多いので5.5秒）
   ・+5や+10で10の倍数をとびこえた時も、1回だけ。へらしてから、また同じ段に来た時は、出ない（さいごにお祝いした段は、この端末の amizu.fest だけに置く。きょうの分は _d に [日にち, 段]。記録には入れない）
   ・実績やトロフィーの窓が出ている時は、とじてから出る */
// 1人が段の数（FHEAD。t＝ぜんぶで、d＝きょうだけで）、もう1人がおうえん（FEST）を言う。10だんごとに交代する。{n}＝段、@＝語尾
const FHEAD={t:{p:['ぜんぶで{n}だん、できた@！','やった@！ ぜんぶで{n}だん@！','ぜんぶで{n}だんも、編めた@！','ぜんぶで{n}だんに、とうちゃく@！'],b:['ぜんぶで{n}だん、ぱちぱちぱち@！','ぜんぶで{n}だん、見せて見せて@！','わーい、ぜんぶで{n}だん@！','ぜんぶで{n}だんも、編んだ@！']},
 d:{p:['きょうだけで{n}だん、編んだ@！','やった@！ きょうだけで{n}だん@！','きょう、もう{n}だんも編めた@！','きょうの{n}だんめに、とうちゃく@！'],b:['きょうだけで{n}だん、編んだ@！','わーい、きょうだけで{n}だん@！','きょうの{n}だん、ぱちぱちぱち@！','きょう、もう{n}だん@！ すごい@！']}},
FEST={p:['ぼくの葉っぱも、ばんざい@！','その手、かっこいい@！','ぐんぐん、そだってる@！','こつこつ、えらい@！','みんなで、はくしゅ@！','うれしくて、おどっちゃう@！','お茶で、かんぱい@！','ここまで、よく編んだ@！'],
 b:['おめでとう@！','うれしくて、ふわふわ@！','もふっと、ハイタッチ@！','編み目が、きらきら@！','ぼく、ずっと見てた@！','ころころ、ころがっちゃう@！','すてきな編み目@！','ぎゅーって、したい@！']},
// 50の倍数のひとこと。t＝ぜんぶで（その数の物がなければ、100の倍数は c、ほかは l から順番に）、d＝きょうだけで
FEST2={50:{p:'花がさいちゃいそう@！',b:'ふわふわが、2ばいになった@！'},
 100:{p:'森いちばんの、がんばりやさん@！',b:'うれしくて、なみだが出そう@！'},
 200:{p:'ぼくの葉っぱの数より、多いかも@！',b:'お空に、とんでっちゃう@！'},
 300:{p:'もう、編み物の名人@！',b:'名人さん、あくしゅして@！'},
 500:{p:'森じゅうに、じまんしてくる@！',b:'森のみんなで、おまつり@！'},
 1000:{p:'これは、森のでんせつ@！',b:'ずーっと、ころがっちゃう@！'},
 l:{p:['また大きなふしめ@！','元気が、もりもりわいてくる@！'],b:['とくべつに、もふもふしていい@！','ふわふわダンス、おどる@！']},
 c:{p:['花火を、あげたい気分@！','頭のもこもこが、はじけそう@！'],b:['まほうの手@！','ずっと、となりで見ていたい@！']},
 d:{p:['手が、まほうみたい@！','お茶をいれて、ひとやすみ@！'],b:['手も、ぶらぶら休ませる@！','きょうは、おまつり@！']}},FK='amizu.fest',
 festNo=(n,id)=>n/10+hue(id),
 // k＝t か d。lead＝段の数を言う人か
 festSay=(w,k,n,id,lead)=>{const c=w[0],at=(L,i)=>(L=[].concat(L))[i%L.length],sp=n%50===0,q=sp&&(k==='d'?FEST2.d:FEST2[n]||(n%100?FEST2.l:FEST2.c)),i=Math.floor(festNo(n,id)/2),x=q?at(q[c],Math.floor(n/(k==='d'?50:100))):at(FEST[c],i);
  return(lead?q?(k==='d'?'きょうだけで':'ぜんぶで')+'{n}だん@！ '+x:at(FHEAD[k][c],i):x).replace(/\{n\}/g,n).replace(/@/g,END[w])};
let fsEl=null,fsT=0;
const festOff=()=>{clearTimeout(fsT);if(fsEl)fsEl.remove();fsEl=null};
function fest(id,was,now,dw=null,dn=0){let o={};try{o=JSON.parse(localStorage.getItem(FK))||{}}catch(e){}
 const D=ymd(),over=(a,b)=>{const n=Math.floor(b/10)*10;return b>a&&n>a?n:0},od=Array.isArray(o._d)&&o._d[0]===D?o._d[1]:0;
 let t=over(was,now),d=dw===null?0:over(dw,dn);if(o[id]>=t)t=0;if(od>=d)d=0;if(!t&&!d)return;
 if(t)o[id]=t;if(d)o._d=[D,d];try{localStorage.setItem(FK,JSON.stringify(o))}catch(e){}
 festOff();const go=()=>{if(page()!=='log'||!S.pj[id]||S.pj[id].del)return;if(pop.open||popQ.length||cloudDlg.open){fsT=setTimeout(go,300);return}
  const long=t&&d||t%50===0&&t||d%50===0&&d,no=Math.floor(festNo(t||d,id)),even=no%2===0,TWO=[['pocha','budou'],['kuma','pocha'],['budou','kuma']][Math.floor(no/2)%3],      // 出る2人も、順番にかわる
   
   say=(w,first)=>`<div class="${w}"><p>${(t&&d?festSay(w,first?'d':'t',first?d:t,id,true):festSay(w,t?'t':'d',t||d,id,first)).split(/(?<=[ 、])/).map(x=>`<span>${x}</span>`).join('')}</p>${chara(w,1)}</div>`,
   nm=`「${esc(S.pj[id].n)}」`,big=(k,n,s)=>`<small>${k}</small><b>${n}だん！</b>${s?`<span>${s}</span>`:''}`;
  fsEl=document.createElement('div');fsEl.className='fest'+(long?' fs-l':'')+(t?'':' fs-d')+(t&&d?' fs-2':'');
  fsEl.innerHTML=`<div class="fs-p" aria-hidden="true">${rep(36,i=>`<u class="k${i%3}" style="left:${(i*37+5)%100}%;--d:${(i*7%12)/10}s;--r:${i%2?'':'-'}${220+i*13%200}deg;--c:${['#e88c91','#f0c05a','#8fc3a0','#8fb4dc','#b9a2dd'][i%5]}"></u>`).join('')}</div><div class="fs-b"><div class="fs-t" role="status">${t&&d?`<p>${big('きょうだけで',d)}</p><p>${big('ぜんぶで',t,nm)}</p>`:t?big('ぜんぶで',t,nm):big('きょうだけで',d)}</div><div class="fs-c">${say(TWO[0],even)}${say(TWO[1],!even)}</div></div>`;
  document.body.append(fsEl);const me=fsEl;[900,1900].forEach(ms=>setTimeout(()=>{if(fsEl===me)me.querySelectorAll('.chara').forEach(hop)},ms));fsT=setTimeout(festOff,long?5500:4000)};
 fsT=setTimeout(go,60)}
addEventListener('hashchange',festOff);
