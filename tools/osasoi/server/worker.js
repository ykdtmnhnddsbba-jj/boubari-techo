/* あみ図の森「おさそい通知」を送るサーバー（Cloudflare Workers）
   置くもの: D1 の表 subs の endpoint（通知の宛先）、done（最後に記録した日）、sent（最後に送った回）と、
   表 keys の、送り主の証明に使う鍵。鍵は初回にサーバーが自分で作り、Cloudflare の外へは出さない（出すのは公開鍵だけ）
   名前、メール、編んだ中身は受け取らない。通知には本文を入れず、セリフは端末の sw.js が選ぶ
   設定: D1 = DB（表は schema.sql）、Cron = 0 9,10,11 * * *（日本時間の18・19・20時） */
const SITE = 'https://ykdtmnhnddsbba-jj.github.io';
const MAX = 20;            // 登録できる端末の数
const TTL = 50 * 60;       // 端末に届かないとき、次の回までに消える
const PUSH_HOSTS = /^(fcm\.googleapis\.com|updates\.push\.services\.mozilla\.com|web\.push\.apple\.com|[a-z0-9-]+\.notify\.windows\.com)$/;

const jst = t => new Date(t + 9 * 3600e3).toISOString();
const b64 = b => btoa(String.fromCharCode(...new Uint8Array(b))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const text64 = s => b64(new TextEncoder().encode(s));

function goodEndpoint(s) {
  if (typeof s !== 'string' || s.length > 1000) return false;
  try {
    const u = new URL(s);
    return u.protocol === 'https:' && !u.port && !u.username && !u.password && PUSH_HOSTS.test(u.hostname);
  } catch { return false; }
}

// 送り主の鍵。まだなければ作る。同時に動いても、残るのは先に入った1つ
let jwk;
async function getKey(env) {
  if (jwk) return jwk;
  const read = () => env.DB.prepare('SELECT jwk FROM keys WHERE id = 1').first('jwk');
  let j = await read();
  if (!j) {
    const { privateKey } = await crypto.subtle.generateKey({ name: 'ECDSA', namedCurve: 'P-256' }, true, ['sign', 'verify']);
    const { kty, crv, x, y, d } = await crypto.subtle.exportKey('jwk', privateKey);
    await env.DB.prepare('INSERT OR IGNORE INTO keys (id, jwk) VALUES (1, ?)').bind(JSON.stringify({ kty, crv, x, y, d })).run();
    j = await read();
  }
  return jwk = JSON.parse(j);
}
function publicKey({ x, y }) {
  const raw = s => atob(s.replace(/-/g, '+').replace(/_/g, '/'));
  return b64(Uint8Array.from(String.fromCharCode(4) + raw(x) + raw(y), c => c.charCodeAt(0)));
}
// 送り主の証明（VAPID、RFC 8292）。宛先のサービスごとに1つ作って使い回す
async function signer(env) {
  const k = await getKey(env), made = {};
  const key = await crypto.subtle.importKey('jwk', k, { name: 'ECDSA', namedCurve: 'P-256' }, false, ['sign']);
  return aud => made[aud] ??= (async () => {
    const body = text64('{"typ":"JWT","alg":"ES256"}') + '.' +
      text64(JSON.stringify({ aud, exp: Math.floor(Date.now() / 1000) + 3600, sub: SITE + '/boubari-techo/' }));
    const sig = await crypto.subtle.sign({ name: 'ECDSA', hash: 'SHA-256' }, key, new TextEncoder().encode(body));
    return `vapid t=${body}.${b64(sig)}, k=${publicKey(k)}`;
  })();
}
async function push(endpoint, sign) {
  const res = await fetch(endpoint, {
    method: 'POST', redirect: 'manual',
    headers: { Authorization: await sign(new URL(endpoint).origin), TTL: String(TTL), Urgency: 'high', Topic: 'osasoi', 'Content-Length': '0' },
  });
  await res.body?.cancel();
  return res.status;
}

async function api(req, env) {
  const path = new URL(req.url).pathname;
  if (req.method === 'GET' && path === '/key') return { key: publicKey(await getKey(env)) };
  if (req.method !== 'POST') return [404];
  const raw = await req.text();
  if (raw.length > 2000) return [413];
  let q;
  try { q = JSON.parse(raw); } catch { return [400]; }
  if (!goodEndpoint(q?.endpoint)) return [400];
  const today = jst(Date.now()).slice(0, 10), done = q.day === today ? today : null;

  if (path === '/off') {
    await env.DB.prepare('DELETE FROM subs WHERE endpoint = ?').bind(q.endpoint).run();
    return { ok: true };
  }
  if (path === '/done') {
    if (!done) return { ok: true, known: true };
    const r = await env.DB.prepare('UPDATE subs SET done = ? WHERE endpoint = ?').bind(done, q.endpoint).run();
    return { ok: true, known: r.meta.changes > 0 };
  }
  if (path === '/on') {
    const { n } = await env.DB.prepare('SELECT COUNT(*) AS n FROM subs WHERE endpoint <> ?').bind(q.endpoint).first();
    if (n >= MAX) return [409];
    // 本当に届く宛先だけを登録する。にせの宛先は、ここで断られる
    const s = await push(q.endpoint, await signer(env));
    if (s < 200 || s > 299) { console.log('welcome push refused', s); return [502]; }
    const r = await env.DB.prepare(
      `INSERT INTO subs (endpoint, done) SELECT ?1, ?2 WHERE (SELECT COUNT(*) FROM subs WHERE endpoint <> ?1) < ?3
       ON CONFLICT (endpoint) DO UPDATE SET done = COALESCE(excluded.done, done)`).bind(q.endpoint, done, MAX).run();
    return r.meta.changes ? { ok: true } : [409];
  }
  return [404];
}

export default {
  async fetch(req, env) {
    if (req.headers.get('Origin') !== SITE) return new Response(null, { status: 403 });
    const h = { 'Access-Control-Allow-Origin': SITE, Vary: 'Origin', 'Cache-Control': 'no-store' };
    if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: { ...h, 'Access-Control-Allow-Methods': 'GET, POST', 'Access-Control-Allow-Headers': 'Content-Type', 'Access-Control-Max-Age': '86400' } });
    let r;
    try { r = await api(req, env); } catch (e) { console.error(e); r = [500]; }
    return Array.isArray(r) ? Response.json({ ok: false }, { status: r[0], headers: h }) : Response.json(r, { headers: h });
  },

  async scheduled(event, env) {
    const now = jst(event.scheduledTime), day = now.slice(0, 10), slot = now.slice(0, 13);
    const { results } = await env.DB.prepare('SELECT endpoint FROM subs WHERE done IS NOT ? AND sent IS NOT ? LIMIT ?').bind(day, slot, MAX).all();
    if (!results.length) return;
    const sign = await signer(env);
    // 先に「送った」と書く。同じ回が2度動いても、2通は届かない
    await env.DB.prepare('UPDATE subs SET sent = ? WHERE done IS NOT ? AND sent IS NOT ?').bind(slot, day, slot).run();
    const st = await Promise.all(results.map(r => push(r.endpoint, sign).catch(() => 0)));
    // もう使われていない宛先は消す
    const gone = results.filter((_, i) => st[i] === 404 || st[i] === 410);
    if (gone.length) await env.DB.batch(gone.map(r => env.DB.prepare('DELETE FROM subs WHERE endpoint = ?').bind(r.endpoint)));
    console.log(slot, 'status', st.join(','));
  },
};
