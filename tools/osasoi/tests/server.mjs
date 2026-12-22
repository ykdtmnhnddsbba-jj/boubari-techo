// 使い方: node server.mjs （wrangler を入れたフォルダーを NODE_PATH ではなく W で渡す）
import { createRequire } from 'module'; import fs from 'fs'; import assert from 'assert';
const { Miniflare, Response } = createRequire(process.env.W + '/x.js')('miniflare');
const hits = []; let status = u => 201;
const mf = new Miniflare({ modules: true, script: fs.readFileSync(new URL('../server/worker.js', import.meta.url), 'utf8'), compatibilityDate: '2026-08-01',
  d1Databases: ['DB'], unsafeTriggerHandlers: true,
  outboundService: r => { hits.push({ url: r.url, h: Object.fromEntries(r.headers) }); return new Response(null, { status: status(r.url) }); } });
const db = await mf.getD1Database('DB'); for (const q of fs.readFileSync(new URL('../server/schema.sql', import.meta.url), 'utf8').trim().split('\n')) await db.prepare(q).run();
const O = 'https://ykdtmnhnddsbba-jj.github.io', E = i => 'https://fcm.googleapis.com/fcm/send/' + i;
const call = (p, b, o = O) => mf.dispatchFetch('https://w.test' + p, b === undefined ? { headers: { Origin: o } } : { method: 'POST', headers: { Origin: o, 'Content-Type': 'application/json' }, body: JSON.stringify(b) });
const rows = async () => (await db.prepare('SELECT * FROM subs ORDER BY endpoint').all()).results;
const w = await mf.getWorker(); const cron = t => w.scheduled({ scheduledTime: new Date(t), cron: '0 9,10,11 * * *' });
let n = 0; const ok = (c, m) => { assert(c, m); n++; };
const today = new Date(Date.now() + 9 * 3600e3).toISOString().slice(0, 10), T = h => today + 'T' + h + ':00:00Z';
ok((await call('/key', undefined, 'https://evil.example')).status === 403, 'よそのサイトは断る');
ok((await mf.dispatchFetch('https://w.test/key')).status === 403, 'Origin なしは断る');
const ks = await Promise.all([1, 2, 3].map(async () => (await (await call('/key')).json()).key)), key = ks[0]; ok(new Set(ks).size === 1, '鍵は1つだけできる'); ok(!('d' in await (await call('/key')).json()), '秘密の鍵は返さない'); ok(Buffer.from(key, 'base64url').length === 65 && Buffer.from(key, 'base64url')[0] === 4, '公開鍵の形');
for (const bad of ['http://fcm.googleapis.com/x', 'https://example.com/x', 'https://fcm.googleapis.com.evil.example/x', 'https://a@fcm.googleapis.com/x', 'https://fcm.googleapis.com:8443/x', 5, null])
  ok((await call('/on', { endpoint: bad })).status === 400, 'だめな宛先 ' + bad);
ok(hits.length === 0, 'だめな宛先には送らない');
status = () => 404; ok((await call('/on', { endpoint: E('fake') })).status === 502 && !(await rows()).length, 'にせの宛先は登録しない'); status = () => 201;
ok((await call('/on', { endpoint: E('a') })).status === 200 && (await rows()).length === 1, '登録');
// 署名を公開鍵で検証
const a = hits.at(-1).h.authorization, m = a.match(/^vapid t=([^.]+\.[^.]+)\.([^,]+), k=(.+)$/); ok(m && m[3] === key, '見出しの形');
ok(await crypto.subtle.verify({ name: 'ECDSA', hash: 'SHA-256' }, await crypto.subtle.importKey('raw', Buffer.from(key, 'base64url'), { name: 'ECDSA', namedCurve: 'P-256' }, false, ['verify']), Buffer.from(m[2], 'base64url'), Buffer.from(m[1])), '署名が正しい');
const c = JSON.parse(Buffer.from(m[1].split('.')[1], 'base64url')); ok(c.aud === 'https://fcm.googleapis.com' && c.exp > Date.now() / 1000 && c.exp < Date.now() / 1000 + 86400 && !/@/.test(c.sub), '証明の中身');
await call('/on', { endpoint: E('b') }); hits.length = 0;
await cron(T('09')); ok(hits.length === 2, '18時に2台'); await cron(T('09')); ok(hits.length === 2, '同じ回は1度だけ');
ok((await (await call('/done', { endpoint: E('a'), day: '2020-01-01' })).json()).ok && !(await rows())[0].done, '古い日は無視');
await call('/done', { endpoint: E('a'), day: today }); hits.length = 0;
await cron(T('10')); ok(hits.length === 1 && hits[0].url === E('b'), '記録した端末には送らない');
await cron(T('11')); ok(hits.length === 2, '20時');
hits.length = 0; await cron(new Date(Date.parse(T('09')) + 86400e3).toISOString()); ok(hits.length === 2, '次の日はまた送る');
ok((await (await call('/done', { endpoint: E('zz'), day: today })).json()).known === false, '知らない宛先');
status = u => u === E('b') ? 410 : 500; await cron(new Date(Date.parse(T('10')) + 86400e3).toISOString()); ok((await rows()).map(r => r.endpoint).join() === E('a'), '消えた宛先だけ消す'); status = () => 201;
await call('/off', { endpoint: E('a') }); ok(!(await rows()).length, 'オフで宛先が消える');
const many = await Promise.all(Array.from({ length: 25 }, (_, i) => call('/on', { endpoint: E('m' + i) }))); ok((await rows()).length === 20 && many.filter(r => r.status === 409).length === 5, '20台まで');
ok((await call('/on', { endpoint: E('m0').replace('m0', (await rows())[0].endpoint.split('/').pop()) })).status === 200, '登録ずみは入れ直せる');
ok((await mf.dispatchFetch('https://w.test/on', { method: 'OPTIONS', headers: { Origin: O } })).status === 204, '前の確認');
console.log('ok', n); await mf.dispose();
