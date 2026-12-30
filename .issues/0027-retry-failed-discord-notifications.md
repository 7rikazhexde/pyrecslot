---
id: 27
title: Retry failed Discord notifications
type: bug
area: discord
status: done
created: 2026-12-21
---

A notification was sent once and was lost on a network error.

## Changes

- Retry after 2 and 5 seconds on network errors; responses that Discord rejects are not retried
- Wait up to 30 seconds for queued notifications at the end of a run

## Limitations

- A request that timed out after Discord received it can arrive twice.
