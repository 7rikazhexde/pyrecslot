---
id: 35
title: Adjust the crop frame after drawing
type: feature
area: processing
status: in-progress
created: 2026-12-23
---

Every drag in the crop area dialog created a new frame. Allow an existing frame to be adjusted.

## Behavior

| Action | Result |
| --- | --- |
| Drag an edge or a corner | Moves the edge or both edges |
| Drag inside the frame | Moves the frame |
| Drag outside the frame | Creates a new frame |
| Arrow keys | Move the selected edge or the frame by 1 px |
| Hold Ctrl (Windows) or Command (macOS) | Only adjusts the frame |

## Decision

- An edge is selected within 8 px on the screen, and less in a small frame.
- A drag shorter than 3 px is a click, which selects the target of the arrow keys.

## Open

- [ ] Verify the Command key on macOS
