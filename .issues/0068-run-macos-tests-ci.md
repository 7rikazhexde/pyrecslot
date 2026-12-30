---
id: 68
title: Run the macOS tests in CI
type: ci
area: development
status: done
created: 2026-12-30
---

Run the tests on macOS for every pull request.

## Changes

- Run the job on Python 3.14 only, with the runner defined in `matrix.json`

## Decision

- The job runs on Intel, because runners with Apple silicon were often unavailable. This does not add support for Intel.
