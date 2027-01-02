# 撮影の手順書（Linux 用）

**Linux 用です。Windows と macOS では実行できません。** pyrecslot のドキュメントに載せる Linux の画像と動画を、名前が写らないように、毎回同じ手順で撮るための手順書です。**上から全部を実行する必要はありません。** 「撮影対象」の表から番号を選び、その番号だけを実行します。

撮影は、画面のない Ubuntu 24.04 のコンテナの中で行います。道具が GNOME のデスクトップを開き、撮り終わると閉じます。

## 撮影対象

| 撮影対象 | Docs の掲載先（ページ > セクション、ファイル） | 実行する番号 | 収録画面<br>の有無 |
| --- | --- | --- | --- |
| 予約から処理の完了までの例（動画） | GUI の使い方 > 予約から処理の完了までの例 > Linux の場合<br>[`ja/gui/overview.md`](../../../docs/src/content/docs/ja/gui/overview.md) | 1 | あり |
| 複数のウインドウの録画の例（動画） | 複数のウインドウの録画 > 同じ時刻に録画する > 予約から録画の完了までの例<br>[`ja/gui/several-recordings.md`](../../../docs/src/content/docs/ja/gui/several-recordings.md) | 2 | あり |
| crop処理と resize処理の実行（動画） | GUI での crop処理と resize処理 > 例：再生画面から映像の部分だけを切り出す > Linux の場合 > 範囲を選んで処理する<br>[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md) | 3 | あり |
| crop処理の範囲の選択（動画） | GUI での crop処理と resize処理 > 例：再生画面から映像の部分だけを切り出す > Linux の場合 > 範囲を選んで処理する<br>[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md) | 4（`area`） | あり |
| crop処理の枠の調整（動画） | GUI での crop処理と resize処理 > 枠を調整する<br>[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md) | 4（`adjust`） | あり |
| crop処理の範囲の自動解析（動画） | GUI での crop処理と resize処理 > 範囲を自動で解析する<br>[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md) | 4（`auto`） | あり |
| 画面の画像 | 画像ごとに異なります。「6. 画面の画像」の表に、1 枚ずつ書いています。 | 6 | あり |

- どの番号も、終わったら「確認」を実行します。
- 掲載先は日本語版です。英語版は、`ja/` を除いた同じ名前のファイルの、同じ位置にあります。
- 収録画面は、コンテナの中のデスクトップです。手元の PC の画面は収録しません。

撮影のほかの作業は、次のとおりです。

| 作業 | 実行する番号 | 収録画面<br>の有無 |
| --- | --- | --- |
| 初回の準備、pyrecslot の新しい版への切り替え | 0 | あり（試験とサンプルのみ） |
| 複数の動画の一括撮影 | 5（「確認」は最後に 1 回） | あり |
| 仕上げのやり直し | 7 | なし |
| 確認用の HTML の作成 | 「確認」の 4 | なし |

**どの場合も省けないもの**は、名前の写り込みの確認、動画の滑らかさの確認、メンテナーの目視での確認の 3 つです。

## 共通の準備

1. 写ってはいけない言葉の一覧を、自分の clone の `.git/info/private-words` に作ります。1 行に 1 つ、自分の名前、ユーザー名、PC の名前、メールアドレスなどを書きます。この場所は Git に入りません。一覧がないと、道具は撮らずに止まります。中身は表示も送信もしません。
2. このフォルダで、次の 1 行を実行します。ターミナルを開くたびに必要です。作業フォルダは、ホームフォルダの外ならどこでもかまいません。

```bash
export SHOOT=/tmp/pyrecslot-shoot
```

下の `言語` は `ja` か `en` に置き換えます。

## 0. 初回の準備

### 撮影対象

ありません。作業フォルダ、サンプルの動画、デスクトップの部品を用意します。

### 撮影方法

```bash
./setup.sh
./leak.sh
./sample.sh
```

