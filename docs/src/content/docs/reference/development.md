---
title: Development
---

The version and the packages of this project are managed with [uv](https://docs.astral.sh/uv/).

## Set up

Download the source code.

```sh
git clone https://github.com/7rikazhexde/pyrecslot.git
```

Move to its folder.

```sh
cd pyrecslot
```

Create the development environment, with the packages for the GUI.

```sh
uv sync --extra gui
```

Run the checks automatically before every commit and on every commit message.

```sh
uv run prek install
```

## Commands

| | Command |
| --- | --- |
| Open the GUI | `uv run --extra gui recslot gui` |
| Run the CLI | `uv run recslot --help` |
| Test | `uv run pytest` |
| Test only what changed | `uv run pytest --testmon` |
| Lint | `uv run ruff check` |
| Format | `uv run ruff format` |
| Run all checks (on Windows) | `scripts\check.ps1` |
| Run all checks (on macOS and Linux) | `uv run prek run --all-files` and `uv run pytest` |
| Build the installer (on Windows) | `uv run python packaging/windows/build.py` |
| Show this site (in `docs/`) | `npm ci`, then `npm run dev` |

- `--testmon` follows Python code only. Run all tests before a commit.
- Building the installer needs [Inno Setup](https://jrsoftware.org/isinfo.php) 6. `--app-only` stops before it.
- After updating Flet in `uv.lock`, update `FLET_VERSION` and `FLET_SHA256` in `build.py` too.

## Tests

Each test file opens with a docstring that says what it tests. Each test has a docstring in this form:

```python
def test_stop_request_while_waiting(self, harness: Harness) -> None:
    """Checks: a stop request 20 seconds before the start.
    Expected: cancelled, with no key sent.
    Notes: anything else worth knowing (optional).
    """
```

- **Checks**: the case, the input or the state that the test sets up
- **Expected**: what the test asserts
- **Notes**: optional; an issue number, a reason, or a limit of the test

A commit hook and CI run `scripts/check_test_docstrings.py`, which stops a file or a test without
them.

## Diagrams of the code

[ARCHITECTURE.md](https://github.com/7rikazhexde/pyrecslot/blob/main/ARCHITECTURE.md) shows the folders,
which one uses which, and what each file is for.
A commit hook runs `scripts/update_architecture.py`, which makes the picture and the file trees from the code.

If they change, the hook updates the files and stops the commit.
Add these files and commit again, so that the code and the diagrams are in the same pull request.
CI fails if they do not match the code.

For a new file, write what it is for in `scripts/architecture.toml`. A file without a description stops the commit.
For a new folder in `src/recslot`, also add its place in the picture and its description at the top of the script.

## Tests on macOS in CI

:::note[A temporary measure, as GitHub is short of Macs]
GitHub Actions has been short of Macs with Apple silicon since November 2026. Tests were
cancelled while they waited for one, and CI failed again and again. They run on an Intel Mac
instead, which is easier to get. This does not mean that recslot supports Intel Macs.
:::

- CI runs the macOS tests on an Intel Mac (`macos-26-intel`). They use a fake recorder, so no real
  recording is checked.
- Apple silicon is checked on a real Mac. After a change to the macOS parts, run `uv run pytest`
  and make a short recording on a Mac with Apple silicon before a release.

## Tests on Linux

CI also runs the tests on Ubuntu. They use a fake desktop, so no real recording is checked. After a change to
the Linux parts, make a short recording of a screen and of a window on an Ubuntu desktop, with Wayland and with
X11, before a release.

## Commit messages and issues

Every change refers to an issue in the folder `.issues`. The issue describes the change, and the commit
message contains only a subject and the reference.

```text
✨ Add a window picker

Refs: .issues/0065
```

`scripts/check_writing.py` checks the format, the classification and the wording in the commit hooks and in
CI. The rules are in [the README of the issues](https://github.com/7rikazhexde/pyrecslot/blob/main/.issues/README.md).

## Checks for secrets and personal data

`scripts/check_secrets.py` reads the files, the message and the author of every commit, and CI reads
every file. A finding names the file, the line and the kind, never the value, as CI logs are public.

- **Stopped**: Discord bot tokens, webhook URLs and numbers that look like user IDs, PyPI and GitHub
  tokens, private keys, user names in paths (Windows, Mac, Linux), mail addresses, and links to a
  Claude session or project. Addresses that hide the person, such as those of `users.noreply.github.com`,
  pass
- **Stopped files**: `config.toml`, `config.toml.bak`, `state.json`, `.env`, logs and work notes
- **Words of this PC**: the name of the PC and of its user, and the words in `.git/info/private-words`, one per line, are stopped too. That file
  is never committed
- **Pictures and videos**: a check cannot read them, so only those looked at and recorded pass

After adding or retaking a picture or a video, look at all of it, then record it:

```sh
uv run python scripts/check_secrets.py --reviewed docs/src/assets/screenshots/gui-en.png
```

The record is a hash per file in `.github/reviewed-media.json`. A pull request description does not
go through the hooks, so check it before creating the pull request:

```sh
uv run python scripts/check_secrets.py --message PR_BODY.md
```

The `Pull request text` workflow checks the title, the description and the commits again, also after an
edit. By then they are public, so a finding there means: remove it, and treat it as published.

## Release

1. Check the next version and the notes with a dry run.

   ```sh
   gh workflow run semantic-release.yml -f dry_run=true
   ```

2. Release. The version comes from the gitmoji of the commits, and the installer and the Python
   packages are attached before the release is published.

   ```sh
   gh workflow run semantic-release.yml
   ```

3. Approve the upload to PyPI. The "Publish to PyPI" run starts by itself after the release is
   published and waits: open it on the [Actions page](https://github.com/7rikazhexde/pyrecslot/actions/workflows/pypi.yml),
   select **Review deployments**, then approve `pypi`.

4. Pull the release commit.

   ```sh
   git pull --ff-only
   ```

If a build failed, the release is still a draft. Build and attach the files again, and publish the release.
The upload to PyPI then starts as above.

```sh
gh workflow run installer.yml -f tag=vX.Y.Z
```

If only the upload to PyPI failed, run it again.

```sh
gh workflow run pypi.yml -f tag=vX.Y.Z
```

No PyPI token is needed: PyPI accepts the upload from this workflow
([Trusted Publishing](https://docs.pypi.org/trusted-publishers/)).

The files of a published release cannot be replaced. Release a new version instead.

### Release notes

The list of commits is made by the workflow. After the release, write above it what users need to know,
on the page of the release and in `CHANGELOG.md`, with the same text:

```markdown
# [vX.Y.Z](…) (YYYY-MM-DD)

## ⚠️ Before the update (macOS)

What users must do.

## 🌟 Highlights

- **What changes:** what it means for users.

## 🐛 Bug Fixes
```

Call the first section "After the update" if users must do it later, and name the system in brackets if it
concerns only one. Leave the section out if there is nothing to do.

From the first heading of the list on, leave the text as the workflow made it. ⚠️ and 🌟 mark only the two
sections above. The other emoji mark the kind of a commit, as [gitmoji](https://gitmoji.dev) defines them.
Do not use them in the sections above, so that each emoji has one meaning.

| Emoji | Meaning | Next version |
| --- | --- | --- |
| ⚠️ | What users must do when they update | - |
| 🌟 | The changes that matter to users | - |
| 💥 | Breaking changes | X.0.0 |
| ✨ | New features | 0.X.0 |
| 🐛 | Fixes of incorrect behavior | 0.0.X |
| 🔒 | Security and privacy of the application and its dependencies | 0.0.X |
| ⚡ | Performance | 0.0.X |
| 💄 | Appearance and layout of the GUI and the documentation site | - |
| 💬 | Labels, help and messages of the application | - |
| 🌐 | Translation and language selection | 0.0.X |
| ♻️ | Code changes without a change in behavior | 0.0.X |
| 🔥 | Removed code or files | 0.0.X |
| 📝 | Text and diagrams of the documentation, the README and the issues | - |
| 💡 | Docstrings and comments | - |
| 🍱 | Screenshots, videos, icons and banners | - |
| 📈 | Usage analytics of the documentation site | - |
| ✅ | Tests | - |
| 🚨 | Fixes of linter and type checker warnings | - |
| 🔧 | Configuration files | 0.0.X |
| 🔨 | Development scripts | - |
| 👷 | CI, release and dependency automation | - |
| ⬆️ | Upgraded dependencies | 0.0.X |
| ⬇️ | Downgraded dependencies | 0.0.X |
| 📌 | Pinned dependencies | 0.0.X |
| ➕ | Added dependencies | - |
| ➖ | Removed dependencies | - |
| 🚚 | Moved or renamed files | - |

The highest change decides the version; "-" alone makes no new version. `.releaserc.cjs` has the rules for every emoji, and
`.github/release-notes-template.hbs` the headings of the list.
