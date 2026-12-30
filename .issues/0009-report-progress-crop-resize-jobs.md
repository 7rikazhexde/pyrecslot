---
id: 9
title: Report the progress of crop and resize jobs
type: feature
area: processing
status: done
created: 2026-12-14
---

A job logged only its start and its end, so a slow or blocked job was not visible.

## Changes

- Read the progress of ffmpeg (`-progress pipe:1`) and the length from ffprobe
- Log position, percentage, speed and remaining time every 30 s for background jobs
- Warn once when a job is slower than real time after a minute
