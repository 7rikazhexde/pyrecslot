# Architecture

[日本語版](ARCHITECTURE.ja.md)

The folders in `src/pyrecslot`, and which one uses which. Arrows point to the used folder.

Click a folder in the picture to go to its files.

<!-- begin: picture -->

<p align="center" id="user-content-folders">
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/rest-1-en-dark.svg"><img align="absbottom" width="29.069%" alt="The folders of pyrecslot. gui and cli stand above and use the five others; reservation is in the middle of them." src="docs/assets/img/folders/rest-1-en-light.svg"></picture><a href="#user-content-source-gui"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/gui-en-dark.svg"><img align="absbottom" width="18.604%" alt="gui: the window of pyrecslot" src="docs/assets/img/folders/gui-en-light.svg"></picture></a><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/rest-2-en-dark.svg"><img align="absbottom" width="4.651%" alt="" src="docs/assets/img/folders/rest-2-en-light.svg"></picture><a href="#user-content-source-cli"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/cli-en-dark.svg"><img align="absbottom" width="18.604%" alt="cli: the pyrecslot command" src="docs/assets/img/folders/cli-en-light.svg"></picture></a><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/rest-3-en-dark.svg"><img align="absbottom" width="29.069%" alt="" src="docs/assets/img/folders/rest-3-en-light.svg"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/rest-4-en-dark.svg"><img align="top" width="100%" alt="" src="docs/assets/img/folders/rest-4-en-light.svg"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/rest-5-en-dark.svg"><img align="top" width="2.79%" alt="" src="docs/assets/img/folders/rest-5-en-light.svg"></picture><a href="#user-content-source-console"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/console-en-dark.svg"><img align="top" width="22.093%" alt="console: terminal output and questions" src="docs/assets/img/folders/console-en-light.svg"></picture></a><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/rest-6-en-dark.svg"><img align="top" width="12.906%" alt="" src="docs/assets/img/folders/rest-6-en-light.svg"></picture><a href="#user-content-source-reservation"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/reservation-en-dark.svg"><img align="top" width="24.418%" alt="reservation: a reservation: waiting, starting, stopping, moving the file" src="docs/assets/img/folders/reservation-en-light.svg"></picture></a><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/rest-7-en-dark.svg"><img align="top" width="12.906%" alt="" src="docs/assets/img/folders/rest-7-en-light.svg"></picture><a href="#user-content-source-discord"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/discord-en-dark.svg"><img align="top" width="22.093%" alt="discord: notifications and the status bot" src="docs/assets/img/folders/discord-en-light.svg"></picture></a><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/rest-8-en-dark.svg"><img align="top" width="2.79%" alt="" src="docs/assets/img/folders/rest-8-en-light.svg"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/rest-9-en-dark.svg"><img align="top" width="100%" alt="" src="docs/assets/img/folders/rest-9-en-light.svg"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/rest-10-en-dark.svg"><img align="top" width="2.79%" alt="" src="docs/assets/img/folders/rest-10-en-light.svg"></picture><a href="#user-content-source-recording"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/recording-en-dark.svg"><img align="top" width="25.581%" alt="recording: recording picture and sound" src="docs/assets/img/folders/recording-en-light.svg"></picture></a><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/rest-11-en-dark.svg"><img align="top" width="43.255%" alt="" src="docs/assets/img/folders/rest-11-en-light.svg"></picture><a href="#user-content-source-cropping"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/cropping-en-dark.svg"><img align="top" width="25.581%" alt="cropping: cropping and resizing videos" src="docs/assets/img/folders/cropping-en-light.svg"></picture></a><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/rest-12-en-dark.svg"><img align="top" width="2.79%" alt="" src="docs/assets/img/folders/rest-12-en-light.svg"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/rest-13-en-dark.svg"><img align="top" width="100%" alt="" src="docs/assets/img/folders/rest-13-en-light.svg"></picture>
</p>

<!-- end: picture -->

The files directly in `src/pyrecslot` and in `locales` are not in the picture, as almost every folder uses them.

## Source file structure

Click a file name to open the file.

<!-- begin: source -->

<details id="user-content-source-gui" open>
<summary><b>gui</b>:<a href="#user-content-folders" title="Back to the picture"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/back-dark.svg"><img align="absmiddle" height="20" alt="Back to the picture" src="docs/assets/img/folders/back-light.svg"></picture></a> the window of pyrecslot</summary>

