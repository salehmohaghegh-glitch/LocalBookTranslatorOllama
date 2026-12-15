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

if not exist "requirements.txt" (
    echo [ERROR] requirements.txt not found in project root!
    pause
    exit /b 1
)

echo ============================================================
echo   Downloading dependencies for Portable Python (3.10)
echo   MODE: Fresh download (--no-cache-dir)
echo ============================================================
echo.

REM ==========================================
REM Clean previous downloads so everything is fetched fresh
REM ==========================================
echo [INFO] Cleaning previous downloads for fresh rebuild...
if exist "requirements offline\py310" rmdir /s /q "requirements offline\py310"
mkdir "requirements offline\py310"
if not exist "requirements offline\pandoc" mkdir "requirements offline\pandoc"

REM ==========================================
REM Setup compatible pip version
REM ==========================================
echo [INFO] Setting up compatible pip version (23.3.2)...
"%PYTHON_EXE%" -m pip install --no-cache-dir pip==23.3.2 setuptools wheel >nul 2>&1
if errorlevel 1 (
    echo [WARNING] pip upgrade failed, continuing with existing pip.
)

REM ==========================================
REM [1/3] Download Python wheels (fresh)
REM ==========================================
echo [1/3] Downloading Python wheels (fresh, no cache)...
"%PYTHON_EXE%" -m pip download -r requirements.txt -d "requirements offline\py310" --no-cache-dir --retries 3 --timeout 60 --only-binary=:all: --platform win_amd64 --implementation cp --abi cp310 --use-deprecated=legacy-resolver
if errorlevel 1 goto :err
echo [OK] All wheels downloaded.
echo.

REM ==========================================
REM [2/3] Download Pandoc
REM ==========================================
if exist "requirements offline\pandoc\pandoc.exe" (
    echo [2/3] Pandoc already exists. Skipping download.
    echo       (Delete requirements offline\pandoc manually to re-download)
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
REM [3/3] Check for Chrome/Edge (needed for PDF)
REM ==========================================
echo [3/3] Checking for Chrome or Edge (needed for PDF export)...
set "BROWSER_FOUND=0"
if exist "C:\Program Files\Google\Chrome\Application\chrome.exe" set "BROWSER_FOUND=1"
if exist "C:\Program Files (x86)\Google\Chrome\Application\chrome.exe" set "BROWSER_FOUND=1"
if exist "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" set "BROWSER_FOUND=1"
if exist "C:\Program Files\Microsoft\Edge\Application\msedge.exe" set "BROWSER_FOUND=1"

if "%BROWSER_FOUND%"=="1" (
    echo [OK] Browser found. PDF export will work.
) else (
    echo [WARNING] Neither Chrome nor Edge found on this PC.
    echo           PDF export requires one of them.
)
echo.

REM ==========================================
REM Verify all critical wheels are present
REM ==========================================
echo [VERIFY] Checking downloaded artifacts...
if not exist "requirements offline\py310" (
    echo [ERROR] Python wheels folder not found.
    goto :err
)
if not exist "requirements offline\pandoc\pandoc.exe" (
    echo [ERROR] pandoc.exe not found.
    goto :err
)

set "MISSING=0"
for %%P in (fastapi uvicorn starlette jinja2 aiofiles python_multipart requests PyMuPDF pillow EbookLib python_docx latex2mathml pypandoc Markdown) do (
    dir /b "requirements offline\py310\%%P*.whl" >nul 2>&1
    if errorlevel 1 (
        echo [ERROR] Missing wheel: %%P
        set "MISSING=1"
    )
)
if "%MISSING%"=="1" (
    echo [ERROR] One or more critical wheels are missing. See above.
    goto :err
)

set "COUNT=0"
for %%F in ("requirements offline\py310\*.whl") do set /a COUNT+=1
echo [OK] Total wheels downloaded: %COUNT%
if %COUNT% LSS 15 (
    echo [WARNING] Fewer than expected. Some transitive dependencies may be missing.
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