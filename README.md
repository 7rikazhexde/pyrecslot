# 🎬 pyrecslot

<a href="https://7rikazhexde.github.io/pyrecslot/">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/7rikazhexde/pyrecslot/main/docs/assets/img/banner-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/7rikazhexde/pyrecslot/main/docs/assets/img/banner-light.png">
  <img alt="pyrecslot" src="https://raw.githubusercontent.com/7rikazhexde/pyrecslot/main/docs/assets/img/banner-light.png">
</picture>
</a>

<p align="center">
<a href="https://github.com/7rikazhexde/pyrecslot/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT"/></a>
<a href="https://pypi.org/project/pyrecslot/"><img src="https://img.shields.io/badge/python-3.12%2B-blue?logo=python&logoColor=white" alt="Python 3.12+"/></a>
<img src="https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-0078D6" alt="Platform: Windows, macOS and Linux"/>
<a href="https://flet.dev"><img src="https://img.shields.io/badge/GUI-Flet-5c6bc0" alt="GUI: Flet"/></a>
<img src="https://img.shields.io/badge/i18n-ja%20%7C%20en-informational" alt="i18n: ja | en"/>
<a href="https://7rikazhexde.github.io/pyrecslot/"><img src="https://img.shields.io/badge/docs-Starlight-8B5CF6?logo=astro&logoColor=white" alt="Docs: Starlight"/></a>
<br/>
<a href="https://github.com/astral-sh/uv"><img src="https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json" alt="uv"/></a>
<a href="https://github.com/astral-sh/ruff"><img src="https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json" alt="Ruff"/></a>
<a href="https://docs.pytest.org"><img src="https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white" alt="Tests: pytest"/></a>
<a href="https://github.com/DavidAnson/markdownlint-cli2"><img src="https://img.shields.io/badge/docs-markdownlint-000000?logo=markdown&logoColor=white" alt="markdownlint"/></a>
<a href="https://github.com/j178/prek"><img src="https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/j178/prek/main/docs/assets/badge-v0.json" alt="prek"/></a>
</p>

