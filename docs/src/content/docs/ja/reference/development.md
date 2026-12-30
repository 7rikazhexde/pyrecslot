---
title: 開発
---

このプロジェクトの版とパッケージは、[uv](https://docs.astral.sh/uv/) で管理しています。

## 環境の準備

ソースコードをダウンロードします。

```sh
git clone https://github.com/7rikazhexde/pyrecslot.git
```

ダウンロードしたフォルダに移動します。

```sh
cd pyrecslot
```

GUI のパッケージも含めて、開発用の環境を作ります。

```sh
uv sync --extra gui
```

コミットの前とコミットメッセージの確定時に、検査を自動で実行するようにします。

```sh
uv run prek install
```

## コマンド

| | コマンド |
| --- | --- |
| GUI を開く | `uv run --extra gui recslot gui` |
| CLI を実行 | `uv run recslot --help` |
| テスト | `uv run pytest` |
| 変更に関係するテストだけ実行 | `uv run pytest --testmon` |
| コードの検査 | `uv run ruff check` |
| コードの整形 | `uv run ruff format` |
| すべての検査（Windows の場合） | `scripts\check.ps1` |
| すべての検査（macOS、Linux の場合） | `uv run prek run --all-files` と `uv run pytest` |
| インストーラーの作成（Windows の場合） | `uv run python packaging/windows/build.py` |
| このサイトの表示（`docs/` で実行） | `npm ci` のあとに `npm run dev` |

- `--testmon` が追跡するのは Python のコードだけです。コミットの前には、すべてのテストを実行してください。
- インストーラーの作成には [Inno Setup](https://jrsoftware.org/isinfo.php) 6 が必要です。`--app-only` を付けると、その手前で止まります。
- `uv.lock` の Flet を更新したら、`build.py` の `FLET_VERSION` と `FLET_SHA256` も更新してください。

## テスト

テストファイルの先頭には、何をテストするかを書いた docstring を置きます。
各テストには、次の形の docstring を書きます。

```python
def test_stop_request_while_waiting(self, harness: Harness) -> None:
    """Checks: a stop request 20 seconds before the start.
    Expected: cancelled, with no key sent.
    Notes: anything else worth knowing (optional).
    """
```

- **Checks**：テストが用意する場面、入力、状態
- **Expected**：テストが確かめる期待値
- **Notes**：任意。Issue の番号、理由、テストの限界など

docstring は英語で書きます。
コミット時の hook と CI で `scripts/check_test_docstrings.py` が動き、docstring のないファイルとテストを止めます。

## コードの構成図

[ARCHITECTURE.ja.md](https://github.com/7rikazhexde/pyrecslot/blob/main/ARCHITECTURE.ja.md) に、フォルダの関係図と、役割を添えたファイルツリーがあります。
どちらも、コミット時の hook で動く `scripts/update_architecture.py` が、コードから作ります。

図やファイルツリーが変わる場合は、hook がファイルを更新してコミットを止めます。
更新されたファイルを追加してもう一度コミットし、コードと図の変更を同じ pull request に含めてください。
コードと合っていないと、CI が失敗します。

ファイルを追加したら、その役割を `scripts/architecture.toml` に書いてください。役割のないファイルがあると、コミットが止まります。
`src/recslot` に新しいフォルダを作る場合は、スクリプトの先頭に、図での位置と説明も追加してください。

## CI での macOS のテスト

:::note[Mac の割り当て不足による一時的な対応です]
GitHub Actions では、2026 年 11 月から Apple シリコンの Mac が不足しています。
割り当てを待ったままテストが打ち切られ、CI が失敗になることが続いたため、割り当てられやすい Intel の Mac でテストしています。
recslot が Intel の Mac に対応しているという意味ではありません。
:::

- CI の macOS のテストは、Intel の Mac（`macos-26-intel`）で動きます。録画は模擬なので、実際の録画は検査の対象外です。
- Apple シリコンでの動作は、実機で確認します。macOS 向けの処理を変えたら、リリースの前に Apple シリコンの Mac で `uv run pytest` を実行し、短い録画を試してください。

## Linux のテスト

CI では Ubuntu でもテストを実行します。
デスクトップの代わりに模擬の部品を使うため、実際の録画は検査しません。
Linux 向けの処理を変えたら、リリースの前に Ubuntu のデスクトップで、Wayland と X11 のそれぞれで画面とウインドウの短い録画を試してください。

## コミットメッセージと issue

すべての変更は、`.issues` フォルダーの issue を参照します。
変更の内容は issue に記載し、コミットメッセージには件名と参照のみを記載します。

```text
✨ Add a window picker

Refs: .issues/0065
```

`scripts/check_writing.py` が、コミットフックと CI で、体裁、分類、文体を検査します。
規則は [issue の README](https://github.com/7rikazhexde/pyrecslot/blob/main/.issues/README.md) に記載しています。

## 秘密の情報と個人の情報の検査

コミットのたびに `scripts/check_secrets.py` が、ファイル、コミットメッセージ、コミットの作者を調べます。
CI でも、すべてのファイルを調べます。
見つけたときは、ファイル名、行、種類だけを表示し、値そのものは表示しません（CI のログは公開されるためです）。

- **止めるもの**：Discord の bot トークン、Webhook URL、ユーザー ID のような数字、PyPI と GitHub のトークン、秘密鍵、パスの中のユーザー名（Windows、Mac、Linux）、メールアドレス、Claude のセッションやプロジェクトへのリンク。`users.noreply.github.com` のように個人のアドレスを隠すものは通します
- **止めるファイル**：`config.toml`、`config.toml.bak`、`state.json`、`.env`、ログ、作業記録
- **この PC だけの語**：PC の名前とユーザー名を止めます。`.git/info/private-words` に 1 行に 1 語ずつ書くと、その語も止めます。このファイルはコミットされません
- **画像と動画**：中身は検査できないため、全体を目で確かめてから記録したものだけを通します

画像と動画を追加したり撮り直したりしたら、全体を目で確かめてから記録します。

```sh
uv run python scripts/check_secrets.py --reviewed docs/src/assets/screenshots/gui-ja.png
```

記録は `.github/reviewed-media.json` に、ファイルのハッシュとして残ります。
pull request の本文は hook を通らないため、作る前に同じ検査をかけます。

```sh
uv run python scripts/check_secrets.py --message PR_BODY.md
```

ワークフロー `Pull request text` が、タイトル、本文、コミットをもう一度調べます。本文を編集したときも調べます。
この時点ではすでに公開されているため、見つかったものは取り除き、公開されたものとして対処します。

## リリース

1. 試し実行で、次の版とリリースノートを確かめます。

   ```sh
   gh workflow run semantic-release.yml -f dry_run=true
   ```

2. リリースします。版はコミットの gitmoji で決まり、インストーラーと Python のパッケージを添付してから公開されます。

   ```sh
   gh workflow run semantic-release.yml
   ```

3. PyPI への公開を承認します。リリースが公開されると「Publish to PyPI」が自動で始まり、承認を待ちます。
   [Actions の画面](https://github.com/7rikazhexde/pyrecslot/actions/workflows/pypi.yml)で実行を開き、**Review deployments** から `pypi` を承認してください。

4. リリースのコミットを取り込みます。

   ```sh
   git pull --ff-only
   ```

ファイルの作成に失敗した場合、リリースは下書きのままです。
次のコマンドで、作り直して添付し、リリースを公開します。PyPI への公開も、上と同じように始まります。

```sh
gh workflow run installer.yml -f tag=vX.Y.Z
```

PyPI への公開だけが失敗した場合は、もう一度実行します。

```sh
gh workflow run pypi.yml -f tag=vX.Y.Z
```

PyPI のトークンは要りません。PyPI が、このワークフローからの公開を受け付けます
（[Trusted Publishing](https://docs.pypi.org/trusted-publishers/)）。

公開したリリースのファイルは差し替えられません。
問題があれば、新しい版を出します。

### リリースノート

コミットの一覧は、ワークフローが作ります。リリースの公開後に、利用者へ伝えることを一覧の上に書きます。
リリースのページと `CHANGELOG.md` には、同じ文を載せます。

```markdown
# [vX.Y.Z](…) (YYYY-MM-DD)

## ⚠️ Before the update (macOS)

利用者が行うこと。

## 🌟 Highlights

- **変わること:** 利用者にとっての意味。

## 🐛 Bug Fixes
```

更新の後に行うことなら、最初の節の見出しは「After the update」とします。
特定の OS のみに関係するときは、かっこの中に OS の名前を書きます。行うことがなければ、この節は書きません。

一覧の最初の見出しから下は、ワークフローが作ったままにします。⚠️ と 🌟 は、上の 2 つの節にのみ使います。
ほかの絵文字はコミットの種類を表し、意味は [gitmoji](https://gitmoji.dev) の定義どおりです。
1 つの絵文字が 1 つの意味になるように、上の 2 つの節では使いません。

| 絵文字 | 意味 | 次の版 |
| --- | --- | --- |
| ⚠️ | 更新のときに、利用者が行うこと | - |
| 🌟 | 利用者に関係する変更の要点 | - |
| 💥 | 互換性のない変更 | X.0.0 |
| ✨ | 新しい機能 | 0.X.0 |
| 🐛 | 誤った動作の修正 | 0.0.X |
| 🔒 | アプリと依存パッケージのセキュリティ、プライバシー | 0.0.X |
| ⚡ | 処理速度の改善 | 0.0.X |
| 💄 | GUI と Docs の見た目、配置 | - |
| 💬 | アプリの表示名、ヘルプ、メッセージの文言 | - |
| 🌐 | 翻訳、言語の切り替え | 0.0.X |
| ♻️ | 動作を変えないコードの整理 | 0.0.X |
| 🔥 | コードやファイルの削除 | 0.0.X |
| 📝 | Docs、README、issue の文章と図 | - |
| 💡 | docstring とコメント | - |
| 🍱 | 画面の画像、動画、アイコン、バナー | - |
| 📈 | Docs のアクセス解析 | - |
| ✅ | テスト | - |
| 🚨 | 静的解析の警告の修正 | - |
| 🔧 | 設定ファイル | 0.0.X |
| 🔨 | 開発用のスクリプト | - |
| 👷 | CI、リリース、依存関係の更新の自動化 | - |
| ⬆️ | 依存パッケージの更新 | 0.0.X |
| ⬇️ | 依存パッケージを古い版に戻す変更 | 0.0.X |
| 📌 | 依存パッケージの版の固定 | 0.0.X |
| ➕ | 依存パッケージの追加 | - |
| ➖ | 依存パッケージの削除 | - |
| 🚚 | ファイルの移動、名前の変更 | - |

次の版は、いちばん大きい変更で決まります。「-」の変更だけでは、新しい版は出ません。すべての絵文字の決まりは `.releaserc.cjs` に、
一覧の見出しは `.github/release-notes-template.hbs` にあります。
