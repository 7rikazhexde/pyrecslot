---
id: 36
title: Warn about insufficient disk space
type: feature
area: reservation
status: open
created: 2026-12-25
---

A reservation started regardless of the free disk space.

## Changes

- Compare the free space with an estimate of 28 Mbit/s when a reservation is made
- Recalculate the estimate from the file size every 30 seconds while recording
- Warn once in the log, the GUI and Discord
- Include the temporary copy that ffmpeg requires on Windows, and a reserve of 1 GB

## Decision

- The estimate does not cancel or stop a recording. Crop and resize are not included.

## Open

- [ ] Verify the warning while NVIDIA App records
- [ ] Compare the estimate with a recording of one hour or more on Windows
