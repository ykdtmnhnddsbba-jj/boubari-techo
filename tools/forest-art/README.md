# あみ図の森 絵の作り方

森・看板・ボタン・吹き出し・毛糸のふちは、無料の3Dソフト Blender を Python（`bpy`）から動かして作っている。
画像生成 AI は使っていない。形はこのフォルダーの計算だけで作るので、いつでも作り直せる。
（メリ・ぽちゃまる・ぶどうくん・ぷーの絵だけは別で、`img/meri*.webp`・`img/pocha*.webp`・`img/budou*.webp`・`img/kuma*.webp`。`room.py` の `relief()` は、この絵をふくらませて、トロフィー・たて・かべかざり・あみぐるみを作る）

| ファイル | 中身 |
|---|---|
| `lib.py` | 道具箱。毛糸（`yarnball`・`cord`・`knit`）、木、草、花、きのこ、ランタン、毛糸の家、もや |
| `scenes.py` | 背景。`hero-back`＝見出しの森、`hero-front`＝その手前の草花、`woods`＝ページのうしろ、`trail`＝レッスンの地図 |
| `ui.py` | 看板 `sign`、紙のふち `frame`、かざり `sprig`、ボタン `btn-*`、吹き出し `bub-*`・`tail-*`、地図の小物 `stops`、`peg`・`beads`・`medals` |
| `room.py` | ぽちゃまるの部屋。壁 `wall-*`、床 `floor-*`、ラグ `rug-*`、窓・たな・とびら `fix-*`、小物 `it-*`、お店 `shop-*`、メニューの絵 `ic-*` |
| `more.py` | お店の品ぞろえその2。めがね・せなか・手に持つ物、模様のラグ・かべ紙・ゆか、お正月の物。`python3 more.py 名前…` |
| `fx.py` | きせかえのエフェクト。`ART_S=24 python3 fx.py all` → `python3 fx.py post` で、`img/wear/fx-名前.webp`（お店の絵）と `fx-名前-p.webp`（動く小さな絵のならび）まで出る |
| `wakaba.py` | 葉っぱの衣装「わかばの森」（ぶどうくんのふく3つ、とんがりぼうし、シダのつばさ、かさ、首かざり、うでわ、ほっぺ、エフェクトの葉）。`ART_S=28 ART_SCALE=.75 python3 wakaba.py all` → `python3 wakaba.py post` → `python3 fx.py post fx-kaze` |
| `kimono.py` | お正月の着物とはかま（ぽちゃまる3着、ぶどうくん3着）。布1まいずつ、形・もよう・ふくらみで作る。えりは、かならず右前（見る人から見て y の形）。`ART_S=32 ART_SCALE=.75 python3 kimono.py all` → `python3 kimono.py post` で出た数字を `js/chara.js` の `PLACE` に写す |
| `kuma.py` | ぷーのふだん着（うわぎ `ut-`7まい `top()`、ズボン `pt-` 6本 `pants()`、くつ `kt-` 6足 `shoe()`、ぷーの手の形の手ぶくろ `mitt-…-k` `mitt()`。そでは `sode()`。前と後ろの順は、ズボンの上にうわぎ）、衣装「そらの冒険」（つなぎ3着、ひこうぼうし、スカーフ、うでわ、かざぐるま、シール、プロペラのつばさ）、お正月の着物とはかま3着、バレンタインのつなぎ2着（`va-tsu` `va-tsu2`）。使い方はファイルの頭。はちみつと、赤いみじかいシャツは使わない（ほかのくまのキャラとまぎれないように） |
| `trophy_kuma.py` | ぷーのトロフィー6つ |
| `hoho.py` | きせかえの「ほっぺ」。`ART_S=24 python3 hoho.py all` で、`img/wear/ck-名前.webp` まで出る。かたほうだけ描く |
| `tomo.py` | 頭にのる「お友だち」の切り抜き。顔のある生き物は、Blender で作らず Gemini に頼む（たろうの希望）。元絵と指示文は、プロジェクトのファイル `design/着せ替えを分ける/お友だち/` |
| `nikko.py` | 「お友だち」の笑顔。元絵の目と口だけを変えて、`tomo.py` にわたす |
| `ceil.py` | 天井 `ceil-*`、ライト `it-light-*`、つるす物 `it-hang-*`、窓わく `win-*`、カーテン `cur-*` |
| `season.py` | 季節の品（節分〜ハロウィン） |
| `trophy.py` | 1つずつ形のちがうトロフィー `tp-名前-1`（`room.py` の道具を使う） |
| `trophy5.py` | 5章のトロフィー2つ（`trophy.py` の道具を使い、`img/room/` まで書き出す） |
| `trophy6.py` `trophy7.py` `trophy8.py` `trophy9.py` `trophy10.py` `trophy11.py` `trophy12.py` `trophy13.py` `trophy14.py` `trophy15.py` `trophy16.py` `trophy17.py` `trophy18.py` | 6章〜18章のトロフィー2つずつ（`trophy5.py` の書き出し方を使う） |
| `xmas.py` | クリスマスのイベント。大きなツリー（灯りの前とあと）、箱、灯りのかざり、プレゼントの品3つ、模様のトロフィー。書き出しまで1つでする（`SIZE` の行は `js/xmas.js`） |
| `ny.py` | お正月のイベント。鐘、かがみもち、ふろしきづつみ、お年玉、おみくじ、年賀状の絵、もらえる品3つ、模様のトロフィー（`xmas.py` と `more.py` の道具を使う。書き出しまで1つでする） |
| `doll18.py` | 18章の人形のできあがり `img/doll18.webp`。図と同じ30目・45だんを1目ずつならべる。`ART_S=48 python3 doll18.py ../../img/doll18.webp 1000`。トロフィー（`trophy18.py p-doll`）も、この人形を使う |
| `trophy21.py` | 21章のトロフィー `img/room/tp-ch21-1.webp` |
| `sweater19.py` | 19章のセーターのできあがり `img/sweater19.webp`（オコジョの子が着た形）。図と同じ目とだんを1目ずつならべる。`ART_S=48 python3 sweater19.py ../../img/sweater19.webp 1000`。トロフィー（`trophy19.py ch19 p-sweater ch20`）も、このセーターを使う |
| `va.py` | バレンタインのイベント。チョコの台、ハートの箱、チョコ18種類、おかえしのふくろ、手紙の絵、部屋の小物とかべ紙、身につける物、ぽちゃまるのドレス2着、ぶどうくんの職人の服2着、模様のトロフィー。書き出しまで1つでする（`SIZE` と `PLACE` の数字は `js/va.js`）。ドレスと服は `ART_SCALE=1`、ほかは `1.6`。エフェクトは `va.py fx` のあと `fx.py post fx-choco`、かべ紙のあとは `thumb.py` |
| `hall.py` | トロフィーを飾る部屋の絵 `hall-名前`。物を置く場所の数字も `hall-名前.json` に出る |
| `icon.py` | ホーム画面のアイコン（4人。2人ずつ2だん）。人物の絵を変えたら作り直して、`index.html`・`manifest.webmanifest`・`js/cloud.js`・`js/bgm.js` の、`icon-*.png?v=` を上げる |
| `cut-budou.py` | ぶどうくんの絵の切り抜きと、ほっぺの赤み取り。緑の地の元絵はリポジトリに入れていない |
| `cut-kuma.py` | ぷーの絵の切り抜きと、笑顔。元絵はリポジトリに入れていない |
| `stamp.py` | カレンダーのスタンプ `img/stamp/`。人物の絵を切りとって作る（Blender は使わない）。作り直したら `js/play.js` の `STAMP_V` を上げる |
| `reply.py` | 手紙のお返事の「気持ちスタンプ」12種類 `img/mail/re-*`（`mail.py` の道具を使う）。`ART_S=24 python3 reply.py all` → `python3 reply.py post!` |
| `post.py` | 筆あと・光の帯をつけて、軽い WebP を `img/ui/` に書き出す |

