// メリ・ぽちゃまる・ぶどうくん・ぷー（kuma）。1枚の絵を細かい網目で曲げて動かす（呼吸・ゆれ・手ふり・ジャンプ・まばたき）。
// 絵: img/<名前>.webp（ふつう）と <名前>_happy.webp（うれしい）。2枚は顔だけがちがい、体の位置は同じ。
const NAME={meri:'メリ',pocha:'ぽちゃまる',budou:'ぶどうくん',kuma:PU.n},END={meri:'めり',pocha:'ぽちゃ',budou:'ぶど',kuma:PU.e};   // END は語尾。セリフの @ がこれになる
const RIG={                                    // 位置は絵の左上を0、右下を1とした割合
 meri:{L:[.33,.655],R:[.665,.655],y:[.62,.65,.725,.76],reach:.055,neck:.60,eyes:[.404,.458,.596,.458],eye:[.046,.044]},
 pocha:{L:[.36,.735],R:[.64,.735],y:[.668,.70,.785,.83],reach:.07,neck:.57,eyes:[.416,.635,.563,.634],eye:[.022,.024]},
 budou:{L:[.375,.80],R:[.63,.80],y:[.74,.86,.97,1],reach:.10,neck:.45,eyes:[.417,.289,.563,.285],eye:[.021,.017],amp:.4},
 kuma:{L:[.315,.61],R:[.685,.61],y:[.53,.565,.70,.735],reach:.07,neck:.555,eyes:[.393,.383,.603,.383],eye:[.029,.029],amp:.8}};
const chara=(who,joy)=>`<canvas class="chara" width="8" height="8" data-who="${who}" data-joy="${joy?1:0}" role="img" aria-label="${NAME[who]}"></canvas>`;
const still=matchMedia('(prefers-reduced-motion: reduce)'),PIC={},M=new WeakMap();
// ---- 絵を読む順番。いま見えている物を先に読み、見えていない物（横の部屋、ほかの画面の絵、手紙の絵）は、そのあとで読む ----
// picWarm() のあとは、ぜんぶふつうに読む。whenWarm(f) は、見えている物がそろってから f をする
let warmed=false;const warmQ=[],whenWarm=f=>{warmed?f():warmQ.push(f)},saver=()=>!!(navigator.connection&&navigator.connection.saveData);
const picNow=e=>{const d=e.dataset;if(d.bg){e.style.cssText=d.bg;delete d.bg}else{e.src=d.src;delete d.src}};
function picWarm(){if(warmed)return;warmed=true;document.querySelectorAll('.pn [data-src],.pn [data-bg]').forEach(picNow);for(const f of warmQ.splice(0))f()}
addEventListener('load',()=>setTimeout(picWarm,50));addEventListener('pointerdown',picWarm,{once:true,capture:true});setTimeout(picWarm,8000);
const picUrl=(w,s='')=>`img/${w}${s}.webp?v=40261222c`,need=w=>{for(const i of PIC[w])if(!i.src){i.fetchPriority=warmed?'auto':'high';i.src=i.dataset.u}};
for(const w in RIG)PIC[w]=['','_happy'].map(s=>{const i=new Image();i.dataset.u=picUrl(w,s);return i});
whenWarm(()=>{for(const w in PIC)need(w);if(saver())return;document.querySelectorAll('header img,#stall img').forEach(i=>{i.loading='eager'});new Image().src='img/ui/trail.webp?v=1'});
// ---- きせかえ。小物を、もとの絵（2枚とも）に重ねてから動かすので、ジャンプやまばたきでも、ずれない ----
// wrap=くびの物を、体のりんかくで切る（うしろまで、まいて見える） hand=持ち手をかくす手 [よこ, たて, 半径]
// SPOT: 人ごとのつける場所 [よこ, たて, 大きさの倍率]。H=あたま E=め N=くび D=ふく（人ごとに、着られる物がちがう。data.js の FUKU） G=両手（手ぶくろ） Gr=手ぶくろの向き I=持ち物 O=両ほっぺ P=頭にのるお友だち（たては、おしりの場所） Pk=ぼうしをかぶっている時の、お友だちの場所（ぶどうくんは、かた。ぽちゃまるは、大きい頭の上の、ぼうしの横） B=むね C=せなか。場所が2つの物は、右がわを、左右ひっくり返してつける。Gs Os=その大きさの倍率。Ig=手ぶくろをしている時に、持ち物をずらす分（手ぶくろに、かくれないように）
// PLACE: 小物ごとの [よこずれ, たてずれ, はば, かたむき, 'ring'=体をとおす輪]。PLACE_W: その人だけ場所を変える小物
const SPOT={pocha:{H:[.5,.13,1],E:[.489,.632,1],N:[.4935,.70,1],D:[.4935,.70,1],G:[[.307,.713],[.673,.715]],Gs:1,Gr:[-1.3,-1.35],O:[[.374,.672],[.603,.672]],Os:1.1,I:[.70,.70,1],Ig:[.028,-.055],P:[.5,.135,1],Pk:[.235,.265,.88],B:[.415,.845,1],C:[.494,.74,1],grip:[.69,.712]},
 budou:{H:[.5,.19,1],E:[.49,.284,1],N:[.503,.435,1.92],D:[.5,.5,1],G:[[.243,.812],[.76,.812]],Gs:2.25,Gr:[-2.98,.08],O:[[.335,.352],[.648,.350]],Os:1.75,P:[.5,.192,1],Pk:[.178,.53,.82],I:[.80,.62,1.6],B:[.335,.655,1.25],C:[.5,.50,1.32],wrap:1,hand:[.79,.86,.115],grip:[.79,.86]},
 kuma:{H:[.5,.13,1],E:[.498,.383,1],N:[.5,.545,1.3],D:[.5,.5,1],G:[[.247,.652],[.753,.652]],Gs:1.25,Gr:[-2.38,.75],O:[[.338,.428],[.659,.428]],Os:1.2,P:[.5,.137,1],Pk:[.17,.56,.8],I:[.752,.655,1],B:[.395,.672,.95],C:[.5,.60,1.15],Z:[.5,.5,1],U:[.5,.5,1],Y:[.5,.5,1],grip:[.752,.655],hand:[.752,.655,.06],chin:[[.17,.38],[.225,.44],[.26,.482],[.30,.516],[.345,.538],[.40,.552],[.45,.561],[.5,.564]]}};
