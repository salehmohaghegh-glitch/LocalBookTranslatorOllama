# 📄 نسخه‌ی به‌روز `CONTRIBUTING.md`

این فایل را با محتوای زیر جایگزین کنید:

```markdown
# 🤝 راهنمای مشارکت در پروژه / Contributing Guide

[English](#-english-version) | [فارسی](#-نسخه-فارسی)

---

## 🇮🇷 نسخه‌ی فارسی

از اینکه به فکر مشارکت در **LocalBookTranslatorOllama** هستید، صمیمانه سپاسگزاریم! این پروژه با عشق و با هدف کمک به پژوهشگران، مترجمان و علاقه‌مندان کتاب‌های تخصصی فارسی ساخته شده است. هر نوع مشارکت — از گزارش خطا تا بهبود مستندات — ارزشمند است.

### 📜 آیین‌نامه‌ی رفتاری

- با احترام و صبوری با دیگران رفتار کنید.
- از توهین، تبعیض و برخورد خشن پرهیز کنید.
- منتظر پاسخ‌های دیرهنگام باشید؛ این پروژه با وقت آزاد نگهداری می‌شود.

### 🎯 چگونه می‌توانید مشارکت کنید؟

چند مسیر برای مشارکت وجود دارد:

| نوع مشارکت | چطور؟ |
|---|---|
| 🐛 **گزارش خطا** | با باز کردن [Issue جدید](https://github.com/salehmohaghegh-glitch/LocalBookTranslatorOllama/issues/new) |
| 💡 **پیشنهاد قابلیت** | با باز کردن Issue و برچسب `enhancement` |
| 📖 **بهبود مستندات** | ویرایش `README_*.md` یا پوشه‌ی `docs/` |
| 🌐 **ترجمه‌ی مستندات** | افزودن زبان جدید یا بهبود ترجمه‌های موجود |
| 🧑‍💻 **توسعه‌ی کد** | Pull Request برای رفع Bug یا افزودن قابلیت |
| 🧪 **تست** | اجرای پروژه و گزارش مشکلات |
| ⭐ **حمایت معنوی** | دادن ستاره به مخزن، معرفی به دوستان، نوشتن مطلب در بلاگ |

---

### 🐛 گزارش خطا (Bug Report)

قبل از باز کردن Issue:

1. **بررسی کنید که قبلاً گزارش نشده باشد**: [Issues](https://github.com/salehmohaghegh-glitch/LocalBookTranslatorOllama/issues) را جستجو کنید.
2. **آخرین نسخه را بررسی کنید**: شاید در نسخه‌ی جدید رفع شده باشد.

هنگام باز کردن Issue، این اطلاعات را حتماً ذکر کنید:

**الگوی گزارش خطا:**

```markdown
### توضیح خطا
یک توضیح کوتاه و روشن از اتفاقی که افتاد.

### مراحل بازتولید
1. فایل PDF با ... را آپلود کردم
2. دکمه‌ی «شروع OCR» را زدم
3. پس از ۱۰ دقیقه ...

### رفتار مورد انتظار
چه انتظاری داشتید که رخ دهد؟

### اسکرین‌شات یا متن خطا
```
(paste the error message here)
```

### اطلاعات سیستم
- **سیستم‌عامل:** Windows 11 / Ubuntu 22.04 / macOS ...
- **نسخه‌ی پایتون:** 3.10.11
- **نسخه‌ی برنامه:** 3.0
- **مدل OCR استفاده شده:** deepseek-ocr:3b / glm-ocr:latest
- **مدل ترجمه استفاده شده:** gemma4Translate:latest
- **حافظه‌ی گرافیکی:** NVIDIA RTX 4060 8GB
```

---

### 💡 پیشنهاد قابلیت (Feature Request)

قبل از پیشنهاد:

1. جستجو کنید که این قابلیت قبلاً پیشنهاد نشده باشد.
2. مطمئن شوید که با فلسفه‌ی پروژه (کار آفلاین، حفظ حریم خصوصی) سازگار است.

**الگوی پیشنهاد:**

```markdown
### عنوان
یک عنوان کوتاه و گویا