- `setup.sh`：`origin/main` の版で撮ります。ほかの版で撮るときは、`./setup.sh コミット` とします。
- `leak.sh`：名前が出そうな場面で本当に止まるかの試験です。最後に `PASSED` と出れば合格です。
- `sample.sh`：3、4、6 を実行するときだけ必要です。1 と 2 だけなら省けます。

### 注意点

- 必要なもの：root で使える Ubuntu 24.04 のコンテナ、`uv`、`drawtext` が使える `ffmpeg`。**ふだん使う PC では実行しません。** デスクトップの部品を apt で入れ、システムのフォルダを一時的に変えるためです。
- `leak.sh` が `FAILED` なら、撮りません。`shoot.py` を変えたときも、もう一度試します。
- pyrecslot の版が変わったら、0 からやり直します。
- コンテナを作り直したら、作業フォルダは消えています。0 からやり直します。

## 1. 予約から処理の完了までの例（動画）

### 撮影対象

サンプルのウインドウ 1 つ、pyrecslot のウインドウ、録画するウインドウを選ぶデスクトップの画面です。予約の開始を押してから、録画と処理が終わるまでの 47 秒です。できるものは `linux-reserve-flow-言語.mp4` と表紙の `.jpg` です。

Docs の掲載先：GUI の使い方 > 予約から処理の完了までの例 > Linux の場合（[`ja/gui/overview.md`](../../../docs/src/content/docs/ja/gui/overview.md)）

### 撮影方法

```bash
./film.sh flow 言語
./encode.sh flow 言語
```

### 注意点

- `encode.sh` の結果が、`moving/s min` 25 以上、`repeats` 5% 以下、`longest still` 0.07 秒以下なら合格です。外れたら、`film.sh` から撮り直します。
- crop処理と resize処理が「完了」になっているかを、目で確かめます。滑らかでも、処理に失敗していることがあります。
- `STOPPED` が出たら、名前が出そうで止まったということです。撮らずに原因を調べます。

## 2. 複数のウインドウの録画の例（動画）

### 撮影対象

サンプル A と B のウインドウ、pyrecslot のウインドウ、録画するウインドウを選ぶデスクトップの画面です。2 つのウインドウを同時に録画する 49 秒です。できるものは `linux-several-flow-言語.mp4` と表紙の `.jpg` です。

Docs の掲載先：複数のウインドウの録画 > 同じ時刻に録画する > 予約から録画の完了までの例（[`ja/gui/several-recordings.md`](../../../docs/src/content/docs/ja/gui/several-recordings.md)）

### 撮影方法

```bash
./film.sh several-flow 言語
./encode.sh several-flow 言語
```

`film.sh` が、A と B を同じ時刻に再生し始めます。`encode.sh` は、撮ったコマから繰り返しの少ないものを選びます。

### 注意点

- **A と B は、同じ動きに見えなければいけません。** ずれていると、同時に録画していないように見えます。`B behind A: 0 frames` と `apart by more than one frame: 0` なら合格です。
- `A` と `B` の行が、`moving/s min` 25 以上、`repeats` 5% 以下、`longest still` 2 以下なら合格です。
- 不合格なら、`film.sh` から撮り直します。同じ映像の仕上げをやり直しても、結果は変わりません。
- `STOPPED` が出たら、撮らずに原因を調べます。

## 3. crop処理と resize処理の実行（動画）

### 撮影対象

pyrecslot のウインドウだけです。crop処理と resize処理が進み、終わった 3 秒後までです。長さは、処理の速さで変わります。できるものは `linux-process-videos-言語.mp4` と表紙の `.jpg` です。

Docs の掲載先：GUI での crop処理と resize処理 > 例：再生画面から映像の部分だけを切り出す > Linux の場合 > 範囲を選んで処理する（[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md)）

### 撮影方法

```bash
./film.sh process 言語
./encode.sh process 言語
```

### 注意点

- 先に 0 の `sample.sh` が必要です。
- サンプルが映らないので、滑らかさの合格の値は使いません。進み具合の表示は、pyrecslot が 1 秒に 2 回ほど更新します。それより長く止まって見えないかを、目で確かめます。最後に「完了」と出ているかも見ます。
- `STOPPED` が出たら、撮らずに原因を調べます。

