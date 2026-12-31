---
id: 78
title: Show the computer in the answer to /status
type: feature
area: discord
status: done
created: 2026-12-31
---

The answer to `/status` did not show which computer it came from.

## Changes

- Show the operating system in the answer: Windows, macOS or Linux
- Add an optional name for the computer to the settings (`name` in `[discord_bot]`), shown with the operating system

## Behavior

- The name is limited to 50 characters
- A user other than the one in the settings sees neither the system nor the name

## Decision

- The host name is not read, shown or suggested, because it can contain the name of a person

## Limitations

- When two computers use the same bot at the same time, only one of them answers. Each computer requires its own bot.
