---
id: 74
title: Use the --config option in pyrecslot-gui
type: bug
area: gui
status: done
created: 2026-12-30
---

`pyrecslot-gui` ignored `--config` and used the usual settings file.

## Changes

- Read `--config` from the command line, as `--lang` already is
