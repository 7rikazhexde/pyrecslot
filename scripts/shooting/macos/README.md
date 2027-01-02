# 撮影の手順書（macOS 用）

**macOS 用です。Windows と Linux では実行できません。** pyrecslot のドキュメントに載せる macOS の画像と動画を、名前が写らないように、毎回同じ手順で撮るための手順書です。**上から全部を実行する必要はありません。** 「撮影対象」の表から番号を選び、その番号だけを実行します。

## 撮影対象

| 撮影対象 | Docs の掲載先（ページ > セクション、ファイル） | 実行する番号 | 収録画面<br>の有無 |
| --- | --- | --- | --- |
| 予約から処理の完了までの例（動画） | GUI の使い方 > 予約から処理の完了までの例 > macOS の場合<br>[`ja/gui/overview.md`](../../../docs/src/content/docs/ja/gui/overview.md) | 1 | あり |
| 複数のウインドウの録画の例（動画） | 複数のウインドウの録画 > 同じ時刻に録画する > 予約から録画の完了までの例<br>[`ja/gui/several-recordings.md`](../../../docs/src/content/docs/ja/gui/several-recordings.md) | 2 | あり |
| crop処理と resize処理の実行（動画） | GUI での crop処理と resize処理 > 例：再生画面から映像の部分だけを切り出す > macOS の場合 > 範囲を選んで処理する<br>[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md) | 3 | あり |
| crop処理の範囲の選択（動画） | GUI での crop処理と resize処理 > 例：再生画面から映像の部分だけを切り出す > macOS の場合 > 範囲を選んで処理する<br>[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md) | 4 | あり |
| 画面の画像 | 画像ごとに異なります。「6. 画面の画像」の表に、1 枚ずつ書いています。 | 6 | あり |

- どの番号も、終わったら「確認」を実行します。
- 掲載先は日本語版です。英語版は、`ja/` を除いた同じ名前のファイルの、同じ位置にあります。
- 収録画面は、Mac のデスクトップです。「あり」の番号を実行している間は、Mac を操作できません。

撮影のほかの作業は、次のとおりです。

| 作業 | 実行する番号 | 収録画面<br>の有無 |
| --- | --- | --- |
| 初回の準備、pyrecslot の新しい版への切り替え | 0 | あり（試験とサンプルのみ） |
| 複数の動画の一括撮影 | 5（「確認」は最後に 1 回） | あり |
| 仕上げのやり直し（サンプル A と B の調整を含む） | 7 | なし |
| 確認用の HTML の作成 | 「確認」の 4 | なし |

**どの場合も省けないもの**は、名前の写り込みの確認、動画の滑らかさの確認、メンテナーの目視での確認の 3 つです。

## 共通の準備

1. 写ってはいけない言葉の一覧を、自分の clone の `.git/info/private-words` に作ります。1 行に 1 つ、自分の名前、ユーザー名、PC の名前、メールアドレスなどを書きます。この場所は Git に入りません。一覧がないと、道具は撮らずに止まります。中身は表示も送信もしません。
2. 収録画面が「あり」の番号は、Mac をほかの作業に使っていないときに実行します。撮影中は、マウスとキーボードに触れません。
3. このフォルダで、次の 1 行を実行します。ターミナルを開くたびに必要です。作業フォルダは、ホームフォルダの外ならどこでもかまいません。

```zsh
export SHOOT=/private/tmp/pyrecslot-shoot
```

下の `言語` は `ja` か `en` に置き換えます。

## 0. 初回の準備

### 撮影対象

ありません。作業フォルダ、サンプルの動画、文字認識の道具を作ります。`sample.sh` だけが、作り物のサンプルのウインドウを約 20 秒撮ります。

### 撮影方法

```zsh
./setup.sh
./leak.sh
./sample.sh
```

- `setup.sh`：`origin/main` の版で撮ります。ほかの版で撮るときは、`./setup.sh コミット` とします。
- `leak.sh`：名前が出そうな場面で本当に止まるかの試験です。最後に `PASSED` と出れば合格です。
- `sample.sh`：3、4、6 を実行するときだけ必要です。1 と 2 だけなら省けます。

