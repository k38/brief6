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
python3 tests/por.py 立ち絵の名前,…   # /tmp/por.png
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

- 第13章から：`CHART` の `nodes` に書いた人が `PEOPLE` にいないと、記録の画面がまるごと空になる（重なりの試験は `[]` のまま通ってしまう）。`rec.py` が章のボタンの数を確かめるようにした。会話だけに出ていた人（ソクマンなど）を関係図に出すときは、`people` に足す。
- 第14章から：教会の中（`scDare` の `kyo(q)`）、組み立て中の攻城塔（`maa`）、門の前の別れ（`wak`）がある。教会の柱は影を落とさない（壁に変な影が出るため）。手に持つ物は、人の子ではなく場面に置く（人の大きさで拡大されて浮く）。
- 第15章から：エルサレムの部品 `jouE`（石の城壁）`touE`（塔）`haE`（平らな屋根の家）`iwaD`（岩のドーム）`erMachi`（丘から見る町）`koutou`（攻城塔）。長い衣の人（総督など）は `nb` に書く（`ht` だと麦わら帽子になる）。
- 第16章から：山あいの谷（`scTora` の `tani`。丘は x=±5.3 より内側に置かないと、スマホの画面に入らない）、城の一室（`rou`）、夜の谷を走る兵（`api.hasiru`）。アンティオキアの門の前は `dare:wak` を使い回す。知らない人の種類を `rider` にわたすと麦わら帽子の人になるので、写真で確かめる。
- 第17章から：はちの巣の形の家 `hatiE`、川べり `kawa`、夜の列（`har:yami`）。夜の戦いの `nightK` は、大きいほど明るい（0.46 くらい）。結果の見出し `winH` は4〜5文字だと1行に入る。
- 第18章から：教会や宮殿の中（`scNisi` の `hall(k,壁の色)`）、船の上（`nisi:fune`、通りすぎる船は `api.kensa`）、大人のアンナの立ち絵 `anna2`。関係図で別の立ち絵を使うときは `as:{anna:{por:'anna2'}}`。`sheet.sh` の地図は CAM の位置で写るので、動きの終わり（PAN の2つめ）は test.html の CAM を一時的に書きかえて見る。
- 第19章から：丸太のさく `maruta(幅)`、もえる船と塔（`futa:fune`・`futa:tou`）、皇帝の天幕（`futa:devol`）、年をとったパレオロゴスの立ち絵 `paleo2`。町の門が遠くに見える場面では、人を z=-1 くらいまで奥に置かないと、会話の枠にかくれる。
- 終章：ボエモンの墓 `haka`、市場（`noko:ichi`）、ウサーマの庭（`noko:usa`）。さいごの `map:fin` は、7秒ほどで地図が引いて雲が閉じる。全21章がそろったので、`chapter()` の「準備中」はもうない。章を足すときは、終章の `next` ではなく、`CH` の並びに直接入れる。
第2章から：`lar`（base/mati/suku）、`tes`（base 車/tani/otori/toru/sima/uma）、`jin:kam`・`jin:kyu`、`kyuden:takara`。第3章から：`cler`（base 教皇/pet 民衆の列/rain 夕方の町）、`amal`（base/retsu/manto＝作業/ato/nokori）、`hama:otou`・`hama:tatsu`、`yakata:ani`。第4章から：`miti`（base 街道の列／usi 牛を返す）、`kos`（base 食卓／niku＝作業「肉を焼く」／asa／kura 金貨と絹の部屋）、`kyuden:boe`・`anna`・`isu`・`chika`、`umi:tan`（夜の海峡）。第5章から：`roum`（ルーム・セルジューク朝の宮殿 base/hito/wakare）、`mal`（base/tukai/dan/hasi）、`nik`（ニカイアを見おろす山 base/yoru/kabe 城壁の上/juji 十字軍の側）。第6章から：`mizu`（ニカイアの西の湖 base 小舟/hiku＝作業「船を引く」/asa 帝国の船/hata 城壁の旗/pel 皇帝の天幕）、`roum:mitu`、`kyuden:oku`。第7章から：`dori`（ドリュラエウムの野 base/sul/asa/en 盾の輪/mizu 水をはこぶ人/kita 本隊/ato らくだ/yoru/oka）、部品 `rakuda()`。第8章から：`natu`（夏の道 base/usi 牛に乗る騎士/ike 川べり/mizu＝作業「水をくむ」/tar タルソス/yoru/yama 山道/arm アルメニアの町/aki アンティオキアを望む）、部品 `hituji()`・`inu()`・`fukuro()`。第9章から：`ant`（アンティオキア base/yagi 城壁の上/otoko 門の外/aki/fuyu/iti/tori＝作業「とりで」/sora 赤い空/pier/tati）。町は `antMachi({kawa:false で川なし})`、雨は `ameM()`（`userData.up(t)` を毎フレームよぶ）。第10〜14章で使い回す。第10章から：`mizube`（base 天幕の会議/yoru 船の橋/asa 丘のうしろ/rid/kati/sisya エジプトの使い）。第11章から：`tou`（base 塔の下/mitu/niga/hata/asa 朝の通り/nige）。第12章から：`kako`（base 城壁の上から見る大軍/hara 飢えた通り/nawa 縄/mon＝作業「門をしめる」/phil 皇帝の陣/moe 燃える家/kyo 教会/ker ケルボガの天幕）。作業のとちゅうで場面を変えるときは `show(名,変化)` をよぶ。
人の `ju:1`＝胸の十字のしるし（`boj` ボエモン、`tanj` タンクレード、`pk` 騎馬の騎士、`ps`・`pb` 歩兵）。東への旅の章では、これを使う。

