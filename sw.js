/* おさそい通知を出すだけの係。ページやファイルの読みこみには手を出さない（fetch を受け取らない）ので、
   サイトの更新、記録、Googleドライブの保存には関係しない。通知には本文がなく、セリフはここで選ぶ */
const BOX = 'amizu-osasoi';                       // js/osasoi.js と同じ名前。done=記録した日、hello=オンにした直後の目じるし
const API = 'https://boubari-osasoi.ykdtm-home.workers.dev';   // js/osasoi.js と同じ
const TALK = {                                    // p=ぽちゃまる b=ぶどうくん。@ は語尾。責めない、せかさない
  18: { p: ['きょうは編み物しない@？', '毛糸と針、出してみない@？', 'メリのお店の前で、待ってる@！', '1だんだけ、いっしょに編まない@？'],
        b: ['いまから編み物、どう@？', 'ふわふわの毛糸、さわりたい@！', 'ちょっとだけ、編んでみない@？', 'きょうは何を編む@？'] },
  19: { p: ['ひと休みに、編み物はどう@？', '5分だけ、いっしょに編まない@？', '編み図の森で、おしゃべりしよう@！', '続き、いっしょに見てみない@？'],
        b: ['いっしょに編むと、楽しい@！', 'すきな色の毛糸、どれ@？', 'ぽちゃまると、森で待ってる@！', '1だんだけでも、うれしい@！'] },
  20: { p: ['ねる前に、1だんだけ編む@？', 'きょうは、のんびりの日でもいい@。また遊ぼう@！', 'もう編んだなら、きろくにつけてほしい@！', 'あったかくして、ちょっとだけ編む@？'],
        b: ['ねる前の編み物、ほっとする@！', 'お休みの日も、だいじ@。また編もう@！', 'もう編んだ@？ きろくで教えてほしい@！', '毛糸をさわるだけでも、いい@！'] },
};
const WHO = { p: ['ぽちゃまる', 'ぽちゃ', 'img/pocha.webp'], b: ['ぶどうくん', 'ぶど', 'img/budou.webp'] };
const jst = () => new Date(Date.now() + 9 * 3600e3).toISOString();
const any = a => a[Math.floor(Math.random() * a.length)];
async function take(k, del) { const c = await caches.open(BOX), r = await c.match('/' + k); if (r && del) await c.delete('/' + k); return r ? r.text() : ''; }
const tell = (w, t) => self.registration.showNotification(WHO[w][0], {
  body: t.replaceAll('@', WHO[w][1]), icon: WHO[w][2], badge: 'img/badge.png', tag: 'osasoi', renotify: true, lang: 'ja' });

self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('push', e => e.waitUntil((async () => {
  const [kind, at] = (await take('hello', true)).split('|'), now = jst();
  if (kind && Date.now() - at < 120e3) return kind === 'hello' ? tell(any(['p', 'b']), 'つながった@！ これから、ときどきさそう@！') : undefined;
  // 電波がなくてサーバーに伝わっていなくても、もう記録した日はさそわない
  if (await take('done') === now.slice(0, 10)) return;
  const h = Math.min(20, Math.max(18, +now.slice(11, 13))), w = any(['p', 'b']);
  return tell(w, any(TALK[h][w]));
})()));
self.addEventListener('notificationclick', e => { e.notification.close(); e.waitUntil((async () => {
  const w = (await self.clients.matchAll({ type: 'window', includeUncontrolled: true })).find(c => c.url.startsWith(self.registration.scope));
  if (w) { w.postMessage({ osasoi: 'log' }); try { return await w.focus(); } catch { /* 開き直す */ } }
  return self.clients.openWindow(self.registration.scope + '#log');
})()); });
// 宛先が変わったら、入れかえる
self.addEventListener('pushsubscriptionchange', e => e.waitUntil((async () => {
  const old = e.oldSubscription, post = (p, s) => fetch(API + p, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ endpoint: s.endpoint, day: null }) });
  const sub = e.newSubscription || old && await self.registration.pushManager.subscribe(old.options);
  if (!sub) return;
  if (old && old.endpoint !== sub.endpoint) await post('/off', old).catch(() => {});
  await (await caches.open(BOX)).put('/hello', new Response('again|' + Date.now()));
  await post('/on', sub);
})()));
