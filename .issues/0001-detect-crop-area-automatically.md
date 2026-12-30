---
id: 1
title: Detect the crop area automatically
type: feature
area: processing
status: done
created: 2026-12-13
---

Find the crop rectangle of a recording from the pixels that change, as opposed to the static desktop around the video window. The analysis runs in ffmpeg; recslot reads only the resulting mask.

## Changes

- Try three methods in order: `frames` (frames at 25 %, 50 % and 75 %, area that differs in all three pairs), `interval` (differences of nearby frames across the recording) and `motion` (ffmpeg `cropdetect=mode=mvedges`)
- Reject a result when almost nothing changed, when it covers nearly the whole frame or when it is too small
- Add `recslot detect-crop` with a preview image, `--save-masks` and `--save-preset`
- Accept `auto` in `recslot run --crop` and `recslot crop`, and offer auto detection in the GUI

## Limitations

- Detection expects one video window on an otherwise still screen. Use a preset or the manual selection (issue 0002) in other cases.
