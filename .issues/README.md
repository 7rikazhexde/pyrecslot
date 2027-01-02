# Issues

Each issue is one Markdown file named `NNNN-short-title.md`. It describes the problem or the
requirement, the changes and the decisions. Commit messages refer to it.

## Format of an issue

```yaml
---
id: 1
title: Detect the crop area automatically
type: feature
area: processing
status: done
created: 2026-12-13
---
```

| Field | Values |
| --- | --- |
| `type` | `feature`, `bug`, `performance`, `security`, `refactor`, `test`, `docs`, `ci` |
| `area` | `reservation`, `recording`, `processing`, `gui`, `cli`, `language`, `discord`, `distribution`, `documentation`, `development` |
| `status` | `open`, `in-progress`, `done`, `deferred` |

- The title starts with an imperative verb.
- A summary of one to three sentences comes first.
- The sections are Cause, Measurements, Changes, Result, Behavior, Decision, Limitations and Open, in this order. Only Changes or Decision is required.
- Open lists the remaining tasks as a checklist. A `done` issue has no open tasks.

## Format of a commit message

```text
✨ Add a window picker

Refs: .issues/0065
```

- The subject is a gitmoji and an imperative sentence of at most 72 characters, without a period and a number.
- The body is only the reference to the issues. The description belongs in the issue.
- A change without an issue requires a new issue.
- As the developer, understand the change yourself before you commit it.

### Emoji