### 注意点

- 必要なもの：`uv`、Homebrew の `ffmpeg` と `ffplay`、Xcode のコマンドラインツール、ターミナルの画面収録の許可。
- `leak.sh` が `FAILED` なら、撮りません。`shoot.py` を変えたときも、もう一度試します。
- pyrecslot の版が変わったら、0 からやり直します。

## 1. 予約から処理の完了までの例（動画）

### 撮影対象

サンプルのウインドウ 1 つと、pyrecslot のウインドウです。予約の開始を押してから、録画が終わって保存されるまでの 48 秒です。できるものは `mac-reserve-flow-言語.mp4` と表紙の `.jpg` です。

Docs の掲載先：GUI の使い方 > 予約から処理の完了までの例 > macOS の場合（[`ja/gui/overview.md`](../../../docs/src/content/docs/ja/gui/overview.md)）

### 撮影方法

```zsh
./film.sh flow 言語
./encode.sh flow 言語
```

### 注意点

- `film.sh` の終わりに出る `-player1` の `30/s` の 2 行のうち、良い方が `repeats` 5% 以下、`new/s min` 25 以上、`longest stop` 2 以下なら合格です。外れたら、`film.sh` から撮り直します。
- `STOPPED` が出たら、名前が出そうで止まったということです。撮らずに原因を調べます。
- 最初の 1 秒は数えていないので、止まって見えないかを目で確かめます。

## 2. 複数のウインドウの録画の例（動画）

### 撮影対象

サンプル A と B のウインドウと、pyrecslot のウインドウです。2 つのウインドウを同時に録画する 47.5 秒です。できるものは `mac-several-flow-言語.mp4` と表紙の `.jpg` です。

Docs の掲載先：複数のウインドウの録画 > 同じ時刻に録画する > 予約から録画の完了までの例（[`ja/gui/several-recordings.md`](../../../docs/src/content/docs/ja/gui/several-recordings.md)）

### 撮影方法

```zsh
./film.sh several-flow 言語
./encode.sh several-flow 言語
```

`encode.sh` が、A と B に同じ場面のコマを選んで並べ、最初の 0.5 秒を切り、できた動画の差を測ります。

### 注意点

- **A と B は、同じ動きに見えなければいけません。** ずれていると、同時に録画していないように見えます。最後の行が `more than one picture: 0` なら合格です。
- `player1` と `player2` の行が、`repeats` 5% 以下、`worst second` 25 以上なら合格です。`stops of 2 or more` に 0.5 秒より後の時刻があれば不合格です。
- 不合格なら、`film.sh` から撮り直します。同じ映像の仕上げをやり直しても、結果は変わりません。
- `STOPPED` が出たら、撮らずに原因を調べます。

## 3. crop処理と resize処理の実行（動画）

### 撮影対象

pyrecslot のウインドウだけです。crop処理と resize処理が進んで終わるまでの 14 秒です。できるものは `mac-process-videos-言語.mp4` と表紙の `.jpg` です。

Docs の掲載先：GUI での crop処理と resize処理 > 例：再生画面から映像の部分だけを切り出す > macOS の場合 > 範囲を選んで処理する（[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md)）

### 撮影方法

```zsh
./film.sh process 言語
./encode.sh process 言語
```

### 注意点

- 先に 0 の `sample.sh` が必要です。
- サンプルが映らないので、滑らかさの合格の値は使いません。進み具合の表示が止まって見えないかを、目で確かめます。
- `STOPPED` が出たら、撮らずに原因を調べます。

## 4. crop処理の範囲の選択（動画）

### 撮影対象

pyrecslot の、録画の一部を枠で選ぶ画面です。枠が動く 20 秒です。できるものは `mac-select-area-言語.mp4` と表紙の `.jpg` です。

Docs の掲載先：GUI での crop処理と resize処理 > 例：再生画面から映像の部分だけを切り出す > macOS の場合 > 範囲を選んで処理する（[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md)）

### 撮影方法

