---
id: 53
title: Improve the reliability of hotkey recordings
type: bug
area: recording
status: done
created: 2026-12-30
---

Correct the detection of recordings, the timing and the error handling with NVIDIA App.

## Changes

- Detect a running recording only from files that NVIDIA App names and has open, configurable in `[detect]`
- Check the integrity level of the foreground window, and report a hotkey that Windows refuses
- List the recording folder before the final wait, because a large folder delayed the start key by up to 0.5 s