## 4. crop処理の範囲の選択（動画）

### 撮影対象

pyrecslot の、録画の一部を枠で選ぶ画面です。

| 種類 | 写るもの | できるもの | Docs の掲載先 |
| --- | --- | --- | --- |
| `area` | 枠を描き、角を合わせて、名前を付けて保存する | `linux-select-area-言語` | GUI での crop処理と resize処理 > 例：再生画面から映像の部分だけを切り出す > Linux の場合 > 範囲を選んで処理する<br>[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md) |
| `adjust` | 枠の辺、角、内側、矢印キーで調整する | `linux-adjust-言語` | GUI での crop処理と resize処理 > 枠を調整する<br>[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md) |
| `auto` | 自動解析で枠が入る | `linux-auto-detect-言語` | GUI での crop処理と resize処理 > 範囲を自動で解析する<br>[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md) |

どれも `.mp4` と表紙の `.jpg` ができます。

### 撮影方法

`種類` は `area`、`adjust`、`auto` のどれかです。

```bash
./film.sh 種類 言語
./encode.sh 種類 言語
```

### 注意点

- 先に 0 の `sample.sh` が必要です。
- 枠は、マウスではなく道具が動かします。`area` と `adjust` は、GPU がないと枠の表示が遅れるため、4 倍ゆっくり撮って 4 倍の速さにします。
- `area` と `adjust` は、`longest stop inside a movement` が 2 以下なら合格です。
- `auto` は、続けて動くものがないので数えません。枠が映像の範囲に合っているかを、目で確かめます。
- `STOPPED` が出たら、撮らずに原因を調べます。

## 5. 複数の動画の一括撮影

### 撮影対象

1 から 4 のうち、必要なものだけです。

### 撮影方法

例として、複数の録画と範囲を選ぶ動画を、日本語版と英語版で撮ります。`in` のあとに、撮る種類だけを書きます。2 行とも同じにします。

```bash
for k in several-flow area; do for l in ja en; do ./film.sh $k $l; done; done
for k in several-flow area; do for l in ja en; do ./encode.sh $k $l; done; done
```

### 注意点

- 0 の準備は、1 回だけで足ります。動画ごとに繰り返しません。
- 撮影は 1 本ずつ順番に進めます。同時に始めると、`Another desktop is open` と出て止まります。撮影中は、ほかの重い処理も動かしません。
- 不合格の動画があれば、その種類と言語だけを撮り直します。ほかはそのまま使います。
- 合格の値は、1 から 4 のそれぞれの注意点と同じです。

## 6. 画面の画像

### 撮影対象

pyrecslot のウインドウだけです。`choose-window` だけは、録画するウインドウを選ぶデスクトップの画面です。1 つの言語で 11 枚できます。

