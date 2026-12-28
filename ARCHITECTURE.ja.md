# アーキテクチャ

[English](ARCHITECTURE.md)

`src/recslot` のフォルダと、その関係です。矢印は、使う側から使われる側に向いています。

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders-ja-dark.svg">
  <img alt="recslot のフォルダの関係図。gui と cli が上にあり、下の 5 つのフォルダを使う。その中心に reservation がある。" src="docs/assets/img/folders-ja-light.svg">
</picture>
</p>

ほとんどのフォルダが使う `locales` と、`src/recslot` 直下のファイルは、図にありません。

## ソースファイル構造

ファイル名をクリックすると、そのファイルが開きます。

<!-- begin: source -->

<details open>
<summary><b>gui</b>（recslot の画面）</summary>

<pre>src/recslot/gui/
├── <a id="user-content-source-gui-__init__.py" href="src/recslot/gui/__init__.py">__init__.py</a>         # 画面を起動する入り口
├── <a id="user-content-source-gui-app.py" href="src/recslot/gui/app.py">app.py</a>              # 予約の入力欄、ボタン、ログなど、画面全体を組み立てる
├── <a id="user-content-source-gui-session.py" href="src/recslot/gui/session.py">session.py</a>          # 入力内容の確認と、予約の実行。画面の描画は含まない
├── <a id="user-content-source-gui-reservations.py" href="src/recslot/gui/reservations.py">reservations.py</a>     # 1 件、または複数の予約を並行して動かし、時間の重なりを確認する
├── <a id="user-content-source-gui-recorder_view.py" href="src/recslot/gui/recorder_view.py">recorder_view.py</a>    # 録画方式と、録画するウィンドウやディスプレイを選ぶ欄
├── <a id="user-content-source-gui-clock_view.py" href="src/recslot/gui/clock_view.py">clock_view.py</a>       # 予約の時刻と残り時間の欄。複数の予約は一覧で示す
├── <a id="user-content-source-gui-timecheck.py" href="src/recslot/gui/timecheck.py">timecheck.py</a>        # 入力した時刻や録画時間が正しいかを、入力中に示す
├── <a id="user-content-source-gui-queue_view.py" href="src/recslot/gui/queue_view.py">queue_view.py</a>       # 録画中、処理中、完了した動画の一覧
├── <a id="user-content-source-gui-cropselect_view.py" href="src/recslot/gui/cropselect_view.py">cropselect_view.py</a>  # 動画の 1 コマの上で、残す範囲を囲む画面
├── <a id="user-content-source-gui-window.py" href="src/recslot/gui/window.py">window.py</a>           # ダイアログが収まるように画面を広げ、後で戻す
├── <a id="user-content-source-gui-update.py" href="src/recslot/gui/update.py">update.py</a>           # 新しいバージョンが GitHub にあるかを調べる
├── <a id="user-content-source-gui-versions.py" href="src/recslot/gui/versions.py">versions.py</a>         # 不具合の報告に貼る、バージョンの一覧を作る
├── <a id="user-content-source-gui-taskbar.py" href="src/recslot/gui/taskbar.py">taskbar.py</a>          # タスクバーに recslot の名前とアイコンを出す（Windows のみ）
├── <a id="user-content-source-gui-macapp.py" href="src/recslot/gui/macapp.py">macapp.py</a>           # Dock とメニューバーに recslot の名前とアイコンを出す（macOS のみ）
├── <a id="user-content-source-gui-macinstall.py" href="src/recslot/gui/macinstall.py">macinstall.py</a>       # 「アプリケーション」フォルダに、画面を開くアプリを登録する（macOS のみ）
├── <a id="user-content-source-gui-macpicker.py" href="src/recslot/gui/macpicker.py">macpicker.py</a>        # フォルダや動画を選ぶダイアログ（macOS のみ）
├── <a id="user-content-source-gui-linuxpicker.py" href="src/recslot/gui/linuxpicker.py">linuxpicker.py</a>      # フォルダや動画を選ぶダイアログ（Linux のみ）
└── assets/
    ├── <a id="user-content-source-gui-assets-recslot.ico" href="src/recslot/gui/assets/recslot.ico">recslot.ico</a>     # アイコン（Windows のみ）
    ├── <a id="user-content-source-gui-assets-recslot.icns" href="src/recslot/gui/assets/recslot.icns">recslot.icns</a>    # アイコン（macOS のみ）
    └── <a id="user-content-source-gui-assets-recslot.png" href="src/recslot/gui/assets/recslot.png">recslot.png</a>     # PNG 形式のアイコン。recslot の動作には使わない</pre>

