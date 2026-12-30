/* きょうの1問。終わったレッスンの中だけから、1日に1問。app.js の askPage で出す（app.js の前に読みこむ）
   記録は S.quiz の「日 → 問題の種類.まちがえたか」だけ。日ごとに1つなので、2台で答えても、毛糸は1回分。休んでも何も減らない。連続日数は数えない
   S.quiz は、はじめて答えるまで作らない。合わせ方は cloud.js の okQuiz・newQuiz
   問題は QZ に1つずつ足せる。l＝先に終わっている話の番号（LESSONS の番号）。ok＝ほかの条件。f は askPage に出すページを返す。l を返すと、もどる話をかえられる */
const qRand=s=>{let h=2166136261;for(const c of s)h=Math.imul(h^c.charCodeAt(0),16777619)>>>0;return()=>{h=h+0x6D2B79F5>>>0;let t=Math.imul(h^h>>>15,1|h);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}};
// R.n(a,b)＝aからbまでの数、R.of(列)＝1つえらぶ
const qDice=s=>{const f=qRand(s),n=(a,b)=>a+Math.floor(f()*(b-a+1));return{n,of:L=>L[n(0,L.length-1)],mix:L=>{L=[...L];for(let i=L.length-1;i>0;i--){const j=n(0,i);[L[i],L[j]]=[L[j],L[i]]}return L}}};
const qSort=(R,right,...wrong)=>{const o=R.mix([...new Set([right,...wrong])]);return{opts:o,ans:o.indexOf(right)}},qNum=(u,right,...wrong)=>{const o=[...new Set([right,...wrong])].filter(x=>x>0).sort((a,b)=>a-b);return{opts:o.map(x=>x+u),ans:o.indexOf(right)}};
const qRow=(R,w)=>{let s;do s=rep(w,()=>R.of('kkp')).join('');while(!/kp|pk/.test(s));return s},qSide=n=>isWS(n)?'左':'右',qPar=n=>`${n}は${n%2?'奇数だから、表':'偶数だから、裏'}のだん`;
const QSYM={k:[0,'たて線は、表目なの@。編み地では、Vの形に見える@。'],p:[0,'よこ線は、裏目なの@。編み地では、よこ向きのぽこぽこに見える@。'],o:[11,'まるい形は、かけ目なの@。そこに、まるい穴があく@。'],l:[12,'長い線の下のはしが、左にある。だから、左上2目一度なの@。'],r:[12,'長い線の下のはしが、右にある。だから、右上2目一度なの@。'],c:[14,'3本の線が上で集まるのは、中上3目一度なの@。まん中の目が、いちばん上になる@。'],R:[17,'切れていない線の下のはしが、右にある。だから、右上2目交差なの@。'],L:[18,'切れていない線の下のはしが、左にある。だから、左上2目交差なの@。'],v:[64,'V の形は、すべり目なの@。編まないで、右の針へうつすだけ@。'],t:[66,'山の形は、引き上げ目なの@。目をうつして、糸もいっしょに針にかける@。'],a:[71,'1本ずつの線で、切れていない線の下のはしが、右にある。だから、右上1目交差なの@。'],b:[71,'1本ずつの線で、切れていない線の下のはしが、左にある。だから、左上1目交差なの@。'],G:[72,'3本ずつの線で、切れていない線の下のはしが、右にある。だから、右上3目交差なの@。'],H:[72,'3本ずつの線で、切れていない線の下のはしが、左にある。だから、左上3目交差なの@。'],D:[73,'切れていない線は2本で、下のはしが右にある。だから、右上2目と1目の交差なの@。'],E:[73,'切れていない線は2本で、下のはしが左にある。だから、左上2目と1目の交差なの@。'],W:[89,'くるっと曲がった矢印は、糸を巻いて引き返す印なの@。その目は、編まない@。'],m:[95,'くるんとねじれた形は、ねじり増し目なの@。間の糸をすくって、1目ふやす@。'],f:[110,'黒い丸は、伏せ目なの@。目をかぶせて、とじる@。']};
const qCross=()=>Object.keys(CRX).filter(c=>S.les[QSYM[c][0]]);      // もう習った交差
// 名前、話、くり返しの形、説明
const QPAT=[['メリヤス編み',5,['kkkkkk'],'ぜんぶ ｜ の図は、メリヤス編みなの@。'],['ガーター編み',6,['kkkkkk','pppppp'],'1だんごとに ｜ と － がかわる図は、ガーター編みなの@。'],['1目ゴム編み',7,['kpkpkp'],'｜と－が1目ずつで、たてにそろう図は、1目ゴム編みなの@。'],['かのこ編み',8,['kpkpkp','pkpkpk'],'｜と－が、1だんごとに1目ずれる図は、かのこ編みなの@。'],['2目ゴム編み',21,['kkppkk'],'｜と－が2目ずつで、たてにそろう図は、2目ゴム編みなの@。']];
const qPat=()=>QPAT.filter(p=>S.les[p[1]]),QLR=['右から左へ、記号のとおり','左から右へ、記号と逆'];
const QZ={
 sym:{l:0,f(R){const K=Object.keys(QSYM).filter(c=>S.les[QSYM[c][0]]),N=K.filter(c=>c!=='k'&&c!=='p'),c=R.of(N.length&&R.n(1,4)>1?N:K);
  return{ask:'この記号の名前は？',cell:c,...qSort(R,JP[c],...R.mix(K.filter(x=>x!==c)).slice(0,2).map(x=>JP[x])),why:QSYM[c][1],l:QSYM[c][0]}}},
 wide:{l:0,f(R){const w=R.n(4,7);return{ask:'この編み図の横1列には、何目ある？',grid:rep(3,()=>qRow(R,w)),...qNum('目',w,3,w*3),why:`1マスが1目。横にならんだマスを数えると、${w}目なの@。`}}},
 first:{l:0,f(R){return{ask:'1だんめのマスを、どれか1つタップしてね',grid:rep(4,()=>qRow(R,5)),nums:false,tap:r=>r===0,why:'編み地は、下から上へのびる。だから、いちばん下の列が1だんめなの@。'}}},
 how:{l:3,f(R){const n=R.n(2,12),c=R.of('kp'),a=isWS(n)?flip(c):c;return{ask:`2本針で編む、${n}だんめ。このマスは、なにで編む？`,cell:c,opts:['表目','裏目'],ans:a==='k'?0:1,why:`${qPar(n)}。${isWS(n)?'記号と逆に編む':'記号のとおりに編む'}から、${JP[a]}なの@。`,l:isWS(n)?3:2}}},
 dir:{l:3,f(R){const n=R.n(3,14);return{ask:`2本針で編む図の、${n}だんめ。どっちに読む？`,opts:QLR,ans:isWS(n)?1:0,why:`${qPar(n)}。${qSide(n)}はしから、記号${isWS(n)?'と逆':'のとおり'}なの@。`,l:isWS(n)?3:2}}},
 start:{l:3,f(R){const n=R.n(2,5);return{ask:`2本針で編む図の、${n}だんめ。編みはじめのマスをタップしてね`,grid:rep(5,()=>qRow(R,6)),tap:(r,c)=>r===n-1&&c===(isWS(n)?5:0),why:`${qPar(n)}。下から${n}つめの列の、${qSide(n)}はしなの@。`,l:isWS(n)?3:2}}},
 next:{l:4,f(R){const n=R.n(3,12),row=qRow(R,6),j=R.n(1,4),q=read(row,n),c=isWS(n)?5-j:j,m=isWS(n)?5-(j-1):j-1;
  return{ask:`2本針で、${n}だんめを、光っている目まで編んだよ。つぎの目は、なにで編む？`,grid:[row],first:n,mark:[0,m],opts:['表目','裏目'],ans:q[j]==='k'?0:1,why:`${qPar(n)}。${isWS(n)?'左から右へ':'右から左へ'}進むから、つぎの記号は${JP[row[c]]}。${isWS(n)?'逆に':'そのまま'}、${JP[q[j]]}で編むの@。`}}},
 word:{l:4,f(R){let n,row,a,b,c;do{n=R.n(2,9);row=qRow(R,6);a=words(read(row,n));b=words(read(row,n+1));c=words(read(row,n).map(flip))}while(new Set([a,b,c]).size<3);
  return{ask:`2本針で編む図の、${n}だんめ。文章にすると？`,grid:[row],first:n,...qSort(R,a,b,c),why:`${qPar(n)}。${qSide(n)}はしから、記号${isWS(n)?'と逆':'のとおり'}に読むの@。`}}},
 all:{l:5,f(R){const g=S.les[6]&&R.n(0,1),n=R.n(2,11),k=g||!isWS(n);return{ask:`2本針で編む${g?'ガーター':'メリヤス'}編みの、${n}だんめ。何を編む？`,opts:['ぜんぶ表目','ぜんぶ裏目'],ans:k?0:1,why:g?'2本針のガーター編みは、毎だん、ぜんぶ表目なの@。':`${qPar(n)}。メリヤス編みは、表のだんは表目、裏のだんは裏目なの@。`,l:g?6:5}}},
 name:{l:6,ok:()=>qPat().length>1,f(R){const L=qPat(),p=R.of(L);return{ask:'この編み図は、なに編み？',grid:rep(4,i=>p[2][i%p[2].length]),...qSort(R,p[0],...R.mix(L.filter(x=>x!==p)).slice(0,2).map(x=>x[0])),why:p[3],l:p[1]}}},
 find:{l:7,f(R){const p=R.of(qPat().filter(q=>q[1]>5)),g=rep(4,i=>p[2][i%p[2].length]),y=R.n(0,3),x=R.n(0,5);g[y]=[...g[y]].map((c,i)=>i===x?flip(c):c).join('');
  return{ask:`${p[0]}の図に、まちがいが1マスだけあるよ。どのマス？`,grid:g,tap:(r,c)=>r===y&&c===x,why:`${y+1}だんめの、右から${x+1}つめ。まわりのならび方と、ここだけちがうの@。`,l:p[1]}}},
 at:{l:9,f(R){const r=R.n(2,5),c=R.n(2,4);return{ask:`「${r}だんめの、${c}目め」は、どのマス？`,grid:rep(5,()=>qRow(R,5)),cols:true,tap:(a,b)=>a===r-1&&b===c-1,why:'だんは下から、目は右から数えるの@。'}}},
 loop:{l:9,f(R){const t=R.n(2,5);return{ask:`わくの中の4目を、${t}回くり返すよ。はしの目もたして、ぜんぶで何目？`,grid:rep(3,()=>'kkkppk'),rep:[1,4,'4目1模様'],...qNum('目',4*t+2,4*t,4*t+6),why:`4目が${t}回で${4*t}目。そこに、右はしの1目と、左はしの1目をたして、${4*t+2}目なの@。`}}},
 calc:{l:12,f(R){const n=R.n(8,12),a=R.n(1,3),b=R.n(0,a),t=n+a-b;return{ask:`${n}目の編み地。1だんの中で、かけ目を${a}回${b?`、2目一度を${b}回`:''}したよ。何目になる？`,...qNum('目',t,b?n+a+b:n-a,t===n?n-b:n),why:`かけ目${a}回で、${a}目ふえる。${b?`2目一度${b}回で、${b}目へる。`:''}だから、${t}目なの@。`,l:b?12:11}}},
 hole:{l:13,f(R){const A=R.of(['kkolkk','olkkol']),B=R.of(['kolkkk','olkkol']),n=[...A+B].filter(c=>c==='o').length;return{ask:'この図で、穴は何こあく？',grid:['kkkkkk','kkkkkk',A,'kkkkkk',B,'kkkkkk'],...qNum('こ',n,n*2,n+1),why:`穴があくのは、○のところだけ。○は${n}つなの@。`}}},
 over:{l:18,f(R){const c=R.of('RL');return{ask:'この記号で、上（手前）を通るのは？',cell:c,opts:['右の2目','左の2目'],ans:c==='R'?0:1,why:QSYM[c][1],l:QSYM[c][0]}}},
 rope:{l:19,f(R){const d=R.of([4,6]);return{ask:'このなわは、何だんごとに交差する？',grid:rep(d+4,i=>i===2||i===2+d?'pR~~~p':'pkkkkp'),opts:['4だんごと','6だんごと','8だんごと'],ans:d===4?0:1,why:`3だんめと、${3+d}だんめ。${3+d}ひく3で、${d}だんごとなの@。`}}},
 ring:{l:22,f(R){const n=R.n(2,9);return{rnd:1,ask:`輪に編む図の、${n}だんめ。どっちに読む？`,opts:QLR,ans:0,why:'輪に編む時は、いつも表を見ているの@。だから、どのだんも右から左へ、記号のとおり@。'}}},
 size:{l:25,f(R){const a=R.n(10,13),b=a+R.of([-2,2,3]);return{ask:`本のゲージは、10cmで${a}目。自分のためし編みは、${b}目。自分の1目の大きさは、本とくらべると？`,opts:['小さい','大きい'],ans:b>a?0:1,why:b>a?'同じ10cmの中に、たくさん入っている。だから、1目は小さいの@。':'同じ10cmに、少ししか入らない。だから、1目は大きいの@。'}}},
 cast:{l:26,f(R){const g=R.n(10,15),w=R.of([20,30,40]),t=w/10;return{ask:`ゲージは10cmで${g}目。はば${w}cmなら、何目作る？`,...qNum('目',g*t,g*(t-1),g*(t+1)),why:`${w}cmは、10cmの${t}つ分。${g} × ${t} で、${g*t}目なの@。`}}},
 tall:{l:28,f(R){const n=R.n(3,9),w=13-2*Math.floor((n-1)/2);return{ask:`この図の${n}だんめには、何目ある？`,grid:PAT.flag.rows,...qNum('目',w,w-2,13),why:`${n}だんめのマスを、はしから数えると、${w}目。マスのない所は、数えないの@。`}}},
 code:{l:30,f(R){const a=R.of([2,4,6]),c=R.of([3,5,7]);return{ask:`「${a}-1-${c}」は、どういう意味？`,...qSort(R,`${a}だんごとに、1目を、${c}回`,`${c}だんごとに、1目を、${a}回`,`1だんごとに、${a}目を、${c}回`),why:'じゅんばんは、いつも「段、目、回」なの@。'}}},
 slim:{l:30,f(R){const c=R.n(2,5),n=R.n(8,12)*2;return{ask:`${n}目から、両はしを「2-1-${c}」でへらすと、何目のこる？`,...qNum('目',n-2*c,n-c,n-1),why:`右はしで${c}目、左はしでも${c}目。ぜんぶで${2*c}目へるから、${n-2*c}目なの@。`}}},
 hue:{l:36,f(R){const n=R.n(3,10),w=R.of('nw'),t=w==='w'?'白':'夜の色',u=w==='w'?'夜の色':'白',k=isWS(n)?'裏目':'表目',v=isWS(n)?'表目':'裏目',h=[...R.of(['nnwwnn','nwwnnw','nwnnww'])],c=R.of(h.map((x,i)=>x===w?i:-1).filter(i=>i>=0));
  return{ask:`2本針のメリヤス編みで編む、色の図の${n}だんめ。光っている${t}のマスは、どう編む？`,grid:['kkkkkk'],hue:[h.join('')],first:n,mark:[0,c],...qSort(R,`${t}の毛糸で、${k}`,`${t}の毛糸で、${v}`,`${u}の毛糸で、${k}`),why:`色は、図のとおり${t}。${qPar(n)}だから、メリヤス編みは${k}なの@。`}}},
 side:{l:42,f(R){const n=R.n(5,16);return{ask:`2本針で、${n}だんめまで編みおわったよ。つぎに編むのは？`,opts:['表のだん','裏のだん'],ans:n%2,why:`つぎは${n+1}だんめ。${n+1}は${n%2?'偶数だから、裏':'奇数だから、表'}のだんなの@。`}}},
 warm:{l:47,f(R){const m=4*R.n(3,7);return{ask:`手のまわりは、計算で${m}目。2本針で2目ゴム編みを編んで、横をとじるなら、作り目は？`,...qNum('目',m+2,m,m+4),why:`とじる時に、右と左のはしの1目ずつが、内がわにかくれる。だから、2目たして${m+2}目なの@。`}}},
 bind:{l:50,f(R){const v=R.n(0,1);return{ask:`ゴム編みの伏せ止め。つぎの目は、${v?'Vに':'ぽこっと'}見える。どうする？`,opts:['表目で編んで、かぶせる','裏目で編んで、かぶせる'],ans:v?0:1,why:'ゴム編みの伏せ止めは、見えたとおりに編みながら、かぶせるの@。'}}},
 same:{l:53,f(R){const a=R.of([['kkkkkkk','korklok'],['kkkkkkk','kkocokk']]),L=[a[1],'korkkkk','kkkklok','kkoclok','kolorkk','kkokokk','kkrkokk','klkkrkk'],row=R.n(0,1)?a[1]:R.of(L.slice(1)),up=[...row].filter(c=>c==='o').length,dn=[...row].reduce((t,c)=>t+(c==='l'||c==='r'?1:c==='c'?2:0),0),d=up-dn;
  return{ask:'この1だんを編むと、目の数はどうなる？',grid:[row],nums:false,opts:['ふえる','かわらない','へる'],ans:d>0?0:d?2:1,why:`かけ目は${up}つで、${up}目ふえる。${dn?`へらす記号で、${dn}目へる。`:'へらす記号は、ない。'}だから、${d?`${Math.abs(d)}目${d>0?'ふえる':'へる'}`:'かわらない'}の@。`}}},
 rep:{l:54,f(R){const e=R.of([5,7]),n=R.n(2,5);return{ask:`横は「6目」をくり返す模様。はしの目は、右と左を合わせて${e}目。${n}回くり返すなら、作り目は？`,...qNum('目',6*n+e,6*n,6*n+e+6),why:`6 × ${n} で${6*n}目。はしの${e}目をたして、${6*n+e}目なの@。`}}},
 rows:{l:54,f(R){const n=R.n(5,20);return{ask:`6だんで1模様。${n}回くり返して、上と下のふちに4だんずつ編むと、ぜんぶで何だん？`,...qNum('だん',6*n+8,6*n,6*n+4),why:`6 × ${n} で${6*n}だん。ふちは、4だんが2つで8だん。合わせて${6*n+8}だんなの@。`}}},
 miss:{l:56,f(R){const v=R.n(0,1);return{ask:`1模様が6目の、すかし模様。かけ目と2目一度の数は、図では同じ。数えたら、1か所だけ${v?7:5}目だった。わすれたのは？`,opts:['かけ目を1回','2目一度を1回'],ans:v,why:v?'2目一度をわすれると、へるはずの1目が、のこるの@。だから、1目多くなる@。':'かけ目をわすれると、ふえるはずの1目が、ふえないの@。だから、1目少なくなる@。'}}},
 nest:{l:60,f(R){const a=R.n(1,3),k=R.n(2,3),t=R.n(2,4),m=a+2*k;return{ask:`「＊表目${a}、（かけ目、左上2目一度）を${k}回＊ を${t}回」。図のマスは、ぜんぶでいくつ？`,...qNum('マス',m*t,m,(a+2)*t),why:`（ ）の中は2マスで、${k}回だから${2*k}マス。表目の${a}をたして${m}マス。それを${t}回で、${m*t}マスなの@。`}}},
 again:{l:60,f(R){const s=R.of([3,5]),d=R.of([4,6]),j=R.n(0,d-1),n=s+d+j;return{ask:`${s}だんめから${s+d-1}だんめの${d}だんを、2回くり返して編むよ。${n}だんめは、1回めの何だんめと同じ？`,...qNum('だんめ',s+j,s+(j+1)%d,s+(j+2)%d),why:`1回分は${d}だん。${n}から${d}をひいて、${s+j}だんめと同じなの@。`}}},
 ten:{l:59,f(R){const n=R.n(5,30);return{ask:`25目の大きい図を、右から10目・10目・5目に分けたよ。2本針で${n}だんめを編む時、さいしょに見るのは？`,opts:['右はしの10目','まん中の10目','左はしの5目'],ans:isWS(n)?2:0,why:`${qPar(n)}。${qSide(n)}はしから読むから、${isWS(n)?'左はしの5目':'右はしの10目'}なの@。`}}},
 stop:{l:61,f(R){const w=R.n(8,12)*2+1,n=R.n(6,30),d=R.n(3,w-5),a=isWS(n)?w-d:d+1;return{ask:`2本針で編む${w}目の図。${n}だんめを、${d}目まで編んで休んだよ。つぎに読むマスは、右から何目め？`,...qNum('目め',a,isWS(n)?d+1:w-d,a+1),why:`${qPar(n)}。${isWS(n)?`左から${d}目おわって、のこりは${w-d}目。つぎは、右から数えて${a}目め`:`右から${d}目おわったから、つぎは${a}目め`}なの@。`}}},
 lift:{l:66,f(R){const c=R.of('vt');return{ask:'この記号のだんでは、どうする？',cell:c,opts:['目を、編まないでうつすだけ','目をうつして、糸も針にかける'],ans:c==='v'?0:1,why:QSYM[c][1],l:QSYM[c][0]}}},
 span:{l:64,f(R){const n=2*R.n(1,6)+1,c=S.les[66]?R.of('vt'):'v',i=R.n(1,3),up=[...'kkkkk'].map((x,j)=>j===i?c:x).join('');return{ask:'2本針で編む図。光っている記号の目を、編まないでうつすのは、何だんめを編む時？',grid:['kkkkk',up,'kkkkk'],first:n-1,mark:[1,i],...qNum('だんめ',n,n-1,n+1),why:`記号の上のはしは、${n}だんめにある。${n-1}だんめの目を、${n}だんめでうつすの@。`,l:QSYM[c][0]}}},
 pair:{l:66,f(R){const t=R.n(2,5),w=2*t+R.of([1,3]);return{ask:`${w}目の編み地。1だんの中で、引き上げ目を${t}回したよ。そのだんのおわりに、針にかかっているのは何本？`,...qNum('本',w+t,w,w+2*t),why:`目が${w}本と、かけた糸が${t}本で、${w+t}本。でも、糸は目とひと組だから、目の数は${w}目のままなの@。`}}},
 back:{l:66,f(R){const v=R.n(0,1);return{ask:`前の表のだんで、${v?'すべり目':'引き上げ目'}をした所に来たよ。いまは裏のだん。どう編む？`,opts:['うつした目を、裏目で編む','うつした目と、かけた糸を、いっしょに裏目で編む'],ans:v?0:1,why:v?'すべり目は、目だけ。だから、ふつうに裏目なの@。':'引き上げ目は、目と、かけた糸がひと組。2本いっしょに、裏目なの@。',l:v?64:66}}},
 cells:{l:70,f(R){const c=R.of(qCross()),[a,b]=CRX[c];return{ask:'この記号1つで、図のマスをいくつ使う？',cell:c,...qNum('マス',a+b,Math.max(a,b),a+b+2),why:`右の${a}目と、左の${b}目が入れかわる。合わせて、${a+b}マスなの@。`,l:QSYM[c][0]}}},
 hold:{l:70,f(R){const c=R.of(qCross()),[a,,u]=CRX[c];return{ask:`この記号で、なわ編み針にうつした右の${a}目は、どこに休ませる？`,cell:c,opts:['手前','向こうがわ'],ans:u?0:1,why:`切れていない線の下のはしは、${u?'右':'左'}。${u?'右の目が上だから、手前':'右の目は下をくぐるから、向こうがわ'}なの@。`,l:QSYM[c][0]}}},
 under:{l:73,f(R){const c=R.of('DDEEabGH'),p=CRX[c][3];return{ask:'この記号で、下を通る目は、なにで編む？',cell:c,opts:['表目','裏目'],ans:p?1:0,why:p?'下の線の先に、短い横線がついている。だから、裏目なの@。':'下の線の先に、短い横線がない。だから、表目なの@。',l:73}}},
 move:{l:73,f(R){const c=R.of('DE');return{ask:'この記号を編むと、2目のなわは、どっちへ動く？',cell:c,opts:['右へ','左へ'],ans:c==='E'?0:1,why:`切れていない2本の線は、下から上へ、${c==='E'?'右':'左'}にのびている。だから、${c==='E'?'右':'左'}へ動くの@。`,l:73}}},
 turn:{l:74,f(R){const a=R.of([3,5,7]),d=R.of([4,6,8]),k=R.n(3,5),n=a+d*(k-1);return{ask:`なわを、${a}だんめで1回めに交差。そのあとは、${d}だんごとに交差するよ。${k}回めは、何だんめ？`,...qNum('だんめ',n,n-d,n+d),why:`1回めのあとに、あと${k-1}回。${d} × ${k-1} で${d*(k-1)}だん進むから、${a}をたして、${n}だんめなの@。`}}},
 round:{l:79,f(R){const n=R.n(2,16),c=R.of('kp');return{rnd:1,ask:`輪に編む図の、${n}だんめ。このマスは、なにで編む？`,cell:c,opts:['表目','裏目'],ans:c==='k'?0:1,why:`輪は、いつも表を見て編むの@。だから、${n}だんめも、記号のとおり${JP[c]}@。`}}},
 half:{l:79,f(R){const m=4*R.n(8,13);return{ask:`${m}目を、マジックループで半分ずつに分けたよ。1だんおわるのは、何目編んだ時？`,...qNum('目',m,m/2,m*2),why:`手前の${m/2}目を編んだら、くるりと回して、のこりの${m/2}目。ぜんぶで${m}目なの@。`}}},
 noseam:{l:77,f(R){const m=4*R.n(8,13);return{ask:`手のまわりは、計算で${m}目。2目ゴム編みを、とじないで<b>輪に</b>編むなら、作り目は？`,...qNum('目',m,m+2,m-2),why:`輪は、とじないから、はしの2目はいらないの@。${m}は、4でわりきれる@。`}}},
 band:{l:76,f(R){const[a,b,t]=R.of([[6,8,0],[7,8,0],[6,7,0],[5,7,0],[10,12,1],[13,15,1],[2,3,2],[3,4,2]]);return{ask:`毛糸の帯に「棒針 ${a}〜${b}号」。7号の針で編むと、この毛糸は？`,opts:['ちょうどいい','太すぎる','細すぎる'],ans:t,why:t?`号数が大きいほど、太い針と、太い毛糸なの@。7は、${t===1?a+'より小さい':b+'より大きい'}。だから、この毛糸は${t===1?'太':'細'}すぎる@。`:`${a}から${b}の間に、7が入っているの@。`}}},
 bhole:{l:82,f(R){const a=R.n(3,6),b=R.n(2,5);return{ask:'表のだんだよ。ボタン穴があくのは、右から何目め？',grid:['k'.repeat(a)+'ol'+'k'.repeat(b)],first:5,...qNum('目め',a+1,a,a+2),why:`表目が${a}つで、つぎがかけ目。右から${a+1}目めに、穴があくの@。`}}},
 bsize:{l:83,f(R){const d=R.of([15,18,20,22]),v=R.n(0,1);return{ask:`直径${d}mmのボタンを、ためし編みの穴に通したら、${v?'きつくて、通らなかった':'するっと入って、すぐぬけた'}。つぎにためすのは？`,opts:[`${d-3}mmのボタン`,`${d+3}mmのボタン`],ans:v?0:1,why:v?'穴のほうが小さすぎるの@。だから、ボタンを小さくする@。':'穴のほうが大きいの@。ボタンを大きくすると、ぬけにくくなる@。'}}},
 fuse:{l:84,f(R){const k=R.n(2,4),a=R.n(3,5),n=2*a+k;return{ask:`${n}目のだんで、ボタン穴のために、まん中の${k}目を伏せた。針にのこっている目は？`,...qNum('目',n-k,k,n),why:`${n}ひく${k}で、${n-k}目なの@。つぎのだんで巻き目を${k}つ作ると、${n}目にもどる@。`}}},
 fold:{l:85,f(R){const a=2*R.n(6,12),f=2*R.n(4,7);return{ask:`前、うしろ、ふたを、1まいにつなげて編むポーチ。前とうしろは${a}だんずつ、ふたは${f}だん。ぜんぶで、何だん？`,...qNum('だん',2*a+f,a+f,2*(a+f)),why:`前が${a}、うしろも${a}、ふたが${f}。ぜんぶたして、${2*a+f}だんなの@。`}}},
 stay:{l:88,f(R){const w=2*R.n(4,8),k=w-2*R.n(1,3);return{ask:`${w}目の編み地。表のだんで${k}目編んで、引き返したよ。針にかかっているのは、待っている目も入れて何目？`,...qNum('目',w,k,w+k),why:`待っている${w-k}目も、針にかかったままなの@。だから、${w}目のまま@。`}}},
 lap:{l:89,f(R){return{ask:'この印のマスの目は、どうする？',cell:'W',...qSort(R,'編まないで、糸を巻く','表目で編む','となりの目と、いっしょに編む'),why:QSYM.W[1]}}},
 gray:{l:90,f(R){const w=R.n(7,9),k=R.n(2,w-3),n=2*R.n(1,5)+1,m=R.n(0,1);return{ask:`2本針で編む図の、${n+m}だんめ。このだんで編むのは、何目？`,grid:['k'.repeat(k)+'W'+'z'.repeat(w-k-1),'p'.repeat(k)+'z'.repeat(w-k)],first:n,...qNum('目',k,w,k+1),why:`灰色のマスと、矢印のマスは、編まないの@。だから、白いマスだけ数えて${k}目@。`}}},
 pie:{l:91,f(R){const n=R.n(3,11);return{ask:`外がわを8だんずつ編む「1時間分」のかけら。${n}回くり返したら、外がわは何だん？`,...qNum('だん',8*n,2*n,8+n),why:`8 × ${n} で、${8*n}だんなの@。中心は、1回に2だんだけ。だから、丸く曲がっていく@。`}}},
 gusset:{l:95,f(R){const k=R.n(2,6);return{ask:`ミトンのまち。1目から始めて、1回に2目ずつ、${k}回ふやしたよ。まちは何目？`,...qNum('目',2*k+1,2*k,k+1),why:`2 × ${k} で${2*k}目ふえる。はじめの1目をたして、${2*k+1}目なの@。`}}},
 onhold:{l:96,f(R){const m=4*R.n(8,11),g=2*R.n(4,6)+1,t=m+g-1;return{ask:`1周${t}目のミトン。まちの${g}目をべつの糸に休ませて、巻き目を1目作ったよ。針にあるのは何目？`,...qNum('目',m,m-1,m+1),why:`${t} − ${g} で${t-g}目。巻き目の1目をたして、${m}目なの@。`}}},
 taper:{l:97,f(R){const k=R.n(3,7),m=8+4*k;return{ask:`${m}目の輪。1だんで4目ずつ、${k}回へらすと、何目のこる？`,...qNum('目',8,4,12),why:`4 × ${k} で${4*k}目へる。${m} − ${4*k} で、8目なの@。`}}},
 pickup:{l:98,f(R){const a=R.of([9,11,13]),b=R.n(1,3);return{ask:`休ませていた${a}目を針にもどして、ふちから${b}目拾ったよ。親指の輪は、何目？`,...qNum('目',a+b,a,a+b+2),why:`「拾う」は、新しい目を作ること。${a} + ${b} で、${a+b}目なの@。`}}},
 stripe:{l:101,f(R){const r=R.n(0,1),n=R.n(2,5),y=r||n%2===0;return{rnd:!!r,ask:`${r?'輪に':'2本針で'}編む、${n}だんずつのしましま。${n}だん編んだ時、休ませた毛糸は、つぎのだんを編みはじめる所にある？`,opts:['ある','ない。反対のはしにある'],ans:y?0:1,why:r?'輪は、1周するたびに、同じ所へもどるの@。だから、何だんずつでも、毛糸はそこにある@。':`2本針は、2だんで同じはしに帰るの@。${n}は${y?'偶数だから、毛糸のあるはしにいる':'奇数だから、反対のはしに着く'}@。`}}},
 rows:{l:102,f(R){const a=R.n(11,20),n=R.n(6,14);return{ask:`人形のセーターを、${a}だんめから${a+n-1}だんめまで編んだよ。セーターは、ぜんぶで何だん？`,...qNum('だん',n,n-1,n+1),why:`${a+n-1} − ${a} で${n-1}。はじめの${a}だんめも数えるから、1をたして${n}だんなの@。`}}},
 crown:{l:103,f(R){const k=R.n(1,4),m=6*(k+2);return{ask:`${m}目のぼうし。「表目${k}、左上2目一度」を、1周で6回。編みおわると、何目？`,...qNum('目',m-6,m-12,m-1),why:`2目一度が、1周に6回。1回で1目へるから、${m} − 6 で、${m-6}目なの@。`}}},
 mid:{l:105,f(R){const h=2*R.n(5,9)+1,c=(h+1)/2;return{ask:`${2*h}目のつつを、たいらに置いたよ。手前の${h}目の、まん中は何目め？`,...qNum('目め',c,c-1,c+1),why:`${h}から1をひいて、半分にすると${c-1}。両がわに${c-1}目ずつだから、まん中は${c}目めなの@。`}}},
 tomari:{l:108,f(R){const a=2*R.n(20,40),b=2*R.n(2,8);return{ask:`図に「そでつけ止まりまで ${a}だん」。いま、${a-b}だん編みおわったよ。しるしをつけるまで、あと何だん？`,...qNum('だん',b,a-b,b+2),why:`${a} − ${a-b} で、あと${b}だんなの@。そのだんのはしに、しるしの糸をつける@。`}}},
 divide:{l:109,f(R){const h=2*R.n(12,40);return{ask:`輪に編んだ${2*h}目の身ごろを、前とうしろに、半分ずつ分けたよ。うしろだけを、行ったり来たり。針で編むのは何目？`,...qNum('目',h,2*h,h-2),why:`${2*h} ÷ 2 で、${h}目なの@。あとの${h}目は、べつの糸でお休み@。`}}},
 neck:{l:110,f(R){const s=R.n(5,12),k=R.n(2,4),c=2*R.n(3,6),t=2*(s+k)+c;return{ask:`前身ごろは${t}目。まん中の${c}目を伏せて、左右とも「2-1-${k}」でへらすと、かたほうの肩は何目？`,...qNum('目',s,s+k,s+c),why:`${t} − ${c} で${t-c}目。半分にして${s+k}目。そこから${k}目へって、${s}目なの@。`}}},
 pick:{l:111,f(R){const n=4*R.n(4,12);return{ask:`そでの目を、「4だんから3目」で拾うよ。${n}だんの所から、何目拾う？`,...qNum('目',n/4*3,n,n/2),why:`${n}だんの中に、4だんは${n/4}つ。3 × ${n/4} で、${n/4*3}目なの@。`}}},
 around:{l:112,f(R){const w=R.n(36,50);return{ask:`セーターを平らに置いて、身幅は${w}cm。まわりは何cm？`,...qNum('cm',2*w,w,w+10),why:`前とうしろで、2まい分なの@。${w} × 2 で${2*w}cm@。`}}},
 yuki:{l:112,f(R){const w=2*R.n(18,25),s=R.n(38,50);return{ask:`身幅${w}cm、ゆき${w/2+s}cmのセーター。そで丈は何cm？`,...qNum('cm',s,w/2+s-w>0?w/2+s-w:s+4,w/2+s),why:`ゆきから、身幅の半分をひくの@。${w/2+s} − ${w/2} で、${s}cm@。`}}},
 needle:{l:113,f(R){const g=R.n(16,24),d=R.of([-2,2]);return{ask:`本のゲージは、10cmで${g}目。自分のためし編みは${g+d}目。本の目の数で編むなら、つぎは、どんな針でためす？`,opts:['少し太い針','少し細い針'],ans:d>0?0:1,why:d>0?'目が多いのは、1目が小さいから。太い針で、1目を大きくするの@。':'目が少ないのは、1目が大きいから。細い針で、1目を小さくするの@。'}}},
 arm:{l:114,f(R){const a=2*R.n(18,26),b=2*R.n(40,60);return{ask:`着丈は${a+b}だん、そでをつける所は${a}だんのセーター。「そでつけ止まり」は、すそから何だん？`,...qNum('だん',b,a,a+b),why:`${a+b} − ${a} で、${b}だんなの@。`}}},
 balls:{l:115,f(R){const n=R.n(7,12),r=R.of([10,20,30]),y=50*n+r;return{ask:`セーターに、毛糸が${y}gいるよ。1玉50gなら、何玉買う？`,...qNum('玉',n+1,n,n+3),why:`${n}玉だと${50*n}gで、${r}g足りないの@。だから、${n+1}玉@。`}}},
 paren:{l:116,f(R){const a=4*R.n(34,40),b=a+4*R.n(2,3),c=b+4*R.n(2,3),i=R.n(0,2);return{ask:`サイズが（130）140（150）の順の本に、「作り目（${a}）${b}（${c}）目」とある。${[130,140,150][i]}サイズは、何目？`,...qNum('目',[a,b,c][i],a,b,c),why:`いつも、同じ場所の数を読むの@。${i+1}ばんめだから、${[a,b,c][i]}目@。`}}},
 mm:{l:119,f(R){const g=R.of([[13,'6.0'],[14,'6.3'],[15,'6.6']]),m=R.of([7,8]);return{ask:`「${g[0]}号」の針と、「${m}mm」の針。太いのは？`,...qSort(R,`${m}mm`,`${g[0]}号`),why:`${g[0]}号は、${g[1]}mm。だから、${m}mmの方が太いの@。`}}},
 wari:{l:121,f(R){const n=10*R.n(2,5);return{ask:`そでの目を、「10だんから7目」の割合で拾うよ。${n}だんの所から、何目拾う？`,...qNum('目',n/10*7,n/10*7+3,n/2),why:`${n}だんの中に、10だんは${n/10}つ。7 × ${n/10} で、${n/10*7}目なの@。`}}},
 cuff:{l:121,f(R){const k=R.n(4,9);return{ask:`そで口の${3*k}目。「表目1、裏目の左上2目一度」を、だんのおわりまで${k}回くり返すと、何目になる？`,...qNum('目',2*k,3*k-1,k),why:`3目が2目になるのを、${k}回。2 × ${k} で、${2*k}目なの@。`}}},
 dome:{l:122,f(R){const a=R.n(1,9);return{ask:`1目ゴム編み止め。1の目は表目、2の目は裏目。とじ針で${a}の目とつなぐのは、どの目？`,...qNum('の目',a+2,a+1,a+3),why:`となりの目をとばして、${a%2?'表目は表目':'裏目は裏目'}とつなぐの@。だから、${a+2}の目@。`}}},
 domewa:{l:123,f(R){const m=2*R.n(8,20),v=R.n(0,1);return{rnd:1,ask:`${m}目の輪を、1目ゴム編み止め。さいごに、${v?'裏目':'表目'}の${v?m:m-1}の目とつなぐのは？`,...qNum('の目',v?2:1,v?1:2,3),why:`${v?'裏目どうしだから、はじめの裏目の2':'表目どうしだから、はじめの表目の1'}の目なの@。`}}}};
