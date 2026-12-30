---
id: 41
title: Generate the architecture documentation
type: docs
area: documentation
status: done
created: 2026-12-27
---

Keep the purpose of each file and the relations between the folders in the repository, consistent with the code.

## Changes

- Generate `ARCHITECTURE.md` and `ARCHITECTURE.ja.md` from the imports and `scripts/architecture.toml`
- Update them in the commit hook, and fail the lint job when they are outdated
- Link the diagram, the file trees, the sources and the tests