const PLACE={'rib-red':[.17,.055,.27,.32],'rib-sky':[.17,.055,.27,.32],star:[.19,.09,.17,.25],beret:[.06,.012,.40,.14],cap:[0,.045,.31,0],crownf:[0,.055,.60,0],pins:[.17,.05,.22,0],grad:[0,.015,.40,-.06],king:[0,.012,.28,0],santa:[.02,.04,.33,.05],
 catear:[0,.04,.34,0],bunny:[0,.03,.36,0],straw:[0,.01,.50,-.05],mushhat:[0,.02,.46,.04],frog:[0,.04,.33,0],berry:[0,.03,.33,0],aran:[0,.04,.32,0],kerchief:[0,.02,.50,0],clover:[.19,.07,.17,.2],pomhair:[0,.06,.66,0],flakepin:[.19,.08,.19,.1],wizard:[0,.02,.40,.05],earmuff:[0,.13,.80,0],nightcap:[.03,.03,.40,0],leafband:[0,.055,.60,0],sprout:[0,-.02,.22,0],kanzashi:[.19,.10,.26,0],mochihat:[0,.03,.32,0],sheephat:[0,.03,.44,0],
 tie:[0,.055,.19,0],bell:[0,.055,.34,0],'muff-red':[0,.115,.36,0],'muff-rib':[0,.115,.36,0],'muff-rope':[0,.115,.36,0],lace:[0,.05,.35,0],snood:[0,.06,.38,0],'muff-nordic':[0,.12,.36,0],'muff-pom':[0,.115,.36,0],beads:[0,.075,.34,0],sailor:[0,.09,.37,0],bandana:[0,.09,.35,0],'acorn-n':[0,.085,.34,0],'muff-leaf':[0,.07,.37,0],frill:[0,.055,.36,0],
 wrist:[0,0,.10,0],bangle:[0,0,.12,0],'mitt-red':[0,0,.105,0],'mitt-sky':[0,0,.105,0],'mitt-cat':[0,0,.105,0],'mitt-nordic':[0,0,.105,0],'mitt-berry':[0,0,.105,0],bouquet:[0,.03,.125,.1],yarnbag:[.01,.05,.15,0],candy:[0,.03,.085,.1],wand:[0,.03,.085,.12],
 'ck-rose':[0,0,.082,0],'ck-heart':[0,0,.062,.12],'ck-star':[0,0,.066,.1],'ck-flower':[0,0,.062,0],'ck-guru':[0,0,.056,0],'ck-paw':[0,0,.060,.15],'ck-niji':[0,0,.072,0],'ck-ichigo':[0,0,.060,.1],'ck-keito':[0,0,.066,0],
 'tm-kotori':[0,0,.25,0],'tm-hitsuji':[0,0,.29,0],'tm-usagi':[0,0,.27,0],'tm-koneko':[0,0,.29,0],'tm-hamu':[0,0,.27,0],
 'b-heart':[0,0,.105,-.12],'b-flower':[0,0,.12,0],'b-meri':[0,0,.13,0],'b-yarn':[0,0,.13,0],'b-key':[0,0,.13,0],'b-pocha':[0,0,.13,0],'b-budou':[0,0,.13,0],'b-kuma':[0,0,.13,0],'b-star':[0,0,.12,-.1],'b-mush':[0,0,.105,.1],'b-rosette':[0,.01,.10,0],'b-cookie':[0,0,.12,0],'b-maple':[0,0,.12,-.2],'b-rope':[0,0,.13,0],'b-fuji':[0,0,.13,0],
 'g-round':[0,0,.29,0],'g-heart':[0,.004,.31,0],'g-star':[0,0,.32,0],'g-flower':[0,0,.30,0],
 cape:[0,.02,.60,0],wing:[0,-.03,.74,0],butterfly:[0,-.03,.72,0],leafwing:[0,-.05,.74,0],nightcape:[0,.02,.60,0],bigbow:[0,.05,.62,0],
 oni:[0,.03,.37,0],sakurapin:[.19,.08,.25,.1],kabuto:[0,.045,.38,0],acornhat:[0,.03,.36,0],kabohat:[0,.01,.35,0],'g-sun':[0,0,.29,0],ukiwa:[0,-.035,.50,0],bat:[0,-.05,.74,0],kasa:[.03,-.02,.20,.1],fan:[0,.0,.14,.1],
 'sz-dress':[-0.0003,0.1536,0.6135,0],'sz-dress2':[-0.0003,0.1536,0.6135,0],'sz-dress3':[-0.0003,0.1536,0.6135,0],'sz-veil':[0.0031,0.3596,0.9625,0],'sz-hane':[0.0060,-0.0541,1.0938,0],'sz-neck':[0.0018,0.0750,0.2802,0],'sz-suzuran':[0.0862,-0.0592,0.3123,0],'sz-cuff':[0,0,.125,0],'sz-tear':[-.004,.014,.056,0],
 'mr-hat':[0.004,-0.0433,0.6429,0],'mr-wing':[0,-.255,1.10,0],'mr-neck':[0.0012,0.0548,0.3613,0],'mr-kasa':[0.1797,-0.139,0.2573,0.5],'mr-cuff':[0,0,0.13,0],'mr-hoho':[0,.022,.054,.1],'mr-fuku':[0.0010,0.0896,0.7896,0],'mr-fuku2':[0.0005,0.0703,0.7823,0],'mr-fuku3':[0.0021,0.0667,0.8021,0],
 'ky-ume':[-0.0003,0.1078,0.4531,0],'ky-yuki':[-0.0003,0.1078,0.4531,0],'ky-yagasuri':[-0.0003,0.1094,0.4344,0],'ky-mon':[0.0016,0.1776,0.7969,0],'ky-matsu':[0.0016,0.1776,0.7969,0],'ky-ichi':[0.0016,0.1766,0.7969,0],
 'ut-shima':[0.0000,0.1536,0.5208,0],'ut-parka':[0.0000,0.1536,0.5208,0],'ut-nawa':[0.0000,0.1536,0.5208,0],'ut-yuki':[0.0000,0.1536,0.5208,0],'ut-check':[0.0000,0.1536,0.4958,0],'ut-cardi':[0.0000,0.1536,0.5208,0],'ut-hoshi':[0.0000,0.1536,0.4958,0],
 'kt-nawa':[-0.0005,0.3839,0.3885,0],'kt-moko':[-0.0005,0.3781,0.3885,0],'kt-usagi':[0.0000,0.4005,0.3917,0],'kt-yuki':[-0.0005,0.3771,0.3885,0],'kt-kaeru':[-0.0005,0.3870,0.3885,0],'kt-suni':[-0.0005,0.3974,0.3885,0],
 'pt-denim':[0.0000,0.3052,0.4375,0],'pt-han':[0.0000,0.3005,0.4375,0],'pt-cord':[0.0000,0.3021,0.4375,0],'pt-check':[0.0000,0.3021,0.4375,0],'pt-sweat':[0.0000,0.3052,0.4375,0],'pt-shima':[0.0000,0.3005,0.4375,0],
 'so-fuku':[0.0000,0.2016,0.4958,0],'so-fuku2':[0.0000,0.2016,0.4958,0],'so-fuku3':[0.0000,0.2016,0.4958,0],'ky-nami':[-0.0005,0.2120,0.5219,0],'ky-hinode':[-0.0005,0.2135,0.5219,0],'ky-take':[-0.0005,0.2135,0.5219,0],
 'so-hat':[0,.06,.56,0],'so-neck':[.03,.09,.38,0],'so-cuff':[0,0,.125,0],'so-kaza':[0,-.03,.13,.1],'so-hoho':[0,0,.066,0],'so-pera':[0,-.02,.9,0]};
