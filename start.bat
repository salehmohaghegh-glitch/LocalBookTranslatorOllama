@echo off
chcp 65001 >nul
title Book Translator AI - Web UI
color 0B
cd /d "%~dp0"

set "PYTHON_EXE=%~dp0python_portable\python.exe"

if not exist "%PYTHON_EXE%" (
    echo [ERROR] Portable Python not found!
    echo Please ensure the "python_portable" folder is next to this script.
    pause
    exit /b 1
)

REM --- Check requirements ---
"%PYTHON_EXE%" -c "import fastapi, uvicorn, jinja2, multipart, aiofiles" >nul 2>&1
if errorlevel 1 (
    echo [INFO] Requirements missing. Please run install_offline.bat first.
    pause
    exit /b 1
)

echo ============================================================
echo   Book Translator AI  -  Web UI Launcher
echo ============================================================
echo.
echo [OK] Starting server with Portable Python...
echo      Browser will open at http://127.0.0.1:8000
echo.

REM --- Open browser after 3 seconds ---
start "" /min cmd /c "timeout /t 3 /nobreak >nul & start http://127.0.0.1:8000"

REM --- Run the app using portable python ---
"%PYTHON_EXE%" web\run.py

echo.
echo Server stopped.
pause