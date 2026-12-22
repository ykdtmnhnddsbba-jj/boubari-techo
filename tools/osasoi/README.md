# おさそい通知

18・19・20時（日本時間）に、その日の編んだ記録（段数か時間）がまだない端末へ、ぽちゃまるかぶどうくんがさそう通知を送る。

## 組み込み方（サイトの順番をもらってから）
```
（組み込みずみ）
```
1. `index.html` の `?v=` を次の版に上げる（`js/osasoi.js` も同じ版）
2. テスト: `TZ=Asia/Tokyo NODE_PATH=$(npm root -g) U=http://localhost:8123/ node tests/site.cjs`（19項目）と、いつものテスト
3. `server/` と `tests/` もリポジトリに入れてよい（秘密の物は入っていない）。公開は `docs/公開と確認.md` のとおり
4. 公開後、`sw.js` が開けることと、「きろく」のスイッチを確かめる

## しくみ
- `site/sw.js`: 通知を出す係。セリフはここ（`TALK`）。`fetch` を受け取らないので、ページの読みこみ・更新・記録・ドライブには関係しない。セリフを直したら公開するだけでよい（`?v=` はいらない）
- `site/js/osasoi.js`: 「きろく」の画面のオン・オフ。最初はオフ。押したときだけ許可を聞く。オンかオフかは端末の `amizu.osasoi` に置き、`amizu.v1` やドライブには入れない
- `server/worker.js`: Cloudflare Worker。`worker.min.js` は同じ物を1行にしたもの（画面から貼った物）
- 送る中身は、通知の宛先と「きょう記録した」の日づけだけ。通知に本文はない

## Cloudflare に作った物（2026-12-22、無料プランのまま。ほかの Worker には触っていない）
- Worker `boubari-osasoi`（https://boubari-osasoi.ykdtm-home.workers.dev）
- D1 `boubari-osasoi`（つなぐ名前 `DB`、表は `server/schema.sql`）
- Cron 1つ: `0 9,10,11 * * *`（UTC）。無料は1アカウント5つまで
- 送り主の鍵は、サーバーが初回に自分で作って D1 の `keys` に置いた。消すと全員がオンにし直しになる

## 安全
- 受け付けるのは `ykdtmnhnddsbba-jj.github.io` からだけ。宛先は通知サービス4社だけ。登録のとき実際に1通送り、届かない宛先は断る。20台まで
- オフにすると宛先を消す。通知サービスが「もうない」（404・410）と答えた宛先も消す
- 同じ回に2通は送らない。50分届かなかった通知は消える

## やめるとき
Cloudflare で Worker `boubari-osasoi` と D1 `boubari-osasoi` を消し、サイトから上の変更を外す。
