---
id: 11
title: Cancel crop and resize jobs
type: feature
area: processing
status: done
created: 2026-12-14
---

Running and queued jobs could not be cancelled, and closing the GUI left ffmpeg running.

## Changes

- Add "Cancel processing", which cancels the running and the queued jobs
- Cancel the jobs with "Close now", with Ctrl+C in the CLI and at interpreter exit
- Log cancelled jobs as cancelled, without a notification, and remove the incomplete output
