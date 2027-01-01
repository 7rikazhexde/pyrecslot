# アーキテクチャ

[English](ARCHITECTURE.md)

`src/pyrecslot` のフォルダと、その関係です。矢印は、使う側から使われる側に向いています。

図のフォルダをクリックすると、その小見出しに移動します。

<!-- begin: picture -->

<p align="center" id="user-content-folders">
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/rest-1-ja-dark.svg"><img align="absbottom" width="29.069%" alt="pyrecslot のフォルダの関係図。gui と cli が上にあり、下の 5 つのフォルダを使う。その中心に reservation がある。" src="docs/assets/img/folders/rest-1-ja-light.svg"></picture><a href="#user-content-source-gui"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/gui-ja-dark.svg"><img align="absbottom" width="18.604%" alt="gui（pyrecslot の画面）" src="docs/assets/img/folders/gui-ja-light.svg"></picture></a><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/rest-2-ja-dark.svg"><img align="absbottom" width="4.651%" alt="" src="docs/assets/img/folders/rest-2-ja-light.svg"></picture><a href="#user-content-source-cli"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/cli-ja-dark.svg"><img align="absbottom" width="18.604%" alt="cli（pyrecslot コマンド）" src="docs/assets/img/folders/cli-ja-light.svg"></picture></a><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/rest-3-ja-dark.svg"><img align="absbottom" width="29.069%" alt="" src="docs/assets/img/folders/rest-3-ja-light.svg"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/rest-4-ja-dark.svg"><img align="top" width="100%" alt="" src="docs/assets/img/folders/rest-4-ja-light.svg"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/rest-5-ja-dark.svg"><img align="top" width="2.79%" alt="" src="docs/assets/img/folders/rest-5-ja-light.svg"></picture><a href="#user-content-source-console"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/console-ja-dark.svg"><img align="top" width="22.093%" alt="console（ターミナルへの表示と質問）" src="docs/assets/img/folders/console-ja-light.svg"></picture></a><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/rest-6-ja-dark.svg"><img align="top" width="12.906%" alt="" src="docs/assets/img/folders/rest-6-ja-light.svg"></picture><a href="#user-content-source-reservation"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/reservation-ja-dark.svg"><img align="top" width="24.418%" alt="reservation（予約の待機、録画の開始と停止、ファイルの移動）" src="docs/assets/img/folders/reservation-ja-light.svg"></picture></a><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/rest-7-ja-dark.svg"><img align="top" width="12.906%" alt="" src="docs/assets/img/folders/rest-7-ja-light.svg"></picture><a href="#user-content-source-discord"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/discord-ja-dark.svg"><img align="top" width="22.093%" alt="discord（通知と、状況を答えるボット）" src="docs/assets/img/folders/discord-ja-light.svg"></picture></a><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/rest-8-ja-dark.svg"><img align="top" width="2.79%" alt="" src="docs/assets/img/folders/rest-8-ja-light.svg"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/rest-9-ja-dark.svg"><img align="top" width="100%" alt="" src="docs/assets/img/folders/rest-9-ja-light.svg"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/rest-10-ja-dark.svg"><img align="top" width="2.79%" alt="" src="docs/assets/img/folders/rest-10-ja-light.svg"></picture><a href="#user-content-source-recording"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/recording-ja-dark.svg"><img align="top" width="25.581%" alt="recording（映像と音の録画）" src="docs/assets/img/folders/recording-ja-light.svg"></picture></a><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/rest-11-ja-dark.svg"><img align="top" width="43.255%" alt="" src="docs/assets/img/folders/rest-11-ja-light.svg"></picture><a href="#user-content-source-cropping"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/cropping-ja-dark.svg"><img align="top" width="25.581%" alt="cropping（動画のクロップとリサイズ）" src="docs/assets/img/folders/cropping-ja-light.svg"></picture></a><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/rest-12-ja-dark.svg"><img align="top" width="2.79%" alt="" src="docs/assets/img/folders/rest-12-ja-light.svg"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/rest-13-ja-dark.svg"><img align="top" width="100%" alt="" src="docs/assets/img/folders/rest-13-ja-light.svg"></picture>
</p>

<!-- end: picture -->

ほとんどのフォルダが使う `locales` と、`src/pyrecslot` 直下のファイルは、図にありません。

## ソースファイル構造

ファイル名をクリックすると、そのファイルが開きます。

<!-- begin: source -->

<details id="user-content-source-gui" open>
<summary><b>gui</b><a href="#user-content-folders" title="図に戻る"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/back-dark.svg"><img align="absmiddle" height="20" alt="図に戻る" src="docs/assets/img/folders/back-light.svg"></picture></a>（pyrecslot の画&#8288;面）</summary>