## 戦闘で新しくしたこと
- 部隊の `lan:1`：槍をかかえた突撃。3マス以上走ってから攻めると 攻+3（`CHG`）。
- 部隊の `axe:1`：大きなおの。騎馬に 攻+3。`tired:1` になると、なくなる。
- `BATTLES` の `tx:{マス:説明}`：マスの説明を戦いごとに変える。
- 第1章：2ターンめに味方の右がにげ、3ターンめにシケルガイタが来て、親衛隊の息が切れる。4ターンめにやとわれた兵が去り、5ターンめにパレオロゴスが来る。6ターンめから敵の全員が前へ、9ターンめから皇帝も前へ出る（何もしないで決着がつかなくなるのをふせぐ）。

- （いまは使う章なし。東征記から移したしくみ）`feint:true, feintBy:'部隊のid', feintW:u=>…`＝「退くふりをする」。`feintW` の部隊だけが下がる。敵の `chase:1, mode:'wait'` は追いかけ、`chaseT`（4）ターンめまではおとりだけをねらう。`capt:'I', captN:2`＝陣に2部隊で勝ち。
- 弓の部隊の `um:1`（`sling:true` といっしょに）：馬をねらう。当たった騎馬は移-2、突撃もできなくなる（`lame`）。
- 第2章（12/28 からボエモンの側）：谷の入り口（`z`）に1部隊が着くか、6ターンめになると `onVip2`。`midScene(lines)` で戦いの途中に場面を見せて盤へもどる。そのあと仲間（`ref`）2部隊が `u` に着けば終わり（`esc`、`escW:true`＝合図のあとだけ数える）。`goal2`・`note2` があると、合図のあと「目標」のカードが変わる。`popT` で現れた時の言葉を変えられる。
- 目安（第2章）：攻めると5〜6ターンで評価S〜A、何もしないと敗北。

