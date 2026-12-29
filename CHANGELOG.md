# [v0.14.0](https://github.com/7rikazhexde/recslot/compare/v0.13.0...v0.14.0) (2026-12-29)

## ⚠️ Before the update (macOS, from 0.11.0 or earlier)

Update recslot only while no reservation is waiting. A reservation that an earlier version has started cannot find the program that records after the update.

## 🌟 Highlights

- **Open the folders from the log:** in the log of the window, the paths of videos, folders and the config file are now links, also in warnings and errors. A click shows the file in its folder; the file itself is never opened. See [The GUI log](https://7rikazhexde.github.io/recslot/gui/log/).
- **An early warning when nothing is recorded (macOS):** if the file of a window recording is still empty about 5 seconds after the start, recslot says so in the window, in the log and, if it is set up, on Discord. A protected video can be the reason; it cannot be recorded. See [The file of a recording is empty](https://7rikazhexde.github.io/recslot/reference/troubleshooting/#the-file-of-a-recording-is-empty).
- **A running recording is no longer missed (Windows):** a stop, a status check or a new reservation could, in rare cases, fail to notice a recording that was running. This is fixed.
- **The right number of windows from the start:** with several windows, `/status` on Discord could answer "0 / 2" just after the start. It now gives the right number at once.

## ✨ New Features

- ✨ [`8014d7c`](https://github.com/7rikazhexde/recslot/commit/8014d7c621dd817598d3e53f60e1585a4f2c29a5) Make every path in the GUI log clickable

## 🐛 Bug Fixes

- 🐛 [`a3cb89c`](https://github.com/7rikazhexde/recslot/commit/a3cb89c4912d4c1ad89940d65a6adb2e1f47bd70) Warn when a macOS recording file stays empty after the start
- 🐛 [`b43b0b2`](https://github.com/7rikazhexde/recslot/commit/b43b0b26b598cc75ac52a3b05a43f517024e8aec) Retry reading the state file and write window counts atomically

## 📝 Documentation

- 📝 [`925d802`](https://github.com/7rikazhexde/recslot/commit/925d802823335ebd2f54982b9e30a9ea439c7c6b) Add 0.13.0 release notes to CHANGELOG
- 📝 [`c91394b`](https://github.com/7rikazhexde/recslot/commit/c91394b8c0ed28a22e282d9a058162e0f3707ed6) Add update instructions to each install section
- 📝 [`69daa33`](https://github.com/7rikazhexde/recslot/commit/69daa33e9cacdbad24c9f1a85fe6ee7151af4d49) Link the test files in ARCHITECTURE.md
- 📝 [`e76faf6`](https://github.com/7rikazhexde/recslot/commit/e76faf629b642c7a7eaaf4b41f80e0d0269ef4a0) Link the folder diagram and the file trees in ARCHITECTURE.md

## ✅ Tests

- ✅ [`3852d77`](https://github.com/7rikazhexde/recslot/commit/3852d77eb96330ce0fafb2239d853a0359073795) Freeze the test clock until the recordings start

## ⬆️ Dependency Upgrades

- ⬆️ [`a7baedf`](https://github.com/7rikazhexde/recslot/commit/a7baedf1bbae6d19ccbfc63d16df933f40eb844d) Bump the docs group in /docs with 3 updates

# [v0.13.0](https://github.com/7rikazhexde/recslot/compare/v0.12.0...v0.13.0) (2026-12-29)

## ⚠️ Before the update (macOS, from 0.11.0 or earlier)

Update recslot only while no reservation is waiting. A reservation that an earlier version has started cannot find the program that records after the update.

## 🌟 Highlights

- **Record several windows at the same time:** with ffmpeg on Windows, on macOS and on Linux, recslot records up to four windows at once, each into a video of its own. In the window, choose them in one reservation, or add reservations with times of their own. In the CLI, repeat `--window`. With NVIDIA App on Windows, there is still one recording at a time. See [Record several windows](https://7rikazhexde.github.io/recslot/gui/several-recordings/).
- **The sound of the recorded window only (Linux):** a recording of a window now has the sound of its app, not that of the whole PC. On Wayland, choose the app under "Sound of the window", or with `--sound-app` in the CLI.
- **No user name in the path fields:** "Move to" and "Videos to process" show the home folder as `%USERPROFILE%` on Windows and `$HOME` on macOS and Linux, as "Recording folder" does.
- **Clearer name for the status check:** the settings now call it "Status check (/status command)".

## ✨ New Features

- ✨ [`7f1d884`](https://github.com/7rikazhexde/recslot/commit/7f1d884554ccc817e9604ae821c6fa7080ec5237) Record up to four windows simultaneously on macOS
- ✨ [`2428dfc`](https://github.com/7rikazhexde/recslot/commit/2428dfc546df816c0a9f29a77ae44241cab08569) Record up to four windows simultaneously on Windows
- ✨ [`dc6fc46`](https://github.com/7rikazhexde/recslot/commit/dc6fc46c3e9094f1e43bd0b8c54176a0a4fe1feb) Record up to four windows simultaneously on Linux

## 🔒 Security and Privacy

- 🔒 [`04cc614`](https://github.com/7rikazhexde/recslot/commit/04cc6146d6980592545a6c0f30cafcc4d4db71b0) Show the home folder as a variable in the path fields of the GUI

## 💬 Texts

- 💬 [`c213c3c`](https://github.com/7rikazhexde/recslot/commit/c213c3c868eacc9e901fafde502b84b2050cb123) Rename the /status setting to "Status check"

## 📝 Documentation

- 📝 [`65ccd89`](https://github.com/7rikazhexde/recslot/commit/65ccd8949e54ddbc7f13f4960590bf7116ce3e28) Clarify the Privacy Policy section heading
- 📝 [`7f266ba`](https://github.com/7rikazhexde/recslot/commit/7f266ba7651902e76283228e809677a54aa3a1e7) Add 0.12.0 release notes to CHANGELOG
- 📝 [`642af60`](https://github.com/7rikazhexde/recslot/commit/642af600bee01b48e39db8e1e591013669d06006) Derive the Privacy Policy date from Git
- 📝 [`ea2ad05`](https://github.com/7rikazhexde/recslot/commit/ea2ad05d83464c3d73d315869c05940869a67f9e) Show the last updated date from Git on every docs page

## 🍱 Assets

- 🍱 [`f099771`](https://github.com/7rikazhexde/recslot/commit/f099771819019405ffc3b6737888e59ec0cd87c3) Align screenshots and videos across Windows, macOS and Ubuntu

## ✅ Tests

- ✅ [`ed116ef`](https://github.com/7rikazhexde/recslot/commit/ed116efaaaa566b0b7b651884be049bec4de3715) Extend the end time in the multi-thread reservation test

## 👷 CI

- 👷 [`344b8fc`](https://github.com/7rikazhexde/recslot/commit/344b8fc773ccd8995c06a5d2760fc8a7326bf8e0) Block personal data in commits and pull requests

# [v0.12.0](https://github.com/7rikazhexde/recslot/compare/v0.11.2...v0.12.0) (2026-12-28)

## ⚠️ Before the update (macOS, from 0.11.0 or earlier)

Update recslot only while no reservation is waiting. A reservation that an earlier version has started cannot find the program that records after the update.

## 🌟 Highlights

- **Open recslot from Applications (macOS):** run `recslot app install` once, and recslot opens from the Applications folder and Spotlight, without the terminal. macOS asks for the permission to record the screen again, because it is separate from that of the terminal. `recslot app uninstall` removes the app.
- **Empty a path with one click:** in the window, "Recording folder", "Move to" and "Videos to process" show an × while they hold a path. While "Recording folder" is empty, a line below it says where recordings are saved.

## ✨ New Features

- ✨ [`473903a`](https://github.com/7rikazhexde/recslot/commit/473903a2516a75f1347c80cc6f5e0568336bb30c) Add recslot app install for the macOS Applications folder
- ✨ [`c33ddf1`](https://github.com/7rikazhexde/recslot/commit/c33ddf159eb8dc145a5f5d90089f17022567145e) Add clear buttons to the GUI path fields

## 📝 Documentation

- 📝 [`835b679`](https://github.com/7rikazhexde/recslot/commit/835b679f5fa9113b66e02e448dca6ef8f729e6ee) Add 0.11.2 release notes to CHANGELOG

# [v0.11.2](https://github.com/7rikazhexde/recslot/compare/v0.11.1...v0.11.2) (2026-12-27)

## ⚠️ Before the update (macOS, from 0.11.0 or earlier)

Update recslot only while no reservation is waiting. A reservation that an earlier version has started cannot find the program that records after the update.

## 🌟 Highlights

- **Try without recording:** at the end, the window now says "Tried without recording". Before, it said "Recording finished", although no video was made.

## 🐛 Bug Fixes

- 🐛 [`7333512`](https://github.com/7rikazhexde/recslot/commit/7333512f801d01f8bc42b6f2b28faefa8c123424) Label dry runs as "Tried without recording"

## 📝 Documentation

- 📝 [`998985e`](https://github.com/7rikazhexde/recslot/commit/998985ef31966d006a9b86428884a3334e9a2a50) Define one meaning per emoji in the release notes

# [v0.11.1](https://github.com/7rikazhexde/recslot/compare/v0.11.0...v0.11.1) (2026-12-27)

## ⚠️ Before the update (macOS)

Update recslot only while no reservation is waiting. A reservation that an earlier version has started cannot find the program that records after the update.

## 🌟 Highlights

- **The window works with Flet 1.2:** in 0.11.0, the field for the start time stayed hidden, and choosing a window to record ended in an error. This happens when 0.11.0 is newly installed from PyPI, not with its Windows installer. Update with `uv tool upgrade recslot`.
- **Flet 1.2.1:** the drop-down lists of the window are a little lower than before.

## 🐛 Bug Fixes

- 🐛 [`d88cf0d`](https://github.com/7rikazhexde/recslot/commit/d88cf0d32546d0f5fa9637306072147465538439) Support Flet 1.2 segmented button selections

## 📝 Documentation

- 📝 [`c89a18b`](https://github.com/7rikazhexde/recslot/commit/c89a18b2086037fb73d858d4e7b55eacf18ae3d7) Add 0.11.0 release notes to CHANGELOG
- 📝 [`521c501`](https://github.com/7rikazhexde/recslot/commit/521c5014f2e67661b6d1cdc4743e02202fe15eb4) Document that Explorer may open behind the terminal
- 📝 [`7d1f8ff`](https://github.com/7rikazhexde/recslot/commit/7d1f8ff89204385b9718c1745d1d7242fcdf4143) Add emoji to the CHANGELOG highlight headings
- 📝 [`f724d32`](https://github.com/7rikazhexde/recslot/commit/f724d3249dc92e901d13ad2c0ec7b64e48575f90) Generate ARCHITECTURE.md from the imports in a commit hook

## 💡 Source Comments

- 💡 [`a5a0916`](https://github.com/7rikazhexde/recslot/commit/a5a09169dfc3f1f24870a18cee068640c55bb896) Add Google-style docstrings to every module, class and function

## 👷 CI

- 👷 [`522a2fb`](https://github.com/7rikazhexde/recslot/commit/522a2fbdf5fd24b41672f6ac5953122eac7c9d09) Read the macOS runner of the tests from matrix.json

## ⬆️ Dependency Upgrades

- ⬆️ [`3292c1b`](https://github.com/7rikazhexde/recslot/commit/3292c1be7708626769a5c084056af02b918a494a) Update Flet to 1.2.1

## 🚚 Moves and Renames

- 🚚 [`2580d59`](https://github.com/7rikazhexde/recslot/commit/2580d59fca39adc90badc7dd5343fa8d63f927d7) Move the source files into folders by feature
- 🚚 [`af3d699`](https://github.com/7rikazhexde/recslot/commit/af3d699485a211455e27a976822ae7a230f5a02e) Move the tests into folders that mirror the source files

# [v0.11.0](https://github.com/7rikazhexde/recslot/compare/v0.10.0...v0.11.0) (2026-12-26)

## ⚠️ After the update (Windows, with Discord notifications)

Earlier versions saved the webhook URL and the bot token in the user environment variables, where every program you start gets a copy. recslot now keeps them in the Credential Manager. The old values still work, but stay in the environment variables until you do this:

1. In the settings of the GUI, choose "Move to the Credential Manager" under "Values left in environment variables", and press **Save**.
2. Restart the computer.

If someone else may know a value, make a new one in Discord and save that in the settings instead.

## 🌟 Highlights

- **Linux (Ubuntu 24.04 and later):** the window, the CLI, recording, cropping and resizing. Recording uses ffmpeg, with Wayland and with X11.
- **WSL2:** cropping and resizing. Recording is not supported there.
- **Links in the terminal:** click the path of a finished video to see it selected in its folder (Windows Terminal, and Terminal of macOS with the address on the line below the path). Other terminals open the folder. The video is never played.
- **`recslot show`:** does the same for the last finished video.
- **Discord secrets on Windows:** saved in the Credential Manager, for this computer only.
- **Windows and macOS:** recslot no longer passes a saved secret on to ffmpeg and the other programs it starts.

The [documentation](https://7rikazhexde.github.io/recslot/) has the steps for Ubuntu, Discord and the terminal.

## ✨ New Features

- ✨ [`13c29cc`](https://github.com/7rikazhexde/recslot/commit/13c29cc02914e708c3874d2e7cbe7503db4ac25b) Add recording on Linux with X11 and Wayland
- ✨ [`2fcbc0b`](https://github.com/7rikazhexde/recslot/commit/2fcbc0ba27610bd7ad2eeff2a147dbb8c3455024) Link finished videos in the terminal output and add recslot show

## 🔒 Security and Privacy

- 🔒 [`a53f6bf`](https://github.com/7rikazhexde/recslot/commit/a53f6bf75930549e054f00c90d40346478ea3567) Store the Discord secrets in Credential Manager on Windows

## 📝 Documentation

- 📝 [`ec5e02d`](https://github.com/7rikazhexde/recslot/commit/ec5e02d05d096486293bb72df2684efb7b7d6b90) Add 0.10.0 release notes and remove the upload script

## ✅ Tests

- ✅ [`22603c8`](https://github.com/7rikazhexde/recslot/commit/22603c802e12f69865db95a4affb73121123038b) Remove timing dependencies from the tests

# [v0.10.0](https://github.com/7rikazhexde/recslot/compare/v0.9.0...v0.10.0) (2026-12-25)

## 🌟 Highlights

- **Recordings that were too short (ffmpeg on Windows):** fixed. When the picture stood still at the end and the window changed just after the stop, the still part at the end could be missing from the saved file. This also affects 0.9.0.
- **`--window TITLE` with input from `NUL`:** when several windows match, recslot now ends with an error instead of treating it as cancelled. This was the known issue of 0.9.0.
- **Crop frame:** after drawing the frame, move it, drag its edges and corners, or use the arrow keys.
- **Black part of the picture:** recslot warns when a part of the picture is black, as a protected video in a browser is. The recording goes on.
- **Free disk space:** recslot warns when the disk looks too small for the recording, when reserving and while recording.

Both warnings appear in the log and the GUI, and on Discord if notifications are set up. They are estimates, so nothing is stopped.

## ✨ New Features

- ✨ [`ced2cac`](https://github.com/7rikazhexde/recslot/commit/ced2cace6fd12a1ef9148d174ebb187fba07f583) Warn when free disk space is too low for the recording
- ✨ [`edd190a`](https://github.com/7rikazhexde/recslot/commit/edd190aafb8b1debc6d9c98e25824a4297ae588c) Make the crop frame adjustable and warn about black areas

## 🐛 Bug Fixes

- 🐛 [`930cee5`](https://github.com/7rikazhexde/recslot/commit/930cee5ddec48f77e9fe432f3f993ad5621538b7) Exit with an error when several windows match and stdin is NUL

## 📝 Documentation

- 📝 [`f7e38a8`](https://github.com/7rikazhexde/recslot/commit/f7e38a86bb542edd6336d3ab8d63b70e112577ac) Update the docs for 0.9.0 and describe its behavior changes
- 📝 [`454b32a`](https://github.com/7rikazhexde/recslot/commit/454b32ad66cda3ce9ddcded1101dce726302b9f5) Add a network connections diagram to the privacy page
- 📝 [`55c4837`](https://github.com/7rikazhexde/recslot/commit/55c483755f47cb23e6f78b2f8a8a74b8897bdb59) Label inside and outside in the connections diagram title
- 📝 [`65920b3`](https://github.com/7rikazhexde/recslot/commit/65920b35f2eeb05243dd530871ac611fd34f019e) Rename the privacy page to Privacy Policy and add a contact
- 📝 [`7fd654b`](https://github.com/7rikazhexde/recslot/commit/7fd654bff78ce711ca60a11a4203a8aa0f93421a) Move the policy to /privacy-policy and add the X account
- 📝 [`1bb9401`](https://github.com/7rikazhexde/recslot/commit/1bb940145231662078f7cc0356c87ecd4a64a221) Accept policy questions by direct message on X
- 📝 [`0c6ff42`](https://github.com/7rikazhexde/recslot/commit/0c6ff423acfe6964f706463b473a1330bdf225f6) Accept project inquiries by direct message on X
- 📝 [`c4eef60`](https://github.com/7rikazhexde/recslot/commit/c4eef605a4b684a01273b3b92d9d0e235623dd1e) Request direct messages in the contact section
- 📝 [`1cc1d87`](https://github.com/7rikazhexde/recslot/commit/1cc1d87ecad5908bffc4fb8e0d2ccf8b1465e553) Link the Privacy Policy in the README
- 📝 [`07d9943`](https://github.com/7rikazhexde/recslot/commit/07d9943041680042fdb243e75c58568def92d003) Summarize the Privacy Policy in the README with its diagram title
- 📝 [`00fb981`](https://github.com/7rikazhexde/recslot/commit/00fb981bf6f0b94503149f7465eb6f814e86272d) Document why the macOS CI job runs on Intel

## ✅ Tests

- ✅ [`3be981c`](https://github.com/7rikazhexde/recslot/commit/3be981cc006c0b8e868d19a3de963e687389cf35) Wait for the recording to start before the tests stop it

## 👷 CI

- 👷 [`7d31acf`](https://github.com/7rikazhexde/recslot/commit/7d31acf9e7afe73b7d0384e4530f73128c3eda67) Publish to PyPI from GitHub Actions with Trusted Publishing
- 👷 [`91b2609`](https://github.com/7rikazhexde/recslot/commit/91b260962ebb4eb16e617241763d50b64fb73fbd) Run the macOS CI job on Intel runners

# [v0.9.0](https://github.com/7rikazhexde/recslot/compare/v0.8.0...v0.9.0) (2026-12-23)

## ⚠️ Changed behavior on Windows

`--window TITLE` no longer takes the window in front when several windows match.

- In a terminal, recslot shows a list of the matching windows to choose from.
- Where no list can be shown, such as in a script, the only match on the screen is recorded. If several are on the screen, recslot ends with an error.
- **Known issue:** with input from `NUL` (`< NUL`), several matches are treated as cancelled (exit code 3), and nothing is recorded.

In scripts, give a title that matches only one window.

## ✨ New Features

- ✨ [`dcae2a5`](https://github.com/7rikazhexde/recslot/commit/dcae2a57da5eceabd515f35d60b5b275bdb4739f) Add a ScreenCaptureKit recorder for macOS
- ✨ [`f95c9cb`](https://github.com/7rikazhexde/recslot/commit/f95c9cbdffb9912352cd20d50bafaf4f2f8da8db) Add interactive window selection to recslot run --window
- ✨ [`3a11f7f`](https://github.com/7rikazhexde/recslot/commit/3a11f7fde279346ea28440c3502a7f5bedf8be1c) Add a scrollable window picker in the terminal
- ✨ [`4a6a9ba`](https://github.com/7rikazhexde/recslot/commit/4a6a9ba745005fdd304060f80edd176667309dba) Update window titles live in the picker
- ✨ [`c8d33dc`](https://github.com/7rikazhexde/recslot/commit/c8d33dc3964ab4c7d94ced441177c406abd7fba4) Prevent sleep with caffeinate on macOS and add macOS-specific help
- ✨ [`e6af770`](https://github.com/7rikazhexde/recslot/commit/e6af770c43ac4e7a256204ed67e31bcb8dbd4217) List macOS displays and windows in the GUI
- ✨ [`3b9fc77`](https://github.com/7rikazhexde/recslot/commit/3b9fc77f74957e0d6fa5288cffdad8aedd7aaf9b) Reveal recordings in Finder on macOS
- ✨ [`85585ec`](https://github.com/7rikazhexde/recslot/commit/85585ecf33ff73c39041b7cd427e4ec0dbb1466a) Add macOS-specific messages and accept full-width digits in times
- ✨ [`0698f81`](https://github.com/7rikazhexde/recslot/commit/0698f8161ff713519105cf16bca87558601d0251) Use the preferred macOS language and add --lang to recslot-gui
- ✨ [`35eb515`](https://github.com/7rikazhexde/recslot/commit/35eb515bcabe41c21fa6419fd2c90f8cddd18229) Crop and resize with VideoToolbox on macOS
- ✨ [`69ff4ce`](https://github.com/7rikazhexde/recslot/commit/69ff4ceb15970f4b115911a56df31e64dd8e24a0) Add an option to mute the output while recording on macOS

## 🐛 Bug Fixes

- 🐛 [`81ae437`](https://github.com/7rikazhexde/recslot/commit/81ae437db9278434176c74d915578f6c82d035a4) Run the GUI and the tests on macOS
- 🐛 [`0f4b4d7`](https://github.com/7rikazhexde/recslot/commit/0f4b4d7368e5f1c4da4c553aef50906ba2ef35fd) Use native macOS dialogs for folders and videos
- 🐛 [`36601a8`](https://github.com/7rikazhexde/recslot/commit/36601a8be922c85b5be04cdcd6f10728a9d23f04) Exclude the launching terminal from window matching
- 🐛 [`05ea592`](https://github.com/7rikazhexde/recslot/commit/05ea5927db34e58336797f85420ca3956d4fb58b) Retry deleting the state file while another process has it open
- 🐛 [`490f9a7`](https://github.com/7rikazhexde/recslot/commit/490f9a70a05ee54e61f7f61fc37b39f76d579bff) Wrap the Japanese help text by display width
- 🐛 [`ee7a559`](https://github.com/7rikazhexde/recslot/commit/ee7a55994a0424ed53cacad1a8b6210328366f98) Record with ScreenCaptureKit in a separate process on macOS
- 🐛 [`4010002`](https://github.com/7rikazhexde/recslot/commit/40100023015f85f659ea1cbd0fcd075a2ab9d444) Preserve frame timestamps when cropping and resizing on macOS
- 🐛 [`e34a326`](https://github.com/7rikazhexde/recslot/commit/e34a326ae8df9b8c85e95dca0bbf17e00b396115) Show the macOS product name and version in the Versions dialog
- 🐛 [`d8ed482`](https://github.com/7rikazhexde/recslot/commit/d8ed482b4bdafbfe0f7d51e3680664b940b69158) Detect recordings ended by macOS and hide the home folder

## 🔒 Security and Privacy

- 🔒 [`dcb6c3a`](https://github.com/7rikazhexde/recslot/commit/dcb6c3a29ed244b01580fd342d69903b93a86503) Override css-select and domutils in the docs site
- 🔒 [`205f3ce`](https://github.com/7rikazhexde/recslot/commit/205f3ce9944934712fa76fd9fd23c84f83e11b4c) Show the home folder as $HOME on macOS
- 🔒 [`f8e44a6`](https://github.com/7rikazhexde/recslot/commit/f8e44a6a5ca009ad0544607827023875c955efcf) Store the webhook URL and the bot token in the macOS keychain
- 🔒 [`cab8a95`](https://github.com/7rikazhexde/recslot/commit/cab8a95d7dd0f20eaf349d43444ae0338011b753) Mask the webhook URL in every notification error

## 💄 UI and Style

- 💄 [`f36bffb`](https://github.com/7rikazhexde/recslot/commit/f36bffb4ef3891efe610df13cbc28ff9ced761d8) Give the macOS GUI app its own name and icon
- 💄 [`066bbfe`](https://github.com/7rikazhexde/recslot/commit/066bbfede0beaa96eec62664ca2348046d1c5fbe) Match the width of the macOS dialog screenshots to Windows

## 💬 Texts

- 💬 [`aa1a212`](https://github.com/7rikazhexde/recslot/commit/aa1a2124704363a24d3d8736d3df861d364722e8) State in the recorder form that macOS audio includes all sources
- 💬 [`3e6bea0`](https://github.com/7rikazhexde/recslot/commit/3e6bea0666eec5526d653058b3844eda628848a4) Update the Japanese audio tooltip to mention all sources
- 💬 [`c5d7812`](https://github.com/7rikazhexde/recslot/commit/c5d78129bda0100f83994ec404daa291ff2dcda4) Explain black window corners in the crop dialog on macOS

## 🌐 Internationalization

- 🌐 [`0a4b5e4`](https://github.com/7rikazhexde/recslot/commit/0a4b5e41f366fec905fad08db107ec67fb4b0998) Localize the native macOS dialogs
- 🌐 [`d456959`](https://github.com/7rikazhexde/recslot/commit/d456959f5feec920622aee59bbee6c3a857f71ab) Show folder dialogs from a localized helper app on macOS

## 📝 Documentation

- 📝 [`98d9dc0`](https://github.com/7rikazhexde/recslot/commit/98d9dc0ce806436f0a5cf65e567777b84201eec0) Document macOS usage and add macOS to CI
- 📝 [`9595327`](https://github.com/7rikazhexde/recslot/commit/9595327bfc5e1cda96dd0160081884dcdf98ac82) Document Windows and macOS side by side
- 📝 [`2e722ed`](https://github.com/7rikazhexde/recslot/commit/2e722eda7104b2ebcec07792b1f0f39e44b6dd4e) Document black window corners in macOS recordings
- 📝 [`ce72a39`](https://github.com/7rikazhexde/recslot/commit/ce72a39fa9e4af9029d0c040f88b432edad2989b) Add macOS to the platform badge and the package description

## 🍱 Assets

- 🍱 [`64bb5af`](https://github.com/7rikazhexde/recslot/commit/64bb5af296959c50d4ca33a245a146d54a82b770) Add macOS screenshots and videos to the docs

## 🔨 Development Scripts

- 🔨 [`e8d9481`](https://github.com/7rikazhexde/recslot/commit/e8d9481d11e5aa1a60652d26acbb6ed43a736b11) Add a ScreenCaptureKit recording trial script for macOS
- 🔨 [`0c98dea`](https://github.com/7rikazhexde/recslot/commit/0c98dea603b1712cedd0746d4ac93c6d54a963e0) Add an option to hide the mouse pointer in the trial
- 🔨 [`6846455`](https://github.com/7rikazhexde/recslot/commit/68464555d2f52c512b5c5f746e3ca3a8598ccc30) Hide the mouse pointer by default in the trial

## 👷 CI

- 👷 [`a4896dd`](https://github.com/7rikazhexde/recslot/commit/a4896dd0369ef146c32df9b78ab26b663fb0a3dc) Publish releases only with attached and attested files
- 👷 [`e04704c`](https://github.com/7rikazhexde/recslot/commit/e04704c082bc1a7115f73d8c7d23a4a90bff9e21) Run the macOS CI job on Python 3.14 only
- 👷 [`6a75902`](https://github.com/7rikazhexde/recslot/commit/6a759027103d1f9072a438404790b0a9c6c3d819) Make the macOS tests optional for merging

# [v0.8.0](https://github.com/7rikazhexde/recslot/compare/v0.7.1...v0.8.0) (2026-12-22)

## ✨ New Features

- ✨ [`f5b7287`](https://github.com/7rikazhexde/recslot/commit/f5b72876583456a5388e16fb26a3c72c3fd486ac) Record a window or a display with ffmpeg
- ✨ [`f648ad3`](https://github.com/7rikazhexde/recslot/commit/f648ad34d46ab5a6cbddff7aa5f5bce861fd21b7) Show the active recorder in the status output
- ✨ [`bcb7217`](https://github.com/7rikazhexde/recslot/commit/bcb7217b18d41319d383042857994fd8e41843b5) Make the recording error banner dismissible

## 🐛 Bug Fixes

- 🐛 [`979163a`](https://github.com/7rikazhexde/recslot/commit/979163ae11f161ad7e9ae1d297dba4af460b76fe) Update the past start time message every second

## 💄 UI and Style

- 💄 [`afe6109`](https://github.com/7rikazhexde/recslot/commit/afe6109d26be7897b77dcd2f00455eef47dd2055) Show the audio note as a tooltip on its field

## 💬 Texts

- 💬 [`be0f72c`](https://github.com/7rikazhexde/recslot/commit/be0f72c915b331a5e93687d1dd936e79a9c65ce5) Add a note on per-process audio to the recorder form

## 📝 Documentation

- 📝 [`bd07b1d`](https://github.com/7rikazhexde/recslot/commit/bd07b1d66d6eeba46d39b5b0f67d950b1e1dd6e1) Document start times up to 60 seconds in the past
- 📝 [`45dafbd`](https://github.com/7rikazhexde/recslot/commit/45dafbd1eb8632cc3b99aa9f4239541f863ea6ab) Add a diagram of how start and end times are resolved
- 📝 [`ba3093d`](https://github.com/7rikazhexde/recslot/commit/ba3093df575a2050f695df515325a955b0a7e7cf) Redraw the time rule diagram on a common time axis
- 📝 [`83c8192`](https://github.com/7rikazhexde/recslot/commit/83c8192718ef17e5e12cd41dfa4f416717096fd3) Show all start and stop combinations in the time diagram
- 📝 [`3c71d53`](https://github.com/7rikazhexde/recslot/commit/3c71d53b02edc63c82d5ddc61c44375b6c908525) Document recording with ffmpeg
- 📝 [`eb44ad7`](https://github.com/7rikazhexde/recslot/commit/eb44ad7749e1e090ba2bb1652c337bd92a9f68b6) Document per-process audio capture with ffmpeg
- 📝 [`e5d3f4a`](https://github.com/7rikazhexde/recslot/commit/e5d3f4aae5605aa0ef1fc2e142f6341aecfc1156) Add per-window audio to the ffmpeg limitations

## 🍱 Assets

- 🍱 [`29af315`](https://github.com/7rikazhexde/recslot/commit/29af31577494609933989b4458258ba38bbf9f3e) Update the About and Versions screenshots to 0.7.1

## ⬆️ Dependency Upgrades

- ⬆️ [`5dec5b3`](https://github.com/7rikazhexde/recslot/commit/5dec5b31c3d1cad7d86d47a006f8d2550ed0fcef) Bump actions/upload-pages-artifact
- ⬆️ [`0665964`](https://github.com/7rikazhexde/recslot/commit/0665964d14454875e53a3564de4546939f870a06) Bump ruff from 0.17.7 to 0.17.8 in the dependencies group

# [v0.7.1](https://github.com/7rikazhexde/recslot/compare/v0.7.0...v0.7.1) (2026-12-21)

## 🐛 Bug Fixes

- 🐛 [`45076bf`](https://github.com/7rikazhexde/recslot/commit/45076bfc07df388722f1379e87832f9304b08066) Retry replacing the state file while another process has it open

## 💡 Source Comments

- 💡 [`24e762c`](https://github.com/7rikazhexde/recslot/commit/24e762ce267ba9483161387c50b49eb19b7e4aca) Add docstrings to every test file and test

## 🍱 Assets

- 🍱 [`3c6a2d6`](https://github.com/7rikazhexde/recslot/commit/3c6a2d69c423c7508f8b6748bc8e9ea7aefc0932) Update docs screenshots and videos to 0.7.0

# [v0.7.0](https://github.com/7rikazhexde/recslot/compare/v0.6.1...v0.7.0) (2026-12-21)

## ✨ New Features

- ✨ [`928b2bc`](https://github.com/7rikazhexde/recslot/commit/928b2bc3cf21685b85695079e883c0609362c2e1) Read the recording folder from NVIDIA App and show it as a link

# [v0.6.1](https://github.com/7rikazhexde/recslot/compare/v0.6.0...v0.6.1) (2026-12-21)

## 🐛 Bug Fixes

- 🐛 [`5d3e54c`](https://github.com/7rikazhexde/recslot/commit/5d3e54c6b39d384e4ffc90b24671fb2cc42d1601) Retry notifications and find recordings in the output folder

## 🍱 Assets

- 🍱 [`ecc6609`](https://github.com/7rikazhexde/recslot/commit/ecc660934ee248940ad1292f98dc6aa42498cc91) Update docs screenshots and videos to 0.6.0

## 👷 CI

- 👷 [`dde2677`](https://github.com/7rikazhexde/recslot/commit/dde26773c46dc6aecc54a308e95bf4200c8cad2d) Set UV_LINK_MODE=copy on the runners
- 👷 [`f5171f2`](https://github.com/7rikazhexde/recslot/commit/f5171f23f1b6efa8c23f9d0a65750f4a846b5bcc) Push release commits with a GitHub App token
- 👷 [`874b4a3`](https://github.com/7rikazhexde/recslot/commit/874b4a3dc606be2fc8610a001fffdd2456966e64) Create the release App token from the client ID

# [v0.6.0](https://github.com/7rikazhexde/recslot/compare/v0.5.2...v0.6.0) (2026-12-21)

## ✨ New Features

- ✨ [`88767ad`](https://github.com/7rikazhexde/recslot/commit/88767ad2dd94fc48afaa56897129bb48a4fd32f2) Copy file names from the list and mark deleted videos
- ✨ [`8517aa2`](https://github.com/7rikazhexde/recslot/commit/8517aa2be841c373367daf67635b7af5c878ff8d) Add a Discord bot that answers /status with the recording state

## 👷 CI

- 👷 [`bfd7639`](https://github.com/7rikazhexde/recslot/commit/bfd76396bd21c4fb788f8dc2d702a74605daf7d8) Install the GUI extra in the installer workflow
- 👷 [`11e124b`](https://github.com/7rikazhexde/recslot/commit/11e124b2b151d1c661ed77e60da6219b87b59928) Block secrets and personal data in commits

# [v0.5.2](https://github.com/7rikazhexde/recslot/compare/v0.5.1...v0.5.2) (2026-12-20)

## 🐛 Bug Fixes

- 🐛 [`4c2e6bf`](https://github.com/7rikazhexde/recslot/commit/4c2e6bfb1fb865ac410409e5d25207082e84ca8e) Show processed file names and fit the crop selection screen
- 🐛 [`4f94a80`](https://github.com/7rikazhexde/recslot/commit/4f94a8057aba8d2f7d5230a6b77e1c78a5aab7c0) Detect a recording that stops before its planned end

## 🍱 Assets

- 🍱 [`d6fc878`](https://github.com/7rikazhexde/recslot/commit/d6fc878e7dcb76220b709f0627887fd4c2f720d8) Update docs screenshots and videos to the 0.5.1 form

# [v0.5.1](https://github.com/7rikazhexde/recslot/compare/v0.5.0...v0.5.1) (2026-12-19)

## 🐛 Bug Fixes

- 🐛 [`09e929c`](https://github.com/7rikazhexde/recslot/commit/09e929c63621aacb20161692c80df0df52adb508) Fix layout shifts of the start and stop selectors in the GUI form
- 🐛 [`66b0bfe`](https://github.com/7rikazhexde/recslot/commit/66b0bfe1da075e1021f41b86179091b0024e0cf7) Show in the GUI when an end time falls on the next day
- 🐛 [`918fea0`](https://github.com/7rikazhexde/recslot/commit/918fea0f1f07f7e41916083799914a9a6f1b0682) Mark a next-day end time while it is being typed
- 🐛 [`ec08888`](https://github.com/7rikazhexde/recslot/commit/ec08888dc6d76b57399dc67fa20f39d32bad44f8) Validate the times in the GUI form while they are typed
- 🐛 [`591e0e1`](https://github.com/7rikazhexde/recslot/commit/591e0e14e7bd02b611077ba946c378161e237bbe) Warn about short recordings and next-day end times

## 🍱 Assets

- 🍱 [`d8a7d22`](https://github.com/7rikazhexde/recslot/commit/d8a7d22962766abd58bb2e4be3b019df8d156cad) Update docs screenshots to 0.5.0 with the cancel button
- 🍱 [`ede97c9`](https://github.com/7rikazhexde/recslot/commit/ede97c977ec2cdd509e5be2e6b7278120bf7ec13) Update the reservation and README videos with the cancel button

# [v0.5.0](https://github.com/7rikazhexde/recslot/compare/v0.4.1...v0.5.0) (2026-12-19)

## ✨ New Features

- ✨ [`ab94023`](https://github.com/7rikazhexde/recslot/commit/ab940239a4cfa94874fd1a2a0027a1c93d2c0e58) Cancel the processing of a single video from the queue list

## 📝 Documentation

- 📝 [`8976622`](https://github.com/7rikazhexde/recslot/commit/897662217a94356d46c2c683b796139968a5082e) Add a quick start to the README and describe each command example
- 📝 [`30a7874`](https://github.com/7rikazhexde/recslot/commit/30a78744a93212b624c0094ce24ec83736d057d7) Use a GitHub alert for the caution in the README

## 🍱 Assets

- 🍱 [`1da3474`](https://github.com/7rikazhexde/recslot/commit/1da347412482fbd6791b0e02a60ee18333fb4e53) Update docs screenshots to 0.4.1

## 📈 Analytics

- 📈 [`d64d712`](https://github.com/7rikazhexde/recslot/commit/d64d71226b86a33ca7aa346a5bd6cd9eb590e72d) Add consent-based Google Analytics to the docs

## 🔧 Configuration

- 🔧 [`11a7b16`](https://github.com/7rikazhexde/recslot/commit/11a7b163eecc8e7fe8419365bfc04ce38f8cdb7d) Run markdownlint serially in pre-commit
- 🔧 [`37ed742`](https://github.com/7rikazhexde/recslot/commit/37ed74279f0a7bed4cc35c00c0f97728c69d60ad) Replace pre-commit with prek

# [v0.4.1](https://github.com/7rikazhexde/recslot/compare/v0.4.0...v0.4.1) (2026-12-19)

## 💬 Texts

- 💬 [`53af36b`](https://github.com/7rikazhexde/recslot/commit/53af36b5f40f5c174367e77df80690c79dc35c9d) Break the Japanese installer message for a running recslot
- 💬 [`da9bc46`](https://github.com/7rikazhexde/recslot/commit/da9bc46b9531b6fb2a8b164627b4269babe4db36) Reword the crop and resize descriptions in the CLI help
- 💬 [`8340a8b`](https://github.com/7rikazhexde/recslot/commit/8340a8be3743c09ba94c56191fd0811607444873) State in the help and docs that NVIDIA App performs the recording
- 💬 [`90bf0d4`](https://github.com/7rikazhexde/recslot/commit/90bf0d4b09aa097469dfa2522ad2a2832decf34d) Add an introductory sentence to both installer license pages
- 💬 [`47ab679`](https://github.com/7rikazhexde/recslot/commit/47ab679dd89c156df6d9ca5b9d9fa4cc5d95a3fa) Describe recslot stop before and during a recording in the help

## 🌐 Internationalization

- 🌐 [`26dc9bf`](https://github.com/7rikazhexde/recslot/commit/26dc9bf041f241c34637ddccb87b663ffb95f0bb) Add a Japanese license page to the Japanese installer

## 📝 Documentation

- 📝 [`5db5dca`](https://github.com/7rikazhexde/recslot/commit/5db5dcae526ad8b6de9ee66fe8f216949860eeed) Use the same license statement in the READMEs and the docs

## 🍱 Assets

- 🍱 [`ae13b04`](https://github.com/7rikazhexde/recslot/commit/ae13b04c22c5d170b3ea7a74937fcd96cfc43700) Update docs screenshots to 0.4.0

# [v0.4.0](https://github.com/7rikazhexde/recslot/compare/v0.3.0...v0.4.0) (2026-12-19)

## ✨ New Features

- ✨ [`4ed403c`](https://github.com/7rikazhexde/recslot/commit/4ed403c1dc1de90b567d69bd954854790c2bf50d) Show a link to the release page when a newer version is available

## 🐛 Bug Fixes

- 🐛 [`bc3bc73`](https://github.com/7rikazhexde/recslot/commit/bc3bc73daefa7722245324fdb4df6269e86fce61) Prevent HTTPS requests from crashing when SSLKEYLOGFILE is set

## 📝 Documentation

- 📝 [`3dfa9ac`](https://github.com/7rikazhexde/recslot/commit/3dfa9acd295a89daf5227da619765e2afd5379f2) Rewrite the setup docs and the README, and remove install.ps1
- 📝 [`44a2202`](https://github.com/7rikazhexde/recslot/commit/44a22026d0a457bdbd6f25ed5ff4ac326ba6a245) Document installing the GUI with uv

## 🍱 Assets

- 🍱 [`5509306`](https://github.com/7rikazhexde/recslot/commit/5509306d61083cfe4c818eb99e9ed5d36c2377fd) Update docs screenshots to 0.3.0
- 🍱 [`168092f`](https://github.com/7rikazhexde/recslot/commit/168092f642e0462c2796289b6ab6e4041b935c54) Add a demo animation to both READMEs

# [v0.3.0](https://github.com/7rikazhexde/recslot/compare/v0.2.0...v0.3.0) (2026-12-19)

## ✨ New Features

- ✨ [`96f00a3`](https://github.com/7rikazhexde/recslot/commit/96f00a3f22e02d40a97babf725a0c0bde6e0bef2) Add snapshot() to the crop queue for job state and progress
- ✨ [`3a38362`](https://github.com/7rikazhexde/recslot/commit/3a38362612fe5b5b9770ef4a05b40ffb2b75b2f6) Add a processing queue view and a collapsible log
- ✨ [`67455ff`](https://github.com/7rikazhexde/recslot/commit/67455ffe61c8cd2222df95e7f7d3d3f565c2331b) Show the active recording in a compact queue list
- ✨ [`52cea51`](https://github.com/7rikazhexde/recslot/commit/52cea5105b5da05d616d3093cffcba1d7a84be00) Show sizes and a file button on finished videos
- ✨ [`5efef42`](https://github.com/7rikazhexde/recslot/commit/5efef42bf8a7280e6e6d447bae5717fa5149e1ff) Distinguish saving and stopped recordings in the list

## 🐛 Bug Fixes

- 🐛 [`01c7424`](https://github.com/7rikazhexde/recslot/commit/01c74249bcc87fe72ee0fcf3ea90f0753d5fefee) Send the start key on time with a large recording folder
- 🐛 [`8ac4a34`](https://github.com/7rikazhexde/recslot/commit/8ac4a34f8edfc918e7bac631c98b6818ea48a052) Mark a recording moved by --output as recorded in the list
- 🐛 [`e64c9f8`](https://github.com/7rikazhexde/recslot/commit/e64c9f80cfa2ce9c51be266c8265132bb73b96e9) Keep finished recordings in the list until it is cleared
- 🐛 [`6556dd6`](https://github.com/7rikazhexde/recslot/commit/6556dd6cc6eaecfa9d21ab06fc54e26a4eb95d18) Stop the countdown when a recording is stopped manually

## 💄 UI and Style

- 💄 [`d77c6d8`](https://github.com/7rikazhexde/recslot/commit/d77c6d81dd2649765cc8b3d6237f6845cd0e2aa5) Keep the running job visible in a short window
- 💄 [`412b0a2`](https://github.com/7rikazhexde/recslot/commit/412b0a2ec88b0d3d130cd7447e0ed36df849fc58) Set a minimum window width that keeps labels on one line

## 📝 Documentation

- 📝 [`d5acbea`](https://github.com/7rikazhexde/recslot/commit/d5acbeadf0e767f3426c91f6c233526a758173c4) Document the queue list and the collapsible log

## 🍱 Assets

- 🍱 [`ad59b9d`](https://github.com/7rikazhexde/recslot/commit/ad59b9d78f86a388e574fa6d2f846e6c895ae4e8) Make the corners of dialog screenshots transparent
- 🍱 [`82ce3a0`](https://github.com/7rikazhexde/recslot/commit/82ce3a0b5253a738b3ac1ea8b87d9792ec93a431) Update docs screenshots and videos for the new window layout
- 🍱 [`eb6aebc`](https://github.com/7rikazhexde/recslot/commit/eb6aebc97024560e9203a4f83c7f13d9b54b96d9) Update the reservation videos for the new window layout
- 🍱 [`384f632`](https://github.com/7rikazhexde/recslot/commit/384f63221566f4fdee617543554b5927fba5a4fa) Update docs screenshots and videos for the final queue list

## ✅ Tests

- ✅ [`8bbfa78`](https://github.com/7rikazhexde/recslot/commit/8bbfa78e18e626a902b13e3c389cee82fa3c8620) Add characterization tests for the GUI window

# [v0.2.0](https://github.com/7rikazhexde/recslot/compare/v0.1.1...v0.2.0) (2026-12-18)

## ✨ New Features

- ✨ [`88e00c9`](https://github.com/7rikazhexde/recslot/commit/88e00c957120ef038b6411bdee389ea16d3247da) Add a PowerShell install script
- ✨ [`519f5fa`](https://github.com/7rikazhexde/recslot/commit/519f5fa5c03863add5c547a853110338201e85be) Build a Windows installer on each release
- ✨ [`e6f9c1e`](https://github.com/7rikazhexde/recslot/commit/e6f9c1e9c2c0dbef1a16f0dcb309b2ed3498d342) Add an About dialog with the version and project links
- ✨ [`859a51b`](https://github.com/7rikazhexde/recslot/commit/859a51b239463a84e04fac2abd499874cadedcc8) Add a Versions dialog with a copy button

## 🐛 Bug Fixes

- 🐛 [`65ff2ef`](https://github.com/7rikazhexde/recslot/commit/65ff2ef8178971960ca3b92e77cb0a31b31978b3) Detect in-progress recordings only from NVIDIA App files
- 🐛 [`540ee04`](https://github.com/7rikazhexde/recslot/commit/540ee04ec802709bfa014d084a2fb5b0accb5a64) Handle hotkeys refused by Windows without crashing
- 🐛 [`dd7b8ee`](https://github.com/7rikazhexde/recslot/commit/dd7b8ee0aeaae3cb5ce7b4ac7c14f8c601b6a2d7) Fix the pyright type errors and show the right status icon

## 💄 UI and Style

- 💄 [`d5913e5`](https://github.com/7rikazhexde/recslot/commit/d5913e5272c4ac60498c06f80fc780b3ecced2b8) Show the settings dialog scrollbar permanently
- 💄 [`337aa16`](https://github.com/7rikazhexde/recslot/commit/337aa16d7530d4dc633c680b4b5bd013414a90c1) Adapt the main window layout to its minimum size

## 💬 Texts

- 💬 [`331ead6`](https://github.com/7rikazhexde/recslot/commit/331ead67b9ae12fabdf1f47f73ef483a8f50ae6e) Rename the Pre-check setting to match its function
- 💬 [`4cb543a`](https://github.com/7rikazhexde/recslot/commit/4cb543a8939f052accc95e97285a5d84abf8f3ff) Clarify the first uninstaller prompt

## 📝 Documentation

- 📝 [`bd8822a`](https://github.com/7rikazhexde/recslot/commit/bd8822ad6153248257bfa29b7273a3c4cade51a1) Split the command examples and document deletable files
- 📝 [`55cefce`](https://github.com/7rikazhexde/recslot/commit/55cefceab18f5c69914f64c4b12d2a91692995a1) Group generated files by when they can be deleted
- 📝 [`12b4d41`](https://github.com/7rikazhexde/recslot/commit/12b4d4184fcafa29a87da28cc0900d179745282e) Document every field of the settings screen
- 📝 [`73453f3`](https://github.com/7rikazhexde/recslot/commit/73453f3972d578ff654aed2d92a20833a2a5ef4b) Link the README banner to the documentation
- 📝 [`72f6e19`](https://github.com/7rikazhexde/recslot/commit/72f6e194bb73fa165811175455df0ca9651d246a) Add a GitHub issue form for bug reports
- 📝 [`81d97f5`](https://github.com/7rikazhexde/recslot/commit/81d97f57f5e9232ec43d797d3601f80e49b1a4a3) Document how to report a bug

## 🍱 Assets

- 🍱 [`d47d635`](https://github.com/7rikazhexde/recslot/commit/d47d63526ea99d875e4c7d1713ec23829d7a3f61) Show only the player preset in the settings screenshot
- 🍱 [`b541a69`](https://github.com/7rikazhexde/recslot/commit/b541a69387d5964bda66766c8948a4b19a57674e) Update docs screenshots and videos with the About button
- 🍱 [`4b6f101`](https://github.com/7rikazhexde/recslot/commit/4b6f101fa7be0a81bb5028f9ec205c4491605c05) Update the reservation videos with the About button

## 🚨 Linter Warnings

- 🚨 [`bdbe122`](https://github.com/7rikazhexde/recslot/commit/bdbe122de19689c63dc79fecb6621fd089aca556) Annotate prevent_sleep as a Generator

## 👷 CI

- 👷 [`09751a3`](https://github.com/7rikazhexde/recslot/commit/09751a313fdf0d197270f88312a271c7cac6ff73) Serve install.ps1 from the latest release assets

## 🚚 Moves and Renames

- 🚚 [`9ae0421`](https://github.com/7rikazhexde/recslot/commit/9ae04212006dbef88917a87d7c3ca48e0d4fc898) Rename the nvidia module to capture

# [v0.1.1](https://github.com/7rikazhexde/recslot/compare/v0.1.0...v0.1.1) (2026-12-16)

## 🐛 Bug Fixes

- 🐛 [`012928b`](https://github.com/7rikazhexde/recslot/commit/012928b697e59318097d0a5d7d61ed9b548625c0) Keep the shortcut icon after reinstalling recslot

## 🔒 Security and Privacy

- 🔒 [`a8d4343`](https://github.com/7rikazhexde/recslot/commit/a8d43436daa017ed8f7499e4d2e34a7c9f0d6116) Show the recording folder with %USERPROFILE% in the GUI
- 🔒 [`3d4a2ae`](https://github.com/7rikazhexde/recslot/commit/3d4a2aecad168a18982babb54f5dc35f1f4058b5) Override css-what to 8.1.0 in the docs site

## 💄 UI and Style

- 💄 [`1bba09c`](https://github.com/7rikazhexde/recslot/commit/1bba09c842f849421465cd4ed5622af2fd6aa7b0) Use the doc template with a sidebar on the docs top page
- 💄 [`5538cee`](https://github.com/7rikazhexde/recslot/commit/5538ceebd9a1b05bbba08808b985a6bb995db93d) Turn the feature cards on the docs top page into links
- 💄 [`b1fb979`](https://github.com/7rikazhexde/recslot/commit/b1fb9798b96445fa0edf3a4d266e023054a4f7c2) Add IconLinkCard to keep the icons on linked feature cards
- 💄 [`faa2486`](https://github.com/7rikazhexde/recslot/commit/faa24860dea06ba60a37bee9649bfd4c51b51ce3) Remove the arrow from the feature cards
- 💄 [`78e43d1`](https://github.com/7rikazhexde/recslot/commit/78e43d1f544c1839053b1f75cdd29c3d238a4dd6) Zoom images on click in the docs

## 📝 Documentation

- 📝 [`6930578`](https://github.com/7rikazhexde/recslot/commit/6930578ce095f546ed7f1cc622fd744e7e10df0d) Move the user guide into a Starlight site and shorten the READMEs
- 📝 [`ae69176`](https://github.com/7rikazhexde/recslot/commit/ae6917625c3aa0b5ea65ea5ef8429b33c2c63ce1) Fix the crop preset in the VLC example (1280:720:0:21)
- 📝 [`766d756`](https://github.com/7rikazhexde/recslot/commit/766d7560759ca77096ea1039e907e7d97b6b4323) Add a Docs badge to the READMEs
- 📝 [`7ff2acd`](https://github.com/7rikazhexde/recslot/commit/7ff2acd1c068447053d57f450f65466d83f62b4c) Document light and dark mode in the GUI guide

## 🍱 Assets

- 🍱 [`c91acab`](https://github.com/7rikazhexde/recslot/commit/c91acab60c7ae6a27015ef160732e755b72c0f0b) Show the app icon on its own in the README banner
- 🍱 [`83296e1`](https://github.com/7rikazhexde/recslot/commit/83296e1b512efc2502802dd0d9d14f88da182d7c) Add GUI screenshots to the docs
- 🍱 [`cb39504`](https://github.com/7rikazhexde/recslot/commit/cb3950489d4b534fdbdbe18a138eeb8ffb0e82c3) Add a reservation demo video to the GUI docs
- 🍱 [`0bfabbc`](https://github.com/7rikazhexde/recslot/commit/0bfabbc28e2596a78c7b09219d4f73ff4087eb84) Add a video of "Process videos" to the crop page
- 🍱 [`3003200`](https://github.com/7rikazhexde/recslot/commit/3003200082d2942b01fd665004fafa78eeae60c6) Add a video of "Select area" to the crop page

## 👷 CI

- 👷 [`714fdd6`](https://github.com/7rikazhexde/recslot/commit/714fdd6cbc3b310013b72b06e4f1df80fa7c5955) Release with semantic-release and gitmoji notes
- 👷 [`5d4feb4`](https://github.com/7rikazhexde/recslot/commit/5d4feb4cd7f85aa38cd8de2adeb34d78199f9903) Map plain 👷 commits to the CI section of the release notes
