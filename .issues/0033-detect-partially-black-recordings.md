---
id: 33
title: Detect partially black recordings
type: feature
area: recording
status: done
created: 2026-12-23
---

A protected video in a browser window is black only in its own area, so the recording was reported as successful without the video.

## Changes

- Detect a black rectangle of at least 10 % of the picture and 20 % of each side; bars along an edge are ignored
- Check before the start, and every 30 s while recording with ffmpeg
- Warn once per recording in the GUI, the log and Discord

## Decision

- The recording continues, because a black background or a dark scene cannot be distinguished from a protected video.
- On macOS the check runs only before the start.
