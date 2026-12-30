---
id: 10
title: Skip the legacy fallback for a stopped ffmpeg process
type: bug
area: processing
status: done
created: 2026-12-14
---

Ending the GPU ffmpeg process externally was treated as a GPU failure and started the legacy method on the same file.

## Changes

- Treat exit code 1 or 0xFFFFFFFF without error output as a stopped job, without a fallback and a warning
- Keep the fallback for crash codes and error messages
- Remove the incomplete output file
