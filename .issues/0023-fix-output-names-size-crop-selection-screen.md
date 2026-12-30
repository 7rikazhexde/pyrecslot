---
id: 23
title: Fix output names and the size of the crop selection screen
type: bug
area: processing
status: done
created: 2026-12-19
---

Processed videos were listed under the name of their source, two waiting jobs of one video received the same output name, and the crop selection screen was cut off in small windows.

## Changes

- Show the name of the output file, shortened before its suffix, with the full path as a tooltip
- Reserve the output name of an unfinished job
- Enlarge the window while the crop selection screen is open and restore its size afterwards
- Scale the frame to at most 800 x 520