</details>

<details open>
<summary><b>cli</b>（recslot コマンド）</summary>

<pre>src/recslot/cli/
├── <a id="user-content-source-cli-__init__.py" href="src/recslot/cli/__init__.py">__init__.py</a>  # recslot コマンドの入り口
├── <a id="user-content-source-cli-app.py" href="src/recslot/cli/app.py">app.py</a>       # run、stop、crop など、すべてのコマンドとオプション
├── <a id="user-content-source-cli-helptext.py" href="src/recslot/cli/helptext.py">helptext.py</a>  # 日本語でも行が崩れないヘルプを表示する
└── <a id="user-content-source-cli-picker.py" href="src/recslot/cli/picker.py">picker.py</a>    # 録画するウィンドウを、ターミナルの一覧から選ぶ</pre>

</details>

<details open>
<summary><b>reservation</b>（予約の待機、録画の開始と停止、ファイルの移動）</summary>

<pre>src/recslot/reservation/
├── <a id="user-content-source-reservation-__init__.py" href="src/recslot/reservation/__init__.py">__init__.py</a>    # フォルダを Python のパッケージにする
├── <a id="user-content-source-reservation-runner.py" href="src/recslot/reservation/runner.py">runner.py</a>      # 予約の本体。待機、録画の開始と停止、その後の処理を順に進める
├── <a id="user-content-source-reservation-schedule.py" href="src/recslot/reservation/schedule.py">schedule.py</a>    # 「21:00」や「1h30m」を読み取り、開始と終了の時刻を決める
├── <a id="user-content-source-reservation-detect.py" href="src/recslot/reservation/detect.py">detect.py</a>      # 動画ファイルが増え続けているかを見て、録画中かどうかを判断する
├── <a id="user-content-source-reservation-watch.py" href="src/recslot/reservation/watch.py">watch.py</a>       # 録画が途中で止まっていないかを見張る
├── <a id="user-content-source-reservation-mover.py" href="src/recslot/reservation/mover.py">mover.py</a>       # 録画の終わったファイルを見つけ、保存先へ移す
├── <a id="user-content-source-reservation-space.py" href="src/recslot/reservation/space.py">space.py</a>       # ディスクの空きが録画に足りるかを計算する
├── <a id="user-content-source-reservation-several.py" href="src/recslot/reservation/several.py">several.py</a>     # 同時に動く予約の間で、状態、停止の依頼、必要なディスク容量を共有する
├── <a id="user-content-source-reservation-power.py" href="src/recslot/reservation/power.py">power.py</a>       # 予約の間、PC がスリープしないようにする
├── <a id="user-content-source-reservation-hotkey.py" href="src/recslot/reservation/hotkey.py">hotkey.py</a>      # 「alt+f9」のような文字を、送るキーに直す
├── <a id="user-content-source-reservation-sender.py" href="src/recslot/reservation/sender.py">sender.py</a>      # NVIDIA App の録画を操作するキーを送る（Windows のみ）
├── <a id="user-content-source-reservation-foreground.py" href="src/recslot/reservation/foreground.py">foreground.py</a>  # 最前面のウィンドウがキー入力を拒まないかを、送る前に調べる（Windows のみ）
├── <a id="user-content-source-reservation-capture.py" href="src/recslot/reservation/capture.py">capture.py</a>     # NVIDIA App の録画の保存先を、その設定から読む（Windows のみ）
└── <a id="user-content-source-reservation-holders.py" href="src/recslot/reservation/holders.py">holders.py</a>     # 動画ファイルを開いているプログラムを調べる（Windows のみ）</pre>

