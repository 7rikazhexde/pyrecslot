---
id: 31
title: Handle concurrent access to the state file
type: bug
area: reservation
status: done
created: 2026-12-21
---

On Windows, a run could fail while `recslot status`, `recslot stop` or the GUI had `state.json` open.

## Changes

- Retry replacing, deleting and reading the state file every 10 ms for up to 2 seconds
- Write the number of windows together with the recording state