- 第5章（12/29 から十字軍の側）：敵の `mode:'goal'` が門の前（`B`）へ走る。1部隊でも `B` に入ると負け（`bLose`）。`kill:['ki']` でスルタンを退けると終わり。スルタンは4ターンめから動く。敵が下から来るので、駒の向きは `face` で決めている。
- 目安（第5章）：攻めると5ターン・評価A、何もしないと6ターンめに敗北。
- 第7章：守りぬく戦い（`holdT:7`、`B` に敵が入ると負け）。騎馬の弓兵は `mode:'kite'`（はなれた部隊をねらい、射ては下がる）、槍兵の一部は `mode:'goal'` で陣のまん中をめざす。`I`（水のある所）にいる味方は、`turnDL` で体力がもどる。
- 目安（第7章）：動かずに守ると評価A、前へ攻めて出ると敗北、何もしないと敗北。
- `BATTLES` の `pre`（戦い前のセリフ）には `bg` をつけない（戦場が画面に出なくなる）。
- 第10章：`yobi:true`＝予備の隊。`yob:1` の部隊は `mov:0` で始まり、ボエモンのボタン「予備の隊を出す」（`doYobi`、1回だけ）で動けるようになる。敵の本隊が動いたあと（`F.hon`、3ターンめから）に出すと、そのターン味方はみな攻+3（`amb`）、敵は守-2。早いと効果なし。`kill:['ri']` でリドワーンを退ければ勝ち。
- 第11章：`mode:'sleep', m1:'起きたあとの mode'`＝眠っている敵（動かず、反撃せず、攻撃+3。戦いの音で2マス以内が目をさます `wakeU`）。`quiet:true`＝静かな終わり方（「勝利」の文字も曲も出さず、敵も消えない）。第15章でも使う。
- 目安（第11章）：左の道から攻めて7ターン・評価A、何もしないと敗北。

- 第13章：1ターンに2隊ずつ橋から出る（`turnAN` の `spawnU`、置けないときは `HAN13` の順にさがす）。予備の大将は `mov:0` で始め、5ターンめに `mov:4`。火は `setTile(x,3,'y')`（通れないマス、2ターンで消える。人のいるマスには置かない）。ドゥカークの隊は `dam:1`、7ターンめに `leaveU` で去り、のこった敵の守りが1下がる。

- 第15章：攻城塔の部隊（`kind:'tower'`、`noatk`、`vip`）。`vipAt:'u'` のマスに着くと終わり、`vipWho` は塔のid。`mov` はとなりの味方が2部隊以上で2、ほかは1（`Object.defineProperty`）。`ume:true` で、となりの空ぼり（`X`）を「石でうめる」（`e` になる）。火の玉は `turnER`。

- 第17章：味方をにがす戦い（`esc:3`＝にがす部隊の数、`escLose`、部隊に `ref:1,noatk:1`、出口は `u`）。出口に着いた部隊は `leaveU` で去り、戦意の計算では「のこった」に数える。負けの説明は `vipLose` と `vipHist` に書く。

- 第19章：第15章の「石でうめる」の言葉を変えて使う（`umeL` ボタン、`umeP` 出る文字、`umeC` あとのマス、`umeF(x,y)` 飾りを消す）。10ターンめから敵がうしろから来つづけるので、待っていると負ける。

## 曲の使い方（km さんの決定）
- 物語（ナレーション・会話・タイトル）＝「遠征」`ensei.mp3`（The Strategist's Tent）。戦い＝「戦闘」`sento.mp3`（Siege of the Sun Drenched Gate）。12/27 に差し替え。`BGM.src` で決めている。
- 勝ち（`victory.mp3`）、負け（`defeat.mp3`）、「政敵」（`marble.mp3`）は、源平合戦の曲を仮に使ったまま。
- 「政敵」（`bgm:'senate'`、marble.mp3）は、**ボエモンの味方の立場の人が、裏切りを企てている場面だけ**に使う（第2章の給料の場面、第6章のひそかな話し合い、第19章のクラレが皇帝のもとへ走る夜）。病気や死の場面も無音にせず、曲を続ける（12/28 決定。`bgm:'off'` は使わない）。`quiet:true` の戦いでも、勝利の曲は流す。

## 記録
- 関係図の名前の上（`y`）には、もとのつづり、または読みを書く。`col` は、赤＝ノルマン、青＝ビザンツ、緑＝トルコ系、金＝そのほか。
- セーブは localStorage `bohemond_v1`、デバッグは `?debug=1`。

## 章を1つ足す手順
1. `chapters/chN.py` を作り、`dev/` で `python3 chapters/chN.py` を1回だけ実行する（道具は `chapters/lib.py`、見本は `chapters/ch2.py`）。足す所：人（`kn` `nb` `on` `ht`）、場面（`scene`。`cams` には必ず `base` を入れる）、地図（`mapv`）、立ち絵（`por`）、記録（`people` `chart` `events` `yomi`）、台本（`story`）、作業（`works`）、戦闘（`battle`）、章の一覧（`chapter`。前の章の `next` も直る）。直すときは `src.html` と `chN.py` の両方を直す。
2. テストをして、写真を目で見る。エラーや、勝てない・決着がつかない戦いがあるときは push しない。

