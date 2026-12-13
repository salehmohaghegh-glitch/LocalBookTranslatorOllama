@echo off
chcp 65001 >nul
title Download Offline Requirements - Book Translator AI
color 0E
cd /d "%~dp0"

set "PYTHON_EXE=%~dp0python_portable\python.exe"

if not exist "%PYTHON_EXE%" (
    echo [ERROR] Portable Python not found!
    echo Please run download_vendor.bat first.
    pause
    exit /b 1
)

echo ============================================================
echo   Downloading dependencies for Portable Python (3.10)
echo ============================================================
echo.

if not exist "requirements offline\py310" mkdir "requirements offline\py310"
if not exist "requirements offline\pandoc" mkdir "requirements offline\pandoc"

echo [INFO] Setting up compatible pip version (Fixing markdown-katex error)...
"%PYTHON_EXE%" -m pip install pip==23.3.2 setuptools wheel >nul 2>&1

echo [1/3] Downloading wheels...
"%PYTHON_EXE%" -m pip download -r requirements-web.txt -d "requirements offline\py310" --only-binary=:all: --platform win_amd64 --implementation cp --abi cp310 --use-deprecated=legacy-resolver
if errorlevel 1 goto :err
echo [OK] Wheels saved.
echo.

REM ==========================================
REM Download Pandoc (Skip if exists)
REM ==========================================
if exist "requirements offline\pandoc\pandoc.exe" (
    echo [2/3] Pandoc already exists. Skipping download.
) else (
    echo [2/3] Downloading Pandoc...
    curl -L -o "requirements offline\pandoc\pandoc.zip" "https://github.com/jgm/pandoc/releases/download/3.1.11.1/pandoc-3.1.11.1-windows-x86_64.zip"
    if errorlevel 1 goto :err
    echo     Extracting Pandoc...
    powershell -NoProfile -Command "Expand-Archive -Path 'requirements offline\pandoc\pandoc.zip' -DestinationPath 'requirements offline\pandoc\_tmp' -Force"
    move "requirements offline\pandoc\_tmp\pandoc-3.1.11.1\pandoc.exe" "requirements offline\pandoc\pandoc.exe" >nul
    rmdir /s /q "requirements offline\pandoc\_tmp"
    del "requirements offline\pandoc\pandoc.zip"
    echo [OK] Pandoc saved.
)
echo.

REM ==========================================
REM Download GTK3 (Skip if exists)
REM ==========================================
if exist "requirements offline\gtk3-runtime.exe" (
    echo [3/3] GTK3 Runtime already exists. Skipping download.
) else (
    echo [3/3] Downloading GTK3 Runtime Installer...
    curl -L -o "requirements offline\gtk3-runtime.exe" "https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer/releases/download/2022-01-04/gtk3-runtime-3.24.31-2022-01-04-ts-win64.exe"
    if errorlevel 1 goto :err
    echo [OK] GTK3 Installer saved.
)
echo.

echo ============================================================
echo   Done! You can now copy the entire folder to the offline PC.
echo ============================================================
pause
exit /b 0

:err
echo.
echo [ERROR] Download failed.
pause
exit /b 1