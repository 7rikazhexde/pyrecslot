---
id: 58
title: Block secrets and personal data in commits
type: security
area: development
status: done
created: 2026-12-30
---

Prevent the publication of tokens and personal data.

## Changes

- Check files and commit messages with `scripts/check_secrets.py`, locally and in CI
- Detect tokens, webhook URLs, private keys, personal email addresses, private links and user names in paths, and never print the value
- Require a reviewed hash for every picture and video
- Check the title, the description and the commits of each pull request