### مشکل فعلی
چه مشکلی وجود دارد که این قابلیت حل می‌کند؟

### راه‌حل پیشنهادی
چگونه پیشنهاد می‌کنید این کار انجام شود؟

### جایگزین‌ها
آیا راه‌حل دیگری هم در نظر دارید؟
```

---

### 🧑‍💻 راه‌اندازی محیط توسعه

#### ۱. Fork و Clone مخزن

```bash
# روی گیت‌هاب، دکمه‌ی Fork را بزنید، سپس:
git clone https://github.com/YOUR_USERNAME/LocalBookTranslatorOllama.git
cd LocalBookTranslatorOllama

# اضافه کردن remote اصلی (upstream)
git remote add upstream https://github.com/salehmohaghegh-glitch/LocalBookTranslatorOllama.git
```

#### ۲. نصب وابستگی‌ها

```bash
# ایجاد و فعال‌سازی محیط مجازی (اختیاری اما توصیه‌شده)
python -m venv venv
venv\Scripts\activate  # در ویندوز
# source venv/bin/activate  # در لینوکس/مک

# نصب پکیج‌ها
pip install -r requirements.txt
```

#### ۳. نصب مدل‌های Ollama

```bash
ollama pull deepseek-ocr:3b
ollama create gemma4Translate:latest -f ModelFileGemmaTranslatorMaker
```

#### ۴. اجرای برنامه در حالت توسعه

```bash
start.bat  # در ویندوز
# یا:
python web/run.py
```

---

### 📂 ساختار پروژه

```
LocalBookTranslatorOllama/
├── main.py                     # هسته‌ی CLI (مرجع منطق اصلی)
├── config.py                   # تنظیمات پروژه
├── prompts.py                  # پرامپت‌های مدل‌ها
├── pdf_converter.py            # تبدیل PDF به تصویر
│
├── grounding/                  # ماژول استخراج ساختاریافته
│   ├── extractor.py            # تماس با مدل OCR
│   ├── schema.py               # ساختار داده (Pydantic)
│   ├── image_cropper.py        # برش تصاویر
│   ├── structured_store.py     # ذخیره/خواندن JSON
│   └── prompts.py              # پرامپت‌های grounding
│
├── book_agent/                 # ایجنت ساخت کتاب نهایی
│   ├── agent.py                # ارکستراتور
│   ├── translator.py           # پوشش روی translate_page
│   ├── composer.py             # چینش نهایی
│   └── exporters/              # ماژول‌های صادرات
│       ├── pdf_exporter.py     # (Chromium headless)
│       ├── docx_exporter.py    # (Pandoc + python-docx)
│       ├── epub_exporter.py    # (EbookLib + MathML)
│       ├── latex_exporter.py   # (pypandoc + XePersian)
│       ├── html_exporter.py    # (self-contained HTML)
│       ├── zip_exporter.py     # (Markdown + assets)
│       └── utils.py            # قالب HTML مشترک
│
├── web/                        # رابط کاربری FastAPI
│   ├── app.py                  # نقاط پایانی API
│   ├── run.py                  # اجرای uvicorn
│   ├── templates/              # Jinja2 templates
│   └── static/                 # CSS/JS/فونت‌ها/KaTeX
│
└── docs/                       # مستندات تکمیلی
```

---

### 🎨 سبک کدنویسی

#### Python

- **نسخه:** حداقل Python 3.10.
- **Formatting:** از `black` و `isort` استفاده کنید (اختیاری اما توصیه می‌شود).
- **Type Hints:** برای توابع عمومی از type hints استفاده کنید.
- **Docstrings:** هر ماژول و هر تابع عمومی باید docstring داشته باشد.
- **نام‌گذاری:**
  - متغیرها و توابع: `snake_case`
  - کلاس‌ها: `PascalCase`
  - ثابت‌ها: `SCREAMING_SNAKE_CASE`

**الگوی تابع:**

```python
def process_page(
    image_path: Path,
    store: StructuredStore,
    page_num: int,
    model_name: str = "deepseek-ocr:3b",
) -> Page | None:
    """پردازش یک صفحه‌ی تصویری.

    Args:
        image_path: مسیر فایل تصویر.
        store: انبار داده‌ی ساختاریافته.
        page_num: شماره صفحه (1-based).
        model_name: نام مدل Ollama.

    Returns:
        شیء Page یا None در صورت خطا.
    """
    ...