</details>

<details open>
<summary><b>recording</b>（映像と音の録画）</summary>

<pre>src/recslot/recording/
├── <a id="user-content-source-recording-__init__.py" href="src/recslot/recording/__init__.py">__init__.py</a>        # フォルダを Python のパッケージにする
├── <a id="user-content-source-recording-windowchoice.py" href="src/recslot/recording/windowchoice.py">windowchoice.py</a>    # 題名の一部や番号から、録画するウィンドウを決める
├── <a id="user-content-source-recording-captureerror.py" href="src/recslot/recording/captureerror.py">captureerror.py</a>    # 録画できない理由を伝えるエラー
├── <a id="user-content-source-recording-blackpart.py" href="src/recslot/recording/blackpart.py">blackpart.py</a>       # 大きな黒い部分を見つける。保護された動画が黒く録画されていないかの目安
├── <a id="user-content-source-recording-ffrecord.py" href="src/recslot/recording/ffrecord.py">ffrecord.py</a>        # ffmpeg で録画し、音と合わせて MP4 にする。録画の設定項目は macOS の録画も使う
├── <a id="user-content-source-recording-childjob.py" href="src/recslot/recording/childjob.py">childjob.py</a>        # recslot が強制終了したとき、録画中の ffmpeg も終了させる（Windows と Linux のみ）
├── <a id="user-content-source-recording-screens.py" href="src/recslot/recording/screens.py">screens.py</a>         # Windows のウィンドウとディスプレイの一覧を作る。一覧の項目の形は全 OS で共通
├── <a id="user-content-source-recording-loopback.py" href="src/recslot/recording/loopback.py">loopback.py</a>        # PC で鳴っている音を取り込む（Windows のみ）
├── <a id="user-content-source-recording-sckrecord.py" href="src/recslot/recording/sckrecord.py">sckrecord.py</a>       # OS の録画機能（ScreenCaptureKit）での録画を進める（macOS のみ）
├── <a id="user-content-source-recording-severalwindows.py" href="src/recslot/recording/severalwindows.py">severalwindows.py</a>  # 複数のウインドウを同時に録画し、1 つが終わっても残りを続ける。録画方式によらない共通の部分
├── <a id="user-content-source-recording-sckseveral.py" href="src/recslot/recording/sckseveral.py">sckseveral.py</a>      # 複数のウインドウを ScreenCaptureKit で録画する（macOS のみ）
├── <a id="user-content-source-recording-ffseveral.py" href="src/recslot/recording/ffseveral.py">ffseveral.py</a>       # 複数のウインドウを、それぞれ別の ffmpeg で録画する（Windows と Linux のみ）
├── <a id="user-content-source-recording-sckshared.py" href="src/recslot/recording/sckshared.py">sckshared.py</a>       # 同時に動く予約の間で、録画のプロセスと消音を共有する（macOS のみ）
├── <a id="user-content-source-recording-sck.py" href="src/recslot/recording/sck.py">sck.py</a>             # ScreenCaptureKit を直接呼び出す（macOS のみ）
├── <a id="user-content-source-recording-sckhelper.py" href="src/recslot/recording/sckhelper.py">sckhelper.py</a>       # ScreenCaptureKit を別のプロセスで動かし、応答が止まるのを防ぐ（macOS のみ）
├── <a id="user-content-source-recording-macmute.py" href="src/recslot/recording/macmute.py">macmute.py</a>         # 録画の間だけスピーカーを消音し、後で元に戻す（macOS のみ）
├── <a id="user-content-source-recording-waylandrecord.py" href="src/recslot/recording/waylandrecord.py">waylandrecord.py</a>   # Wayland の画面を録画する（Linux のみ）
├── <a id="user-content-source-recording-portal.py" href="src/recslot/recording/portal.py">portal.py</a>          # Wayland での録画の許可と、スリープの防止をデスクトップに頼む（Linux のみ）
├── <a id="user-content-source-recording-x11record.py" href="src/recslot/recording/x11record.py">x11record.py</a>       # X11 の画面を録画する（Linux のみ）
├── <a id="user-content-source-recording-x11.py" href="src/recslot/recording/x11.py">x11.py</a>             # X11 のウィンドウとディスプレイの一覧を作る（Linux のみ）
├── <a id="user-content-source-recording-pulse.py" href="src/recslot/recording/pulse.py">pulse.py</a>           # PC で鳴っている音を取り込む（Linux のみ）
└── <a id="user-content-source-recording-programsound.py" href="src/recslot/recording/programsound.py">programsound.py</a>    # 録画するウインドウのアプリの音を、PipeWire から取り込む（Linux のみ）</pre>

