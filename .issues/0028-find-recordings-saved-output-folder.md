---
id: 28
title: Find recordings saved in the output folder
type: bug
area: processing
status: done
created: 2026-12-21
---

When the output folder was the folder of the recorder, the new recording was not found and not processed.

## Changes

- Include the output folder in the search. The snapshot taken at the start prevents a second move (issue 0005).
- Leave a recording that is already in the output folder in place and process it there