```

#### JavaScript / CSS

- **Indentation:** ۲ یا ۴ فاصله (ثابت بمانید).
- **Naming:** `camelCase` برای متغیرها، `kebab-case` برای classها.
- **کامنت‌ها:** برای منطق پیچیده توضیح بنویسید.

#### HTML / Jinja2

- تورفتگی منظم (۲ فاصله).
- از `block` و `extends` به درستی استفاده کنید.
- از کدهای تکراری پرهیز کنید (partial بسازید).

---

### 📝 الگوی پیام Commit

ما از [Conventional Commits](https://www.conventionalcommits.org/) پیروی می‌کنیم:

```
<type>(<scope>): <subject>

<body>

<footer>
```

**انواع مجاز (type):**

| نوع | کاربرد |
|---|---|
| `feat` | افزودن قابلیت جدید |
| `fix` | رفع باگ |
| `docs` | تغییرات در مستندات |
| `style` | تغییرات ظاهری (بدون تغییر منطق) |
| `refactor` | بازنویسی کد بدون تغییر رفتار |
| `perf` | بهبود عملکرد |
| `test` | افزودن یا اصلاح تست |
| `chore` | کارهای حاشیه‌ای (به‌روزرسانی وابستگی، CI و...) |

**مثال‌ها:**

```bash
feat(epub): embed Vazirmatn font in EPUB output
fix(pdf): use headless Chromium instead of WeasyPrint
docs(readme): add language switcher to all README files
refactor(grounding): simplify schema validation
```

---

### 🔀 فرآیند Pull Request

#### ۱. ساخت شاخه‌ی جدید

```bash
# از main به‌روزترین نسخه را بگیرید
git checkout main
git pull upstream main

# شاخه‌ی جدید بسازید
git checkout -b feat/your-feature-name
# یا برای باگ:
git checkout -b fix/your-bug-name
```

#### ۲. کدنویسی و کامیت

```bash
# پس از هر تغییر منطقی:
git add .
git commit -m "feat(scraper): add support for nested tables"
```

#### ۳. همگام‌سازی با مخزن اصلی

```bash
git fetch upstream
git rebase upstream/main
# اگر تعارض بود، حل کنید
```

#### ۴. ارسال به مخزن خودتان

```bash
git push origin feat/your-feature-name
```

#### ۵. باز کردن Pull Request

به مخزن اصلی بروید، روی **Compare & pull request** کلیک کنید و این اطلاعات را پر کنید:

- **عنوان گویا:** `feat(epub): embed Vazirmatn font`
- **توضیح کامل:** چه چیزی تغییر کرد، چرا، چگونه تست شد.
- **لینک Issues مرتبط:** `Closes #42`
- **اسکرین‌شات** (اگر تغییر ظاهری است)

#### چک‌لیست قبل از ارسال

- [ ] کد بدون خطا اجرا می‌شود.
- [ ] تست‌های موجود (در صورت وجود) پاس می‌شوند.
- [ ] کد با سبک پروژه سازگار است.
- [ ] Docstrings اضافه شده‌اند.
- [ ] تغییرات در مستندات (در صورت نیاز) اعمال شده‌اند.
- [ ] Commit messages بر اساس Conventional Commits هستند.
- [ ] شاخه‌ی شما با `main` همگام است.

---

### 🧪 تست

در حال حاضر تست‌های خودکار برای همه‌ی بخش‌ها وجود ندارد، اما اگر می‌خواهید به بخش تست کمک کنید:

#### تست‌های پیشنهادی

