---
id: 6
title: Ignore recslot outputs in the recording check
type: bug
area: recording
status: done
created: 2026-12-14
---

The check for a running recording treated a growing crop or resize output as a recording, and a new reservation required a confirmation.

## Changes

- Exclude outputs by name (`_crop`, `_resize`, `_crop_resize` with an optional number) and by folder (`cropped`, `resized`) in the recording check and the mover
