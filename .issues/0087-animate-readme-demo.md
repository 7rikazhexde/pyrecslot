---
id: 87
title: Show the README demo as an animated image
type: docs
area: documentation
status: done
created: 2027-01-02
---

The GitHub app shows the address of the demo video instead of a player. Browsers show the player.
The heading "Demo (Windows)" does not name the recorder, and the demo shows a recording with ffmpeg.

## Changes

- Replace the player in `README.md` and `README.ja.md` with an animated image, which links to the video in the documentation
- Show the recording with NVIDIA App, from one second before the recording to the end of the processing, also in the still image for PyPI
- Name the recorder in the heading of the demo
- List the links to the documentation by operating system and recorder below the demo

## Limitations

- The animated image has no playback controls.
- The notifications of NVIDIA App are in Japanese in both languages.