<pre>src/pyrecslot/gui/
├── <a id="user-content-source-gui-__init__.py" href="src/pyrecslot/gui/__init__.py">__init__.py</a>         # Starts the window
├── <a id="user-content-source-gui-app.py" href="src/pyrecslot/gui/app.py">app.py</a>              # Builds the whole window: the form, the buttons, the log
├── <a id="user-content-source-gui-session.py" href="src/pyrecslot/gui/session.py">session.py</a>          # Checks the form and runs the reservation. Draws nothing itself
├── <a id="user-content-source-gui-reservations.py" href="src/pyrecslot/gui/reservations.py">reservations.py</a>     # Runs one or several reservations side by side and checks how their times overlap
├── <a id="user-content-source-gui-recorder_view.py" href="src/pyrecslot/gui/recorder_view.py">recorder_view.py</a>    # The part of the form that chooses the recorder and what to record
├── <a id="user-content-source-gui-clock_view.py" href="src/pyrecslot/gui/clock_view.py">clock_view.py</a>       # The card with the times and the countdown; several reservations are listed
├── <a id="user-content-source-gui-timecheck.py" href="src/pyrecslot/gui/timecheck.py">timecheck.py</a>        # Shows while you type whether a time or a duration is valid
├── <a id="user-content-source-gui-queue_view.py" href="src/pyrecslot/gui/queue_view.py">queue_view.py</a>       # The list of videos that are recorded, processed or finished
├── <a id="user-content-source-gui-cropselect_view.py" href="src/pyrecslot/gui/cropselect_view.py">cropselect_view.py</a>  # The dialog to draw the area to keep on a frame of the video
├── <a id="user-content-source-gui-window.py" href="src/pyrecslot/gui/window.py">window.py</a>           # Enlarges the window so that a dialog fits, then restores it
├── <a id="user-content-source-gui-update.py" href="src/pyrecslot/gui/update.py">update.py</a>           # Looks for a newer version on GitHub
├── <a id="user-content-source-gui-versions.py" href="src/pyrecslot/gui/versions.py">versions.py</a>         # Lists the versions to paste into a bug report
├── <a id="user-content-source-gui-taskbar.py" href="src/pyrecslot/gui/taskbar.py">taskbar.py</a>          # Shows the name and icon of pyrecslot in the taskbar (Windows only)
├── <a id="user-content-source-gui-macapp.py" href="src/pyrecslot/gui/macapp.py">macapp.py</a>           # Shows the name and icon of pyrecslot in the Dock and the menu bar (macOS only)
├── <a id="user-content-source-gui-macinstall.py" href="src/pyrecslot/gui/macinstall.py">macinstall.py</a>       # Puts an app that opens the window into the Applications folder (macOS only)
├── <a id="user-content-source-gui-macpicker.py" href="src/pyrecslot/gui/macpicker.py">macpicker.py</a>        # The dialogs to choose a folder or a video (macOS only)
├── <a id="user-content-source-gui-linuxpicker.py" href="src/pyrecslot/gui/linuxpicker.py">linuxpicker.py</a>      # The dialogs to choose a folder or a video (Linux only)
└── assets/
    ├── <a id="user-content-source-gui-assets-pyrecslot.ico" href="src/pyrecslot/gui/assets/pyrecslot.ico">pyrecslot.ico</a>   # The icon (Windows only)
    ├── <a id="user-content-source-gui-assets-pyrecslot.icns" href="src/pyrecslot/gui/assets/pyrecslot.icns">pyrecslot.icns</a>  # The icon (macOS only)
    └── <a id="user-content-source-gui-assets-pyrecslot.png" href="src/pyrecslot/gui/assets/pyrecslot.png">pyrecslot.png</a>   # The icon as a PNG. pyrecslot itself does not use it</pre>

</details>

<details id="user-content-source-cli" open>
<summary><b>cli</b>:<a href="#user-content-folders" title="Back to the picture"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/back-dark.svg"><img align="absmiddle" height="20" alt="Back to the picture" src="docs/assets/img/folders/back-light.svg"></picture></a> the pyrecslot command</summary>

<pre>src/pyrecslot/cli/
├── <a id="user-content-source-cli-__init__.py" href="src/pyrecslot/cli/__init__.py">__init__.py</a>  # Starts the pyrecslot command
├── <a id="user-content-source-cli-app.py" href="src/pyrecslot/cli/app.py">app.py</a>       # All commands and their options: run, stop, crop and others
├── <a id="user-content-source-cli-helptext.py" href="src/pyrecslot/cli/helptext.py">helptext.py</a>  # Prints the help so that Japanese lines break correctly
└── <a id="user-content-source-cli-picker.py" href="src/pyrecslot/cli/picker.py">picker.py</a>    # Chooses the window to record from a list in the terminal</pre>