<pre>src/pyrecslot/gui/
├── <a id="user-content-source-gui-__init__.py" href="src/pyrecslot/gui/__init__.py">__init__.py</a>         # 画面を起動する入り口
├── <a id="user-content-source-gui-app.py" href="src/pyrecslot/gui/app.py">app.py</a>              # 予約の入力欄、ボタン、ログなど、画面全体を組み立てる
├── <a id="user-content-source-gui-session.py" href="src/pyrecslot/gui/session.py">session.py</a>          # 入力内容の確認と、予約の実行。画面の描画は含まない
├── <a id="user-content-source-gui-reservations.py" href="src/pyrecslot/gui/reservations.py">reservations.py</a>     # 1 件、または複数の予約を並行して動かし、時間の重なりを確認する
├── <a id="user-content-source-gui-recorder_view.py" href="src/pyrecslot/gui/recorder_view.py">recorder_view.py</a>    # 録画方式と、録画するウィンドウやディスプレイを選ぶ欄
├── <a id="user-content-source-gui-clock_view.py" href="src/pyrecslot/gui/clock_view.py">clock_view.py</a>       # 予約の時刻と残り時間の欄。複数の予約は一覧で示す
├── <a id="user-content-source-gui-timecheck.py" href="src/pyrecslot/gui/timecheck.py">timecheck.py</a>        # 入力した時刻や録画時間が正しいかを、入力中に示す
├── <a id="user-content-source-gui-queue_view.py" href="src/pyrecslot/gui/queue_view.py">queue_view.py</a>       # 録画中、処理中、完了した動画の一覧
├── <a id="user-content-source-gui-cropselect_view.py" href="src/pyrecslot/gui/cropselect_view.py">cropselect_view.py</a>  # 動画の 1 コマの上で、残す範囲を囲む画面
├── <a id="user-content-source-gui-window.py" href="src/pyrecslot/gui/window.py">window.py</a>           # ダイアログが収まるように画面を広げ、後で戻す
├── <a id="user-content-source-gui-update.py" href="src/pyrecslot/gui/update.py">update.py</a>           # 新しいバージョンが GitHub にあるかを調べる
├── <a id="user-content-source-gui-versions.py" href="src/pyrecslot/gui/versions.py">versions.py</a>         # 不具合の報告に貼る、バージョンの一覧を作る
├── <a id="user-content-source-gui-taskbar.py" href="src/pyrecslot/gui/taskbar.py">taskbar.py</a>          # タスクバーに pyrecslot の名前とアイコンを出す（Windows のみ）
├── <a id="user-content-source-gui-macapp.py" href="src/pyrecslot/gui/macapp.py">macapp.py</a>           # Dock とメニューバーに pyrecslot の名前とアイコンを出す（macOS のみ）
├── <a id="user-content-source-gui-macinstall.py" href="src/pyrecslot/gui/macinstall.py">macinstall.py</a>       # 「アプリケーション」フォルダに、画面を開くアプリを登録する（macOS のみ）
├── <a id="user-content-source-gui-macpicker.py" href="src/pyrecslot/gui/macpicker.py">macpicker.py</a>        # フォルダや動画を選ぶダイアログ（macOS のみ）
├── <a id="user-content-source-gui-linuxpicker.py" href="src/pyrecslot/gui/linuxpicker.py">linuxpicker.py</a>      # フォルダや動画を選ぶダイアログ（Linux のみ）
└── assets/
    ├── <a id="user-content-source-gui-assets-pyrecslot.ico" href="src/pyrecslot/gui/assets/pyrecslot.ico">pyrecslot.ico</a>   # アイコン（Windows のみ）
    ├── <a id="user-content-source-gui-assets-pyrecslot.icns" href="src/pyrecslot/gui/assets/pyrecslot.icns">pyrecslot.icns</a>  # アイコン（macOS のみ）
    └── <a id="user-content-source-gui-assets-pyrecslot.png" href="src/pyrecslot/gui/assets/pyrecslot.png">pyrecslot.png</a>   # PNG 形式のアイコン。pyrecslot の動作には使わない</pre>

</details>

<details id="user-content-source-cli" open>
<summary><b>cli</b><a href="#user-content-folders" title="図に戻る"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/back-dark.svg"><img align="absmiddle" height="20" alt="図に戻る" src="docs/assets/img/folders/back-light.svg"></picture></a>（pyrecslot コ&#8288;マ&#8288;ン&#8288;ド）</summary>

<pre>src/pyrecslot/cli/
├── <a id="user-content-source-cli-__init__.py" href="src/pyrecslot/cli/__init__.py">__init__.py</a>  # pyrecslot コマンドの入り口
├── <a id="user-content-source-cli-app.py" href="src/pyrecslot/cli/app.py">app.py</a>       # run、stop、crop など、すべてのコマンドとオプション
├── <a id="user-content-source-cli-helptext.py" href="src/pyrecslot/cli/helptext.py">helptext.py</a>  # 日本語でも行が崩れないヘルプを表示する
└── <a id="user-content-source-cli-picker.py" href="src/pyrecslot/cli/picker.py">picker.py</a>    # 録画するウィンドウを、ターミナルの一覧から選ぶ</pre>

