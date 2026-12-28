/* おさそい通知を出すだけの係。ページやファイルの読みこみには手を出さない（fetch を受け取らない）ので、
   サイトの更新、記録、Googleドライブの保存には関係しない。通知には本文がなく、セリフはここで選ぶ */
const BOX = 'amizu-osasoi';                       // js/osasoi.js と同じ名前。done=記録した日、hello=オンにした直後の目じるし
const API = 'https://boubari-osasoi.ykdtm-home.workers.dev';   // js/osasoi.js と同じ
const TALK = {                                    // p=ぽちゃまる b=ぶどうくん k=ぷー。@ は語尾。責めない、せかさない
  18: { p: ['きょうは編み物しない@？', '毛糸と針、出してみない@？', 'メリのお店の前で、待ってる@！', '1だんだけ、いっしょに編まない@？'],
        b: ['いまから編み物、どう@？', 'ふわふわの毛糸、さわりたい@！', 'ちょっとだけ、編んでみない@？', 'きょうは何を編む@？'],
        k: ['夕やけを見ながら、編まない@？', '毛糸玉が、ころころ、よんでる@！', '歌を1曲うたうあいだだけ、編む@？', '木の上から、手をふってる@！'] },
  19: { p: ['ひと休みに、編み物はどう@？', '5分だけ、いっしょに編まない@？', '編み図の森で、おしゃべりしよう@！', '続き、いっしょに見てみない@？'],
        b: ['いっしょに編むと、楽しい@！', 'すきな色の毛糸、どれ@？', 'ぽちゃまると、森で待ってる@！', '1だんだけでも、うれしい@！'],
        k: ['おなかはいっぱい@？ つぎは、手のおやつ@！', 'のんびり1だん、どう@？', '星を見ながら、編もう@！', '編み図の森で、うたってる@♪'] },
  20: { p: ['ねる前に、1だんだけ編む@？', 'きょうは、のんびりの日でもいい@。また遊ぼう@！', 'もう編んだなら、きろくにつけてほしい@！', 'あったかくして、ちょっとだけ編む@？'],
        b: ['ねる前の編み物、ほっとする@！', 'お休みの日も、だいじ@。また編もう@！', 'もう編んだ@？ きろくで教えてほしい@！', '毛糸をさわるだけでも、いい@！'],
        k: ['ねむい日は、ねるのがいちばん@。またあした@！', 'もう編んだ日は、きろくで教えて@！', 'ねる前の1だん、いいゆめが見られそう@。', 'お休みの日も、いい日@。また歌おう@！'] },
};
const WHO = { p: ['ぽちゃまる', 'ぽちゃ', 'img/pocha.webp'], b: ['ぶどうくん', 'ぶど', 'img/budou.webp'], k: ['ぷー', 'ぷー', 'img/kuma.webp'] };   // k の名前と語尾は、js/data.js の PU と同じにする
const jst = () => new Date(Date.now() + 9 * 3600e3).toISOString();
const any = a => a[Math.floor(Math.random() * a.length)];
async function take(k, del) { const c = await caches.open(BOX), r = await c.match('/' + k); if (r && del) await c.delete('/' + k); return r ? r.text() : ''; }
const tell = (w, t) => self.registration.showNotification(WHO[w][0], {
  body: t.replaceAll('@', WHO[w][1]), icon: WHO[w][2], badge: 'img/badge.png', tag: 'osasoi', renotify: true, lang: 'ja' });

self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('push', e => e.waitUntil((async () => {
  const [kind, at] = (await take('hello', true)).split('|'), now = jst();
  if (kind && Date.now() - at < 120e3) return kind === 'hello' ? tell(any(Object.keys(WHO)), 'つながった@！ これから、ときどきさそう@！') : undefined;
  // 電波がなくてサーバーに伝わっていなくても、もう記録した日はさそわない
  if (await take('done') === now.slice(0, 10)) return;
  const h = Math.min(20, Math.max(18, +now.slice(11, 13))), w = any(Object.keys(WHO));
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
