@echo off
chcp 65001 >nul
title Download Assets & Portable Python - Book Translator AI
color 0B
cd /d "%~dp0"

set VENDOR=web\static\vendor
set PY_DIR=python_portable
set PY_ZIP=python_portable.zip
set PY_URL=https://www.python.org/ftp/python/3.10.11/python-3.10.11-embed-amd64.zip
set GET_PIP_URL=https://bootstrap.pypa.io/get-pip.py

if not exist "%VENDOR%" mkdir "%VENDOR%"
if not exist "%VENDOR%\markdown-it" mkdir "%VENDOR%\markdown-it"
if not exist "%VENDOR%\fonts" mkdir "%VENDOR%\fonts"

echo ============================================================
echo   Downloading Offline Assets and Portable Python
echo ============================================================
echo.

echo [1/7] Downloading markdown-it...
curl -L -o "%VENDOR%\markdown-it\markdown-it.min.js" "https://cdn.jsdelivr.net/npm/markdown-it@14.1.0/dist/markdown-it.min.js"
if errorlevel 1 goto :err

echo.
echo [2/7] Downloading KaTeX zip...
if exist "%VENDOR%\katex" rmdir /s /q "%VENDOR%\katex"
curl -L -o "%VENDOR%\katex.zip" "https://github.com/KaTeX/KaTeX/releases/download/v0.16.11/katex.zip"
if errorlevel 1 goto :err
echo     Extracting KaTeX...
powershell -NoProfile -Command "Expand-Archive -Path '%VENDOR%\katex.zip' -DestinationPath '%VENDOR%\_katex_tmp' -Force"
move "%VENDOR%\_katex_tmp\katex" "%VENDOR%\katex" >nul
rmdir /s /q "%VENDOR%\_katex_tmp"
del "%VENDOR%\katex.zip"

echo.
echo [3/7] Downloading Vazirmatn Font (WOFF2 for Web + TTF for EPUB/PDF)...
curl -L -o "%VENDOR%\fonts\Vazirmatn-Regular.woff2" "https://cdn.jsdelivr.net/gh/rastikerdar/vazirmatn@v33.003/fonts/webfonts/Vazirmatn-Regular.woff2"
if errorlevel 1 goto :err
curl -L -o "%VENDOR%\fonts\Vazirmatn-Regular.ttf" "https://cdn.jsdelivr.net/gh/rastikerdar/vazirmatn@v33.003/fonts/ttf/Vazirmatn-Regular.ttf"
if errorlevel 1 goto :err

echo.
echo [4/7] Downloading Portable Python 3.10.11...
if exist "%PY_DIR%" rmdir /s /q "%PY_DIR%"
curl -L -o "%PY_ZIP%" "%PY_URL%"
if errorlevel 1 goto :err
echo     Extracting Portable Python...
powershell -NoProfile -Command "Expand-Archive -Path '%PY_ZIP%' -DestinationPath '%PY_DIR%' -Force"
del "%PY_ZIP%"

echo.
echo [5/7] Setting up pip for Portable Python...
curl -L -o "%PY_DIR%\get-pip.py" "%GET_PIP_URL%"
if errorlevel 1 goto :err
echo     Installing pip...
"%PY_DIR%\python.exe" "%PY_DIR%\get-pip.py" --no-warn-script-location
if errorlevel 1 goto :err
echo     Enabling site-packages...
powershell -NoProfile -Command "(Get-Content '%PY_DIR%\python310._pth') -replace '#import site', 'import site' | Set-Content '%PY_DIR%\python310._pth'"
del "%PY_DIR%\get-pip.py"

echo.
echo [6/7] Installing compatible pip version (23.3.2)...
"%PY_DIR%\python.exe" -m pip install pip==23.3.2 setuptools wheel >nul 2>&1

echo.
echo [7/7] Verifying files...
if not exist "%VENDOR%\markdown-it\markdown-it.min.js" goto :err
if not exist "%VENDOR%\katex\katex.min.js" goto :err
if not exist "%VENDOR%\katex\katex.min.css" goto :err
if not exist "%VENDOR%\katex\contrib\auto-render.min.js" goto :err
if not exist "%VENDOR%\katex\fonts\KaTeX_Main-Regular.woff2" goto :err
if not exist "%VENDOR%\fonts\Vazirmatn-Regular.woff2" goto :err
if not exist "%VENDOR%\fonts\Vazirmatn-Regular.ttf" goto :err
if not exist "%PY_DIR%\python.exe" goto :err

echo.
echo ============================================================
echo   DONE. All vendor assets AND Portable Python are ready.
echo   Next step: Run download_offline.bat
echo ============================================================
echo.
pause
exit /b 0

:err
echo.
echo [FAILED] A download or extraction step failed.
pause
exit /b 1