| 名前 | 写るもの | できるもの | Docs の掲載先 |
| --- | --- | --- | --- |
| `gui` | 録画中、処理中、待機中、完了の一覧がある画面 | `linux-gui` | 概要 > 使用例 > GUI<br>[`ja/getting-started/overview.md`](../../../docs/src/content/docs/ja/getting-started/overview.md)<br>GUI の使い方 > ページの先頭<br>[`ja/gui/overview.md`](../../../docs/src/content/docs/ja/gui/overview.md) |
| `window` | ウインドウを選んだ画面 | `linux-window` | 録画ソフトの選び方 > GUI で録画する範囲を選ぶ > Linux の Wayland の場合<br>[`ja/getting-started/recorders.md`](../../../docs/src/content/docs/ja/getting-started/recorders.md) |
| `two-windows` | ウインドウを 2 つ選んだ画面 | `linux-two-windows` | 複数のウインドウの録画 > 同じ時刻に録画する > Linux の Wayland の場合<br>[`ja/gui/several-recordings.md`](../../../docs/src/content/docs/ja/gui/several-recordings.md) |
| `several` | 1 つを録画中で、もう 1 つが予約待ちの画面 | `linux-several` | 複数のウインドウの録画 > 別々の時刻に録画する<br>[`ja/gui/several-recordings.md`](../../../docs/src/content/docs/ja/gui/several-recordings.md) |
| `log` | ログを開いた画面 | `linux-log` | GUI のログ > ページの先頭<br>[`ja/gui/log.md`](../../../docs/src/content/docs/ja/gui/log.md) |
| `crop` | 範囲を選ぶ画面 | `linux-crop-select` | GUI での crop処理と resize処理 > 例：再生画面から映像の部分だけを切り出す > Linux の場合 > 範囲を選んで処理する<br>[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md) |
| `auto` | 自動解析で枠が入った画面 | `linux-crop-auto` | GUI での crop処理と resize処理 > 範囲を自動で解析する<br>[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md) |
| `adjust` | 枠を調整した画面 | `linux-crop-adjust` | GUI での crop処理と resize処理 > 範囲を選ぶ画面<br>[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md) |
| `settings` | 設定 | `linux-settings` | 設定ファイル > GUI で設定を編集する<br>[`ja/settings/config-file.md`](../../../docs/src/content/docs/ja/settings/config-file.md) |
| `versions` | バージョン情報 | `linux-versions` | GUI の使い方 > バージョンとアプリの情報<br>[`ja/gui/overview.md`](../../../docs/src/content/docs/ja/gui/overview.md)<br>不具合の報告 > バージョン情報をコピーする<br>[`ja/reference/bug-report.md`](../../../docs/src/content/docs/ja/reference/bug-report.md) |
| `choose-window` | 録画するウインドウを選ぶ画面 | `linux-choose-window` | インストール > 画面の録画の許可 > Linux の場合<br>[`ja/getting-started/installation.md`](../../../docs/src/content/docs/ja/getting-started/installation.md)<br>録画ソフトの選び方 > GUI で録画する範囲を選ぶ > Linux の Wayland の場合<br>[`ja/getting-started/recorders.md`](../../../docs/src/content/docs/ja/getting-started/recorders.md) |

録画した映像そのものの画像は、3 枚です。言語による違いはありません。

| できるもの | 写るもの | Docs の掲載先 |
| --- | --- | --- |
| `linux-crop-before` | 処理前の映像 | GUI での crop処理と resize処理 > 例：再生画面から映像の部分だけを切り出す > Linux の場合 > 範囲を選んで処理する<br>[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md) |
| `linux-crop-after` | 処理後の映像 | GUI での crop処理と resize処理 > 例：再生画面から映像の部分だけを切り出す > Linux の場合 > 範囲を選んで処理する<br>[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md) |
| `linux-corners` | 角の拡大 | GUI での crop処理と resize処理 > 例：再生画面から映像の部分だけを切り出す > Linux の場合 > タイトルバーの角<br>[`ja/gui/crop-and-resize.md`](../../../docs/src/content/docs/ja/gui/crop-and-resize.md) |

次の画像は、この手順書の対象外です。

| 画像 | Docs の掲載先 |
| --- | --- |
| `detect-preview` | クロップ範囲の解析（pyrecslot detect-crop） > 使い方の例 > 範囲を調べる<br>[`ja/cli/detect-crop.md`](../../../docs/src/content/docs/ja/cli/detect-crop.md) |
| `detect-mask-frames`、`detect-mask-interval` | クロップ範囲の解析（pyrecslot detect-crop） > 解析の方式 > 方式が見た部分を画像で確かめる<br>[`ja/cli/detect-crop.md`](../../../docs/src/content/docs/ja/cli/detect-crop.md) |

### 撮影方法

```bash
./pics.sh 言語
```

必要な画像だけを撮るときは、名前を並べます。

```bash
./pics.sh 言語 settings versions
```

録画した映像そのものの 3 枚は、次の 1 行で作ります。

```bash
$SHOOT/src/.venv/bin/python picfinish.py $SHOOT - before
```

### 注意点

