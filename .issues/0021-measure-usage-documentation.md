---
id: 21
title: Measure the usage of the documentation
type: docs
area: documentation
status: done
created: 2026-12-19
---

Determine which pages of the documentation are read.

## Changes

- Add Google Analytics 4 to the documentation site, loaded only after consent
- Add a consent banner in both languages with equivalent Accept and Reject buttons, and a link in the footer to change the choice
- Add a privacy page, which also lists the connections of the application

## Decision

- The application itself contains no analytics.
- Google signals and ad personalization are disabled, and the cookies are limited to the path of the site.
