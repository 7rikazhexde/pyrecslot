# Create a Start menu shortcut (and optionally a desktop one) for pyrecslot-gui.
# Run after `uv tool install ".[gui]"`:
#   powershell -NoProfile -ExecutionPolicy Bypass -File scripts\create-shortcut.ps1 [-Desktop]
param([switch]$Desktop)

$ErrorActionPreference = "Stop"
$command = Get-Command pyrecslot-gui -ErrorAction SilentlyContinue
if (-not $command) {
    throw "pyrecslot-gui was not found on PATH. Install it first: uv tool install "".[gui]"""
}
$target = $command.Source

# Take the icon installed with the tool (or, failing that, the copy in this
# repository) and copy it to %LOCALAPPDATA%\pyrecslot. `uv tool install --force`
# deletes and recreates the tool folder, and an icon read while it is gone stays
# blank in Explorer's cache; the copy is never touched by uv.
$source = $null
$toolDir = (& uv tool dir 2>$null)
$candidates = @()
if ($toolDir) { $candidates += Join-Path $toolDir "pyrecslot\Lib\site-packages\pyrecslot\gui\assets\pyrecslot.ico" }
$candidates += Join-Path $PSScriptRoot "..\src\pyrecslot\gui\assets\pyrecslot.ico"
foreach ($candidate in $candidates) {
    if (Test-Path $candidate) { $source = (Resolve-Path $candidate).Path; break }
}
$icon = $null
if ($source) {
    $iconDir = Join-Path $env:LOCALAPPDATA "pyrecslot"
    New-Item -ItemType Directory -Force -Path $iconDir | Out-Null
    $icon = Join-Path $iconDir "pyrecslot.ico"
    Copy-Item -Path $source -Destination $icon -Force
}

$places = @([Environment]::GetFolderPath("Programs"))
if ($Desktop) { $places += [Environment]::GetFolderPath("Desktop") }

$shell = New-Object -ComObject WScript.Shell
foreach ($folder in $places) {
    $path = Join-Path $folder "pyrecslot.lnk"
    $shortcut = $shell.CreateShortcut($path)
    $shortcut.TargetPath = $target
    $shortcut.WorkingDirectory = [Environment]::GetFolderPath("UserProfile")
    $shortcut.Description = "pyrecslot - schedule screen recordings"
    if ($icon) { $shortcut.IconLocation = "$icon,0" }
    $shortcut.Save()
    "created $path -> $target (icon: $icon)"
}
