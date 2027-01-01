# [v0.15.0](https://github.com/7rikazhexde/pyrecslot/compare/v0.14.1...v0.15.0) (2027-01-01)

## 🌟 Highlights

- **See which computer answers `/status`:** the answer on Discord now shows the operating system: Windows, macOS or Linux. To tell computers apart, enter a name under "Name for this computer (optional)" in the settings. The host name is never read or shown. Each computer requires its own bot. See [The config file](https://7rikazhexde.github.io/pyrecslot/settings/config-file/).
- **The update link opens the latest release:** "Update available" now always opens the page of the latest release, even if a newer one was published while the window was open.
- **Options of `pyrecslot-gui`:** `--version` and `--help` now show their text without opening the window. An unknown option shows a warning instead of being ignored.

## ✨ New Features

- ✨ [`866af11`](https://github.com/7rikazhexde/pyrecslot/commit/866af11f8f4daeab450d1c378c5119599caefb6bc74b4144384c1bd6534cf60b) Show the computer in the answer to /status

## 🐛 Bug Fixes

- 🐛 [`ad4579e`](https://github.com/7rikazhexde/pyrecslot/commit/ad4579eafe66308f2890b47836b64fa6ca853b879d36f45b781b971eb75e8206) Handle --version, --help and unknown options in pyrecslot-gui
- 🐛 [`13070bf`](https://github.com/7rikazhexde/pyrecslot/commit/13070bffb2cbaa94bae86e971e6ce617bb767d90a8ee07e1c46036af04e93cb7) Point the update link to the latest release

## 📝 Documentation

- 📝 [`2cc89ee`](https://github.com/7rikazhexde/pyrecslot/commit/2cc89eec3292c0fb2740d0d6d43438ee0d7ddeebcb16723754aa38dc4a980e47) Describe the uninstallation in the README

## 🍱 Assets

- 🍱 [`63493c8`](https://github.com/7rikazhexde/pyrecslot/commit/63493c824c8371e556d2c6f75675076f4db5c527ae905d4e26a3cef716963691) Replace the documentation screenshots and videos

# [v0.14.1](https://github.com/7rikazhexde/pyrecslot/compare/v0.14.0...v0.14.1) (2026-12-30)

## 🐛 Bug Fixes

- 🐛 [`2b289ed`](https://github.com/7rikazhexde/pyrecslot/commit/2b289edf52b473414f9793341fb1cabac9b44b5a10703df96e0f6bf383cfc308) Exit the process after the GUI closes
- 🐛 [`19ca4b5`](https://github.com/7rikazhexde/pyrecslot/commit/19ca4b58b731fa63c5373a7ed05a6eaf06719c7da8d774361e72633a2784a11b) Use the --config option in pyrecslot-gui

## 💬 Texts

- 💬 [`6fdc1e7`](https://github.com/7rikazhexde/pyrecslot/commit/6fdc1e718d6ded8458c82ef5732d8a24cf63794cc88c1263b2a70712b993d674) Describe all recorders in the help

## 📝 Documentation

- 📝 [`6e8ccc2`](https://github.com/7rikazhexde/pyrecslot/commit/6e8ccc21b7886b65215ab81e7828ded2e16bd2b3fa82a4e927a38835670b34fc) Add 0.14.0 release notes to CHANGELOG
- 📝 [`0e39bdd`](https://github.com/7rikazhexde/pyrecslot/commit/0e39bdd957687fd6226fd98cab479664dd5d3c556dbbb4674e75f5eb3f708d9b) Add the issues
- 📝 [`f97f418`](https://github.com/7rikazhexde/pyrecslot/commit/f97f418faf08b7408ec235abd7c50574735f329df8e88502740280b8c3a5984e) Update the commit links in CHANGELOG
- 📝 [`6bb4ed6`](https://github.com/7rikazhexde/pyrecslot/commit/6bb4ed6deb68ad30822987e2bf11119c54b11d28b1f7504a65c2039528ab738c) Add the contribution rules
- 📝 [`662877a`](https://github.com/7rikazhexde/pyrecslot/commit/662877aabbce58b6098b4fd2e84fadf38e28b411d5bb6a07d9a3424ac804745c) Remove the notes on earlier versions

## 🍱 Assets

- 🍱 [`155b3d3`](https://github.com/7rikazhexde/pyrecslot/commit/155b3d3430046afa7e736ca290d23bcb5f0db189951615b8e17aa2ccc9077adb) Show the supported platforms on the README banner

## 🔧 Configuration

- 🔧 [`8437dff`](https://github.com/7rikazhexde/pyrecslot/commit/8437dff1e121d752b4ef985ee923e0137df085bfcd486657a7d038f8530da8ff) Point the repository and docs URLs to pyrecslot
- 🔧 [`c457ff1`](https://github.com/7rikazhexde/pyrecslot/commit/c457ff15a5bf1072427608c40c72f7866f1c1ff5c41f99556a33b703c4fdd113) Name the PyPI package pyrecslot

## 👷 CI

- 👷 [`d23e13d`](https://github.com/7rikazhexde/pyrecslot/commit/d23e13dd51741bc0434cd9874c554a4aa8bdbb8631348e94e461e1cec114913e) Use emoji characters in release and Dependabot commits
- 👷 [`6b31f55`](https://github.com/7rikazhexde/pyrecslot/commit/6b31f55119e7681ce9b2df5db3015da9bd37d1eb19533e81f887d25e1b734dd5) Enforce the format of commit messages and issues

## 🚚 Moves and Renames

- 🚚 [`152ab3b`](https://github.com/7rikazhexde/pyrecslot/commit/152ab3b4f2fbe3f9414ffb6d965a61e828d6a256d6d40c83c1b73568259eb592) Name the project pyrecslot
- 🚚 [`9e28501`](https://github.com/7rikazhexde/pyrecslot/commit/9e28501a3b4cee6fcc2485a4b3faa6545c3023d6cf40865c28bb468801a9fd79) Rename the application and the commands to pyrecslot

# [v0.14.0](https://github.com/7rikazhexde/pyrecslot/compare/v0.13.0...v0.14.0) (2026-12-29)

## ⚠️ Before the update (macOS, from 0.11.0 or earlier)

Update recslot only while no reservation is waiting. A reservation that an earlier version has started cannot find the program that records after the update.

## 🌟 Highlights

- **Open the folders from the log:** in the log of the window, the paths of videos, folders and the config file are now links, also in warnings and errors. A click shows the file in its folder; the file itself is never opened. See [The GUI log](https://7rikazhexde.github.io/pyrecslot/gui/log/).
- **An early warning when nothing is recorded (macOS):** if the file of a window recording is still empty about 5 seconds after the start, recslot says so in the window, in the log and, if it is set up, on Discord. A protected video can be the reason; it cannot be recorded. See [The file of a recording is empty](https://7rikazhexde.github.io/pyrecslot/reference/troubleshooting/#the-file-of-a-recording-is-empty).
- **A running recording is no longer missed (Windows):** a stop, a status check or a new reservation could, in rare cases, fail to notice a recording that was running. This is fixed.
- **The right number of windows from the start:** with several windows, `/status` on Discord could answer "0 / 2" just after the start. It now gives the right number at once.

## ✨ New Features

- ✨ [`93e27d4`](https://github.com/7rikazhexde/pyrecslot/commit/93e27d4ffc7e9f4edf20718dd23eb4f3f2f1a83fe828d0c1164df1eaa6a8bc71) Make every path in the GUI log clickable

## 🐛 Bug Fixes

- 🐛 [`4be8c21`](https://github.com/7rikazhexde/pyrecslot/commit/4be8c211ad944387b2f96b55c24bccce75cc5c1ace1d828d609765d5440868a3) Warn when a macOS recording file stays empty after the start
- 🐛 [`624d4e2`](https://github.com/7rikazhexde/pyrecslot/commit/624d4e28d9be68f14f2b8d067125292448aafbb4e5ae56b90900729a7a0ec3bf) Retry reading the state file and write window counts atomically

## 📝 Documentation

- 📝 [`dd9bc14`](https://github.com/7rikazhexde/pyrecslot/commit/dd9bc14d1226ea0c501c6ee410869aa02599ee38653edc0a3acf165a7fcc7116) Add 0.13.0 release notes to CHANGELOG
- 📝 [`9cfeb6e`](https://github.com/7rikazhexde/pyrecslot/commit/9cfeb6eed3ebf591561948a73fcf92723b369050eda812b74eefc19b58b20d32) Add update instructions to each install section
- 📝 [`bf5b9f9`](https://github.com/7rikazhexde/pyrecslot/commit/bf5b9f9ca522a4fed9eedef37b01a28bd8880f4c21b24f637938d35be0e2b304) Link the test files in ARCHITECTURE.md
- 📝 [`ab69933`](https://github.com/7rikazhexde/pyrecslot/commit/ab6993347e1b6bb46cb8e5ddd6c3ee2c58704291fe65206889e030ab068e6ab5) Link the folder diagram and the file trees in ARCHITECTURE.md

## ✅ Tests

- ✅ [`7e3f957`](https://github.com/7rikazhexde/pyrecslot/commit/7e3f95742e8e296e1dce68180c9377ddf92052754d425d5363f30802c350456d) Freeze the test clock until the recordings start

## ⬆️ Dependency Upgrades

- ⬆️ [`e246786`](https://github.com/7rikazhexde/pyrecslot/commit/e2467862e938853947ec61b5f18a719aff2144de04a032b0b382ba43424c82c6) Bump the docs group in /docs with 3 updates

# [v0.13.0](https://github.com/7rikazhexde/pyrecslot/compare/v0.12.0...v0.13.0) (2026-12-29)

## ⚠️ Before the update (macOS, from 0.11.0 or earlier)

Update recslot only while no reservation is waiting. A reservation that an earlier version has started cannot find the program that records after the update.

## 🌟 Highlights

- **Record several windows at the same time:** with ffmpeg on Windows, on macOS and on Linux, recslot records up to four windows at once, each into a video of its own. In the window, choose them in one reservation, or add reservations with times of their own. In the CLI, repeat `--window`. With NVIDIA App on Windows, there is still one recording at a time. See [Record several windows](https://7rikazhexde.github.io/pyrecslot/gui/several-recordings/).
- **The sound of the recorded window only (Linux):** a recording of a window now has the sound of its app, not that of the whole PC. On Wayland, choose the app under "Sound of the window", or with `--sound-app` in the CLI.
- **No user name in the path fields:** "Move to" and "Videos to process" show the home folder as `%USERPROFILE%` on Windows and `$HOME` on macOS and Linux, as "Recording folder" does.
- **Clearer name for the status check:** the settings now call it "Status check (/status command)".

## ✨ New Features

- ✨ [`8c86ebf`](https://github.com/7rikazhexde/pyrecslot/commit/8c86ebf935d638ca8e6c91d6ed178f520bda9676be5d3a9c218f89db1d982417) Record up to four windows simultaneously on macOS
- ✨ [`bc75ce8`](https://github.com/7rikazhexde/pyrecslot/commit/bc75ce8195e214ae0dd4e9bf1c59ae3fa73b0d5b42b6a8adbb1163d81ff83a1c) Record up to four windows simultaneously on Windows
- ✨ [`05a57d9`](https://github.com/7rikazhexde/pyrecslot/commit/05a57d931884d78390b3af63fea9cf1732084dd97d6232ec686e8c5c6a703d1c) Record up to four windows simultaneously on Linux

## 🔒 Security and Privacy

- 🔒 [`3ed1361`](https://github.com/7rikazhexde/pyrecslot/commit/3ed1361937b9f745b903d8706c5ffdf679f2f226c367c686738c0c4d0fb7a686) Show the home folder as a variable in the path fields of the GUI

## 💬 Texts

- 💬 [`0c3527b`](https://github.com/7rikazhexde/pyrecslot/commit/0c3527bb2a18dfece239b9b3ea36b5486c25d95672d5f6aeaea69a996120497e) Rename the /status setting to "Status check"

## 📝 Documentation

- 📝 [`fd7e824`](https://github.com/7rikazhexde/pyrecslot/commit/fd7e824c6b3d8482a8b4c45c721a6d1acc9edb7a01c9af4831213d90d62433f0) Clarify the Privacy Policy section heading
- 📝 [`ef1fadd`](https://github.com/7rikazhexde/pyrecslot/commit/ef1fadd82a422e816e5f0290e2f9154d29d1458407258c8f9854f4fc8633fcdb) Add 0.12.0 release notes to CHANGELOG
- 📝 [`ddd7390`](https://github.com/7rikazhexde/pyrecslot/commit/ddd73906551cee1796dc58919d5c666ffd865b63b1a192bea589cdfb4d3139f9) Derive the Privacy Policy date from Git
- 📝 [`4378f7a`](https://github.com/7rikazhexde/pyrecslot/commit/4378f7aea03f96d977e9ac250199374e4f32fceea0ee0c69c527830e56f9323d) Show the last updated date from Git on every docs page

## 🍱 Assets

- 🍱 [`057dcf5`](https://github.com/7rikazhexde/pyrecslot/commit/057dcf5e1411e8a996e83082a0c6b503c9bc5ebdff629ba8a926218edd1f3b9c) Align screenshots and videos across Windows, macOS and Ubuntu

## ✅ Tests

- ✅ [`06ffd8c`](https://github.com/7rikazhexde/pyrecslot/commit/06ffd8cd437a7575f307ed3e55e2b787d7594f8a4dfc5c24546e520f62bfa98d) Extend the end time in the multi-thread reservation test

## 👷 CI

- 👷 [`066fb94`](https://github.com/7rikazhexde/pyrecslot/commit/066fb94b84725d793230b3b7cdc3ca02c2f7785f5ee3bfab142ba76887e6b276) Block personal data in commits and pull requests

# [v0.12.0](https://github.com/7rikazhexde/pyrecslot/compare/v0.11.2...v0.12.0) (2026-12-28)

## ⚠️ Before the update (macOS, from 0.11.0 or earlier)

Update recslot only while no reservation is waiting. A reservation that an earlier version has started cannot find the program that records after the update.

## 🌟 Highlights

- **Open recslot from Applications (macOS):** run `recslot app install` once, and recslot opens from the Applications folder and Spotlight, without the terminal. macOS asks for the permission to record the screen again, because it is separate from that of the terminal. `recslot app uninstall` removes the app.
- **Empty a path with one click:** in the window, "Recording folder", "Move to" and "Videos to process" show an × while they hold a path. While "Recording folder" is empty, a line below it says where recordings are saved.

## ✨ New Features

- ✨ [`a5093b5`](https://github.com/7rikazhexde/pyrecslot/commit/a5093b5a9dee61723e55813f3871b8ad18df89f9e0f0f15bc736d2dcc9f902cd) Add recslot app install for the macOS Applications folder
- ✨ [`57e16c0`](https://github.com/7rikazhexde/pyrecslot/commit/57e16c06361d5821295ec41b94a8c4c9e3b6ca7a60fbd7a3c3e159003c6d8586) Add clear buttons to the GUI path fields

## 📝 Documentation

- 📝 [`99e0534`](https://github.com/7rikazhexde/pyrecslot/commit/99e0534880d92db57ec6347318de3172b2e9e0a051a09224eb5227dbf84de490) Add 0.11.2 release notes to CHANGELOG

# [v0.11.2](https://github.com/7rikazhexde/pyrecslot/compare/v0.11.1...v0.11.2) (2026-12-27)

## ⚠️ Before the update (macOS, from 0.11.0 or earlier)

Update recslot only while no reservation is waiting. A reservation that an earlier version has started cannot find the program that records after the update.

## 🌟 Highlights

- **Try without recording:** at the end, the window now says "Tried without recording". Before, it said "Recording finished", although no video was made.

## 🐛 Bug Fixes

- 🐛 [`83d7667`](https://github.com/7rikazhexde/pyrecslot/commit/83d7667f8c8d8ac48d085b88b9387fb6163a5fbd7d6facab222d65656bde7ad8) Label dry runs as "Tried without recording"

## 📝 Documentation

- 📝 [`308622d`](https://github.com/7rikazhexde/pyrecslot/commit/308622d1107732e255c5e489023c47341c5b04bd874464c322e6e619711326a8) Define one meaning per emoji in the release notes

# [v0.11.1](https://github.com/7rikazhexde/pyrecslot/compare/v0.11.0...v0.11.1) (2026-12-27)

## ⚠️ Before the update (macOS)

Update recslot only while no reservation is waiting. A reservation that an earlier version has started cannot find the program that records after the update.

## 🌟 Highlights

- **The window works with Flet 1.2:** in 0.11.0, the field for the start time stayed hidden, and choosing a window to record ended in an error. This happens when 0.11.0 is newly installed from PyPI, not with its Windows installer. Update with `uv tool upgrade recslot`.
- **Flet 1.2.1:** the drop-down lists of the window are a little lower than before.

## 🐛 Bug Fixes

- 🐛 [`a9c9958`](https://github.com/7rikazhexde/pyrecslot/commit/a9c9958a2e171ace932953df40ccb0ec90a537239c729ff39e42452122fe45a7) Support Flet 1.2 segmented button selections

## 📝 Documentation

- 📝 [`d81cc23`](https://github.com/7rikazhexde/pyrecslot/commit/d81cc232d58141c5ff940b4ad5acf2f8a5afb81c23ccc279511a2c156afe7f7b) Add 0.11.0 release notes to CHANGELOG
- 📝 [`760ee7f`](https://github.com/7rikazhexde/pyrecslot/commit/760ee7f0abf0d4924cef6328e3eed6e0243024e19d377ea319e69ac62ab42fe3) Document that Explorer may open behind the terminal
- 📝 [`98f3ab7`](https://github.com/7rikazhexde/pyrecslot/commit/98f3ab7e6465ba1e7d89d46e7d598d435a036a8f80963560917b1078bf94f7d6) Add emoji to the CHANGELOG highlight headings
- 📝 [`46b500a`](https://github.com/7rikazhexde/pyrecslot/commit/46b500a674afa061c2dd894ca9fc9d7615419b3b2b25f867b5a03341d5810f13) Generate ARCHITECTURE.md from the imports in a commit hook

## 💡 Source Comments

- 💡 [`d049d06`](https://github.com/7rikazhexde/pyrecslot/commit/d049d0691b62ba572dd26e92277688f0725eb6c60955c907914abf29443067c2) Add Google-style docstrings to every module, class and function

## 👷 CI

- 👷 [`a40bf6e`](https://github.com/7rikazhexde/pyrecslot/commit/a40bf6e36f8bf9a0bbff2a5f954593c5736ffb459fccf8518d4321fa5620c820) Read the macOS runner of the tests from matrix.json

## ⬆️ Dependency Upgrades

- ⬆️ [`9235bcd`](https://github.com/7rikazhexde/pyrecslot/commit/9235bcda206fee01472361f779552772510c1c59c7ab7d1e9c6796b6e5f5eca6) Update Flet to 1.2.1

## 🚚 Moves and Renames

- 🚚 [`4a1d321`](https://github.com/7rikazhexde/pyrecslot/commit/4a1d32170650bd28fe0dd5ffd03e799de11b5da8108af377980df85b3b09273a) Move the source files into folders by feature
- 🚚 [`55c9f5b`](https://github.com/7rikazhexde/pyrecslot/commit/55c9f5b1b3ea5edfb5fefeb988e6c9922f61ced1160666bb8239f059379dccd9) Move the tests into folders that mirror the source files

# [v0.11.0](https://github.com/7rikazhexde/pyrecslot/compare/v0.10.0...v0.11.0) (2026-12-26)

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

The [documentation](https://7rikazhexde.github.io/pyrecslot/) has the steps for Ubuntu, Discord and the terminal.

## ✨ New Features

- ✨ [`afc569d`](https://github.com/7rikazhexde/pyrecslot/commit/afc569df7dbeac37fd8ae472098237836b72d8b0f5fc6437fcb265f2ca0eb9eb) Add recording on Linux with X11 and Wayland
- ✨ [`c332359`](https://github.com/7rikazhexde/pyrecslot/commit/c3323590c4d3412809e2719c8c1fd39bafcd3d396e56271644c8a2fb60f20c2b) Link finished videos in the terminal output and add recslot show

## 🔒 Security and Privacy

- 🔒 [`ba38ce2`](https://github.com/7rikazhexde/pyrecslot/commit/ba38ce22996e8824a4434ee90ccd2940fe1c189e966388453fe4d3e95493fa2f) Store the Discord secrets in Credential Manager on Windows

## 📝 Documentation

- 📝 [`4317f1e`](https://github.com/7rikazhexde/pyrecslot/commit/4317f1e8ce36f8edf64d514a19a46cf428cae54ca3ea2155e10e21778a4b5ace) Add 0.10.0 release notes and remove the upload script

## ✅ Tests

- ✅ [`591b711`](https://github.com/7rikazhexde/pyrecslot/commit/591b711ecb63f01ecd7466fe47db860fc3ff650633935aa9da51d7c977ca463b) Remove timing dependencies from the tests

# [v0.10.0](https://github.com/7rikazhexde/pyrecslot/compare/v0.9.0...v0.10.0) (2026-12-25)

## 🌟 Highlights

- **Recordings that were too short (ffmpeg on Windows):** fixed. When the picture stood still at the end and the window changed just after the stop, the still part at the end could be missing from the saved file. This also affects 0.9.0.
- **`--window TITLE` with input from `NUL`:** when several windows match, recslot now ends with an error instead of treating it as cancelled. This was the known issue of 0.9.0.
- **Crop frame:** after drawing the frame, move it, drag its edges and corners, or use the arrow keys.
- **Black part of the picture:** recslot warns when a part of the picture is black, as a protected video in a browser is. The recording goes on.
- **Free disk space:** recslot warns when the disk looks too small for the recording, when reserving and while recording.

Both warnings appear in the log and the GUI, and on Discord if notifications are set up. They are estimates, so nothing is stopped.

## ✨ New Features

- ✨ [`fcca8e7`](https://github.com/7rikazhexde/pyrecslot/commit/fcca8e74f3728004497f7f775db4de52e8dc15c51091adf9a7591708589d7ea1) Warn when free disk space is too low for the recording
- ✨ [`8cfc898`](https://github.com/7rikazhexde/pyrecslot/commit/8cfc8980f948e0081a9d4ea8d42491d3bf6b4919c15ac7d71af10a47921d2109) Make the crop frame adjustable and warn about black areas

## 🐛 Bug Fixes

- 🐛 [`66982dc`](https://github.com/7rikazhexde/pyrecslot/commit/66982dcc913f3fd221b9e9a673faa96fda037729a226bdaca657c1d0990f6152) Exit with an error when several windows match and stdin is NUL

## 📝 Documentation

- 📝 [`a80bfc6`](https://github.com/7rikazhexde/pyrecslot/commit/a80bfc6df4b8e4678b9f711184466778aa1c8b7483b7b2ebb24e17ca6a756566) Update the docs for 0.9.0 and describe its behavior changes
- 📝 [`7b503c0`](https://github.com/7rikazhexde/pyrecslot/commit/7b503c0d943b7502b6fc47a3799331b8a90eb2131bd7ffde9d747448efc31e00) Add a network connections diagram to the privacy page
- 📝 [`67a624f`](https://github.com/7rikazhexde/pyrecslot/commit/67a624f24cd64de5a7f84997d3d64ab01950dde2fe87bcfb2bbbd6aa0ba81cf5) Label inside and outside in the connections diagram title
- 📝 [`4a1dc03`](https://github.com/7rikazhexde/pyrecslot/commit/4a1dc034e6519b6ae87e1fdd225dc5782123e4ae7f230bc710cb99b8a450e8f2) Rename the privacy page to Privacy Policy and add a contact
- 📝 [`e926dee`](https://github.com/7rikazhexde/pyrecslot/commit/e926deef12bb07daf1c9ce31d3e9f43e2b30f5b771d9d92cf54f1fa97e583be2) Move the policy to /privacy-policy and add the X account
- 📝 [`d8743d5`](https://github.com/7rikazhexde/pyrecslot/commit/d8743d5cc95d75921dd9ae3b92398dcb82f297bbec48c3aed7fc5e6c3aaac57a) Accept policy questions by direct message on X
- 📝 [`0ace8cf`](https://github.com/7rikazhexde/pyrecslot/commit/0ace8cfdf22a332c3dd610d69a6675053c8d48345dd1d4032f88acb7c2e11e22) Accept project inquiries by direct message on X
- 📝 [`a8533dc`](https://github.com/7rikazhexde/pyrecslot/commit/a8533dccd229617a7db169eaf963f0a175dd7bf3c455c2e3020314cff5053761) Request direct messages in the contact section
- 📝 [`aa00e78`](https://github.com/7rikazhexde/pyrecslot/commit/aa00e78ef81fd8f764db66a10d2f2ba17b1eec535b2097812e4662fcb32ad968) Link the Privacy Policy in the README
- 📝 [`d7feac3`](https://github.com/7rikazhexde/pyrecslot/commit/d7feac3a03bae25a8e5209e9f61ecc11f02804d83ee334696dfda7bbae7914b6) Summarize the Privacy Policy in the README with its diagram title
- 📝 [`335e9bd`](https://github.com/7rikazhexde/pyrecslot/commit/335e9bdbc5451d8297636d65b22de34d96075029d3c71c8d3d3f82d7cb987614) Document why the macOS CI job runs on Intel

## ✅ Tests

- ✅ [`4029fb5`](https://github.com/7rikazhexde/pyrecslot/commit/4029fb5d8a785000ba0a56c3927bce9019955974213e0ba6f88b21a7968fb94c) Wait for the recording to start before the tests stop it

## 👷 CI

- 👷 [`68d0fef`](https://github.com/7rikazhexde/pyrecslot/commit/68d0feff814ec6a3c923a6d5543f2aa4550c8d5e5ef44cec70420e7e4fbcdda9) Publish to PyPI from GitHub Actions with Trusted Publishing
- 👷 [`a914da1`](https://github.com/7rikazhexde/pyrecslot/commit/a914da1ae3fb1411bc19a5744ae99d723777ef3d1584e7c9a66ef082af6e9b26) Run the macOS CI job on Intel runners

# [v0.9.0](https://github.com/7rikazhexde/pyrecslot/compare/v0.8.0...v0.9.0) (2026-12-23)

## ⚠️ Changed behavior on Windows

`--window TITLE` no longer takes the window in front when several windows match.

- In a terminal, recslot shows a list of the matching windows to choose from.
- Where no list can be shown, such as in a script, the only match on the screen is recorded. If several are on the screen, recslot ends with an error.
- **Known issue:** with input from `NUL` (`< NUL`), several matches are treated as cancelled (exit code 3), and nothing is recorded.

In scripts, give a title that matches only one window.

## ✨ New Features

- ✨ [`398f90f`](https://github.com/7rikazhexde/pyrecslot/commit/398f90faadb8974f91b3181a5ac0a672b156134ca11db890b9c2b032ecd03885) Add a ScreenCaptureKit recorder for macOS
- ✨ [`8737872`](https://github.com/7rikazhexde/pyrecslot/commit/87378726566c82f2c25eb49a9952d9816cacede07c3c3093a6db77a022a3d962) Add interactive window selection to recslot run --window
- ✨ [`d61f1ce`](https://github.com/7rikazhexde/pyrecslot/commit/d61f1ce469bd5b7612dcc11af9c3727c7c59810b5b1dc28ff3025d901e8cd085) Add a scrollable window picker in the terminal
- ✨ [`ce9b093`](https://github.com/7rikazhexde/pyrecslot/commit/ce9b09319364af9ff8fd2add05b9e58800a9091a6e3b24ba2e675ea6ba377d06) Update window titles live in the picker
- ✨ [`9924ede`](https://github.com/7rikazhexde/pyrecslot/commit/9924ede67c37aacbd2daf7822dca56027fb4411f7bb64ba054d93f7c2975d4fb) Prevent sleep with caffeinate on macOS and add macOS-specific help
- ✨ [`d2ef02a`](https://github.com/7rikazhexde/pyrecslot/commit/d2ef02aa954ad2c3c13a1e5886c9885fb75f114dee87f0aed6808df16220b5d4) List macOS displays and windows in the GUI
- ✨ [`a05c08f`](https://github.com/7rikazhexde/pyrecslot/commit/a05c08f4fc152e044c4262761e9009d79ec7704b4b1921145452ac0e5769f5b4) Reveal recordings in Finder on macOS
- ✨ [`4a65075`](https://github.com/7rikazhexde/pyrecslot/commit/4a650750f0acb8ce785f3809dd1d9fa38997c3b918215a89caa7b622fcd0d2a8) Add macOS-specific messages and accept full-width digits in times
- ✨ [`fcc7b4a`](https://github.com/7rikazhexde/pyrecslot/commit/fcc7b4a6899f79750af6a5d9aa9d05b43171fb4cb9aac389967a4cba6430ef67) Use the preferred macOS language and add --lang to recslot-gui
- ✨ [`2996cfe`](https://github.com/7rikazhexde/pyrecslot/commit/2996cfee220ba9ec839bd67571e739b4a27926b3c96608b6d66ca5062ae946ca) Crop and resize with VideoToolbox on macOS
- ✨ [`c9f7539`](https://github.com/7rikazhexde/pyrecslot/commit/c9f753973ecc5f6865d8a0f0b4f5b96f0a0399db7b090301a5223f38348b940b) Add an option to mute the output while recording on macOS

## 🐛 Bug Fixes

- 🐛 [`3cee5e7`](https://github.com/7rikazhexde/pyrecslot/commit/3cee5e76d77b1dc05823594dccfdc18d4ac74c97d56501ae9fe9fcd586809840) Run the GUI and the tests on macOS
- 🐛 [`ba01a59`](https://github.com/7rikazhexde/pyrecslot/commit/ba01a5963b851a5511553c34cead6908af7619a5320ca5bf82e9aa2d27414c18) Use native macOS dialogs for folders and videos
- 🐛 [`9529183`](https://github.com/7rikazhexde/pyrecslot/commit/9529183cca57469afa3fe029e97095b726949853dc5e8c0d11a6a36601ed776a) Exclude the launching terminal from window matching
- 🐛 [`750e203`](https://github.com/7rikazhexde/pyrecslot/commit/750e203e3adda52c32f7a80cdc1ffc9ff3c847ccfa1aa70436d4e8bbd0274438) Retry deleting the state file while another process has it open
- 🐛 [`1e7981b`](https://github.com/7rikazhexde/pyrecslot/commit/1e7981b4fc258768ae773ced52ffea11a506e39bec37c715bf8110cefc08a073) Wrap the Japanese help text by display width
- 🐛 [`bd1a297`](https://github.com/7rikazhexde/pyrecslot/commit/bd1a297c9a2d0024739710f94bf408f2e5ba5b804af41efb2581c2612cdcf167) Record with ScreenCaptureKit in a separate process on macOS
- 🐛 [`0f6bdcc`](https://github.com/7rikazhexde/pyrecslot/commit/0f6bdcc490ee50d9672b35af38f54fe34dbfa80b7685c3271f73af30e85da784) Preserve frame timestamps when cropping and resizing on macOS
- 🐛 [`f714bff`](https://github.com/7rikazhexde/pyrecslot/commit/f714bff56ee0d44607fabbc920266153c902a501e4490a3f8a6bb490527d550a) Show the macOS product name and version in the Versions dialog
- 🐛 [`1333672`](https://github.com/7rikazhexde/pyrecslot/commit/1333672bb2de6a1f9917b1d5791a1dd3c443af2df3c6df243fe6f586f3365040) Detect recordings ended by macOS and hide the home folder

## 🔒 Security and Privacy

- 🔒 [`e54e505`](https://github.com/7rikazhexde/pyrecslot/commit/e54e5059d4c071fc9b707d9ff75e0bb5f9487b97b997d8c6df77efbf3b46922b) Override css-select and domutils in the docs site
- 🔒 [`613e0b8`](https://github.com/7rikazhexde/pyrecslot/commit/613e0b869751e03dc187667dfd48d757f1cba6e3236b629de08af848db641d48) Show the home folder as $HOME on macOS
- 🔒 [`ee77968`](https://github.com/7rikazhexde/pyrecslot/commit/ee77968e410fe871efe402f73959b7724c8f17270b74fec5402797bd701579cf) Store the webhook URL and the bot token in the macOS keychain
- 🔒 [`ecf3c54`](https://github.com/7rikazhexde/pyrecslot/commit/ecf3c54d5d85e50e14b1c597298e83d420767ac52a064f4fd4dcd243d7b6f746) Mask the webhook URL in every notification error

## 💄 UI and Style

- 💄 [`4797b61`](https://github.com/7rikazhexde/pyrecslot/commit/4797b61c4a2ed32c2f9da4df73dd6e0f63942ff3271f91eea23a31af3e8d4c53) Give the macOS GUI app its own name and icon
- 💄 [`640413a`](https://github.com/7rikazhexde/pyrecslot/commit/640413a8ab078aaf77f82f793513acd95df5cb5610deca4db5e594b691d7e1ec) Match the width of the macOS dialog screenshots to Windows

## 💬 Texts

- 💬 [`8d3c1cb`](https://github.com/7rikazhexde/pyrecslot/commit/8d3c1cb67d378eb1a743fdc8ee83a5117b46bf6c508e14afd37231e0cd49d172) State in the recorder form that macOS audio includes all sources
- 💬 [`0189204`](https://github.com/7rikazhexde/pyrecslot/commit/0189204d710b37f22b543dc120d86f0e12b488399c3cccc5b5071c3f58718684) Update the Japanese audio tooltip to mention all sources
- 💬 [`37b1a84`](https://github.com/7rikazhexde/pyrecslot/commit/37b1a84cb7ea2038baaf995a92e102a37531ff661ef0e4fc5f0fae710e0c6551) Explain black window corners in the crop dialog on macOS

## 🌐 Internationalization

- 🌐 [`760e802`](https://github.com/7rikazhexde/pyrecslot/commit/760e802d4895abb5dd02b49ca831675c66a1a23bf0a211c4fc1b97c3e418e154) Localize the native macOS dialogs
- 🌐 [`c18dded`](https://github.com/7rikazhexde/pyrecslot/commit/c18dded0cf9895a52434d31fb134af4f12dde7d4b56aafeaf8fa68adb840f1c1) Show folder dialogs from a localized helper app on macOS

## 📝 Documentation

- 📝 [`4b53cd9`](https://github.com/7rikazhexde/pyrecslot/commit/4b53cd9082a76f9236ef49feff2debd7d6061448650500d89b8a06d06ce26ca3) Document macOS usage and add macOS to CI
- 📝 [`9dc13e7`](https://github.com/7rikazhexde/pyrecslot/commit/9dc13e779ac995e780ab660a0eff5d45169ad526d81885a2b1b8e09ca9ac119c) Document Windows and macOS side by side
- 📝 [`2317ea0`](https://github.com/7rikazhexde/pyrecslot/commit/2317ea0ce55daf5c95b5c137a4086e071017da8d3632da9c262144a51ca6fb9e) Document black window corners in macOS recordings
- 📝 [`4ad35c0`](https://github.com/7rikazhexde/pyrecslot/commit/4ad35c07104277badec0bd2628092b406c79599ff3b0122b2a8eba5c9be742eb) Add macOS to the platform badge and the package description

## 🍱 Assets

- 🍱 [`3a823b1`](https://github.com/7rikazhexde/pyrecslot/commit/3a823b17ac606342b835b48699ae10e2b2e98acfb86570e70067d5d4bb5a5ac1) Add macOS screenshots and videos to the docs

## 🔨 Development Scripts

- 🔨 [`1c68b91`](https://github.com/7rikazhexde/pyrecslot/commit/1c68b91d47ab1977da2830f33177ed914e234cbe3bf8df5895e1496d965ff26d) Add a ScreenCaptureKit recording trial script for macOS
- 🔨 [`8b6e760`](https://github.com/7rikazhexde/pyrecslot/commit/8b6e7604edbda6abe12c14c1950b580119ca0586791f9e255fba2016d0b0c10d) Add an option to hide the mouse pointer in the trial
- 🔨 [`7b9fddd`](https://github.com/7rikazhexde/pyrecslot/commit/7b9fddd411d91da2bbe9a8b595a3363ffbf9f5851424d2767b7ae01a44258b6d) Hide the mouse pointer by default in the trial

## 👷 CI

- 👷 [`6f0a2ce`](https://github.com/7rikazhexde/pyrecslot/commit/6f0a2ce06434747b0a482bba3fa47fd671b7e3486d1e26a45d8b1262d1067ade) Publish releases only with attached and attested files
- 👷 [`9729e18`](https://github.com/7rikazhexde/pyrecslot/commit/9729e1832646895f16766469d3478ae00756f5c78716f96c55a9a36e089fdcac) Run the macOS CI job on Python 3.14 only
- 👷 [`1c0f959`](https://github.com/7rikazhexde/pyrecslot/commit/1c0f959dfeb6321e48ac9894ae78e3e1be610b31b62917a2a815ee01659ff53d) Make the macOS tests optional for merging

# [v0.8.0](https://github.com/7rikazhexde/pyrecslot/compare/v0.7.1...v0.8.0) (2026-12-22)

## ✨ New Features

- ✨ [`7676b5e`](https://github.com/7rikazhexde/pyrecslot/commit/7676b5e1cca270f69455fd9e2f95569cf1bcf7d73c431668eed0eef5d0619b2e) Record a window or a display with ffmpeg
- ✨ [`dd47541`](https://github.com/7rikazhexde/pyrecslot/commit/dd475412c47d356bc770776773c1140284831b3a6bc6d4bdd466afd457e13ee0) Show the active recorder in the status output
- ✨ [`4ae165b`](https://github.com/7rikazhexde/pyrecslot/commit/4ae165b46d9d851d879dfd0905f71c914cd26a181b60a525a1d16bf90c92e93f) Make the recording error banner dismissible

## 🐛 Bug Fixes

- 🐛 [`71d7001`](https://github.com/7rikazhexde/pyrecslot/commit/71d7001f4eaaa2560e2d93348264caba4997e038b8ec2c199bd4c2172b8e2949) Update the past start time message every second

## 💄 UI and Style

- 💄 [`c08f9e1`](https://github.com/7rikazhexde/pyrecslot/commit/c08f9e155e39f8fbe27d251532593d58cdd9136c40686340647a75adb8e9b33d) Show the audio note as a tooltip on its field

## 💬 Texts

- 💬 [`127f85e`](https://github.com/7rikazhexde/pyrecslot/commit/127f85e2a779ec8dc31f869155939fc772b6cae2e094de3fe76aa67adb124eec) Add a note on per-process audio to the recorder form

## 📝 Documentation

- 📝 [`8192a50`](https://github.com/7rikazhexde/pyrecslot/commit/8192a50aeb139b1d63f46ed4ecd8d60bd60a200ecccd21fd7a1a43d45034f222) Document start times up to 60 seconds in the past
- 📝 [`5d89d8d`](https://github.com/7rikazhexde/pyrecslot/commit/5d89d8dbc80de0a5f6276c4d8d3851838df0bce83954de0868e218ffbd4ccca3) Add a diagram of how start and end times are resolved
- 📝 [`ac5a1fd`](https://github.com/7rikazhexde/pyrecslot/commit/ac5a1fd2dfde602cfe1dceefaffcbbe5e90ff8f5ac0223875a03060a173f36a8) Redraw the time rule diagram on a common time axis
- 📝 [`765f53a`](https://github.com/7rikazhexde/pyrecslot/commit/765f53aefb11243c27cfe4cd6659a8d2c805b638317ad9a63e3857a184c5ff6a) Show all start and stop combinations in the time diagram
- 📝 [`f23c6bf`](https://github.com/7rikazhexde/pyrecslot/commit/f23c6bf83b7334007d3bf110a4187d3577fbfd92deec2fc451c32b9a15dd7292) Document recording with ffmpeg
- 📝 [`4ffc4e8`](https://github.com/7rikazhexde/pyrecslot/commit/4ffc4e88c6fbde03a735196da211f0eb45417df294230969cba48660241eea3b) Document per-process audio capture with ffmpeg
- 📝 [`b708d19`](https://github.com/7rikazhexde/pyrecslot/commit/b708d196f3f3e69b61ffffdd497af04cb7af8cf4d108b8ed3f5eb0bc3450d15f) Add per-window audio to the ffmpeg limitations

## 🍱 Assets

- 🍱 [`1947e31`](https://github.com/7rikazhexde/pyrecslot/commit/1947e318e2b9e3890b778b4c3b09f3838faac9a05718ea8bf31a9635e37c71da) Update the About and Versions screenshots to 0.7.1

## ⬆️ Dependency Upgrades

- ⬆️ [`678990f`](https://github.com/7rikazhexde/pyrecslot/commit/678990f11b87b77560d18def41e255b3372db73d6a76c9923eb90521349c39bd) Bump actions/upload-pages-artifact
- ⬆️ [`feec898`](https://github.com/7rikazhexde/pyrecslot/commit/feec898f1e62f72818f91937b30c6466773934105280f57c7618e90a2816b6b8) Bump ruff from 0.17.7 to 0.17.8 in the dependencies group

# [v0.7.1](https://github.com/7rikazhexde/pyrecslot/compare/v0.7.0...v0.7.1) (2026-12-21)

## 🐛 Bug Fixes

- 🐛 [`6342326`](https://github.com/7rikazhexde/pyrecslot/commit/6342326666e947e24560d6269ed9cf057f1fe863b313381ab02c1755d9c08035) Retry replacing the state file while another process has it open

## 💡 Source Comments

- 💡 [`2811c51`](https://github.com/7rikazhexde/pyrecslot/commit/2811c51248922513ee1cda85cb83bf987f4bb9f6af872ffd3137cd9366d3fa2c) Add docstrings to every test file and test

## 🍱 Assets

- 🍱 [`df4035c`](https://github.com/7rikazhexde/pyrecslot/commit/df4035ce53ab03a248d9533692027cf32b866155b7bc4989a8c09f31a2522c65) Update docs screenshots and videos to 0.7.0

# [v0.7.0](https://github.com/7rikazhexde/pyrecslot/compare/v0.6.1...v0.7.0) (2026-12-21)

## ✨ New Features

- ✨ [`1f6a994`](https://github.com/7rikazhexde/pyrecslot/commit/1f6a994e3aa94e47244cc3d4cb6a517a59bb2350c68d3352744bb441de35e57c) Read the recording folder from NVIDIA App and show it as a link

# [v0.6.1](https://github.com/7rikazhexde/pyrecslot/compare/v0.6.0...v0.6.1) (2026-12-21)

## 🐛 Bug Fixes

- 🐛 [`aa83ef4`](https://github.com/7rikazhexde/pyrecslot/commit/aa83ef49a3b8dffe589e15edd2af351ae9d2db6ba02af6075f168a0b4459cc1a) Retry notifications and find recordings in the output folder

## 🍱 Assets

- 🍱 [`3432f91`](https://github.com/7rikazhexde/pyrecslot/commit/3432f91cbb85b6da3e8414514f842061856932a369cf8e11b28fa7caa6172072) Update docs screenshots and videos to 0.6.0

## 👷 CI

- 👷 [`8ba02a3`](https://github.com/7rikazhexde/pyrecslot/commit/8ba02a3a3d6a9f3a4a8d2dea5ae061443e18f1c3192acfe308724013d342c22e) Set UV_LINK_MODE=copy on the runners
- 👷 [`8678d4d`](https://github.com/7rikazhexde/pyrecslot/commit/8678d4de7b10e21b6aef15f72cb729ada6ff8f81de67b9dc8c878eb1ad334ecd) Push release commits with a GitHub App token
- 👷 [`26c0078`](https://github.com/7rikazhexde/pyrecslot/commit/26c0078854d1ce962f27e25d38b4426587efc17ed063a2666be2755cb0469f67) Create the release App token from the client ID

# [v0.6.0](https://github.com/7rikazhexde/pyrecslot/compare/v0.5.2...v0.6.0) (2026-12-21)

## ✨ New Features

- ✨ [`9fc2400`](https://github.com/7rikazhexde/pyrecslot/commit/9fc24005733d69ee379d9eed85522e297e6b2c1e2e2fbebe2c6ccdfe300e9c2d) Copy file names from the list and mark deleted videos
- ✨ [`25a38a4`](https://github.com/7rikazhexde/pyrecslot/commit/25a38a40e734c431c3ed9d3de27b47b1b5ef87bfb96c696bf626271c1b6ad31d) Add a Discord bot that answers /status with the recording state

## 👷 CI

- 👷 [`fa291b6`](https://github.com/7rikazhexde/pyrecslot/commit/fa291b6633e2cb1f980e3bb568c79e0c9e2dd669ad38eabe1b98ac51c52d32bd) Install the GUI extra in the installer workflow
- 👷 [`4303d2d`](https://github.com/7rikazhexde/pyrecslot/commit/4303d2d22ff06f88f9d306d4da18104bbbf08b13f2d77283f3fa4183ca4553e3) Block secrets and personal data in commits

# [v0.5.2](https://github.com/7rikazhexde/pyrecslot/compare/v0.5.1...v0.5.2) (2026-12-20)

## 🐛 Bug Fixes

- 🐛 [`a5d2a9e`](https://github.com/7rikazhexde/pyrecslot/commit/a5d2a9e7902300056dee73ab6d470cd428477a235fc7274e458f96c1eb3f3932) Show processed file names and fit the crop selection screen
- 🐛 [`8d6bdd6`](https://github.com/7rikazhexde/pyrecslot/commit/8d6bdd64b73fb06c7274300bb797d6f12b846ecf4d8dbd0cc59538dd980f3537) Detect a recording that stops before its planned end

## 🍱 Assets

- 🍱 [`d7024ef`](https://github.com/7rikazhexde/pyrecslot/commit/d7024ef76199d10fb300aeac35d554621e1a6a58c85f72b4b62f8f3c51b896a1) Update docs screenshots and videos to the 0.5.1 form

# [v0.5.1](https://github.com/7rikazhexde/pyrecslot/compare/v0.5.0...v0.5.1) (2026-12-19)

## 🐛 Bug Fixes

- 🐛 [`f83e946`](https://github.com/7rikazhexde/pyrecslot/commit/f83e9461ca80ca8fc384cba1257ea93c7ee72cbd6c6b8e1827bd0ab48a5859eb) Fix layout shifts of the start and stop selectors in the GUI form
- 🐛 [`5d0fb71`](https://github.com/7rikazhexde/pyrecslot/commit/5d0fb71925517b1e974e53f69186843a83875d40097533a2f3ec32fee3e17aa5) Show in the GUI when an end time falls on the next day
- 🐛 [`ab6eb74`](https://github.com/7rikazhexde/pyrecslot/commit/ab6eb74f80873ac45f92f876c8a930a295f283531a55d1f27142f93b68c57a90) Mark a next-day end time while it is being typed
- 🐛 [`18dea3e`](https://github.com/7rikazhexde/pyrecslot/commit/18dea3e0668ccdd877d50ae2034f34f989beea7ef767b9f3bcc93bdad2069463) Validate the times in the GUI form while they are typed
- 🐛 [`f88224d`](https://github.com/7rikazhexde/pyrecslot/commit/f88224d55596f182f33df91f37c52d57e92552a25a2a22418313d36d54ce0174) Warn about short recordings and next-day end times

## 🍱 Assets

- 🍱 [`4baca44`](https://github.com/7rikazhexde/pyrecslot/commit/4baca44462f0b096d10c42ad19ca23e665c088e589c797a153de93d4519b6679) Update docs screenshots to 0.5.0 with the cancel button
- 🍱 [`a9e7253`](https://github.com/7rikazhexde/pyrecslot/commit/a9e72538bc66b18296d8ea7b6cdc7aa8387c46ab30fddd453fcabff8847a1787) Update the reservation and README videos with the cancel button

# [v0.5.0](https://github.com/7rikazhexde/pyrecslot/compare/v0.4.1...v0.5.0) (2026-12-19)

## ✨ New Features

- ✨ [`6b8ccf6`](https://github.com/7rikazhexde/pyrecslot/commit/6b8ccf68f7f1fc8d295107d5724567afe4eea36df1b2d27bafd8ba26d09ea05e) Cancel the processing of a single video from the queue list

## 📝 Documentation

- 📝 [`b314bc6`](https://github.com/7rikazhexde/pyrecslot/commit/b314bc6e5e34770a4bfb1b30691545e7137b48c48af9e4cedf79100256a13702) Add a quick start to the README and describe each command example
- 📝 [`39b457c`](https://github.com/7rikazhexde/pyrecslot/commit/39b457c482d017f1e537b7c00408f58db292cc6b52a367421f29999685afc3b8) Use a GitHub alert for the caution in the README

## 🍱 Assets

- 🍱 [`608a00c`](https://github.com/7rikazhexde/pyrecslot/commit/608a00cc7dabdc4942be2ef97043d24845c0b4e72cfa101be08791655edf9151) Update docs screenshots to 0.4.1

## 📈 Analytics

- 📈 [`ee4de2c`](https://github.com/7rikazhexde/pyrecslot/commit/ee4de2c250721285c3150a382b275df1d0cbd0228d3254a827d64ddcdc22e04c) Add consent-based Google Analytics to the docs

## 🔧 Configuration

- 🔧 [`7b2a698`](https://github.com/7rikazhexde/pyrecslot/commit/7b2a698d064db2b4b73bbc6137f64703a3135906feb7711e8c96466cbf3bc9f9) Run markdownlint serially in pre-commit
- 🔧 [`98f4216`](https://github.com/7rikazhexde/pyrecslot/commit/98f4216e9a566dacf145f0d5f93b3fdfe4dc2546f02ace59742cdf69e04a99a3) Replace pre-commit with prek

# [v0.4.1](https://github.com/7rikazhexde/pyrecslot/compare/v0.4.0...v0.4.1) (2026-12-19)

## 💬 Texts

- 💬 [`9bc40f1`](https://github.com/7rikazhexde/pyrecslot/commit/9bc40f1a3e12257642517280879f6f0c3392640797b05e0ce541cfdf16d6e0b0) Break the Japanese installer message for a running recslot
- 💬 [`282fba6`](https://github.com/7rikazhexde/pyrecslot/commit/282fba67998f42e270c73a8012377b948f08420f435508be181458fc1b1eaa0b) Reword the crop and resize descriptions in the CLI help
- 💬 [`23ad614`](https://github.com/7rikazhexde/pyrecslot/commit/23ad614e371c5e243e8dc48f698ceeca2af93e6bf6b8905bc662f4d3a061cf8c) State in the help and docs that NVIDIA App performs the recording
- 💬 [`a4a4d52`](https://github.com/7rikazhexde/pyrecslot/commit/a4a4d521cc07bbbda4f1d507184e6d83c29e19410395e647083cabd0ffba636c) Add an introductory sentence to both installer license pages
- 💬 [`89a7535`](https://github.com/7rikazhexde/pyrecslot/commit/89a753551c127b83a33aa3396f5373e93731db32344f88392ed8f8e353103a96) Describe recslot stop before and during a recording in the help

## 🌐 Internationalization

- 🌐 [`f18d14a`](https://github.com/7rikazhexde/pyrecslot/commit/f18d14a0f3e15afc06ef1997f80974292a518cda82e5bf0c3eb4de119f0425a3) Add a Japanese license page to the Japanese installer

## 📝 Documentation

- 📝 [`c7d496a`](https://github.com/7rikazhexde/pyrecslot/commit/c7d496afeec29ca09619d913e6ed0447d356da27dd8c41eda4ae3d96c0437c01) Use the same license statement in the READMEs and the docs

## 🍱 Assets

- 🍱 [`ea84d85`](https://github.com/7rikazhexde/pyrecslot/commit/ea84d855cac4d4a367b3e1012a9ca82cad45bb31bdd4957f9a4c0b4319071f77) Update docs screenshots to 0.4.0

# [v0.4.0](https://github.com/7rikazhexde/pyrecslot/compare/v0.3.0...v0.4.0) (2026-12-19)

## ✨ New Features

- ✨ [`68f1d86`](https://github.com/7rikazhexde/pyrecslot/commit/68f1d8627bc2ac78f32f142bfa2cbcba876ad5b6822f518254dec63423fa5d79) Show a link to the release page when a newer version is available

## 🐛 Bug Fixes

- 🐛 [`ccc1370`](https://github.com/7rikazhexde/pyrecslot/commit/ccc13708c8c9e1e5cd8f333b99327a82a8e5795be2634391401c7346d43a0973) Prevent HTTPS requests from crashing when SSLKEYLOGFILE is set

## 📝 Documentation

- 📝 [`249ef2b`](https://github.com/7rikazhexde/pyrecslot/commit/249ef2b48a118d06259673cdac1d438ce3fba9e21d91f12a70ab6056abe0a619) Rewrite the setup docs and the README, and remove install.ps1
- 📝 [`b2342c1`](https://github.com/7rikazhexde/pyrecslot/commit/b2342c131051c1ea6806341bcda297a03434f0dea5d7765beacc1b1df0dc59a5) Document installing the GUI with uv

## 🍱 Assets

- 🍱 [`91cd87f`](https://github.com/7rikazhexde/pyrecslot/commit/91cd87f3ee898d7a8d571abc49a6b692ff47ac646e97d7273bc6cfa783968af4) Update docs screenshots to 0.3.0
- 🍱 [`7242845`](https://github.com/7rikazhexde/pyrecslot/commit/72428458388d743770bea772ea840f8ae9165cf605fa924eede5786c3e43edc5) Add a demo animation to both READMEs

# [v0.3.0](https://github.com/7rikazhexde/pyrecslot/compare/v0.2.0...v0.3.0) (2026-12-19)

## ✨ New Features

- ✨ [`1a673f6`](https://github.com/7rikazhexde/pyrecslot/commit/1a673f65d7bcb07584e58849bea7f7bc63b91c00f8f981a896e6fa7c77698f0a) Add snapshot() to the crop queue for job state and progress
- ✨ [`84f873e`](https://github.com/7rikazhexde/pyrecslot/commit/84f873e6f720875923344adf72c12d94255abddf0f648c92d45bf1608f0959be) Add a processing queue view and a collapsible log
- ✨ [`fc328f9`](https://github.com/7rikazhexde/pyrecslot/commit/fc328f9ed78f60d6963c6540efbcb02d29fee3d509b1837aea7965a7b644024b) Show the active recording in a compact queue list
- ✨ [`967d011`](https://github.com/7rikazhexde/pyrecslot/commit/967d011be04f38f6b0f48f90ab4b40c6a01ed9485d9ab921090f13b578140eb7) Show sizes and a file button on finished videos
- ✨ [`3a1e12e`](https://github.com/7rikazhexde/pyrecslot/commit/3a1e12ebc136fb74f6df33f9e50766cffc771f9674c8a69b20e217d809c36261) Distinguish saving and stopped recordings in the list

## 🐛 Bug Fixes

- 🐛 [`e5f3415`](https://github.com/7rikazhexde/pyrecslot/commit/e5f341584b479e8b8990b96783a7c46516831324e5fc3d4bc62c08a706d0185f) Send the start key on time with a large recording folder
- 🐛 [`dacdf5a`](https://github.com/7rikazhexde/pyrecslot/commit/dacdf5a284cef8dfe4d3ae6fc69d2524207e6cca6cff1511f9a3bda1c36a5b49) Mark a recording moved by --output as recorded in the list
- 🐛 [`9379c17`](https://github.com/7rikazhexde/pyrecslot/commit/9379c17551109ce10c5020a7ea5cac47539fe4b0c5a7e8f4da11b5faa561aa8e) Keep finished recordings in the list until it is cleared
- 🐛 [`0fcae4c`](https://github.com/7rikazhexde/pyrecslot/commit/0fcae4c41b59cd84c90812b1b82e50d480b44d52856c9d1892bf3277ea5aac02) Stop the countdown when a recording is stopped manually

## 💄 UI and Style

- 💄 [`221f535`](https://github.com/7rikazhexde/pyrecslot/commit/221f535c25ce129f44711f2b39036b279c1ab25aadaf571c02f8056a60b6724f) Keep the running job visible in a short window
- 💄 [`8adaf33`](https://github.com/7rikazhexde/pyrecslot/commit/8adaf330db16bf173f0a874ec992abcbe260b72a5aba64317da0b2ec0d95463b) Set a minimum window width that keeps labels on one line

## 📝 Documentation

- 📝 [`f4e74bb`](https://github.com/7rikazhexde/pyrecslot/commit/f4e74bba26bcee823001c271dee5fc62d8cb950889e71109dc802b6967080eec) Document the queue list and the collapsible log

## 🍱 Assets

- 🍱 [`f545062`](https://github.com/7rikazhexde/pyrecslot/commit/f5450623784fe3f823869dd1228adce6cee50c7e93cacd4d01d1a6a9139d4f84) Make the corners of dialog screenshots transparent
- 🍱 [`c7d7e0e`](https://github.com/7rikazhexde/pyrecslot/commit/c7d7e0efeb8cf7894b4840cbc11fba1d68c2fc511413705c8108dc8fde0b3029) Update docs screenshots and videos for the new window layout
- 🍱 [`5defc56`](https://github.com/7rikazhexde/pyrecslot/commit/5defc561f0e3a45b69a5460dd03366cac90d10618777555ee4f51489831e1346) Update the reservation videos for the new window layout
- 🍱 [`a1c3edf`](https://github.com/7rikazhexde/pyrecslot/commit/a1c3edfccbaa4948a85e2f8b7547c6a580e4081948c4146bd7513671da206bc5) Update docs screenshots and videos for the final queue list

## ✅ Tests

- ✅ [`16d9224`](https://github.com/7rikazhexde/pyrecslot/commit/16d92243bc1eec60d3aa6f8ddc092b0fa61b4dee4819f225fac2ccd2fdbed2a3) Add characterization tests for the GUI window

# [v0.2.0](https://github.com/7rikazhexde/pyrecslot/compare/v0.1.1...v0.2.0) (2026-12-18)

## ✨ New Features

- ✨ [`f30ba90`](https://github.com/7rikazhexde/pyrecslot/commit/f30ba90352927ab2d6d774721600861781f279b96c4b347159cfdd48c5df9ca1) Add a PowerShell install script
- ✨ [`680cd71`](https://github.com/7rikazhexde/pyrecslot/commit/680cd71fb3bc3c9e5d66919d1f2d2b071c931cf63dead467200eaf4d76a30d64) Build a Windows installer on each release
- ✨ [`0327ee6`](https://github.com/7rikazhexde/pyrecslot/commit/0327ee6d4bb556fe031a0414ee24022e748f269797db1bc08dd21573b3f62249) Add an About dialog with the version and project links
- ✨ [`bd32e52`](https://github.com/7rikazhexde/pyrecslot/commit/bd32e52f0af3cabcace43513bcb78c5533ea2ad0830e363908796efb7479e69d) Add a Versions dialog with a copy button

## 🐛 Bug Fixes

- 🐛 [`ae5a979`](https://github.com/7rikazhexde/pyrecslot/commit/ae5a97991f015221404337c029da22d1110547a501ec11c5d7827601aa221e88) Detect in-progress recordings only from NVIDIA App files
- 🐛 [`153caae`](https://github.com/7rikazhexde/pyrecslot/commit/153caaecc27ec2795f4135b4665199d6bf17d67554227832d11e8bafb1946169) Handle hotkeys refused by Windows without crashing
- 🐛 [`ff7eacc`](https://github.com/7rikazhexde/pyrecslot/commit/ff7eacc3878657b67c109f04c40fdaf5a947813d1b81aeeb69b0d58115a450f5) Fix the pyright type errors and show the right status icon

## 💄 UI and Style

- 💄 [`470ebaa`](https://github.com/7rikazhexde/pyrecslot/commit/470ebaab77efc5e0ad534b5a8e4a0b3268fd4eb09807108041b69e87eeb116dc) Show the settings dialog scrollbar permanently
- 💄 [`80f266f`](https://github.com/7rikazhexde/pyrecslot/commit/80f266f31b40841e53fc7676c26823a31e46c053fc90e2aac0a239a0ddd61f65) Adapt the main window layout to its minimum size

## 💬 Texts

- 💬 [`c51003f`](https://github.com/7rikazhexde/pyrecslot/commit/c51003f45f0acd2a5f44ebbefc56c3d1a337ddc69f429e78ce2f21097e0e3c70) Rename the Pre-check setting to match its function
- 💬 [`b181ca9`](https://github.com/7rikazhexde/pyrecslot/commit/b181ca9d336de10886978ef36045fecd1bfd5f43e6276c6d70d8c8506184c749) Clarify the first uninstaller prompt

## 📝 Documentation

- 📝 [`2696290`](https://github.com/7rikazhexde/pyrecslot/commit/2696290fc8a87df4c773335e65ee3a2d57684bf571489f814dab4288e3cb6ef7) Split the command examples and document deletable files
- 📝 [`a400f4c`](https://github.com/7rikazhexde/pyrecslot/commit/a400f4cee757c8fef3e041eb783597df6d35b12d6ed23e97b3dd0ab7231151e1) Group generated files by when they can be deleted
- 📝 [`b3f0664`](https://github.com/7rikazhexde/pyrecslot/commit/b3f06648b3bd7148469ffdc5ccbe57060e53314ebca17ca0ec8ff322864a6f92) Document every field of the settings screen
- 📝 [`1b27957`](https://github.com/7rikazhexde/pyrecslot/commit/1b27957ab743d3fb057ab3b4efba16be115e5ba1f6dc23302cbfb017b126bf93) Link the README banner to the documentation
- 📝 [`94feb1c`](https://github.com/7rikazhexde/pyrecslot/commit/94feb1ce3310d60f568c0a8fd06f58a057a2ff235d7fae919b3b0204159e3b1d) Add a GitHub issue form for bug reports
- 📝 [`af796c2`](https://github.com/7rikazhexde/pyrecslot/commit/af796c258dfc09b062830ba58105a8a86bc17fa718388857927f8f0ad5fbf394) Document how to report a bug

## 🍱 Assets

- 🍱 [`e6c67b3`](https://github.com/7rikazhexde/pyrecslot/commit/e6c67b3b17ce1a49444469b71cc63c1a009298c9c6655c1cd6e616c27e9e1980) Show only the player preset in the settings screenshot
- 🍱 [`5bc29f4`](https://github.com/7rikazhexde/pyrecslot/commit/5bc29f45997d4f651c4cb5ea3b050f70f28c97fb69651739ac29b9656ef5c6bb) Update docs screenshots and videos with the About button
- 🍱 [`17482e5`](https://github.com/7rikazhexde/pyrecslot/commit/17482e57f5e413775644c86a2e1587b55367c0ea9c20ddfb3f699cbc2459159e) Update the reservation videos with the About button

## 🚨 Linter Warnings

- 🚨 [`43ecdaa`](https://github.com/7rikazhexde/pyrecslot/commit/43ecdaa1d177d8dd856001f1f7d14c7f8d012acb62ab66b6c1221b0ff25fa17b) Annotate prevent_sleep as a Generator

## 👷 CI

- 👷 [`9d89c13`](https://github.com/7rikazhexde/pyrecslot/commit/9d89c131fe793529c7bcfa8fc24db4bd5c1c0cefe32703abc456a481637c9226) Serve install.ps1 from the latest release assets

## 🚚 Moves and Renames

- 🚚 [`8061328`](https://github.com/7rikazhexde/pyrecslot/commit/8061328ffe2db26bf2b05b92910022c1668ed18f5868a87afbdcce96a25b0df3) Rename the nvidia module to capture

# [v0.1.1](https://github.com/7rikazhexde/pyrecslot/compare/v0.1.0...v0.1.1) (2026-12-16)

## 🐛 Bug Fixes

- 🐛 [`479be58`](https://github.com/7rikazhexde/pyrecslot/commit/479be5862a85c3ec7a0005b5666fff667d4f7cefa7f2f8ab9798a23a7ac5b29f) Keep the shortcut icon after reinstalling recslot

## 🔒 Security and Privacy

- 🔒 [`57b1438`](https://github.com/7rikazhexde/pyrecslot/commit/57b143862e858ee1f510f3ce4ceccac74547482cd9c95e011a64f799ff6adbe9) Show the recording folder with %USERPROFILE% in the GUI
- 🔒 [`86247c8`](https://github.com/7rikazhexde/pyrecslot/commit/86247c85c6be051527c0196445e5707b943c3fe1855d6de7c4b57bc8b187220a) Override css-what to 8.1.0 in the docs site

## 💄 UI and Style

- 💄 [`7166d7e`](https://github.com/7rikazhexde/pyrecslot/commit/7166d7ebcbcbd18a312e8f2fa4878473501f9d943b07991067dccd618bb6fa51) Use the doc template with a sidebar on the docs top page
- 💄 [`8310e11`](https://github.com/7rikazhexde/pyrecslot/commit/8310e1122f2533489d967cbb4145c2bb1c1576e9aead945a6f688419154c5e84) Turn the feature cards on the docs top page into links
- 💄 [`89e362c`](https://github.com/7rikazhexde/pyrecslot/commit/89e362c41cc581a88b8df4459c4999495a808117b3888c1d39efb3b19d990fe2) Add IconLinkCard to keep the icons on linked feature cards
- 💄 [`a2054bf`](https://github.com/7rikazhexde/pyrecslot/commit/a2054bf3a043a51a37923d71b4e4609c97fafbd35b020fb42461d84e5cd2f8c4) Remove the arrow from the feature cards
- 💄 [`2987e1c`](https://github.com/7rikazhexde/pyrecslot/commit/2987e1c06ff2b082fa1ab32c730fa10dfacf5f9625b1c301a0af6b4c00ce4575) Zoom images on click in the docs

## 📝 Documentation

- 📝 [`1b582e0`](https://github.com/7rikazhexde/pyrecslot/commit/1b582e0f2ee7e3445a3ed5465fd47229f3880c1d0691170e51bc12b3c38ee866) Move the user guide into a Starlight site and shorten the READMEs
- 📝 [`97257c8`](https://github.com/7rikazhexde/pyrecslot/commit/97257c802f9c026e2c4de7d09a6a7748e004bd7a4b6e08bb1deed2f023237758) Fix the crop preset in the VLC example (1280:720:0:21)
- 📝 [`4529f0a`](https://github.com/7rikazhexde/pyrecslot/commit/4529f0a419e981d14af47fd0c4efda86c4fdbec96c91e90d144b456db0f5ef6f) Add a Docs badge to the READMEs
- 📝 [`3235979`](https://github.com/7rikazhexde/pyrecslot/commit/32359791282196e4ca32549c23f66c2fdbcc571f6dc3754108bf96e342d3d0b6) Document light and dark mode in the GUI guide

## 🍱 Assets

- 🍱 [`896e71c`](https://github.com/7rikazhexde/pyrecslot/commit/896e71c0c97289c7e544e3ea3e72ce4c33765823278e0aa76788065dde17398f) Show the app icon on its own in the README banner
- 🍱 [`2f0fe87`](https://github.com/7rikazhexde/pyrecslot/commit/2f0fe87ac0693bee8a2b382f21fbb57b9f8562dbcded9070e3219bf2b10c9b85) Add GUI screenshots to the docs
- 🍱 [`b32d44e`](https://github.com/7rikazhexde/pyrecslot/commit/b32d44e90a0caaa47da60fd65c56cef3de2c3cbfb2e37f8d3fd87e7a4321b086) Add a reservation demo video to the GUI docs
- 🍱 [`418bc5a`](https://github.com/7rikazhexde/pyrecslot/commit/418bc5ad534b7fcba985ed6d8a627120a31c44746dd926a08b5573f21ddd8b3a) Add a video of "Process videos" to the crop page
- 🍱 [`c1d9b3a`](https://github.com/7rikazhexde/pyrecslot/commit/c1d9b3a89ab56de57692900ff8a50841353911ed1bc9c84013308f6d5a99bb31) Add a video of "Select area" to the crop page

## 👷 CI

- 👷 [`deef053`](https://github.com/7rikazhexde/pyrecslot/commit/deef0531e16658318de4e4ce535a12159c46138ae042550b78579a29467ea35a) Release with semantic-release and gitmoji notes
- 👷 [`6bcba5a`](https://github.com/7rikazhexde/pyrecslot/commit/6bcba5ac4966fdd2dee6da7222c9b44a966b0c9775b4cd9a8681347cbe1e6c99) Map plain 👷 commits to the CI section of the release notes
