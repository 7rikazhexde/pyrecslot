---
title: Contribution rules
---

These rules apply to every change to pyrecslot. The commit hooks and CI check the format.
To set up the environment, see [Development](/pyrecslot/reference/development/).

## Workflow

1. Create an issue in the folder `.issues`, or find the one that covers the change.
2. Create a branch from `main`.
3. Make the change, with its tests and documentation.
4. Commit the change with a reference to the issue.
5. Open a pull request. The maintainer merges it after the checks have passed.

## Branches

A branch name has the form `<type>-<short-description>`, in English, with hyphens and without slashes.

Example: `feature-window-picker`

| Type | Change |
| --- | --- |
| `feature` | New features |
| `bugfix` | Corrections |
| `docs` | Documentation |
| `refactor` | Changes to the code without a change in behavior |
| `ci` | CI and releases |

## Commit messages

A commit message has a subject and a reference to the issues. The issue describes the change.

```text
✨ Add a window picker

Refs: .issues/0065
```

- The subject is an emoji and an imperative sentence of at most 72 characters, without a period and an issue number.
- Several issues are separated by commas: `Refs: .issues/0009, .issues/0010`.
- As the developer, understand the change yourself before you commit it.

### gitmoji

Each emoji has one meaning, based on [gitmoji](https://gitmoji.dev), and one section in the release notes.
The highest change decides the next version. "-" alone makes no new version.
If a commit contains several kinds of changes, use the emoji of the main one.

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

## Issues

An issue is a Markdown file in [`.issues`](https://github.com/7rikazhexde/pyrecslot/tree/main/.issues), named `NNNN-short-title.md`.

- **Title**: an imperative sentence, such as "Detect the crop area automatically"
- **Type**: `feature`, `bug`, `performance`, `security`, `refactor`, `test`, `docs` or `ci`
- **Area**: the part of pyrecslot that the issue concerns, such as `recording` or `gui`
- **Status**: `open`, `in-progress`, `done` or `deferred`
- **Text**: technical facts in English: a summary, then the changes, the decisions with their reasons, the limitations and the open tasks

[The README of the issues](https://github.com/7rikazhexde/pyrecslot/blob/main/.issues/README.md) lists the fields and the sections.
Report a problem as a user on [GitHub](/pyrecslot/reference/bug-report/) instead.

## Pull requests

- The title has the same format as the subject of a commit message.
- The description states the purpose, the changes and how they were verified. It also states what was not verified.
- CI has to pass. Do not skip or disable a test or a check to achieve this.

## Security and personal data

Commits and pull requests are public and remain visible after a correction.

- Do not include tokens, webhook URLs, private keys, email addresses, or the names of users and computers.
- Write `%USERPROFILE%` or `$HOME` instead of a home folder.
- Use invented values in tests and examples.
- Do not log or display the value of a secret. A message can state whether it is set.
- Look at the whole of every picture and video before it is added.
- Pin GitHub Actions to a commit hash, and grant each job only the permissions it needs.

If a secret has been published, revoke it first. Removing it from the repository does not make it secret again.
[Checks for secrets and personal data](/pyrecslot/reference/development/#checks-for-secrets-and-personal-data) describes the checks.

## Documentation

- Change the English and the Japanese page together.
- Describe what pyrecslot supports and its limitations, with the reason for each limitation.
- Do not describe development progress or test results. These belong in the issue.
- Use pictures and videos with the same content on Windows, macOS and Linux.
