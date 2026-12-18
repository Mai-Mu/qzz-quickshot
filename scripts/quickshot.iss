[Setup]
AppId=qzz-quickshot
AppName=瞬截
AppVersion={#AppVersion}
AppPublisher=Mai-Mu
AppPublisherURL=https://github.com/Mai-Mu/qzz-quickshot
AppUpdatesURL=https://github.com/Mai-Mu/qzz-quickshot/releases
DefaultDirName={localappdata}\Programs\qzz-quickshot
DisableDirPage=no
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
SetupArchitecture=x64
WizardStyle=modern
SetupIconFile={#BundleDir}\_internal\quickshot\assets\quickshot.ico
UninstallDisplayIcon={app}\瞬截.exe
UninstallDisplayName=瞬截
VersionInfoVersion={#AppVersion}.0
VersionInfoTextVersion={#AppVersion}
VersionInfoDescription=瞬截 安装程序
VersionInfoProductName=瞬截
VersionInfoProductTextVersion={#AppVersion}
Compression=lzma2/normal
SolidCompression=yes
RestartApplications=no

[Languages]
Name: "zh_CN"; MessagesFile: "compiler:Languages\ChineseSimplified.isl"

[Tasks]
Name: "desktopicon"; Description: "创建桌面快捷方式"; Flags: unchecked
Name: "migratestartup"; Description: "将已有的开机自启切换到安装版"; Check: CanMigrateStartup

[Files]
Source: "{#BundleDir}\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{userprograms}\瞬截"; Filename: "{app}\瞬截.exe"; WorkingDir: "{app}"
Name: "{userdesktop}\瞬截"; Filename: "{app}\瞬截.exe"; WorkingDir: "{app}"; Tasks: desktopicon

[Registry]
Root: HKCU; Subkey: "Software\Microsoft\Windows\CurrentVersion\Run"; ValueType: string; ValueName: "qzz-quickshot"; ValueData: """{app}\瞬截.exe"""; Tasks: migratestartup; Check: CanMigrateStartup

[Run]
Filename: "{app}\瞬截.exe"; Description: "启动瞬截"; WorkingDir: "{app}"; Flags: postinstall nowait skipifsilent

[Code]
const
  RunKey = 'Software\Microsoft\Windows\CurrentVersion\Run';

function CanMigrateStartup: Boolean;
var
  Command: String;
begin
  Result := not WizardSilent and RegQueryStringValue(HKCU, RunKey, 'qzz-quickshot', Command)
    and (CompareText(ExtractFileName(RemoveQuotes(Command)), '瞬截.exe') = 0)
    and (CompareText(RemoveQuotes(Command), AddBackslash(WizardDirValue) + '瞬截.exe') <> 0);
end;

procedure CurPageChanged(CurPageID: Integer);
begin
  if (CurPageID = wpFinished) and FileExists(ExpandConstant('{localappdata}\qzz\qzz-quickshot\quickshot.lock')) then
    WizardForm.FinishedLabel.Caption := '安装完成。请先从系统托盘退出正在运行的瞬截，再启动安装版。';
end;

procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
var
  Command: String;
begin
  if (CurUninstallStep = usPostUninstall)
    and RegQueryStringValue(HKCU, RunKey, 'qzz-quickshot', Command)
    and (CompareText(RemoveQuotes(Command), ExpandConstant('{app}\瞬截.exe')) = 0) then
    RegDeleteValue(HKCU, RunKey, 'qzz-quickshot');
end;