[日本語版 README](https://github.com/7rikazhexde/pyrecslot/blob/main/README.ja.md)

A Python tool for Windows, macOS and Linux that schedules screen recordings, then crops and resizes them with ffmpeg.

- **Features**: scheduled recording, crop, resize, Discord notifications (GUI / CLI), status check (`/status` command on Discord, GUI)
- **Workflow**: record with NVIDIA App or ffmpeg (Windows), ScreenCaptureKit (macOS), or ffmpeg (Linux) → crop and resize with ffmpeg
- **Requirements (Windows)**: Windows 10 / 11, an NVIDIA GPU, ffmpeg, NVIDIA App (not needed to record with ffmpeg 8.1 or later; see [Choose the recorder](https://7rikazhexde.github.io/pyrecslot/getting-started/recorders/))
- **Requirements (macOS)**: Apple silicon, macOS 15 or later, ffmpeg to crop and resize (see [Overview](https://7rikazhexde.github.io/pyrecslot/getting-started/overview/#on-macos))
- **Requirements (Linux)**: Ubuntu 24.04 or later, ffmpeg, GStreamer on Wayland (see [Overview](https://7rikazhexde.github.io/pyrecslot/getting-started/overview/#on-linux))

## 🎥 Demo: Windows (NVIDIA App)

<!-- begin: github -->

<a href="https://7rikazhexde.github.io/pyrecslot/gui/overview/#with-nvidia-app">
<img alt="Demo: pyrecslot counts down to a reserved recording, records, then crops and resizes the video" src="docs/assets/img/demo-motion-en.webp" width="940">
</a>

<!-- end: github -->
<!-- begin: pypi
<a href="https://7rikazhexde.github.io/pyrecslot/gui/overview/#with-nvidia-app">
<img alt="Play the video: pyrecslot counts down to a reserved recording, records, then crops and resizes the video" src="https://raw.githubusercontent.com/7rikazhexde/pyrecslot/main/docs/assets/img/demo-en.webp" width="960">
</a>
end: pypi -->

### See also (Docs)

- Windows ([NVIDIA App](https://7rikazhexde.github.io/pyrecslot/gui/overview/#with-nvidia-app))
- Windows ([ffmpeg](https://7rikazhexde.github.io/pyrecslot/gui/overview/#with-ffmpeg))
- macOS ([ScreenCaptureKit](https://7rikazhexde.github.io/pyrecslot/gui/overview/#on-macos))
- Linux ([ffmpeg](https://7rikazhexde.github.io/pyrecslot/gui/overview/#on-linux))

## 📦 Installation

### GUI

On Windows, run `pyrecslot-Setup-X.Y.Z.exe` from the
[latest release](https://github.com/7rikazhexde/pyrecslot/releases/latest) (recommended).

On macOS and Linux, or instead of the installer, use [uv](https://docs.astral.sh/uv/). This installs both the GUI and the CLI.

```sh
uv tool install "pyrecslot[gui]"
```

### CLI

This installs the CLI from its [PyPI package](https://pypi.org/project/pyrecslot/) with uv (recommended).

```sh
uv tool install pyrecslot
```

This installs the same package with pip instead.

```sh
pip install pyrecslot
```

To update pyrecslot, see [how to update](https://7rikazhexde.github.io/pyrecslot/getting-started/installation/#update).

### ffmpeg

To crop and resize, or to record with ffmpeg, `ffmpeg` and `ffprobe` must be on `PATH`
([how to set up](https://7rikazhexde.github.io/pyrecslot/getting-started/installation/#ffmpeg)).

### Uninstall

If you used the installer on Windows, remove pyrecslot from **Installed apps** in the Windows settings. It asks whether
to delete the settings file and the logs too.

If you added pyrecslot to Applications on macOS, close pyrecslot and run `pyrecslot app uninstall` first.

This removes a pyrecslot installed with uv, both the GUI and the CLI.

```sh
uv tool uninstall pyrecslot
```

This removes a pyrecslot installed with pip.

```sh
pip uninstall pyrecslot
```

With uv and pip, the [configuration file and other files](https://7rikazhexde.github.io/pyrecslot/settings/config-file/#files-pyrecslot-makes) stay.

## 🚀 Quick start

> [!CAUTION]
> NVIDIA App on Windows uses the same hotkey to start and stop. If it is already recording, the start hotkey
> stops that recording. Check that nothing is being recorded first.

### With the GUI

1. Open the GUI.
   - **On Windows**: from the Start menu (`pyrecslot-gui` if you installed it with uv).
   - **On macOS**: run `pyrecslot-gui` in Terminal. The first time,
     [allow the recording](https://7rikazhexde.github.io/pyrecslot/getting-started/installation/#permission-to-record-the-screen).
   - **On Linux**: install [what pyrecslot needs](https://7rikazhexde.github.io/pyrecslot/getting-started/installation/#on-linux)
     first, then run `pyrecslot-gui` in a terminal.
2. Set the start, and the end time or the duration.
3. Press **Start reservation**. The recording starts and stops at the times you set.

To try it without recording, tick the box that says `--dry-run` before step 3.
See [Using the GUI](https://7rikazhexde.github.io/pyrecslot/gui/overview/) for details.

### With the CLI

Try it first. This starts a 10-second reservation now, but only logs when the recording would start and
stop, and records nothing.

```sh
pyrecslot run --now --duration 10s --dry-run
```

This records from 21:00 to 22:30. Keep the terminal open until the recording ends.

```sh
pyrecslot run --start 21:00 --end 22:30
```

This stops a reservation or a recording early. Run it in another terminal.

```sh
pyrecslot stop
```

This records a window with "VLC" in its title for 30 minutes (on Windows with ffmpeg). If several
windows have it, or with `--window` alone, choose the window from a list.

```sh
pyrecslot run --now --duration 30m --window "VLC"
```

This makes a copy of `video.mp4` with a width of 640 pixels, `resized/video_resize.mp4`.

```sh
pyrecslot resize video.mp4 -w 640
```

See [Schedule a recording](https://7rikazhexde.github.io/pyrecslot/cli/run/) and [Crop and resize videos](https://7rikazhexde.github.io/pyrecslot/cli/crop-and-resize/) for details.

## 📖 Documentation

**<https://7rikazhexde.github.io/pyrecslot/>** ([日本語](https://7rikazhexde.github.io/pyrecslot/ja/))

- [Overview](https://7rikazhexde.github.io/pyrecslot/getting-started/overview/) / [Installation](https://7rikazhexde.github.io/pyrecslot/getting-started/installation/)
- [GUI](https://7rikazhexde.github.io/pyrecslot/gui/overview/) / [CLI](https://7rikazhexde.github.io/pyrecslot/cli/run/)
- [Important notes](https://7rikazhexde.github.io/pyrecslot/reference/notes/): read them before the first recording
- [Reporting a bug](https://7rikazhexde.github.io/pyrecslot/reference/bug-report/) / [Development](https://7rikazhexde.github.io/pyrecslot/reference/development/)
- [Architecture](https://github.com/7rikazhexde/pyrecslot/blob/main/ARCHITECTURE.md): how the folders of the source code relate, and what each file is for
- [Privacy Policy](https://7rikazhexde.github.io/pyrecslot/reference/privacy-policy/): where pyrecslot connects (outside), and what it does within the PC (inside)

## 💬 Disclaimer

pyrecslot is an unofficial tool. It is not affiliated with, endorsed by, or supported by NVIDIA.
NVIDIA and NVIDIA App are trademarks of NVIDIA Corporation; other product names and trademarks
belong to their owners.

## 📄 License

pyrecslot is released under the [MIT License](https://github.com/7rikazhexde/pyrecslot/blob/main/LICENSE).