</details>

<details id="user-content-source-reservation" open>
<summary><b>reservation</b><a href="#user-content-folders" title="図に戻る"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/back-dark.svg"><img align="absmiddle" height="20" alt="図に戻る" src="docs/assets/img/folders/back-light.svg"></picture></a>（予約の待機、録画の開始と停止、ファイルの移&#8288;動）</summary>

<pre>src/pyrecslot/reservation/
├── <a id="user-content-source-reservation-__init__.py" href="src/pyrecslot/reservation/__init__.py">__init__.py</a>    # フォルダを Python のパッケージにする
├── <a id="user-content-source-reservation-runner.py" href="src/pyrecslot/reservation/runner.py">runner.py</a>      # 予約の本体。待機、録画の開始と停止、その後の処理を順に進める
├── <a id="user-content-source-reservation-schedule.py" href="src/pyrecslot/reservation/schedule.py">schedule.py</a>    # 「21:00」や「1h30m」を読み取り、開始と終了の時刻を決める
├── <a id="user-content-source-reservation-detect.py" href="src/pyrecslot/reservation/detect.py">detect.py</a>      # 動画ファイルが増え続けているかを見て、録画中かどうかを判断する
├── <a id="user-content-source-reservation-watch.py" href="src/pyrecslot/reservation/watch.py">watch.py</a>       # 録画が途中で止まっていないかを見張る
├── <a id="user-content-source-reservation-mover.py" href="src/pyrecslot/reservation/mover.py">mover.py</a>       # 録画の終わったファイルを見つけ、保存先へ移す
├── <a id="user-content-source-reservation-space.py" href="src/pyrecslot/reservation/space.py">space.py</a>       # ディスクの空きが録画に足りるかを計算する
├── <a id="user-content-source-reservation-several.py" href="src/pyrecslot/reservation/several.py">several.py</a>     # 同時に動く予約の間で、状態、停止の依頼、必要なディスク容量を共有する
├── <a id="user-content-source-reservation-power.py" href="src/pyrecslot/reservation/power.py">power.py</a>       # 予約の間、PC がスリープしないようにする
├── <a id="user-content-source-reservation-hotkey.py" href="src/pyrecslot/reservation/hotkey.py">hotkey.py</a>      # 「alt+f9」のような文字を、送るキーに直す
├── <a id="user-content-source-reservation-sender.py" href="src/pyrecslot/reservation/sender.py">sender.py</a>      # NVIDIA App の録画を操作するキーを送る（Windows のみ）
├── <a id="user-content-source-reservation-foreground.py" href="src/pyrecslot/reservation/foreground.py">foreground.py</a>  # 最前面のウィンドウがキー入力を拒まないかを、送る前に調べる（Windows のみ）
├── <a id="user-content-source-reservation-capture.py" href="src/pyrecslot/reservation/capture.py">capture.py</a>     # NVIDIA App の録画の保存先を、その設定から読む（Windows のみ）
└── <a id="user-content-source-reservation-holders.py" href="src/pyrecslot/reservation/holders.py">holders.py</a>     # 動画ファイルを開いているプログラムを調べる（Windows のみ）</pre>

</details>

<details id="user-content-source-recording" open>
<summary><b>recording</b><a href="#user-content-folders" title="図に戻る"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/back-dark.svg"><img align="absmiddle" height="20" alt="図に戻る" src="docs/assets/img/folders/back-light.svg"></picture></a>（映像と音の録&#8288;画）</summary>