気をつけること：答えを作業の前に見せない。同じ操作は3回まで。死や処刑は短く静かに。どちらの宗教も、悪や正しさとして描かない。「異教徒」などの言葉は当時の人のセリフだけ。伝説は「伝えられる」。ひらがな多め。

章の番号のセーブの名前：戦いのある章は `BATTLES` の id、ない章は `story章番号`。戦いの見出しを「勝利」にしないときは `winH`。

## 12/28 の直し（A. 全体に効く不具合）
- `chapters/fix_1228_a.py` にまとめた（当てるのは1回だけ。もう当ててある）。部品は k38/brief5 の dev から写し、鎖かたびらと十字軍の旗に合わせた。`chapters/chN.py` は作った時の記録で、直したあとの正しい中身は `src.html`。
- **腕**：`udeM(g,肩,ひじ,手,{w,c,…})`。**おじぎ**：`put(P.x,'ps:oj28',…)`（腰から28度）。体ごと `rotation.x` で倒さない。
- **旗**：`hata(色,材料,風)`。風なし＝垂れ下がる（ふだん）。`hata('bo',0,1)`＝なびく（城壁・塔・船の上）。馬の旗は `{flag,kz,fy}`。たおれた旗は `h.rotation.z=1.56;neruH(h);`。
- **たおれた馬**：`neruU(h)`。いちばん低い所を地面に合わせる。
- **城壁の上の兵**：壁の中心より少しうしろ、足もとは壁の高さより 0.2〜0.3 下。
- 草と木の色は、黄緑の彩度をおさえる（目安 `#a5b57a`）。
- 場面の写真と重さ：`python3 tests/utusu.py 場面,変化 …` / `--all`（iPhone 13 mini の大きさ）。
- ちらつき（同じ面の重なり）さがし：`python3 tests/tiratuki.py 場面,変化 …`（つけないと全場面）。数が300点をこえたら、面が重なっていないか見る。板をならべて壁を作るときは、はばを間かくより広くしない。

## 12/28 地面・背景・光の共通部品と、見本の1場面（ant の base）
- `chapters/fix_1228_b1.py`（もう当ててある）。いまは**見本の1場面だけ**。km さんが見て決まったら、ほかへ広げる。
- **地面**：`kusaji`（草地）、`tutimiti`（土の道）、`isimiti`（石だたみ）、`kusaT`（草のたば）、`iwakusa(n,at,sd,s)`（かわいた丘の低い木と岩）。
- **水**：`mizuK(w,d,x,y,z)` と `w.userData.iro(…)`、`kisi(g,z,向き,地面の色)`（岸の帯）、`asi`（アシ）、`isibasi(z0,z1,はば,高さ,アーチ)`（石橋）。
- **昼の光**：`dayN(g,sun)` を1回よび、見せる変化だけ `g.userData.day=1`。日ざしが強く、空の明かりが弱くなり、雲と、流れる雲のかげが出る。0 なら前のまま。
- **帝国の町の細かい形**：`jouBf`・`touBf`・`monB2f`・`ishif`・`dokyof`。画面の手前だけに使い、遠くと戦いの盤は、もとの軽い形（`f` のない名前）。
- `P.base` のように、まとまりごと奥へずらしてある場面がある（ant の base は z -3.6）。地面はずれないよう、`g` に直接入れる。