```bash
# تست فرمول‌های ریاضی (نمونه‌های موجود)
pytest tests/test_math_sanitizer.py

# تست parser خروجی grounding
pytest tests/test_grounding_parser.py

# تست صادرکننده‌ی EPUB
pytest tests/test_epub_exporter.py
```

#### تست دستی

قبل از ارسال PR:

1. یک کتاب نمونه با فرمول و تصویر را از ابتدا (OCR → ترجمه → خروجی) اجرا کنید.
2. خروجی PDF، DOCX، EPUB را باز و بررسی کنید.
3. `start.bat` را اجرا کنید و داشبورد + ویرایشگر OCR را بررسی کنید.
4. اطمینان حاصل کنید که حداقل یک صفحه‌ی فارسی به درستی رندر می‌شود.

---

### 🌐 مشارکت در ترجمه‌ی مستندات

ما مستندات را به زبان‌های مختلف ارائه می‌دهیم. اگر می‌خواهید زبان جدیدی اضافه کنید:

1. کپی از `README.md` را با نام `README_XX.md` بسازید (XX = کد زبان ISO).
2. محتوا را به زبان مقصد ترجمه کنید.
3. در بالای فایل، Language Switcher را به‌روز کنید.
4. در تمام READMEهای دیگر، خط مربوط به زبان جدید را اضافه کنید.

**زبان‌های فعلی:**
- 🇬🇧 English (`README.md`)
- 🇮🇷 فارسی (`README_FA.md`)
- 🇨🇳 简体中文 (`README_ZH.md`)
- 🇸🇦 العربية (`README_AR.md`)
- 🇪🇸 Español (`README_ES.md`)

---

### 📝 مستندسازی

اگر قابلیت جدیدی اضافه کردید یا رفتار موجود تغییر کرد:

1. **README مربوطه را به‌روز کنید.**
2. **اگر قابلیت جدید است، به Features اضافه کنید.**
3. **اگر پیش‌نیاز جدیدی اضافه شد، در Prerequisites ذکر کنید.**
4. **اگر خطای رایج جدیدی شناخته شد، به Troubleshooting اضافه کنید.**

---

### 🏆 تقدیر از مشارکت‌کنندگان

نام همه‌ی مشارکت‌کنندگان در بخش Acknowledgements (در صورت تمایل) و در تاریخچه‌ی Git ثبت می‌شود. مشارکت شما، پروژه را بهتر می‌کند و این ارزشمند است.

---

### 📞 راه‌های ارتباطی

- **Issues گیت‌هاب:** برای گزارش خطا و پیشنهاد قابلیت.
- **Discussions:** (در صورت فعال بودن) برای پرسش و بحث.
- **ایمیل:** (اختیاری — اگر می‌خواهید مستقیم پیام بدهید).

---

### 💡 نکات پایانی

- **صبر:** این پروژه توسط یک نفر نگهداری می‌شود و پاسخ‌ها ممکن است چند روز طول بکشد.
- **سؤال بپرسید:** اگر چیزی روشن نیست، بپرسید. سؤال خوب، نشانه‌ی مشارکت خوب است.
- **مشارکت‌های کوچک هم ارزشمندند:** یک typo در README، یک comment خوب، یک تست کوچک — همه ارزش دارند.

از اینکه به این پروژه کمک می‌کنید صمیمانه سپاسگزاریم! 🙏

---

## 🇬🇧 English Version

Thank you for considering contributing to **LocalBookTranslatorOllama**! This project is built with care to help researchers, translators, and Persian technical book enthusiasts. Every contribution — from bug reports to documentation improvements — is valuable.

### 📜 Code of Conduct

- Be respectful and patient with others.
- Avoid offensive language, discrimination, and harsh behavior.
- Expect delayed responses; this project is maintained on a volunteer basis.

### 🎯 How Can You Contribute?

