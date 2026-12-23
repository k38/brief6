# ボエモンと第一回十字軍 開発用ファイル

公開中のゲーム（リポジトリ直下の `index.html`）の元になるファイル一式です。会話・記録・作業・戦闘のしくみは「源平合戦」（k38/brief3）から来ています。ヨーロッパ中世の部品をそろえるため、源平合戦をもとにした「ジャンヌ・ダルク」（k38/brief5、第2章の時点）のソースを土台にし、場面・台本・地図・戦闘データを新しくしました。
**戦闘の設定（守って進む、にげる、守りぬく など）は、k38/brief3 の `dev/README.md` を見てください。** ただし brief3 の第10章よりあとのしくみ（ねむっている敵 `sleep`、海の戦い、川の流れ、`captN`・`captPop` の一部など）は、まだ入っていないものがあります。使う章（第11章など）で brief3 から移します。

| ファイル | 内容 |
|---|---|
| `src.html` | ゲームの全ソース（1ファイル）。陸地データの所だけ `%%LAND%%` |
| `build.py` | `geo/land.txt` を埋めこみ、`index.html`（公開用）と `test.html`（テスト用）を作る |
| `geo/ext2.js` | 陸地データを作る（`npm install` のあと `node ext2.js`）。範囲は経度-2〜45、緯度23〜53、land-50m |
| `tests/`、`tools/ed.py` | Playwright のテスト、文字の置きかえ |

## ビルドと確認
```
python3 build.py && node --check /tmp/g.js
python3 -m http.server 8765     # このフォルダで起動
python3 tests/shots.py 場面,変化,ミリ秒 ...
python3 tests/story.py 章番号 [pre|post]
python3 tests/bot.py 章番号 [attack|hold|end]
python3 tests/rec.py            # [] なら、関係図の文字の重なりなし
```
- `end`＝ターン終了だけ（負けるか、評価Dになるはず。決着がつかないときは敵の `mode` を直す）。
- 公開：`index.html` をリポジトリ直下にコピーして push。

## 部品（人は全員 -z が正面、建物は +z が正面、船のへさきは -z）
- `soldier('種類:姿勢')`：`KN`（鎖かたびら。関数は `kusari`）、`AR` 弓兵、`gen` 弩の兵、`NB` 王・貴族（`:sit` すわる）、`ON` 女の人、`HT_` 町や村の人、`SP_` 聖職者。
- `KN` の項目：`c` 服、`m`・`md` よろいの色、`lam:1` うろこのよろい、`hl` かぶと（nas 鼻あて / rnd 丸い / byz 赤い羽根 / turk 毛皮つき / bare なし）、`cp` マント、`sh`・`sc`・`s2`・`sp` 盾の形・色・もよう、`w` 持ち物（sword/lance/couch/spear/dane/bow/bare）、`be` ひげ、`kr:1` 冠。
- 主な人物：`boh`・`boh0` ボエモン（`0` はかぶとなし）、`rob`・`rob0`・`roby`（若い）・`robd`（NB、ふだん着）ロベール、`sik`・`sikd` シケルガイタ、`alx`・`alx0`・`bas`（NB、玉座）アレクシオス、`pal`・`pal0` パレオロゴス、`va`・`va2`・`nab` ヴァリャーグ、`by`・`by2`・`byc` 帝国の兵、`tk`・`tk0` トルコ系の兵、`sul` スルタン、`bo` 小さいボエモン（4頭身のまま）。
- ボエモンは背が高いので、場面では大きさ 1.62 くらい（ほかの人は 1.42〜1.5）。
- 場面の人は約6頭身、戦闘の駒（材料つき）は約4頭身。
- `hata('bo'|'ro'|'bz'|'po'|'se'|色)`：ボエモン、ロベール、ビザンツ、教皇、セルジューク朝。
- 建物など：`ishi` 石の家、`dokyo` 円い屋根の教会、`hagia` ハギア・ソフィア、`jouB`・`touB`・`monB2` 帝国の城壁・塔・門、`toride` 木のとりで、`yaguraN` 攻める塔、`norF(色, 帆)` ノルマンの船、`gale` 櫂の軍船、`tento`。

## 場面
`cp` 都の広場、`kyuden`（base/iru 玉座）、`toride`、`tuku`（base/ato、`api` は作業用）、`yakata`（base/ko/tan/kou）、`manz`、`hama`（base/hero）、`umi`（base 嵐/yoru）、`dyr`（base/paleo/yamai/mon）、`jin`（base 皇帝/va/nor/kaeru）、`no`（base/kyo/alex）。
地図は `map:` med/byz/nor/civ/bari/manz/aft/adr/wat/dyr/via/alx/gre。色分けは `overlayTex`（地形の上にうすくかさねる）。東西に広い所は `PAN` で動かす。

## 戦闘で新しくしたこと
- 部隊の `lan:1`：槍をかかえた突撃。3マス以上走ってから攻めると 攻+3（`CHG`）。
- 部隊の `axe:1`：大きなおの。騎馬に 攻+3。`tired:1` になると、なくなる。
- `BATTLES` の `tx:{マス:説明}`：マスの説明を戦いごとに変える。
- 第1章：2ターンめに味方の右がにげ、3ターンめにシケルガイタが来て、親衛隊の息が切れる。4ターンめにやとわれた兵が去り、5ターンめにパレオロゴスが来る。6ターンめから敵の全員が前へ、9ターンめから皇帝も前へ出る（何もしないで決着がつかなくなるのをふせぐ）。

## 記録
- 関係図の名前の上（`y`）には、もとのつづり、または読みを書く。`col` は、赤＝ノルマン、青＝ビザンツ、緑＝トルコ系、金＝そのほか。
- セーブは localStorage `bohemond_v1`、デバッグは `?debug=1`。

## 章を1つ足す手順
1. `src.html` に書き足す。足す所：`KN`/`NB`/`ON`（人）、`POLY`・`R.xxx`・`labels`・`CAM`・`PAN`・`TEXV`（地図）、`scXxx` と `SCN`（場面。`cams` には必ず `base` を入れる）、`POR` と `NAMES`（立ち絵）、`PEOPLE`・`CHART`・`EVENTS`・`YOMI`（記録）、`CHn`（台本）、`WORKS.xxx`（作業）、`BATTLES`（戦闘）、`CH`（章の一覧。前の章の `next` も直す）。
2. テストをして、写真を目で見る。エラーや、勝てない・決着がつかない戦いがあるときは push しない。

気をつけること：答えを作業の前に見せない。同じ操作は3回まで。死や処刑は短く静かに。どちらの宗教も、悪や正しさとして描かない。「異教徒」などの言葉は当時の人のセリフだけ。伝説は「伝えられる」。ひらがな多め。