<pre>src/pyrecslot/recording/
├── <a id="user-content-source-recording-__init__.py" href="src/pyrecslot/recording/__init__.py">__init__.py</a>        # フォルダを Python のパッケージにする
├── <a id="user-content-source-recording-windowchoice.py" href="src/pyrecslot/recording/windowchoice.py">windowchoice.py</a>    # 題名の一部や番号から、録画するウィンドウを決める
├── <a id="user-content-source-recording-captureerror.py" href="src/pyrecslot/recording/captureerror.py">captureerror.py</a>    # 録画できない理由を伝えるエラー
├── <a id="user-content-source-recording-blackpart.py" href="src/pyrecslot/recording/blackpart.py">blackpart.py</a>       # 大きな黒い部分を見つける。保護された動画が黒く録画されていないかの目安
├── <a id="user-content-source-recording-ffrecord.py" href="src/pyrecslot/recording/ffrecord.py">ffrecord.py</a>        # ffmpeg で録画し、音と合わせて MP4 にする。録画の設定項目は macOS の録画も使う
├── <a id="user-content-source-recording-childjob.py" href="src/pyrecslot/recording/childjob.py">childjob.py</a>        # pyrecslot が強制終了したとき、録画中の ffmpeg も終了させる（Windows と Linux のみ）
├── <a id="user-content-source-recording-screens.py" href="src/pyrecslot/recording/screens.py">screens.py</a>         # Windows のウィンドウとディスプレイの一覧を作る。一覧の項目の形は全 OS で共通
├── <a id="user-content-source-recording-loopback.py" href="src/pyrecslot/recording/loopback.py">loopback.py</a>        # PC で鳴っている音を取り込む（Windows のみ）
├── <a id="user-content-source-recording-sckrecord.py" href="src/pyrecslot/recording/sckrecord.py">sckrecord.py</a>       # OS の録画機能（ScreenCaptureKit）での録画を進める（macOS のみ）
├── <a id="user-content-source-recording-severalwindows.py" href="src/pyrecslot/recording/severalwindows.py">severalwindows.py</a>  # 複数のウインドウを同時に録画し、1 つが終わっても残りを続ける。録画方式によらない共通の部分
├── <a id="user-content-source-recording-sckseveral.py" href="src/pyrecslot/recording/sckseveral.py">sckseveral.py</a>      # 複数のウインドウを ScreenCaptureKit で録画する（macOS のみ）
├── <a id="user-content-source-recording-ffseveral.py" href="src/pyrecslot/recording/ffseveral.py">ffseveral.py</a>       # 複数のウインドウを、それぞれ別の ffmpeg で録画する（Windows と Linux のみ）
├── <a id="user-content-source-recording-sckshared.py" href="src/pyrecslot/recording/sckshared.py">sckshared.py</a>       # 同時に動く予約の間で、録画のプロセスと消音を共有する（macOS のみ）
├── <a id="user-content-source-recording-sck.py" href="src/pyrecslot/recording/sck.py">sck.py</a>             # ScreenCaptureKit を直接呼び出す（macOS のみ）
├── <a id="user-content-source-recording-sckhelper.py" href="src/pyrecslot/recording/sckhelper.py">sckhelper.py</a>       # ScreenCaptureKit を別のプロセスで動かし、応答が止まるのを防ぐ（macOS のみ）
├── <a id="user-content-source-recording-macmute.py" href="src/pyrecslot/recording/macmute.py">macmute.py</a>         # 録画の間だけスピーカーを消音し、後で元に戻す（macOS のみ）
├── <a id="user-content-source-recording-waylandrecord.py" href="src/pyrecslot/recording/waylandrecord.py">waylandrecord.py</a>   # Wayland の画面を録画する（Linux のみ）
├── <a id="user-content-source-recording-portal.py" href="src/pyrecslot/recording/portal.py">portal.py</a>          # Wayland での録画の許可と、スリープの防止をデスクトップに頼む（Linux のみ）
├── <a id="user-content-source-recording-x11record.py" href="src/pyrecslot/recording/x11record.py">x11record.py</a>       # X11 の画面を録画する（Linux のみ）
├── <a id="user-content-source-recording-x11.py" href="src/pyrecslot/recording/x11.py">x11.py</a>             # X11 のウィンドウとディスプレイの一覧を作る（Linux のみ）
├── <a id="user-content-source-recording-pulse.py" href="src/pyrecslot/recording/pulse.py">pulse.py</a>           # PC で鳴っている音を取り込む（Linux のみ）
└── <a id="user-content-source-recording-programsound.py" href="src/pyrecslot/recording/programsound.py">programsound.py</a>    # 録画するウインドウのアプリの音を、PipeWire から取り込む（Linux のみ）</pre>

</details>

<details id="user-content-source-cropping" open>
<summary><b>cropping</b><a href="#user-content-folders" title="図に戻る"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/back-dark.svg"><img align="absmiddle" height="20" alt="図に戻る" src="docs/assets/img/folders/back-light.svg"></picture></a>（動画のクロップとリ&#8288;サ&#8288;イ&#8288;ズ）</summary>

<pre>src/pyrecslot/cropping/
├── <a id="user-content-source-cropping-__init__.py" href="src/pyrecslot/cropping/__init__.py">__init__.py</a>    # フォルダを Python のパッケージにする
├── <a id="user-content-source-cropping-crop.py" href="src/pyrecslot/cropping/crop.py">crop.py</a>        # ffmpeg でクロップとリサイズを行い、順番待ちの動画も処理する
├── <a id="user-content-source-cropping-cropdetect.py" href="src/pyrecslot/cropping/cropdetect.py">cropdetect.py</a>  # 動画の中で動いている部分を探し、残す範囲を自動で決める
└── <a id="user-content-source-cropping-cropselect.py" href="src/pyrecslot/cropping/cropselect.py">cropselect.py</a>  # 手で範囲を選ぶときの、コマの取り出しと座標の計算</pre>

</details>

<details id="user-content-source-discord" open>
<summary><b>discord</b><a href="#user-content-folders" title="図に戻る"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/back-dark.svg"><img align="absmiddle" height="20" alt="図に戻る" src="docs/assets/img/folders/back-light.svg"></picture></a>（通知と、状況を答えるボ&#8288;ッ&#8288;ト）</summary>

