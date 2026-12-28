# Architecture

[日本語版](ARCHITECTURE.ja.md)

The folders in `src/recslot`, and which one uses which. Arrows point to the used folder.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders-en-dark.svg">
  <img alt="The folders of recslot. gui and cli stand above and use the five others; reservation is in the middle of them." src="docs/assets/img/folders-en-light.svg">
</picture>
</p>

The files directly in `src/recslot` and in `locales` are not in the picture, as almost every folder uses them.

## Source file structure

Click a file name to open the file.

<!-- begin: source -->

<details open>
<summary><b>gui</b>: the window of recslot</summary>

<pre>src/recslot/gui/
├── <a id="user-content-source-gui-__init__.py" href="src/recslot/gui/__init__.py">__init__.py</a>         # Starts the window
├── <a id="user-content-source-gui-app.py" href="src/recslot/gui/app.py">app.py</a>              # Builds the whole window: the form, the buttons, the log
├── <a id="user-content-source-gui-session.py" href="src/recslot/gui/session.py">session.py</a>          # Checks the form and runs the reservation. Draws nothing itself
├── <a id="user-content-source-gui-reservations.py" href="src/recslot/gui/reservations.py">reservations.py</a>     # Runs one or several reservations side by side and checks how their times overlap
├── <a id="user-content-source-gui-recorder_view.py" href="src/recslot/gui/recorder_view.py">recorder_view.py</a>    # The part of the form that chooses the recorder and what to record
├── <a id="user-content-source-gui-clock_view.py" href="src/recslot/gui/clock_view.py">clock_view.py</a>       # The card with the times and the countdown; several reservations are listed
├── <a id="user-content-source-gui-timecheck.py" href="src/recslot/gui/timecheck.py">timecheck.py</a>        # Shows while you type whether a time or a duration is valid
├── <a id="user-content-source-gui-queue_view.py" href="src/recslot/gui/queue_view.py">queue_view.py</a>       # The list of videos that are recorded, processed or finished
├── <a id="user-content-source-gui-cropselect_view.py" href="src/recslot/gui/cropselect_view.py">cropselect_view.py</a>  # The dialog to draw the area to keep on a frame of the video
├── <a id="user-content-source-gui-window.py" href="src/recslot/gui/window.py">window.py</a>           # Enlarges the window so that a dialog fits, then restores it
├── <a id="user-content-source-gui-update.py" href="src/recslot/gui/update.py">update.py</a>           # Looks for a newer version on GitHub
├── <a id="user-content-source-gui-versions.py" href="src/recslot/gui/versions.py">versions.py</a>         # Lists the versions to paste into a bug report
├── <a id="user-content-source-gui-taskbar.py" href="src/recslot/gui/taskbar.py">taskbar.py</a>          # Shows the name and icon of recslot in the taskbar (Windows only)
├── <a id="user-content-source-gui-macapp.py" href="src/recslot/gui/macapp.py">macapp.py</a>           # Shows the name and icon of recslot in the Dock and the menu bar (macOS only)
├── <a id="user-content-source-gui-macinstall.py" href="src/recslot/gui/macinstall.py">macinstall.py</a>       # Puts an app that opens the window into the Applications folder (macOS only)
├── <a id="user-content-source-gui-macpicker.py" href="src/recslot/gui/macpicker.py">macpicker.py</a>        # The dialogs to choose a folder or a video (macOS only)
├── <a id="user-content-source-gui-linuxpicker.py" href="src/recslot/gui/linuxpicker.py">linuxpicker.py</a>      # The dialogs to choose a folder or a video (Linux only)
└── assets/
    ├── <a id="user-content-source-gui-assets-recslot.ico" href="src/recslot/gui/assets/recslot.ico">recslot.ico</a>     # The icon (Windows only)
    ├── <a id="user-content-source-gui-assets-recslot.icns" href="src/recslot/gui/assets/recslot.icns">recslot.icns</a>    # The icon (macOS only)
    └── <a id="user-content-source-gui-assets-recslot.png" href="src/recslot/gui/assets/recslot.png">recslot.png</a>     # The icon as a PNG. recslot itself does not use it</pre>

</details>

<details open>
<summary><b>cli</b>: the recslot command</summary>

