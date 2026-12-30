---
id: 67
title: Crop and resize with VideoToolbox on macOS
type: feature
area: processing
status: done
created: 2026-12-30
---

Process videos on the GPU of Apple silicon.

## Changes

- Encode with VideoToolbox, with a CPU fallback
- Preserve the frame timestamps

## Limitations

- Recorded windows have black corners, because windows on macOS have rounded corners. A crop frame inside the window removes them.
