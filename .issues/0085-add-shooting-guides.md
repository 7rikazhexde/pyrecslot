---
id: 85
title: Add shooting guides and tools
type: docs
area: development
status: done
created: 2027-01-02
---

The screenshots and videos of the documentation were made with scripts outside the repository.
The steps and the limits for smooth videos were not documented.

## Changes

- Add `scripts/shooting/linux`, `scripts/shooting/macos` and `scripts/shooting/windows`, each with a guide (`README.md`) and its tools
- Add the common tools `shoot.py`, which opens the scenes with sample data, and `review.py`, which collects the results in one HTML page
- List the page, the section and the file of the documentation for each screenshot and video
- Refer to the guides in `CLAUDE.md`

## Behavior

- A scene closes before it shows a user name, a computer name, the home folder or a word in `.git/info/private-words`.
- The results stay in a work folder outside the repository.

## Limitations

- The guides are in Japanese.
- The guides do not cover `mac-corners.png`, the `queue` images, `demo-en.webp` and the images of the page for `pyrecslot detect-crop`.
