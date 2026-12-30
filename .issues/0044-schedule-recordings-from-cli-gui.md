---
id: 44
title: Schedule recordings from the CLI and the GUI
type: feature
area: reservation
status: done
created: 2026-12-30
---

Start and stop a recording at scheduled times.

## Changes

- Send the start and stop hotkey of the recorder at the start time and at the end time or after a duration, with a margin
- Add `recslot run`, `stop` and `status`, and a GUI based on Flet
- Move finished recordings with `--output`, and send Discord notifications through a webhook
- Crop and resize on the GPU with presets