const PLACE_W={budou:{'so-pera':[0,-.02,.83,0],'mr-hat':[0.0036,-0.064,0.574,0],'mr-wing':[0,-0.0477,0.887,0],'mr-neck':[-0.0005,0.0439,0.4004,0],'mr-kasa':[.0516,-.0403,.2337,0],'mr-cuff':[0,0,0.122,0],'mr-hoho':[0,0,0.05,0.1],'sz-veil':[.003,.299,.83,0],'sz-hane':[0,.07,.80,0],'sz-suzuran':[.055,-.045,.215,0],'sz-cuff':[0,0,.118,0],'sz-tear':[0,.012,.042,0],cap:[0,-.138,.43,0],aran:[0,-.149,.43,0],frog:[0,-.11,.45,0],catear:[0,-.124,.45,0],berry:[0,-.122,.45,0],oni:[0,-.118,.45,0],santa:[.02,-.132,.48,0],nightcap:[.03,-.133,.52,0],acornhat:[0,-.124,.46,0],mushhat:[0,-.125,.56,0],kabohat:[0,-.144,.47,0],mochihat:[0,-.139,.41,0],sheephat:[0,-.09,.55,0],kabuto:[0,-.12,.52,0],beret:[0,-.103,.5,0],grad:[0,-.095,.6,-.03],king:[0,-.063,.37,0],bunny:[0,-.084,.4,0],straw:[0,-.086,.64,-.03],kerchief:[0,-.059,.6,0],wizard:[0,-.136,.58,0],crownf:[0,-.016,.5,0],leafband:[0,-.014,.5,0],sprout:[0,-.104,.22,0],earmuff:[0,.11,.73,0],pomhair:[0,.03,.6,0],'rib-red':[.185,.035,.22,.4],'rib-sky':[.185,.035,.22,.4],star:[.185,.035,.16,.3],clover:[.185,.035,.16,.3],flakepin:[.185,.035,.18,.1],pins:[.2,.035,.2,.1],kanzashi:[.185,.065,.22,.1],sakurapin:[.21,.04,.2,.1],'g-heart':[0,-.002,.29,0],'g-star':[0,-.004,.3,0],'g-flower':[0,-.004,.285,0],wrist:[0,-.032,.1,0],bangle:[0,-.032,.105,0],'muff-red':[0,.09,.355,0],'muff-rib':[0,.09,.355,0],'muff-rope':[0,.09,.355,0],'muff-nordic':[0,.095,.355,0],'muff-pom':[0,.1,.355,0],bell:[0,.062,.335,0],lace:[0,.057,.345,0],frill:[0,.06,.355,0],snood:[0,.07,.38,0],cape:[0,.06,.72,0],nightcape:[0,.06,.72,0],bigbow:[0,.05,.71,0],leafwing:[0,-.05,.72,0],bat:[0,-.05,.72,0],wing:[0,-.03,.72,0],butterfly:[0,-.02,.7,0],ukiwa:[0,.13,.8,0,'ring'],candy:[-.005,.02,.115,.1],wand:[-.005,.01,.115,.12],bouquet:[-.01,0,.17,.1],fan:[-.005,0,.15,.1],kasa:[-.01,-.015,.2,.05],'so-hat':[0,-.092,.48,0],'so-neck':[.018,.066,.33,0],'so-cuff':[0,0,.112,0]},
 kuma:{'so-pera-k':[-0.0005,0.1312,0.4448,0],'cape-k':[0.0000,0.0818,0.3542,0],'nightcape-k':[0.0000,0.0818,0.3542,0],'sz-hane':[.002,-.07,.95,0],'so-hat':[0,.065,.56,0],ukiwa:[0,.13,.62,0,'ring'],'mr-wing':[0,-.19,.98,0],grad:[0,.035,.44,-.05],'g-round':[0,-.003,.384,0],'g-heart':[0,-.003,.384,0],'g-star':[0,-.003,.384,0],'g-flower':[0,-.003,.384,0],'g-sun':[0,.001,.384,0],'muff-red':[0,.0606,.2962,0],'muff-rib':[0,.0616,.2962,0],'muff-rope':[0,.0606,.2962,0],'muff-nordic':[0,.064,.2962,0],'muff-pom':[0,.0644,.2962,0],snood:[0,.0237,.3231,0],'muff-leaf':[0,.025,.3,0],frill:[0,.0246,.2962,0],lace:[0,.0326,.2923,0],bell:[0,.0372,.2808,0],beads:[0,.0354,.2731,0],'acorn-n':[0,.0348,.2769,0],sailor:[0,.0588,.3077,0],bandana:[0,.0558,.2885,0],'sz-neck':[0,.0274,.2769,0],'mr-neck':[0,.0187,.2885,0],'va-neck':[0,.0432,.2731,0],'so-neck':[.0269,.0686,.3538,0],tie:[0,.0408,.1538,0],'mitt-red':[0.0000,0.1443,0.6250,0],'mitt-sky':[0.0000,0.1443,0.6250,0],'mitt-berry':[0.0000,0.1443,0.6250,0],'mitt-nordic':[0.0000,0.1443,0.6250,0],'mitt-cat':[0.0000,0.1443,0.6250,0],wrist:[.0095,-.0125,.0848,.75],bangle:[.0095,-.0125,.088,.75],'sz-cuff':[.0095,-.0125,.09,.75],'mr-cuff':[.0095,-.0125,.085,.75],'so-cuff':[.0095,-.0125,.081,.75],candy:[.0246,-.0796,.13,.3],bouquet:[.0249,-.0682,.175,.35],wand:[.0313,-.0859,.135,.35],'sz-suzuran':[.0781,-.0626,.25,.12],'mr-kasa':[.1074,-.1236,.225,.35],'so-kaza':[.0391,-.107,.18,.35],kasa:[.0154,-.085,.26,.3],fan:[.0305,-.0836,.18,.35],'va-box':[.0588,-.0147,.19,.1],yarnbag:[0,.1013,.2,0]}};