</details>

<details id="user-content-source-reservation" open>
<summary><b>reservation</b>:<a href="#user-content-folders" title="Back to the picture"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/back-dark.svg"><img align="absmiddle" height="20" alt="Back to the picture" src="docs/assets/img/folders/back-light.svg"></picture></a> a reservation: waiting, starting, stopping, moving the file</summary>

<pre>src/pyrecslot/reservation/
├── <a id="user-content-source-reservation-__init__.py" href="src/pyrecslot/reservation/__init__.py">__init__.py</a>    # Makes the folder a Python package
├── <a id="user-content-source-reservation-runner.py" href="src/pyrecslot/reservation/runner.py">runner.py</a>      # The reservation itself: waits, starts and stops the recording, then processes it
├── <a id="user-content-source-reservation-schedule.py" href="src/pyrecslot/reservation/schedule.py">schedule.py</a>    # Reads "21:00" or "1h30m" and works out the start and the end
├── <a id="user-content-source-reservation-detect.py" href="src/pyrecslot/reservation/detect.py">detect.py</a>      # Tells from growing video files whether a recording is running
├── <a id="user-content-source-reservation-watch.py" href="src/pyrecslot/reservation/watch.py">watch.py</a>       # Notices when a recording stops too early
├── <a id="user-content-source-reservation-mover.py" href="src/pyrecslot/reservation/mover.py">mover.py</a>       # Finds the finished recording and moves it to its folder
├── <a id="user-content-source-reservation-space.py" href="src/pyrecslot/reservation/space.py">space.py</a>       # Works out whether the disk has room for the recording
├── <a id="user-content-source-reservation-several.py" href="src/pyrecslot/reservation/several.py">several.py</a>     # Shares the state, the stop request and the needed disk space between reservations
├── <a id="user-content-source-reservation-power.py" href="src/pyrecslot/reservation/power.py">power.py</a>       # Keeps the computer awake during a reservation
├── <a id="user-content-source-reservation-hotkey.py" href="src/pyrecslot/reservation/hotkey.py">hotkey.py</a>      # Turns text such as "alt+f9" into the keys to send
├── <a id="user-content-source-reservation-sender.py" href="src/pyrecslot/reservation/sender.py">sender.py</a>      # Sends the keys that start and stop NVIDIA App (Windows only)
├── <a id="user-content-source-reservation-foreground.py" href="src/pyrecslot/reservation/foreground.py">foreground.py</a>  # Checks before sending whether the front window refuses key input (Windows only)
├── <a id="user-content-source-reservation-capture.py" href="src/pyrecslot/reservation/capture.py">capture.py</a>     # Reads from the settings of NVIDIA App where it saves recordings (Windows only)
└── <a id="user-content-source-reservation-holders.py" href="src/pyrecslot/reservation/holders.py">holders.py</a>     # Finds which program has a video file open (Windows only)</pre>

</details>

<details id="user-content-source-recording" open>
<summary><b>recording</b>:<a href="#user-content-folders" title="Back to the picture"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/back-dark.svg"><img align="absmiddle" height="20" alt="Back to the picture" src="docs/assets/img/folders/back-light.svg"></picture></a> recording picture and sound</summary>

