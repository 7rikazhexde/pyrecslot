# 撮影の手順書（Windows 用）

**Windows 用です。macOS と Linux では実行できません。** pyrecslot のドキュメントに載せる Windows の画像と動画を、名前が写らないように、毎回同じ手順で撮るための手順書です。**上から全部を実行する必要はありません。** 「撮影対象」の表から番号を選び、その番号だけを実行します。

## 撮影対象

| 撮影対象 | Docs の掲載先（ページ > セクション、ファイル） | 実行する番号 | 収録画面<br>の有無 |
| --- | --- | --- | --- |
| 予約から処理の完了までの例（動画） | GUI の使い方 > 予約から処理の完了までの例 > Windows の場合<br>[`ja/gui/overview.md`](../../../docs/src/content/docs/ja/gui/overview.md) | 1（`flow`） | あり |
| NVIDIA App で録画する例（動画） | GUI の使い方 > 予約から処理の完了までの例 > Windows の場合<br>[`ja/gui/overview.md`](../../../docs/src/content/docs/ja/gui/overview.md)<br>（動画の埋め込みは、まだありません） | 1（`nvidia-flow`） | あり（画面全体） |
| 複数のウインドウの録画の例（動画） | 複数のウインドウの録画 > 同じ時刻に録画する > 予約から録画の完了までの例<br>[`ja/gui/several-recordings.md`](../../../docs/src/content/docs/ja/gui/several-recordings.md) | 2 | あり |
| crop処理と resize処理の実行（動画） | GUI での crop処理と resize処理 > 例：再生画面から映像の部分だけを切り出す > Windows の場合<br>[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md) | 3 | あり |
| crop処理の範囲の選択（動画） | GUI での crop処理と resize処理 > 例：再生画面から映像の部分だけを切り出す > Windows の場合<br>[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md) | 4 | あり |
| 画面の画像 | 画像ごとに異なります。「6. 画面の画像」の表に、1 枚ずつ書いています。 | 6 | あり |

- どの番号も、終わったら「確認」を実行します。
- 掲載先は日本語版です。英語版は、`ja/` を除いた同じ名前のファイルの、同じ位置にあります。
- 収録画面は、Windows のデスクトップです。「あり」の番号を実行している間は、PC を操作できません。

撮影のほかの作業は、次のとおりです。

| 作業 | 実行する番号 | 収録画面<br>の有無 |
| --- | --- | --- |
| 初回の準備、pyrecslot の新しい版への切り替え | 0 | あり（試験のみ） |
| 複数の動画の一括撮影 | 5（「確認」は最後に 1 回） | あり |
| 仕上げのやり直し（サンプル A と B の調整を含む） | 7 | なし |
| 確認用の HTML の作成 | 「確認」の 4 | なし |

**どの場合も省けないもの**は、名前の写り込みの確認、動画の滑らかさの確認、メンテナーの目視での確認の 3 つです。

## 共通の準備

1. 写ってはいけない言葉の一覧を、自分の clone の `.git/info/private-words` に作ります。1 行に 1 つ、自分の名前、ユーザー名、PC の名前、メールアドレスなどを書きます。この場所は Git に入りません。一覧がないと、道具は撮らずに止まります。中身は表示も送信もしません。
2. 収録画面が「あり」の番号は、PC をほかの作業に使っていないときに実行します。撮影中は、マウスとキーボードに触れません。
3. このフォルダで PowerShell を開き、次の 2 行を実行します。PowerShell を開くたびに必要です。作業フォルダは、ホームフォルダの外ならどこでもかまいません。

```powershell
$env:SHOOT = 'C:\pyrecslot-shoot'
$py = "$env:SHOOT\src\.venv\Scripts\python.exe"
```

下の `言語` は `ja` か `en` に置き換えます。

## 0. 初回の準備

### 撮影対象

ありません。作業フォルダとサンプルの動画を作ります。`leak.py` だけが、作り物の設定の pyrecslot のウインドウを開きます。

### 撮影方法

```powershell
uv run --no-project python setup.py
& $py leak.py
```

- `setup.py`：`origin/main` の版で撮ります。ほかの版で撮るときは、`setup.py コミット` とします。サンプルの動画も作ります。
- `leak.py`：名前が出そうな場面で本当に止まるかの試験です。最後に `PASSED` と出れば合格です。

### 注意点