<pre>src/pyrecslot/discord/
├── <a id="user-content-source-discord-__init__.py" href="src/pyrecslot/discord/__init__.py">__init__.py</a>     # フォルダを Python のパッケージにする
├── <a id="user-content-source-discord-notify.py" href="src/pyrecslot/discord/notify.py">notify.py</a>       # 録画の開始、完了、警告、エラーを Discord に知らせる
├── <a id="user-content-source-discord-discord_bot.py" href="src/pyrecslot/discord/discord_bot.py">discord_bot.py</a>  # Discord の /status に答えるボット
├── <a id="user-content-source-discord-report.py" href="src/pyrecslot/discord/report.py">report.py</a>       # ボットが返す、予約と処理の状況の文章を作る
├── <a id="user-content-source-discord-credentials.py" href="src/pyrecslot/discord/credentials.py">credentials.py</a>  # Discord の秘密情報を、資格情報マネージャーに保存する（Windows のみ）
└── <a id="user-content-source-discord-keychain.py" href="src/pyrecslot/discord/keychain.py">keychain.py</a>     # Discord の秘密情報を、キーチェーンに保存する（macOS のみ）</pre>

</details>

<details id="user-content-source-console" open>
<summary><b>console</b><a href="#user-content-folders" title="図に戻る"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/back-dark.svg"><img align="absmiddle" height="20" alt="図に戻る" src="docs/assets/img/folders/back-light.svg"></picture></a>（ターミナルへの表示と質&#8288;問）</summary>

<pre>src/pyrecslot/console/
├── <a id="user-content-source-console-__init__.py" href="src/pyrecslot/console/__init__.py">__init__.py</a>  # フォルダを Python のパッケージにする
├── <a id="user-content-source-console-log.py" href="src/pyrecslot/console/log.py">log.py</a>       # 実行の記録を、ターミナルとログファイルに書く
├── <a id="user-content-source-console-prompt.py" href="src/pyrecslot/console/prompt.py">prompt.py</a>    # 「はい／いいえ」を尋ね、一定の時間だけ返事を待つ
├── <a id="user-content-source-console-links.py" href="src/pyrecslot/console/links.py">links.py</a>     # 保存先のパスを、クリックできるリンクにする
├── <a id="user-content-source-console-launcher.py" href="src/pyrecslot/console/launcher.py">launcher.py</a>  # リンクのクリックで、動画を選んでフォルダを開く小さなファイルを作る（Windows と macOS のみ）
└── <a id="user-content-source-console-terminal.py" href="src/pyrecslot/console/terminal.py">terminal.py</a>  # ターミナルが文字の位置の指定に対応しているかを調べる</pre>

</details>

<details open>
<summary><b>src/pyrecslot 直下</b>（設定や言語など）</summary>

<pre>src/pyrecslot/
├── <a id="user-content-source-__init__.py" href="src/pyrecslot/__init__.py">__init__.py</a>   # pyrecslot のバージョン番号
├── <a id="user-content-source-__main__.py" href="src/pyrecslot/__main__.py">__main__.py</a>   # python -m pyrecslot で起動したときの入り口
├── <a id="user-content-source-config.py" href="src/pyrecslot/config.py">config.py</a>     # 設定ファイル（config.toml）を読み、値を確かめる
├── <a id="user-content-source-settings.py" href="src/pyrecslot/settings.py">settings.py</a>   # 画面で変えた設定を config.toml に保存する
├── <a id="user-content-source-state.py" href="src/pyrecslot/state.py">state.py</a>      # 実行中の予約の状態を保存し、stop と status に伝える
├── <a id="user-content-source-i18n.py" href="src/pyrecslot/i18n.py">i18n.py</a>       # 日本語と英語の文章を切り替える
├── <a id="user-content-source-home.py" href="src/pyrecslot/home.py">home.py</a>       # 表示するパスから、ユーザー名の入るホームフォルダを隠す
├── <a id="user-content-source-clock.py" href="src/pyrecslot/clock.py">clock.py</a>      # 現在時刻と待機。テストでは偽の時計に替える
├── <a id="user-content-source-processes.py" href="src/pyrecslot/processes.py">processes.py</a>  # pyrecslot を起動したターミナルなど、プログラムの親子関係を調べる
├── <a id="user-content-source-tls.py" href="src/pyrecslot/tls.py">tls.py</a>        # HTTPS 接続の設定。ウイルス対策ソフトとの組み合わせで起きる異常終了を避ける
└── <a id="user-content-source-reveal.py" href="src/pyrecslot/reveal.py">reveal.py</a>     # リンクから起動され、動画を選んだ状態でエクスプローラーを開く（Windows のみ）</pre>

</details>

<details open>
<summary><b>locales</b>（画面や通知に出す文&#8288;章）</summary>