// 絵をかく範囲 [左, 上, はば, 高さ]。1が canvas の1辺。ぼうしの上や、はねの横が切れないように、着ている時だけ、箱の外まで広げてかく（場所や体の大きさはかわらない）。
// はみ出してかけないブラウザでは、少し小さくして、箱の中におさめる
const BOX=[0,0,1,1],SPILL=CSS.supports('object-view-box','inset(0)'),area=(top,over,fx)=>{const u=top<.15?SPILL?.42:Math.max(0,.07-top):fx?.12:0,e=over||fx?.1:0;if(!u&&!e)return BOX;if(SPILL)return[-e,-u,1+e*2,1+u];const l=Math.max(1+u,1+e*2);return[.5-l/2,1-l,l,l]};
// ONTOP=お友だちが、いっしょに頭にのれる物（てっぺんが、あいている）。ほかのぼうしの時は、Pk の場所
const ONTOP=['rib-red','rib-sky','star','clover','flakepin','kanzashi','sakurapin','pins','crownf','leafband','pomhair','earmuff','sz-veil'];
// お友だちは、体の絵には重ねず、体をかいたすぐあとに、頭の動きに合わせて1ぴきずつかく。だから、自分でゆれたり、はねたりできる。おしりの場所は、いつも頭（ぶどうくんのぼうしの時は、かた）についている。
// 笑顔の絵は img/wear/<ID>_s.webp（目と口だけがちがい、形は同じ。tools/forest-art/nikko.py）。のっている人が笑顔の時と、自分ではねた時に出る
// TOMO: お友だちごとの動き [ゆれる大きさ, ゆれる速さ, 息の大きさ, はねる高さ, つづけて何回, 1回の秒数, つぎにはねるまでの秒数（この1〜2倍）]
const TOMO={'tm-kotori':[.05,2.6,.012,.045,3,.26,4],'tm-hitsuji':[.035,1.3,.026,.035,1,.46,6],'tm-usagi':[.03,1.8,.014,.075,2,.38,5],'tm-koneko':[.065,1.1,.018,.045,1,.40,7],'tm-hamu':[.04,3.1,.016,.032,2,.24,4.5]};
// WK=うしろから重ねる順。持ち物の上に手ぶくろなので、手ぶくろでにぎって見える
// FIT=その人の手の形に、べつの絵（<ID>-k.webp。両手で1まい、体の絵と同じ場所）がある手ぶくろ。うわぎの上にかくので、そで口の外にかぶさる
// HIMO=せなかの物の、前に見える肩ひもや、えり（<ID>-k.webp。場所は PLACE_W の <ID>-k）
// LAY=体の前（<ID>-f.webp）と、うしろ（<ID>-b.webp）の、2枚でできている物。大きさも場所も、2枚は同じ。WB=うしろの絵
const LAY=['sz-dress','sz-dress2','sz-dress3','sz-veil'],WI={},WS={},WB={},DR={},WK=['C','D','Z','Y','U','N','O','I','G','B','E','H','P','A'],FIT={kuma:['mitt-red','mitt-sky','mitt-berry','mitt-nordic','mitt-cat']},HIMO={kuma:['so-pera','cape','nightcape']},own_=(w,id)=>!!FIT[w]&&FIT[w].includes(id),wi=(w,id)=>own_(w,id)?id+'-k':id,BARE=WK.map(()=>'').join(),placeOf=(w,id)=>PLACE_W[w]&&PLACE_W[w][id]||PLACE[id];let tryOn=null;                    // tryOn=お店でためしに着ている小物 {who, 種類:小物のID（''は、はずした所）}
// 記録にある、着ている物。20261224d までは、持ち物（I）も手ぶくろと同じ場所（人.G）に入れていた。その記録は、読む時に持ち物として見る（書きかえるのは、つぎに手の物をかえた時。play.js の setWear）。
// 前の版のままのタブや端末が、あとから 人.G に持ち物を入れた時は、新しい方をとる
const wearOf=(w,k)=>{const W=S.wear||{},U=S.u||{},g=W[w+'.G'],i=w+'.I';if('GI'.includes(k)&&ITEM[g]&&ITEM[g].k==='I')return k==='G'?'':i in W&&(U['wear.'+i]||0)>=(U['wear.'+w+'.G']||0)?W[i]:g;return W[w+'.'+k]||''};
const worn=(w,k)=>{if(!canWear(w,k))return'';if(tryOn&&tryOn.who===w&&k in tryOn)return tryOn[k];const has=k=>{const v=wearOf(w,k);return v&&ITEM[v]&&fits(w,ITEM[v])&&owned(ITEM[v])?v:''},v=has(k);
 if(v&&'DUZ'.includes(k)&&canWear(w,'U')){const u=k=>(S.u||{})['wear.'+w+'.'+k]||0,uz=has('U')||has('Z'),d=has('D');if(d&&uz&&(u('D')>=Math.max(has('U')?u('U'):0,has('Z')?u('Z'):0))!==(k==='D'))return''}      // 2台で、べつべつに着せた時は、あとの方
 return v};
