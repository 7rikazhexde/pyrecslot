# 🎬 pyrecslot

<a href="https://7rikazhexde.github.io/pyrecslot/ja/">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/7rikazhexde/pyrecslot/main/docs/assets/img/banner-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/7rikazhexde/pyrecslot/main/docs/assets/img/banner-light.png">
  <img alt="pyrecslot" src="https://raw.githubusercontent.com/7rikazhexde/pyrecslot/main/docs/assets/img/banner-light.png">
</picture>
</a>

<p align="center">
<a href="https://github.com/7rikazhexde/pyrecslot/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT"/></a>
<a href="https://pypi.org/project/pyrecslot/"><img src="https://img.shields.io/badge/python-3.12%2B-blue?logo=python&logoColor=white" alt="Python 3.12+"/></a>
<img src="https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-0078D6" alt="Platform: Windows, macOS and Linux"/>
<a href="https://flet.dev"><img src="https://img.shields.io/badge/GUI-Flet-5c6bc0" alt="GUI: Flet"/></a>
<img src="https://img.shields.io/badge/i18n-ja%20%7C%20en-informational" alt="i18n: ja | en"/>
<a href="https://7rikazhexde.github.io/pyrecslot/ja/"><img src="https://img.shields.io/badge/docs-Starlight-8B5CF6?logo=astro&logoColor=white" alt="Docs: Starlight"/></a>
<br/>
<a href="https://github.com/astral-sh/uv"><img src="https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json" alt="uv"/></a>
<a href="https://github.com/astral-sh/ruff"><img src="https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json" alt="Ruff"/></a>
<a href="https://docs.pytest.org"><img src="https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white" alt="Tests: pytest"/></a>
<a href="https://github.com/DavidAnson/markdownlint-cli2"><img src="https://img.shields.io/badge/docs-markdownlint-000000?logo=markdown&logoColor=white" alt="markdownlint"/></a>
<a href="https://github.com/j178/prek"><img src="https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/j178/prek/main/docs/assets/badge-v0.json" alt="prek"/></a>
</p>

