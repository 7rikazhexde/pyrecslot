---
title: Record several windows (Windows, macOS)
---

On Windows with ffmpeg and on macOS, recslot can record several windows at the same time (0.13.0 or later). They can
share their times, or each can have its own.

| Times | How |
| --- | --- |
| The same | [Choose several windows in one reservation](#record-at-the-same-times) |
| Their own | [Add a reservation for each window](#record-at-different-times) |

Either way, each window gets a video of its own. At most 4 windows can be recorded at the same time.

With NVIDIA App on Windows, and on Linux, there is one recording at a time, with one reservation.

## Record at the same times

1. On Windows, choose **ffmpeg** under **Recorder**.
2. Choose **Window** under **What to record**, and the first window from the list.
3. Press **Add a window** and choose the second window in the new list.
4. Set the times and press **Start reservation**.

The × beside a list removes its window. Lists without a choice are ignored: only the chosen windows are recorded.

The names of the files have a number and the name of the app. This example is from macOS. On Windows, the name is that of
the program file, such as `1 chrome.mp4`.

```text
recslot 2026-12-28 21.00.00 1 Safari.mp4
recslot 2026-12-28 21.00.00 2 Google Chrome.mp4
```

## Record at different times

1. Start the first reservation. The button changes to **Add reservation**.
2. Press **Add a window** and choose the window to record next.
3. Set the times of the next reservation and press **Add reservation**.

**On Windows**:

![The recslot window on Windows with two reservations. The reserved windows are gray on the left, and the top right shows the time left for both.](../../../assets/screenshots/win-several-en.png)

**On macOS**:

![The recslot window on macOS with two reservations. The reserved windows are gray on the left, and the top right shows the time left for both.](../../../assets/screenshots/mac-several-en.png)

- **Reserved windows**: they turn gray and say, for example, "Recording (reservation 1)". They cannot be changed or
  removed until that reservation ends, and the next reservation does not include them.
- **The list at the top right**: with two or more reservations, it shows the time left and the start and stop of each.
  Scroll to see those that do not fit.
- **The number of a reservation**: the list, the log and the notifications tell the reservations apart by their number.

### Stop a reservation

- **One of them**: press the button at the right end of its line at the top right. If it is recording, what was
  recorded is saved. If it is waiting, it is cancelled without a recording. The others go on.
- **All of them**: press **Stop all**, and **Stop all** again in the dialog.
  [`recslot stop`](/recslot/cli/stop-and-status/) also stops all of them.

:::caution[Keep recslot open while a reservation waits]
When you close the window of recslot, reservations that are recording end, and what was recorded is saved. Those that
are waiting are cancelled, and are not there when you open recslot again.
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
- **With "Mute the Mac while recording"**: the speakers are silent until all reservations with this choice have ended.
  The videos have the sound.

## Place the windows (Windows)

When you record Google Chrome or Microsoft Edge, do not cover the window completely. While it is covered, the picture
stands still (see [When the window changes during a recording](/recslot/getting-started/recorders/#when-the-window-changes-during-a-recording)).

## When a window is closed

If you close a window during the recording, only its recording ends, and what was recorded is saved. The recordings of
the other windows go on.

## Record in the CLI

Repeat `--window` to record several windows at the same times. This records a window with "Lecture" in its title and
one with "News".

```sh
recslot run --start 21:00 --end 22:00 --window "Lecture" --window "News"
```

The CLI holds one reservation. Use the GUI to record at different times.
