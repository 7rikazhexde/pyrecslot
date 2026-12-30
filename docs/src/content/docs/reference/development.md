---
title: Development
---

The version and the packages of this project are managed with [uv](https://docs.astral.sh/uv/).

The rules for branches, commit messages, issues and pull requests are in the [contribution rules](/pyrecslot/reference/contributing/).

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
| Open the GUI | `uv run --extra gui pyrecslot gui` |
| Run the CLI | `uv run pyrecslot --help` |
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

Each test file starts with a docstring that describes its subject. Each test has a docstring in this form:

```python
def test_stop_request_while_waiting(self, harness: Harness) -> None:
    """Checks: a stop request 20 seconds before the start.
    Expected: cancelled, with no key sent.
    Notes: additional information (optional).
    """
```

- **Checks**: the case, the input or the state that the test sets up
- **Expected**: what the test asserts
- **Notes**: optional; an issue number, a reason, or a limit of the test

`scripts/check_test_docstrings.py` checks the docstrings in a commit hook and in CI.

## Checks of commit messages and issues

`scripts/check_writing.py` checks the format and the classification in the commit hooks and in CI.
CI checks the titles of pull requests in the same way. The error message names the rule.

## Diagrams of the code

[ARCHITECTURE.md](https://github.com/7rikazhexde/pyrecslot/blob/main/ARCHITECTURE.md) shows the folders,
the dependencies between them, and the purpose of each file.
A commit hook runs `scripts/update_architecture.py`, which generates the diagram and the file trees from the code.

If they change, the hook updates the files and stops the commit.
Add the updated files and commit again. The code and the diagrams belong in the same pull request.
CI fails if they do not match the code.

For a new file, add its purpose to `scripts/architecture.toml`. A file without a description stops the commit.
For a new folder in `src/pyrecslot`, also add its position in the diagram and its description at the top of the script.

## Tests on macOS in CI

:::note[Temporary use of Intel runners]
GitHub Actions has had a shortage of macOS runners with Apple silicon since November 2026, and tests were
cancelled while they waited for a runner. The macOS tests therefore run on an Intel runner.
pyrecslot does not support Intel Macs.
:::

- CI runs the macOS tests on an Intel Mac (`macos-26-intel`). They use a simulated recorder and do not
  cover real recordings.
- Apple silicon requires a test on a Mac. After a change to the macOS parts, run `uv run pytest`
  and make a short recording on a Mac with Apple silicon before a release.

## Tests on Linux

CI also runs the tests on Ubuntu. They use a simulated desktop and do not cover real recordings. After a change to
the Linux parts, make a short recording of a screen and of a window on an Ubuntu desktop, with Wayland and with
X11, before a release.

## Checks for secrets and personal data

`scripts/check_secrets.py` reads the files, the message and the author of every commit, and CI reads
every file. A finding names the file, the line and the kind, never the value, as CI logs are public.

- **Stopped**: Discord bot tokens, webhook URLs and numbers that look like user IDs, PyPI and GitHub
  tokens, private keys, user names in paths (Windows, macOS, Linux), email addresses, and internal
  links. Addresses that hide the person, such as those of `users.noreply.github.com`, are allowed
- **Stopped files**: `config.toml`, `config.toml.bak`, `state.json`, `.env`, logs and work records
- **Local words**: the names of the computer and its user, and the words in `.git/info/private-words`, one per line.
  This file is not committed
- **Pictures and videos**: the check cannot read their content and accepts only files that are recorded as reviewed

After adding or replacing a picture or a video, review all of it and record it:

```sh
uv run python scripts/check_secrets.py --reviewed docs/src/assets/screenshots/gui-en.png
```

The record is a hash per file in `.github/reviewed-media.json`. A pull request description does not
go through the hooks, so check it before creating the pull request:

```sh
uv run python scripts/check_secrets.py --message PR_BODY.md
```

The `Pull request text` workflow checks the title, the description and the commits again, also after an
edit. The text is already public at this point. Remove a finding, and treat it as published.

## Release

1. Check the next version and the notes with a dry run.

   ```sh
   gh workflow run semantic-release.yml -f dry_run=true
   ```

2. Release. The emoji of the commits decide the version, and the installer and the Python
   packages are attached before the release is published.

   ```sh
   gh workflow run semantic-release.yml
   ```

3. Approve the upload to PyPI. The "Publish to PyPI" run starts automatically after the release is
   published and waits for the approval. Open it on the [Actions page](https://github.com/7rikazhexde/pyrecslot/actions/workflows/pypi.yml),
   select **Review deployments**, then approve `pypi`.

4. Pull the release commit.

   ```sh
   git pull --ff-only
   ```

If a build fails, the release remains a draft. The following command builds and attaches the files and publishes the release.
The upload to PyPI then starts as above.

```sh
gh workflow run installer.yml -f tag=vX.Y.Z
```

If only the upload to PyPI fails, run it again.

```sh
gh workflow run pypi.yml -f tag=vX.Y.Z
```

No PyPI token is needed: PyPI accepts the upload from this workflow
([Trusted Publishing](https://docs.pypi.org/trusted-publishers/)).

The files of a published release cannot be replaced. Release a new version instead.

### Release notes

The workflow generates the list of commits. After the release, add the information for users above the list.
The release page and `CHANGELOG.md` contain the same text.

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

Do not change the generated list. ⚠️ and 🌟 mark only the two
sections above. The other emoji mark the kind of a commit. Their meanings are in the [contribution rules](/pyrecslot/reference/contributing/#gitmoji).

| Emoji | Meaning | Next version |
| --- | --- | --- |
| ⚠️ | What users must do when they update | - |
| 🌟 | The changes that matter to users | - |

`.releaserc.cjs` defines the next version for each emoji, and `.github/release-notes-template.hbs` defines the headings
of the list.
