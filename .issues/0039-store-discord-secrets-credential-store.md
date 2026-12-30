---
id: 39
title: Store the Discord secrets in the credential store
type: security
area: discord
status: done
created: 2026-12-26
---

The webhook URL and the bot token were saved in the user environment variables on Windows, which every program inherits.

## Changes

- Store both as generic credentials in Credential Manager on Windows and in the login keychain on macOS
- Offer to move or delete values saved by earlier versions on Windows
- Do not pass saved secrets to child processes, on any system
- Mask the webhook URL in every notification error

## Decision

- An environment variable takes precedence over a saved value.