function dress(w){if(!SPOT[w])return'';const ids=WK.map(k=>worn(w,k)),at=k=>ids[WK.indexOf(k)],key=ids.join();if((DR[w]?DR[w].key:BARE)===key)return key;
 const L=ids.filter(Boolean).map(id=>WI[wi(w,id)]||(WI[wi(w,id)]=Object.assign(new Image(),{src:`img/wear/${wi(w,id)}${ITEM[id].k==='A'?'-p':LAY.includes(id)?'-f':''}.webp?v=4`})));for(const id of ids)if(LAY.includes(id))L.push(WB[id]||(WB[id]=Object.assign(new Image(),{src:`img/wear/${id}-b.webp?v=4`})));const hm=HIMO[w]&&HIMO[w].includes(at('C'))&&at('C')+'-k';if(hm)L.push(WI[hm]||(WI[hm]=Object.assign(new Image(),{src:`img/wear/${hm}.webp?v=4`})));if(L.some(i=>!i.complete))return DR[w]?DR[w].key:BARE;      // 絵がとどくまで、前の姿のまま
 const P=SPOT[w],h=at('H'),hd=h&&WI[h],hp=hd&&placeOf(w,h),pt=at('P'),pi=pt&&WI[pt],Ps=h&&!ONTOP.includes(h)?P.Pk:P.P;     // ぼうしの上が切れないように、ジャンプの高さをおさえる
 const over=at('C')||at('I')||WB[h],top=Math.min(hd&&hd.naturalWidth?P.H[1]+hp[1]*P.H[2]-hp[2]*P.H[2]*hd.naturalHeight/hd.naturalWidth/2:1,pi&&pi.naturalWidth?Ps[1]-placeOf(w,pt)[2]*Ps[2]*pi.naturalHeight/pi.naturalWidth:1),R=area(top,over,SPILL&&at('A'));
 const pt2=part=>PIC[w].map(base=>paint(w,base,ids,R,part)),Lr=ids.some((id,i)=>id&&'GBEH'.includes(WK[i]))||at('I')&&P.hand;
 // lay=動かす時の重ね（WebGL）。後ろ（はね・ベールの後ろ。うでと、いっしょに曲げない）、体、うきわの前、持ち物（手についたまま、曲げずに回す）、手と手ぶくろ・バッジ・めがね・ぼうし。 pic=ぜんぶ重ねた1まい（WebGL のない端末と、しらべる時）
 let pic=null;const back=at('C')||h&&WB[h],ring=at('C')&&placeOf(w,at('C'))[4]==='ring';
 DR[w]={key,top,R,wide:!!WB[h]||!!at('C')&&placeOf(w,at('C'))[2]*P.C[2]>.8,fx:at('A'),grip:P.grip||[P.I[0],P.I[1]],bud:pi&&pi.naturalWidth?{id:pt,im:pi,sm:WS[pt]||(WS[pt]=Object.assign(new Image(),{src:`img/wear/${pt}_s.webp?v=4`})),x:Ps[0],y:Ps[1],w:placeOf(w,pt)[2]*Ps[2],h:placeOf(w,pt)[2]*Ps[2]*pi.naturalHeight/pi.naturalWidth,r:Ps===P.Pk?-.1:0}:null,
  lay:!GL?[]:[['back',back],['body',1],['ring',ring],['item',at('I')],['top',Lr]].filter(q=>q[1]).map(([part])=>[part,part==='body'?pt2(part):[paint(w,PIC[w][0],ids,R,part)]]),get pic(){return pic||(pic=pt2(''))}};
 if(GL)GL.forget(w);return key}
// 着せた絵をかく。part=重ねのどれか（''は、ぜんぶ）
function paint(w,base,ids,R,part){const P=SPOT[w],at=k=>ids[WK.indexOf(k)],n=640,on=p=>!part||part===p,mk=()=>{const c=document.createElement('canvas');c.width=Math.round(n*R[2]);c.height=Math.round(n*R[3]);const x=c.getContext('2d');x.translate(-R[0]*n,-R[1]*n);return[c,x]},[c,x]=mk();
  const wear=(id,front,im=WI[wi(w,id)])=>{if(!id||!im||!im.naturalWidth)return;const k=ITEM[id].k,[dx,dy,wd,rt,how]=placeOf(w,id),put=(x,px,py,q,r,flip)=>{const a=wd*q*n,b=a*im.naturalHeight/im.naturalWidth*(how==='ring'?.36:1);x.save();x.translate(px*n,py*n);if(flip)x.scale(-1,1);x.rotate(r);if(front){x.beginPath();x.rect(-a,0,a*2,b);x.moveTo(n*.367,0);x.ellipse(0,0,n*.367,b*.26,0,0,Math.PI);x.closePath();x.clip('evenodd')}x.drawImage(im,-a/2,-b/2,a,b);x.restore()};
   if(own_(w,id))return put(x,P.D[0]+dx,P.D[1]+dy,P.D[2],0);
   if(Array.isArray(P[k][0]))return P[k].forEach(([px,py],i)=>put(x,px+(k==='G'?i?-dx:dx:0),py+dy,P[k+'s'],k==='G'?rt||P.Gr[id==='wrist'||id==='bangle'||id==='sz-cuff'||id==='mr-cuff'||id==='so-cuff'?1:0]:rt,i===1));
   const sh=k==='I'&&P.Ig&&id!=='yarnbag'&&at('G')&&ITEM[at('G')].id.startsWith('mitt')?id==='kasa'?[-.012,-.03]:P.Ig:[0,0],[px,py,q]=[P[k][0]+sh[0],P[k][1]+sh[1],P[k][2]],cut=k==='N'&&P.wrap&&id!=='tie';if(!cut)put(x,px+dx*q,py+dy*q,q,rt);
   if(cut){const[c2,y]=mk();put(y,px+dx*q,py+dy*q,q,rt);y.globalCompositeOperation='destination-in';y.drawImage(base,0,0,n,n);x.drawImage(c2,R[0]*n,R[1]*n)}};
  const himo=HIMO[w]&&HIMO[w].includes(at('C'))&&at('C')+'-k',full=id=>{const im=WI[id],[dx,dy,wd]=placeOf(w,id),a=wd*n;if(im&&im.naturalWidth)x.drawImage(im,(P.D[0]+dx)*n-a/2,(P.D[1]+dy)*n-a*im.naturalHeight/im.naturalWidth/2,a,a*im.naturalHeight/im.naturalWidth)};
  // 持ち手をにぎって見えるように、持ち物の上に、手だけをもう一度かく。ふくを着ている時は、手の上のふくも
  const grip=id=>{if(!id||!P.hand||id==='yarnbag'&&!P.chin)return;const[c2,y]=mk(),[hx,hy,hr]=P.hand.map(v=>v*n),g=y.createRadialGradient(hx,hy,hr*.72,hx,hy,hr);g.addColorStop(0,'#000');g.addColorStop(1,'#0000');const m=()=>{y.fillStyle=g;y.fillRect(0,0,n,n)};if(!P.chin){m();y.globalCompositeOperation='source-in'}y.drawImage(base,0,0,n,n);
   for(const k of'DZUG'){if(k==='G'&&!own_(w,at(k)))continue;const f=at(k)&&placeOf(w,at(k)),fi=WI[wi(w,at(k))],o=P[k==='G'?'D':k];if(f){if(!P.chin)y.globalCompositeOperation='source-atop';const a=f[2]*o[2]*n,b=a*fi.naturalHeight/fi.naturalWidth;y.drawImage(fi,(o[0]+f[0])*n-a/2,(o[1]+f[1])*n-b/2,a,b)}}if(P.chin){y.globalCompositeOperation='destination-in';m()}      // ぷーの手ぶくろは、手より大きい
   x.drawImage(c2,R[0]*n,R[1]*n)};
  // 頭が大きい人（ぷー）は、くびの物と、ふくのえりを、あごの下に入れる。顔を、もう一度上にかく
  const chin=()=>{if(!P.chin||!'NDU'.split('').some(at))return;const L=[...P.chin,...P.chin.slice(0,-1).reverse().map(([a,b])=>[2*P.H[0]-a,b])].map(q=>q.map(v=>v*n)),path=()=>{x.beginPath();x.moveTo(...L[0]);for(let i=1;i<L.length-1;i++)x.quadraticCurveTo(...L[i],(L[i][0]+L[i+1][0])/2,(L[i][1]+L[i+1][1])/2);x.lineTo(...L[L.length-1])};
   x.save();path();x.globalCompositeOperation='source-atop';x.strokeStyle='#6b3a0826';x.lineJoin='round';for(const q of[26,18,10]){x.lineWidth=q;x.stroke()}x.restore();x.save();path();x.closePath();x.clip();x.drawImage(base,0,0,n,n);x.restore()};
  const bk=at('C'),h=at('H'),ring=bk&&placeOf(w,bk)[4]==='ring';if(on('back')){wear(bk);if(h)wear(h,0,WB[h]||null)}
  if(on('body')){if(at('D'))wear(at('D'),0,WB[at('D')]||null);x.drawImage(base,0,0,n,n)}
  if(ring&&!part)wear(bk,1);if(on('body')){for(const k of P.chin?'YDZU':'DON')wear(at(k));      // 人が着る時と同じ順番。くつ → つなぎ・着物・ズボン（すそが、くつにかぶさる）→ うわぎ → せなかの物のひも → 手ぶくろ（そで口の外にかぶせる）→ バッジ → くびの物
   if(P.chin){if(himo)full(himo);if(own_(w,at('G')))wear(at('G'));wear(at('B'));wear(at('N'))}chin();if(P.chin)wear(at('O'))}
  if(ring&&part==='ring')wear(bk,1);if(on('item'))wear(at('I'));if(on('top')){grip(at('I'));for(const k of'GBEH')if(!(P.chin&&(k==='B'||k==='G'&&own_(w,at(k)))))wear(at(k))}return c}
