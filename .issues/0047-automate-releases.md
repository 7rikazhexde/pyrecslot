---
id: 47
title: Automate releases
type: ci
area: distribution
status: done
created: 2026-12-30
---

Derive the version and the release notes from the commits.

## Changes

- Add a manually started workflow with semantic-release and gitmoji
- Generate CHANGELOG.md with one section per gitmoji
- Push the release commit and the tag with a short-lived token of a GitHub App, because `main` requires a check that the release commit does not receive
- Add a script for the PyPI upload, which issue 0034 replaces with Trusted Publishing
