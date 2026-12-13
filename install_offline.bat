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

echo ============================================================
echo   Offline Installer (Using Portable Python)
echo ============================================================
echo.

for /f "tokens=2" %%v in ('"%PYTHON_EXE%" --version 2^>^&1') do set PYVER=%%v
echo [INFO] Detected Portable Python: %PYVER%

set "WHEEL_DIR=requirements offline\py310"
echo [INFO] Using wheels from: %WHEEL_DIR%
echo.

echo [INFO] Installing packages offline (This may take a minute)...
"%PYTHON_EXE%" -m pip install --no-index --find-links "%WHEEL_DIR%" -r requirements-web.txt
if errorlevel 1 (
    echo [ERROR] Python package installation failed.
    pause
    exit /b 1
)
echo [OK] Python packages installed.
echo.

REM --- Install GTK3 (Required for PDF) ---
if exist "requirements offline\gtk3-runtime.exe" (
    echo [INFO] Installing GTK3 Runtime (Required for PDF export)...
    echo        (A setup window may appear, please click Next/Install)
    start /wait "" "requirements offline\gtk3-runtime.exe"
    if errorlevel 1 (
        echo [WARNING] GTK3 installation may have failed or was cancelled.
    ) else (
        echo [OK] GTK3 installed.
    )
) else (
    echo [WARNING] gtk3-runtime.exe not found. PDF export will not work.
)
echo.

REM --- Setup Pandoc (Required for DOCX & LaTeX) ---
if exist "requirements offline\pandoc\pandoc.exe" (
    echo [INFO] Setting up Pandoc...
    if not exist "bin" mkdir "bin"
    copy /Y "requirements offline\pandoc\pandoc.exe" "bin\pandoc.exe" >nul
    
    REM Set environment variable for the current session
    set "PYPANDOC_PANDOC=%CD%\bin\pandoc.exe"
    
    REM Set it permanently in the user environment
    setx PYPANDOC_PANDOC "%CD%\bin\pandoc.exe" >nul 2>&1
    
    echo [OK] Pandoc configured successfully.
) else (
    echo [WARNING] pandoc.exe not found. DOCX and LaTeX export will not work.
)
echo.

echo ============================================================
echo   INSTALLATION COMPLETE!
echo ============================================================
echo.
echo   You can now run "start.bat" to launch the application.
echo   Note: You may need to restart your command prompt (CMD) 
echo         for the Pandoc environment variable to take effect.
echo ============================================================
pause