- 必要なもの：`uv`、`git`、8.1 以降の `ffmpeg` のフルビルド（`ffplay` を含むもの）、NVIDIA の GPU、表示の拡大率が 100% で、横 1800、縦 990 より大きい画面。`nvidia-flow` は、1920×1080 の画面で撮ります。
- 文字認識は Windows の機能を使います。Windows の言語の設定で、日本語の文字認識を入れておきます。入っている言語のすべてで読みます。
- `leak.py` が `FAILED` なら、撮りません。`shoot.py` を変えたときも、もう一度試します。
- pyrecslot の版が変わったら、0 からやり直します。
- セキュリティソフトの警告が出たら、撮影を止めて原因を調べます。セキュリティソフトの設定は変えません。

## 1. 予約から処理の完了までの例（動画）

### 撮影対象

| 種類 | 写るもの | 長さ | できるもの |
| --- | --- | --- | --- |
| `flow` | サンプルのウインドウ 1 つと、pyrecslot のウインドウ。ffmpeg で録画する | 37 秒 | `reserve-flow-言語` |
| `nvidia-flow` | 無地の背景の上の同じ 2 つのウインドウと、NVIDIA App の通知。NVIDIA App で録画する | 41 秒 | `reserve-flow-nvidia-言語` |

どちらも、予約の開始を押してから、録画と処理が終わるまでです。`.mp4` と表紙の `.jpg` ができます。

Docs の掲載先：GUI の使い方 > 予約から処理の完了までの例 > Windows の場合（[`ja/gui/overview.md`](../../../docs/src/content/docs/ja/gui/overview.md)）。`nvidia-flow` の動画の埋め込みは、まだありません。

### 撮影方法

`flow` は、次の 2 行です。

```powershell
& $py film.py flow 言語
& $py encode.py flow 言語
```

`nvidia-flow` は、画面全体を撮り、通知の中の縮小画像を黒く塗ってから仕上げます。

1. キーを送らない練習で、場面が最後まで進むかを確かめます。

   ```powershell
   & $py film.py nvidia-flow 言語 dry
   ```

2. 撮影します。NVIDIA App が、画面全体を実際に録画します。

   ```powershell
   & $py film.py nvidia-flow 言語
   ```

3. 2 つのウインドウのほかに写ったものの、時間と場所を調べます。`upper half` は通知で、先に出るものが開始、あとに出るものが停止です。`lower half` は録画中の印です。

   ```powershell
   & $py screen.py look 言語
   ```

4. 結果を見て、`$env:SHOOT\raw\mask-nvidia-flow-言語.json` を作ります。数は、最初のコマ、最後のコマ、左、上、右、下です。コマは 1/60 秒単位です。`allowed` には、`upper half` と `lower half` の 3 つを書き写します。`black` には、停止の通知の `small picture in it` を書き写します。

   ```json
   {
     "allowed": [
       [1130, 1847, [1890, 1051, 1914, 1075]],
       [1138, 1570, [1618, 105, 1920, 200]],
       [1855, 2107, [1618, 105, 1920, 200]]
     ],
     "black": [[1873, 2091, [1648, 124, 1700, 176]]]
   }
   ```

   この例では、録画中の印、開始の通知、停止の通知の順です。コマの数は、撮るたびに変わります。これら以外のものが出ていたら、撮り直します。

5. 仕上げます。

   ```powershell
   & $py encode.py nvidia-flow 言語
   ```

6. NVIDIA App が保存した録画を、開かずに動画フォルダから作業フォルダへ移します。`録画のフォルダ` は、2 の最後に表示されます。

   ```powershell
   & $py nvrec.py away 録画のフォルダ
   ```

### 注意点

- `encode.py` の最後に `RESULT ok` と出れば合格です。コマは、ウインドウを重ねる前、重ねたあと、できあがった動画の 3 回数えます。どの回も、`repeated` 5% 以下、`fewest new in a second` 25 以上、`longest stop` 2 以下、`jumps` 0 が合格の値です。外れたら、`film.py` から撮り直します。
- crop処理と resize処理が「完了」になっているかを、目で確かめます。
- `STOPPED` が出たら、名前が出そうで止まったということです。撮らずに原因を調べます。
- `IN USE` が出たら、マウスかキーボードが使われていて、撮影は始まっていません。60 秒間操作がないと始まります。
- `INPUT during the take` が出たら、撮影中に操作があったので、映像を捨てています。撮り直します。
- `nvidia-flow` は、画面全体が録画されます。ほかの通知を切り、録画中のソフトがないことを確かめてから始めます。
- `nvidia-flow` の前に、NVIDIA App の録画のホットキーが Alt+F9 で、録画中でないことを確かめます。作業フォルダは、NVIDIA App の動画フォルダと同じドライブに置きます。
- NVIDIA App の開始と停止の通知は、消さずに残します。通知の言語は、pyrecslot ではなく NVIDIA App の設定に従います。
- 停止の通知の縮小画像が、出始めから消えるまで黒く塗られているかを、1 コマずつ目で確かめます。

