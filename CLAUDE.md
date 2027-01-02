# CLAUDE.md

Instructions for AI coding assistants in this repository. The rules apply to every contributor and are explained in the
[contribution rules](docs/src/content/docs/reference/contributing.md).

## Project

pyrecslot schedules screen recordings on Windows, macOS and Linux, then crops and resizes them with ffmpeg. The commands
are `pyrecslot` and `pyrecslot-gui`.

| Path | Content |
| --- | --- |
| `src/pyrecslot` | The application, one folder per feature (see [ARCHITECTURE.md](ARCHITECTURE.md)) |
| `tests` | The tests, in the same folders as the source files |
| `docs` | The documentation site (Starlight), in English and Japanese |
| `.issues` | The issues, one file each |
| `scripts`, `packaging` | Development scripts and the Windows installer |

## Commands

```sh
uv sync --extra gui                 # create the environment
uv run prek install                 # install the commit hooks
uv run pytest                       # run the tests
uv run prek run --all-files         # run all checks
```

Run the documentation site in `docs` with `npm ci` and `npm run dev`.

## Rules

### Language

- Write code, comments, docstrings, commit messages, issues and pull requests in English.
- Provide user-visible text in English and Japanese (`src/pyrecslot/locales`, `docs`, `README.md` and `README.ja.md`).

### Branches

- Name a branch `<type>-<short-description>`, in English, with hyphens and without slashes, such as `feature-window-picker`.
- Use the type `feature`, `bugfix`, `docs`, `refactor` or `ci`. Rename an assigned branch that has another form before the first push.

### Commits and issues

```text
✨ Add a window picker

Refs: .issues/0065
```

- Start the subject with an emoji of the table and an imperative verb. Use at most 72 characters, without a period and an issue number.
- Limit the body to the reference. Describe the change in the issue, and create an issue first when none covers the change.
- The developer understands the change before it is committed. Explain the change and wait for the approval.
- Classify an issue by `type` and `area` as defined in [.issues/README.md](.issues/README.md).
- Use the same format for the title of a pull request.

Each emoji has one meaning, based on [gitmoji](https://gitmoji.dev). It decides the section in the release notes and the next version.

| Emoji | Change | Next version |
| --- | --- | --- |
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

### Security and privacy

- Do not commit, log or display tokens, webhook URLs, private keys, email addresses, or user and computer names.
- Check whether a secret is set. Do not print its value, a list of environment variables, or a configuration file that can hold one.
- Do not pass a secret in a command argument or a URL. Use invented values in tests.
- Write `%USERPROFILE%` or `$HOME` instead of a home folder.
- Do not disable or bypass a check. Correct the cause of the finding.
- Pin GitHub Actions to a commit hash and grant each job only the permissions it needs.
- Consult the current official documentation before a change that affects security.

### Screenshots and videos

- Follow the guide for the operating system in [scripts/shooting](scripts/shooting/README.md) for every screenshot and video of the documentation.
- Select the numbers for the required screenshots and videos in the first table of the guide, and run only their steps.
- Complete the section "確認（必須）" of the guide: smoothness of the videos, search for names, and review of `review.html` by the maintainer.
- Do not commit a screenshot or video, or send it to another computer or service, before the approval of the maintainer.
- Update the guide in the same commit as a change in the tools or the procedure.

### Verification

- Run the tests and all checks before a commit.
- Describe what was not verified in the pull request.
- Do not merge, release or publish without the approval of the maintainer.
