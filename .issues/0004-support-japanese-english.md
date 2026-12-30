---
id: 4
title: Support Japanese and English
type: feature
area: language
status: done
created: 2026-12-14
---

Provide the GUI, the Discord notifications and the CLI messages in Japanese and English.

## Changes

- Store the messages in `src/recslot/locales/ja.toml` and `en.toml`, keyed by ID and read with `tomllib`; a missing key falls back to English
- Select the language at runtime from `--lang`, `RECSLOT_LANG`, `language` in `config.toml` and the display language of Windows, in this order
- Test that both catalogs have the same keys and placeholders, and that every key in the sources exists

## Decision

- Log lines stay in English, so that logs are comparable across languages.
- A language selected in the GUI settings applies after a restart.
- Validation errors are translated in issue 0012.
