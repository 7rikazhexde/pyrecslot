---
id: 60
title: Eliminate timing dependencies in the tests
type: test
area: development
status: done
created: 2026-12-30
---

Several tests failed intermittently on slow runners.

## Changes

- Wait for conditions instead of fixed times, with a timeout of 60 seconds
- Freeze the clock until the recordings have started
