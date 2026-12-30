---
id: 30
title: Support macOS
type: feature
area: recording
status: open
created: 2026-12-21
---

Record a display or a window on Apple silicon with macOS 15 or later. The GUI, the terminal, crop and resize, and CI are described in issues 0065 to 0068.

## Changes

- Record with ScreenCaptureKit through pyobjc, in a helper process that ends with the recording
- Prevent sleep with `caffeinate`
- Add an option to mute the output while recording
- Report a recording that macOS ends early

## Decision

- ScreenCaptureKit is the only recorder on macOS. `avfoundation` captures only whole displays and requires a virtual device for the audio.
- The mouse pointer is not recorded. The default is 60 fps.
- recslot is installed with uv or pip, because an app requires a paid developer account for signing and notarization.

## Limitations

- Do not resize a window while it is recorded.
- The file is probably lost if recslot is killed, because macOS writes the index of the MP4 at the end.
- macOS finishes the file when another program with the same executable stops recording. recslot reports this as an early end.

## Open

- [ ] Verify a recording of one hour or more
- [ ] Verify a window that is moved to another Space while recording
- [ ] Verify the errors for a missing permission and a full disk in the GUI