</details>

<details open>
<summary><b>cropping</b>（動画のクロップとリサイズ）</summary>

<pre>src/recslot/cropping/
├── <a id="user-content-source-cropping-__init__.py" href="src/recslot/cropping/__init__.py">__init__.py</a>    # フォルダを Python のパッケージにする
├── <a id="user-content-source-cropping-crop.py" href="src/recslot/cropping/crop.py">crop.py</a>        # ffmpeg でクロップとリサイズを行い、順番待ちの動画も処理する
├── <a id="user-content-source-cropping-cropdetect.py" href="src/recslot/cropping/cropdetect.py">cropdetect.py</a>  # 動画の中で動いている部分を探し、残す範囲を自動で決める
└── <a id="user-content-source-cropping-cropselect.py" href="src/recslot/cropping/cropselect.py">cropselect.py</a>  # 手で範囲を選ぶときの、コマの取り出しと座標の計算</pre>

</details>

<details open>
<summary><b>discord</b>（通知と、状況を答えるボット）</summary>

<pre>src/recslot/discord/
├── <a id="user-content-source-discord-__init__.py" href="src/recslot/discord/__init__.py">__init__.py</a>     # フォルダを Python のパッケージにする
├── <a id="user-content-source-discord-notify.py" href="src/recslot/discord/notify.py">notify.py</a>       # 録画の開始、完了、警告、エラーを Discord に知らせる
├── <a id="user-content-source-discord-discord_bot.py" href="src/recslot/discord/discord_bot.py">discord_bot.py</a>  # Discord の /status に答えるボット
├── <a id="user-content-source-discord-report.py" href="src/recslot/discord/report.py">report.py</a>       # ボットが返す、予約と処理の状況の文章を作る
├── <a id="user-content-source-discord-credentials.py" href="src/recslot/discord/credentials.py">credentials.py</a>  # Discord の秘密情報を、資格情報マネージャーに保存する（Windows のみ）
└── <a id="user-content-source-discord-keychain.py" href="src/recslot/discord/keychain.py">keychain.py</a>     # Discord の秘密情報を、キーチェーンに保存する（macOS のみ）</pre>

</details>

<details open>
<summary><b>console</b>（ターミナルへの表示と質問）</summary>

<pre>src/recslot/console/
├── <a id="user-content-source-console-__init__.py" href="src/recslot/console/__init__.py">__init__.py</a>  # フォルダを Python のパッケージにする
├── <a id="user-content-source-console-log.py" href="src/recslot/console/log.py">log.py</a>       # 実行の記録を、ターミナルとログファイルに書く
├── <a id="user-content-source-console-prompt.py" href="src/recslot/console/prompt.py">prompt.py</a>    # 「はい／いいえ」を尋ね、一定の時間だけ返事を待つ
├── <a id="user-content-source-console-links.py" href="src/recslot/console/links.py">links.py</a>     # 保存先のパスを、クリックできるリンクにする
├── <a id="user-content-source-console-launcher.py" href="src/recslot/console/launcher.py">launcher.py</a>  # リンクのクリックで、動画を選んでフォルダを開く小さなファイルを作る（Windows と macOS のみ）
└── <a id="user-content-source-console-terminal.py" href="src/recslot/console/terminal.py">terminal.py</a>  # ターミナルが文字の位置の指定に対応しているかを調べる</pre>

