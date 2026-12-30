---
id: 72
title: Exit the process after the GUI closes
type: bug
area: gui
status: done
created: 2026-12-30
---

On Windows the process of `pyrecslot-gui` sometimes stayed after its window was closed.

## Cause

- When the connection to the Flet client is reset (WinError 10054), asyncio can fail to release it, and Flet waits for it without end

## Changes

- End the process 5 seconds after the window closes, if it has not ended by itself

## Behavior

- A running recording is stopped, and queued videos are finished or cancelled, before the window closes and the 5 seconds start
