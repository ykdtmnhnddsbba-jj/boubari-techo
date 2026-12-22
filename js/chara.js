// メリとぽちゃまるの絵と動き。class の a-… が動く部品（呼吸 body、まばたき eyes、腕 armL/armR、頭のゆれ head）
const eye=(x,y,r)=>`<g><circle cx="${x}" cy="${y}" r="${r}" fill="#33211c"/><circle cx="${x+r*.32}" cy="${y-r*.36}" r="${r*.38}" fill="#fff"/><circle cx="${x-r*.35}" cy="${y+r*.4}" r="${r*.18}" fill="#fff" opacity=".85"/></g>`;
const smile=(x,y,r)=>`<path d="M${x-r} ${y+r*.4}q${r} ${-r*1.7} ${r*2} 0" fill="none" stroke="#33211c" stroke-width="3" stroke-linecap="round"/>`;
// 背中のとげ。頭のまわりにぐるっと
const spikes=(n,cx,cy,R,Ry,r0,c)=>{const p=[];for(let i=0;i<=n*2;i++){const a=Math.PI*(.86+i/(n*2)*1.28),k=i%2;p.push(`${(cx+Math.cos(a)*(k?R:r0)).toFixed(1)} ${(cy+Math.sin(a)*(k?Ry:r0*.9)).toFixed(1)}`)}
 return`<path d="M${p.join('L')}Z" fill="${c}" stroke="${c}" stroke-width="4" stroke-linejoin="round"/>`};
const needle=(x,y,a,c)=>`<g transform="translate(${x} ${y}) rotate(${a})"><path d="M0 0V-24" stroke="#d9a566" stroke-width="4" stroke-linecap="round"/><circle cy="-26" r="5.500" fill="${c}"/><circle cx="-1.500" cy="-28" r="1.600" fill="#fff" opacity=".7"/></g>`;
const ART={
 meri:()=>`<g class="a-body"><ellipse cx="60" cy="96" rx="25" ry="19" fill="#8a5a3c"/><ellipse cx="60" cy="98" rx="17" ry="14" fill="#fbe7c9"/><ellipse cx="48" cy="114" rx="8" ry="5" fill="#e9b98d"/><ellipse cx="72" cy="114" rx="8" ry="5" fill="#e9b98d"/>
  <g class="a-armL" style="transform-origin:40px 90px"><ellipse cx="35" cy="95" rx="6" ry="9" fill="#e9b98d" transform="rotate(28 35 95)"/></g><g class="a-armR" style="transform-origin:80px 90px"><ellipse cx="85" cy="95" rx="6" ry="9" fill="#e9b98d" transform="rotate(-28 85 95)"/></g>
  <g class="a-head" style="transform-origin:60px 88px">${needle(34,14,-28,'#c93a56')}${needle(60,6,0,'#ffd166')}${needle(86,14,28,'#5aa9a0')}${spikes(19,60,58,60,55,42,'#6f452e')}${spikes(16,60,57,50,46,34,'#8a5a3c')}<ellipse cx="60" cy="58" rx="42" ry="33" fill="#8a5a3c"/>
  <circle cx="29" cy="40" r="9" fill="#a8744f"/><circle cx="29" cy="40" r="5" fill="#f4b3a6"/><circle cx="91" cy="40" r="9" fill="#a8744f"/><circle cx="91" cy="40" r="5" fill="#f4b3a6"/>
  <path d="M60 48C50 30 22 38 22 62c0 18 18 27 38 27s38-9 38-27c0-24-28-32-38-14Z" fill="#fbe7c9"/><ellipse cx="31" cy="72" rx="8" ry="5" fill="#f79c98" opacity=".75"/><ellipse cx="89" cy="72" rx="8" ry="5" fill="#f79c98" opacity=".75"/>
  <g class="a-eyes" style="transform-origin:60px 61px">${eye(41,61,8)}${eye(79,61,8)}</g><g class="a-joy" display="none">${smile(41,61,8)}${smile(79,61,8)}</g>
  <ellipse cx="60" cy="69" rx="4.500" ry="3.500" fill="#5b3328"/><path d="M53 75q3.500 5 7 0q3.500 5 7 0" fill="none" stroke="#5b3328" stroke-width="2.500" stroke-linecap="round"/></g>
  <path d="M38 86q22 13 44 0q4 7-1 10q-21 11-42 0q-5-3-1-10Z" fill="#2f7a57"/><path d="M74 95l9 2 1 17q-6 3-11 0Z" fill="#2f7a57"/><path d="M44 92l3 4 3-3M54 95l3 4 3-4M64 95l3 3 3-4M76 102l3 3 3-3" fill="none" stroke="#7fc29c" stroke-width="2" stroke-linecap="round"/></g>`,
 pocha:()=>`<g class="a-body"><path d="M39 66c-4 16-13 24-11 38 2 12 14 15 32 15s30-3 32-15c2-14-7-22-11-38Z" fill="#c4e79a"/><path d="M33 100c3 12 14 15 27 15s24-3 27-15c2 14-9 19-27 19s-29-5-27-19Z" fill="#a9d57f"/>
  <g class="a-armL" style="transform-origin:32px 92px"><ellipse cx="26" cy="95" rx="6" ry="9" fill="#b5dd8b" transform="rotate(40 26 95)"/></g><g class="a-armR" style="transform-origin:88px 92px"><ellipse cx="94" cy="95" rx="6" ry="9" fill="#b5dd8b" transform="rotate(-40 94 95)"/></g>
  <g class="a-head" style="transform-origin:60px 70px"><circle cx="24" cy="50" r="18" fill="#3b8f4a"/><circle cx="96" cy="50" r="18" fill="#3b8f4a"/><circle cx="38" cy="29" r="20" fill="#46a155"/><circle cx="82" cy="29" r="20" fill="#46a155"/><circle cx="60" cy="21" r="20" fill="#56b563"/><circle cx="44" cy="50" r="19" fill="#46a155"/><circle cx="76" cy="50" r="19" fill="#46a155"/><circle cx="60" cy="42" r="19" fill="#56b563"/>
  ${[[52,14],[66,20],[34,24],[86,24],[20,46],[99,46],[46,42],[73,42],[60,34]].map(([x,y])=>`<circle cx="${x}" cy="${y}" r="3.500" fill="#8fd48f"/>`).join('')}<path d="M88 12q10-10 16 0q-6 9-16 0Z" fill="#c4e79a"/></g>
  <ellipse cx="37" cy="87" rx="7" ry="4.500" fill="#f79c98" opacity=".75"/><ellipse cx="83" cy="87" rx="7" ry="4.500" fill="#f79c98" opacity=".75"/><g class="a-eyes" style="transform-origin:60px 78px">${eye(46,78,6.5)}${eye(74,78,6.5)}</g><g class="a-joy" display="none">${smile(46,78,7)}${smile(74,78,7)}</g>
  <path d="M54 85q6 8 12 0Z" fill="#c8515c" stroke="#33211c" stroke-width="2" stroke-linejoin="round"/>
  <path d="M34 97q26 11 52 0l2 8q-28 12-56 0Z" fill="#f2b33d"/><path d="M42 103l3 3 3-3M55 106l3 3 3-3M69 105l3 3 3-3" fill="none" stroke="#fbe0a0" stroke-width="2" stroke-linecap="round"/></g>`};