```zsh
./film.sh area 言語
./encode.sh area 言語
```

### 注意点

- 先に 0 の `sample.sh` が必要です。
- 枠は、マウスではなく道具が動かします。枠の動きがカクついて見えないかを、目で確かめます。
- `STOPPED` が出たら、撮らずに原因を調べます。

## 5. 複数の動画の一括撮影

### 撮影対象

1 から 4 のうち、必要なものだけです。

### 撮影方法

例として、複数の録画と範囲を選ぶ動画を、日本語版と英語版で撮ります。`in` のあとに、撮る種類だけを書きます。2 行とも同じにします。

```zsh
for k in several-flow area; do for l in ja en; do ./film.sh $k $l; done; done
for k in several-flow area; do for l in ja en; do ./encode.sh $k $l; done; done
```

### 注意点

- 0 の準備は、1 回だけで足ります。動画ごとに繰り返しません。
- 撮影は 1 本ずつ順番に進めます。同時に撮ると、カクつきます。
- 1 行目が終われば、Mac は使ってよいです。2 行目からは画面を収録しません。
- 不合格の動画があれば、その種類と言語だけを撮り直します。ほかはそのまま使います。
- 合格の値は、1 から 4 のそれぞれの注意点と同じです。

## 6. 画面の画像

### 撮影対象

pyrecslot のウインドウだけです。1 つの言語で 7 枚できます。

| 画像 | 写るもの | Docs の掲載先 |
| --- | --- | --- |
| `mac-gui` | 録画中、処理中、待機中、完了の一覧がある画面 | 概要 > 使用例 > GUI<br>[`ja/getting-started/overview.md`](../../../docs/src/content/docs/ja/getting-started/overview.md)<br>GUI の使い方 > ページの先頭<br>[`ja/gui/overview.md`](../../../docs/src/content/docs/ja/gui/overview.md) |
| `mac-window` | ウインドウを選んだ画面 | 録画ソフトの選び方 > GUI で録画する範囲を選ぶ<br>[`ja/getting-started/recorders.md`](../../../docs/src/content/docs/ja/getting-started/recorders.md) |
| `mac-several` | 1 つを録画中で、もう 1 つが予約待ちの画面 | 複数のウインドウの録画 > 別々の時刻に録画する<br>[`ja/gui/several-recordings.md`](../../../docs/src/content/docs/ja/gui/several-recordings.md) |
| `mac-log` | ログを開いた画面 | GUI のログ > ページの先頭<br>[`ja/gui/log.md`](../../../docs/src/content/docs/ja/gui/log.md) |
| `mac-crop-select` | 範囲を選ぶ画面 | GUI での crop処理と resize処理 > 例：再生画面から映像の部分だけを切り出す > macOS の場合 > 範囲を選んで処理する<br>[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md) |
| `mac-settings` | 設定（上と下の 2 枚をつなげる） | 設定ファイル > GUI で設定を編集する<br>[`ja/settings/config-file.md`](../../../docs/src/content/docs/ja/settings/config-file.md) |
| `mac-versions` | バージョン情報 | GUI の使い方 > バージョンとアプリの情報<br>[`ja/gui/overview.md`](../../../docs/src/content/docs/ja/gui/overview.md)<br>不具合の報告 > バージョン情報をコピーする<br>[`ja/reference/bug-report.md`](../../../docs/src/content/docs/ja/reference/bug-report.md) |

次の画像は、この手順書の対象外です。

| 画像 | Docs の掲載先 |
| --- | --- |
| `mac-corners` | GUI での crop処理と resize処理 > 例：再生画面から映像の部分だけを切り出す > macOS の場合 > 四隅が黒くなる理由<br>[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md) |

### 撮影方法

```zsh
./pics.sh 言語
./picfinish.sh 言語
```

1 枚だけ撮り直すときは、`pics.sh` の代わりに、次のどれか 1 つを実行します。