<pre>src/recslot/cli/
├── <a id="user-content-source-cli-__init__.py" href="src/recslot/cli/__init__.py">__init__.py</a>  # Starts the recslot command
├── <a id="user-content-source-cli-app.py" href="src/recslot/cli/app.py">app.py</a>       # All commands and their options: run, stop, crop and others
├── <a id="user-content-source-cli-helptext.py" href="src/recslot/cli/helptext.py">helptext.py</a>  # Prints the help so that Japanese lines break correctly
└── <a id="user-content-source-cli-picker.py" href="src/recslot/cli/picker.py">picker.py</a>    # Chooses the window to record from a list in the terminal</pre>

</details>

<details open>
<summary><b>reservation</b>: a reservation: waiting, starting, stopping, moving the file</summary>

<pre>src/recslot/reservation/
├── <a id="user-content-source-reservation-__init__.py" href="src/recslot/reservation/__init__.py">__init__.py</a>    # Makes the folder a Python package
├── <a id="user-content-source-reservation-runner.py" href="src/recslot/reservation/runner.py">runner.py</a>      # The reservation itself: waits, starts and stops the recording, then processes it
├── <a id="user-content-source-reservation-schedule.py" href="src/recslot/reservation/schedule.py">schedule.py</a>    # Reads "21:00" or "1h30m" and works out the start and the end
├── <a id="user-content-source-reservation-detect.py" href="src/recslot/reservation/detect.py">detect.py</a>      # Tells from growing video files whether a recording is running
├── <a id="user-content-source-reservation-watch.py" href="src/recslot/reservation/watch.py">watch.py</a>       # Notices when a recording stops too early
├── <a id="user-content-source-reservation-mover.py" href="src/recslot/reservation/mover.py">mover.py</a>       # Finds the finished recording and moves it to its folder
├── <a id="user-content-source-reservation-space.py" href="src/recslot/reservation/space.py">space.py</a>       # Works out whether the disk has room for the recording
├── <a id="user-content-source-reservation-several.py" href="src/recslot/reservation/several.py">several.py</a>     # Shares the state, the stop request and the needed disk space between reservations
├── <a id="user-content-source-reservation-power.py" href="src/recslot/reservation/power.py">power.py</a>       # Keeps the computer awake during a reservation
├── <a id="user-content-source-reservation-hotkey.py" href="src/recslot/reservation/hotkey.py">hotkey.py</a>      # Turns text such as "alt+f9" into the keys to send
├── <a id="user-content-source-reservation-sender.py" href="src/recslot/reservation/sender.py">sender.py</a>      # Sends the keys that start and stop NVIDIA App (Windows only)
├── <a id="user-content-source-reservation-foreground.py" href="src/recslot/reservation/foreground.py">foreground.py</a>  # Checks before sending whether the front window refuses key input (Windows only)
├── <a id="user-content-source-reservation-capture.py" href="src/recslot/reservation/capture.py">capture.py</a>     # Reads from the settings of NVIDIA App where it saves recordings (Windows only)
└── <a id="user-content-source-reservation-holders.py" href="src/recslot/reservation/holders.py">holders.py</a>     # Finds which program has a video file open (Windows only)</pre>

</details>

<details open>
<summary><b>recording</b>: recording picture and sound</summary>

