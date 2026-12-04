#ifndef AppVersion
  #error AppVersion must be defined (run packaging/build.py)
#endif

[Setup]
AppId={{118C8491-8BCC-4B63-A22A-6116FAE46DCC}
AppName=LanDrop
AppVersion={#AppVersion}
AppVerName=LanDrop {#AppVersion}
AppPublisher=LanDrop
DefaultDirName={autopf}\LanDrop
DefaultGroupName=LanDrop
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
OutputDir={#OutputDir}
OutputBaseFilename=LanDrop-Setup-{#AppVersion}
SetupIconFile={#SetupIcon}
UninstallDisplayIcon={app}\LanDrop.exe
UninstallDisplayName=LanDrop
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
CloseApplications=yes

[Languages]
Name: "japanese"; MessagesFile: "compiler:Languages\Japanese.isl"
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]
Source: "{#SourceExe}"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\LanDrop"; Filename: "{app}\LanDrop.exe"
Name: "{autodesktop}\LanDrop"; Filename: "{app}\LanDrop.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LanDrop.exe"; Description: "{cm:LaunchProgram,LanDrop}"; Flags: nowait postinstall skipifsilent