- 先に 0 の `sample.sh` が必要です（`log`、`crop`、`auto`、`adjust`、録画した映像の 3 枚で使います）。
- `log` は、隠れている行も含めて、すべての行が文字で出ます。保存先がすべて `$HOME` で始まるかを、1 行ずつ確かめます。
- `several` は、日付が変わる前後に撮ると「翌日」と出ます。時間をずらして撮ります。
- 設定の画像に、本物の設定や秘密情報が写っていないかを必ず見ます。作り物の設定だけが写ります。

## 7. 仕上げのやり直し

### 撮影対象

ありません。前に撮った映像（`$SHOOT/raw/`）を使います。

### 撮影方法

動画は 1 行目、画像は 2 行目です。`種類` は `flow`、`several-flow`、`process`、`area`、`adjust`、`auto` です。`名前` は 6 の表の名前で、いくつでも並べられます。

```bash
./encode.sh 種類 言語
$SHOOT/src/.venv/bin/python picfinish.py $SHOOT 言語 名前
```

### 注意点

- `$SHOOT/raw/` の映像が消えていたら使えません。1 から 6 で撮り直します。
- 前の仕上がりは上書きされます。残したいときは、先に `$SHOOT/out` を別の名前でコピーします。
- 仕上げの道具や設定を直したときに使います。映像が原因の不合格は、撮り直します。

## 確認（必須）

### 撮影対象

新しくできた画像と動画だけです。前に確認が済んだものは、調べ直しません。

### 撮影方法

1. 滑らかさと A と B の差は、各番号の「注意点」の値で確かめます。
2. 名前を文字認識で調べます。動画は `.mp4` と `.jpg`、画像は `.png` を渡します。`names` と `real paths` が 0 で、`files` が 0 でなければ合格です。`old name` が 0 でないときは、出た画像を目で見て確かめます。

   ```bash
   ./check.sh $SHOOT/out/linux-several-flow-ja.mp4 $SHOOT/out/linux-several-flow-ja.jpg
   ```

   動画は 1 秒ごと、録画の開始と終了の前後は 1 秒に 5 枚を調べます。

3. 自分の目でも見ます。調べた結果と、確かめていないことを、`out/checks.txt` に書きます。
4. 確認用の HTML を作ります。画像と動画が、日本語版と英語版を並べて 1 つのファイルに入ります。Windows、macOS、Linux で同じ道具です。

   ```bash
   python3 ../review.py $SHOOT/out
   ```

5. メンテナーが `review.html` を目視で確認します。コミットに使うのは、そのまま残る `.png`、`.mp4`、`.jpg` です。

### 注意点

- 文字認識は、見落とすことがあります。撮影した人の目視と、メンテナーの確認は省けません。
- `old name` は、色の変わる背景の上の `pyrecslot` が `recslot` と読まれると、0 になりません。本当に古い名前かを、目で確かめます。
- コンテナの外へ送る前、コミットの前、push の前に、それぞれメンテナーの承認が必要です。
- 名前が写っていたら、送らずに作業を止め、その画像や動画を使わずに、原因を直して撮り直します。

## 道具の一覧

| 道具 | 働き |
| --- | --- |
| `setup.sh`、`packages.txt`、`sample.py` | 作業フォルダ、デスクトップの部品、サンプルの準備 |
| `../shoot.py`、`lib.sh` | 作り物の設定で場面を開く。名前が出そうなら止める |
| `desktop.sh`、`desk.py`、`player.py` | 画面のないデスクトップ、その撮影と操作、サンプルの再生 |
| `leak.sh` | 本当に止まるかの試験 |
| `sample.sh` | 動画処理と範囲の選択に使う録画のサンプル |
| `film.sh` | 動画の撮影 |
| `encode.sh`、`hold.py`、`even60.py`、`bar.py`、`drag.py` | 動画の仕上げ、滑らかさと A と B の差を測る |
| `pics.sh`、`picfinish.py` | 画像の撮影と仕上げ |
| `check.sh`、`names.py` | 名前の写り込みの確認 |
| `../review.py` | 確認用の HTML |