<pre>src/recslot/recording/
├── <a id="user-content-source-recording-__init__.py" href="src/recslot/recording/__init__.py">__init__.py</a>        # Makes the folder a Python package
├── <a id="user-content-source-recording-windowchoice.py" href="src/recslot/recording/windowchoice.py">windowchoice.py</a>    # Finds the window to record by a part of its title or its number
├── <a id="user-content-source-recording-captureerror.py" href="src/recslot/recording/captureerror.py">captureerror.py</a>    # The error that says why nothing can be recorded
├── <a id="user-content-source-recording-blackpart.py" href="src/recslot/recording/blackpart.py">blackpart.py</a>       # Finds a large black area, a sign that a protected video was recorded black
├── <a id="user-content-source-recording-ffrecord.py" href="src/recslot/recording/ffrecord.py">ffrecord.py</a>        # Records with ffmpeg into an MP4. macOS uses its options too
├── <a id="user-content-source-recording-childjob.py" href="src/recslot/recording/childjob.py">childjob.py</a>        # Ends ffmpeg together with recslot when recslot is killed (Windows and Linux only)
├── <a id="user-content-source-recording-screens.py" href="src/recslot/recording/screens.py">screens.py</a>         # Lists the windows and displays of Windows. The data types are the same on all systems
├── <a id="user-content-source-recording-loopback.py" href="src/recslot/recording/loopback.py">loopback.py</a>        # Takes the sound that the PC plays (Windows only)
├── <a id="user-content-source-recording-sckrecord.py" href="src/recslot/recording/sckrecord.py">sckrecord.py</a>       # Runs a recording with ScreenCaptureKit, the recorder of the system (macOS only)
├── <a id="user-content-source-recording-severalwindows.py" href="src/recslot/recording/severalwindows.py">severalwindows.py</a>  # Records several windows at the same time; one that ends does not end the others. The same for every recorder
├── <a id="user-content-source-recording-sckseveral.py" href="src/recslot/recording/sckseveral.py">sckseveral.py</a>      # Records several windows with ScreenCaptureKit (macOS only)
├── <a id="user-content-source-recording-ffseveral.py" href="src/recslot/recording/ffseveral.py">ffseveral.py</a>       # Records several windows with an ffmpeg for each (Windows and Linux only)
├── <a id="user-content-source-recording-sckshared.py" href="src/recslot/recording/sckshared.py">sckshared.py</a>       # Shares the recording process and the mute between reservations (macOS only)
├── <a id="user-content-source-recording-sck.py" href="src/recslot/recording/sck.py">sck.py</a>             # Makes the calls to ScreenCaptureKit (macOS only)
├── <a id="user-content-source-recording-sckhelper.py" href="src/recslot/recording/sckhelper.py">sckhelper.py</a>       # Runs ScreenCaptureKit in a process of its own, so that it keeps answering (macOS only)
├── <a id="user-content-source-recording-macmute.py" href="src/recslot/recording/macmute.py">macmute.py</a>         # Mutes the speakers during a recording and restores them afterwards (macOS only)
├── <a id="user-content-source-recording-waylandrecord.py" href="src/recslot/recording/waylandrecord.py">waylandrecord.py</a>   # Records a Wayland desktop (Linux only)
├── <a id="user-content-source-recording-portal.py" href="src/recslot/recording/portal.py">portal.py</a>          # Asks the desktop to let recslot record on Wayland, and to stay awake (Linux only)
├── <a id="user-content-source-recording-x11record.py" href="src/recslot/recording/x11record.py">x11record.py</a>       # Records an X11 desktop (Linux only)
├── <a id="user-content-source-recording-x11.py" href="src/recslot/recording/x11.py">x11.py</a>             # Lists the windows and displays of an X11 desktop (Linux only)
├── <a id="user-content-source-recording-pulse.py" href="src/recslot/recording/pulse.py">pulse.py</a>           # Takes the sound that the PC plays (Linux only)
└── <a id="user-content-source-recording-programsound.py" href="src/recslot/recording/programsound.py">programsound.py</a>    # Takes the sound of the program of the recorded window from PipeWire (Linux only)</pre>

</details>

<details open>
<summary><b>cropping</b>: cropping and resizing videos</summary>

<pre>src/recslot/cropping/
├── <a id="user-content-source-cropping-__init__.py" href="src/recslot/cropping/__init__.py">__init__.py</a>    # Makes the folder a Python package
├── <a id="user-content-source-cropping-crop.py" href="src/recslot/cropping/crop.py">crop.py</a>        # Crops and resizes with ffmpeg, one queued video after another
├── <a id="user-content-source-cropping-cropdetect.py" href="src/recslot/cropping/cropdetect.py">cropdetect.py</a>  # Finds the area to keep by looking for the part that moves
└── <a id="user-content-source-cropping-cropselect.py" href="src/recslot/cropping/cropselect.py">cropselect.py</a>  # Takes the frames and does the geometry for choosing the area by hand</pre>

</details>

<details open>
<summary><b>discord</b>: notifications and the status bot</summary>

