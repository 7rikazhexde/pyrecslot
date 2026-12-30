---
id: 3
title: Add the detected area to Discord notifications
type: feature
area: discord
status: done
created: 2026-12-13
---

The completion notification of an `auto` crop did not contain the rectangle that was used.

## Changes

- Carry the rectangle and the detection method in the crop result
- Add both to the completion notification, for recordings and for videos processed from the GUI

## Decision

- Add no new notification kinds. A failed detection already sends `warn`, and `recslot detect-crop` and the crop area dialog show their result on the screen.
