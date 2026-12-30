---
id: 16
title: Show the processing queue in the GUI
type: feature
area: gui
status: done
created: 2026-12-18
---

The log was the only place that showed the progress of recordings and processing.

## Changes

- List the active recording, the running job with its progress, the waiting videos and the finished videos
- Collapse the log by default, show warnings and errors outside it, and add a filter for recording and processing
- Show the size and a file button on finished rows, and keep them until the list is cleared
- Distinguish saving, stopped early and failed to stop
- Stop the countdown when a recording is stopped manually
- Set a minimum window width of 960 px
- Cover the previous behavior of the window with tests before the change

## Limitations

- The progress has no percentage while the crop area is being detected or when the length is unknown.