const look=w=>DR[w]?DR[w].pic:PIC[w];
const rect=w=>DR[w]?DR[w].R:BOX,ready=w=>PIC[w].every(i=>i.complete&&i.naturalWidth);

// ---- WebGL。使えない端末では、曲げずに絵をそのまま動かす ----
const GL=(()=>{const cv=document.createElement('canvas'),CV=cv.width=cv.height=740;   // 512 × area() の広さまで
 const g=cv.getContext('webgl',{alpha:true,premultipliedAlpha:true,antialias:false});if(!g)return null;
 const vs=`attribute vec2 p;varying vec2 v,t;uniform vec4 b,arm,yy;uniform vec3 k;uniform float neck,reach;uniform vec2 wave;uniform vec4 hold;uniform vec2 rot;uniform vec4 rc;
 void turn(inout vec2 q,vec2 o,float s,float a){float w=smoothstep(0.,reach,(q.x-o.x)*s)*smoothstep(yy.x,yy.y,q.y)*(1.-smoothstep(yy.z,yy.w,q.y));a*=w;vec2 d=q-o;q=o+vec2(d.x*cos(a)-d.y*sin(a),d.x*sin(a)+d.y*cos(a));}
 void main(){vec2 q=rc.xy+p*rc.zw;v=q;t=p;if(rot.y>.5){vec2 d=q-hold.xy;q=hold.zw+vec2(d.x*cos(rot.x)-d.y*sin(rot.x),d.x*sin(rot.x)+d.y*cos(rot.x));q=(q-rc.xy)/rc.zw;gl_Position=vec4(q.x*2.-1.,1.-q.y*2.,0.,1.);return;}
  turn(q,arm.xy,-1.,wave.x);turn(q,arm.zw,1.,wave.y);
  float up=clamp((.92-q.y)/.82,0.,1.),h=smoothstep(neck+.06,neck-.25,q.y);
  q.x+=b.x*up*up+b.y*h*(.4+.6*up);q.y+=b.y*(q.x-.5)*h*.5;
  q=vec2(.5+(q.x-.5)*k.x,.92+(q.y-.92)*k.y-k.z);
  q=(q-rc.xy)/rc.zw;gl_Position=vec4(q.x*2.-1.,1.-q.y*2.,0.,1.);}`;
 const fs=`precision mediump float;varying vec2 v,t;uniform sampler2D a,c;uniform float joy,blink;uniform vec4 eyes;uniform vec2 rs;uniform vec2 eye;
 // まばたき：目のまわりだけを、たてにつぶす。まわりの色をのばすので、すきまは出ない（笑った目は使わない）
 void lid(inout vec2 q,vec2 o){vec2 d=(q-o)/eye;float y=clamp(abs(d.y)/1.3,0.,1.),w=blink*(1.-smoothstep(1.05,1.5,abs(d.x)));if(y<1.)q.y=o.y+sign(d.y)*mix(y,1.-pow(1.-y,6.),w)*1.3*eye.y;}
 void main(){vec2 q=v;lid(q,eyes.xy);lid(q,eyes.zw);gl_FragColor=mix(texture2D(a,t+(q-v)*rs),texture2D(c,t),joy);}`;
 const P=g.createProgram();for(const[t,s]of[[g.VERTEX_SHADER,vs],[g.FRAGMENT_SHADER,fs]]){const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS)){console.warn(g.getShaderInfoLog(o));return null}g.attachShader(P,o)}
 g.linkProgram(P);if(!g.getProgramParameter(P,g.LINK_STATUS))return null;g.useProgram(P);
 const n=36,a=[];for(let y=0;y<n;y++)for(let x=0;x<n;x++){const q=(i,j)=>a.push((x+i)/n,(y+j)/n);q(0,0);q(1,0);q(0,1);q(0,1);q(1,0);q(1,1)}
 g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array(a),g.STATIC_DRAW);const l=g.getAttribLocation(P,'p');g.enableVertexAttribArray(l);g.vertexAttribPointer(l,2,g.FLOAT,false,0,0);
 g.enable(g.BLEND);g.blendFunc(g.ONE,g.ONE_MINUS_SRC_ALPHA);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);
 const u=Object.fromEntries(['b','arm','yy','k','neck','reach','wave','a','c','joy','blink','eyes','eye','rc','rs','hold','rot'].map(x=>[x,g.getUniformLocation(P,x)])),T={};let dead=false;
 cv.addEventListener('webglcontextlost',()=>{dead=true});
 const tex=i=>{const t=g.createTexture();g.bindTexture(g.TEXTURE_2D,t);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,i);for(const[k,v]of[[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE],[g.TEXTURE_MIN_FILTER,g.LINEAR]])g.texParameteri(g.TEXTURE_2D,k,v);return t};
 const load=w=>{const L=T[w]=(DR[w]?DR[w].lay:[['body',PIC[w]]]).map(([part,I])=>[part,I.map(tex)]);if(DR[w])DR[w].lay=DR[w].lay.map(q=>[q[0]]);return L};
 return{cv,forget(w){if(T[w])T[w].forEach(q=>q[1].forEach(t=>g.deleteTexture(t)));T[w]=null},draw(w,W,H,m){if(dead)return false;const r=RIG[w];let L;try{L=T[w]||load(w)}catch(e){dead=true;return false}
  g.viewport(0,CV-H,W,H);g.uniform4f(u.rc,...rect(w));g.uniform2f(u.rs,1/rect(w)[2],1/rect(w)[3]);g.clearColor(0,0,0,0);g.clear(g.COLOR_BUFFER_BIT);
  g.uniform1i(u.a,0);g.uniform1i(u.c,1);g.uniform4f(u.b,m.sway,m.head,0,0);g.uniform4f(u.arm,...r.L,...r.R);g.uniform4f(u.yy,...r.y);g.uniform3f(u.k,m.sx,m.sy,m.up);
  g.uniform1f(u.neck,r.neck);g.uniform1f(u.reach,r.reach);g.uniform4f(u.eyes,...r.eyes);g.uniform2f(u.eye,...r.eye);
  for(const[part,t]of L){const body=part==='body',fix=part==='back'||part==='ring';[0,1].forEach(i=>{g.activeTexture(g.TEXTURE0+i);g.bindTexture(g.TEXTURE_2D,t[i]||t[0])});g.uniform1f(u.joy,body?m.joy:0);g.uniform1f(u.blink,body?m.blink:0);g.uniform2f(u.wave,fix?0:m.wave,fix?0:-m.wave);
   if(part==='item'){const o=DR[w].grip,[x,y,a]=handAt(w,m,...o);g.uniform4f(u.hold,...o,x,y);g.uniform2f(u.rot,a,1)}else g.uniform2f(u.rot,0,0);
   g.drawArrays(g.TRIANGLES,0,n*n*6)}return true}}})();

