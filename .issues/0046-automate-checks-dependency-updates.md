---
id: 46
title: Automate checks and dependency updates
type: ci
area: development
status: done
created: 2026-12-30
---

Verify every pull request and keep the dependencies up to date.

## Changes

- Run the linters and the tests for each supported Python version, with one required check (`ci-ok`)
- Read the test matrix from `.github/json2vars-setter/matrix.json`
- Reject vulnerable dependencies, and group the updates of Dependabot
- Pin every action to a commit hash
- Replace pre-commit with prek
- Override vulnerable transitive dependencies of the documentation site
