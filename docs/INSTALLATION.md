
# 📦 Installation Guide / راهنمای نصب / 安装指南

**زبان‌ها:** [فارسی](#-راهنمای-نصب-به-فارسی) · [English](#-installation-guide-english) · [简体中文](#-安装指南中文)

---

## 🇮🇷 راهنمای نصب به فارسی

این سند، مراحل نصب و راه‌اندازی کامل **LocalBookTranslatorOllama** را به‌صورت گام‌به‌گام توضیح می‌دهد. پروژه برای اجرای **۱۰۰٪ آفلاین** طراحی شده و شامل پایتون پرتابل است؛ بنابراین نیازی به نصب Python روی سیستم مقصد ندارید.

### 📋 پیش‌نیازها

| مورد | حداقل | پیشنهادی |
|---|---|---|
| سیستم‌عامل | Windows 10 (64-bit) | Windows 11 (64-bit) |
| حافظه RAM | 16 GB | 32 GB |
| حافظه گرافیکی (VRAM) | 8 GB | 12 GB+ |
| فضای دیسک | 10 GB | 20 GB (برای چند کتاب) |
| **Ollama** | نصب و در حال اجرا | نسخه‌ی جدید |
| **Chrome یا Edge** | نصب‌شده | Edge (در ویندوز ۱۰/۱۱ از پیش نصب است) |

> ⚠️ **نکته‌ی مهم:** تولید PDF از **Chrome یا Edge در حالت headless** استفاده می‌کند. نیازی به GTK3 یا WeasyPrint نیست.

---

### 🖥️ مرحله‌ی ۱: آماده‌سازی روی کامپیوتر متصل به اینترنت

چون پروژه کاملاً آفلاین کار می‌کند، ابتدا باید تمام وابستگی‌ها را روی یک کامپیوتر **متصل به اینترنت** دانلود کنید.

#### گام ۱.۱ — دریافت کد پروژه

```bash
git clone https://github.com/salehmohaghegh-glitch/LocalBookTranslatorOllama.git
cd LocalBookTranslatorOllama
```

یا فایل ZIP نسخه‌ی Release را از صفحه‌ی گیت‌هاب دانلود و استخراج کنید.

#### گام ۱.۲ — دانلود دارایی‌های فرانت‌اند و پایتون پرتابل

فایل **`download_vendor.bat`** را دابل‌کلیک کنید.

این اسکریپت این موارد را دانلود می‌کند:
- `web\static\vendor\markdown-it\markdown-it.min.js`
- `web\static\vendor\katex\` (شامل `katex.min.js`, `katex.min.css`, `contrib\auto-render.min.js`, `fonts\*.woff2`)
- `web\static\vendor\fonts\Vazirmatn-Regular.woff2` و `Vazirmatn-Regular.ttf`
- `python_portable\` (Python 3.10.11 Embeddable + pip)

#### گام ۱.۳ — دانلود پکیج‌های پایتون و Pandoc

فایل **`download_offline.bat`** را دابل‌کلیک کنید.

این اسکریپت این موارد را دانلود می‌کند:
- همه‌ی wheelهای پایتون در `requirements offline\py310\` (شامل `fastapi`, `uvicorn`, `PyMuPDF`, `Pillow`, `EbookLib`, `latex2mathml`, `python-docx`, `pypandoc`, `markdown` و وابستگی‌های آن‌ها)
- `requirements offline\pandoc\pandoc.exe`

در پایان، خروجی CMD باید چیزی شبیه این نشان دهد:
```
[OK] Total wheels downloaded: 35
[OK] All required offline artifacts are present.
```

> ⚠️ **نکته:** `download_offline.bat` پوشه‌ی `requirements offline\py310` را قبل از دانلود پاک می‌کند تا مطمئن شود نسخه‌های تازه دانلود می‌شوند. اگر پوشه‌ی `pandoc` از قبل پر باشد، Pandoc دوباره دانلود نمی‌شود (برای دانلود مجدد، آن پوشه را دستی حذف کنید).

---

### 💾 مرحله‌ی ۲: انتقال به کامپیوتر آفلاین

کل پوشه‌ی پروژه (شامل `python_portable/`, `requirements offline/`, `web/`, `book_agent/`, `grounding/` و فایل‌های ریشه) را به کامپیوتر مقصد منتقل کنید.

> 💡 **پیشنهاد:** پوشه را به‌صورت یک فایل ZIP درآورید تا انتقال با فلش یا شبکه آسان‌تر باشد.

---

### ⚙️ مرحله‌ی ۳: نصب روی کامپیوتر آفلاین

فایل **`install_offline.bat`** را دابل‌کلیک کنید.

این اسکریپت این کارها را انجام می‌دهد:
1. تمام پکیج‌های پایتون را از `requirements offline\py310\` در `python_portable\Lib\site-packages\` نصب می‌کند (با `--force-reinstall` تا حتی اگر قبلاً نصب شده باشند، دوباره نصب شوند).
2. `pandoc.exe` را به پوشه‌ی `bin\` کپی می‌کند و متغیر محیطی `PYPANDOC_PANDOC` را تنظیم می‌کند.
3. وجود Chrome یا Edge را بررسی و به کاربر اطلاع می‌دهد.

در پایان باید ببینید:
```
[OK] Python packages reinstalled.
[OK] Pandoc configured and tested.
[OK] Browser found. PDF export will work.
INSTALLATION COMPLETE!
```

> ⚠️ **نکته‌ی مهم:** بعد از این مرحله، پنجره‌ی CMD را ببندید و یک CMD جدید باز کنید تا متغیر `PYPANDOC_PANDOC` در نشست جدید فعال شود. (یا یک بار کامپیوتر را ری‌استارت کنید.)

---

### 🧠 مرحله‌ی ۴: آماده‌سازی مدل‌های Ollama

پروژه به دو مدل نیاز دارد: **OCR** و **ترجمه**.

#### گام ۴.۱ — نصب Ollama

اگر Ollama نصب نیست، از [ollama.com](https://ollama.com/) دانلود و نصب کنید. پس از نصب، مطمئن شوید آیکون آن در System Tray ویندوز در حال چرخش است.

#### گام ۴.۲ — دانلود مدل OCR

در CMD (ترجیحاً در ریشه‌ی پروژه) اجرا کنید:

```bash
ollama pull deepseek-ocr:3b
```

#### گام ۴.۳ — ساخت مدل ترجمه‌ی سفارشی

فایل `ModelFileGemmaTranslatorMaker` در ریشه‌ی پروژه قرار دارد. برای ساخت مدل:

```bash
ollama create gemma4Translate:latest -f ModelFileGemmaTranslatorMaker
```

> 💡 **چرا مدل سفارشی؟** این Modelfile یک System Prompt سخت‌گیرانه دارد که از توهم (Hallucination) و تولید `<think>` جلوگیری می‌کند و ترجمه‌ی قطعی و تخصصی تولید می‌کند.

برای اطمینان از ساخت موفق، اجرا کنید:

```bash
ollama list
```

باید `gemma4Translate:latest` و `deepseek-ocr:3b` را در لیست ببینید.

---

### 🚀 مرحله‌ی ۵: اجرای برنامه

روی فایل **`start.bat`** در ریشه‌ی پروژه دابل‌کلیک کنید.

این اسکریپت:
1. وجود `python_portable\python.exe` و پکیج‌های ضروری را بررسی می‌کند.
2. سرور FastAPI را روی `http://127.0.0.1:8000` راه‌اندازی می‌کند.
3. پس از ۳ ثانیه، مرورگر پیش‌فرض شما را باز می‌کند.

در پنجره‌ی CMD باید ببینید:
```
[OK] Starting server with Portable Python...
INFO:     Uvicorn running on http://127.0.0.1:8000
```

---

### ✅ بررسی نصب (Verification)

پس از باز شدن مرورگر:

| بررسی | نتیجه‌ی مورد انتظار |
|---|---|
| آیکون Ollama در بالای صفحه | 🟢 سبز («Ollama فعال») |
| آمار داشبورد | تعداد تصاویر، OCR شده، ترجمه شده نمایش داده شود |
| دکمه‌ی «آپلود PDF» | بدون خطا فایل PDF را دریافت کند |
| صفحه‌ی «ساخت کتاب» | دکمه‌های PDF, DOCX, EPUB, LaTeX, HTML, ZIP نمایش داده شوند |

**تست سریع OCR:**
1. یک فایل PDF ۲ تا ۳ صفحه‌ای آپلود کنید.
2. «شروع OCR» را بزنید.
3. پس از اتمام، فایل `output\*.ocr.full.md` باید ساخته شود.
4. به «ویرایش فایل OCR» بروید و صحت متن و تصاویر برش‌خورده را بررسی کنید.

**تست سریع ترجمه:**
1. به داشبورد برگردید و «شروع ترجمه» را بزنید.
2. فایل `output\*.translation.full.md` باید ساخته شود.

**تست سریع خروجی‌ها:**
1. به صفحه‌ی «ساخت کتاب» بروید.
2. دکمه‌ی PDF را بزنید (نیاز به Chrome/Edge).
3. دکمه‌ی DOCX را بزنید (نیاز به Pandoc).
4. دکمه‌ی EPUB را بزنید.

---

### 🚑 رفع مشکلات رایج

| علامت / خطا | علت محتمل | راه‌حل |
|---|---|---|
| `ModuleNotFoundError: No module named 'book_agent'` | `sys.path` قبل از import تنظیم نشده | مطمئن شوید `web/app.py` خط `sys.path.insert(0, str(PROJECT_ROOT))` را قبل از همه‌ی importهای داخلی دارد |
| `Ollama is not accessible` در UI | Ollama اجرا نیست | Ollama را از System Tray باز کنید و منتظر بمانید تا پاسخ دهد |
| `Pandoc پیدا نشد` در خروجی DOCX/LaTeX | متغیر `PYPANDOC_PANDOC` اعمال نشده | CMD را ببندید و باز کنید، یا کامپیوتر را ری‌استارت کنید |
| خروجی PDF خطا می‌دهد | Chrome یا Edge نصب نیست | یکی از این دو مرورگر را نصب کنید |
| `permission denied` در DOCX | فایل DOCX در Microsoft Word باز است | فایل را در Word ببندید، دوباره تلاش کنید |
| فونت‌ها در EPUB یا DOCX مربع `□□` نمایش داده می‌شوند | فونت Vazirmatn در سیستم نصب نیست | فایل `web\static\vendor\fonts\Vazirmatn-Regular.ttf` را روی ویندوز نصب کنید (راست‌کلیک → Install for all users) |
| صفحه‌ی OCR در حالت «در حال بارگذاری...» گیر می‌کند | فایل `output\structured\` خالی است | یک بار «شروع OCR» را در داشبورد بزنید تا JSONها ساخته شوند |
| `nothing to repeat at position 26` | نسخه‌ی قدیمی `epub_exporter.py` | با نسخه‌ی جدید جایگزین کنید |
| دانلود GTK3 حین `download_offline.bat` | نسخه‌ی قدیمی اسکریپت | اسکریپت را با نسخه‌ی جدید جایگزین کنید (GTK3 دیگر لازم نیست) |
| `Missing $ inserted` در Pandoc | فرمول‌های `\partialت` یا `\intop` | کد `docx_exporter.py` جدید این‌ها را سانیتایز می‌کند |
| `pangoft2-1.0-0: error 0x7e` | WeasyPrint قدیمی | WeasyPrint حذف شده؛ به Chrome/Edge headless تغییر دهید |
| `PDF.__init__() takes 1 positional argument` | نسخه‌ی ناسازگار `pydyf` | `WeasyPrint` و `pydyf` دیگر در requirements نیستند؛ به‌روزرسانی کنید |

---

### 🔧 نصب دستی (بدون اسکریپت‌های `.bat`)

اگر می‌خواهید دستی نصب کنید:

```bash
# 1. ساخت محیط مجازی (اختیاری، اگر از python_portable استفاده نمی‌کنید)
python -m venv venv
venv\Scripts\activate

# 2. نصب پکیج‌ها
pip install -r requirements.txt

# 3. دانلود Pandoc
# از https://pandoc.org/installing.html دانلود و نصب کنید
# سپس PYPANDOC_PANDOC را به مسیر pandoc.exe تنظیم کنید

# 4. مدل‌های Ollama
ollama pull deepseek-ocr:3b
ollama create gemma4Translate:latest -f ModelFileGemmaTranslatorMaker

# 5. اجرا
python web\run.py
```

---

## 🇬🇧 Installation Guide (English)

This document provides a complete, step-by-step installation and setup guide for **LocalBookTranslatorOllama**. The project is designed to run **100% offline** and ships with a portable Python environment — no system-level Python installation is needed on the target machine.

### 📋 Prerequisites

| Item | Minimum | Recommended |
|---|---|---|
| OS | Windows 10 (64-bit) | Windows 11 (64-bit) |
| RAM | 16 GB | 32 GB |
| VRAM | 8 GB | 12 GB+ |
| Disk space | 10 GB | 20 GB (for multiple books) |
| **Ollama** | Installed and running | Latest version |
| **Chrome or Edge** | Installed | Edge (pre-installed on Windows 10/11) |

> ⚠️ **Important:** PDF export uses **Chrome or Edge in headless mode**. No GTK3 or WeasyPrint is required.

---

### 🖥️ Stage 1: Setup on an Online Machine

Because the project is fully offline, you first need a computer **connected to the internet** to download all dependencies.

#### Step 1.1 — Get the Project

```bash
git clone https://github.com/salehmohaghegh-glitch/LocalBookTranslatorOllama.git
cd LocalBookTranslatorOllama
```

Alternatively, download the ZIP from the GitHub Release page and extract it.

#### Step 1.2 — Download Frontend Assets & Portable Python

Double-click **`download_vendor.bat`**.

This script downloads:
- `web\static\vendor\markdown-it\markdown-it.min.js`
- `web\static\vendor\katex\` (including `katex.min.js`, `katex.min.css`, `contrib\auto-render.min.js`, `fonts\*.woff2`)
- `web\static\vendor\fonts\Vazirmatn-Regular.woff2` and `Vazirmatn-Regular.ttf`
- `python_portable\` (Python 3.10.11 Embeddable + pip)

#### Step 1.3 — Download Python Packages & Pandoc

Double-click **`download_offline.bat`**.

This script downloads:
- All Python wheels into `requirements offline\py310\` (including `fastapi`, `uvicorn`, `PyMuPDF`, `Pillow`, `EbookLib`, `latex2mathml`, `python-docx`, `pypandoc`, `markdown` and their transitive dependencies)
- `requirements offline\pandoc\pandoc.exe`

At the end, the CMD output should look like:
```
[OK] Total wheels downloaded: 35
[OK] All required offline artifacts are present.
```

> ⚠️ **Note:** `download_offline.bat` wipes `requirements offline\py310` before downloading, to guarantee fresh wheels. The `pandoc` folder is *not* re-downloaded if `pandoc.exe` already exists (delete it manually to force a re-download).

---

### 💾 Stage 2: Transfer to the Offline Machine

Copy the entire project folder (including `python_portable/`, `requirements offline/`, `web/`, `book_agent/`, `grounding/`, and root files) to your target machine.

> 💡 **Tip:** Compress it to a ZIP for easier transfer via USB or network.

---

### ⚙️ Stage 3: Install on the Offline Machine

Double-click **`install_offline.bat`**.

The script will:
1. Install all Python packages from `requirements offline\py310\` into `python_portable\Lib\site-packages\` (using `--force-reinstall`, so even already-installed packages are reinstalled cleanly).
2. Copy `pandoc.exe` into `bin\` and set the `PYPANDOC_PANDOC` environment variable.
3. Check for Chrome or Edge and report to the user.

Expected output:
```
[OK] Python packages reinstalled.
[OK] Pandoc configured and tested.
[OK] Browser found. PDF export will work.
INSTALLATION COMPLETE!
```

> ⚠️ **Important:** After this stage, close the CMD window and open a new one so that `PYPANDOC_PANDOC` is visible in the new session. (Or reboot once.)

---

### 🧠 Stage 4: Prepare Ollama Models

The project needs two models: **OCR** and **translation**.

#### Step 4.1 — Install Ollama

If Ollama is not installed, download it from [ollama.com](https://ollama.com/). After installation, ensure its tray icon is spinning.

#### Step 4.2 — Pull the OCR Model

In a CMD (preferably in the project root):

```bash
ollama pull deepseek-ocr:3b
```

#### Step 4.3 — Build the Custom Translation Model

The `ModelFileGemmaTranslatorMaker` file is located in the project root. Build the model with:

```bash
ollama create gemma4Translate:latest -f ModelFileGemmaTranslatorMaker
```

> 💡 **Why a custom model?** This Modelfile uses a strict System Prompt that prevents hallucination and `<think>` output, producing deterministic, specialist-grade translations.

Verify the models exist:

```bash
ollama list
```

You should see both `gemma4Translate:latest` and `deepseek-ocr:3b`.

---

### 🚀 Stage 5: Run the Application

Double-click **`start.bat`** in the project root.

The script:
1. Checks that `python_portable\python.exe` and required packages exist.
2. Starts the FastAPI server on `http://127.0.0.1:8000`.
3. Opens the default browser after 3 seconds.

Expected CMD output:
```
[OK] Starting server with Portable Python...
INFO:     Uvicorn running on http://127.0.0.1:8000
```

---

### ✅ Verification

Once the browser opens:

| Check | Expected result |
|---|---|
| Ollama icon at top of page | 🟢 Green ("Ollama فعال") |
| Dashboard stats | Image / OCR / Translation counts shown |
| "Upload PDF" button | Receives the PDF without error |
| "Book Builder" page | Buttons for PDF, DOCX, EPUB, LaTeX, HTML, ZIP visible |

**Quick OCR test:**
1. Upload a small 2–3 page PDF.
2. Click "Start OCR".
3. When done, `output\*.ocr.full.md` should exist.
4. Go to "Edit OCR File" and verify text and cropped images.

**Quick translation test:**
1. Return to the Dashboard and click "Start Translation".
2. `output\*.translation.full.md` should be created.

**Quick export test:**
1. Go to the "Book Builder" page.
2. Click PDF (requires Chrome/Edge).
3. Click DOCX (requires Pandoc).
4. Click EPUB.

---

### 🚑 Troubleshooting

| Symptom / Error | Likely cause | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'book_agent'` | `sys.path` not set before imports | Ensure `web/app.py` has `sys.path.insert(0, str(PROJECT_ROOT))` before all local imports |
| `Ollama is not accessible` in UI | Ollama is not running | Start Ollama from the system tray and wait for it to respond |
| `Pandoc not found` on DOCX/LaTeX export | `PYPANDOC_PANDOC` not propagated | Close and reopen CMD, or reboot |
| PDF export fails | Chrome or Edge not installed | Install one of them |
| `permission denied` on DOCX export | The DOCX file is open in Microsoft Word | Close the file, retry |
| Fonts render as `□□` in EPUB or DOCX | Vazirmatn not installed on Windows | Install `web\static\vendor\fonts\Vazirmatn-Regular.ttf` on Windows (right-click → Install for all users) |
| OCR Editor stuck on "Loading..." | `output\structured\` is empty | Run "Start OCR" on the Dashboard first |
| `nothing to repeat at position 26` | Old `epub_exporter.py` | Replace with the latest version |
| `download_offline.bat` tries to download GTK3 | Old script | Replace with the latest script (GTK3 no longer needed) |
| `Missing $ inserted` in Pandoc | Broken formulas like `\partialت` or `\intop` | Latest `docx_exporter.py` sanitizes these |
| `pangoft2-1.0-0: error 0x7e` | Old WeasyPrint | WeasyPrint removed; switch to Chrome/Edge headless |
| `PDF.__init__() takes 1 positional argument` | Incompatible `pydyf` version | `WeasyPrint` and `pydyf` are no longer in requirements; update |

---

### 🔧 Manual Installation (without `.bat` scripts)

```bash
# 1. Optional: create a virtual environment (if you don't use python_portable)
python -m venv venv
venv\Scripts\activate

# 2. Install packages
pip install -r requirements.txt

# 3. Install Pandoc manually
# Download from https://pandoc.org/installing.html
# Then set PYPANDOC_PANDOC to pandoc.exe path

# 4. Ollama models
ollama pull deepseek-ocr:3b
ollama create gemma4Translate:latest -f ModelFileGemmaTranslatorMaker

# 5. Run
python web\run.py
```

---

## 🇨🇳 安装指南（中文）

本文档为 **LocalBookTranslatorOllama** 提供完整的、逐步的安装与配置说明。本项目完全支持 **100% 离线运行**，并自带便携式 Python 环境——目标机器无需安装系统级 Python。

### 📋 系统要求

| 项目 | 最低配置 | 推荐配置 |
|---|---|---|
| 操作系统 | Windows 10 (64 位) | Windows 11 (64 位) |
| 内存 | 16 GB | 32 GB |
| 显存 (VRAM) | 8 GB | 12 GB+ |
| 磁盘空间 | 10 GB | 20 GB（用于存放多本书） |
| **Ollama** | 已安装并运行 | 最新版本 |
| **Chrome 或 Edge** | 已安装 | Edge（Windows 10/11 默认自带） |

> ⚠️ **重要提示：** PDF 导出使用**无头模式的 Chrome 或 Edge**。不再需要 GTK3 或 WeasyPrint。

---

### 🖥️ 阶段 1：在联网电脑上准备文件

由于项目完全离线运行，您需要先在一台**联网的电脑**上下载所有依赖。

#### 步骤 1.1 — 获取项目

```bash
git clone https://github.com/salehmohaghegh-glitch/LocalBookTranslatorOllama.git
cd LocalBookTranslatorOllama
```

或从 GitHub Release 页面下载 ZIP 并解压。

#### 步骤 1.2 — 下载前端资源与便携式 Python

双击运行 **`download_vendor.bat`**。

此脚本会下载：
- `web\static\vendor\markdown-it\markdown-it.min.js`
- `web\static\vendor\katex\`（包括 `katex.min.js`、`katex.min.css`、`contrib\auto-render.min.js`、`fonts\*.woff2`）
- `web\static\vendor\fonts\Vazirmatn-Regular.woff2` 和 `Vazirmatn-Regular.ttf`
- `python_portable\`（Python 3.10.11 嵌入式版 + pip）

#### 步骤 1.3 — 下载 Python 依赖包与 Pandoc

双击运行 **`download_offline.bat`**。

此脚本会下载：
- 所有 Python wheel 到 `requirements offline\py310\`（包括 `fastapi`、`uvicorn`、`PyMuPDF`、`Pillow`、`EbookLib`、`latex2mathml`、`python-docx`、`pypandoc`、`markdown` 及其传递依赖）
- `requirements offline\pandoc\pandoc.exe`

完成后，CMD 应显示类似：
```
[OK] Total wheels downloaded: 35
[OK] All required offline artifacts are present.
```

> ⚠️ **注意：** `download_offline.bat` 在下载前会清空 `requirements offline\py310`，以确保下载的是最新版本。如果 `pandoc.exe` 已存在，则不会重新下载（如需重新下载，请手动删除该文件夹）。

---

### 💾 阶段 2：复制到离线电脑

将整个项目文件夹（包括 `python_portable/`、`requirements offline/`、`web/`、`book_agent/`、`grounding/` 以及根目录下的文件）复制到目标机器。

> 💡 **提示：** 建议压缩为 ZIP，便于通过 USB 或网络传输。

---

### ⚙️ 阶段 3：在离线电脑上安装

双击运行 **`install_offline.bat`**。

该脚本会：
1. 从 `requirements offline\py310\` 安装所有 Python 包到 `python_portable\Lib\site-packages\`（使用 `--force-reinstall`，即使已安装也会重新安装）。
2. 将 `pandoc.exe` 复制到 `bin\` 并设置环境变量 `PYPANDOC_PANDOC`。
3. 检查 Chrome 或 Edge 是否存在并通知用户。

预期输出：
```
[OK] Python packages reinstalled.
[OK] Pandoc configured and tested.
[OK] Browser found. PDF export will work.
INSTALLATION COMPLETE!
```

> ⚠️ **重要提示：** 此步骤完成后，请关闭 CMD 窗口并重新打开一个新的，以使 `PYPANDOC_PANDOC` 在新会话中生效。（或重启电脑一次。）

---

### 🧠 阶段 4：准备 Ollama 模型

本项目需要两个模型：**OCR** 和 **翻译**。

#### 步骤 4.1 — 安装 Ollama

如果尚未安装，请从 [ollama.com](https://ollama.com/) 下载并安装。安装完成后，确保其托盘图标正在旋转。

#### 步骤 4.2 — 下载 OCR 模型

在 CMD 中（建议在项目根目录）执行：

```bash
ollama pull deepseek-ocr:3b
```

#### 步骤 4.3 — 构建自定义翻译模型

文件 `ModelFileGemmaTranslatorMaker` 位于项目根目录。使用以下命令构建模型：

```bash
ollama create gemma4Translate:latest -f ModelFileGemmaTranslatorMaker
```

> 💡 **为什么使用自定义模型？** 此 Modelfile 使用严格的 System Prompt，可防止幻觉并避免输出 `<think>`，从而生成确定性的专业级翻译。

验证模型是否已创建：

```bash
ollama list
```

应能看到 `gemma4Translate:latest` 和 `deepseek-ocr:3b`。

---

### 🚀 阶段 5：运行程序

双击项目根目录下的 **`start.bat`**。

该脚本会：
1. 检查 `python_portable\python.exe` 和必要包是否存在。
2. 在 `http://127.0.0.1:8000` 上启动 FastAPI 服务器。
3. 3 秒后自动打开默认浏览器。

预期 CMD 输出：
```
[OK] Starting server with Portable Python...
INFO:     Uvicorn running on http://127.0.0.1:8000
```

---

### ✅ 验证安装

浏览器打开后：

| 检查项 | 预期结果 |
|---|---|
| 页面顶部的 Ollama 图标 | 🟢 绿色（"Ollama فعال"） |
| 仪表盘统计 | 显示图像 / OCR / 翻译数量 |
| "上传 PDF"按钮 | 可正常接收 PDF |
| "构建书籍"页面 | 显示 PDF、DOCX、EPUB、LaTeX、HTML、ZIP 按钮 |

**快速 OCR 测试：**
1. 上传一个小型 2–3 页 PDF。
2. 点击"开始 OCR"。
3. 完成后，`output\*.ocr.full.md` 应存在。
4. 进入"编辑 OCR 文件"检查文本和裁剪图像。

**快速翻译测试：**
1. 返回仪表盘，点击"开始翻译"。
2. 应生成 `output\*.translation.full.md`。

**快速导出测试：**
1. 进入"构建书籍"页面。
2. 点击 PDF（需要 Chrome/Edge）。
3. 点击 DOCX（需要 Pandoc）。
4. 点击 EPUB。

---

### 🚑 故障排除

| 症状 / 错误 | 可能原因 | 解决方案 |
|---|---|---|
| `ModuleNotFoundError: No module named 'book_agent'` | 在 import 之前未设置 `sys.path` | 确保 `web/app.py` 在所有本地 import 之前有 `sys.path.insert(0, str(PROJECT_ROOT))` |
| UI 提示 `Ollama is not accessible` | Ollama 未运行 | 从系统托盘启动 Ollama 并等待响应 |
| DOCX/LaTeX 导出时提示 `Pandoc not found` | `PYPANDOC_PANDOC` 未生效 | 关闭并重新打开 CMD，或重启 |
| PDF 导出失败 | 未安装 Chrome 或 Edge | 安装其中之一 |
| DOCX 导出时 `permission denied` | DOCX 文件在 Word 中打开 | 关闭文件后重试 |
| EPUB 或 DOCX 中字体显示为 `□□` | Windows 未安装 Vazirmatn | 安装 `web\static\vendor\fonts\Vazirmatn-Regular.ttf`（右键 → Install for all users） |
| OCR 编辑器卡在"加载中..." | `output\structured\` 为空 | 先在仪表盘点击"开始 OCR" |
| `nothing to repeat at position 26` | 旧版 `epub_exporter.py` | 替换为最新版 |
| `download_offline.bat` 尝试下载 GTK3 | 旧版脚本 | 替换为最新脚本（不再需要 GTK3） |
| Pandoc 报 `Missing $ inserted` | 公式如 `\partialت` 或 `\intop` | 新版 `docx_exporter.py` 会净化这些 |
| `pangoft2-1.0-0: error 0x7e` | 旧版 WeasyPrint | 已移除 WeasyPrint；改用 Chrome/Edge headless |
| `PDF.__init__() takes 1 positional argument` | `pydyf` 版本不兼容 | `WeasyPrint` 和 `pydyf` 已从 requirements 移除；请更新 |

---

### 🔧 手动安装（不使用 `.bat` 脚本）

```bash
# 1. 创建虚拟环境（可选，若不用 python_portable）
python -m venv venv
venv\Scripts\activate

# 2. 安装依赖包
pip install -r requirements.txt

# 3. 手动安装 Pandoc
# 从 https://pandoc.org/installing.html 下载安装
# 然后将 PYPANDOC_PANDOC 指向 pandoc.exe

# 4. Ollama 模型
ollama pull deepseek-ocr:3b
ollama create gemma4Translate:latest -f ModelFileGemmaTranslatorMaker

# 5. 运行
python web\run.py
```

---

## 🔗 Related Documents / مستندات مرتبط / 相关文档

- [`ARCHITECTURE.md`](./ARCHITECTURE.md) — System architecture / معماری سیستم / 系统架构
- [`USER_GUIDE.md`](./USER_GUIDE.md) — End-user workflow / راهنمای کاربر / 用户指南
- [`KNOWN_LIMITATIONS.md`](./KNOWN_LIMITATIONS.md) — Known issues & workarounds / محدودیت‌ها / 已知限制
- [`../README.md`](../README.md) — Project overview (multilingual) / مرور کلی / 项目概览
````

---
