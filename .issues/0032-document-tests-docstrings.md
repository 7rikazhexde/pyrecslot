---
id: 32
title: Document the tests with docstrings
type: test
area: development
status: done
created: 2026-12-21
---

The purpose of most tests was only visible from their names.

## Changes

- Add a docstring to each test file
- Add a docstring with Checks, Expected and optional Notes to each test
- Enforce the format with `scripts/check_test_docstrings.py` in the commit hook and in CI
