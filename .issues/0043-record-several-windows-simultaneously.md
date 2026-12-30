---
id: 43
title: Record several windows simultaneously
type: feature
area: recording
status: open
created: 2026-12-28
---

Record up to four windows at the same time, each into its own file, in one reservation or in several with separate times.

## Changes

- macOS: record all windows in one ScreenCaptureKit helper process
- Windows and Linux: record each window with ffmpeg
- List all reservations in the GUI, and accept `--window` more than once in the CLI
- Capture the audio of the program of each window on Linux through PipeWire

## Decision

- A window that ends does not affect the others, and each reservation processes only its own files.
- The same window, or a display together with another source, cannot be reserved at overlapping times.

## Open

- [ ] Verify a recording of one hour or more
- [ ] Verify Linux on a physical computer and with an NVIDIA GPU
