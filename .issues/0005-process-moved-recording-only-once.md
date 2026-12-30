---
id: 5
title: Process a moved recording only once
type: bug
area: processing
status: done
created: 2026-12-14
---

With an output folder inside the recording folder, the moved recording was found again as a new one. It was moved onto itself, queued twice for crop and resize, and the second job overwrote the output of the first.

## Changes

- Exclude the output folder from the search when it is inside the recording folder
- Register the destination of every move as handled
- Queue a source for crop and resize only once
