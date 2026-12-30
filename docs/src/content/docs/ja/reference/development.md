---
title: 開発
---

このプロジェクトの版とパッケージは、[uv](https://docs.astral.sh/uv/) で管理しています。

ブランチ、コミットメッセージ、issue、プルリクエストの規則は、[開発の規則](/pyrecslot/ja/reference/contributing/)を参照してください。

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

次のコマンドで、コミット時の検査を有効にします。

```sh
uv run prek install
```

## コマンド

| | コマンド |
| --- | --- |
| GUI を開く | `uv run --extra gui pyrecslot gui` |
| CLI を実行 | `uv run pyrecslot --help` |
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

テストファイルの先頭に、テストの対象を説明する docstring を記載します。
各テストには、次の形式の docstring を記載します。

```python
def test_stop_request_while_waiting(self, harness: Harness) -> None:
    """Checks: a stop request 20 seconds before the start.
    Expected: cancelled, with no key sent.
    Notes: additional information (optional).
    """
```

- **Checks**：テストの条件、入力、状態
- **Expected**：期待する結果
- **Notes**：任意。issue の番号、理由、テストの制限など

docstring は英語で記載します。
`scripts/check_test_docstrings.py` が、コミットフックと CI で docstring を検査します。

## コミットメッセージと issue の検査

`scripts/check_writing.py` が、コミットフックと CI で、体裁と分類を検査します。
プルリクエストの題名も、CI で同じように検査します。
エラーには、該当する規則が表示されます。

## コードの構成図

[ARCHITECTURE.ja.md](https://github.com/7rikazhexde/pyrecslot/blob/main/ARCHITECTURE.ja.md) に、フォルダの関係図と、各ファイルの役割を示すファイルツリーを掲載しています。
どちらも、コミットフックの `scripts/update_architecture.py` がコードから生成します。

図やファイルツリーが変わる場合、フックがファイルを更新し、コミットを中止します。
更新されたファイルを追加し、もう一度コミットしてください。コードと図の変更は、同じプルリクエストに含めます。
図がコードと一致しない場合、CI は失敗します。

ファイルを追加する場合は、その役割を `scripts/architecture.toml` に記載してください。役割の記載がない場合、コミットは中止されます。
`src/pyrecslot` にフォルダを追加する場合は、スクリプトの先頭に、図での位置と説明も追加してください。

## CI での macOS のテスト

:::note[Intel の Mac の一時的な使用]
GitHub Actions では、2026 年 11 月から Apple シリコンの Mac が不足しています。
割り当てを待つ間にテストが中止されるため、macOS のテストは Intel の Mac で実行します。
pyrecslot は Intel の Mac に対応していません。
:::

- CI の macOS のテストは、Intel の Mac（`macos-26-intel`）で実行します。録画の処理は模擬のため、実際の録画は検査の対象外です。
- Apple シリコンでの動作は、実機で確認します。macOS 向けの処理を変更した場合は、リリースの前に Apple シリコンの Mac で `uv run pytest` と短い録画を実行してください。

## Linux のテスト

CI では Ubuntu でもテストを実行します。
デスクトップの処理は模擬のため、実際の録画は検査の対象外です。
Linux 向けの処理を変更した場合は、リリースの前に Ubuntu のデスクトップで、画面とウインドウの短い録画を実行してください。Wayland と X11 の両方で確認します。

## 秘密の情報と個人の情報の検査

コミットのたびに `scripts/check_secrets.py` が、ファイル、コミットメッセージ、コミットの作者を調べます。
CI でも、すべてのファイルを調べます。
検出した場合は、ファイル名、行、種類を表示します。CI のログは公開されるため、値は表示しません。

- **検出する内容**：Discord の bot トークン、Webhook URL、ユーザー ID と同じ形式の数字、PyPI と GitHub のトークン、秘密鍵、パスに含まれるユーザー名（Windows、macOS、Linux）、メールアドレス、内部のリンク。`users.noreply.github.com` のように個人のアドレスを隠すものは対象外です
- **コミットできないファイル**：`config.toml`、`config.toml.bak`、`state.json`、`.env`、ログ、作業記録
- **PC ごとの語**：PC の名前、ユーザー名、`.git/info/private-words` に 1 行に 1 語ずつ記載した語。このファイルはコミットされません
- **画像と動画**：内容を検査できないため、確認済みとして記録したファイルのみコミットできます

画像と動画を追加または変更した場合は、全体を目で確かめてから記録します。

```sh
uv run python scripts/check_secrets.py --reviewed docs/src/assets/screenshots/gui-ja.png
```

記録は `.github/reviewed-media.json` に、ファイルのハッシュとして残ります。
プルリクエストの本文はコミットフックの対象外のため、作成する前に検査します。

```sh
uv run python scripts/check_secrets.py --message PR_BODY.md
```

ワークフロー `Pull request text` が、題名、本文、コミットをもう一度検査します。本文を編集した場合も検査します。
この時点で内容は公開されています。検出されたものは削除し、公開された情報として対処してください。

## リリース

1. 試し実行で、次の版とリリースノートを確認します。

   ```sh
   gh workflow run semantic-release.yml -f dry_run=true
   ```

2. リリースします。版はコミットの絵文字で決まり、インストーラーと Python のパッケージを添付してから公開されます。

   ```sh
   gh workflow run semantic-release.yml
   ```

3. PyPI への公開を承認します。リリースが公開されると「Publish to PyPI」が自動で始まり、承認を待ちます。
   [Actions の画面](https://github.com/7rikazhexde/pyrecslot/actions/workflows/pypi.yml)で実行を開き、**Review deployments** から `pypi` を承認してください。

4. リリースのコミットを取り込みます。

   ```sh
   git pull --ff-only
   ```

ファイルの作成に失敗した場合、リリースは下書きのまま残ります。
次のコマンドで、ファイルの作成と添付、リリースの公開を実行します。その後、PyPI への公開が上と同じように始まります。

```sh
gh workflow run installer.yml -f tag=vX.Y.Z
```

PyPI への公開のみが失敗した場合は、次のコマンドで再実行します。

```sh
gh workflow run pypi.yml -f tag=vX.Y.Z
```

PyPI のトークンは不要です。PyPI は、このワークフローからの公開を受け付けます
（[Trusted Publishing](https://docs.pypi.org/trusted-publishers/)）。

公開したリリースのファイルは変更できません。
修正が必要な場合は、新しい版を公開します。

### リリースノート

コミットの一覧は、ワークフローが生成します。リリースの公開後に、利用者向けの説明を一覧の上に追加します。
リリースのページと `CHANGELOG.md` には、同じ文章を掲載します。

```markdown
# [vX.Y.Z](…) (YYYY-MM-DD)

## ⚠️ Before the update (macOS)

利用者が行うこと。

## 🌟 Highlights

- **変わること:** 利用者にとっての意味。

## 🐛 Bug Fixes
```

更新の後に行う操作の場合、最初の節の見出しは「After the update」とします。
特定の OS のみに関係する場合は、かっこの中に OS の名前を記載します。必要な操作がない場合、この節は省略します。

生成された一覧は変更しません。⚠️ と 🌟 は、上の 2 つの節にのみ使います。
ほかの絵文字はコミットの種類を表します。意味は[開発の規則](/pyrecslot/ja/reference/contributing/#gitmoji)を参照してください。

| 絵文字 | 意味 | 次の版 |
| --- | --- | --- |
| ⚠️ | 更新の際に利用者が行う操作 | - |
| 🌟 | 利用者に関係する変更の要点 | - |

絵文字と次の版の対応は `.releaserc.cjs` で、一覧の見出しは `.github/release-notes-template.hbs` で定義しています。
