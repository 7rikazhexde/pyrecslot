---
title: Record several windows
---

On Windows with ffmpeg, on macOS and on Linux, pyrecslot can record several windows at the same time.
They can share their times, or each can have its own.

| Times | How |
| --- | --- |
| The same | [Choose several windows in one reservation](#record-at-the-same-times) |
| Their own | [Add a reservation for each window](#record-at-different-times) |

Either way, each window gets a video of its own. At most 4 windows can be recorded at the same time.

With NVIDIA App on Windows, there is one recording at a time, with one reservation.

## Record at the same times

1. On Windows, choose **ffmpeg** under **Recorder**.
2. Choose **Window** under **What to record**, and the first window from the list.
3. Press **Add a window** and choose the second window in the new list.
4. Set the times and press **Start reservation**.

On Linux with Wayland, the windows are chosen in another way (see [On Linux with Wayland](#on-linux-with-wayland)).

The × beside a list removes its window. Lists without a choice are ignored: only the chosen windows are recorded.

The names of the files have a number and the name of the app. This example is from macOS. On Windows and Linux, the
name is that of the program, such as `1 chrome.mp4`.

```text
pyrecslot 2026-12-28 21.00.00 1 Safari.mp4
pyrecslot 2026-12-28 21.00.00 2 Google Chrome.mp4
```

### On Linux with Wayland

On Wayland, a program cannot read the list of the other windows. In the form you choose the sound of each window. The
windows themselves are chosen in a dialog of Ubuntu, which opens after the reservation.

![The form on Ubuntu for two windows: firefox is chosen as the sound of window 1, and vlc as the sound of window 2.](../../../assets/screenshots/linux-two-windows-en.png)

1. Choose **Window** under **What to record**.
2. Press **Add a window** until there is a list for each window that you want to record.
3. In each list, choose the app that plays the sound of that window.
4. Set the times and press **Start reservation**.
5. The dialog opens once for each window. Choose the windows in the order of the lists, and press **Share** each time.

- **The apps in the list** are those that play sound. If yours is missing, start playing in it.
- **Without an app**: if you leave a list at **The whole PC**, that video has everything that the PC plays, and the name
  of its file has no app.

### Example: from the reservation to the videos

In these videos, pyrecslot really records two windows that play sample videos, with one reservation.

- **Reservation**: choose the two windows, a start time, and a duration of 10 seconds. Press **Start reservation**.
- **What happens**: the countdown runs out and both recordings start, then stop at their time. The list has one video for
  each window.

**On Windows**:

**Recorder**: ffmpeg

<video controls muted playsinline preload="none" poster="/pyrecslot/videos/win-several-flow-en.jpg" width="1280" height="676" src="/pyrecslot/videos/win-several-flow-en.mp4"></video>

**On macOS**:

**Recorder**: ScreenCaptureKit

<video controls muted playsinline preload="none" poster="/pyrecslot/videos/mac-several-flow-en.jpg" width="1280" height="660" src="/pyrecslot/videos/mac-several-flow-en.mp4"></video>

**On Linux**:

This example is on Wayland. After **Start reservation**, the windows are chosen one by one in the dialog of Ubuntu.

**Recorder**: ffmpeg and GStreamer (Wayland)

<video controls muted playsinline preload="none" poster="/pyrecslot/videos/linux-several-flow-en.jpg" width="1280" height="660" src="/pyrecslot/videos/linux-several-flow-en.mp4"></video>

## Record at different times

1. Start the first reservation. The button changes to **Add reservation**.
2. Press **Add a window** and choose the window to record next.
3. Set the times of the next reservation and press **Add reservation**.

**On Windows**:

![The pyrecslot window on Windows with two reservations. The reserved windows are gray on the left, and the top right shows the time left for both.](../../../assets/screenshots/win-several-en.png)

**On macOS**:

![The pyrecslot window on macOS with two reservations. The reserved windows are gray on the left, and the top right shows the time left for both.](../../../assets/screenshots/mac-several-en.png)

**On Linux**:

![The pyrecslot window on Ubuntu with two reservations. The reserved windows are gray on the left, and the top right shows the time left for both.](../../../assets/screenshots/linux-several-en.png)

- **Reserved windows**: they turn gray and say, for example, "Recording (reservation 1)". They cannot be changed or
  removed until that reservation ends, and the next reservation does not include them.
- **The list at the top right**: with two or more reservations, it shows the time left and the start and stop of each.
  Scroll to see those that do not fit.
- **The number of a reservation**: the list, the log and the notifications tell the reservations apart by their number.

### Stop a reservation

- **One of them**: press the button at the right end of its line at the top right. If it is recording, what was
  recorded is saved. If it is waiting, it is cancelled without a recording. The others go on.
- **All of them**: press **Stop all**, and **Stop all** again in the dialog.
  [`pyrecslot stop`](/pyrecslot/cli/stop-and-status/) also stops all of them.

:::caution[Keep pyrecslot open while a reservation waits]
When you close the window of pyrecslot, reservations that are recording end, and what was recorded is saved. Those that
are waiting are cancelled, and are not there when you open pyrecslot again.
:::

### Reservations that do not go together

These cannot be added while their times overlap:

- a reservation that records the same window
- a reservation of the whole screen and any other
- a reservation with which more than 4 windows would be recorded at the same time

A reservation that starts when another one stops does not overlap it.

## The sound

- **Windows of different apps**: each video has only the sound of its app.
- **Windows of the same app (macOS)**: the pictures are separate, but every video has the sound of all windows of that app. If
  you record two windows of Safari, both videos have the sound of both. To keep the sound apart, open one of them in
  another app, such as Google Chrome.
- **Windows of the same app (Windows)**: if you record two windows of Google Chrome, both videos have the sound of both.
  The form warns you when you choose windows whose sound is mixed like this. To keep the sound apart, open one of them
  in another app, such as Microsoft Edge.
- **Windows of the same app (Linux)**: if you record two windows of Google Chrome, both videos have the sound of both.
  On Wayland, the sound is mixed when you choose the same app in two lists. The form warns you in both cases. To keep
  the sound apart, open one of them in another app, such as Firefox.
- **With "Mute the Mac while recording"**: the speakers are silent until all reservations with this choice have ended.
  The videos have the sound.

## Place the windows (Windows)

When you record Google Chrome or Microsoft Edge, do not cover the window completely. While it is covered, the picture
stands still (see [When the window changes during a recording](/pyrecslot/getting-started/recorders/#when-the-window-changes-during-a-recording)).

## When a window is closed

If you close a window during the recording, only its recording ends, and what was recorded is saved. The recordings of
the other windows go on.

## Record in the CLI

Repeat `--window` to record several windows at the same times. This records a window with "Lecture" in its title and
one with "News".

```sh
pyrecslot run --start 21:00 --end 22:00 --window "Lecture" --window "News"
```

On Linux with Wayland, repeat `--window` without a title, and name the apps with `--sound-app` in the same order. Here
you choose a window of Firefox first, then one of VLC.

```sh
pyrecslot run --start 21:00 --end 22:00 --window --window --sound-app firefox --sound-app vlc
```

`pyrecslot windows` lists the names for `--sound-app` while the apps play.

The CLI holds one reservation. Use the GUI to record at different times.