```
pip install bpy numpy pillow          # Python は bpy に合う版（bpy 5.3 は 3.13）
# 看板の字: Zen Maru Gothic Black（OFL）の ttf を /tmp/ZenMaru.ttf に置く（ART_FONT で変えられる）
ART_S=8 ART_SCALE=.5 python3 scenes.py hero-back      # 下書き
ART_S=24 ART_SCALE=.9 python3 scenes.py hero-back hero-front && ART_S=24 python3 scenes.py trail woods
ART_S=40 python3 ui.py all
python3 post.py                       # 名前をつけると、その絵だけ
```

- 絵は `ART_OUT`（はじめは `/tmp/forest-out`）に出る。同時に動かすのは2つまで（`ART_T=2`）
- 絵を変えたら、`style.css`・`index.html`・`js/app.js` の `img/ui/…?v=` を1つ上げる
- 地図の場所は `scenes.py` の `STOP`。レッスンを6つ以上にするときは、地図をもう1枚つなげる
- `stop3`・`stop4` の表のだん・裏のだんの編み地は、同じ編み方を表と裏から見たもの（表＝V、裏＝よこのこぶ）

## 身につける小物（きせかえ）を足す
1. `room.py` の `WR` に形を1行足す。正面から見た形にする（編み地は `knitted()`、りぼんのふちは `soft()`）
2. `ART_T=2 python3 room.py wr-名前` で描き、`python3 post.py wear` で、茶色のふちどりをつけて `img/wear/名前.webp` に出す
3. `js/data.js` の `ITEMS` に1行（種類 H=あたま E=めがね P=お友だち O=ほっぺ N=くび G=手ぶくろ・うでわ I=持ち物 B=むね C=せなか）、`js/chara.js` の `PLACE` に [よこずれ, たてずれ, はば, かたむき] を足す（ぶどうくんだけ場所を変えるときは `PLACE_W`。帽子は、かならず書く。手ぶくろとほっぺは、右がわだけ描けば、左右につく）
4. ぶどうくんの頭は、高さ .25 の所で、はばが約 .44。帽子のふちを、そこに、同じはばで合わせる（たてずれ＝ .25 − はば×絵のたて÷よこ÷2 − .19）。帽子の上は、絵の外（上へ .42 まで）に出てよい。くびの物は、体のりんかくで切れる。うれしい顔の口は .445 まで下がるので、くびの物は、それより下
5. `node wearfit.cjs`（案件フォルダの `tests/`）で、動いた時にはしが切れないかを見る