| Type | How? |
|---|---|
| 🐛 **Bug Report** | Open a [new Issue](https://github.com/salehmohaghegh-glitch/LocalBookTranslatorOllama/issues/new) |
| 💡 **Feature Request** | Open an Issue labeled `enhancement` |
| 📖 **Documentation** | Edit `README_*.md` or `docs/` |
| 🌐 **Translation** | Add new language or improve existing READMEs |
| 🧑‍💻 **Code** | Pull Request to fix a bug or add a feature |
| 🧪 **Testing** | Run the project and report issues |
| ⭐ **Support** | Star the repo, share it, write a blog post |

### 🐛 Bug Reports

Before opening an Issue:

1. **Search first**: check [existing Issues](https://github.com/salehmohaghegh-glitch/LocalBookTranslatorOllama/issues).
2. **Check the latest version**: it may already be fixed.

Please include:

```markdown
### Description
A clear, concise description of what happened.

### Steps to Reproduce
1. Uploaded a PDF containing ...
2. Clicked "Start OCR"
3. After 10 minutes ...

### Expected Behavior
What did you expect to happen?

### Screenshot or Error Text
```
(paste the error message here)
```

### System Info
- **OS:** Windows 11 / Ubuntu 22.04 / macOS ...
- **Python version:** 3.10.11
- **App version:** 3.0
- **OCR model:** deepseek-ocr:3b / glm-ocr:latest
- **Translation model:** gemma4Translate:latest
- **VRAM:** NVIDIA RTX 4060 8GB
```

### 💡 Feature Requests

Before suggesting:

1. Search for existing discussions.
2. Ensure compatibility with the project's philosophy (offline, privacy-first).

### 🧑‍💻 Development Setup

```bash
# Fork and clone
git clone https://github.com/YOUR_USERNAME/LocalBookTranslatorOllama.git
cd LocalBookTranslatorOllama

# Add upstream
git remote add upstream https://github.com/salehmohaghegh-glitch/LocalBookTranslatorOllama.git

# Install dependencies
pip install -r requirements.txt

# Pull models
ollama pull deepseek-ocr:3b
ollama create gemma4Translate:latest -f ModelFileGemmaTranslatorMaker

# Run
python web/run.py
```

### 🎨 Coding Style

- **Python:** black + isort (recommended), type hints, docstrings, snake_case for functions/variables, PascalCase for classes.
- **JavaScript:** 2 or 4 spaces (consistently), camelCase for variables, kebab-case for CSS classes.
- **Jinja2:** consistent indentation, use `block`/`extends`, avoid duplication.

### 📝 Commit Convention

We follow [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <subject>

<body>


**Types:** `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `chore`.

### 🔀 Pull Request Process

1. Create a new branch from `main`:
   ```bash
   git checkout -b feat/your-feature
   ```
2. Write code, commit with clear messages.
3. Sync with upstream:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```
4. Push and open a Pull Request on GitHub.

### ✅ PR Checklist

- [ ] Code runs without errors.
- [ ] Existing tests (if any) pass.
- [ ] Code style is consistent with the project.
- [ ] Docstrings added for new functions.
- [ ] Documentation updated if needed.
- [ ] Commit messages follow Conventional Commits.
- [ ] Branch is up-to-date with `main`.

### 🌐 Documentation Contributions

To add a new language:

1. Copy `README.md` to `README_XX.md` (ISO language code).
2. Translate the content.
3. Update the Language Switcher at the top.
4. Add the new language link to all other READMEs.

**Current languages:**
- 🇬🇧 English (`README.md`)
- 🇮🇷 فارسی (`README_FA.md`)
- 🇨🇳 简体中文 (`README_ZH.md`)
- 🇸🇦 العربية (`README_AR.md`)
- 🇪🇸 Español (`README_ES.md`)

### 🏆 Recognition

All contributors are credited in the Acknowledgements section (if they wish) and in the Git history.

### 📞 Contact

- **GitHub Issues:** for bugs and feature requests.
- **Discussions:** (if enabled) for questions and general discussions.

### 💡 Final Notes

- **Be patient:** this project is maintained by one person; responses may take days.
- **Ask questions:** a good question is a sign of good contribution.
- **Small contributions matter:** a typo fix, a good comment, a small test — all valuable.

Thank you for supporting this project! 🙏