<pre>src/pyrecslot/locales/
├── <a id="user-content-source-locales-__init__.py" href="src/pyrecslot/locales/__init__.py">__init__.py</a>  # フォルダを Python のパッケージにする
├── <a id="user-content-source-locales-ja.toml" href="src/pyrecslot/locales/ja.toml">ja.toml</a>      # 日本語の文章
└── <a id="user-content-source-locales-en.toml" href="src/pyrecslot/locales/en.toml">en.toml</a>      # 英語の文章</pre>

</details>

<!-- end: source -->

## テストファイル構造

多くのテストは、確かめるソースと同じフォルダ名とファイル名です。

例：`cropping/crop.py` と `tests/cropping/test_crop.py`

左側のファイル名をクリックすると、そのテストファイルが開きます。

右側のファイル名をクリックすると、ソースファイル構造の行に移動します。

<!-- begin: tests -->

<details>
<summary><b>gui</b>（pyrecslot の画&#8288;面）</summary>

<pre>tests/gui/
├── <a href="tests/gui/__init__.py">__init__.py</a>                  # フォルダを Python のパッケージにする
├── <a href="tests/gui/test_reservations_ffmpeg.py">test_reservations_ffmpeg.py</a>  # 時間の重なる複数の予約（Windows の ffmpeg）
├── <a href="tests/gui/test_options.py">test_options.py</a>              # pyrecslot-gui のオプションと、間違えたときの警告
├── <a href="tests/gui/test_app.py">test_app.py</a>                  # <a href="#user-content-source-gui-app.py">app.py</a> のテスト
├── <a href="tests/gui/test_cropselect_view.py">test_cropselect_view.py</a>      # <a href="#user-content-source-gui-cropselect_view.py">cropselect_view.py</a> のテスト
├── <a href="tests/gui/test_macapp.py">test_macapp.py</a>               # <a href="#user-content-source-gui-macapp.py">macapp.py</a> のテスト
├── <a href="tests/gui/test_macinstall.py">test_macinstall.py</a>           # <a href="#user-content-source-gui-macinstall.py">macinstall.py</a> のテスト
├── <a href="tests/gui/test_macpicker.py">test_macpicker.py</a>            # <a href="#user-content-source-gui-macpicker.py">macpicker.py</a> のテスト
├── <a href="tests/gui/test_reservations.py">test_reservations.py</a>         # <a href="#user-content-source-gui-reservations.py">reservations.py</a> のテスト
├── <a href="tests/gui/test_session.py">test_session.py</a>              # <a href="#user-content-source-gui-session.py">session.py</a> のテスト
├── <a href="tests/gui/test_taskbar.py">test_taskbar.py</a>              # <a href="#user-content-source-gui-taskbar.py">taskbar.py</a> のテスト
├── <a href="tests/gui/test_timecheck.py">test_timecheck.py</a>            # <a href="#user-content-source-gui-timecheck.py">timecheck.py</a> のテスト
├── <a href="tests/gui/test_update.py">test_update.py</a>               # <a href="#user-content-source-gui-update.py">update.py</a> のテスト
├── <a href="tests/gui/test_versions.py">test_versions.py</a>             # <a href="#user-content-source-gui-versions.py">versions.py</a> のテスト
└── <a href="tests/gui/test_window.py">test_window.py</a>               # <a href="#user-content-source-gui-window.py">window.py</a> のテスト</pre>

</details>

<details>
<summary><b>cli</b>（pyrecslot コ&#8288;マ&#8288;ン&#8288;ド）</summary>

<pre>tests/cli/
├── <a href="tests/cli/__init__.py">__init__.py</a>       # フォルダを Python のパッケージにする
├── <a href="tests/cli/test_show.py">test_show.py</a>      # 最後に完了した動画のフォルダを開く pyrecslot show
├── <a href="tests/cli/test_app.py">test_app.py</a>       # <a href="#user-content-source-cli-app.py">app.py</a> のテスト
├── <a href="tests/cli/test_helptext.py">test_helptext.py</a>  # <a href="#user-content-source-cli-helptext.py">helptext.py</a> のテスト
└── <a href="tests/cli/test_picker.py">test_picker.py</a>    # <a href="#user-content-source-cli-picker.py">picker.py</a> のテスト</pre>

</details>

<details>
<summary><b>reservation</b>（予約の待機、録画の開始と停止、ファイルの移&#8288;動）</summary>

