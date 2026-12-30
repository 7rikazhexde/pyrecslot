---
id: 14
title: Provide a Windows installer
type: feature
area: distribution
status: done
created: 2026-12-16
---

Attach a Setup.exe to each release for users of the GUI.

## Changes

- Bundle the embeddable Python of python.org, the locked packages, recslot and the Flet client with `packaging/windows/build.py`
- Create a per-user installer with Inno Setup, with shortcuts and an uninstaller that keeps the settings unless requested otherwise
- Build, install, update and uninstall the package in CI, and attach it to the release with its SHA-256

## Decision

- `flet build` is not used, because keystrokes would be sent by an unsigned executable. The bundle uses the signed `pythonw.exe`.
- ffmpeg stays a separate requirement.
- The installer is not signed. SmartScreen shows a warning for the download.