const NAME={meri:'メリ',pocha:'ぽちゃまる'};
const chara=(who,joy)=>`<svg class="chara" data-who="${who}" data-joy="${joy?1:0}" viewBox="-6 -30 132 152" role="img" aria-label="${NAME[who]}">${ART[who]()}</svg>`;
// 動き。全員を1つのループで動かす
const still=matchMedia('(prefers-reduced-motion: reduce)');
const M=new WeakMap();
function hop(el){const m=M.get(el);if(m)m.hop=performance.now()}
function animate(t){
 for(const el of document.querySelectorAll('.chara')){
  let m=M.get(el);if(!m){const g=c=>el.querySelector('.a-'+c);m={s:el.dataset.who==='meri'?0:1.7,hop:el.dataset.joy==='1'?t:-9e9,next:t+1500+Math.random()*2500,body:g('body'),head:g('head'),eyes:g('eyes'),joy:g('joy'),L:g('armL'),R:g('armR')};
   m.body.style.transformOrigin='60px 118px';M.set(el,m);el.addEventListener('click',()=>hop(el))}
  const h=(t-m.hop)/1000,joy=h<1.6||el.dataset.joy==='1';m.eyes.setAttribute('display',joy?'none':'');m.joy.setAttribute('display',joy?'':'none');
  if(still.matches)continue;
  const a=t/1000+m.s,b=Math.sin(a*2.2),J=h<1.2?Math.abs(Math.sin(h/1.2*Math.PI*3))*(1-h/1.3):0,sq=h<1.2?Math.cos(h/1.2*Math.PI*6)*.05*(1-h/1.2):0;
  m.body.style.transform=`translateY(${(-J*15).toFixed(2)}px) scale(${(1-b*.012+sq).toFixed(4)},${(1+b*.02-sq).toFixed(4)})`;
  m.head.style.transform=`rotate(${(Math.sin(a*1.1)*2.4).toFixed(2)}deg) translateY(${(b*.8).toFixed(2)}px)`;
  const w=joy?Math.sin(t/90)*16+24:b*5;m.L.style.transform=`rotate(${w.toFixed(1)}deg)`;m.R.style.transform=`rotate(${(-w).toFixed(1)}deg)`;
  if(t>m.next+140)m.next=t+(Math.random()<.2?200:1800+Math.random()*3200);
  const k=t>m.next?Math.abs((t-m.next)/70-1):1;m.eyes.style.transform=`scaleY(${Math.max(.08,k).toFixed(2)})`}
 requestAnimationFrame(animate)}
requestAnimationFrame(animate);
