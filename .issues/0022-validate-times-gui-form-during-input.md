---
id: 22
title: Validate times in the GUI form during input
type: bug
area: reservation
status: done
created: 2026-12-19
---

Invalid text such as `24:01` was shown as a valid time until the reservation was started, and an end time on the next day was not indicated.

## Changes

- Validate the start time, the end time and the duration during input with the rules of `schedule.py`
- Mark a field as "(next day)", "(past)" or "(invalid)"; a past or invalid field blocks the reservation
- Show the next day and a warning for recordings shorter than 10 seconds below the start button
- Cancel the reservation when the end time passes before the start key is sent
- Report an error for values with too many digits instead of raising an `OverflowError`
- Give the start and stop selectors a fixed width
- Update the message for a past start time every second

## Decision

- An end time equal to or before the start time is on the next day.
- Full-width digits were rejected in 0.5.1 and are accepted since 0.9.0 (issue 0030).
