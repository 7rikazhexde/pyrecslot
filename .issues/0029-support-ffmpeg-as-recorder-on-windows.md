---
id: 29
title: Support ffmpeg as a recorder on Windows
type: feature
area: recording
status: open
created: 2026-12-21
---

recslot supported only NVIDIA App. Add ffmpeg as a second recorder for a display or a single window.

## Changes

- Select the recorder in the GUI, with `--recorder` or in `[recorder]` of `config.toml`; NVIDIA App stays the default
- Capture a display or a window with `gfxcapture` (ffmpeg 8.1 or later) and encode it with NVENC
- Capture the audio of the program of the window, or of the whole system for a display, with WASAPI process loopback
- Write the video as MPEG-TS and join it with the audio to an MP4 at the end, so that an interrupted recording stays readable
- Read the recording folder from NVIDIA App and offer the folder field only for other recorders
- Show the recorder in `recslot status` and `/status`, without the window title

## Behavior

| Case | Result |
| --- | --- |
| Window missing or minimized at the start | Not recorded, with a notification |
| Picture black for 3 s before the start | Not recorded, with a notification |
| Window minimized while recording | Warning; the last picture is held and the audio is recorded |
| Window closed while recording | The recorded part is saved, with a notification |
| No audio available | Recorded without audio, with a notification |

## Limitations

- Video capture requires Windows 10 version 1903. Microsoft documents process loopback from build 20348, so audio is not guaranteed on Windows 10.
- Audio is captured per program. Windows and tabs of one browser cannot be separated.

## Open

- [ ] Verify a recording of one hour or more
- [ ] Support encoders without an NVIDIA GPU