<pre>src/pyrecslot/recording/
├── <a id="user-content-source-recording-__init__.py" href="src/pyrecslot/recording/__init__.py">__init__.py</a>        # Makes the folder a Python package
├── <a id="user-content-source-recording-windowchoice.py" href="src/pyrecslot/recording/windowchoice.py">windowchoice.py</a>    # Finds the window to record by a part of its title or its number
├── <a id="user-content-source-recording-captureerror.py" href="src/pyrecslot/recording/captureerror.py">captureerror.py</a>    # The error that says why nothing can be recorded
├── <a id="user-content-source-recording-blackpart.py" href="src/pyrecslot/recording/blackpart.py">blackpart.py</a>       # Finds a large black area, a sign that a protected video was recorded black
├── <a id="user-content-source-recording-ffrecord.py" href="src/pyrecslot/recording/ffrecord.py">ffrecord.py</a>        # Records with ffmpeg into an MP4. macOS uses its options too
├── <a id="user-content-source-recording-childjob.py" href="src/pyrecslot/recording/childjob.py">childjob.py</a>        # Ends ffmpeg together with pyrecslot when pyrecslot is killed (Windows and Linux only)
├── <a id="user-content-source-recording-screens.py" href="src/pyrecslot/recording/screens.py">screens.py</a>         # Lists the windows and displays of Windows. The data types are the same on all systems
├── <a id="user-content-source-recording-loopback.py" href="src/pyrecslot/recording/loopback.py">loopback.py</a>        # Takes the sound that the PC plays (Windows only)
├── <a id="user-content-source-recording-sckrecord.py" href="src/pyrecslot/recording/sckrecord.py">sckrecord.py</a>       # Runs a recording with ScreenCaptureKit, the recorder of the system (macOS only)
├── <a id="user-content-source-recording-severalwindows.py" href="src/pyrecslot/recording/severalwindows.py">severalwindows.py</a>  # Records several windows at the same time; one that ends does not end the others. The same for every recorder
├── <a id="user-content-source-recording-sckseveral.py" href="src/pyrecslot/recording/sckseveral.py">sckseveral.py</a>      # Records several windows with ScreenCaptureKit (macOS only)
├── <a id="user-content-source-recording-ffseveral.py" href="src/pyrecslot/recording/ffseveral.py">ffseveral.py</a>       # Records several windows with an ffmpeg for each (Windows and Linux only)
├── <a id="user-content-source-recording-sckshared.py" href="src/pyrecslot/recording/sckshared.py">sckshared.py</a>       # Shares the recording process and the mute between reservations (macOS only)
├── <a id="user-content-source-recording-sck.py" href="src/pyrecslot/recording/sck.py">sck.py</a>             # Makes the calls to ScreenCaptureKit (macOS only)
├── <a id="user-content-source-recording-sckhelper.py" href="src/pyrecslot/recording/sckhelper.py">sckhelper.py</a>       # Runs ScreenCaptureKit in a process of its own, so that it keeps answering (macOS only)
├── <a id="user-content-source-recording-macmute.py" href="src/pyrecslot/recording/macmute.py">macmute.py</a>         # Mutes the speakers during a recording and restores them afterwards (macOS only)
├── <a id="user-content-source-recording-waylandrecord.py" href="src/pyrecslot/recording/waylandrecord.py">waylandrecord.py</a>   # Records a Wayland desktop (Linux only)
├── <a id="user-content-source-recording-portal.py" href="src/pyrecslot/recording/portal.py">portal.py</a>          # Asks the desktop to let pyrecslot record on Wayland, and to stay awake (Linux only)
├── <a id="user-content-source-recording-x11record.py" href="src/pyrecslot/recording/x11record.py">x11record.py</a>       # Records an X11 desktop (Linux only)
├── <a id="user-content-source-recording-x11.py" href="src/pyrecslot/recording/x11.py">x11.py</a>             # Lists the windows and displays of an X11 desktop (Linux only)
├── <a id="user-content-source-recording-pulse.py" href="src/pyrecslot/recording/pulse.py">pulse.py</a>           # Takes the sound that the PC plays (Linux only)
└── <a id="user-content-source-recording-programsound.py" href="src/pyrecslot/recording/programsound.py">programsound.py</a>    # Takes the sound of the program of the recorded window from PipeWire (Linux only)</pre>

</details>

<details id="user-content-source-cropping" open>
<summary><b>cropping</b>:<a href="#user-content-folders" title="Back to the picture"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/back-dark.svg"><img align="absmiddle" height="20" alt="Back to the picture" src="docs/assets/img/folders/back-light.svg"></picture></a> cropping and resizing videos</summary>

<pre>src/pyrecslot/cropping/
├── <a id="user-content-source-cropping-__init__.py" href="src/pyrecslot/cropping/__init__.py">__init__.py</a>    # Makes the folder a Python package
├── <a id="user-content-source-cropping-crop.py" href="src/pyrecslot/cropping/crop.py">crop.py</a>        # Crops and resizes with ffmpeg, one queued video after another
├── <a id="user-content-source-cropping-cropdetect.py" href="src/pyrecslot/cropping/cropdetect.py">cropdetect.py</a>  # Finds the area to keep by looking for the part that moves
└── <a id="user-content-source-cropping-cropselect.py" href="src/pyrecslot/cropping/cropselect.py">cropselect.py</a>  # Takes the frames and does the geometry for choosing the area by hand</pre>

</details>

<details id="user-content-source-discord" open>
<summary><b>discord</b>:<a href="#user-content-folders" title="Back to the picture"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/back-dark.svg"><img align="absmiddle" height="20" alt="Back to the picture" src="docs/assets/img/folders/back-light.svg"></picture></a> notifications and the status bot</summary>