</details>

<details open>
<summary><b>src/recslot 直下</b>（設定や言語など）</summary>

<pre>src/recslot/
├── <a id="user-content-source-__init__.py" href="src/recslot/__init__.py">__init__.py</a>   # recslot のバージョン番号
├── <a id="user-content-source-__main__.py" href="src/recslot/__main__.py">__main__.py</a>   # python -m recslot で起動したときの入り口
├── <a id="user-content-source-config.py" href="src/recslot/config.py">config.py</a>     # 設定ファイル（config.toml）を読み、値を確かめる
├── <a id="user-content-source-settings.py" href="src/recslot/settings.py">settings.py</a>   # 画面で変えた設定を config.toml に保存する
├── <a id="user-content-source-state.py" href="src/recslot/state.py">state.py</a>      # 実行中の予約の状態を保存し、stop と status に伝える
├── <a id="user-content-source-i18n.py" href="src/recslot/i18n.py">i18n.py</a>       # 日本語と英語の文章を切り替える
├── <a id="user-content-source-home.py" href="src/recslot/home.py">home.py</a>       # 表示するパスから、ユーザー名の入るホームフォルダを隠す
├── <a id="user-content-source-clock.py" href="src/recslot/clock.py">clock.py</a>      # 現在時刻と待機。テストでは偽の時計に替える
├── <a id="user-content-source-processes.py" href="src/recslot/processes.py">processes.py</a>  # recslot を起動したターミナルなど、プログラムの親子関係を調べる
├── <a id="user-content-source-tls.py" href="src/recslot/tls.py">tls.py</a>        # HTTPS 接続の設定。ウイルス対策ソフトとの組み合わせで起きる異常終了を避ける
└── <a id="user-content-source-reveal.py" href="src/recslot/reveal.py">reveal.py</a>     # リンクから起動され、動画を選んだ状態でエクスプローラーを開く（Windows のみ）</pre>

</details>

<details open>
<summary><b>locales</b>（画面や通知に出す文章）</summary>

<pre>src/recslot/locales/
├── <a id="user-content-source-locales-__init__.py" href="src/recslot/locales/__init__.py">__init__.py</a>  # フォルダを Python のパッケージにする
├── <a id="user-content-source-locales-ja.toml" href="src/recslot/locales/ja.toml">ja.toml</a>      # 日本語の文章
└── <a id="user-content-source-locales-en.toml" href="src/recslot/locales/en.toml">en.toml</a>      # 英語の文章</pre>

</details>

<!-- end: source -->

## テストファイル構造

多くのテストは、確かめるソースと同じフォルダ名とファイル名です。

例：`cropping/crop.py` と `tests/cropping/test_crop.py`

<!-- begin: tests -->

<details>
<summary><b>gui</b>（recslot の画面）</summary>

<pre>tests/gui/
├── __init__.py                  # フォルダを Python のパッケージにする
├── test_reservations_ffmpeg.py  # 時間の重なる複数の予約（Windows の ffmpeg）
├── test_app.py                  # <a href="#user-content-source-gui-app.py">app.py</a> のテスト
├── test_cropselect_view.py      # <a href="#user-content-source-gui-cropselect_view.py">cropselect_view.py</a> のテスト
├── test_macapp.py               # <a href="#user-content-source-gui-macapp.py">macapp.py</a> のテスト
├── test_macinstall.py           # <a href="#user-content-source-gui-macinstall.py">macinstall.py</a> のテスト
├── test_macpicker.py            # <a href="#user-content-source-gui-macpicker.py">macpicker.py</a> のテスト
├── test_reservations.py         # <a href="#user-content-source-gui-reservations.py">reservations.py</a> のテスト
├── test_session.py              # <a href="#user-content-source-gui-session.py">session.py</a> のテスト
├── test_taskbar.py              # <a href="#user-content-source-gui-taskbar.py">taskbar.py</a> のテスト
├── test_timecheck.py            # <a href="#user-content-source-gui-timecheck.py">timecheck.py</a> のテスト
├── test_update.py               # <a href="#user-content-source-gui-update.py">update.py</a> のテスト
├── test_versions.py             # <a href="#user-content-source-gui-versions.py">versions.py</a> のテスト
└── test_window.py               # <a href="#user-content-source-gui-window.py">window.py</a> のテスト</pre>

