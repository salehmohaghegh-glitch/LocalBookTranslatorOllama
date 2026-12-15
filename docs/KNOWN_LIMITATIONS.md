# ⚠️ Known Limitations / محدودیت‌های شناخته‌شده / 已知限制

**زبان‌ها:** [فارسی](#-محدودیت‌های-شناخته‌شده-و-راهحلها) · [English](#-known-limitations-and-workarounds) · [简体中文](#-已知限制与解决方案)

---

## 🇮🇷 محدودیت‌های شناخته‌شده و راه‌حل‌ها

این سند فهرست صادقانه‌ای از محدودیت‌های فعلی **LocalBookTranslatorOllama** (نسخه v3.0) و راه‌های دور زدن یا کاهش اثر آن‌هاست. آگاهی از این موارد به شما کمک می‌کند انتظارات واقع‌بینانه داشته باشید و در صورت بروز مشکل سریع‌تر تصمیم بگیرید.

---

### 🖥️ ۱. پیش‌نیازهای سیستمی و محیطی

| محدودیت | علت | راه‌حل / دور زدن |
|---|---|---|
| **تولید PDF نیاز به Chrome یا Edge دارد** | `pdf_exporter.py` از Chromium در حالت headless استفاده می‌کند (چون WeasyPrint جاوااسکریپت KaTeX را اجرا نمی‌کرد). | روی ویندوز ۱۰/۱۱، Edge از پیش نصب است. اگر حذف شده، Chrome یا Edge را نصب کنید. هیچ fallback دیگری (مثل wkhtmltopdf یا WeasyPrint) در کد فعلی وجود ندارد. |
| **تولید DOCX/LaTeX نیاز به Pandoc دارد** | `docx_exporter.py` و `latex_exporter.py` از Pandoc استفاده می‌کنند. | Pandoc در `requirements offline/pandoc/pandoc.exe` همراه پروژه است و `install_offline.bat` آن را به `bin/` کپی و `PYPANDOC_PANDOC` را تنظیم می‌کند. **پس از نصب، CMD را ببندید و باز کنید** تا متغیر محیطی اعمال شود. |
| **تولید LaTeX + کامپایل آن نیاز به XeLaTeX و XePersian دارد** | `latex_exporter.py` فقط فایل `.tex` را می‌سازد (با هدر `xepersian`). کامپایل به PDF با `xelatex` انجام می‌شود که در کد نیست. | MiKTeX یا TeX Live را نصب کنید. در حالت آفلاین، بسته‌هایی مثل `xepersian`, `upquote`, `amsmath` باید از قبل کش شده باشند (یک بار آنلاین `mpm --install=...` بزنید). |
| **پایتون پرتابل فقط برای Windows 64-bit (Embeddable 3.10.11)** | `download_vendor.bat` فقط `python-3.10.11-embed-amd64.zip` را دانلود می‌کند. | برای لینوکس/مک باید دستی از `requirements.txt` استفاده کنید و پایتون سیستمی داشته باشید. |
| **حافظه و VRAM** | `deepseek-ocr:3b` حدود ۶.۵ GB و `gemma4Translate:latest` حدود ۴ GB VRAM نیاز دارد. برای کتاب‌های بزرگ، RAM هم مهم است. | حداقل ۱۶ GB RAM و ۸ GB VRAM توصیه می‌شود. برای کتاب ۳۰۰+ صفحه، ۳۲ GB RAM بهتر است. در صورت کمبود VRAM، مدل‌ها روی CPU اجرا می‌شوند (بسیار کندتر). |

---

### 🔍 ۲. OCR و استخراج ساختاریافته (`grounding/`)

| محدودیت | علت | راه‌حل / دور زدن |
|---|---|---|
| **مدل `deepseek-ocr:3b` همیشه مختصات (grounding) برنمی‌گرداند** | در صفحات تصویری/جلد کتاب یا وقتی پرامپت طولانی باشد، مدل گاهی فقط متن خام می‌دهد و تگ `type[[x1,y1,x2,y2]]` تولید نمی‌کند. | کد فعلی در این حالت fallback می‌کند: کل صفحه را یک `paragraph` با bbox `[0,0,1,1]` در نظر می‌گیرد. بنابراین برای چنین صفحاتی برش تصویر انجام نمی‌شود و تصویر اصلی (در ستون وسط ویرایشگر) نمایش داده می‌شود. |
| **فرض فضای مختصات ۰ تا ۱۰۰۰** | `parse_grounding_output` مختصات `x1..y2` را بر `1000.0` تقسیم می‌کند (بر اساس رفتار واقعی `deepseek-ocr`). | اگر از مدل OCR دیگری (مثل `glm-ocr`) استفاده کنید که مختصات پیکسلی یا نرمال‌شده ۰-۱ می‌دهد، bboxها اشتباه می‌شوند. باید `parse_grounding_output` را برای آن مدل تطبیق دهید. |
| **نام‌گذاری عددی فایل‌ها برای ترتیب صحیح** | مرتب‌سازی `input/` بر اساس **آخرین عدد** در نام فایل انجام می‌شود. | از نام‌هایی مثل `page_001.png`, `page_002.png`, … استفاده کنید. نام‌هایی مثل `1.png`, `10.png`, `2.png` ترتیب را بهم می‌ریزند. |
| **بازیابی (Resume) OCR بر اساس هدرهای `# Page N` در `ocr.full.md`** | سیستم صفحات انجام‌شده را با regex از روی فایل متنی می‌خواند. | اگر هدر `# Page N` را دستی حذف یا تغییر دهید، آن صفحه دوباره OCR می‌شود یا شمارش بهم می‌ریزد. |
| **در صورت خرابی مدل، صفحه با `[EMPTY_OR_FAILED]` ثبت می‌شود** | برای اینکه شمارش و پیمایش بهم نریزد. | در ویرایشگر OCR، صفحه‌ی `[EMPTY_OR_FAILED]` را بازبینی و متن را دستی وارد کنید. |

---

### 🌐 ۳. ترجمه و ایجنت کتاب (`book_agent/`)

| محدودیت | علت | راه‌حل / دور زدن |
|---|---|---|
| **احتمال تکرار/توهم مدل ترجمه** | حتی با پرامپت سخت‌گیرانه، مدل‌های کوچک ممکن است حلقه بزنند یا متن تکراری تولید کنند. | `main.detect_loop` و `BACKUP_MODEL` به‌طور خودکار فعال می‌شوند. اگر باز هم مشکل بود، آن صفحه را در OCR ساده‌تر یا به بخش‌های کوچک‌تر تقسیم کنید. |
| **شکست یک صفحه باعث توقف کل ترجمه می‌شود** | `BookBuilderAgent.run` در صورت `FAILED_TRANSLATION` متوقف می‌شود. | با دکمه‌ی «شروع ترجمه» مجدداً ادامه دهید (checkpoint ذخیره شده). ابتدا آن صفحه را در OCR اصلاح کنید. |
| **استفاده از DeepSeek API حالت ۱۰۰٪ آفلاین را می‌شکند** | درخواست به `api.deepseek.com` ارسال می‌شود. | اگر آفلاین بودن مهم است، گزینه‌ی Ollama را انتخاب کنید. DeepSeek فقط وقتی فعال است که کلید API در تنظیمات وارد شده باشد. |
| **کیفیت ترجمه به کیفیت OCR وابسته است** | ایجنت ترجمه متن استخراج‌شده را ترجمه می‌کند. اگر OCR خراب باشد، ترجمه هم خراب می‌شود. | مرحله‌ی «ویرایش OCR» را جدی بگیرید — این بزرگ‌ترین اهرم کیفیت است. |
| **ترجمه‌ی فرمول‌ها** | فرمول‌ها عمداً ترجمه نمی‌شوند (فقط متن‌ها). | اگر فرمول در OCR به‌هم‌ریخته باشد، ترجمه‌ی اطراف آن هم ممکن است نامفهوم شود. |

---

### 📤 ۴. صادرکننده‌ها (`book_agent/exporters/`)

| محدودیت | علت | راه‌حل / دور زدن |
|---|---|---|
| **PDF: بدون سرصفحه/پاصفحه و شماره‌ی خودکار** | `pdf_exporter.py` از `--no-pdf-header-footer` استفاده می‌کند و CSS `@page` فقط حاشیه و A4 را تعریف می‌کند. | شماره‌ی صفحه در Markdown به صورت `# Page N` (عنوان H1) موجود است که در PDF به‌عنوان `page-break-before: always` عمل می‌کند (هر صفحه‌ی OCR = صفحه‌ی جدید PDF). |
| **PDF: فرمول‌های بسیار پهن ممکن است بریده شوند** | CSS `@media print` برای جلوگیری از کوچک شدن کل صفحه، `overflow: hidden` گذاشته است. | فرمول‌های خیلی عریض (مثل آرایه‌های بزرگ) ممکن است در لبه بریده شوند. در چنین مواردی، فرمول را در OCR به چند خط تقسیم کنید یا در `utils.py` مقدار `overflow-x: auto` را برای `.katex-display` در print برگردانید (به قیمت احتمال کوچک شدن صفحه). |
| **DOCX: نیاز به نصب فونت Vazirmatn روی ویندوز** | کد `python-docx` نام فونت را `Vazirmatn` ثبت می‌کند، اما Word فقط اگر فونت روی سیستم نصب باشد آن را نمایش می‌دهد. | فایل `web/static/vendor/fonts/Vazirmatn-Regular.ttf` را روی ویندوز نصب کنید (راست‌کلیک → Install for all users). یا در `docx_exporter.py` پارامتر `font_name="Tahoma"` را جایگزین کنید. |
| **DOCX: فرمول‌های لاتک بسیار خراب ممکن است به‌صورت متن خام نمایش داده شوند** | Pandoc با `texmath` فرمول‌های معتبر را به OMML (فرمول Word) تبدیل می‌کند، اما برای فرمول‌های ناقص (آرایه‌های نامتوازن، `\partialت`، `\intop`) هشدار می‌دهد و آن‌ها را به متن خام تبدیل می‌کند. | کد `_sanitize_math_for_pandoc` موارد رایج (`\intop`, `\mathrm` + فارسی, `\command` + فارسی, `\PersianWord`) را اصلاح می‌کند. برای آرایه‌های پیچیده‌ی خراب، در OCR دستی اصلاح کنید. |
| **DOCX: جداول به‌صورت تصویر جاسازی می‌شوند (نه جدول قابل ویرایش Word)** | در مرحله‌ی grounding، جداول به‌صورت `table` شناسایی و برش (crop) می‌شوند. | اگر می‌خواهید جدول واقعی Word داشته باشید، باید در OCR دستی متن جدول را به Markdown table تبدیل کنید (ستون‌ها با `|`). |
| **EPUB: فونت جاسازی‌شده توسط همه‌ی کتاب‌خوان‌ها خوانده نمی‌شود** | بعضی کتاب‌خوان‌ها (مثل Kobo قدیمی یا Adobe Digital Editions) به‌طور پیش‌فرض فونت ناشر را نادیده می‌گیرند. | در تنظیمات کتاب‌خوان، گزینه‌ی «Publisher Font» / «Use embedded fonts» را فعال کنید. Calibre Viewer و Thorium و Apple Books درست کار می‌کنند. |
| **EPUB: MathML ممکن است توسط کتاب‌خوان‌ها پشتیبانی نشود** | EPUB از `latex2mathml` استفاده می‌کند (اختیاری). اگر کتاب‌خوان MathML را نداند، فرمول به‌صورت متن خوانا (fallback `_simple_latex_to_text`) نمایش داده می‌شود. | برای نمایش کامل ریاضی در EPUB، از کتاب‌خوان‌های مدرن (Thorium، Calibre 6+، Apple Books) استفاده کنید. |
| **EPUB: فصل‌بندی ثابت ۱۰ صفحه‌ای و TOC انگلیسی** | `epub_exporter.py` صفحات را در گروه‌های ۱۰تایی تقسیم می‌کند و برای جلوگیری از مشکل bidi/tofu در کتاب‌خوان‌ها، عنوان TOC را `Pages X-Y` (لاتین) می‌گذارد. | این یک تصمیم طراحی است. برای فصل‌بندی معنایی (بر اساس `#` تیترها)، باید `epub_exporter.py` را تغییر دهید. |
| **LaTeX: فایل خروجی سانیتایز نمی‌شود** | `latex_exporter.py` فقط `pypandoc.convert_text` را با هدر `xepersian` صدا می‌زند و برخلاف `docx_exporter.py` فرمول‌ها را اصلاح نمی‌کند. | اگر فرمول‌های خراب دارید، ابتدا در OCR اصلاح کنید یا از `docx_exporter.py` الگو بگیرید و `_sanitize_math_for_pandoc` را به `latex_exporter.py` اضافه کنید. |
| **HTML مستقل: حجم فایل زیاد** | فونت Vazirmatn و KaTeX به‌صورت Base64 درون فایل جاسازی می‌شوند. | برای کاهش حجم، از خروجی ZIP (Markdown خام + assets) استفاده کنید یا در `utils.py` گزینه‌ی عدم جاسازی فونت/KaTeX را اضافه کنید. |
| **ZIP: فقط فایل ترجمه و `assets/` را شامل می‌شود** | `zip_exporter.py` فایل `TRANSLATION_FULL_FILE` و پوشه‌ی `assets/` را بسته‌بندی می‌کند. | پوشه‌ی `structured/` (JSONها) در ZIP نیست. برای بکاپ کامل، `output/` را دستی کپی کنید. |

---

### 🖥️ ۵. رابط کاربری وب (`web/`)

| محدودیت | علت | راه‌حل / دور زدن |
|---|---|---|
| **فقط یک تسک پس‌زمینه هم‌زمان** | `JobManager.is_running` به‌عنوان قفل سراسری عمل می‌کند. | قبل از شروع تسک جدید، تسک فعلی را متوقف کنید (دکمه‌ی ⏹ یا صبر تا پایان). |
| **پیش‌نمایش زنده‌ی OCR برای متن‌های خیلی طولانی غیرفعال می‌شود** | اگر `ta.value.length > 1,000,000` کاراکتر شود، مرورگر ممکن است هنگ کند. | متن را به بخش‌های کوچک‌تر تقسیم کنید، یا پیش‌نمایش را نادیده بگیرید و فقط در ویرایشگر خام کار کنید. |
| **چک کردن Ollama در `/api/health` ممکن است سرور را تا ۲ ثانیه بلوکه کند** | `core.check_ollama()` سینک اجرا می‌شود و timeout آن ۲ ثانیه است. | اگر Ollama پاسخ‌نمی‌دهد (خاموش یا پشت پروکسی)، داشبورد کند به‌نظر می‌رسد. Ollama را روشن کنید یا پراکسی را غیرفعال کنید. |
| **ذخیره‌ی تنظیمات در حین اجرای تسک ممنوع (HTTP 409)** | `api_config_save` و `api_config_raw_save` وجود تسک در حال اجرا را چک می‌کنند. | ابتدا تسک را متوقف کنید، سپس تنظیمات را ذخیره کنید. تغییر `config.py` باعث reload خودکار Uvicorn می‌شود. |
| **حجم آپلود محدود است** | تصاویر: حداکثر ۲۰ MB هر فایل؛ PDF: حداکثر ۵۰۰ MB. | فایل‌های بزرگ‌تر را از قبل به چند فایل تقسیم کنید یا با ابزارهای دیگر (مثل PyMuPDF CLI) فشرده کنید. |
| **بدون احراز هویت و رمزنگاری** | سرور فقط روی `127.0.0.1` گوش می‌دهد. | این برنامه برای استفاده‌ی محلی است؛ آن را روی شبکه‌ی عمومی باز نکنید. |
| **مرورگر ممکن است تصاویر صفحات را کش کند** | با وجود `Cache-Control: no-store` و `?t=Date.now()`، گاهی کش مرورگر باقی می‌ماند. | با `Ctrl+F5` صفحه را رفرش کنید. |

---

### 📦 ۶. نصب آفلاین و وابستگی‌ها

| محدودیت | علت | راه‌حل / دور زدن |
|---|---|---|
| **`download_offline.bat` به اینترنت نیاز دارد** | دانلود wheelها از PyPI و Pandoc از GitHub. | ابتدا روی کامپیوتر آنلاین اجرا کنید، سپس پوشه را منتقل کنید. |
| **`install_offline.bat` از `--force-reinstall` استفاده می‌کند** | تا مطمئن شود نسخه‌های جدید نصب می‌شوند. | ممکن است کمی کند باشد (۳۰ تا ۶۰ ثانیه). عادی است. |
| **پکیج‌هایی که wheel آماده برای `cp310-win_amd64` ندارند** | `pip download --only-binary=:all:` فقط wheel می‌گیرد. | اگر پکیجی فقط سورس دارد، دانلود خطا می‌دهد. در `requirements.txt` فقط پکیج‌هایی را بگذارید که wheel آماده دارند (همه‌ی پکیج‌های فعلی این شرط را دارند). |
| **نسخه‌ی `pip` پین شده روی `23.3.2`** | برای سازگاری با `--use-deprecated=legacy-resolver` و برخی متادیتاها. | اگر به‌روزرسانی pip مشکل ایجاد کرد، نسخه‌ی بالاتر را نصب کنید و دستورات دانلود را با resolver جدید تست کنید. |
| **MiKTeX در حالت آفلاین ممکن است پنجره‌ی نصب بسته‌ها را باز کند** | اگر بسته‌ای مثل `upquote.sty` روی سیستم کش نشده باشد، MiKTeX سعی می‌کند از اینترنت بگیرد. | یک بار روی سیستم آنلاین `mpm --install=xepersian --install=upquote ...` را اجرا کنید. یا از `latex_exporter` صرف‌نظر کنید و از DOCX/PDF استفاده کنید. |
| **در `install_offline.bat` متغیر `PYPANDOC_PANDOC` در همان نشست CMD اعمال نمی‌شود** | `setx` فقط برای نشست‌های بعدی است. | CMD را ببندید و باز کنید (یا کامپیوتر را ری‌استارت کنید). یا از کد `set "PYPANDOC_PANDOC=%CD%\bin\pandoc.exe"` هم استفاده کنید (در نسخه‌ی جدید اسکریپت اضافه شده است). |

---

### 🛡️ ۷. موارد امنیتی و حقوقی

| مورد | توضیح | توصیه |
|---|---|---|
| **کپی‌رایت کتاب‌های ورودی** | این ابزار برای ترجمه‌ی کتاب‌های دارای کپی‌رایت استفاده می‌شود و مسئولیت حقوقی بر عهده‌ی کاربر است. | فقط کتاب‌هایی را ترجمه کنید که مالک قانونی آن‌ها هستید یا اجازه‌ی ترجمه دارید. |
| **عدم رمزنگاری کلید DeepSeek API** | کلید API به‌صورت متن ساده در `config.py` ذخیره می‌شود. | از فایل‌های `config.py` خود در گیت‌هاب محافظت کنید. اگر پروژه را منتشر می‌کنید، کلید واقعی را در مخزن نگذارید. |
| **اجرای محلی فقط** | سرور به `127.0.0.1` بایند شده. | برنامه را روی IP عمومی باز نکنید (بدون احراز هویت). |

---

### 📌 جمع‌بندی سریع

- **قبل از شروع:** مطمئن شوید Chrome/Edge و Pandoc (از `bin/`) در دسترس‌اند و Ollama روشن است.
- **برای PDF بدون دردسر:** از ویندوز ۱۰/۱۱ با Edge استفاده کنید.
- **برای DOCX:** فونت Vazirmatn را نصب کنید.
- **برای EPUB:** کتاب‌خوان مدرن (Thorium/Calibre) انتخاب کنید.
- **برای فایل‌های خیلی بزرگ:** به بخش‌های کوچک‌تر تقسیم کنید و از Resume استفاده کنید.
- **برای کیفیت بالا:** مرحله‌ی «ویرایش OCR» را جدی بگیرید و فرمول‌های مشکل‌دار را دستی اصلاح کنید.

اگر محدودیتی مشاهده کردید که در این سند نیست، لطفاً یک [Issue جدید](https://github.com/salehmohaghegh-glitch/LocalBookTranslatorOllama/issues/new) باز کنید تا به این فهرست اضافه شود.

---

## 🇬🇧 Known Limitations and Workarounds

This document is a candid list of the current limitations of **LocalBookTranslatorOllama** (v3.0) and the ways to work around or mitigate them. Being aware of these helps set realistic expectations and make faster decisions when problems arise.

---

### 🖥️ 1. System & Environment Prerequisites

| Limitation | Cause | Workaround |
|---|---|---|
| **PDF export requires Chrome or Edge** | `pdf_exporter.py` uses Chromium headless (WeasyPrint couldn't execute KaTeX JS). | Edge is pre-installed on Windows 10/11. If removed, install Chrome or Edge. No other fallback (wkhtmltopdf/WeasyPrint) exists in the current code. |
| **DOCX/LaTeX export requires Pandoc** | `docx_exporter.py` and `latex_exporter.py` shell out to Pandoc. | Pandoc is shipped in `requirements offline/pandoc/pandoc.exe`; `install_offline.bat` copies it to `bin/` and sets `PYPANDOC_PANDOC`. **Close and reopen CMD** after install so the env var applies. |
| **LaTeX compilation requires XeLaTeX + XePersian** | `latex_exporter.py` only emits `.tex` with a `xepersian` preamble; compiling to PDF is up to the user. | Install MiKTeX or TeX Live. For offline use, pre-cache packages (`xepersian`, `upquote`, `amsmath`, …) via `mpm --install=...` while online. |
| **Portable Python is Windows 64-bit only (3.10.11 embeddable)** | `download_vendor.bat` fetches only `python-3.10.11-embed-amd64.zip`. | On Linux/macOS, use a system Python with `requirements.txt`. |
| **Memory & VRAM** | `deepseek-ocr:3b` needs ~6.5 GB VRAM; `gemma4Translate:latest` ~4 GB. Large books also tax RAM. | Minimum 16 GB RAM + 8 GB VRAM. For 300+ page books, 32 GB RAM is recommended. Without enough VRAM, models fall back to CPU (much slower). |

---

### 🔍 2. OCR & Structured Extraction (`grounding/`)

| Limitation | Cause | Workaround |
|---|---|---|
| **`deepseek-ocr:3b` does not always return grounding coordinates** | On image-heavy pages (covers) or long prompts, the model sometimes outputs plain text without `type[[x1,y1,x2,y2]]`. | The current code falls back to a single `paragraph` with bbox `[0,0,1,1]`. No image cropping happens for such pages; the original page image is shown in the editor instead. |
| **Coordinate space assumed to be 0–1000** | `parse_grounding_output` divides `x1..y2` by `1000.0` (matches `deepseek-ocr` behavior). | If you use another OCR model (e.g. `glm-ocr`) with pixel or 0–1 normalized coordinates, bboxes will be wrong. Adapt `parse_grounding_output` for that model. |
| **Numeric filenames required for correct order** | `input/` is sorted by the **last number** in the filename. | Use `page_001.png`, `page_002.png`, … Names like `1.png`, `10.png`, `2.png` will be ordered incorrectly. |
| **OCR resume relies on `# Page N` headers in `ocr.full.md`** | The system reads them via regex to know what's done. | Manually deleting or editing `# Page N` may cause re-OCR or miscounting. |
| **Failed pages are recorded as `[EMPTY_OR_FAILED]`** | To keep page counting and navigation intact. | Review `[EMPTY_OR_FAILED]` pages in the OCR editor and enter the text manually. |

---

### 🌐 3. Translation & Book Agent (`book_agent/`)

| Limitation | Cause | Workaround |
|---|---|---|
| **Translation model may loop or hallucinate** | Even with strict prompts, small models can repeat text or produce `<think>` tags. | `main.detect_loop` and `BACKUP_MODEL` engage automatically. If it still happens, simplify the page in OCR or split it into smaller sections. |
| **A single failed page stops the whole translation run** | `BookBuilderAgent.run` halts on `FAILED_TRANSLATION`. | Click "Start Translation" again to resume (checkpoint is preserved). First fix that page in OCR. |
| **DeepSeek API breaks 100% offline mode** | Requests go to `api.deepseek.com`. | Choose Ollama if offline matters. DeepSeek is only active when an API key is set in Settings. |
| **Translation quality is bounded by OCR quality** | The agent translates the extracted text. Bad OCR → bad translation. | Take the "Edit OCR" step seriously — it's your biggest quality lever. |
| **Formulas are never translated** | Only text-like elements are translated; formulas are kept verbatim. | If a formula is broken in OCR, surrounding translation may become nonsensical. |

---

### 📤 4. Exporters (`book_agent/exporters/`)

| Limitation | Cause | Workaround |
|---|---|---|
| **PDF: no automatic header/footer or page numbers** | `pdf_exporter.py` passes `--no-pdf-header-footer`; CSS `@page` only sets A4 size and margins. | `# Page N` (an H1 heading in Markdown) triggers `page-break-before: always` in print CSS, giving one PDF page per OCR page. |
| **PDF: extremely wide formulas may be clipped** | `@media print` uses `overflow: hidden` to prevent Chromium from shrinking the whole page. | Very wide arrays may get cut at the edge. Split the formula into multiple lines in OCR, or change `overflow-x: auto` for `.katex-display` in `utils.py` (at the risk of page scaling). |
| **DOCX: requires Vazirmatn font installed on Windows** | `python-docx` records `Vazirmatn` as the font, but Word only renders it if installed. | Install `web/static/vendor/fonts/Vazirmatn-Regular.ttf` on Windows (right-click → Install for all users). Or set `font_name="Tahoma"` in `docx_exporter.py`. |
| **DOCX: severely broken LaTeX may render as raw TeX** | Pandoc's `texmath` converts valid LaTeX to OMML, but warns and falls back to raw text on broken formulas (unbalanced arrays, `\partialت`, `\intop`). | `_sanitize_math_for_pandoc` fixes common cases (`\intop`, `\mathrm` + Persian, `\command` + Persian, `\PersianWord`). For deeply broken arrays, fix them in OCR. |
| **DOCX: tables are embedded as images (not editable Word tables)** | Grounding classifies tables as cropped `table` elements. | For real Word tables, convert the OCR content manually to a Markdown table (`|` separators). |
| **EPUB: embedded font not honoured by all e-readers** | Some readers (old Kobo, Adobe Digital Editions) ignore publisher fonts by default. | Enable "Publisher Font" / "Use embedded fonts" in the reader settings. Calibre Viewer, Thorium, Apple Books work out of the box. |
| **EPUB: MathML may not be supported by some readers** | EPUB uses `latex2mathml` (optional). If the reader lacks MathML support, formulas fall back to readable text via `_simple_latex_to_text`. | Use a modern reader (Thorium, Calibre 6+, Apple Books) for full math rendering. |
| **EPUB: fixed 10-page chapters with ASCII TOC titles** | `epub_exporter.py` groups pages in chunks of 10 and titles TOC entries `Pages X-Y` (Latin) to avoid tofu/bidi glitches. | This is a design decision. For semantic chapters (based on headings), modify `epub_exporter.py`. |
| **LaTeX: output is not sanitized** | `latex_exporter.py` just calls `pypandoc.convert_text` with a `xepersian` preamble and doesn't sanitize formulas like `docx_exporter.py` does. | Fix broken formulas in OCR first, or port `_sanitize_math_for_pandoc` into `latex_exporter.py`. |
| **Standalone HTML: large file size** | Vazirmatn and KaTeX are embedded as base64. | Use the ZIP export (raw Markdown + assets) or add an option in `utils.py` to skip font/KaTeX embedding. |
| **ZIP: only includes translation Markdown + `assets/`** | `zip_exporter.py` bundles `TRANSLATION_FULL_FILE` and `assets/`. | `structured/` JSONs are not included. Back up `output/` manually for a full copy. |

---

### 🖥️ 5. Web UI (`web/`)

| Limitation | Cause | Workaround |
|---|---|---|
| **Only one background task at a time** | `JobManager.is_running` is a global lock. | Stop the current task first (⏹ button or wait for completion). |
| **Live OCR preview disabled for very long text** | When `ta.value.length > 1,000,000` chars, the browser may freeze. | Work on smaller text chunks, or ignore the preview and edit raw text. |
| **`/api/health` may block the server up to 2 seconds** | `core.check_ollama()` runs synchronously with a 2 s timeout. | If Ollama is unresponsive (off or behind a proxy), the dashboard feels slow. Start Ollama or disable the proxy. |
| **Saving settings while a task is running is rejected (HTTP 409)** | `api_config_save` and `api_config_raw_save` check for an active task. | Stop the task, then save. Editing `config.py` triggers a Uvicorn auto-reload. |
| **Upload size limits** | Images: 20 MB per file; PDFs: 500 MB. | Split large files or compress them with external tools (e.g. PyMuPDF CLI). |
| **No authentication or encryption** | The server binds to `127.0.0.1`. | Local use only; do not expose it on a public network. |
| **Browser may cache page images** | Despite `Cache-Control: no-store` and `?t=Date.now()`, some caches linger. | Refresh with `Ctrl+F5`. |

---

### 📦 6. Offline Install & Dependencies

| Limitation | Cause | Workaround |
|---|---|---|
| **`download_offline.bat` needs internet** | Downloads wheels from PyPI and Pandoc from GitHub. | Run it on an online PC, then transfer the folder. |
| **`install_offline.bat` uses `--force-reinstall`** | Ensures fresh, clean installations. | It may take 30–60 s. Normal. |
| **Packages without cp310-win_amd64 wheels fail** | `pip download --only-binary=:all:` only fetches wheels. | Only put wheel-available packages in `requirements.txt` (all current packages qualify). |
| **`pip` pinned to `23.3.2`** | Compatibility with `--use-deprecated=legacy-resolver` and some legacy metadata. | Upgrade `pip` and drop the flag if you hit issues. |
| **MiKTeX may prompt to install packages offline** | If a package like `upquote.sty` isn't cached locally, MiKTeX tries to download it. | While online, run `mpm --install=xepersian --install=upquote ...` once. Or skip LaTeX export and use DOCX/PDF. |
| **`PYPANDOC_PANDOC` not applied in the same CMD session** | `setx` only affects future sessions. | Close and reopen CMD (or reboot). The latest `install_offline.bat` also includes `set "PYPANDOC_PANDOC=..."` for the current session. |

---

### 🛡️ 7. Legal & Security Notes

| Item | Note | Recommendation |
|---|---|---|
| **Copyright of input books** | The tool can translate copyrighted books; legal responsibility lies with the user. | Only translate books you legally own or have translation rights for. |
| **DeepSeek API key stored in plain text** | The key is written to `config.py` as plain text. | Do not commit `config.py` with a real key to GitHub. |
| **Local-only server** | Bound to `127.0.0.1`. | Do not expose it to public IPs (no authentication). |

---

### 📌 Quick Summary

- **Before starting:** ensure Chrome/Edge and Pandoc (in `bin/`) are available and Ollama is running.
- **Frictionless PDF:** use Windows 10/11 with Edge.
- **For DOCX:** install Vazirmatn on Windows.
- **For EPUB:** use a modern reader (Thorium/Calibre).
- **For very large books:** split into chunks and use resume.
- **For best quality:** treat "Edit OCR" as critical and fix broken formulas manually.

If you hit a limitation not listed here, please [open a new Issue](https://github.com/salehmohaghegh-glitch/LocalBookTranslatorOllama/issues/new) so we can add it.

---

## 🇨🇳 已知限制与解决方案

本文档坦诚列出 **LocalBookTranslatorOllama** (v3.0) 的当前限制及应对方法。了解这些限制有助于设定合理预期并在遇到问题时快速决策。

---

### 🖥️ 1. 系统与环境要求

| 限制 | 原因 | 解决方案 |
|---|---|---|
| **PDF 导出需要 Chrome 或 Edge** | `pdf_exporter.py` 使用无头 Chromium（WeasyPrint 无法执行 KaTeX JS）。 | Windows 10/11 自带 Edge。若被移除，请安装 Chrome 或 Edge。当前代码没有其他回退（wkhtmltopdf/WeasyPrint）。 |
| **DOCX/LaTeX 导出需要 Pandoc** | `docx_exporter.py` 和 `latex_exporter.py` 调用外部 Pandoc。 | Pandoc 已在 `requirements offline/pandoc/pandoc.exe` 中提供；`install_offline.bat` 会将其复制到 `bin/` 并设置 `PYPANDOC_PANDOC`。**安装后请关闭并重新打开 CMD**。 |
| **LaTeX 编译需要 XeLaTeX + XePersian** | `latex_exporter.py` 仅生成带 `xepersian` 前导的 `.tex` 文件，不负责编译。 | 安装 MiKTeX 或 TeX Live。离线使用请提前在线缓存 `xepersian`、`upquote`、`amsmath` 等包（`mpm --install=...`）。 |
| **便携式 Python 仅支持 Windows 64 位（3.10.11 嵌入式）** | `download_vendor.bat` 只下载 `python-3.10.11-embed-amd64.zip`。 | Linux/macOS 请使用系统 Python + `requirements.txt`。 |
| **内存与显存** | `deepseek-ocr:3b` 约需 6.5 GB 显存；`gemma4Translate:latest` 约 4 GB。大书还吃内存。 | 最低 16 GB RAM + 8 GB 显存。300 页以上建议 32 GB RAM。显存不足时会回退 CPU（非常慢）。 |

---

### 🔍 2. OCR 与结构化提取 (`grounding/`)

| 限制 | 原因 | 解决方案 |
|---|---|---|
| **`deepseek-ocr:3b` 不总是返回 grounding 坐标** | 在图像密集型页面（封面）或长提示下，模型有时只输出纯文本而不带 `type[[x1,y1,x2,y2]]`。 | 当前代码会回退为单个 `paragraph`（bbox `[0,0,1,1]`）。这类页面不会裁剪图片；编辑器中间栏显示整页原图。 |
| **坐标系假定为 0–1000** | `parse_grounding_output` 将 `x1..y2` 除以 `1000.0`（匹配 `deepseek-ocr` 行为）。 | 若使用其他 OCR 模型（如 `glm-ocr`，使用像素或 0–1 归一化），bbox 会错位。需调整 `parse_grounding_output`。 |
| **需要数字文件名以保证顺序** | `input/` 按文件名中的**最后一个数字**排序。 | 使用 `page_001.png`、`page_002.png` 等。`1.png`、`10.png`、`2.png` 会排序错乱。 |
| **OCR 断点续传依赖 `ocr.full.md` 中的 `# Page N` 标题** | 系统用正则读取已完成的页。 | 手动删除或修改 `# Page N` 可能导致重做或计数错乱。 |
| **失败页面记录为 `[EMPTY_OR_FAILED]`** | 保持页数与导航完整。 | 在 OCR 编辑器中检查并手动填写内容。 |

---

### 🌐 3. 翻译与书本代理 (`book_agent/`)

| 限制 | 原因 | 解决方案 |
|---|---|---|
| **翻译模型可能循环或幻觉** | 即使提示严格，小模型仍可能重复或输出 `<think>`。 | `main.detect_loop` 与 `BACKUP_MODEL` 会自动接管。若仍出现，在 OCR 中简化或拆页。 |
| **单页失败会中止整次翻译** | `BookBuilderAgent.run` 遇到 `FAILED_TRANSLATION` 会停止。 | 再次点击"开始翻译"即可续传（检查点保留）。先修复该页 OCR。 |
| **DeepSeek API 会破坏 100% 离线模式** | 请求会发往 `api.deepseek.com`。 | 需要离线请选 Ollama。DeepSeek 仅在设置中填写 API Key 后启用。 |
| **翻译质量受限于 OCR 质量** | 代理翻译的是已提取文本。OCR 差 → 翻译差。 | 重视"编辑 OCR"步骤——这是提升质量的关键。 |
| **公式不会被翻译** | 仅翻译文本类元素，公式按原样保留。 | 若公式在 OCR 中已损坏，周围译文可能不通。 |

---

### 📤 4. 导出器 (`book_agent/exporters/`)

| 限制 | 原因 | 解决方案 |
|---|---|---|
| **PDF：无自动页眉/页脚/页码** | `pdf_exporter.py` 传入 `--no-pdf-header-footer`；CSS `@page` 仅设置 A4 与边距。 | Markdown 中的 `# Page N`（H1）在打印 CSS 中触发 `page-break-before: always`，实现每 OCR 页对应一页 PDF。 |
| **PDF：超宽公式可能被裁切** | `@media print` 使用 `overflow: hidden` 防止 Chromium 整体缩小页面。 | 极宽的 array 可能在边缘被裁。可在 OCR 中拆成多行，或修改 `utils.py` 中 `.katex-display` 的 `overflow-x: auto`（代价是可能整体缩放）。 |
| **DOCX：Windows 必须安装 Vazirmatn 字体** | `python-docx` 将字体名写为 `Vazirmatn`，但 Word 仅在该字体已安装时正确显示。 | 在 Windows 上安装 `web/static/vendor/fonts/Vazirmatn-Regular.ttf`（右键 → Install for all users）。或在 `docx_exporter.py` 中设置 `font_name="Tahoma"`。 |
| **DOCX：严重损坏的 LaTeX 可能显示为原始 TeX** | Pandoc 的 `texmath` 能将合法 LaTeX 转为 OMML，但对损坏公式（不平衡 array、`\partialت`、`\intop`）发出警告并回退为纯文本。 | `_sanitize_math_for_pandoc` 修复常见情况（`\intop`、`\mathrm`+波斯语、`\command`+波斯语、`\PersianWord`）。深层损坏的 array 请在 OCR 中修正。 |
| **DOCX：表格以图片嵌入（非可编辑 Word 表格）** | Grounding 将表格识别为裁剪后的 `table` 元素。 | 如需真正的 Word 表格，在 OCR 中手动转为 Markdown 表格（用 `|`）。 |
| **EPUB：部分电子书阅读器不认内嵌字体** | 一些阅读器（旧 Kobo、Adobe Digital Editions）默认忽略发布者字体。 | 在阅读器设置中开启"Publisher Font" / "Use embedded fonts"。Calibre Viewer、Thorium、Apple Books 默认可行。 |
| **EPUB：部分阅读器不支持 MathML** | EPUB 使用 `latex2mathml`（可选）。若阅读器不支持 MathML，公式会回退为可读文本（`_simple_latex_to_text`）。 | 使用现代阅读器（Thorium、Calibre 6+、Apple Books）获得完整数学渲染。 |
| **EPUB：固定 10 页一章，TOC 标题为英文** | `epub_exporter.py` 每 10 页分章，TOC 标题用 `Pages X-Y`（拉丁）以避开 tofu/bidi 问题。 | 这是设计决定。如需按标题分章，请修改 `epub_exporter.py`。 |
| **LaTeX：输出未做净化** | `latex_exporter.py` 仅调用 `pypandoc.convert_text` 加 `xepersian` 前导，不像 `docx_exporter.py` 那样净化公式。 | 先在 OCR 中修复损坏公式，或将 `_sanitize_math_for_pandoc` 移植到 `latex_exporter.py`。 |
| **独立 HTML：文件体积大** | Vazirmatn 和 KaTeX 以 base64 内嵌。 | 使用 ZIP 导出（原始 Markdown + 资源），或在 `utils.py` 中添加跳过嵌入的选项。 |
| **ZIP：仅包含翻译 Markdown + `assets/`** | `zip_exporter.py` 打包 `TRANSLATION_FULL_FILE` 和 `assets/`。 | 不含 `structured/` JSON。如需完整备份，请手动复制 `output/`。 |

---

### 🖥️ 5. Web 界面 (`web/`)

| 限制 | 原因 | 解决方案 |
|---|---|---|
| **同时只能运行一个后台任务** | `JobManager.is_running` 作为全局锁。 | 先停止当前任务（⏹ 按钮或等待完成）。 |
| **超长文本时禁用 OCR 实时预览** | 当 `ta.value.length > 1,000,000` 字符时浏览器可能卡死。 | 分小段处理，或忽略预览直接编辑原文。 |
| **`/api/health` 可能阻塞服务器最多 2 秒** | `core.check_ollama()` 为同步调用，超时 2 秒。 | 若 Ollama 无响应（未启动或代理拦截），仪表盘会变慢。启动 Ollama 或关闭代理。 |
| **任务运行中禁止保存设置（HTTP 409）** | `api_config_save` 和 `api_config_raw_save` 会检查运行中的任务。 | 先停止任务再保存。编辑 `config.py` 会触发 Uvicorn 自动重载。 |
| **上传大小限制** | 图片：单文件 20 MB；PDF：500 MB。 | 拆分大文件或用外部工具压缩（如 PyMuPDF CLI）。 |
| **无认证与加密** | 服务器绑定 `127.0.0.1`。 | 仅限本机使用；不要暴露到公网。 |
| **浏览器可能缓存页面图片** | 尽管有 `Cache-Control: no-store` 和 `?t=Date.now()`，部分缓存仍可能残留。 | 用 `Ctrl+F5` 强制刷新。 |

---

### 📦 6. 离线安装与依赖

| 限制 | 原因 | 解决方案 |
|---|---|---|
| **`download_offline.bat` 需要联网** | 从 PyPI 下载 wheel、从 GitHub 下载 Pandoc。 | 在联网电脑上执行，然后传输整个文件夹。 |
| **`install_offline.bat` 使用 `--force-reinstall`** | 确保干净、最新的安装。 | 可能需要 30–60 秒。属正常。 |
| **无 cp310-win_amd64 wheel 的包会失败** | `pip download --only-binary=:all:` 只下载 wheel。 | `requirements.txt` 中只放有现成 wheel 的包（当前所有包都满足）。 |
| **`pip` 固定为 `23.3.2`** | 与 `--use-deprecated=legacy-resolver` 及部分旧元数据兼容。 | 如遇问题，可升级 `pip` 并去掉该标志。 |
| **MiKTeX 离线时可能弹出安装窗口** | 若 `upquote.sty` 等包未缓存，MiKTeX 会尝试联网下载。 | 联网时先执行 `mpm --install=xepersian --install=upquote ...`。或跳过 LaTeX 导出，使用 DOCX/PDF。 |
| **`PYPANDOC_PANDOC` 在当前 CMD 会话不生效** | `setx` 仅影响后续会话。 | 关闭并重开 CMD（或重启）。最新版 `install_offline.bat` 也包含 `set "PYPANDOC_PANDOC=..."` 以在当前会话生效。 |

---

### 🛡️ 7. 法律与安全注意事项

| 项目 | 说明 | 建议 |
|---|---|---|
| **输入书籍的版权** | 工具可用于翻译受版权保护的书籍；法律责任由用户承担。 | 仅翻译您合法拥有或拥有翻译权的书籍。 |
| **DeepSeek API 密钥明文存储** | 密钥以明文写入 `config.py`。 | 不要把带真实密钥的 `config.py` 提交到 GitHub。 |
| **仅本地服务器** | 绑定到 `127.0.0.1`。 | 不要暴露到公网 IP（无认证机制）。 |

---

### 📌 快速总结

- **开始前：** 确保 Chrome/Edge 和 Pandoc（在 `bin/`）可用，且 Ollama 正在运行。
- **轻松生成 PDF：** 使用 Windows 10/11 + Edge。
- **DOCX：** Windows 上安装 Vazirmatn。
- **EPUB：** 使用现代阅读器（Thorium/Calibre）。
- **超大书：** 分块处理并使用断点续传。
- **最佳质量：** 重视"编辑 OCR"，手动修正损坏的公式。

若遇到本文档未列出的限制，请 [提交新的 Issue](https://github.com/salehmohaghegh-glitch/LocalBookTranslatorOllama/issues/new)，我们将补充到此列表。

---

## 🔗 Related Documents / مستندات مرتبط / 相关文档

- [`ARCHITECTURE.md`](./ARCHITECTURE.md) — System architecture / معماری سیستم / 系统架构
- [`INSTALLATION.md`](./INSTALLATION.md) — Setup & offline install / نصب و راه‌اندازی / 安装与离线部署
- [`USER_GUIDE.md`](./USER_GUIDE.md) — End-user workflow / راهنمای کاربر / 用户指南
- [`../README.md`](../README.md) — Project overview (multilingual) / مرور کلی / 项目概览
````