<pre>src/recslot/discord/
├── <a id="user-content-source-discord-__init__.py" href="src/recslot/discord/__init__.py">__init__.py</a>     # Makes the folder a Python package
├── <a id="user-content-source-discord-notify.py" href="src/recslot/discord/notify.py">notify.py</a>       # Tells Discord about the start, the end, warnings and errors
├── <a id="user-content-source-discord-discord_bot.py" href="src/recslot/discord/discord_bot.py">discord_bot.py</a>  # The bot that answers /status in Discord
├── <a id="user-content-source-discord-report.py" href="src/recslot/discord/report.py">report.py</a>       # Writes the state of recslot that the bot sends
├── <a id="user-content-source-discord-credentials.py" href="src/recslot/discord/credentials.py">credentials.py</a>  # Keeps the Discord secrets in the Credential Manager (Windows only)
└── <a id="user-content-source-discord-keychain.py" href="src/recslot/discord/keychain.py">keychain.py</a>     # Keeps the Discord secrets in the keychain (macOS only)</pre>

</details>

<details open>
<summary><b>console</b>: terminal output and questions</summary>

<pre>src/recslot/console/
├── <a id="user-content-source-console-__init__.py" href="src/recslot/console/__init__.py">__init__.py</a>  # Makes the folder a Python package
├── <a id="user-content-source-console-log.py" href="src/recslot/console/log.py">log.py</a>       # Writes what happens to the terminal and the log file
├── <a id="user-content-source-console-prompt.py" href="src/recslot/console/prompt.py">prompt.py</a>    # Asks yes or no, and waits for an answer for a limited time
├── <a id="user-content-source-console-links.py" href="src/recslot/console/links.py">links.py</a>     # Turns the paths of saved videos into links
├── <a id="user-content-source-console-launcher.py" href="src/recslot/console/launcher.py">launcher.py</a>  # Makes the files that show a video in its folder on a click (Windows and macOS only)
└── <a id="user-content-source-console-terminal.py" href="src/recslot/console/terminal.py">terminal.py</a>  # Finds out whether the terminal can place text anywhere</pre>

</details>

<details open>
<summary><b>src/recslot itself</b>: settings, language and what else all parts use</summary>

<pre>src/recslot/
├── <a id="user-content-source-__init__.py" href="src/recslot/__init__.py">__init__.py</a>   # The version of recslot
├── <a id="user-content-source-__main__.py" href="src/recslot/__main__.py">__main__.py</a>   # Starts recslot for python -m recslot
├── <a id="user-content-source-config.py" href="src/recslot/config.py">config.py</a>     # Reads config.toml and checks its values
├── <a id="user-content-source-settings.py" href="src/recslot/settings.py">settings.py</a>   # Saves the settings changed in the window to config.toml
├── <a id="user-content-source-state.py" href="src/recslot/state.py">state.py</a>      # Stores the state of the running reservation for stop and status
├── <a id="user-content-source-i18n.py" href="src/recslot/i18n.py">i18n.py</a>       # Switches between Japanese and English messages
├── <a id="user-content-source-home.py" href="src/recslot/home.py">home.py</a>       # Hides the home folder, which holds the user name, in printed paths
├── <a id="user-content-source-clock.py" href="src/recslot/clock.py">clock.py</a>      # The time and the waiting. Tests replace it with a fake clock
├── <a id="user-content-source-processes.py" href="src/recslot/processes.py">processes.py</a>  # Finds which program started which, such as the terminal that started recslot
├── <a id="user-content-source-tls.py" href="src/recslot/tls.py">tls.py</a>        # The settings for HTTPS, which avoid a crash together with some antivirus software
└── <a id="user-content-source-reveal.py" href="src/recslot/reveal.py">reveal.py</a>     # Started by a link, opens Explorer with the video selected (Windows only)</pre>

</details>

<details open>
<summary><b>locales</b>: the messages in both languages</summary>

<pre>src/recslot/locales/
├── <a id="user-content-source-locales-__init__.py" href="src/recslot/locales/__init__.py">__init__.py</a>  # Makes the folder a Python package
├── <a id="user-content-source-locales-ja.toml" href="src/recslot/locales/ja.toml">ja.toml</a>      # The Japanese messages
└── <a id="user-content-source-locales-en.toml" href="src/recslot/locales/en.toml">en.toml</a>      # The English messages</pre>

</details>

<!-- end: source -->

## Test file structure

Most tests have the folder and file name of the source file they test.

For example, `tests/cropping/test_crop.py` tests `cropping/crop.py`.

<!-- begin: tests -->

<details>
<summary><b>gui</b>: the window of recslot</summary>

