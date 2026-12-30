---
id: 12
title: Translate validation errors
type: feature
area: language
status: done
created: 2026-12-16
---

Errors for invalid values stayed in English after issue 0004.

## Changes

- Move the errors for the configuration, times, durations, hotkeys, crop values, inputs, the state file and the webhook URL to `[error.*]` in both catalogs

## Decision

- Log lines, internal errors and messages of ffmpeg, Discord and the operating system stay unchanged.