[English README](https://github.com/7rikazhexde/pyrecslot/blob/main/README.md)

画面の録画を予約し、録画した動画を ffmpeg でクロップ、リサイズする、Windows、macOS、Linux 用の Python ツールです。

- **機能**：予約録画、クロップ、リサイズ、Discord 通知（GUI / CLI）、状態確認（Discord の `/status` コマンド、GUI）
- **処理の流れ**：NVIDIA App か ffmpeg（Windows）、ScreenCaptureKit（macOS）、ffmpeg（Linux）で録画 → ffmpeg でクロップ、リサイズ
- **動作環境（Windows）**：Windows 10 / 11、NVIDIA GPU、ffmpeg、NVIDIA App（8.1 以降の ffmpeg で録画するなら不要。[録画ソフトの選び方](https://7rikazhexde.github.io/pyrecslot/ja/getting-started/recorders/)）
- **動作環境（macOS）**：Apple シリコン、macOS 15 以降、ffmpeg（クロップとリサイズ）（[概要](https://7rikazhexde.github.io/pyrecslot/ja/getting-started/overview/#macos-の場合)）
- **動作環境（Linux）**：Ubuntu 24.04 以降、ffmpeg、Wayland では GStreamer も（[概要](https://7rikazhexde.github.io/pyrecslot/ja/getting-started/overview/#linux-の場合)）

## 🎥 デモ：Windows（NVIDIA App）

<a href="https://7rikazhexde.github.io/pyrecslot/ja/gui/overview/#nvidia-app-の場合">
<img alt="デモ：予約の残り時間が減って録画が始まり、止まったあとにクロップとリサイズをする" src="docs/assets/img/demo-motion-ja.webp" width="940">
</a>

### 参照（Docs）

- Windows（[NVIDIA App](https://7rikazhexde.github.io/pyrecslot/ja/gui/overview/#nvidia-app-の場合)）
- Windows（[ffmpeg](https://7rikazhexde.github.io/pyrecslot/ja/gui/overview/#ffmpeg-の場合)）
- macOS（[ScreenCaptureKit](https://7rikazhexde.github.io/pyrecslot/ja/gui/overview/#macos-の場合)）
- Linux（[ffmpeg](https://7rikazhexde.github.io/pyrecslot/ja/gui/overview/#linux-の場合)）

## 📦 インストール

### GUI

Windows では、[最新のリリース](https://github.com/7rikazhexde/pyrecslot/releases/latest)の `pyrecslot-Setup-X.Y.Z.exe` を実行します（推奨）。

macOS、Linux の場合や、インストーラーを使用しない場合は、[uv](https://docs.astral.sh/uv/) でインストールします。
次のコマンドは、GUI と CLI の両方をインストールします。

```sh
uv tool install "pyrecslot[gui]"
```

### CLI

uv で、CLI の [PyPI のパッケージ](https://pypi.org/project/pyrecslot/)をインストールします（推奨）。

```sh
uv tool install pyrecslot
```

pip を使用する場合は、次のコマンドで同じパッケージをインストールします。

```sh
pip install pyrecslot
```

更新する場合は、[こちら](https://7rikazhexde.github.io/pyrecslot/ja/getting-started/installation/#更新)を参照してください。

### ffmpeg

クロップとリサイズ、ffmpeg での録画には、`PATH` の通った `ffmpeg` と `ffprobe` が必要です（[設定方法](https://7rikazhexde.github.io/pyrecslot/ja/getting-started/installation/#ffmpeg)）。

### アンインストール

Windows のインストーラーを使用した場合は、Windows の設定の「インストールされているアプリ」から削除します。
設定ファイルとログも削除するかは、途中の画面で選びます。

macOS で「アプリケーション」に登録した場合は、pyrecslot を閉じ、先に `pyrecslot app uninstall` で登録を解除します。

uv でインストールした場合は、次のコマンドで削除します。GUI と CLI の両方が削除されます。

```sh
uv tool uninstall pyrecslot
```

pip でインストールした場合は、次のコマンドで削除します。

```sh
pip uninstall pyrecslot
```

uv と pip では、[設定ファイルなど](https://7rikazhexde.github.io/pyrecslot/ja/settings/config-file/#pyrecslot-が作るファイル)は残ります。

## 🚀 クイックスタート

> [!CAUTION]
> Windows の NVIDIA App は、録画の開始と停止に同じホットキーを使います。
> すでに録画中だと、開始のホットキーでその録画が止まります。
> 録画中でないことを確かめてから始めてください。

### GUI で録画する

1. GUI を開きます。
   - **Windows の場合**：スタートメニューから開きます（uv でインストールした場合は `pyrecslot-gui`）。
   - **macOS の場合**：ターミナルで `pyrecslot-gui` を実行します。最初に、[画面の録画を許可](https://7rikazhexde.github.io/pyrecslot/ja/getting-started/installation/#画面の録画の許可)してください。
   - **Linux の場合**：先に[必要なもの](https://7rikazhexde.github.io/pyrecslot/ja/getting-started/installation/#linux-の場合)をインストールし、ターミナルで `pyrecslot-gui` を実行します。
2. 開始時刻と、終了時刻または録画時間を設定します。
3. 「予約を開始」を押します。指定した時刻に録画が始まり、終わります。

録画せずに試すには、手順 3 の前に、`--dry-run` と書かれた項目にチェックを入れます。
詳細は [GUI の使い方](https://7rikazhexde.github.io/pyrecslot/ja/gui/overview/)を参照してください。

### CLI で録画する

まず、録画せずに動作を試します。
いまから 10 秒間の予約を実行し、開始と停止の時刻をログに出します。

```sh
pyrecslot run --now --duration 10s --dry-run
```

21:00 から 22:30 まで録画します。
録画が終わるまで、ターミナルは開いたままにしてください。

```sh
pyrecslot run --start 21:00 --end 22:30
```

予約や録画を途中で止めるには、別のターミナルで次のコマンドを実行します。

```sh
pyrecslot stop
```

題名に「VLC」を含むウインドウを 30 分録画します（Windows では ffmpeg を使います）。複数が一致したときや、`--window` だけを
指定したときは、一覧から選びます。

```sh
pyrecslot run --now --duration 30m --window "VLC"
```

録画した `video.mp4` を幅 640 に縮めて、`resized/video_resize.mp4` に書き出します。
元の動画は残ります。

```sh
pyrecslot resize video.mp4 -w 640
```

詳細は[予約録画](https://7rikazhexde.github.io/pyrecslot/ja/cli/run/)と[動画の crop処理と resize処理](https://7rikazhexde.github.io/pyrecslot/ja/cli/crop-and-resize/)を参照してください。

## 📖 ドキュメント

**<https://7rikazhexde.github.io/pyrecslot/ja/>**（[English](https://7rikazhexde.github.io/pyrecslot/)）

- [概要](https://7rikazhexde.github.io/pyrecslot/ja/getting-started/overview/) / [インストール](https://7rikazhexde.github.io/pyrecslot/ja/getting-started/installation/)
- [GUI](https://7rikazhexde.github.io/pyrecslot/ja/gui/overview/) / [CLI](https://7rikazhexde.github.io/pyrecslot/ja/cli/run/)
- [注意事項](https://7rikazhexde.github.io/pyrecslot/ja/reference/notes/)：最初の録画の前に読んでください
- [不具合の報告](https://7rikazhexde.github.io/pyrecslot/ja/reference/bug-report/) / [開発](https://7rikazhexde.github.io/pyrecslot/ja/reference/development/)
- [アーキテクチャ](https://github.com/7rikazhexde/pyrecslot/blob/main/ARCHITECTURE.ja.md)：ソースコードのフォルダの関係と、各ファイルの役割
- [プライバシーポリシー](https://7rikazhexde.github.io/pyrecslot/ja/reference/privacy-policy/)：pyrecslotの接続先（外部）とPC内で閉じた処理（内部）について

## 💬 免責事項

pyrecslot は非公式のツールです。
NVIDIA とは関係がなく、NVIDIA による承認やサポートも受けていません。
NVIDIA と NVIDIA App は NVIDIA Corporation の商標です。
そのほかの製品名と商標は、それぞれの所有者に帰属します。

## 📄 ライセンス

pyrecslot は、[MIT ライセンス](https://github.com/7rikazhexde/pyrecslot/blob/main/LICENSE)に基づいて公開されています。
