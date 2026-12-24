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