<pre>tests/gui/
├── __init__.py                  # Makes the folder a Python package
├── test_reservations_ffmpeg.py  # Several reservations at overlapping times with ffmpeg on Windows
├── test_app.py                  # Tests <a href="#user-content-source-gui-app.py">app.py</a>
├── test_cropselect_view.py      # Tests <a href="#user-content-source-gui-cropselect_view.py">cropselect_view.py</a>
├── test_macapp.py               # Tests <a href="#user-content-source-gui-macapp.py">macapp.py</a>
├── test_macinstall.py           # Tests <a href="#user-content-source-gui-macinstall.py">macinstall.py</a>
├── test_macpicker.py            # Tests <a href="#user-content-source-gui-macpicker.py">macpicker.py</a>
├── test_reservations.py         # Tests <a href="#user-content-source-gui-reservations.py">reservations.py</a>
├── test_session.py              # Tests <a href="#user-content-source-gui-session.py">session.py</a>
├── test_taskbar.py              # Tests <a href="#user-content-source-gui-taskbar.py">taskbar.py</a>
├── test_timecheck.py            # Tests <a href="#user-content-source-gui-timecheck.py">timecheck.py</a>
├── test_update.py               # Tests <a href="#user-content-source-gui-update.py">update.py</a>
├── test_versions.py             # Tests <a href="#user-content-source-gui-versions.py">versions.py</a>
└── test_window.py               # Tests <a href="#user-content-source-gui-window.py">window.py</a></pre>

</details>

<details>
<summary><b>cli</b>: the recslot command</summary>

<pre>tests/cli/
├── __init__.py       # Makes the folder a Python package
├── test_show.py      # recslot show, which opens the folder of the last finished video
├── test_app.py       # Tests <a href="#user-content-source-cli-app.py">app.py</a>
├── test_helptext.py  # Tests <a href="#user-content-source-cli-helptext.py">helptext.py</a>
└── test_picker.py    # Tests <a href="#user-content-source-cli-picker.py">picker.py</a></pre>

</details>

<details>
<summary><b>reservation</b>: a reservation: waiting, starting, stopping, moving the file</summary>

<pre>tests/reservation/
├── __init__.py             # Makes the folder a Python package
├── test_runner_direct.py   # A reservation that recslot records itself, without NVIDIA App
├── test_runner_several.py  # A reservation that runs next to others
├── test_capture.py         # Tests <a href="#user-content-source-reservation-capture.py">capture.py</a>
├── test_detect.py          # Tests <a href="#user-content-source-reservation-detect.py">detect.py</a>
├── test_hotkey.py          # Tests <a href="#user-content-source-reservation-hotkey.py">hotkey.py</a>
├── test_mover.py           # Tests <a href="#user-content-source-reservation-mover.py">mover.py</a>
├── test_power.py           # Tests <a href="#user-content-source-reservation-power.py">power.py</a>
├── test_runner.py          # Tests <a href="#user-content-source-reservation-runner.py">runner.py</a>
├── test_schedule.py        # Tests <a href="#user-content-source-reservation-schedule.py">schedule.py</a>
├── test_sender.py          # Tests <a href="#user-content-source-reservation-sender.py">sender.py</a>
├── test_several.py         # Tests <a href="#user-content-source-reservation-several.py">several.py</a>
├── test_space.py           # Tests <a href="#user-content-source-reservation-space.py">space.py</a>
└── test_watch.py           # Tests <a href="#user-content-source-reservation-watch.py">watch.py</a></pre>

</details>

<details>
<summary><b>recording</b>: recording picture and sound</summary>

<pre>tests/recording/
├── __init__.py              # Makes the folder a Python package
├── test_linux.py            # Recording on Linux: Wayland, X11 and the sound
├── test_recorder_choice.py  # Choosing the recorder and what to record
├── test_blackpart.py        # Tests <a href="#user-content-source-recording-blackpart.py">blackpart.py</a>
├── test_ffrecord.py         # Tests <a href="#user-content-source-recording-ffrecord.py">ffrecord.py</a>
├── test_ffseveral.py        # Tests <a href="#user-content-source-recording-ffseveral.py">ffseveral.py</a>
├── test_macmute.py          # Tests <a href="#user-content-source-recording-macmute.py">macmute.py</a>
├── test_programsound.py     # Tests <a href="#user-content-source-recording-programsound.py">programsound.py</a>
├── test_sckhelper.py        # Tests <a href="#user-content-source-recording-sckhelper.py">sckhelper.py</a>
├── test_sckrecord.py        # Tests <a href="#user-content-source-recording-sckrecord.py">sckrecord.py</a>
├── test_sckseveral.py       # Tests <a href="#user-content-source-recording-sckseveral.py">sckseveral.py</a>
├── test_sckshared.py        # Tests <a href="#user-content-source-recording-sckshared.py">sckshared.py</a>
├── test_severalwindows.py   # Tests <a href="#user-content-source-recording-severalwindows.py">severalwindows.py</a>
└── test_windowchoice.py     # Tests <a href="#user-content-source-recording-windowchoice.py">windowchoice.py</a></pre>