</details>

<details>
<summary><b>cli</b>（recslot コマンド）</summary>

<pre>tests/cli/
├── __init__.py       # フォルダを Python のパッケージにする
├── test_show.py      # 最後に完了した動画のフォルダを開く recslot show
├── test_app.py       # <a href="#user-content-source-cli-app.py">app.py</a> のテスト
├── test_helptext.py  # <a href="#user-content-source-cli-helptext.py">helptext.py</a> のテスト
└── test_picker.py    # <a href="#user-content-source-cli-picker.py">picker.py</a> のテスト</pre>

</details>

<details>
<summary><b>reservation</b>（予約の待機、録画の開始と停止、ファイルの移動）</summary>

<pre>tests/reservation/
├── __init__.py             # フォルダを Python のパッケージにする
├── test_runner_direct.py   # NVIDIA App を使わず、recslot 自身が録画する予約
├── test_runner_several.py  # ほかの予約と並行して動く予約
├── test_capture.py         # <a href="#user-content-source-reservation-capture.py">capture.py</a> のテスト
├── test_detect.py          # <a href="#user-content-source-reservation-detect.py">detect.py</a> のテスト
├── test_hotkey.py          # <a href="#user-content-source-reservation-hotkey.py">hotkey.py</a> のテスト
├── test_mover.py           # <a href="#user-content-source-reservation-mover.py">mover.py</a> のテスト
├── test_power.py           # <a href="#user-content-source-reservation-power.py">power.py</a> のテスト
├── test_runner.py          # <a href="#user-content-source-reservation-runner.py">runner.py</a> のテスト
├── test_schedule.py        # <a href="#user-content-source-reservation-schedule.py">schedule.py</a> のテスト
├── test_sender.py          # <a href="#user-content-source-reservation-sender.py">sender.py</a> のテスト
├── test_several.py         # <a href="#user-content-source-reservation-several.py">several.py</a> のテスト
├── test_space.py           # <a href="#user-content-source-reservation-space.py">space.py</a> のテスト
└── test_watch.py           # <a href="#user-content-source-reservation-watch.py">watch.py</a> のテスト</pre>

</details>

<details>
<summary><b>recording</b>（映像と音の録画）</summary>

<pre>tests/recording/
├── __init__.py              # フォルダを Python のパッケージにする
├── test_linux.py            # Linux での録画（Wayland、X11、音）
├── test_recorder_choice.py  # 録画方式と、録画する画面の選択
├── test_blackpart.py        # <a href="#user-content-source-recording-blackpart.py">blackpart.py</a> のテスト
├── test_ffrecord.py         # <a href="#user-content-source-recording-ffrecord.py">ffrecord.py</a> のテスト
├── test_ffseveral.py        # <a href="#user-content-source-recording-ffseveral.py">ffseveral.py</a> のテスト
├── test_macmute.py          # <a href="#user-content-source-recording-macmute.py">macmute.py</a> のテスト
├── test_programsound.py     # <a href="#user-content-source-recording-programsound.py">programsound.py</a> のテスト
├── test_sckhelper.py        # <a href="#user-content-source-recording-sckhelper.py">sckhelper.py</a> のテスト
├── test_sckrecord.py        # <a href="#user-content-source-recording-sckrecord.py">sckrecord.py</a> のテスト
├── test_sckseveral.py       # <a href="#user-content-source-recording-sckseveral.py">sckseveral.py</a> のテスト
├── test_sckshared.py        # <a href="#user-content-source-recording-sckshared.py">sckshared.py</a> のテスト
├── test_severalwindows.py   # <a href="#user-content-source-recording-severalwindows.py">severalwindows.py</a> のテスト
└── test_windowchoice.py     # <a href="#user-content-source-recording-windowchoice.py">windowchoice.py</a> のテスト</pre>