## 12/28 アンティオキア（ant）の全部の変化の近景と、共通の天幕・火・けむり
- `chapters/fix_1228_b2.py`（もう当ててある）。
- **どの場面にも効く部品**：`tento(壁,屋根,o)`（o：0 ふつう、1 遠くの軽い形、'b' 雨にたるんだ形）、`fire(s)`（s が .36 より小さいと、ろうそく・たいまつ用の炎1つ）、`smoke`、`usi`、`mountain`（つぎ目のすき間を直した）。
- **陣の地面**：`jinti(g,色,{…})`（ふまれた草地）、`nukarumi(g,{mizu,wadati,ame})`（雨のぬかるみ。返す関数を update でよぶと、雨の輪が動く）。
- **小物**：`komono('名前',[[種類,x,z,向き,大きさ,y,傾き],…])`。種類：taru kara hako fukuro mugi budou ringo maki oke yari tate isi ya kame kura wara tuna sukop kuwa kago hibati。1つの形にまとまるので、描画は1回。
- **近くのけむり**：`kemuri(g,x,y,z,{…})`。返す関数を update でよぶ。
- **場所の部品（第10〜14章で作った。中身は chapters/b3/bui.js）**：`antKawa(m,q,GC,n)`（antMachi に新しい川・アーチ橋・岸をつける。m を動かす前によぶ。n は場面ごとに変える）、`hasiY(z)`（橋の上の高さ）、`jouUe(q,{key,c,n,nh,ha})`（城壁の上と、見おろす天幕の野）、`tenumi(key,n,at,色)`（遠くの天幕を1つの形に）、`gun(key,L,"f"/"t"/"b")`（遠くの列や軍勢を1つの形に。L=[x,z,向き,馬,y]）、`monA(W,H,T,D)`（開いた門のアーチ）、`toori(q,{sd,k,g,c})`（石だたみの通り）、`juutan(色,色,色,w,d)`、`okaK(…)`（岩と木の丘）、`yamajiro(q)`（山の上の城）、`robaM(horse(…))`（ろば）。key と sd は、場面ごとに別の名前・数にする（形をためて使い回すため）。
- **場所の部品（第15〜19章で作った。中身は chapters/b4/bui.js）**：`jouEf`・`touEf`・`haEf`・`iwaDf`（切り石だけの城壁・塔・家・岩のドーム。近くで見る形）、`hamabe(q,z,{c,iro,awa,sd})`（砂浜と波うちぎわ。返す関数を update でよぶ）、`taniM`（谷の両がわの丘）、`zaimoku(0/1)`、`marutaF(w)`、`kinbako()`。ひざをつく人は `put(…,'w1:oj28',…,y=-.26)`（足もとを地面の下へ）。
- **机の高さ**：1.5倍くらいの人に対して、天板の高さは .5 くらい（腰の少し下）。胸の高さにしない。
- 赤い空（ant:sora）は北を向いた別の景色（町は出ない）。光は地平の側から当て、手前を暗くする。はじめの約4秒、地面がゆれる（動きをへらす設定のときは、ゆれない）。

## 12/28 序章〜第8章と終章の外の場面
- `chapters/fix_1228_f.py`（もう当ててある）。場面の中身は `chapters/b5/*.js`（関数まるごと）。これで、外の場面は全部作り込んだ。
- **場面づくりの道具（b5/bui.js）**：`KIT(g,P)`（人 `p`・馬 `rd`・たき火 `hi`・火 `f1`・けむり `ke` を置き、`tick(t,場面=>[馬の速さ,ゆれ])` で見えているものだけ動かす）、`hikari(g,sun,'d/s/e/n/c',{…})`（昼・夏・夕方・夜・くもりの光）、`kiri(this,色,近く,遠く)`、`jiG(q,色,{…})`（平らな面と草）、`hayasi`・`waki`（林）、`oliv`・`itosugi`、`mure(key,L,{j,t,c})`（町や村の人びとを1つの形に。j=十字 t=つえ）。
- **建物**：`hagiaf`（聖ソフィア）、`hasira`（柱の廊）、`mise(0-3)`（市の店）、`toridef`（ノルマンのとりで）、`yaguraf`（攻城塔）、`duraMati(q,{aki})`（デュッラキウム）、`romakyo`・`kominka(0-2)`・`dai18`・`gan`（nisi の中から外へ出した）、`mizuteri`（水にうつる火）。
- ニカイア（nik）の遠くの町は、野だけを傾け、建物は `Y(z)` の高さにまっすぐ立てる。juji は北の陣から見るので左右を反対にする（湖は右）。
- 歩く列は、`HL`＝右向き、`HR`＝左向き。`position.x` を動かす向きと、顔の向きを合わせる。

