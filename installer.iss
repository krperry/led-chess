; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{083EF0A1-1316-5D9A-AB39-A8BE3070C1DC}
AppName=LED Chess
AppVersion={#AppVersion}
AppVerName=LED Chess {#AppVersion}
DefaultDirName={autopf}\LED Chess
DefaultGroupName=LED Chess
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDChessSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDChess.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDChess\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Chess"; Filename: "{app}\LEDChess.exe"
Name: "{autodesktop}\LED Chess"; Filename: "{app}\LEDChess.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDChess.exe"; Description: "&Play LED Chess now"; Flags: nowait postinstall skipifsilent