<pre>tests/reservation/
├── <a href="tests/reservation/__init__.py">__init__.py</a>             # フォルダを Python のパッケージにする
├── <a href="tests/reservation/test_runner_direct.py">test_runner_direct.py</a>   # NVIDIA App を使わず、pyrecslot 自身が録画する予約
├── <a href="tests/reservation/test_runner_several.py">test_runner_several.py</a>  # ほかの予約と並行して動く予約
├── <a href="tests/reservation/test_capture.py">test_capture.py</a>         # <a href="#user-content-source-reservation-capture.py">capture.py</a> のテスト
├── <a href="tests/reservation/test_detect.py">test_detect.py</a>          # <a href="#user-content-source-reservation-detect.py">detect.py</a> のテスト
├── <a href="tests/reservation/test_hotkey.py">test_hotkey.py</a>          # <a href="#user-content-source-reservation-hotkey.py">hotkey.py</a> のテスト
├── <a href="tests/reservation/test_mover.py">test_mover.py</a>           # <a href="#user-content-source-reservation-mover.py">mover.py</a> のテスト
├── <a href="tests/reservation/test_power.py">test_power.py</a>           # <a href="#user-content-source-reservation-power.py">power.py</a> のテスト
├── <a href="tests/reservation/test_runner.py">test_runner.py</a>          # <a href="#user-content-source-reservation-runner.py">runner.py</a> のテスト
├── <a href="tests/reservation/test_schedule.py">test_schedule.py</a>        # <a href="#user-content-source-reservation-schedule.py">schedule.py</a> のテスト
├── <a href="tests/reservation/test_sender.py">test_sender.py</a>          # <a href="#user-content-source-reservation-sender.py">sender.py</a> のテスト
├── <a href="tests/reservation/test_several.py">test_several.py</a>         # <a href="#user-content-source-reservation-several.py">several.py</a> のテスト
├── <a href="tests/reservation/test_space.py">test_space.py</a>           # <a href="#user-content-source-reservation-space.py">space.py</a> のテスト
└── <a href="tests/reservation/test_watch.py">test_watch.py</a>           # <a href="#user-content-source-reservation-watch.py">watch.py</a> のテスト</pre>

</details>

<details>
<summary><b>recording</b>（映像と音の録&#8288;画）</summary>

<pre>tests/recording/
├── <a href="tests/recording/__init__.py">__init__.py</a>              # フォルダを Python のパッケージにする
├── <a href="tests/recording/test_linux.py">test_linux.py</a>            # Linux での録画（Wayland、X11、音）
├── <a href="tests/recording/test_recorder_choice.py">test_recorder_choice.py</a>  # 録画方式と、録画する画面の選択
├── <a href="tests/recording/test_blackpart.py">test_blackpart.py</a>        # <a href="#user-content-source-recording-blackpart.py">blackpart.py</a> のテスト
├── <a href="tests/recording/test_ffrecord.py">test_ffrecord.py</a>         # <a href="#user-content-source-recording-ffrecord.py">ffrecord.py</a> のテスト
├── <a href="tests/recording/test_ffseveral.py">test_ffseveral.py</a>        # <a href="#user-content-source-recording-ffseveral.py">ffseveral.py</a> のテスト
├── <a href="tests/recording/test_macmute.py">test_macmute.py</a>          # <a href="#user-content-source-recording-macmute.py">macmute.py</a> のテスト
├── <a href="tests/recording/test_programsound.py">test_programsound.py</a>     # <a href="#user-content-source-recording-programsound.py">programsound.py</a> のテスト
├── <a href="tests/recording/test_sckhelper.py">test_sckhelper.py</a>        # <a href="#user-content-source-recording-sckhelper.py">sckhelper.py</a> のテスト
├── <a href="tests/recording/test_sckrecord.py">test_sckrecord.py</a>        # <a href="#user-content-source-recording-sckrecord.py">sckrecord.py</a> のテスト
├── <a href="tests/recording/test_sckseveral.py">test_sckseveral.py</a>       # <a href="#user-content-source-recording-sckseveral.py">sckseveral.py</a> のテスト
├── <a href="tests/recording/test_sckshared.py">test_sckshared.py</a>        # <a href="#user-content-source-recording-sckshared.py">sckshared.py</a> のテスト
├── <a href="tests/recording/test_severalwindows.py">test_severalwindows.py</a>   # <a href="#user-content-source-recording-severalwindows.py">severalwindows.py</a> のテスト
└── <a href="tests/recording/test_windowchoice.py">test_windowchoice.py</a>     # <a href="#user-content-source-recording-windowchoice.py">windowchoice.py</a> のテスト</pre>

</details>

<details>
<summary><b>cropping</b>（動画のクロップとリ&#8288;サ&#8288;イ&#8288;ズ）</summary>

<pre>tests/cropping/
├── <a href="tests/cropping/__init__.py">__init__.py</a>                   # フォルダを Python のパッケージにする
├── <a href="tests/cropping/test_crop_after_recording.py">test_crop_after_recording.py</a>  # 録画後の自動処理と、画面で選んだ動画の処理
├── <a href="tests/cropping/test_crop_control.py">test_crop_control.py</a>          # 処理の進み具合の表示と、取り消し
├── <a href="tests/cropping/test_crop.py">test_crop.py</a>                  # <a href="#user-content-source-cropping-crop.py">crop.py</a> のテスト
├── <a href="tests/cropping/test_cropdetect.py">test_cropdetect.py</a>            # <a href="#user-content-source-cropping-cropdetect.py">cropdetect.py</a> のテスト
└── <a href="tests/cropping/test_cropselect.py">test_cropselect.py</a>            # <a href="#user-content-source-cropping-cropselect.py">cropselect.py</a> のテスト</pre>

