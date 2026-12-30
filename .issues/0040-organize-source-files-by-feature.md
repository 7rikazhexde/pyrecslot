---
id: 40
title: Organize the source files by feature
type: refactor
area: development
status: done
created: 2026-12-27
---

`src/recslot` contained 55 Python files in one folder.

## Changes

- Move the files into `cli`, `reservation`, `recording`, `cropping`, `discord` and `console`; modules used by all parts stay in `src/recslot`
- Mirror the folders in `tests`
- Add Google-style docstrings to every module, class and function

## Limitations

- On macOS, a reservation that was started before the update cannot start its recorder. Update while no reservation is waiting.