<pre>src/pyrecslot/discord/
├── <a id="user-content-source-discord-__init__.py" href="src/pyrecslot/discord/__init__.py">__init__.py</a>     # Makes the folder a Python package
├── <a id="user-content-source-discord-notify.py" href="src/pyrecslot/discord/notify.py">notify.py</a>       # Tells Discord about the start, the end, warnings and errors
├── <a id="user-content-source-discord-discord_bot.py" href="src/pyrecslot/discord/discord_bot.py">discord_bot.py</a>  # The bot that answers /status in Discord
├── <a id="user-content-source-discord-report.py" href="src/pyrecslot/discord/report.py">report.py</a>       # Writes the state of pyrecslot that the bot sends
├── <a id="user-content-source-discord-credentials.py" href="src/pyrecslot/discord/credentials.py">credentials.py</a>  # Keeps the Discord secrets in the Credential Manager (Windows only)
└── <a id="user-content-source-discord-keychain.py" href="src/pyrecslot/discord/keychain.py">keychain.py</a>     # Keeps the Discord secrets in the keychain (macOS only)</pre>

</details>

<details id="user-content-source-console" open>
<summary><b>console</b>:<a href="#user-content-folders" title="Back to the picture"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/img/folders/back-dark.svg"><img align="absmiddle" height="20" alt="Back to the picture" src="docs/assets/img/folders/back-light.svg"></picture></a> terminal output and questions</summary>

<pre>src/pyrecslot/console/
├── <a id="user-content-source-console-__init__.py" href="src/pyrecslot/console/__init__.py">__init__.py</a>  # Makes the folder a Python package
├── <a id="user-content-source-console-log.py" href="src/pyrecslot/console/log.py">log.py</a>       # Writes what happens to the terminal and the log file
├── <a id="user-content-source-console-prompt.py" href="src/pyrecslot/console/prompt.py">prompt.py</a>    # Asks yes or no, and waits for an answer for a limited time
├── <a id="user-content-source-console-links.py" href="src/pyrecslot/console/links.py">links.py</a>     # Turns the paths of saved videos into links
├── <a id="user-content-source-console-launcher.py" href="src/pyrecslot/console/launcher.py">launcher.py</a>  # Makes the files that show a video in its folder on a click (Windows and macOS only)
└── <a id="user-content-source-console-terminal.py" href="src/pyrecslot/console/terminal.py">terminal.py</a>  # Finds out whether the terminal can place text anywhere</pre>

</details>

<details open>
<summary><b>src/pyrecslot itself</b>: settings, language and what else all parts use</summary>

<pre>src/pyrecslot/
├── <a id="user-content-source-__init__.py" href="src/pyrecslot/__init__.py">__init__.py</a>   # The version of pyrecslot
├── <a id="user-content-source-__main__.py" href="src/pyrecslot/__main__.py">__main__.py</a>   # Starts pyrecslot for python -m pyrecslot
├── <a id="user-content-source-config.py" href="src/pyrecslot/config.py">config.py</a>     # Reads config.toml and checks its values
├── <a id="user-content-source-settings.py" href="src/pyrecslot/settings.py">settings.py</a>   # Saves the settings changed in the window to config.toml
├── <a id="user-content-source-state.py" href="src/pyrecslot/state.py">state.py</a>      # Stores the state of the running reservation for stop and status
├── <a id="user-content-source-i18n.py" href="src/pyrecslot/i18n.py">i18n.py</a>       # Switches between Japanese and English messages
├── <a id="user-content-source-home.py" href="src/pyrecslot/home.py">home.py</a>       # Hides the home folder, which holds the user name, in printed paths
├── <a id="user-content-source-clock.py" href="src/pyrecslot/clock.py">clock.py</a>      # The time and the waiting. Tests replace it with a fake clock
├── <a id="user-content-source-processes.py" href="src/pyrecslot/processes.py">processes.py</a>  # Finds which program started which, such as the terminal that started pyrecslot
├── <a id="user-content-source-tls.py" href="src/pyrecslot/tls.py">tls.py</a>        # The settings for HTTPS, which avoid a crash together with some antivirus software
└── <a id="user-content-source-reveal.py" href="src/pyrecslot/reveal.py">reveal.py</a>     # Started by a link, opens Explorer with the video selected (Windows only)</pre>

</details>

<details open>
<summary><b>locales</b>: the messages in both languages</summary>

<pre>src/pyrecslot/locales/
├── <a id="user-content-source-locales-__init__.py" href="src/pyrecslot/locales/__init__.py">__init__.py</a>  # Makes the folder a Python package
├── <a id="user-content-source-locales-ja.toml" href="src/pyrecslot/locales/ja.toml">ja.toml</a>      # The Japanese messages
└── <a id="user-content-source-locales-en.toml" href="src/pyrecslot/locales/en.toml">en.toml</a>      # The English messages</pre>

