---
id: 82
title: Update the format of the README video
type: docs
area: documentation
status: done
created: 2027-01-01
---

The README showed an animated image with few frames per second and without controls. GitHub can play a video in a README, but PyPI cannot.

## Changes

- Show the video of a reserved recording in the new section Demo of `README.md` and `README.ja.md`, with the player of GitHub
- Show a still image with a play button on PyPI, which links to the video in the documentation
- Add `scripts/pypi_readme.py`, which `installer.yml` runs before it builds the Python packages

## Decision

- `README.md` holds the parts for GitHub and PyPI, so there is no second file to maintain.
- The still image keeps the name `demo-en.webp`, because the PyPI pages of earlier versions load this file.

## Limitations

- `README.md` in the source package differs from the repository in this part.
