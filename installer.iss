; Inno Setup script - turns the built app into a Windows installer.
; GitHub Actions runs this automatically (see .github/workflows/build.yml).

#define AppName "Hotel KPI Studio"
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{584CACE0-5C41-4CDE-A569-439001445197}
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher=Sultanbek Seitov
DefaultDirName={autopf}\{#AppName}
DefaultGroupName={#AppName}
OutputDir=installer_output
OutputBaseFilename=HotelKPIStudio-Setup-{#AppVersion}
SetupIconFile=assets\icon.ico
UninstallDisplayIcon={app}\HotelKPIStudio.exe
Compression=lzma
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=lowest

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Shortcuts:"

[Files]
Source: "dist\HotelKPIStudio\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{group}\{#AppName}"; Filename: "{app}\HotelKPIStudio.exe"
Name: "{autodesktop}\{#AppName}"; Filename: "{app}\HotelKPIStudio.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\HotelKPIStudio.exe"; Description: "Open {#AppName} now"; Flags: nowait postinstall skipifsilent