## 2. 複数のウインドウの録画の例（動画）

### 撮影対象

サンプル A と B のウインドウと、pyrecslot のウインドウです。2 つのウインドウを同時に録画する 33 秒です。できるものは `win-several-flow-言語.mp4` と表紙の `.jpg` です。

Docs の掲載先：複数のウインドウの録画 > 同じ時刻に録画する > 予約から録画の完了までの例（[`ja/gui/several-recordings.md`](../../../docs/src/content/docs/ja/gui/several-recordings.md)）

### 撮影方法

```powershell
& $py film.py several-flow 言語
& $py encode.py several-flow 言語
```

`encode.py` が、A のコマごとに、同じ場面が映っている B のコマを選んで並べ、できた動画の差を測ります。

### 注意点

- **A と B は、同じ動きに見えなければいけません。** ずれていると、同時に録画していないように見えます。`A and B apart` が `at most 0` か `at most 1` なら合格です。
- `A` と `B` の行の合格の値は、1 と同じです。
- 不合格なら、`film.py` から撮り直します。同じ映像の仕上げをやり直しても、結果は変わりません。
- `STOPPED` が出たら、撮らずに原因を調べます。

## 3. crop処理と resize処理の実行（動画）

### 撮影対象

pyrecslot のウインドウだけです。crop処理と resize処理が進んで終わるまでの 13 秒です。できるものは `process-videos-言語.mp4` と表紙の `.jpg` です。

Docs の掲載先：GUI での crop処理と resize処理 > 例：再生画面から映像の部分だけを切り出す > Windows の場合（[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md)）

### 撮影方法

```powershell
& $py film.py process 言語
& $py encode.py process 言語
```

### 注意点

- サンプルが映らないので、滑らかさの合格の値は使いません。進み具合の表示は、pyrecslot が 1 秒に 2 回ほど更新します。それより長く止まって見えないかを、目で確かめます。最後に「完了」と出ているかも見ます。
- `encode.py` は、画面の変化が遅れて入ったコマを数えます。`shown late 0` なら合格です。
- 撮影のあとに、ウインドウの大きさが変わります。止まったウインドウの撮影を終わらせるための動きで、動画には入りません。
- `STOPPED` が出たら、撮らずに原因を調べます。

## 4. crop処理の範囲の選択（動画）

### 撮影対象

pyrecslot の、録画の一部を枠で選ぶ画面です。枠を描き、角を合わせて、名前を付けて保存する 20 秒です。できるものは `select-area-言語.mp4` と表紙の `.jpg` です。

Docs の掲載先：GUI での crop処理と resize処理 > 例：再生画面から映像の部分だけを切り出す > Windows の場合（[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md)）

### 撮影方法

```powershell
& $py film.py area 言語
& $py encode.py area 言語
```

### 注意点

- 枠は、マウスではなく道具が動かします。
- 枠の動きは 3 回です。3 回とも `repeated` 10% 以下、`longest stop` 3 以下で、`shown late 0` なら合格です。
- 枠の動きの値は、撮るたびに少し変わります。不合格なら、`area` だけを撮り直します。
- 撮影のあとにウインドウの大きさが変わるのは、3 と同じです。
- `STOPPED` が出たら、撮らずに原因を調べます。

## 5. 複数の動画の一括撮影

### 撮影対象

1 から 4 のうち、必要なものだけです。`nvidia-flow` は、途中で手作業があるので含めません。

### 撮影方法

例として、複数の録画と範囲を選ぶ動画を、日本語版と英語版で撮ります。`in` のあとに、撮る種類だけを書きます。2 行とも同じにします。

```powershell
foreach ($k in 'several-flow', 'area') { foreach ($l in 'ja', 'en') { & $py film.py $k $l } }
foreach ($k in 'several-flow', 'area') { foreach ($l in 'ja', 'en') { & $py encode.py $k $l } }
```

### 注意点

- 0 の準備は、1 回だけで足ります。動画ごとに繰り返しません。
- 撮影は 1 本ずつ順番に進めます。同時に撮ると、カクつきます。
- 1 行目が終われば、PC は使ってよいです。2 行目からは画面を収録しません。
- 不合格の動画があれば、その種類と言語だけを撮り直します。ほかはそのまま使います。
- 合格の値は、1 から 4 のそれぞれの注意点と同じです。

