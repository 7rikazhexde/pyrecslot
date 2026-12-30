---
id: 70
title: Move the project to the repository pyrecslot
type: docs
area: distribution
status: in-progress
created: 2026-12-30
---

Continue the project in the repository `pyrecslot`.

## Changes

- Point the links of the repository and the documentation to `pyrecslot`
- Update the commit links in CHANGELOG.md
- Name the PyPI package `pyrecslot`
- Name the project `pyrecslot` in the README, on the banner and on the start page of the documentation
- Rename the application, the commands, the import package, the settings folder, the environment variables and the stored secrets to `pyrecslot`

## Decision

- Settings and stored secrets of `recslot` are not migrated. The Windows installer has a new `AppId` and does not replace `recslot`.
- The screenshots and videos are replaced separately and show the previous name until then.

## Open

- [ ] Replace the screenshots and videos
- [ ] Move the releases, the documentation site and the PyPI publisher
