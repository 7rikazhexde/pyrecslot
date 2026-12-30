---
id: 38
title: Fix recordings that end with a still picture
type: bug
area: recording
status: done
created: 2026-12-25
---

An ffmpeg recording on Windows lost its end when the picture was still at the stop and the window changed while ffmpeg was ending.

## Changes

- Hold the last picture from before the stop until the end, instead of the last picture received