</details>

<details>
<summary><b>discord</b>（通知と、状況を答えるボ&#8288;ッ&#8288;ト）</summary>

<pre>tests/discord/
├── <a href="tests/discord/__init__.py">__init__.py</a>          # フォルダを Python のパッケージにする
├── <a href="tests/discord/test_credentials.py">test_credentials.py</a>  # <a href="#user-content-source-discord-credentials.py">credentials.py</a> のテスト
├── <a href="tests/discord/test_discord_bot.py">test_discord_bot.py</a>  # <a href="#user-content-source-discord-discord_bot.py">discord_bot.py</a> のテスト
├── <a href="tests/discord/test_keychain.py">test_keychain.py</a>     # <a href="#user-content-source-discord-keychain.py">keychain.py</a> のテスト
├── <a href="tests/discord/test_notify.py">test_notify.py</a>       # <a href="#user-content-source-discord-notify.py">notify.py</a> のテスト
└── <a href="tests/discord/test_report.py">test_report.py</a>       # <a href="#user-content-source-discord-report.py">report.py</a> のテスト</pre>

</details>

<details>
<summary><b>console</b>（ターミナルへの表示と質&#8288;問）</summary>

<pre>tests/console/
├── <a href="tests/console/__init__.py">__init__.py</a>       # フォルダを Python のパッケージにする
├── <a href="tests/console/test_launcher.py">test_launcher.py</a>  # <a href="#user-content-source-console-launcher.py">launcher.py</a> のテスト
└── <a href="tests/console/test_links.py">test_links.py</a>     # <a href="#user-content-source-console-links.py">links.py</a> のテスト</pre>

</details>

<details>
<summary><b>tests 直下</b>（共通の準備など）</summary>

<pre>tests/
├── <a href="tests/__init__.py">__init__.py</a>          # フォルダを Python のパッケージにする
├── <a href="tests/conftest.py">conftest.py</a>          # 全テスト共通の準備。偽の時計などを用意し、Discord への送信を防ぐ
├── <a href="tests/test_connections.py">test_connections.py</a>  # pyrecslot の通信先が、プライバシーポリシーに書いた所だけか
├── <a href="tests/test_config.py">test_config.py</a>       # <a href="#user-content-source-config.py">config.py</a> のテスト
├── <a href="tests/test_home.py">test_home.py</a>         # <a href="#user-content-source-home.py">home.py</a> のテスト
├── <a href="tests/test_i18n.py">test_i18n.py</a>         # <a href="#user-content-source-i18n.py">i18n.py</a> のテスト
├── <a href="tests/test_processes.py">test_processes.py</a>    # <a href="#user-content-source-processes.py">processes.py</a> のテスト
├── <a href="tests/test_settings.py">test_settings.py</a>     # <a href="#user-content-source-settings.py">settings.py</a> のテスト
├── <a href="tests/test_state.py">test_state.py</a>        # <a href="#user-content-source-state.py">state.py</a> のテスト
└── <a href="tests/test_tls.py">test_tls.py</a>          # <a href="#user-content-source-tls.py">tls.py</a> のテスト</pre>

</details>

<details>
<summary><b>project</b>（開発用のスクリプトと配&#8288;布&#8288;物）</summary>

<pre>tests/project/
├── <a href="tests/project/__init__.py">__init__.py</a>                    # フォルダを Python のパッケージにする
├── <a href="tests/project/test_check_secrets.py">test_check_secrets.py</a>          # 秘密情報のコミットを止める検査
├── <a href="tests/project/test_check_test_docstrings.py">test_check_test_docstrings.py</a>  # テストの説明の書き忘れを止める検査
├── <a href="tests/project/test_check_writing.py">test_check_writing.py</a>          # コミットメッセージと issue の体裁の検査
├── <a href="tests/project/test_packaging.py">test_packaging.py</a>              # インストーラーのライセンス表示と、名前で起動するモジュール
├── <a href="tests/project/test_pypi_readme.py">test_pypi_readme.py</a>            # README を PyPI のページ用に変えるスクリプト
└── <a href="tests/project/test_update_architecture.py">test_update_architecture.py</a>    # このページを更新するスクリプト</pre>

</details>

<!-- end: tests -->

同じ名前のテストがないソースは 2 種類です。

- ほかのテストで確かめるもの（例：`gui/queue_view.py` は `tests/gui/test_app.py`）
- OS の機能を直接呼び出すなどの理由で、自動テストがないもの（例：`recording/loopback.py`）

## このページの更新

- 図とファイルツリーは、`scripts/update_architecture.py` がコミット時に更新します。
- 追加したファイルの役割は、`scripts/architecture.toml` に書きます。
- これらの変更は、コードと同じ pull request に含めます。