</details>

<!-- end: source -->

## Test file structure

Most tests have the folder and file name of the source file they test.

For example, `tests/cropping/test_crop.py` tests `cropping/crop.py`.

Click a file name on the left to open it.

Click a file name on the right to go to its line in the source file structure.

<!-- begin: tests -->

<details>
<summary><b>gui</b>: the window of pyrecslot</summary>

<pre>tests/gui/
├── <a href="tests/gui/__init__.py">__init__.py</a>                  # Makes the folder a Python package
├── <a href="tests/gui/test_reservations_ffmpeg.py">test_reservations_ffmpeg.py</a>  # Several reservations at overlapping times with ffmpeg on Windows
├── <a href="tests/gui/test_options.py">test_options.py</a>              # The options of pyrecslot-gui and the warning about a mistake
├── <a href="tests/gui/test_app.py">test_app.py</a>                  # Tests <a href="#user-content-source-gui-app.py">app.py</a>
├── <a href="tests/gui/test_cropselect_view.py">test_cropselect_view.py</a>      # Tests <a href="#user-content-source-gui-cropselect_view.py">cropselect_view.py</a>
├── <a href="tests/gui/test_macapp.py">test_macapp.py</a>               # Tests <a href="#user-content-source-gui-macapp.py">macapp.py</a>
├── <a href="tests/gui/test_macinstall.py">test_macinstall.py</a>           # Tests <a href="#user-content-source-gui-macinstall.py">macinstall.py</a>
├── <a href="tests/gui/test_macpicker.py">test_macpicker.py</a>            # Tests <a href="#user-content-source-gui-macpicker.py">macpicker.py</a>
├── <a href="tests/gui/test_reservations.py">test_reservations.py</a>         # Tests <a href="#user-content-source-gui-reservations.py">reservations.py</a>
├── <a href="tests/gui/test_session.py">test_session.py</a>              # Tests <a href="#user-content-source-gui-session.py">session.py</a>
├── <a href="tests/gui/test_taskbar.py">test_taskbar.py</a>              # Tests <a href="#user-content-source-gui-taskbar.py">taskbar.py</a>
├── <a href="tests/gui/test_timecheck.py">test_timecheck.py</a>            # Tests <a href="#user-content-source-gui-timecheck.py">timecheck.py</a>
├── <a href="tests/gui/test_update.py">test_update.py</a>               # Tests <a href="#user-content-source-gui-update.py">update.py</a>
├── <a href="tests/gui/test_versions.py">test_versions.py</a>             # Tests <a href="#user-content-source-gui-versions.py">versions.py</a>
└── <a href="tests/gui/test_window.py">test_window.py</a>               # Tests <a href="#user-content-source-gui-window.py">window.py</a></pre>

</details>

<details>
<summary><b>cli</b>: the pyrecslot command</summary>

<pre>tests/cli/
├── <a href="tests/cli/__init__.py">__init__.py</a>       # Makes the folder a Python package
├── <a href="tests/cli/test_show.py">test_show.py</a>      # pyrecslot show, which opens the folder of the last finished video
├── <a href="tests/cli/test_app.py">test_app.py</a>       # Tests <a href="#user-content-source-cli-app.py">app.py</a>
├── <a href="tests/cli/test_helptext.py">test_helptext.py</a>  # Tests <a href="#user-content-source-cli-helptext.py">helptext.py</a>
└── <a href="tests/cli/test_picker.py">test_picker.py</a>    # Tests <a href="#user-content-source-cli-picker.py">picker.py</a></pre>

</details>

<details>
<summary><b>reservation</b>: a reservation: waiting, starting, stopping, moving the file</summary>

