@echo off
chcp 65001 >nul
title Install Offline Requirements - Book Translator AI
color 0A
cd /d "%~dp0"

set "PYTHON_EXE=%~dp0python_portable\python.exe"

if not exist "%PYTHON_EXE%" (
    echo [ERROR] Portable Python not found!
    echo Please ensure the "python_portable" folder is next to this script.
    pause
    exit /b 1
)

if not exist "requirements.txt" (
    echo [ERROR] requirements.txt not found in project root!
    pause
    exit /b 1
)

echo ============================================================
echo   Offline Installer (Using Portable Python)
echo   MODE: Force-reinstall (--force-reinstall)
echo ============================================================
echo.

for /f "tokens=2" %%v in ('"%PYTHON_EXE%" --version 2^>^&1') do set PYVER=%%v
echo [INFO] Detected Portable Python: %PYVER%

set "WHEEL_DIR=requirements offline\py310"
echo [INFO] Using wheels from: %WHEEL_DIR%
echo.

if not exist "%WHEEL_DIR%" (
    echo [ERROR] Wheel folder not found: %WHEEL_DIR%
    pause
    exit /b 1
)

REM ==========================================
REM [1/3] Force-reinstall all Python packages
REM ==========================================
echo [1/3] Force-reinstalling all Python packages offline...
echo      (--force-reinstall --no-cache-dir)
"%PYTHON_EXE%" -m pip install --no-index --find-links "%WHEEL_DIR%" -r requirements.txt --force-reinstall --no-cache-dir --no-warn-script-location
if errorlevel 1 (
    echo [ERROR] Python package installation failed.
    pause
    exit /b 1
)
echo [OK] Python packages reinstalled.
echo.

REM ==========================================
REM [2/3] Setup Pandoc
REM ==========================================
echo [2/3] Setting up Pandoc...
if exist "requirements offline\pandoc\pandoc.exe" (
    if not exist "bin" mkdir "bin"
    copy /Y "requirements offline\pandoc\pandoc.exe" "bin\pandoc.exe" >nul

    REM Set env var for CURRENT session
    set "PYPANDOC_PANDOC=%CD%\bin\pandoc.exe"
    REM Persist for future sessions
    setx PYPANDOC_PANDOC "%CD%\bin\pandoc.exe" >nul 2>&1

    "bin\pandoc.exe" --version >nul 2>&1
    if errorlevel 1 (
        echo [WARNING] Pandoc test failed. DOCX and LaTeX export may not work.
    ) else (
        echo [OK] Pandoc configured and tested.
    )
) else (
    echo [WARNING] pandoc.exe not found. DOCX and LaTeX export will not work.
)
echo.

REM ==========================================
REM [3/3] Check for Chrome/Edge (for PDF export)
REM ==========================================
echo [3/3] Checking for Chrome or Edge...
set "BROWSER_FOUND=0"
if exist "C:\Program Files\Google\Chrome\Application\chrome.exe" set "BROWSER_FOUND=1"
if exist "C:\Program Files (x86)\Google\Chrome\Application\chrome.exe" set "BROWSER_FOUND=1"
if exist "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" set "BROWSER_FOUND=1"
if exist "C:\Program Files\Microsoft\Edge\Application\msedge.exe" set "BROWSER_FOUND=1"

if "%BROWSER_FOUND%"=="1" (
    echo [OK] Browser found. PDF export will work.
) else (
    echo [WARNING] Neither Chrome nor Edge found. PDF export will not work.
)
echo.

echo ============================================================
echo   INSTALLATION COMPLETE!
echo ============================================================
echo.
echo   You can now run "start.bat" to launch the application.
echo   Note: You may need to restart CMD for the Pandoc env var.
echo ============================================================
pause