---
id: 8
title: Remove the console prompt from the GUI confirmation
type: bug
area: gui
status: done
created: 2026-12-14
---

The GUI confirmation for a possibly running recording contained the console prompt "Continue? [y/N]".

## Changes

- Omit the prompt in the dialog (`session.confirm_body`); the console output is unchanged
