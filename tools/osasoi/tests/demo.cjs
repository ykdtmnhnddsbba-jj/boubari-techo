// 見本モードで、通知の登録や連絡が動かないか。U=http://localhost:8123/ node demo.cjs
const{chromium}=require('playwright'),assert=require('assert');(async()=>{const b=await chromium.launch({channel:'chromium'}),cx=await b.newContext({permissions:['notifications'],viewport:{width:375,height:740}});const net=[],err=[];
 cx.on('request',r=>{if(/workers\.dev|sw\.js/.test(r.url()))net.push(r.url())});await cx.route(/googleapis|gstatic/,r=>r.abort());const p=await cx.newPage();p.on('pageerror',e=>err.push(e.message));
 await p.addInitScript(()=>{window._ask=0;const f=Notification.requestPermission;Notification.requestPermission=()=>{window._ask++;return f.call(Notification)}});
 await p.goto(process.env.U+'dev.html?s=month#log');await p.waitForSelector('.os');for(let i=0;i<8;i++){const x=p.locator('dialog[open] [data-x]').first();if(await x.count())await x.click().catch(()=>{});await p.waitForTimeout(200)}
 await p.evaluate(()=>addRows(Object.keys(S.pj)[0],3));await p.waitForTimeout(400);await p.click('#os-b');await p.waitForTimeout(500);
 const r=await p.evaluate(async()=>({ask:_ask,sw:(await navigator.serviceWorker.getRegistrations()).length,box:await caches.keys(),msg:document.querySelector('.os-m').textContent,on:document.querySelector('#os-b').getAttribute('aria-checked')}));
 console.log(JSON.stringify({net,err,...r}));assert(!net.length&&!err.length&&!r.ask&&!r.sw&&!r.box.length&&r.on==='false'&&r.msg);console.log('ok 見本モード');await b.close()})().catch(e=>{console.error(e);process.exit(1)});
