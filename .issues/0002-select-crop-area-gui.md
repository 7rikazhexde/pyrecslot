---
id: 2
title: Select the crop area in the GUI
type: feature
area: processing
status: done
created: 2026-12-13
---

Provide a dialog to select the crop rectangle manually when automatic detection (issue 0001) does not return the required area.

## Changes

- Show a frame of the video with a slider, 5 s steps and one-frame steps
- Select the rectangle by dragging or by entering W, H, X and Y, with a 4x magnifier at the pointer
- Start from the automatic detection with a button
- Save the rectangle as a crop preset
- Store the coordinates in the pixels of the video, independent of the display size
