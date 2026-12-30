---
title: Crop and resize in the GUI
---

The "Crop and resize" group sets what is done:

- "Crop" with a preset, and/or "Resize" with a width (it starts from `width` in
  `[resize]`). The preset list ends with "Auto detect" (`auto`), which detects the rectangle in each
  video and needs no registered preset.
- "Select area" lets you choose the rectangle by hand on a frame of the video (see
  [The screen for choosing the area](#the-screen-for-choosing-the-area)).
- These apply to the recordings of a reservation, after it ends.
- They also apply to "Process videos": choose a video file or a folder below the checkboxes and
  press it to process existing videos right away, independent of the reservation. Jobs go to the
  same background queue, so this can run while a reservation waits or records.
- With "Notify Discord" checked, "Process videos" also notifies Discord: when the videos are
  accepted (`start`), when each one is done (`complete`) and when one fails (`warn`).
- "Cancel processing", next to it, cancels the running job and every queued one, whether they
  came from "Process videos" or from a reservation.
- To cancel one video only, press its **×** in the list on the right. The others go on. If the video
  is being processed, its unfinished output is removed and the next video starts.

  ![The list with one running and two waiting videos, each with an × button at its right end.](../../../assets/screenshots/queue-en.png)

## The screen for choosing the area

"Select area" opens it. It uses the file in "Videos to process", or lets you choose one if that is empty.

![The screen for choosing the area. On the left the frame of the video with the rectangle, on the right the magnifier, the numbers and "Auto detect", below them the slider and the preset name.](../../../assets/screenshots/linux-crop-adjust-en.png)

| Where | Part | What it does |
| --- | --- | --- |
| Left | The frame of the video | Drag to draw a rectangle. You can [adjust it](#adjust-the-rectangle) afterwards |
| Top right | Magnifier | Shows the place around the cursor, or around the edge that you move, at 4x |
| Right | Width W, Height H, Left X, Top Y | The rectangle in numbers, in the video's own pixels |
| Right | Auto detect | Finds the part where the video moves and puts it in (see [Detect the area](#detect-the-area)) |
| Bottom | Slider and buttons | Show another frame. The buttons move by 5 seconds or by one frame |
| Bottom | Preset name and Save as preset | Saves the rectangle under `[crop.presets]` and selects it. For a name that exists, a second press overwrites it |

- **The rectangle at first**: that of the preset selected in the drop-down, cut to the video if it goes outside. With
  "Auto detect" or no preset selected, there is none.
- **Size of the window**: a window too small for this screen is enlarged while it is open, and gets its old size back
  afterwards. A large video is scaled down to show the whole frame.

## Adjust the rectangle

Once there is a rectangle, it can be corrected without drawing it again:

| Action | Result |
| --- | --- |
| Drag an edge | Only that edge moves |
| Drag a corner | The two edges at it move |
| Drag inside the rectangle | The whole rectangle moves and keeps its size |
| Drag outside the rectangle | A new rectangle is drawn |
| Arrow keys | What you clicked or dragged last, an edge, a corner or the whole rectangle, moves by 1 px |

- The mouse pointer shows what a drag will do, and the edges that the arrow keys move are yellow.
- Hold Ctrl (⌘ on macOS) to only adjust: a drag outside the rectangle then moves the nearest edge
  or corner instead of drawing a new one.
- A click does not change the rectangle.
- A rectangle as large as the video cannot be moved, so a drag inside it draws a new one.

This video drags the right edge, the bottom right corner and the inside of the rectangle. Then a click on the top edge
chooses it, and the arrow keys move it. At last, a drag outside the rectangle with Ctrl held moves the right edge.

<video controls muted playsinline preload="none" poster="/pyrecslot/videos/linux-adjust-en.jpg" width="1240" height="982" src="/pyrecslot/videos/linux-adjust-en.mp4"></video>

## Detect the area

"Auto detect" finds the part of the video that changes and puts it in as the rectangle. It assumes one video window on
an otherwise still screen.

Here it was used on a recording of a whole Ubuntu screen. The rectangle holds the video (`1280:720:360:187`), without
the title bar and the desktop around it.

![The screen after "Auto detect". Only the video on the desktop is in a red frame, and below it says "Put in the detected area (interval)".](../../../assets/screenshots/linux-crop-auto-en.png)

This video runs from pressing "Auto detect" until the rectangle is there. You only press the button; pyrecslot puts
in the rectangle.

<video controls muted playsinline preload="none" poster="/pyrecslot/videos/linux-auto-detect-en.jpg" width="1240" height="982" src="/pyrecslot/videos/linux-auto-detect-en.mp4"></video>

- **Check the result**: the [method](/pyrecslot/cli/detect-crop/#methods) that found it is shown next to the preset name.
  Look at other frames with the slider to see whether the rectangle fits.
- **It is not quite right**: [adjust the rectangle](#adjust-the-rectangle).
- **Nothing is found**: a message says so. Draw the rectangle by hand.
- **Detect in each video**: choose "Auto detect" as the preset in the main window, and each video is looked at before
  it is cropped.

The command also gives a preview picture and the result of each method (see
[Find the crop area](/pyrecslot/cli/detect-crop/)).

## Differences between the systems

What a recording of a window shows, and how a crop is aligned, depend on the system.

| | Windows (ffmpeg) | macOS | Linux (Wayland) |
| --- | --- | --- | --- |
| Title bar | Not recorded | Recorded | Recorded |
| Black parts | None | Outside the four corners of the window | Outside the corners of the title bar |
| Also recorded | What is in the window, such as a menu bar | The button for screen sharing that macOS puts at the top left | Nothing |
| Alignment | On the GPU, the top left moves inward to a multiple of 4 and the bottom right to an even number | Only an odd edge moves inward, by 1 px, to an even number | With an NVIDIA GPU, as on Windows |
| Key to only adjust | Ctrl | ⌘ | Ctrl |

In a recording of a whole screen, what is behind the window shows outside its corners.

## Example: keep only the video of a player's window

### On Windows

The source video of this example (1280×868) has black bars above and below the picture. Here the picture area is saved as the
preset "player" (`1280:720:0:74`), and the source video is cropped to it, then resized to a width of 640. The result is
640×360.

"Select area" shows the preset's rectangle in red:

![The crop area dialog. The picture without the black bars is in a red frame.](../../../assets/screenshots/crop-select-en.png)

You can also drag over the image to pick the area. In the video below, a first drag draws a rectangle inside the picture.
Its top left and bottom right corners are then dragged to the corners of the picture, which the magnifier on the right
shows. The area is saved as the preset "player". The dialog closes, and the main window's preset becomes "player".

<video controls muted playsinline preload="none" poster="/pyrecslot/videos/select-area-en.jpg" width="1240" height="984" src="/pyrecslot/videos/select-area-en.mp4"></video>

"Process videos" saves the result with `_crop_resize` added to its name. The result of a video is saved next to the
original. When a folder is chosen, as in the video below, the results are saved in the folder `cropped` inside it.
The video below runs from pressing "Process videos" until the list says "done". It uses a video of
five minutes, so that the progress can be seen.

<video controls muted playsinline preload="none" poster="/pyrecslot/videos/process-videos-en.jpg" width="1000" height="850" src="/pyrecslot/videos/process-videos-en.mp4"></video>

Another example is a recording of VLC, which also shows its menu bar and controls. It was cropped to the video area
(`1280:720:0:21`) and resized to a width of 640. On the GPU the rectangle's top-left corner moves inward to a multiple
of 4 and its bottom-right corner to an even position (see
[Processing methods](/pyrecslot/cli/crop-and-resize/#processing-methods)), so the output here is 640×358 rather than
640×360. The same frame before and after:

**Before** (1280×794):

![The frame before processing, with the menu bar on top and the controls at the bottom.](../../../assets/screenshots/crop-before.png)

**After** (640×358):

![The frame after processing: only the video is left.](../../../assets/screenshots/crop-after.png)

### On macOS

A recording of a window also shows its title bar and the button for screen sharing that macOS puts at its
top left. Here the video area is saved as the preset "player" (`1248:702:16:64`), and the video is cropped to
it, then resized to a width of 640. On a Retina display, a recording is twice as wide and high as the window.

#### Why the corners are black

The four corners of a recorded window are black. This is how macOS works, not a fault of pyrecslot:

- A recording is a rectangle.
- Windows on macOS have rounded corners.
- There is nothing to record in the gaps outside the corners, so they are black.

These are from the magnifier (4x) of the screen for choosing the area: the top left corner of the title bar on the left,
and the bottom left corner of the video on the right. The red lines on the right are the rectangle, drawn so that the
black corner is not in it.

![Two enlarged corners of a window recorded on macOS. The outside of the round corners is black. On the right, the red rectangle is inside the black part.](../../../assets/screenshots/mac-corners.png)

Cropping keeps everything inside the frame. A black corner inside it is still there in the processed video.

- **The video reaches the edge of the window** (such as in a video player): draw the frame a little inside,
  so that no black corner is in it. Save that area as a preset, and crop with it.
- **The video does not touch the corners of the window** (such as a video in a web page): the frame can
  follow the edges of the video.

The sample here reaches the bottom of its window, so the frame is 16 px inside on the left and right, and
18 px at the bottom.

#### Choose the area and process

"Select area" shows the preset's rectangle in red:

![The crop area dialog on macOS. The red frame is a little inside the video, without the black corners.](../../../assets/screenshots/mac-crop-select-en.png)

In the video below, a drag over the picture draws the frame, and the corners are dragged to a little inside the
video. The magnifier shows that the black corner is outside the frame. Then the area is saved as the preset "player".

<video controls muted playsinline preload="none" poster="/pyrecslot/videos/mac-select-area-en.jpg" width="1240" height="852" src="/pyrecslot/videos/mac-select-area-en.mp4"></video>

The next video runs from pressing "Process videos" until the list says "done". It uses a video of a few
minutes, so that the progress can be seen.

<video controls muted playsinline preload="none" poster="/pyrecslot/videos/mac-process-videos-en.jpg" width="1000" height="850" src="/pyrecslot/videos/mac-process-videos-en.mp4"></video>

macOS only moves an odd edge of the rectangle inward by 1 px, to an even one. All edges are even here, so
the output is 640×360.

### On Linux

On Wayland, a recording of a window also shows its title bar. Here the video area is saved as the preset "player"
(`1280:720:0:74`), and the video is cropped to it, then resized to a width of 640. The display of this example is
scaled to 200%, so the video is twice as wide and high as the window on the screen.

#### The corners of the title bar

The title bar has rounded corners, and the outside of them is black in the recording. The window of this example has
square corners at the bottom, so only the two at the top are black. Choose only the video area, and they are left out
with the title bar.

These are the top left corner (left) and the bottom left corner (right) of that recording, enlarged.

![Two enlarged corners of a window recorded on Ubuntu. The outside of the round top left corner is black; at the bottom left, the video reaches the edge.](../../../assets/screenshots/linux-corners.png)

#### Choose the area and process

"Select area" shows the preset's rectangle in red:

![The crop area dialog on Ubuntu. The video area without the title bar is in a red frame.](../../../assets/screenshots/linux-crop-select-en.png)

In the video below, a drag over the picture draws the frame, the corners are dragged to the edges of the video, and
the area is saved as the preset "player". The dialog closes, and the main window's preset becomes "player".

<video controls muted playsinline preload="none" poster="/pyrecslot/videos/linux-select-area-en.jpg" width="1240" height="982" src="/pyrecslot/videos/linux-select-area-en.mp4"></video>

The next video runs from pressing "Process videos" until the list says "done". It uses a video of about
three minutes on the CPU, so that the progress can be seen.

<video controls muted playsinline preload="none" poster="/pyrecslot/videos/linux-process-videos-en.jpg" width="1000" height="850" src="/pyrecslot/videos/linux-process-videos-en.mp4"></video>

The CPU did the work here, so the output is 640×360. With an NVIDIA GPU, the top left of the area moves inward to a
multiple of 4 and the bottom right to an even number, as on Windows.

The same moment before and after processing:

**Before** (1280×794):

![The frame before processing, with the title bar on top. The outside of its two corners is black.](../../../assets/screenshots/linux-crop-before.png)

**After** (640×360):

![The frame after processing. Only the video is left.](../../../assets/screenshots/linux-crop-after.png)