</details>

<details>
<summary><b>cropping</b>: cropping and resizing videos</summary>

<pre>tests/cropping/
├── __init__.py                   # Makes the folder a Python package
├── test_crop_after_recording.py  # Processing after a recording, and of videos chosen in the window
├── test_crop_control.py          # The progress of the processing, and cancelling it
├── test_crop.py                  # Tests <a href="#user-content-source-cropping-crop.py">crop.py</a>
├── test_cropdetect.py            # Tests <a href="#user-content-source-cropping-cropdetect.py">cropdetect.py</a>
└── test_cropselect.py            # Tests <a href="#user-content-source-cropping-cropselect.py">cropselect.py</a></pre>

</details>

<details>
<summary><b>discord</b>: notifications and the status bot</summary>

<pre>tests/discord/
├── __init__.py          # Makes the folder a Python package
├── test_credentials.py  # Tests <a href="#user-content-source-discord-credentials.py">credentials.py</a>
├── test_discord_bot.py  # Tests <a href="#user-content-source-discord-discord_bot.py">discord_bot.py</a>
├── test_keychain.py     # Tests <a href="#user-content-source-discord-keychain.py">keychain.py</a>
├── test_notify.py       # Tests <a href="#user-content-source-discord-notify.py">notify.py</a>
└── test_report.py       # Tests <a href="#user-content-source-discord-report.py">report.py</a></pre>

</details>

<details>
<summary><b>console</b>: terminal output and questions</summary>

<pre>tests/console/
├── __init__.py       # Makes the folder a Python package
├── test_launcher.py  # Tests <a href="#user-content-source-console-launcher.py">launcher.py</a>
└── test_links.py     # Tests <a href="#user-content-source-console-links.py">links.py</a></pre>

</details>

<details>
<summary><b>tests itself</b>: the shared setup and more</summary>

<pre>tests/
├── __init__.py          # Makes the folder a Python package
├── conftest.py          # The setup of all tests: a fake clock and more, and no way to reach Discord
├── test_connections.py  # recslot connects only to what the Privacy Policy names
├── test_config.py       # Tests <a href="#user-content-source-config.py">config.py</a>
├── test_home.py         # Tests <a href="#user-content-source-home.py">home.py</a>
├── test_i18n.py         # Tests <a href="#user-content-source-i18n.py">i18n.py</a>
├── test_processes.py    # Tests <a href="#user-content-source-processes.py">processes.py</a>
├── test_settings.py     # Tests <a href="#user-content-source-settings.py">settings.py</a>
├── test_state.py        # Tests <a href="#user-content-source-state.py">state.py</a>
└── test_tls.py          # Tests <a href="#user-content-source-tls.py">tls.py</a></pre>

</details>

<details>
<summary><b>project</b>: development scripts and packaging</summary>

<pre>tests/project/
├── __init__.py                    # Makes the folder a Python package
├── test_check_secrets.py          # The check that keeps secrets out of commits
├── test_check_test_docstrings.py  # The check that every test says what it tests
├── test_packaging.py              # The license pages of the installer, and the modules started by name
└── test_update_architecture.py    # The script that updates this page</pre>

</details>

<!-- end: tests -->

Source files without a test of their name are

- tested by another test (`gui/queue_view.py` by `tests/gui/test_app.py`), or
- not tested automatically, for example because they call the system directly (`recording/loopback.py`).

## Updating this page

- A commit updates the picture and the file trees with `scripts/update_architecture.py`.
- For a new file, write what it is for in `scripts/architecture.toml`.
- These changes belong in the same pull request as the code.
