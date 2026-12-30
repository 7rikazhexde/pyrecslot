---
id: 37
title: Support Linux (Ubuntu)
type: feature
area: recording
status: in-progress
created: 2026-12-25
---

Support recording, cropping and resizing on Ubuntu 24.04 and later, on Wayland and X11.

## Changes

- Wayland: capture through the desktop portal, PipeWire and GStreamer, and write the file with ffmpeg
- X11: capture a display or a window with `x11grab`
- Encode with NVENC, or with libx264 at 30 fps without an NVIDIA GPU
- Request the source on Wayland when the reservation is made, and store the restore token with file mode 0600
- Support cropping and resizing on WSL2

## Limitations

- On X11, a recording ends when its window is minimized or made smaller.
- On Wayland, no warning is shown for a minimized window, and locking the screen ends the recording.
- The webhook URL and the bot token are read from environment variables.

## Open

- [ ] Show the application icon in the dock
- [ ] Verify a reservation on a physical computer, including the audio synchronization
- [ ] Verify recording with NVENC
- [ ] Verify a system with two displays
