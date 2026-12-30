---
id: 64
title: Provide an application launcher on macOS
type: feature
area: distribution
status: done
created: 2026-12-30
---

Start the GUI from Finder and Spotlight.

## Changes

- Add `recslot app install`, which creates an app in the Applications folder, and `recslot app uninstall`
- Find ffmpeg from Homebrew without the PATH of the terminal
- Activate the existing window when the app is opened again
- Never replace or remove another app with the same name
