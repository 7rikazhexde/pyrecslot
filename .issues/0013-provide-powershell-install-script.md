---
id: 13
title: Provide a PowerShell install script
type: feature
area: distribution
status: done
created: 2026-12-16
---

Install uv, recslot and the Start menu shortcut with one command.

## Changes

- Add `scripts/install.ps1` with options for a desktop shortcut, a fixed version, the CLI only and uninstallation
- Attach the script to each release

## Decision

Withdrawn after 0.3.0. The script installed uv and changed `PATH` on computers of users who only run recslot. The GUI is installed with the Windows installer (issue 0014) and the CLI from PyPI.