</details>

<details>
<summary><b>cropping</b>（動画のクロップとリサイズ）</summary>

<pre>tests/cropping/
├── __init__.py                   # フォルダを Python のパッケージにする
├── test_crop_after_recording.py  # 録画後の自動処理と、画面で選んだ動画の処理
├── test_crop_control.py          # 処理の進み具合の表示と、取り消し
├── test_crop.py                  # <a href="#user-content-source-cropping-crop.py">crop.py</a> のテスト
├── test_cropdetect.py            # <a href="#user-content-source-cropping-cropdetect.py">cropdetect.py</a> のテスト
└── test_cropselect.py            # <a href="#user-content-source-cropping-cropselect.py">cropselect.py</a> のテスト</pre>

</details>

<details>
<summary><b>discord</b>（通知と、状況を答えるボット）</summary>

<pre>tests/discord/
├── __init__.py          # フォルダを Python のパッケージにする
├── test_credentials.py  # <a href="#user-content-source-discord-credentials.py">credentials.py</a> のテスト
├── test_discord_bot.py  # <a href="#user-content-source-discord-discord_bot.py">discord_bot.py</a> のテスト
├── test_keychain.py     # <a href="#user-content-source-discord-keychain.py">keychain.py</a> のテスト
├── test_notify.py       # <a href="#user-content-source-discord-notify.py">notify.py</a> のテスト
└── test_report.py       # <a href="#user-content-source-discord-report.py">report.py</a> のテスト</pre>

</details>

<details>
<summary><b>console</b>（ターミナルへの表示と質問）</summary>

<pre>tests/console/
├── __init__.py       # フォルダを Python のパッケージにする
├── test_launcher.py  # <a href="#user-content-source-console-launcher.py">launcher.py</a> のテスト
└── test_links.py     # <a href="#user-content-source-console-links.py">links.py</a> のテスト</pre>

</details>

<details>
<summary><b>tests 直下</b>（共通の準備など）</summary>

<pre>tests/
├── __init__.py          # フォルダを Python のパッケージにする
├── conftest.py          # 全テスト共通の準備。偽の時計などを用意し、Discord への送信を防ぐ
├── test_connections.py  # recslot の通信先が、プライバシーポリシーに書いた所だけか
├── test_config.py       # <a href="#user-content-source-config.py">config.py</a> のテスト
├── test_home.py         # <a href="#user-content-source-home.py">home.py</a> のテスト
├── test_i18n.py         # <a href="#user-content-source-i18n.py">i18n.py</a> のテスト
├── test_processes.py    # <a href="#user-content-source-processes.py">processes.py</a> のテスト
├── test_settings.py     # <a href="#user-content-source-settings.py">settings.py</a> のテスト
├── test_state.py        # <a href="#user-content-source-state.py">state.py</a> のテスト
└── test_tls.py          # <a href="#user-content-source-tls.py">tls.py</a> のテスト</pre>

</details>

<details>
<summary><b>project</b>（開発用のスクリプトと配布物）</summary>

<pre>tests/project/
├── __init__.py                    # フォルダを Python のパッケージにする
├── test_check_secrets.py          # 秘密情報のコミットを止める検査
├── test_check_test_docstrings.py  # テストの説明の書き忘れを止める検査
├── test_packaging.py              # インストーラーのライセンス表示と、名前で起動するモジュール
└── test_update_architecture.py    # このページを更新するスクリプト</pre>

</details>

<!-- end: tests -->

同じ名前のテストがないソースは 2 種類です。

- ほかのテストで確かめるもの（例：`gui/queue_view.py` は `tests/gui/test_app.py`）
- OS の機能を直接呼び出すなどの理由で、自動テストがないもの（例：`recording/loopback.py`）

## このページの更新

- 図とファイルツリーは、`scripts/update_architecture.py` がコミット時に更新します。
- 追加したファイルの役割は、`scripts/architecture.toml` に書きます。
- これらの変更は、コードと同じ pull request に含めます。
