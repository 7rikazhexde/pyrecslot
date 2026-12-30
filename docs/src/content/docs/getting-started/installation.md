---
title: Installation
---

## GUI

### On Windows

Use the installer (recommended): run `pyrecslot-Setup-X.Y.Z.exe` from the
[latest release](https://github.com/7rikazhexde/pyrecslot/releases/latest), and open pyrecslot from the Start
menu.

:::note
The installer is not signed. If Windows shows a warning, compare the file's SHA-256 with the `.sha256`
file of the release, then choose **More info** > **Run anyway**.
:::

From version 0.9.0, the [GitHub CLI](https://cli.github.com/) can also check that the installer was
built by pyrecslot's workflow on GitHub.

```powershell
gh attestation verify pyrecslot-Setup-X.Y.Z.exe --repo 7rikazhexde/pyrecslot
```

You can also install it with uv, with the same command as on macOS below.

To update pyrecslot, see [Update](#update).

### On macOS

No installer is provided. Use [uv](https://docs.astral.sh/uv/) instead. This installs both the GUI and the CLI.

```sh
uv tool install "pyrecslot[gui]"
```

To update pyrecslot, see [Update](#with-uv-or-pip).

This opens the GUI.

```sh
pyrecslot-gui
```

Before the first recording, see [Permission to record the screen](#permission-to-record-the-screen).

#### Add pyrecslot to Applications

With pyrecslot in the Applications folder, you can open it without the terminal.

1. Run this command in the terminal.

   ```sh
   pyrecslot app install
   ```

2. Open pyrecslot from the Applications folder or with Spotlight.

:::note
The permission to record the screen is separate from that of the terminal. Even if the terminal has it, allow
pyrecslot as described in [Permission to record the screen](#permission-to-record-the-screen).
:::

To remove pyrecslot from Applications, close it and run this command.

```sh
pyrecslot app uninstall
```

:::note
`pyrecslot app uninstall` only removes the app from Applications and its permission to record the screen. pyrecslot itself
and its settings stay, and `pyrecslot-gui` still opens it. To remove pyrecslot as well, run this command first and then
follow [Uninstall](#uninstall).
:::

### On Linux

No installer is provided. Use [uv](https://docs.astral.sh/uv/) instead. You can install uv with
[pipx](https://pipx.pypa.io/latest/how-to/install-pipx/), which is a package of Ubuntu. If you already have uv,
install only `ffmpeg` in step 1, and go on with step 3.

1. Open a terminal and install ffmpeg and pipx.

   ```sh
   sudo apt update
   sudo apt install ffmpeg pipx
   ```

2. Install uv, and add the folder of its commands to `PATH`. Then close the terminal and open it again.

   ```sh
   pipx install uv
   pipx ensurepath
   ```

3. Install pyrecslot. This installs both the GUI and the CLI.

   ```sh
   uv tool install "pyrecslot[gui]"
   ```

   To update pyrecslot, see [Update](#with-uv-or-pip).

4. Open the GUI. Only the first time, it downloads the program that draws the window (Flet) from GitHub.

   ```sh
   pyrecslot-gui
   ```

On Ubuntu 24.04, also check that you have [GStreamer](#gstreamer). To use an NVIDIA GPU, see
[Use the GPU](#use-the-gpu).

### On WSL2

In Ubuntu inside Windows (WSL2), you can crop and resize videos. You cannot record there.
WSL2 has no Ubuntu desktop: it shows each Ubuntu app as a window of Windows (see the
[description of WSLg](https://github.com/microsoft/wslg#wslg-architecture-overview)). Windows manages the screen, so
pyrecslot inside Ubuntu cannot record it. To record the screen of Windows, use pyrecslot for Windows.

1. Install Ubuntu 26.04 in PowerShell on Windows (see the
   [guide from Ubuntu](https://ubuntu.com/wsl/docs/latest/howto/install-ubuntu-wsl2/)). At first it asks for a
   user name and a password for Ubuntu.

   ```powershell
   wsl --install Ubuntu-26.04
   ```

2. Install what pyrecslot needs, in the terminal of Ubuntu. Ubuntu on WSL2 lacks some parts of the desktop
   version, so it needs more than `ffmpeg` and `pipx`.

   ```sh
   sudo apt update
   sudo apt install ffmpeg pipx libsecret-1-0 libgles2 \
     xdg-desktop-portal-gtk
   ```

3. Follow steps 2 to 4 of [On Linux](#on-linux). To update pyrecslot, see
   [Update](#with-uv-or-pip).

| Package | What for |
| --- | --- |
| `ffmpeg` | Crop and resize |
| `pipx` | Installing uv |
| `libsecret-1-0` and `libgles2` | Showing the GUI. Not needed for the CLI alone |
| `xdg-desktop-portal-gtk` | The dialogs of the GUI for choosing files and folders. Not needed if you type the path |

To use the GUI in Japanese, also install the font package `fonts-noto-cjk`.

The GUI opens next to the windows of Windows. A click on the link of a video opens its folder in Explorer of
Windows.

## CLI

This is the same on Windows, macOS and Linux. If you installed the GUI with uv, you already have the CLI.

This installs the [PyPI package](https://pypi.org/project/pyrecslot/) with [uv](https://docs.astral.sh/uv/) (recommended).

```sh
uv tool install pyrecslot
```

This installs the same package with pip instead.

```sh
pip install pyrecslot
```

To update pyrecslot, see [Update](#with-uv-or-pip).

## Permission to record the screen

### On Windows

No permission is needed.

### On macOS

The first time, macOS asks whether the screen may be recorded. The permission belongs to the app that
starts pyrecslot.

| How you open pyrecslot | App to allow |
| --- | --- |
| From the Applications folder or with Spotlight | pyrecslot |
| With a command such as `pyrecslot-gui` | The app you run the command in, such as Terminal |

1. Open **System Settings** > **Privacy & Security** > **Screen & System Audio Recording**.
2. Allow the app from the table.
3. Quit that app, and open it again.

### On Linux

It depends on whether the desktop uses Wayland or X11. This shows `wayland` or `x11`.

```sh
echo $XDG_SESSION_TYPE
```

**With X11**, no permission is needed.

**With Wayland**, a dialog of Ubuntu asks which screen or window to record when you make a reservation.

1. Choose the screen or the window.
2. Press **Share** at the top right.

![The Share Screen dialog of Ubuntu. The window "pyrecslot sample" is chosen in the list.](../../../assets/screenshots/linux-choose-window-en.png)

For a whole screen, leave **Remember this selection** on, and pyrecslot records the same screen next time without the
dialog. A window is chosen for each reservation.

:::caution[The remembered screen]
To record without the dialog, pyrecslot keeps a key from Ubuntu in the file
`$HOME/.local/state/pyrecslot/screen-token`. Only your user can read it, and pyrecslot never shows it in a log. To
delete it, press **Choose another screen** in the GUI.
:::

## ffmpeg

Both the GUI and the CLI use `ffmpeg` and `ffprobe` for the following.

| What for | On Windows | On macOS | On Linux |
| --- | --- | --- | --- |
| Crop and resize | 5.1 or later (with NVENC and CUDA) | ffmpeg from Homebrew | 5.1 or later (the package of Ubuntu 24.04 and later) |
| Recording | Only to record with ffmpeg: 8.1 or later (with NVENC and `gfxcapture`) | Not needed | The same ffmpeg, and [GStreamer](#gstreamer) on Wayland |

### On Windows

Get a build from the [ffmpeg download page](https://ffmpeg.org/download.html), and add its `bin` folder to
`PATH`. pyrecslot is tested with the release full build 9.1 from
[gyan.dev](https://www.gyan.dev/ffmpeg/builds/).

This checks that `ffmpeg` can encode on the GPU. It shows `h264_nvenc` if it can.

```powershell
ffmpeg -hide_banner -encoders | Select-String h264_nvenc
```

To record with ffmpeg, also check that it can capture the screen. It shows `gfxcapture` if it can.

```powershell
ffmpeg -hide_banner -filters | Select-String gfxcapture
```

### On macOS

Install it with [Homebrew](https://brew.sh/). pyrecslot is tested with ffmpeg 9.1.

```sh
brew install ffmpeg
```

### On Linux

Use the package of Ubuntu. Its version is [8.0 on Ubuntu 26.04](https://packages.ubuntu.com/resolute/ffmpeg) and
6.1 on 24.04.

```sh
sudo apt install ffmpeg
```

## GStreamer

pyrecslot uses it to record on Linux with Wayland. It is not needed with X11, on WSL2, on Windows or on macOS.

If this shows `OK`, you have what recording needs. The desktop of Ubuntu 26.04 has it from the start.

```sh
gst-inspect-1.0 --exists pipewiresrc && \
  gst-inspect-1.0 --exists matroskamux && echo OK
```

If it does not, install it:

```sh
sudo apt install gstreamer1.0-tools gstreamer1.0-pipewire \
  gstreamer1.0-plugins-base gstreamer1.0-plugins-good
```

## Use the GPU

### On Windows

An NVIDIA GPU is needed. The command under [ffmpeg](#on-windows-2) checks that `ffmpeg` can encode on the GPU.

### On macOS

There is nothing to set up. pyrecslot uses the media engine of the Mac (VideoToolbox).

### On Linux

pyrecslot uses an NVIDIA GPU if there is one, else the CPU. There is nothing to set in pyrecslot, but the driver from
NVIDIA is needed.

- **On an Ubuntu desktop**: install the driver from NVIDIA as described in the
  [guide from Ubuntu](https://ubuntu.com/server/docs/how-to/graphics/install-nvidia-drivers/).
- **On WSL2**: it works if Windows has the driver from NVIDIA. Do not install one inside Ubuntu.

:::caution[Do not install an NVIDIA driver in Ubuntu on WSL2]
NVIDIA [asks you](https://docs.nvidia.com/cuda/wsl-user-guide/index.html) to use only the driver of Windows, and not
to install a Linux display driver in WSL.
:::

This checks that the GPU can be used. It encodes a test video on the GPU, and shows `GPU: OK` if that works.

```sh
ffmpeg -hide_banner -loglevel error \
  -f lavfi -i testsrc2=s=1280x720:d=1 \
  -c:v h264_nvenc -f null - && echo "GPU: OK"
```

For crop and resize, the log says `[gpu] done` when the GPU did the work, and `[legacy] done` when the CPU did.

## Update

### With the installer (Windows)

Close pyrecslot and run the installer of the new version.

### With uv or pip

This is the same on Windows, macOS, Linux and WSL2. If a recording is reserved, wait until it has finished.

1. Close pyrecslot.
2. Run the command for the way you installed pyrecslot.

This updates a pyrecslot installed with uv to the latest version, both the GUI and the CLI.

```sh
uv tool upgrade pyrecslot
```

:::note
`uv tool install` does not update pyrecslot. If it says `is already installed`, run `uv tool upgrade` as above.
:::

If you added pyrecslot to Applications on macOS, there is no need to add it again.

This updates a pyrecslot installed with pip to the latest version.

```sh
pip install -U pyrecslot
```

## Uninstall

### With the installer (Windows)

Use **Installed apps** in the Windows settings.

### With uv or pip

If you added pyrecslot to Applications on macOS, close pyrecslot and remove it from there first.

```sh
pyrecslot app uninstall
```

This removes a pyrecslot installed with uv.

```sh
uv tool uninstall pyrecslot
```

This removes a pyrecslot installed with pip.

```sh
pip uninstall pyrecslot
```

The configuration file and other files stay (see
[Files pyrecslot makes](/pyrecslot/settings/config-file/#files-pyrecslot-makes)).
