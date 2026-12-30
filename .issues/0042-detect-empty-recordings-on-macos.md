---
id: 42
title: Detect empty recordings on macOS
type: bug
area: recording
status: done
created: 2026-12-27
---

A recording of a Safari window ended with `RPRecordingErrorDomain -5822` and an empty file. macOS reported the error only at the stop.

## Changes

- Warn in the GUI, the log and Discord when the file is still empty 5 seconds after the start
- Report at the end that nothing was recorded

## Decision

- The recording continues, because data can still arrive.
- Protected videos are the probable cause. recslot does not bypass the protection.
