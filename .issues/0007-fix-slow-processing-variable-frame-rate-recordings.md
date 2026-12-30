---
id: 7
title: Fix slow processing of variable frame rate recordings
type: bug
area: processing
status: done
created: 2026-12-14
---

Processing a recording of 64 minutes did not finish within two hours.

## Cause

The recording reported its time base (`90000/1`) as `r_frame_rate`. ffmpeg wrote a constant frame rate from this value and repeated frames up to 90000 per second. Short recordings reported `120/1` and were not affected.

## Changes

- Keep the frame timestamps with `-fps_mode passthrough` in the GPU and the legacy command; this requires ffmpeg 5.1 or later

## Result

The same recording is processed in about 4 min 40 s with an unchanged number of frames and length.