## 「ふく」と、すける物を足す（`hakana.py`）
- ぽちゃまるの絵（640×640）と同じ場所・大きさで描くので、`P(よこpx, たてpx)` で場所を決める。すける布は `sheer()` と `cloth()`（頂点の色の A が、布のこさ）
- `ART_S=32 ART_SCALE=.75 python3 hakana.py dress-f dress-b`（1まい20秒ほど）、`python3 hakana.py post`。出てきた数字を `js/chara.js` の `PLACE` に写す
- ドレスとベールは、体の前（`-f`）と、うしろ（`-b`）の2枚で、`js/chara.js` の `LAY` に名前を書く。何もつかない名前は、お店の絵
- ふく（種類 D）は、体の形に合わせるので、人ごと。だれが着られるかは `js/data.js` の `FUKU`。ぶどうくんのふくは `wakaba.py`（りんかくは `HW`。口が下がる .445 より下に、えりを置く。体の前の1枚だけなので `LAY` には書かない）。色ちがいのドレスは `DRESS` に1行

## 1つずつ形のちがうトロフィーを足す
`trophy.py` に形を作り、`TQ` に `'名前': (形, よこ, たて)` を足す。`python3 trophy.py 名前`、`python3 post.py room`、`js/data.js` の `TROPHY` に1行（最後の文字は `CASE` の印）。メリとぽちゃまるは、いつも `relief()` で `img/` の絵から起こす。

## お話のトロフィーを足す
`room.py` に `tp_名前()` を作り、`FL` に `'tp-ch5-1': (tp_名前, よこ, たて)` を足す。`python3 room.py it-tp-ch5-1`、`python3 post.py room`、`js/data.js` の `TROPHY` に1行。

`post.py room` は、`ART_OUT` にある絵だけを書き出して、`js/size.js` のほかの行は残す。

## 部屋の小物を足す
1. `room.py` に形を作り、`FL`（床・たなの物）などの表に1行足す
2. `ART_S=8 ART_SCALE=.5 python3 room.py it-名前` で下書き、`ART_S=20 python3 room.py it-名前` で本番（1つ数秒）
3. `python3 post.py room` で `img/room/` と `js/size.js` ができる
4. `js/data.js` の `ITEMS` に1行足す。季節の物は最後に季節の名前をつける

部屋は、少し上（20°）から見た絵で、物を置く場所は1部屋が 10×12 マスで、壁と床のさかいは上から3分の2。壁と床の絵だけは、引いて見せるために、上に1.4マス、下に2マス広い（`style.css` の `.bg`）。

## トロフィーを飾る部屋を足す
1. `hall.py` に `h_名前()` を作り、`HALL` に足す。物を置く台は `spot(x, y, z)` で場所を記録する。最後に `view(); out('名前')`
2. 下書き `ART_S=6 ART_SCALE=.6 python3 hall.py 名前`、本番 `ART_S=16 python3 hall.py 名前`（2つ同時なら `ART_T=2`。1枚4分ほど）
3. `python3 post.py hall` で `img/hall/名前.webp`（80〜130KB）ができる
4. `js/data.js` の `HALL` に1行。`sp` は `hall-名前.json` の数字をそのまま写す

## 天井・ライト・つるす物・窓・カーテンを足す
1. `ceil.py` に形を作り、`CE`（天井）`LT`（ライト）`HG`（つるす物。z=0 が天井で、下へのばす。長さは 2.4 まで）`NW`（窓わく）`KC`（カーテン）に足す
2. `ART_S=16 python3 ceil.py ceil-名前 it-light-名前 …`、`python3 post.py room`
3. `js/data.js` の `ITEMS` に1行（T=天井 L=ライト h=つるす M=まど K=カーテン）。ライトは `GLOW` に光の色も足す
4. 窓わくは、外が見える形を `SHAPE` に書き、`python3 ceil.py clip` で出た1行を `js/data.js` の `WIN` に入れる

窓は「けしき → 窓わく → カーテン」の順に重ねる。窓わくとカーテンの絵は、大きさをそろえて切り抜かずに出しているので、どれを合わせてもずれない。

- `thumb.py` … 天井・かべ紙・ゆかの小さい見本（`t-*.webp`）。お店とコレクションで使う。もとの絵を変えたら動かす
