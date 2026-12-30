---
id: 52
title: Hide the home folder in the output
type: security
area: gui
status: done
created: 2026-12-30
---

Paths in the GUI and in messages contained the user name, which was visible in screenshots and logs.

## Changes

- Show `%USERPROFILE%` or `$HOME` instead of the home folder in the GUI, the log and error messages
- Accept both forms as input