<pre>tests/reservation/
├── <a href="tests/reservation/__init__.py">__init__.py</a>             # Makes the folder a Python package
├── <a href="tests/reservation/test_runner_direct.py">test_runner_direct.py</a>   # A reservation that pyrecslot records itself, without NVIDIA App
├── <a href="tests/reservation/test_runner_several.py">test_runner_several.py</a>  # A reservation that runs next to others
├── <a href="tests/reservation/test_capture.py">test_capture.py</a>         # Tests <a href="#user-content-source-reservation-capture.py">capture.py</a>
├── <a href="tests/reservation/test_detect.py">test_detect.py</a>          # Tests <a href="#user-content-source-reservation-detect.py">detect.py</a>
├── <a href="tests/reservation/test_hotkey.py">test_hotkey.py</a>          # Tests <a href="#user-content-source-reservation-hotkey.py">hotkey.py</a>
├── <a href="tests/reservation/test_mover.py">test_mover.py</a>           # Tests <a href="#user-content-source-reservation-mover.py">mover.py</a>
├── <a href="tests/reservation/test_power.py">test_power.py</a>           # Tests <a href="#user-content-source-reservation-power.py">power.py</a>
├── <a href="tests/reservation/test_runner.py">test_runner.py</a>          # Tests <a href="#user-content-source-reservation-runner.py">runner.py</a>
├── <a href="tests/reservation/test_schedule.py">test_schedule.py</a>        # Tests <a href="#user-content-source-reservation-schedule.py">schedule.py</a>
├── <a href="tests/reservation/test_sender.py">test_sender.py</a>          # Tests <a href="#user-content-source-reservation-sender.py">sender.py</a>
├── <a href="tests/reservation/test_several.py">test_several.py</a>         # Tests <a href="#user-content-source-reservation-several.py">several.py</a>
├── <a href="tests/reservation/test_space.py">test_space.py</a>           # Tests <a href="#user-content-source-reservation-space.py">space.py</a>
└── <a href="tests/reservation/test_watch.py">test_watch.py</a>           # Tests <a href="#user-content-source-reservation-watch.py">watch.py</a></pre>

</details>

<details>
<summary><b>recording</b>: recording picture and sound</summary>

<pre>tests/recording/
├── <a href="tests/recording/__init__.py">__init__.py</a>              # Makes the folder a Python package
├── <a href="tests/recording/test_linux.py">test_linux.py</a>            # Recording on Linux: Wayland, X11 and the sound
├── <a href="tests/recording/test_recorder_choice.py">test_recorder_choice.py</a>  # Choosing the recorder and what to record
├── <a href="tests/recording/test_blackpart.py">test_blackpart.py</a>        # Tests <a href="#user-content-source-recording-blackpart.py">blackpart.py</a>
├── <a href="tests/recording/test_ffrecord.py">test_ffrecord.py</a>         # Tests <a href="#user-content-source-recording-ffrecord.py">ffrecord.py</a>
├── <a href="tests/recording/test_ffseveral.py">test_ffseveral.py</a>        # Tests <a href="#user-content-source-recording-ffseveral.py">ffseveral.py</a>
├── <a href="tests/recording/test_macmute.py">test_macmute.py</a>          # Tests <a href="#user-content-source-recording-macmute.py">macmute.py</a>
├── <a href="tests/recording/test_programsound.py">test_programsound.py</a>     # Tests <a href="#user-content-source-recording-programsound.py">programsound.py</a>
├── <a href="tests/recording/test_sckhelper.py">test_sckhelper.py</a>        # Tests <a href="#user-content-source-recording-sckhelper.py">sckhelper.py</a>
├── <a href="tests/recording/test_sckrecord.py">test_sckrecord.py</a>        # Tests <a href="#user-content-source-recording-sckrecord.py">sckrecord.py</a>
├── <a href="tests/recording/test_sckseveral.py">test_sckseveral.py</a>       # Tests <a href="#user-content-source-recording-sckseveral.py">sckseveral.py</a>
├── <a href="tests/recording/test_sckshared.py">test_sckshared.py</a>        # Tests <a href="#user-content-source-recording-sckshared.py">sckshared.py</a>
├── <a href="tests/recording/test_severalwindows.py">test_severalwindows.py</a>   # Tests <a href="#user-content-source-recording-severalwindows.py">severalwindows.py</a>
└── <a href="tests/recording/test_windowchoice.py">test_windowchoice.py</a>     # Tests <a href="#user-content-source-recording-windowchoice.py">windowchoice.py</a></pre>

</details>

<details>
<summary><b>cropping</b>: cropping and resizing videos</summary>

<pre>tests/cropping/
├── <a href="tests/cropping/__init__.py">__init__.py</a>                   # Makes the folder a Python package
├── <a href="tests/cropping/test_crop_after_recording.py">test_crop_after_recording.py</a>  # Processing after a recording, and of videos chosen in the window
├── <a href="tests/cropping/test_crop_control.py">test_crop_control.py</a>          # The progress of the processing, and cancelling it
├── <a href="tests/cropping/test_crop.py">test_crop.py</a>                  # Tests <a href="#user-content-source-cropping-crop.py">crop.py</a>
├── <a href="tests/cropping/test_cropdetect.py">test_cropdetect.py</a>            # Tests <a href="#user-content-source-cropping-cropdetect.py">cropdetect.py</a>
└── <a href="tests/cropping/test_cropselect.py">test_cropselect.py</a>            # Tests <a href="#user-content-source-cropping-cropselect.py">cropselect.py</a></pre>

