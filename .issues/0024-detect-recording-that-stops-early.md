---
id: 24
title: Detect a recording that stops early
type: bug
area: reservation
status: done
created: 2026-12-20
---

When the recorder stopped before the planned end, recslot continued to report a recording. The stop hotkey then started a new recording, because it only toggles the recorder.

## Changes

- Check about every 30 seconds, and right before the stop hotkey, whether the recorder still has the file open. Two consecutive checks with a closed and unchanged file mark the end.
- End the reservation without a stop hotkey, process the recorded part, and report it in the GUI, the log and Discord
- Warn when no file appears after the start hotkey
- Report the state in `recslot status`

## Decision

- The recording is not restarted automatically.
- The hotkey is sent as before when the state cannot be determined.
