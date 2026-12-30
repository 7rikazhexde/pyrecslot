; Inno Setup script for pyrecslot-Setup-X.Y.Z.exe. Compiled by build.py, which passes
; AppVersion, SourceDir (the assembled app folder) and OutputDir.

#ifndef AppVersion
  #error Run packaging/windows/build.py, which passes AppVersion, SourceDir and OutputDir.
#endif

[Setup]
; Never change AppId: it is how an update finds the installed version.
AppId={{F0168205-BA1A-4F49-9200-CFF0E02A4AFD}
AppName=pyrecslot
AppVersion={#AppVersion}
AppPublisher=7rikazhexde
AppPublisherURL=https://github.com/7rikazhexde/pyrecslot
AppSupportURL=https://github.com/7rikazhexde/pyrecslot/issues
AppUpdatesURL=https://github.com/7rikazhexde/pyrecslot/releases
VersionInfoVersion={#AppVersion}
; Per user: no administrator rights, and pyrecslot never runs elevated.
PrivilegesRequired=lowest
DefaultDirName={autopf}\pyrecslot
DisableProgramGroupPage=yes
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
; Never let Setup close a running pyrecslot: a recording would be left running.
AppMutex=pyrecslot.gui
CloseApplications=no
SetupIconFile={#SourceDir}\pyrecslot.ico
UninstallDisplayIcon={app}\pyrecslot.ico
OutputDir={#OutputDir}
OutputBaseFilename=pyrecslot-Setup-{#AppVersion}
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern

[Languages]
; Each license page ends with the text of LICENSE; the Japanese one has a translation first.
Name: "en"; MessagesFile: "compiler:Default.isl"; LicenseFile: "LICENSE.en.txt"
Name: "ja"; MessagesFile: "compiler:Languages\Japanese.isl"; LicenseFile: "LICENSE.ja.txt"

[Messages]
; The default text says that all components are removed, which sounds like the settings too.
en.ConfirmUninstall=Uninstall %1?%n%nThe next step asks whether to delete the settings file and the logs too.
ja.ConfirmUninstall=%1 をアンインストールしますか？%n%n設定ファイルとログも削除するかは、次の画面で確認します。
; The default texts, with a line break before the second sentence: it used to wrap after 「.
ja.SetupAppRunningError=セットアップは実行中の %1 を検出しました。%n%n開いているアプリケーションをすべて閉じてから「OK」をクリックしてください。%n「キャンセル」をクリックすると、セットアップを終了します。
ja.UninstallAppRunningError=アンインストールは実行中の %1 を検出しました。%n%n開いているアプリケーションをすべて閉じてから「OK」をクリックしてください。%n「キャンセル」をクリックすると、セットアップを終了します。

[CustomMessages]
en.RemoveSettings=Also delete the settings file and the logs of pyrecslot?%n%n%1%n%nChoose No to keep them, for example to install pyrecslot again.
ja.RemoveSettings=pyrecslot の設定ファイルとログも削除しますか？%n%n%1%n%n再インストールする場合などは、「いいえ」を選ぶと残ります。

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[InstallDelete]
; An update must not leave modules of the old version behind.
Type: filesandordirs; Name: "{app}\python"
Type: filesandordirs; Name: "{app}\flet"

[Files]
Source: "{#SourceDir}\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\pyrecslot"; Filename: "{app}\python\pythonw.exe"; Parameters: """{app}\pyrecslot-gui.pyw"""; WorkingDir: "{%USERPROFILE}"; IconFilename: "{app}\pyrecslot.ico"; AppUserModelID: "pyrecslot.gui"; Comment: "pyrecslot - schedule screen recordings"
Name: "{autodesktop}\pyrecslot"; Filename: "{app}\python\pythonw.exe"; Parameters: """{app}\pyrecslot-gui.pyw"""; WorkingDir: "{%USERPROFILE}"; IconFilename: "{app}\pyrecslot.ico"; AppUserModelID: "pyrecslot.gui"; Comment: "pyrecslot - schedule screen recordings"; Tasks: desktopicon

[Run]
Filename: "{app}\python\pythonw.exe"; Parameters: """{app}\pyrecslot-gui.pyw"""; WorkingDir: "{%USERPROFILE}"; Description: "{cm:LaunchProgram,pyrecslot}"; Flags: nowait postinstall skipifsilent unchecked

[UninstallDelete]
Type: filesandordirs; Name: "{app}\python"

[Code]
procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
var
  Settings: String;
begin
  Settings := ExpandConstant('{userappdata}\pyrecslot');
  if (CurUninstallStep = usPostUninstall) and DirExists(Settings) then
    { A silent uninstall answers No and keeps them. }
    if SuppressibleMsgBox(FmtMessage(CustomMessage('RemoveSettings'), [Settings]),
        mbConfirmation, MB_YESNO or MB_DEFBUTTON2, IDNO) = IDYES then
      DelTree(Settings, True, True, True);
end;
