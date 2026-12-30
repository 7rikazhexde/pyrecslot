---
id: 54
title: Resolve static analysis findings
type: refactor
area: development
status: done
created: 2026-12-30
---

Correct the findings of markdownlint and pyright.

## Changes

- Use the same markdownlint version in the commit hook and the editor
- Correct 45 type errors reported by pyright, including a status icon that was not updated
- Replace a deprecated return annotation, and name a module after its content
