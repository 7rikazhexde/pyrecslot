---
id: 25
title: Provide the recording status on Discord
type: feature
area: discord
status: done
created: 2026-12-20
---

Allow the state of a recording to be checked from another device.

## Changes

- Add a Discord bot that runs in the GUI and answers `/status` with the reservation, the file size, the times, the video processing and the free disk space
- Answer only the configured user, with a reply visible only to that user
- Store the bot token like the webhook URL, and never display or log it
- Reconnect after a lost connection, with 5 to 300 seconds between logins
- Name the setting "Status check (/status command)"

## Decision

- The bot is read-only and disabled until a token is set. A failure of the bot does not affect a recording.
- The reply contains no file and folder names.
