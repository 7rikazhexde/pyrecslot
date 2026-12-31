---
id: 76
title: Handle --version, --help and unknown options in pyrecslot-gui
type: bug
area: gui
status: done
created: 2026-12-31
---

`pyrecslot-gui` opened its window for `--version`, `--help` and any unknown option.

## Cause

- `pyrecslot-gui` read only `--config` and `--lang` and ignored all other arguments

## Changes

- Show the version for `--version` and the options for `--help`, and exit without a window
- Show a warning for an unknown argument or an invalid value, and exit with code 2 without a window
- On Windows, show these texts in a message box when the program has no terminal output

## Behavior

- `--config` and `--lang` work as before
