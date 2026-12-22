# あみ図の森

棒針編みの編み図の読み方を、最初の一歩から学ぶサイト。サーバーなしの静的ページ。

- `js/chart.js` … 編み図データ、文章への変換、編み地の絵。1つのデータから図・文章・絵が出る
- `js/lessons.js` … レッスンの中身。1ページに1つのこと
- `js/chara.js` … メリとぽちゃまるの動き。`img/` の絵を WebGL の網目で曲げる。語尾もここ（セリフの `@`）
- `js/app.js` … 画面。記録は端末の localStorage `amizu.v1`

編み図は下の段が先頭、文字は右の目から左の目の順。k=表目、p=裏目（表から見た記号）。1だんめは作り目、偶数だんは裏のだん。
ファイルを変えたら `index.html` の `?v=` を上げる。

記録は端末（localStorage `amizu.v1`）に残り、右上からつなぐと Google ドライブの `boubari-progress.json` にも保存する（`js/cloud.js`。ログインは手帖共通の `portal/lib/techo-google.js`）。
リダイレクト URI に `https://ykdtmnhnddsbba-jj.github.io/boubari-techo/` の登録が要る。
