---
id: 19
title: Show available updates in the GUI
type: feature
area: gui
status: done
created: 2026-12-19
---

The GUI did not indicate that a newer version was released.

## Changes

- Check once at startup on a background thread, and show a link to the release page when a newer version exists
- Follow the redirect of `releases/latest`, which requires no API call and sends no information about the user or the installed version
- Create the TLS context without key logging (`recslot.tls`), because an `SSLKEYLOGFILE` set by security software ended the Python process on the first HTTPS request

## Decision

- Nothing is downloaded or installed automatically.
