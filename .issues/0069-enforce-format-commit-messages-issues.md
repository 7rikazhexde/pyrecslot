---
id: 69
title: Enforce the format of commit messages and issues
type: ci
area: development
status: done
created: 2026-12-30
---

Commit messages and issues had no uniform format.

## Changes

- Check commit messages and issues with `scripts/check_writing.py`, in the commit hooks and in CI
- Classify each issue by one type and one area
- Classify each commit by an emoji with one meaning and one section in the release notes
- Refer to the issue in the body of each commit message, and describe the change only in the issue
- Generate the table in `.issues/README.md` from the front matter