The emoji classifies the change. Each one has one meaning, based on [gitmoji](https://gitmoji.dev), and one section in the release notes.

| Emoji | Change | Next version |
| --- | --- | --- |
| 💥 | Breaking changes | X.0.0 |
| ✨ | New features | 0.X.0 |
| 🐛 | Fixes of incorrect behavior | 0.0.X |
| 🔒 | Security and privacy of the application and its dependencies | 0.0.X |
| ⚡ | Performance | 0.0.X |
| 💄 | Appearance and layout of the GUI and the documentation site | - |
| 💬 | Labels, help and messages of the application | - |
| 🌐 | Translation and language selection | 0.0.X |
| ♻️ | Code changes without a change in behavior | 0.0.X |
| 🔥 | Removed code or files | 0.0.X |
| 📝 | Text and diagrams of the documentation, the README and the issues | - |
| 💡 | Docstrings and comments | - |
| 🍱 | Screenshots, videos, icons and banners | - |
| 📈 | Usage analytics of the documentation site | - |
| ✅ | Tests | - |
| 🚨 | Fixes of linter and type checker warnings | - |
| 🔧 | Configuration files | 0.0.X |
| 🔨 | Development scripts | - |
| 👷 | CI, release and dependency automation | - |
| ⬆️ | Upgraded dependencies | 0.0.X |
| ⬇️ | Downgraded dependencies | 0.0.X |
| 📌 | Pinned dependencies | 0.0.X |
| ➕ | Added dependencies | - |
| ➖ | Removed dependencies | - |
| 🚚 | Moved or renamed files | - |

A commit with several kinds of changes takes the emoji of the main one.

## Text

An issue states technical facts: the problem, the cause, the change and the effect.

`scripts/check_writing.py` checks the format in the commit hooks and in CI.
After a change to the front matter, update the table with
`uv run python scripts/check_writing.py --write`.

## List

<!-- issues:start -->

### Reservation

| ID | Title | Type | Status |
| --- | --- | --- | --- |
| [0022](0022-validate-times-gui-form-during-input.md) | Validate times in the GUI form during input | bug | done |
| [0024](0024-detect-recording-that-stops-early.md) | Detect a recording that stops early | bug | done |
| [0031](0031-handle-concurrent-access-state-file.md) | Handle concurrent access to the state file | bug | done |
| [0036](0036-warn-about-insufficient-disk-space.md) | Warn about insufficient disk space | feature | open |
| [0044](0044-schedule-recordings-from-cli-gui.md) | Schedule recordings from the CLI and the GUI | feature | done |

### Recording

| ID | Title | Type | Status |
| --- | --- | --- | --- |
| [0006](0006-ignore-recslot-outputs-recording-check.md) | Ignore recslot outputs in the recording check | bug | done |
| [0029](0029-support-ffmpeg-as-recorder-on-windows.md) | Support ffmpeg as a recorder on Windows | feature | open |
| [0030](0030-support-macos.md) | Support macOS | feature | open |
| [0033](0033-detect-partially-black-recordings.md) | Detect partially black recordings | feature | done |
| [0037](0037-support-linux-ubuntu.md) | Support Linux (Ubuntu) | feature | in-progress |
| [0038](0038-fix-recordings-that-end-still-picture.md) | Fix recordings that end with a still picture | bug | done |
| [0042](0042-detect-empty-recordings-on-macos.md) | Detect empty recordings on macOS | bug | done |
| [0043](0043-record-several-windows-simultaneously.md) | Record several windows simultaneously | feature | open |
| [0053](0053-improve-reliability-hotkey-recordings.md) | Improve the reliability of hotkey recordings | bug | done |

### Processing

| ID | Title | Type | Status |
| --- | --- | --- | --- |
| [0001](0001-detect-crop-area-automatically.md) | Detect the crop area automatically | feature | done |
| [0002](0002-select-crop-area-gui.md) | Select the crop area in the GUI | feature | done |
| [0005](0005-process-moved-recording-only-once.md) | Process a moved recording only once | bug | done |
| [0007](0007-fix-slow-processing-variable-frame-rate-recordings.md) | Fix slow processing of variable frame rate recordings | bug | done |
| [0009](0009-report-progress-crop-resize-jobs.md) | Report the progress of crop and resize jobs | feature | done |
| [0010](0010-skip-legacy-fallback-stopped-ffmpeg-process.md) | Skip the legacy fallback for a stopped ffmpeg process | bug | done |
| [0011](0011-cancel-crop-resize-jobs.md) | Cancel crop and resize jobs | feature | done |
| [0017](0017-evaluate-parallel-processing-long-recordings.md) | Evaluate parallel processing of long recordings | performance | done |
| [0020](0020-cancel-processing-single-video.md) | Cancel the processing of a single video | feature | done |
| [0023](0023-fix-output-names-size-crop-selection-screen.md) | Fix output names and the size of the crop selection screen | bug | done |
| [0028](0028-find-recordings-saved-output-folder.md) | Find recordings saved in the output folder | bug | done |
| [0035](0035-adjust-crop-frame-after-drawing.md) | Adjust the crop frame after drawing | feature | in-progress |
| [0067](0067-crop-resize-videotoolbox-on-macos.md) | Crop and resize with VideoToolbox on macOS | feature | done |

### GUI

| ID | Title | Type | Status |
| --- | --- | --- | --- |
| [0008](0008-remove-console-prompt-from-gui-confirmation.md) | Remove the console prompt from the GUI confirmation | bug | done |
| [0016](0016-show-processing-queue-gui.md) | Show the processing queue in the GUI | feature | done |
| [0019](0019-show-available-updates-gui.md) | Show available updates in the GUI | feature | done |
| [0026](0026-mark-deleted-videos-list.md) | Mark deleted videos in the list | feature | done |
| [0052](0052-hide-home-folder-output.md) | Hide the home folder in the output | security | done |
| [0055](0055-improve-layout-gui.md) | Improve the layout of the GUI | feature | done |
| [0062](0062-support-flet-1-2.md) | Support Flet 1.2 | bug | done |
| [0063](0063-correct-status-dry-run.md) | Correct the status of a dry run | bug | done |
| [0066](0066-support-macos-gui.md) | Support macOS in the GUI | feature | done |
| [0072](0072-exit-process-after-gui-closes.md) | Exit the process after the GUI closes | bug | done |
| [0074](0074-use-config-option-gui.md) | Use the --config option in pyrecslot-gui | bug | done |
| [0076](0076-answer-options-pyrecslot-gui.md) | Handle --version, --help and unknown options in pyrecslot-gui | bug | done |
| [0077](0077-point-update-link-latest-release.md) | Point the update link to the latest release | bug | done |

### CLI

| ID | Title | Type | Status |
| --- | --- | --- | --- |
| [0057](0057-clarify-cli-help.md) | Clarify the CLI help | docs | done |
| [0061](0061-link-paths-file-manager.md) | Link paths to the file manager | feature | done |
| [0065](0065-select-windows-terminal.md) | Select windows in the terminal | feature | done |

### Language

| ID | Title | Type | Status |
| --- | --- | --- | --- |
| [0004](0004-support-japanese-english.md) | Support Japanese and English | feature | done |
| [0012](0012-translate-validation-errors.md) | Translate validation errors | feature | done |
| [0073](0073-describe-all-recorders-help.md) | Describe all recorders in the help | docs | done |

### Discord

| ID | Title | Type | Status |
| --- | --- | --- | --- |
| [0003](0003-add-detected-area-discord-notifications.md) | Add the detected area to Discord notifications | feature | done |
| [0025](0025-provide-recording-status-on-discord.md) | Provide the recording status on Discord | feature | done |
| [0027](0027-retry-failed-discord-notifications.md) | Retry failed Discord notifications | bug | done |
| [0039](0039-store-discord-secrets-credential-store.md) | Store the Discord secrets in the credential store | security | done |
| [0078](0078-show-computer-status-answer.md) | Show the computer in the answer to /status | feature | done |

### Distribution

| ID | Title | Type | Status |
| --- | --- | --- | --- |
| [0013](0013-provide-powershell-install-script.md) | Provide a PowerShell install script | feature | done |
| [0014](0014-provide-windows-installer.md) | Provide a Windows installer | feature | done |
| [0034](0034-publish-immutable-attested-releases.md) | Publish immutable and attested releases | security | done |
| [0045](0045-maintain-readme-package-metadata.md) | Maintain the README and the package metadata | docs | done |
| [0047](0047-automate-releases.md) | Automate releases | ci | done |
| [0048](0048-define-format-release-notes.md) | Define the format of the release notes | docs | done |
| [0056](0056-correct-windows-shortcut-installer-texts.md) | Correct the Windows shortcut and the installer texts | bug | done |
| [0064](0064-provide-an-application-launcher-on-macos.md) | Provide an application launcher on macOS | feature | done |
| [0070](0070-move-project-repository-pyrecslot.md) | Move the project to the repository pyrecslot | docs | in-progress |

### Documentation

| ID | Title | Type | Status |
| --- | --- | --- | --- |
| [0015](0015-add-bug-report-form.md) | Add a bug report form | docs | done |
| [0018](0018-add-demo-video-readme.md) | Add a demo video to the README | docs | done |
| [0021](0021-measure-usage-documentation.md) | Measure the usage of the documentation | docs | done |
| [0041](0041-generate-architecture-documentation.md) | Generate the architecture documentation | docs | done |
| [0049](0049-provide-documentation-site.md) | Provide a documentation site | docs | done |
| [0050](0050-maintain-documentation-screenshots-videos.md) | Maintain the documentation screenshots and videos | docs | done |
| [0051](0051-document-usage-recslot.md) | Document the usage of recslot | docs | done |
| [0059](0059-provide-privacy-policy.md) | Provide a Privacy Policy | docs | done |
| [0071](0071-publish-contribution-rules.md) | Publish the contribution rules | docs | done |
| [0075](0075-remove-notes-earlier-versions.md) | Remove the notes on earlier versions | docs | done |
| [0079](0079-replace-documentation-screenshots-videos.md) | Replace the documentation screenshots and videos | docs | done |
| [0080](0080-describe-uninstallation-readme.md) | Describe the uninstallation in the README | docs | done |
| [0081](0081-link-architecture-readme.md) | Link the architecture in the README | docs | done |
| [0082](0082-update-format-readme-video.md) | Update the format of the README video | docs | done |
| [0083](0083-replace-documentation-videos.md) | Replace the documentation videos to remove stutter | docs | done |
| [0084](0084-replace-readme-demo-windows-video.md) | Replace the README demo with the Windows video | docs | done |
| [0086](0086-add-nvidia-app-video-recorder-names.md) | Add the NVIDIA App videos and name the recorder of each video | docs | done |
| [0087](0087-animate-readme-demo.md) | Show the README demo as an animated image | docs | done |

### Development

| ID | Title | Type | Status |
| --- | --- | --- | --- |
| [0032](0032-document-tests-docstrings.md) | Document the tests with docstrings | test | done |
| [0040](0040-organize-source-files-by-feature.md) | Organize the source files by feature | refactor | done |
| [0046](0046-automate-checks-dependency-updates.md) | Automate checks and dependency updates | ci | done |
| [0054](0054-resolve-static-analysis-findings.md) | Resolve static analysis findings | refactor | done |
| [0058](0058-block-secrets-personal-data-commits.md) | Block secrets and personal data in commits | security | done |
| [0060](0060-eliminate-timing-dependencies-tests.md) | Eliminate timing dependencies in the tests | test | done |
| [0068](0068-run-macos-tests-ci.md) | Run the macOS tests in CI | ci | done |
| [0069](0069-enforce-format-commit-messages-issues.md) | Enforce the format of commit messages and issues | ci | done |
| [0085](0085-add-shooting-guides.md) | Add shooting guides and tools | docs | done |

<!-- issues:end -->
