// 使い方: NODE_PATH=$(npm root -g) U=http://localhost:8124/boubari-techo/ node site.cjs （サーバーと通知の宛先は、にせ物）
const{chromium}=require('playwright'),assert=require('assert');const U=process.env.U;let n=0;const ok=(c,m)=>{assert(c,m);n++;console.log('ok',m)};
(async()=>{const b=await chromium.launch({channel:'chromium'}),cx=await b.newContext({permissions:['notifications'],viewport:{width:375,height:740},deviceScaleFactor:2});
 const calls=[];let known=true,st=200;const errs=[];
 await cx.route('**/*workers.dev/**',r=>{const p=new URL(r.request().url()).pathname,d=r.request().postDataJSON&&r.request().method()==='POST'?r.request().postDataJSON():null;calls.push([p,d]);
  r.fulfill({status:st,headers:{'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'*'},json:p==='/key'?{key:'BA'}:{ok:st===200,known}})});
 await cx.route(/googleapis|gstatic/,r=>r.abort());
 const pg=await cx.newPage();pg.on('pageerror',e=>errs.push(e.message));
 await pg.addInitScript(()=>{let s=JSON.parse(localStorage.getItem('_s')||'null');const mk=()=>({endpoint:'https://fcm.googleapis.com/fcm/send/T',unsubscribe:async()=>{s=null;localStorage.removeItem('_s');return true}});
  PushManager.prototype.subscribe=async o=>{if(!o.userVisibleOnly)throw 1;s=1;localStorage.setItem('_s','1');return mk()};PushManager.prototype.getSubscription=async()=>s?mk():null;
  window._perm=localStorage.getItem('_p')||'default';window._ask=0;Object.defineProperty(Notification,'permission',{get:()=>window._perm});Notification.requestPermission=async()=>{window._ask++;window._perm='granted';localStorage.setItem('_p','granted');return'granted'}});
 await pg.goto(U+'#log');await pg.waitForSelector('.os');
 const close=async()=>{for(let i=0;i<8;i++){const x=pg.locator('dialog[open] [data-x]').first();if(await x.count())await x.click().catch(()=>{});await pg.waitForTimeout(250)}};await close();
 ok(await pg.getAttribute('#os-b','aria-checked')==='false'&&!calls.length&&await pg.evaluate(()=>_ask)===0,'最初はオフ。許可を聞かず、どこにも送らない');
 ok(!(await pg.evaluate(()=>navigator.serviceWorker.getRegistration('./'))),'オンにするまで係を置かない');
 await pg.locator('.os').scrollIntoViewIfNeeded();await pg.screenshot({path:'/tmp/os-off.png'});
 await pg.click('#os-b');await pg.waitForFunction(()=>document.querySelector('#os-b')?.getAttribute('aria-checked')==='true');
 ok(calls.map(c=>c[0]).join()==='/key,/on'&&calls[1][1].day===null,'オンにすると宛先だけ送る');ok(Object.keys(calls[1][1]).sort().join()==='day,endpoint','送る中身は2つだけ');
 await pg.locator('.os').scrollIntoViewIfNeeded();await pg.screenshot({path:'/tmp/os-on.png'});
 // 通知
 const cdp=await cx.newCDPSession(pg);let rid;cdp.on('ServiceWorker.workerRegistrationUpdated',e=>{for(const r of e.registrations)if(!r.isDeleted)rid=r.registrationId});await cdp.send('ServiceWorker.enable');await pg.waitForTimeout(500);
 const push=async()=>{await cdp.send('ServiceWorker.deliverPushMessage',{origin:new URL(U).origin,registrationId:rid,data:''});await pg.waitForTimeout(700);return pg.evaluate(async()=>{const r=await navigator.serviceWorker.getRegistration('./'),l=await r.getNotifications();const o=l.map(x=>[x.title,x.body,x.tag]);l.forEach(x=>x.close());return o})};
 let g=await push();ok(g.length===1&&/つながった(ぽちゃ|ぶど)！/.test(g[0][1]),'オンの直後のあいさつ '+g[0]);
 const seen=new Set();for(let i=0;i<8;i++){g=await push();assert(g.length===1&&!g[0][1].includes('@'));seen.add(g[0].join(' '))}ok(seen.size>1,'さそうセリフ '+[...seen].join(' / '));
 // 記録
 calls.length=0;await pg.evaluate(()=>{S.pj.t1={n:'マフラー',t:'b',a:1};addRows('t1',3)});await pg.waitForTimeout(500);
 ok(calls.length===1&&calls[0][0]==='/done'&&/^\d{4}-\d\d-\d\d$/.test(calls[0][1].day),'記録したら1回伝える');
 await pg.evaluate(()=>addRows('t1',5));await pg.waitForTimeout(300);ok(calls.length===1,'2回目の記録では送らない');
 const J=await pg.evaluate(()=>new Date(Date.now()+324e5).toISOString().slice(0,10)===ymd());if(J){g=await push();ok(!g.length,'記録した日は、行きちがいで届いても出さない')}
 const rec=await pg.evaluate(()=>localStorage.getItem('amizu.v1'));ok(!/osasoi|endpoint/.test(rec)&&/t1/.test(rec),'記録に通知の物が混ざらない');
 // 電波なし → つぎに開いたとき
 await pg.evaluate(()=>osSet({sent:''}));st=500;calls.length=0;await pg.reload();await pg.waitForTimeout(700);ok(calls.length===1,'失敗しても画面は動く');st=200;known=false;calls.length=0;await pg.reload();await pg.waitForTimeout(700);ok(calls.map(c=>c[0]).join()==='/done,/on','開き直すと伝え直す。消えていたら入れ直す');
 // 係はページの読みこみに手を出さない
 const src=await(await cx.request.get(U+'sw.js')).text();ok(!/addEventListener\('fetch'/.test(src),'読みこみに関わらない');
 await close();await pg.waitForSelector('.os');calls.length=0;await pg.click('#os-b');await pg.waitForFunction(()=>document.querySelector('#os-b')?.getAttribute('aria-checked')==='false');await pg.waitForTimeout(300);ok(calls.map(c=>c[0]).join()==='/off','オフで宛先を消す');
 st=500;await pg.click('#os-b');await pg.waitForTimeout(500);ok(await pg.getAttribute('#os-b','aria-checked')==='false'&&(await pg.textContent('.os-m')).length>5,'失敗したらオフのままで、わけを出す');
 // オフのとき電波がなかった → つぎに開いたときに消す。同じ宛先でオンにし直したら、消さない
 st=200;known=true;const sw=async v=>{await pg.click('#os-b');await pg.waitForFunction(v=>{const b=document.querySelector('#os-b');return b&&!b.disabled&&b.getAttribute('aria-checked')===v},v)};
 await sw('true');st=500;await sw('false');ok(!!(await pg.evaluate(()=>osGet().bye)),'消しそこねた宛先をおぼえる');
 st=200;calls.length=0;await pg.reload();await pg.waitForTimeout(700);ok(calls.map(c=>c[0]).join()==='/off'&&!(await pg.evaluate(()=>osGet().bye)),'つぎに開いたときに宛先を消す');await close();
 await sw('true');st=500;await sw('false');st=200;await sw('true');calls.length=0;await pg.reload();await pg.waitForTimeout(700);ok(!calls.some(c=>c[0]==='/off'),'オンにし直した宛先は消さない');
 ok(!errs.length,'エラーなし '+errs);console.log('全部',n);await b.close()})().catch(e=>{console.error(e);process.exit(1)});