## 6. 画面の画像

### 撮影対象

pyrecslot のウインドウだけです。1 つの言語で 11 枚できます。

| 名前 | 写るもの | できるもの | Docs の掲載先 |
| --- | --- | --- | --- |
| `gui` | 録画中、処理中、待機中、完了の一覧がある画面 | `gui`、`gui-dark`（同じ画像） | `gui`：概要 > 使用例 > GUI<br>[`ja/getting-started/overview.md`](../../../docs/src/content/docs/ja/getting-started/overview.md)<br>`gui`：GUI の使い方 > ページの先頭<br>`gui-dark`：GUI の使い方 > ライトモードとダークモード<br>[`ja/gui/overview.md`](../../../docs/src/content/docs/ja/gui/overview.md) |
| `light` | 同じ画面のライトモード | `gui-light` | GUI の使い方 > ライトモードとダークモード<br>[`ja/gui/overview.md`](../../../docs/src/content/docs/ja/gui/overview.md) |
| `window` | ウインドウを選んだ画面 | `win-window` | 録画ソフトの選び方 > GUI で録画する範囲を選ぶ<br>[`ja/getting-started/recorders.md`](../../../docs/src/content/docs/ja/getting-started/recorders.md) |
| `several` | 1 つを録画中で、もう 1 つが予約待ちの画面 | `win-several` | 複数のウインドウの録画 > 別々の時刻に録画する<br>[`ja/gui/several-recordings.md`](../../../docs/src/content/docs/ja/gui/several-recordings.md) |
| `log` | ログを開いた画面 | `gui-log` | GUI のログ > ページの先頭<br>[`ja/gui/log.md`](../../../docs/src/content/docs/ja/gui/log.md) |
| `crop` | 範囲を選ぶ画面 | `crop-select` | GUI での crop処理と resize処理 > 例：再生画面から映像の部分だけを切り出す > Windows の場合<br>[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md) |
| `settings` | 設定（上と下の 2 枚をつなげる） | `settings` | 設定ファイル > GUI で設定を編集する<br>[`ja/settings/config-file.md`](../../../docs/src/content/docs/ja/settings/config-file.md) |
| `update` | 「更新あり」のリンク | `update` | GUI の使い方 > 更新の確認<br>[`ja/gui/overview.md`](../../../docs/src/content/docs/ja/gui/overview.md) |
| `about` | 「pyrecslot について」の画面 | `about` | GUI の使い方 > バージョンとアプリの情報<br>[`ja/gui/overview.md`](../../../docs/src/content/docs/ja/gui/overview.md) |
| `versions` | バージョン情報 | `versions` | GUI の使い方 > バージョンとアプリの情報<br>[`ja/gui/overview.md`](../../../docs/src/content/docs/ja/gui/overview.md)<br>不具合の報告 > バージョン情報をコピーする<br>[`ja/reference/bug-report.md`](../../../docs/src/content/docs/ja/reference/bug-report.md) |

次の 3 枚は、言語による違いがありません。

| できるもの | 写るもの | Docs の掲載先 |
| --- | --- | --- |
| `cli-run` | コマンドの練習（`--dry-run`）の結果を、ターミナルの形に描いた画像 | 概要 > 使用例 > CLI<br>[`ja/getting-started/overview.md`](../../../docs/src/content/docs/ja/getting-started/overview.md) |
| `crop-before` | VLC のウインドウを録画した、処理前の映像 | GUI での crop処理と resize処理 > 例：再生画面から映像の部分だけを切り出す > Windows の場合<br>[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md) |
| `crop-after` | 処理後の映像 | GUI での crop処理と resize処理 > 例：再生画面から映像の部分だけを切り出す > Windows の場合<br>[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md) |

次の画像は、この手順書の対象外です。

| 画像 | 掲載先 |
| --- | --- |
| `queue` | GUI での crop処理と resize処理 > ページの先頭<br>[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md) |
| `detect-preview`、`detect-mask-frames`、`detect-mask-interval`（Ubuntu の画面） | クロップ範囲の解析（pyrecslot detect-crop）<br>[`ja/cli/detect-crop.md`](../../../docs/src/content/docs/ja/cli/detect-crop.md) |
| `demo-en.webp` | リポジトリの [`README.md`](../../../README.md)（PyPI 用のデモ） |
| `demo-motion-ja.webp`、`demo-motion-en.webp` | リポジトリの [`README.ja.md`](../../../README.ja.md) と [`README.md`](../../../README.md)（GitHub 用のデモ） |