// ---- お友だち ----
const sstep=(a,b,v)=>{const t=Math.min(1,Math.max(0,(v-a)/(b-a)));return t*t*(3-2*t)};
// 絵の (x, y) が、体の動き f で、どこへ行くか。上の vs の main と同じ計算（うでの所をのぞく）
function warpAt(w,f,x,y){const nk=RIG[w].neck,up=Math.min(1,Math.max(0,(.92-y)/.82)),h=sstep(nk+.06,nk-.25,y);x+=f.sway*up*up+f.head*h*(.4+.6*up);y+=f.head*(x-.5)*h*.5;return[.5+(x-.5)*f.sx,.92+(y-.92)*f.sy-f.up]}
// 右手（見る人から見て右）の (x, y) が、手ふりと体の動きで、どこへ行くか。[よこ, たて, かたむき]。持ち物は、ここを中心に、曲げずに回す
function handAt(w,f,x,y){const r=RIG[w],[ox,oy]=r.R,a=-f.wave*sstep(0,r.reach,x-ox)*sstep(r.y[0],r.y[1],y)*(1-sstep(r.y[2],r.y[3],y)),d=[x-ox,y-oy];return[...warpAt(w,f,ox+d[0]*Math.cos(a)-d[1]*Math.sin(a),oy+d[0]*Math.sin(a)+d[1]*Math.cos(a)),a]}
// はねる動き。s=はじめてからの秒、n=回数、d=1回の秒数。[高さ 0〜1, つぶれ] を返す。しゃがむ → はねる → 着地でつぶれる
const tomoHop=(s,n,d)=>{if(s<0||s>n*d+.34)return[0,0];if(s<.14)return[0,Math.sin(s/.14*Math.PI/2)*.10];s-=.14;if(s<n*d){const q=s%d/d,i=Math.floor(s/d),y=4*q*(1-q);return[y*(1-i*.22),.10-.16*y]}return[0,.10*(1-(s-n*d)/.2)]};
// t=いま（ミリ秒）、mv=0は動きをへらす設定、h=体がジャンプしてからの秒、pe=なでられている強さ、ze=眠りの深さ
function tomoDraw(x,B,w,f,m,t,X,Y,ux,uy,mv,h,pe,ze){const[sa,sv,br,hi,n,d,gap]=TOMO[B.id]||[.04,2,.015,.04,1,.4,6],a=t/1000+m.s*2.3;
 if(m.bn===undefined||t>m.bn+4000)m.bn=t+1200+Math.random()*gap*1000;                             // はじめと、しばらく画面の外にいた後
 if((ze>.05||h<1.7)&&t<m.bn)m.bn=Math.max(m.bn,t+1500);const s=(t-m.bn)/1000;if(s>n*d+.34)m.bn=t+gap*(1+Math.random())*1000;
 const me=tomoHop(s,n,d),him=tomoHop(h-.10,3,.36),up=him[0]*Math.max(.05,hi)*(1-ze),pet=pe*Math.abs(Math.sin(t/140))*.016;      // him=のっている人のジャンプに、少しおくれてついていく
 const sq=mv*(me[1]+him[1]*(1-ze))-mv*Math.sin(a*(ze>.5?1.15:sv*1.2))*br*(1-ze*.4),[px,py]=warpAt(w,f,B.x,B.y),[qx,qy]=warpAt(w,f,B.x,B.y-.12);
 const lift=mv*Math.min(Math.max(me[0]*hi,up)+pet,Math.max(0,py-B.h*1.09-Y)),r=B.r+mv*(Math.atan2(qx-px,py-qy)*.8+Math.sin(a*sv)*sa*(1-ze*.8)+pe*Math.sin(t/110)*.07);
 m.bl=lift;x.save();x.setTransform(ux,0,0,uy,(px-X)*ux,(py-lift-Y)*uy);x.rotate(r);x.scale(1+sq*.8,1-sq);x.drawImage(B.im,-B.w/2,-B.h,B.w,B.h);
 const own=mv&&s>0&&s<n*d+.9?1:0;m.bj=mv?(m.bj||0)+(own-(m.bj||0))*.25:0;const joy=Math.max(m.joy,m.bj);if(joy>.02&&B.sm.complete&&B.sm.naturalWidth){x.globalAlpha=Math.min(1,joy);x.drawImage(B.sm,-B.w/2,-B.h,B.w,B.h)}x.restore()}

