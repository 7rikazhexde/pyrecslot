---
title: Show the last video (pyrecslot show)
---

`pyrecslot show` opens the folder of the last finished video with the video selected. The video itself is not
opened.

```sh
pyrecslot show
```

The last finished video is the newest one made by `pyrecslot run`, `pyrecslot crop` or `pyrecslot resize`. If a
recording is moved or processed afterwards, it is the moved or processed file.

- **On Windows**: Explorer opens with the video selected.
- **On macOS**: the Finder opens with the video selected.
- **On Linux**: only the folder is opened.

If the video has been deleted or moved elsewhere, only the folder it was in is opened, and the command exits
with code 1. It also exits with code 1 when there is no video or folder to show.

To use the paths in the output instead, see [Where the log goes](/pyrecslot/cli/run/#where-the-log-goes).
