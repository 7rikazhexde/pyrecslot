---
id: 65
title: Select windows in the terminal
type: feature
area: cli
status: done
created: 2026-12-30
---

Select the window to record in the terminal when no exact title is given.

## Changes

- List the windows with `recslot run --window` in a scrollable picker on Windows and macOS, and update the titles live
- Exclude the terminal that started recslot from the matches
- End with an error when several windows match and the input is not a console
- Wrap the Japanese help text by display width