// ---- 動き。画面にいる全員を1つのループで描く ----
// 笑顔：タップやジャンプのあとは SMILE ミリ秒、じっとしているときも、ときどき SMILE_SELF ミリ秒。つづけてタップすると、そのぶんのびる
const SMILE=3000,SMILE_SELF=2600,nextSmile=t=>t+7000+Math.random()*7000;
function hop(el){const m=M.get(el);if(m&&!el.dataset.zz){m.hop=performance.now();m.till=m.hop+SMILE}}
function animate(t){
 for(const el of document.querySelectorAll('.chara')){const w=el.dataset.who,box=el.getBoundingClientRect();if(!box.width)continue;if(!ready(w)){need(w);continue}const dk=dress(w);
  let m=M.get(el);if(!m){m={s:{meri:0,pocha:1.7,budou:3.1,kuma:4.4}[w],hop:el.dataset.joy==='1'?t:-9e9,till:el.dataset.joy==='1'?t+SMILE:0,self:nextSmile(t)-4000,arm:0,t,next:t+1200+Math.random()*2500,joy:el.dataset.joy==='1'?1:0,x:el.getContext('2d')};M.set(el,m);el.addEventListener('click',()=>hop(el))}
  if(box.bottom<0||box.top>innerHeight)continue;
  const s=Math.min(512,Math.max(16,Math.round(box.width*Math.min(devicePixelRatio||1,2)))),[X,Y,w1,h1]=rect(w),cw=Math.round(s*w1),ch=Math.round(s*h1),same=el.width===cw&&el.height===ch;
  if(!same){el.width=cw;el.height=ch;const o=SPILL&&w1*h1!==1;el.style.overflow=o?'visible':'';el.style.setProperty('object-view-box',o?`inset(${-Y/h1*100}% ${-X/w1*100}% 0%)`:'')}el.classList.toggle('hat',!!DR[w]&&DR[w].top<0);el.classList.toggle('haba',!!DR[w]&&DR[w].wide);      // haba＝はねやマントで、よこに広い時。お話の枠では、少し小さくする（style.css の .tale）
  
  const zz=el.dataset.zz?1:0;if(zz){m.till=0;m.self=t+4000;m.next=t+1500}      // zz=夜、眠っている（nade.js）
  if(still.matches&&same&&m.drawn&&m.dk===dk&&m.z===zz&&t>m.till+100&&m.joy===(el.dataset.joy==='1'?1:0))continue;
  // ゆっくり息をしているだけの時は、1秒に30回かけば、なめらかに見える（電池と、ほかの動きのため）。ジャンプ、手ふり、笑顔、まばたきの間は、毎回かく
  const joy1=t<m.till||el.dataset.joy==='1';if(same&&m.drawn&&m.dk===dk&&m.z===zz&&t-m.t<28&&t<=m.next&&t<=m.self&&t>m.hop+1700&&!(DR[w]&&DR[w].bud&&!still.matches&&(t>m.bn-40||m.bj>.02))&&!joy1&&m.joy===0&&m.arm<.01)continue;
  const h=(t-m.hop)/1000,mv=still.matches?0:1,a=t/1000+m.s,dt=Math.min(100,t-m.t);m.t=t;
  if(mv&&t>m.self){m.till=Math.max(m.till,t+SMILE_SELF);m.self=nextSmile(t+SMILE_SELF)}
  const glad=t<m.till||el.dataset.joy==='1',arm=h<SMILE/1000||el.dataset.joy==='1'?1:0;
  m.joy+=((glad?1:0)-m.joy)*(1-Math.exp(-dt/(glad?60:170)));m.arm+=(arm-m.arm)*(1-Math.exp(-dt/160));if(Math.abs(m.joy-(glad?1:0))<.02||!mv)m.joy=glad?1:0;
  m.pe=(m.pe||0)+((m.pet||0)-(m.pe||0))*(1-Math.exp(-dt/140));const pe=mv*m.pe,pw=Math.sin(t/150);     // pe=なでられている強さ（nade.js）
  const live=h<1.2?1-h/1.2:0,J=mv*Math.abs(Math.sin(h/1.2*Math.PI*3))*live,sq=mv*Math.cos(h/1.2*Math.PI*6)*.07*live,b=mv*Math.sin(a*(zz?1.15:2.1))*(zz?1.7:1);m.z=zz;m.ze=mv?(m.ze||0)+(zz-(m.ze||0))*(1-Math.exp(-dt/350)):zz;const ze=m.ze;
  if(t>m.next+170)m.next=t+(Math.random()<.2?220:1800+Math.random()*3200);
  const f={sway:mv*Math.sin(a*1.05)*.016*(1-ze)+ze*.022,head:mv*(Math.sin(a*1.05-.7)*.022+Math.sin(a*2.1)*.004)*(1-ze)+ze*.05+pe*(pw*.035+(m.petX||0)*.03),sx:1-b*.007+sq*.8+pe*(.025+pw*.012),sy:1+b*.013-sq-pe*(.045+pw*.015)-ze*.045,up:Math.min(J*.075,DR[w]?Math.max(.012,DR[w].top-Y-.012):1),joy:m.joy,blink:ze>.05?ze*.93:mv&&t>m.next?Math.min(.9,1.4*Math.sin(Math.PI*Math.min(1,(t-m.next)/170))):0,wave:(RIG[w].amp||1)*mv*(m.arm*(.16+Math.sin(t/95)*.24)+(1-m.arm)*b*.05)};
  m.x.clearRect(0,0,cw,ch);
  let gl=1;if(GL&&GL.draw(w,cw,ch,f))m.x.drawImage(GL.cv,0,0,cw,ch,0,0,cw,ch);
  else{gl=0;m.x.save();m.x.scale(cw/w1,ch/h1);m.x.translate(.5-X,.92-f.up-Y);m.x.rotate(f.sway*1.5);m.x.scale(f.sx,f.sy);m.x.drawImage(look(w)[glad?1:0],X-.5,Y-.92,w1,h1);m.x.restore()}
  if(DR[w]&&DR[w].bud)tomoDraw(m.x,DR[w].bud,w,gl?f:{...f,head:0,sway:f.sway*1.28},m,t,X,Y,cw/w1,ch/h1,mv,h,pe,ze);
  if(DR[w]&&DR[w].fx)fxDraw(m.x,DR[w].fx,WI[DR[w].fx],X,Y,cw/w1,m.ft=mv?(m.ft??m.s*9)+dt/1000*(1+m.arm*1.1)*(1-ze*.6):4,1-ze*.45,box.width<120);      // エフェクト（fx.js）。ジャンプの間は元気に、眠っている間はゆっくり、うすく
  m.drawn=true;m.dk=dk}
 requestAnimationFrame(animate)}
requestAnimationFrame(animate);