## 12/28 火の形と、屋内・教会の光
- `chapters/fix_1228_g.py`（もう当ててある）。中身は `chapters/b6/`。
- **火**：`honoG`。外の舌ほど根もとが広く、先はまん中へ集まる（km さん 12/28）。`fire()` を使う所の全部に効く。ゆれは `f.userData.s0` のもとの大きさにかける（1 をかけると、たいまつが縦に長くのびる）。
- **屋内の光**：`okunai(g,sun,'hi/yo/kyo',{…})`（窓の光／あかりだけの夜／教会）。まわりは暗く、人のいる所は `glowL` で照らす。外の変化もある場面では、on() の `nakaOn(this,g,sun,{変化:[種類,{…},霧の色,近く,遠く]}[k])`。
- **光のもと**：`mado`（窓。k=1 丸いガラス、2 ななめ格子）、`hisasi`（窓からの光のすじ）、`tomosi(q,key,L)`（ろうそくを何本でも1つの形に）、`turi`（つるした輪）、`shokudai`（燭台）、`sumibi`（炭の火鉢）。
- **部屋**：`kyokaiBz`（帝国の町の教会）、`kyokaiRo`（西の国の教会。kin=1 で金のモザイク）、`heyaEd`（エデッサの一室）、`apusu`・`apuKabe`（奥の丸いくぼみ）、`hasiraN`・`arcZ`（柱とアーチ）、`saidan`、`yukaI`・`yukaIta`（床）、`kabeI`（石の壁）、`oriM`（かべかけ）。
- 聖なる槍の場面（kako:kyo）は、光のすじを入れない（本物だと決めつけないため）。

## 12/28 第2章をボエモンの側に
- `chapters/fix_1228_h.py`（もう当ててある）。中身は `chapters/b7/`（story・work・battle・tes）。`chapters/ch2.py` と作業 `otori` は、前の形（アレクシオスの側）の記録。
- 皇帝の作戦（ケファラスの手紙、教会の宝、スルタンの兵、おとり、くぼ地）は、戦いのあとの種明かしで見せる。戦いの前には、ボエモンが知らないことを書かない。

## 12/29 第5章を十字軍の側に
- `chapters/fix_1229_a.py`（もう当ててある）。中身は `chapters/b8/`（story・work・battle・nik）。前の形（クルチ・アルスラーンの側）は `chapters/ch5.py`。
- 相手の側から遊ぶ章は、もうない。スルタンの身の上は、戦いのあとに、とらえた使いの話として見せる。
- 場面 `nik` に kome（北の陣に食べ物）・supai（とらえた使い、夜）・nawa（南の門の前の縄）を足した。夜は湖の色も `mzI(1)` で暗くする。

## 12/29 台本と画面の見くらべ
- `chapters/fix_1229_b.py`（もう当ててある）。中身は `chapters/b9/`。全部の行（約500行）を、その場面の画像と見くらべ、合わない所の場面をさしかえた。
- **`an2`**（アンティオキアを取ったあとの外の景色）：yuu 夕方・nirami にらみ合い・natu 夏・aka 冬、みんな赤い旗・yakou 夜の行軍・ikusa 都の城壁の前。橋の門と塔の旗は `FL`、山の上の城の旗は `mc.userData.siroT`（緑）/`siroB`（赤）で変える。`ant:base` は1097年10月だけに使う。
- **広間** `hiroma(n)`（noko の中）：kou 公・rusu るす番・kin からの箱・kara だれもいない。
- 同じ場面で、物だけ変えるもの：`mizu:sou`（帝国の旗があがる前）、`hasi:toji`（門が開く前）、`noko:hama2`（ボエモンがいない浜）、`ant:yagi2`（夕方）。
- ほかに足したもの：`dare:zen`、`tora:ato`、`futa:yamai`、`kyuden:ray`、`dori:kaku`、`natu:tar0`・`mami`。
- 城壁の細かい形（`jouBf`・`touBf`）のそばの門は、`monB2f` を使う（`monB2` は戦いの盤用）。