</details>

<details>
<summary><b>discord</b>: notifications and the status bot</summary>

<pre>tests/discord/
├── <a href="tests/discord/__init__.py">__init__.py</a>          # Makes the folder a Python package
├── <a href="tests/discord/test_credentials.py">test_credentials.py</a>  # Tests <a href="#user-content-source-discord-credentials.py">credentials.py</a>
├── <a href="tests/discord/test_discord_bot.py">test_discord_bot.py</a>  # Tests <a href="#user-content-source-discord-discord_bot.py">discord_bot.py</a>
├── <a href="tests/discord/test_keychain.py">test_keychain.py</a>     # Tests <a href="#user-content-source-discord-keychain.py">keychain.py</a>
├── <a href="tests/discord/test_notify.py">test_notify.py</a>       # Tests <a href="#user-content-source-discord-notify.py">notify.py</a>
└── <a href="tests/discord/test_report.py">test_report.py</a>       # Tests <a href="#user-content-source-discord-report.py">report.py</a></pre>

</details>

<details>
<summary><b>console</b>: terminal output and questions</summary>

<pre>tests/console/
├── <a href="tests/console/__init__.py">__init__.py</a>       # Makes the folder a Python package
├── <a href="tests/console/test_launcher.py">test_launcher.py</a>  # Tests <a href="#user-content-source-console-launcher.py">launcher.py</a>
└── <a href="tests/console/test_links.py">test_links.py</a>     # Tests <a href="#user-content-source-console-links.py">links.py</a></pre>

</details>

<details>
<summary><b>tests itself</b>: the shared setup and more</summary>

<pre>tests/
├── <a href="tests/__init__.py">__init__.py</a>          # Makes the folder a Python package
├── <a href="tests/conftest.py">conftest.py</a>          # The setup of all tests: a fake clock and more, and no way to reach Discord
├── <a href="tests/test_connections.py">test_connections.py</a>  # pyrecslot connects only to what the Privacy Policy names
├── <a href="tests/test_config.py">test_config.py</a>       # Tests <a href="#user-content-source-config.py">config.py</a>
├── <a href="tests/test_home.py">test_home.py</a>         # Tests <a href="#user-content-source-home.py">home.py</a>
├── <a href="tests/test_i18n.py">test_i18n.py</a>         # Tests <a href="#user-content-source-i18n.py">i18n.py</a>
├── <a href="tests/test_processes.py">test_processes.py</a>    # Tests <a href="#user-content-source-processes.py">processes.py</a>
├── <a href="tests/test_settings.py">test_settings.py</a>     # Tests <a href="#user-content-source-settings.py">settings.py</a>
├── <a href="tests/test_state.py">test_state.py</a>        # Tests <a href="#user-content-source-state.py">state.py</a>
└── <a href="tests/test_tls.py">test_tls.py</a>          # Tests <a href="#user-content-source-tls.py">tls.py</a></pre>

</details>

<details>
<summary><b>project</b>: development scripts and packaging</summary>

<pre>tests/project/
├── <a href="tests/project/__init__.py">__init__.py</a>                    # Makes the folder a Python package
├── <a href="tests/project/test_check_secrets.py">test_check_secrets.py</a>          # The check that keeps secrets out of commits
├── <a href="tests/project/test_check_test_docstrings.py">test_check_test_docstrings.py</a>  # The check that every test says what it tests
├── <a href="tests/project/test_check_writing.py">test_check_writing.py</a>          # The check of the format of commit messages and issues
├── <a href="tests/project/test_packaging.py">test_packaging.py</a>              # The license pages of the installer, and the modules started by name
├── <a href="tests/project/test_pypi_readme.py">test_pypi_readme.py</a>            # The script that turns the README into the project page of PyPI
└── <a href="tests/project/test_update_architecture.py">test_update_architecture.py</a>    # The script that updates this page</pre>

</details>

<!-- end: tests -->

Source files without a test of their name are

- tested by another test (`gui/queue_view.py` by `tests/gui/test_app.py`), or
- not tested automatically, for example because they call the system directly (`recording/loopback.py`).

## Updating this page

- A commit updates the picture and the file trees with `scripts/update_architecture.py`.
- For a new file, write what it is for in `scripts/architecture.toml`.
- These changes belong in the same pull request as the code.