```zsh
./pic.sh gui 言語 gui-言語
./pic.sh window 言語 window-言語
./pic.sh several 言語 several-言語
SHOT_LOG=1 ./pic.sh log 言語 log-言語
SHOT_W=1240 ./pic.sh crop 言語 crop-言語
./pic.sh settings 言語 settings-top-言語
SHOT_SCROLL=1 ./pic.sh settings 言語 settings-low-言語
./pic.sh versions 言語 versions-言語
```

`picfinish.sh` は、その言語の 8 枚がすべて `raw/` にあるときに使えます。

### 注意点

- 先に 0 の `sample.sh` が必要です（`log` と `crop` で使います）。
- `nearest` と出たら、設定の画像のつなぎ目を目で確かめます。
- 設定の画像に、本物の設定や秘密情報が写っていないかを必ず見ます。作り物の設定だけが写ります。

## 7. 仕上げのやり直し

### 撮影対象

ありません。前に撮った映像（`$SHOOT/raw/`）を使います。

### 撮影方法

動画は 1 行目、画像は 2 行目です。種類は `flow`、`several-flow`、`process`、`area` です。

```zsh
./encode.sh 種類 言語
./picfinish.sh 言語
```

### 注意点

- `$SHOOT/raw/` の映像が消えていたら使えません。1 から 6 で撮り直します。Mac を再起動すると消えることがあります。
- 前の仕上がりは上書きされます。残したいときは、先に `$SHOOT/out` を別の名前でコピーします。
- 仕上げの道具や設定を直したときに使います。映像が原因の不合格は、撮り直します。

## 確認（必須）

### 撮影対象

新しくできた画像と動画だけです。前に確認が済んだものは、調べ直しません。

### 撮影方法

1. 滑らかさと A と B の差は、各番号の「注意点」の値で確かめます。
2. 名前を文字認識で調べます。動画は `.mp4` と `.jpg`、画像は `.png` を渡します。`names`、`real paths`、`old name` がすべて 0 で、`files` が 0 でなければ合格です。

   ```zsh
   ./check.sh $SHOOT/out/mac-several-flow-ja.mp4 $SHOOT/out/mac-several-flow-ja.jpg
   ```

   動画は 1 秒ごと、録画の開始と終了の前後は 1 コマずつを調べます。

3. 自分の目でも見ます。調べた結果と、確かめていないことを、`out/checks.txt` に書きます。
4. 確認用の HTML を作ります。画像と動画が、日本語版と英語版を並べて 1 つのファイルに入ります。Windows、macOS、Linux で同じ道具です。

   ```zsh
   python3 ../review.py $SHOOT/out
   open $SHOOT/out/review.html
   ```

5. メンテナーが `review.html` を目視で確認します。コミットに使うのは、そのまま残る `.png`、`.mp4`、`.jpg` です。

### 注意点

- 文字認識は、見落とすことがあります。撮影した人の目視と、メンテナーの確認は省けません。
- `old name` は、`pyrecslot` の先頭が読み取れず、1 件と数えられることがあります。出た画像を目で見て、本当に古い名前かを確かめます。
- Mac の外へ送る前、コミットの前、push の前に、それぞれメンテナーの承認が必要です。
- 名前が写っていたら、送らずに作業を止め、その画像や動画を使わずに、原因を直して撮り直します。

## 道具の一覧

| 道具 | 働き |
| --- | --- |
| `setup.sh` | 作業フォルダ、サンプル、文字認識の準備 |
| `../shoot.py`、`scene.sh`、`win.py` | 作り物の設定で場面を開く。名前が出そうなら止める |
| `leak.sh` | 本当に止まるかの試験 |
| `sample.sh` | 動画処理と範囲の選択に使う録画のサンプル |
| `film.sh`、`frames.py` | 動画の撮影と、コマの数え上げ |
| `encode.sh`、`align.py`、`bar.py`、`apart.py` | 動画の仕上げ、A と B をそろえる、差を測る |
| `pic.sh`、`pics.sh`、`picfinish.sh`、`picfinish.py` | 画像の撮影と仕上げ |
| `check.sh`、`ocr.swift` | 名前の写り込みの確認 |
| `../review.py` | 確認用の HTML |
