@echo off
setlocal EnableDelayedExpansion

echo ===========================================
echo DreadMyst Chat Monitor - Builder
echo ===========================================
echo.

REM Find Python installation dynamically
echo Detecting Python installation...
set "PYTHON_CMD="
set "PYTHON_VERSION="

REM Try to find Python 3.14 first (recommended)
for /f "tokens=*" %%i in ('where python 2^>nul') do (
    for /f "tokens=*" %%v in ('"%%i" -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')" 2^>nul') do (
        if "%%v"=="3.14" (
            set "PYTHON_CMD=%%i"
            set "PYTHON_VERSION=%%v"
            echo Found Python 3.14 ^(Recommended^): %%i
            goto :python_found
        )
    )
)

REM Look for any Python 3.x version
for /f "tokens=*" %%i in ('where python 2^>nul') do (
    for /f "tokens=*" %%v in ('"%%i" -c "import sys; v=sys.version_info; print(f'{v.major}.{v.minor}') if v.major == 3 else exit(1)" 2^>nul') do (
        set "PYTHON_CMD=%%i"
        set "PYTHON_VERSION=%%v"
        echo Found Python %%v: %%i
        if not "%%v"=="3.14" (
            echo NOTE: Python 3.14 is recommended for best compatibility
        )
        goto :python_found
    )
)

REM Check if python.exe is in PATH directly
python -c "import sys; exit(0 if sys.version_info.major == 3 else 1)" >nul 2>&1
if !ERRORLEVEL! == 0 (
    set "PYTHON_CMD=python"
    for /f "tokens=*" %%v in ('python -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')" 2^>nul') do (
        set "PYTHON_VERSION=%%v"
        echo Found Python %%v in PATH
        if not "%%v"=="3.14" (
            echo NOTE: Python 3.14 is recommended for best compatibility
        )
    )
    goto :python_found
)

echo ERROR: Python 3.x not found! Please install Python 3 or add it to PATH.
pause
exit /b 1

:python_found
echo.

REM Check if PyInstaller is installed
%PYTHON_CMD% -c "import PyInstaller" 2>nul
if !ERRORLEVEL! neq 0 (
    echo Installing PyInstaller...
    %PYTHON_CMD% -m pip install pyinstaller
)

echo 1. Installing Required External Libraries...
%PYTHON_CMD% -m pip install -r requirements.txt

echo.
echo 2. Compiling Exe...
echo    This may take a while..
echo.

REM Clean previous builds
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
if exist *.spec del *.spec

%PYTHON_CMD% -m PyInstaller --noconsole --onefile --uac-admin --noupx --clean --name "DreadMystMonitor" --icon "donkey.ico" --add-data "templates;templates" --add-data "bell.mp3;." --add-data "donkey.png;." --add-data "donkey.ico;." network_listener.py

if !ERRORLEVEL! neq 0 (
    echo.
    echo ERROR: Build failed!
    pause
    exit /b 1
)

echo.
echo ===========================================
echo COMPLETED!
echo ===========================================
echo.

if exist dist\DreadMystMonitor.exe (
    for %%F in (dist\DreadMystMonitor.exe) do set "FILESIZE=%%~zF"
    echo EXE file created: dist\DreadMystMonitor.exe ^(!FILESIZE! bytes^)
) else (
    echo ERROR: EXE file not found!
)

echo.
pause