// きょうの問題の種類。まちがえた種類は、3日たったら、もう一度出す。ほかは、さいきん出た3つをよける
function quizPick(d){const L=Object.keys(QZ).filter(k=>S.les[QZ[k].l]&&(!QZ[k].ok||QZ[k].ok()));if(!L.length)return null;
 const H=Object.keys(S.quiz||{}).filter(x=>x<d).sort().map(x=>[x,...String(S.quiz[x]).split('.')]),lastOf={};for(const h of H)lastOf[h[1]]=h;
 const again=L.filter(k=>lastOf[k]&&lastOf[k][2]==='1'&&(unymd(d)-unymd(lastOf[k][0]))/864e5>2.5);if(again.length)return again.sort((a,b)=>lastOf[a][0]<lastOf[b][0]?-1:1)[0];
 const rest=L.filter(k=>!H.slice(-Math.min(3,L.length-1)).some(h=>h[1]===k));return qDice(d+'q').of(rest)}
const quizMake=(k,d)=>{RND=false;return{l:QZ[k].l,...QZ[k].f(qDice(d+k))}},quizDone=(d=ymd())=>!!(S.quiz||{})[d],quizOpen=()=>!quizDone()&&!!quizPick(ymd());
const quizCard=()=>quizOpen()?`<div class="row"><button data-q1="">きょうの1問に答える</button></div>`:quizDone()?'<p class="note">きょうの1問は、できたよ。つぎの問題は、また来た日にね。</p>':'';
function quizGo(){const d=ymd(),k=quizPick(d);if(!k||quizDone())return;cur={l:-1,quiz:d,k,P:quizMake(k,d),st:null};if(page()==='lesson')draw(true);else location.hash='lesson'}
function quizPage(){const{P,quiz:d,k}=cur;RND=!!P.rnd;const st=cur.st=cur.st||{i:0,miss:0,msg:'',ok:false};
 if(st.ok&&!st.end){st.end=1;if(!quizDone(d)){S.quiz={...S.quiz,[d]:k+'.'+(st.miss?1:0)};st.y=1;save()}}
 const top='<div class="top"><button id="map">地図へ</button><b>きょうの1問</b></div>',L=LESSONS[P.l],
  foot=ok=>(ok?`${st.y?`<p class="gain q1-g">${YARN} 毛糸 +${PAY.quiz}</p>`:''}<p class="note">つぎの問題は、また来た日にね。お休みしても、だいじょうぶ。</p>`:'')+(st.miss?`<div class="row"><button id="q-l">${P.l+1}話「${L.name}」を<wbr>読みなおす</button></div>`:'')+(ok?'<div class="row"><button class="go" id="q-x">おわり</button></div>':'');
 askPage(P,st,top,foot,()=>{on('#map',()=>{cur=null;draw(true)});on('#q-x',()=>{cur=null;draw(true);checkBadges()});on('#q-l',()=>{cur={l:P.l,p:0,st:null};draw(true)})})}
