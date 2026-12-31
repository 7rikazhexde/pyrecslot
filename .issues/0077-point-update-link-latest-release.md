---
id: 77
title: Point the update link to the latest release
type: bug
area: gui
status: done
created: 2026-12-31
---

The link **Update available** opened the page of an older release when a newer one was published while the window was open.

## Cause

- The GUI checks for a newer version once at startup, and the link kept the page of the version found then

## Changes

- Link to `releases/latest`, which GitHub redirects to the latest release when the link is opened
- Remove the version number from the tooltip, because it can differ from the release that opens

## Behavior

- The check at startup still decides whether the link appears
