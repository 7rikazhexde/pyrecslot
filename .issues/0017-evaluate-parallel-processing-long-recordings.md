---
id: 17
title: Evaluate parallel processing of long recordings
type: performance
area: processing
status: done
created: 2026-12-18
---

Evaluate whether splitting a video and processing the parts in parallel reduces the processing time.

## Measurements

RTX 4070 SUPER, ffmpeg 7.0.2, synthetic 1920x1080 video at 120 fps, 240 s, AV1 40 Mbps.

| Method | Time | NVDEC |
| --- | --- | --- |
| One GPU job | 30.5 - 31.6 s | 93 - 100 % |
| 2 parallel parts | 30.8 s | 100 % |
| 4 parallel parts | 31.2 s | 100 % |
| 80 % GPU, 20 % CPU decoding | 35.9 s | 70 % |

## Decision

- Keep one GPU job per video. A single job already uses the decoder fully.
- A lower frame rate or bit rate in the recorder settings reduces the time: 37 % for 60 fps and 47 % for 15 Mbps in the measurement.

## Limitations

- GPUs with several NVDEC units were not measured.