### 撮影方法

```powershell
& $py pics.py 言語
```

必要な画像だけを撮るときは、名前を並べます。

```powershell
& $py pics.py 言語 settings versions
```

言語による違いがない 3 枚は、次の 2 行で作ります。

```powershell
& $py cli.py
& $py vlc.py
```

### 注意点

- `log` は、隠れている行も含めて、すべての行が文字で出ます。保存先がすべて `%USERPROFILE%` で始まるかを、1 行ずつ確かめます。
- `several` は、日付が変わる前後に撮ると「翌日」と出ます。時間をずらして撮ります。
- 設定の画像は、つなぎ目を目で確かめます。本物の設定や秘密情報が写っていないかも必ず見ます。作り物の設定だけが写ります。
- `vlc.py` には、VLC が必要です。空の設定で VLC を開き、そのウインドウだけを撮ります。

## 7. 仕上げのやり直し

### 撮影対象

ありません。前に撮った映像（`$env:SHOOT\raw\`）を使います。

### 撮影方法

動画は 1 行目、画像は 2 行目です。`種類` は `flow`、`nvidia-flow`、`several-flow`、`process`、`area` です。`名前` は 6 の表の名前で、いくつでも並べられます。

```powershell
& $py encode.py 種類 言語
& $py picfinish.py 言語 名前
```

### 注意点

- `$env:SHOOT\raw\` の映像が消えていたら使えません。1 から 6 で撮り直します。
- 前の仕上がりは上書きされます。残したいときは、先に `$env:SHOOT\out` を別の名前でコピーします。
- 仕上げの道具や設定を直したときに使います。映像が原因の不合格は、撮り直します。

## 確認（必須）

### 撮影対象

新しくできた画像と動画だけです。前に確認が済んだものは、調べ直しません。

### 撮影方法

1. 滑らかさと A と B の差は、各番号の「注意点」の値で確かめます。
2. 名前を文字認識で調べます。動画は `.mp4` と `.jpg`、画像は `.png` を渡します。`names` と `real paths` が 0 で、`files` が 0 でなければ合格です。`old name` が 0 でないときは、出た画像を目で見て確かめます。

   ```powershell
   & $py check.py "$env:SHOOT\out\win-several-flow-ja.mp4" "$env:SHOOT\out\win-several-flow-ja.jpg"
   ```

   動画は 1 秒ごと、録画の開始と終了の前後は 1 秒に 5 枚を調べます。

3. 自分の目でも見ます。調べた結果と、確かめていないことを、`out\checks.txt` に書きます。
4. 確認用の HTML を作ります。画像と動画が、日本語版と英語版を並べて 1 つのファイルに入ります。Windows、macOS、Linux で同じ道具です。

   ```powershell
   & $py -X utf8 ..\review.py "$env:SHOOT\out"
   Start-Process "$env:SHOOT\out\review.html"
   ```

5. メンテナーが `review.html` を目視で確認します。コミットに使うのは、そのまま残る `.png`、`.mp4`、`.jpg` です。

### 注意点

- 文字認識は、見落とすことがあります。撮影した人の目視と、メンテナーの確認は省けません。
- `old name` は、`pyrecslot` の先頭が読み取れず、1 件と数えられることがあります。出た画像を目で見て、本当に古い名前かを確かめます。
- PC の外へ送る前、コミットの前、push の前に、それぞれメンテナーの承認が必要です。
- 名前が写っていたら、送らずに作業を止め、その画像や動画を使わずに、原因を直して撮り直します。

## 道具の一覧

| 道具 | 働き |
| --- | --- |
| `setup.py`、`sample.py` | 作業フォルダ、サンプルの準備 |
| `../shoot.py`、`lib.py` | 作り物の設定で場面を開く。名前が出そうなら止める |
| `leak.py` | 本当に止まるかの試験 |
| `film.py`、`backdrop.py` | 動画の撮影、`nvidia-flow` の無地の背景 |
| `nvrec.py` | NVIDIA App が保存した録画を、開かずに見守り、移す |
| `encode.py`、`lay.py`、`screen.py`、`count.py` | 動画の仕上げ、A と B をそろえる、通知の縮小画像を塗る、滑らかさと差を測る |
| `pics.py`、`picfinish.py` | 画像の撮影と仕上げ |
| `cli.py`、`vlc.py` | コマンドの画像、VLC の録画の画像 |
| `check.py`、`ocr.ps1` | 名前の写り込みの確認 |
| `../review.py` | 確認用の HTML |
