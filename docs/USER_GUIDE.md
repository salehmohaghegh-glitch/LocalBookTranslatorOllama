
# 📖 User Guide / راهنمای کاربر / 用户指南

**زبان‌ها:** [فارسی](#-راهنمای-کاربر-به-فارسی) · [English](#-user-guide-english) · [简体中文](#-用户指南中文)

---

## 🇮🇷 راهنمای کاربر به فارسی

این سند، راهنمای کامل استفاده از رابط کاربری وب **LocalBookTranslatorOllama** است. اگر هنوز نصب را انجام نداده‌اید، ابتدا [`INSTALLATION.md`](./INSTALLATION.md) را ببینید.

### 🎯 گردش کار کلی (در یک نگاه)

```
۱. آپلود PDF یا تصاویر  →  ۲. شروع OCR  →  ۳. بازبینی OCR  →  ۴. ترجمه  →  ۵. ساخت خروجی
```

هر مرحله در صفحه‌ی خودش انجام می‌شود. اگر مشکلی پیش بیاید، **checkpoint** ذخیره شده و می‌توانید از همان‌جا ادامه دهید.

---

### 🗺️ آشنایی با منوی بالا

| منو | صفحه | کاربرد |
|---|---|---|
| 🏠 **داشبورد** | `/` | آپلود فایل، شروع OCR/ترجمه، دانلود خروجی‌ها |
| ✏️ **ویرایش OCR** | `/ocr-editor` | بازبینی متن استخراج‌شده در کنار تصویر اصلی |
| 📖 **مشاهده ترجمه** | `/translation-view` | مقایسه‌ی صفحه‌به‌صفحه‌ی متن اصلی و ترجمه |
| 📚 **ساخت کتاب** | `/book-builder` | خروجی گرفتن در فرمت PDF / DOCX / EPUB / LaTeX / HTML / ZIP |
| ⚙️ **تنظیمات** | `/config-editor` | ویرایش `config.py` از طریق رابط گرافیکی |

آیکون **Ollama** در بالای سمت راست، وضعیت مدل زبانی را نشان می‌دهد: 🟢 فعال / 🔴 خاموش.

---

### 🚀 گردش کار گام‌به‌گام

#### گام ۱ — آپلود کتاب

از **داشبورد**، یکی از دو مسیر را انتخاب کنید:

**الف) آپلود PDF:**

در بخش «📄 تبدیل PDF به تصویر»:
1. روی **«📂 انتخاب فایل PDF»** کلیک کنید.
2. فایل PDF را انتخاب کنید (حداکثر ۵۰۰ مگابایت).
3. روی **«▶️ شروع تبدیل»** کلیک کنید.
4. سیستم PDF را به تصاویر `input/page_001.png`, `page_002.png`, … تبدیل می‌کند و PDF را حذف می‌کند.

> 💡 اگر فایل PDF شما اسکن‌شده با DPI بالا است، تبدیل ممکن است چند دقیقه طول بکشد. نوار پیشرفت نشان داده می‌شود.

**ب) آپلود تصاویر آماده:**

در بخش «📤 آپلود تصاویر»:
1. تصاویر PNG/JPG/TIFF را با drag & drop یا کلیک روی کادر آپلود کنید.
2. فایل‌ها با همان نام در پوشه‌ی `input/` ذخیره می‌شوند.

> ⚠️ **نکته‌ی مرتب‌سازی:** سیستم تصاویر را بر اساس **آخرین عدد در نام فایل** مرتب می‌کند (مثلاً `page_001.png` → `page_002.png`). اگر نام‌ها عددی نباشند، ترتیب ممکن است به‌هم بخورد. پیشنهاد می‌شود نام‌گذاری عددی با صفر پیشوند باشد: `page_001`, `page_002`, …

#### گام ۲ — شروع OCR

در بخش «🚀 عملیات» داشبورد، روی **«▶️ شروع OCR»** کلیک کنید.

**آنچه اتفاق می‌افتد:**
- سیستم تصاویر را یکی‌یکی پردازش می‌کند.
- برای هر صفحه:
  - مدل `deepseek-ocr:3b` متن، فرمول‌ها و تصاویر را استخراج می‌کند.
  - تصاویر و جداول به `output/assets/` برش می‌خورند.
  - داده‌های ساختاریافته در `output/structured/page_XXX.json` ذخیره می‌شوند.
  - متن صفحه به `output/<BookTitle>.ocr.full.md` اضافه می‌شود.
- نوار پیشرفت در بالای صفحه نشان‌دهنده‌ی درصد پیشرفت است.
- **لاگ زنده** (کادر مشکی پایین صفحه) خروجی مدل را به‌صورت زنده نشان می‌دهد.

**قابلیت از سرگیری (Resume):**
- اگر OCR را متوقف کنید (با دکمه‌ی **⏹ توقف** یا بستن CMD) و دوباره شروع کنید، صفحاتی که از قبل انجام شده‌اند **رد می‌شوند** و کار از آخرین صفحه ادامه می‌یابد.
- در این حالت، در خروجی لاگ پیام `رد شدن از page_XXX.png (قبلاً انجام شده)` را می‌بینید.

**پاک کردن OCR و شروع مجدد:**
- اگر می‌خواهید از صفر شروع کنید، دکمه‌ی **«🗑 پاک کردن OCR و شروع مجدد»** را بزنید. این کار فایل `ocr.full.md`، پوشه‌ی `output/structured/` و `output/assets/` را پاک می‌کند.
- ⚠️ این کار **غیرقابل بازگشت** است.

#### گام ۳ — بازبینی و ویرایش OCR

این مرحله **مهم‌ترین عامل کیفیت ترجمه** است. پس از اتمام OCR، روی **«✏️ ویرایش فایل OCR»** کلیک کنید (یا از منوی بالا).

**رابط سه‌ستونی:**

| ستون | محتوا | کاربرد |
|---|---|---|
| **چپ** | متن خام Markdown | قابل ویرایش — اشتباهات OCR را اصلاح کنید |
| **وسط** | تصویر اصلی صفحه | ناوبری با منوی کشویی یا دکمه‌ی ◀ ▶ |
| **راست** | پیش‌نمایش زنده | با هر تایپ، Markdown و فرمول‌ها رندر می‌شوند |

**نکات کلیدی:**
- **ذخیره:** پس از ویرایش، روی **«💾 ذخیره»** کلیک کنید تا تغییرات در `ocr.full.md` نوشته شوند.
- **بازخوانی:** دکمه‌ی **«🔄 بازخوانی»** فایل را از دیسک دوباره می‌خواند.
- **اصلاح خودکار فرمول‌ها:** دکمه‌ی **«🔧 اصلاح خودکار فرمول‌ها»** الگوهای نادرست (مثل `$$  $$` خالی، `\[ \]`، `\( \)`) را استاندارد می‌کند. **پیشنهاد می‌شود این را در پایان ویرایش بزنید.**
- **هشدار صفحات خالی:** اگر صفحه‌ای خالی یا `EMPTY_PAGE` باشد، در بالای صفحه هشدار زرد نمایش داده می‌شود.

**راهنمای مقابله با فرمول‌های مشکل‌دار:**
- فرمول‌های درون‌خطی: `$a^2 + b^2 = c^2$` (یک دلار)
- فرمول‌های بلوکی: `$$\frac{P D^2}{F^2 \lambda^2}$$` (دو دلار، هر کدام در خط جدا)
- از `\[ \]` و `\( \)` استفاده **نکنید** — یا اگر هست، دکمه‌ی «اصلاح خودکار فرمول‌ها» را بزنید.
- اگر کلمه‌ی فارسی داخل فرمول است، آن را از فرمول خارج کنید (مثلاً به‌جای `$a + متن$` بنویسید `$a$` و متن را بیرون نگه دارید).

#### گام ۴ — ترجمه

به **داشبورد** برگردید.

1. در بخش «موتور ترجمه» یکی را انتخاب کنید:
   - 🟢 **Ollama (محلی):** آفلاین، رایگان، کندتر
   - 🔵 **DeepSeek API:** آنلاین، سریع‌تر (نیاز به کلید API در تنظیمات)
2. روی **«🌐 شروع ترجمه»** کلیک کنید.

**آنچه اتفاق می‌افتد:**
- سیستم هر صفحه را با مدل `gemma4Translate:latest` ترجمه می‌کند.
- متن هر صفحه به `output/<BookTitle>.translation.full.md` اضافه می‌شود.
- پاراگراف آخر صفحه‌ی قبلی به‌عنوان **context** به پرامپت اضافه می‌شود تا پیوستگی لحن حفظ شود.
- checkpoint در `output/checkpoint_translate.json` ذخیره می‌شود.

**قابلیت‌های مفید:**
- **توقف:** دکمه‌ی **⏹ توقف** در هر لحظه.
- **ادامه:** اگر ترجمه ناتمام بماند، در داشبورد پیام **«⚠️ ترجمه ناتمام — X از Y صفحه انجام شده»** ظاهر می‌شود. با کلیک روی «شروع ترجمه» از همان‌جا ادامه می‌دهد.
- **ریست:** دکمه‌ی **«🗑 ریست Checkpoint»** نقطه‌ی از سرگیری را پاک می‌کند (فقط در حالت DeepSeek API نمایش داده می‌شود).

**پیش‌نمایش سریع قبل از شروع:**
- **🧪 تست مدل:** یک جمله‌ی نمونه را ترجمه می‌کند و زمان پاسخ را نشان می‌دهد. قبل از شروع ترجمه‌ی طولانی، از صحت مدل مطمئن شوید.

#### گام ۵ — مشاهده و مقایسه‌ی ترجمه

از منوی بالا، **«📖 مشاهده ترجمه»** را باز کنید.

- **ستون چپ:** متن اصلی OCR
- **ستون راست:** ترجمه‌ی فارسی
- **منوی کشویی:** انتخاب شماره صفحه
- **رنگ وضعیت:**
  - ✅ سبز: ترجمه موفق
  - ⚠️ زرد: صفحه خالی
  - ❌ قرمز: `[TRANSLATION FAILED]`

**دکمه‌های موجود:**
- **«🔧 اصلاح فرمول‌ها»:** فرمول‌های ترجمه‌شده را استاندارد می‌کند
- **«📚 دانلود نسخه دوزبانه»:** فایل `bilingual.md` را می‌سازد (متن اصلی + ترجمه کنار هم)

#### گام ۶ — ساخت و دانلود خروجی

از منوی بالا، **«📚 ساخت کتاب»** را باز کنید.

شش کارت برای فرمت‌های مختلف می‌بینید:

| فرمت | توضیح | پیش‌نیاز |
|---|---|---|
| **📄 PDF** | آماده‌ی چاپ با فونت فارسی و معادلات | Chrome/Edge |
| **📝 Word (DOCX)** | قابل ویرایش در Word | Pandoc |
| **📱 EPUB** | مناسب کتاب‌خوان‌ها | — |
| **🎓 LaTeX** | برای Overleaf و مقالات علمی | Pandoc + XeLaTeX (اختیاری) |
| **🌐 HTML** | فایل مستقل، بدون نیاز به نصب | — |
| **📦 ZIP** | فایل خام Markdown + تصاویر | — |

**فرآیند:**
1. روی دکمه‌ی فرمت موردنظر کلیک کنید.
2. نوار پیشرفت نمایش داده می‌شود.
3. پس از اتمام، **دانلود به‌صورت خودکار آغاز می‌شود**.
4. فایل در پوشه‌ی `output/` هم ذخیره می‌شود (از داشبورد قابل دانلود مجدد است).

---

### 🖥️ راهنمای تفصیلی هر صفحه

#### 🏠 داشبورد

**بخش تنظیمات فعلی:** نمایش خوانا از `config.py` (نام مدل‌ها، زبان‌ها، عنوان کتاب).

**بخش آمار:**
- **تصویر ورودی:** تعداد تصاویر در `input/`
- **صفحه OCR شده:** تعداد `# Page N` در `ocr.full.md`
- **صفحه ترجمه شده:** تعداد `# Page N` در `translation.full.md`

**بخش دانلود خروجی‌ها:** لینک‌های سریع به فایل‌های اصلی.

#### ✏️ ویرایشگر OCR

**ساختار سه‌ستونی:**
- **ستون چپ (Textarea):** متن خام. می‌توانید از `Ctrl+F` برای جستجو استفاده کنید.
- **ستون وسط (تصویر):** تصویر اصلی صفحه + منوی کشویی انتخاب صفحه. با حرکت موس روی هر عنصر در ویرایشگر، کادر آن روی تصویر هایلایت می‌شود.
- **ستون راست (پیش‌نمایش):** Markdown و KaTeX رندر می‌شوند.

**سوالات متداول:**

❓ **چرا تصویر وسط نمایش داده نمی‌شود؟**
- ممکن است JSON صفحه ساخته نشده باشد. یک بار «شروع OCR» را در داشبورد بزنید.
- یا مرورگر تصویر قدیمی را کش کرده؛ با `Ctrl+F5` صفحه را رفرش کنید.

❓ **چطور بفهمم چند صفحه OCR شده؟**
- بالای صفحه، منوی کشویی همه‌ی صفحات موجود را نشان می‌دهد.

❓ **چطور یک صفحه‌ی خالی را اصلاح کنم؟**
- در ستون چپ به `# Page X` بروید، محتوای صفحه را با متن صحیح جایگزین کنید، ذخیره کنید.

#### 📖 مشاهده ترجمه

- در صورت زیاد بودن صفحات، از منوی کشویی استفاده کنید.
- برای دیدن وضعیت کلی، نوار پایین صفحه نشان‌دهنده‌ی وضعیت هر صفحه است.

#### ⚙️ تنظیمات (Config Editor)

این صفحه دو بخش دارد:

**۱. فرم گرافیکی:** فیلدها برای ویرایش:
- عنوان کتاب (`BOOK_TITLE`)
- موضوع کتاب (`BOOK_TOPIC`)
- زبان مبدأ و مقصد
- مدل OCR، مدل ترجمه، مدل پشتیبان
- کلید DeepSeek API (اختیاری)

**۲. ویرایشگر خام:** فایل `config.py` را به‌صورت متن کامل نشان می‌دهد. برای تغییرات پیشرفته (مثلاً تنظیم `TEMPERATURE`, `TOP_P`, `NUM_PREDICT`).

> ⚠️ **نکته‌ی مهم:** پس از هر تغییر در تنظیمات، **سرور به‌طور خودکار ری‌استارت می‌شود** (به لطف `reload=True` در `run.py`). این کار ممکن است یک ثانیه طول بکشد.

> ⚠️ **هنگام اجرای OCR یا ترجمه:** نمی‌توانید تنظیمات را ذخیره کنید (خطای ۴۰۹). ابتدا عملیات را متوقف کنید.

---

### 💡 نکات و بهترین شیوه‌ها

#### درباره‌ی کتاب‌های تخصصی
- **قبل از شروع، عنوان کتاب و موضوع را در تنظیمات دقیق وارد کنید.** مدل ترجمه از این اطلاعات برای انتخاب اصطلاحات تخصصی استفاده می‌کند.
- **در بازبینی OCR، دقت ویژه به فرمول‌ها داشته باشید.** یک `\` اشتباه می‌تواند کل فرمول را خراب کند.

#### درباره‌ی ترجمه
- **پاراگراف‌های کوتاه بهتر ترجمه می‌شوند.** اگر صفحه‌ای خیلی طولانی است، آن را به چند پاراگراف با خط خالی تقسیم کنید.
- **اگر ترجمه‌ی یک صفحه شکست خورد (`[TRANSLATION FAILED]`)**، در ویرایشگر OCR متن را ساده‌تر کنید یا صفحه را به چند بخش تقسیم کنید، سپس از همان‌جا ادامه دهید.
- **مدل پشتیبان (`BACKUP_MODEL`)** در صورت شکست مدل اصلی به‌طور خودکار فعال می‌شود.

#### درباره‌ی خروجی‌ها
- **PDF:** برای چاپ نهایی. از فونت Vazirmatn (جاسازی‌شده) استفاده می‌کند.
- **DOCX:** برای ویرایش در Word. فونت Vazirmatn **باید روی سیستم نصب باشد** تا به‌درستی نمایش داده شود.
- **EPUB:** برای کتاب‌خوان‌ها. فونت درون فایل جاسازی شده، اما بعضی کتاب‌خوان‌ها (مثل Kobo) به‌طور پیش‌فرض فونت ناشر را نادیده می‌گیرند؛ در تنظیمات آن‌ها گزینه‌ی «Publisher Font» را فعال کنید.
- **ZIP:** اگر می‌خواهید فایل خام را در Obsidian یا VS Code باز کنید، این گزینه بهترین است.

#### درباره‌ی کارایی
- **RAM:** برای هر صفحه‌ی A4 در حافظه، حداقل ۵۰ مگابایت نیاز است. برای کتاب ۵۰۰ صفحه‌ای، ۲۵ گیگابایت RAM در نظر بگیرید.
- **GPU:** مدل‌های `deepseek-ocr:3b` و `gemma4Translate:latest` به ترتیب حدود ۶.۵ و ۴ گیگابایت VRAM می‌خواهند.
- **دیسک:** هر صفحه‌ی اسکن‌شده با DPI 300 حدود ۵۰۰ کیلوبایت تا ۲ مگابایت فضای دیسک می‌گیرد.

---

### 🚑 عیب‌یابی سریع

| مشکل | راه‌حل سریع |
|---|---|
| صفحه‌ی OCR در «در حال بارگذاری...» گیر می‌کند | `Ctrl+F5` را بزنید تا کش پاک شود |
| پیش‌نمایش فرمول‌ها رندر نمی‌شوند | مطمئن شوید صفحه را رفرش کرده‌اید؛ KaTeX باید لود شود |
| بعد از ویرایش، تغییرات در پیش‌نمایش اعمال نمی‌شود | «💾 ذخیره» را بزنید و صفحه را رفرش کنید |
| «شروع ترجمه» خطای `Ollama is not accessible` می‌دهد | Ollama را از System Tray باز کنید |
| PDF تولید نمی‌شود | Chrome یا Edge نصب نیست |
| DOCX خطا می‌دهد | فایل DOCX در Word باز است — آن را ببندید |
| EPUB با مربع نمایش داده می‌شود | کتاب‌خوان شما فونت جاسازی‌شده را نمی‌خواند — در تنظیمات فعال کنید |
| ترجمه از اول شروع شد (به‌جای ادامه) | `checkpoint_translate.json` را چک کنید — ممکن است پاک شده باشد |

---

### 🎓 سناریوهای نمونه

#### سناریو ۱: ترجمه‌ی یک مقاله‌ی ۵ صفحه‌ای

```
1. آپلود PDF → شروع تبدیل (چند ثانیه)
2. شروع OCR (~۳-۵ دقیقه، بسته به GPU)
3. در ویرایشگر OCR: مرور سریع ۵ صفحه، اصلاح فرمول‌ها
4. ذخیره، سپس «اصلاح خودکار فرمول‌ها»
5. شروع ترجمه (~۵-۱۰ دقیقه)
6. در «ساخت کتاب»: دانلود PDF
```

#### سناریو ۲: کتاب ۳۰۰ صفحه‌ای فنی

```
1. آپلود PDF → شروع تبدیل (~۱۰ دقیقه، ۳۰۰ تصویر)
2. شروع OCR (~۴-۶ ساعت روی GPU، یا ۸-۱۲ ساعت روی CPU)
   - هر چند ساعت یک‌بار «توقف»، سپس ادامه
3. بازبینی بخش‌به‌بخش (مثلاً ۵۰ صفحه اول را مرور و ذخیره کنید)
   - هر بخش را با دقت ویرایش کنید — این مرحله زمان‌بر اما حیاتی است
4. شروع ترجمه (~۶-۱۰ ساعت)
   - هر چند ساعت یک‌بار «توقف» و بعد ادامه
5. در «ساخت کتاب»: EPUB (برای مطالعه) + PDF (برای چاپ) + ZIP (بکاپ)
```

#### سناریو ۳: تصحیح یک ترجمه‌ی ناقص

```
1. داشبورد: «⚠️ ترجمه ناتمام — ۸۰ از ۳۰۰ صفحه» را ببینید
2. روی «شروع ترجمه» کلیک کنید → خودکار از صفحه‌ی ۸۱ ادامه می‌دهد
   (اگر لازم است checkpoint را ریست نکنید)
```

---

## 🇬🇧 User Guide (English)

This document is a complete walkthrough of the **LocalBookTranslatorOllama** Web UI. If you haven't installed it yet, see [`INSTALLATION.md`](./INSTALLATION.md) first.

### 🎯 Overall Workflow (at a glance)

```
1. Upload PDF / images  →  2. Start OCR  →  3. Review OCR  →  4. Translate  →  5. Export
```

Each stage lives on its own page. If anything fails, a **checkpoint** is saved so you can resume from the same spot.

---

### 🗺️ Top Navigation Bar

| Menu | Page | Purpose |
|---|---|---|
| 🏠 **Dashboard** | `/` | Upload files, start OCR/translation, download outputs |
| ✏️ **Edit OCR** | `/ocr-editor` | Review extracted text alongside the original page image |
| 📖 **View Translation** | `/translation-view` | Page-by-page comparison of original vs. translated text |
| 📚 **Build Book** | `/book-builder` | Export as PDF / DOCX / EPUB / LaTeX / HTML / ZIP |
| ⚙️ **Settings** | `/config-editor` | Edit `config.py` via the GUI |

The **Ollama** icon at the top-right shows the model status: 🟢 green / 🔴 red.

---

### 🚀 Step-by-Step Workflow

#### Step 1 — Upload the Book

From the **Dashboard**, pick one of two paths:

**a) Upload a PDF:**

In the "PDF → Image" section:
1. Click **"📂 انتخاب فایل PDF"** (Select PDF).
2. Choose the PDF (max 500 MB).
3. Click **"▶️ شروع تبدیل"** (Start conversion).
4. The system converts the PDF into `input/page_001.png`, `page_002.png`, … and deletes the PDF.

> 💡 High-DPI scanned PDFs may take a few minutes. A progress bar is shown.

**b) Upload pre-scanned images:**

In the "Upload images" section:
1. Drag & drop (or click) PNG/JPG/TIFF files.
2. Files are saved to `input/` under their original names.

> ⚠️ **Sorting note:** Images are sorted by the **last number** in their filename (e.g. `page_001.png`, `page_002.png`). If your filenames don't end in numbers, the order may be wrong. Prefix with zero-padded numbers: `page_001`, `page_002`, …

#### Step 2 — Start OCR

In the Dashboard's "Operations" section, click **"▶️ شروع OCR"** (Start OCR).

**What happens:**
- Each image is processed sequentially.
- For each page:
  - `deepseek-ocr:3b` extracts text, formulas, and images.
  - Images and tables are cropped to `output/assets/`.
  - Structured data is saved to `output/structured/page_XXX.json`.
  - Text is appended to `output/<BookTitle>.ocr.full.md`.
- A progress bar shows the current percentage.
- The **Live Log** box (bottom) shows the model's raw output in real time.

**Resume:**
- If you stop OCR (via **⏹ توقف** or by closing CMD) and restart, pages already processed are **skipped**. Work resumes from the last page.
- You'll see `رد شدن از page_XXX.png (قبلاً انجام شده)` in the log.

**Reset OCR:**
- To start over, click **"🗑 پاک کردن OCR و شروع مجدد"** (Clear OCR and restart).
- ⚠️ This deletes `ocr.full.md`, `output/structured/`, and `output/assets/` — **irreversible**.

#### Step 3 — Review & Edit OCR

This is the **single biggest driver of translation quality**. After OCR, click **"✏️ ویرایش فایل OCR"** (Edit OCR File).

**Three-column layout:**

| Column | Content | Use |
|---|---|---|
| **Left** | Raw Markdown | Editable — fix OCR errors |
| **Middle** | Original page image | Navigate with the dropdown or ◀ ▶ |
| **Right** | Live preview | Markdown and formulas render on each keystroke |

**Key notes:**
- **Save:** After edits, click **"💾 ذخیره"** (Save) to write back to `ocr.full.md`.
- **Reload:** **"🔄 بازخوانی"** (Reload) re-reads the file from disk.
- **Auto-fix formulas:** **"🔧 اصلاح خودکار فرمول‌ها"** standardizes patterns like empty `$$ $$`, `\[ \]`, and `\( \)`. **Recommended at the end of editing.**
- **Empty-page warning:** Yellow banner at the top if any page is empty or `EMPTY_PAGE`.

**Handling formulas:**
- Inline math: `$a^2 + b^2 = c^2$` (single dollar)
- Block math: `$$\frac{P D^2}{F^2 \lambda^2}$$` (double dollar, on its own line)
- Do **not** use `\[ \]` or `\( \)` — or use the Auto-fix button.
- If Persian text appears *inside* a formula, move it out (e.g. instead of `$a + متن$`, write `$a$` and put the text outside).

#### Step 4 — Translate

Return to the **Dashboard**.

1. Under "Translation engine" pick one:
   - 🟢 **Ollama (local):** offline, free, slower
   - 🔵 **DeepSeek API:** online, faster (requires API key in Settings)
2. Click **"🌐 شروع ترجمه"** (Start translation).

**What happens:**
- Each page is translated by `gemma4Translate:latest`.
- Output is appended to `output/<BookTitle>.translation.full.md`.
- The last paragraph of the previous page is injected as **context** so tone stays consistent.
- A checkpoint is saved in `output/checkpoint_translate.json`.

**Useful controls:**
- **Stop:** **⏹ توقف** at any time.
- **Resume:** If a translation is incomplete, the Dashboard shows **"⚠️ ترجمه ناتمام — X of Y pages done"**. Clicking "Start translation" resumes from there.
- **Reset:** **"🗑 ریست Checkpoint"** clears the resume point (only shown in DeepSeek API mode).

**Quick pre-flight test:**
- **🧪 تست مدل (Test model):** translates a sample sentence and shows response time. Use it before committing to a long translation.

#### Step 5 — View & Compare Translation

From the top menu, open **"📖 مشاهده ترجمه"** (View Translation).

- **Left column:** OCR original
- **Right column:** Persian translation
- **Page dropdown:** pick any page number
- **Status colours:**
  - ✅ Green: translated successfully
  - ⚠️ Yellow: empty page
  - ❌ Red: `[TRANSLATION FAILED]`

**Buttons:**
- **"🔧 اصلاح فرمول‌ها"** (Fix formulas): standardize translated formulas
- **"📚 دانلود نسخه دوزبانه"** (Download bilingual): generates `bilingual.md` (original + translation side by side)

#### Step 6 — Build & Download the Final Book

From the top menu, open **"📚 ساخت کتاب"** (Build Book).

Six format cards:

| Format | Description | Requirement |
|---|---|---|
| **📄 PDF** | Print-ready with Persian font and math | Chrome / Edge |
| **📝 Word (DOCX)** | Editable in Microsoft Word | Pandoc |
| **📱 EPUB** | For e-readers | — |
| **🎓 LaTeX** | For Overleaf and scientific papers | Pandoc + XeLaTeX (optional) |
| **🌐 HTML** | Single self-contained file | — |
| **📦 ZIP** | Raw Markdown + assets | — |

**Process:**
1. Click the desired format button.
2. A progress bar appears.
3. On completion, **download starts automatically**.
4. The file is also saved in `output/` (downloadable again from the Dashboard).

---

### 🖥️ Detailed Page Reference

#### 🏠 Dashboard

**Current Settings:** read-only view of `config.py` (model names, languages, book title).

**Statistics:**
- **Input images:** count of files in `input/`
- **OCR pages:** count of `# Page N` in `ocr.full.md`
- **Translated pages:** count of `# Page N` in `translation.full.md`

**Downloads:** quick links to the main output files.

#### ✏️ OCR Editor

**Three-column layout:**
- **Left (Textarea):** raw text. `Ctrl+F` works for search.
- **Middle (Image):** original scan + page dropdown. Hovering over a paragraph highlights its bbox on the image.
- **Right (Preview):** Markdown + KaTeX rendered live.

**FAQ:**

❓ **Why doesn't the middle image appear?**
- The page JSON may not exist. Run "Start OCR" first.
- Or the browser cached an old image — refresh with `Ctrl+F5`.

❓ **How do I know how many pages were processed?**
- The dropdown at the top of the middle column lists all available pages.

❓ **How do I fix an empty page?**
- In the left column, navigate to `# Page X`, replace the content with the correct text, save.

#### 📖 View Translation

- Use the page dropdown to navigate large books.
- The status strip at the bottom reflects each page's status.

#### ⚙️ Settings (Config Editor)

**Two sections:**

**1. Graphical form:** editable fields for:
- Book title (`BOOK_TITLE`)
- Book topic (`BOOK_TOPIC`)
- Source and target languages
- OCR model, translation model, backup model
- DeepSeek API key (optional)

**2. Raw editor:** full `config.py` as plain text. For advanced tweaks (`TEMPERATURE`, `TOP_P`, `NUM_PREDICT`).

> ⚠️ **Important:** After saving, the **server restarts automatically** (thanks to `reload=True` in `run.py`). This may take a second.

> ⚠️ **During OCR/translation:** you cannot save settings (HTTP 409). Stop the running task first.

---

### 💡 Tips & Best Practices

#### Technical books
- **Fill in the book title and topic accurately in Settings before starting.** The translation model uses this to pick specialist terminology.
- **Pay special attention to formulas during OCR review.** One wrong `\` can break a whole equation.

#### About translation
- **Short paragraphs translate better.** If a page has one giant paragraph, split it with a blank line.
- **If a page fails (`[TRANSLATION FAILED]`)**, simplify the text in the OCR editor or split the page into sections, then resume.
- **Backup model (`BACKUP_MODEL`)** is invoked automatically if the primary model fails.

#### About exports
- **PDF:** for print. Uses the embedded Vazirmatn font.
- **DOCX:** for editing in Word. The Vazirmatn font **must be installed on Windows** to render correctly.
- **EPUB:** for e-readers. The font is embedded, but some readers (like Kobo) ignore publisher fonts by default — enable "Publisher Font" in the reader settings.
- **ZIP:** best if you want the raw Markdown in Obsidian or VS Code.

#### Performance
- **RAM:** each A4 page in memory needs ≥50 MB. A 500-page book needs ≥25 GB RAM.
- **GPU:** `deepseek-ocr:3b` and `gemma4Translate:latest` need ~6.5 GB and ~4 GB of VRAM respectively.
- **Disk:** each DPI-300 page scan uses 500 KB – 2 MB.

---

### 🚑 Quick Troubleshooting

| Issue | Quick fix |
|---|---|
| OCR editor stuck on "Loading..." | `Ctrl+F5` to bypass cache |
| Formulas don't render in preview | Refresh the page — KaTeX must load |
| Edits don't appear in preview | Click "Save", then refresh |
| "Start translation" says "Ollama is not accessible" | Open Ollama from the system tray |
| PDF export fails | Chrome or Edge is not installed |
| DOCX fails | The DOCX file is open in Word — close it |
| EPUB shows tofu (□□) | Your e-reader ignores embedded fonts — enable Publisher Font |
| Translation restarted from scratch | `checkpoint_translate.json` was likely deleted |

---

### 🎓 Sample Scenarios

#### Scenario 1: Translate a 5-page paper

```
1. Upload PDF → start conversion (seconds)
2. Start OCR (~3–5 min on GPU)
3. In OCR editor: quick review of 5 pages, fix formulas
4. Save, then "Auto-fix formulas"
5. Start translation (~5–10 min)
6. In "Build Book": download PDF
```

#### Scenario 2: 300-page technical book

```
1. Upload PDF → start conversion (~10 min, 300 images)
2. Start OCR (~4–6 h on GPU, or 8–12 h on CPU)
   - Pause and resume every few hours
3. Review section-by-section (e.g. first 50 pages)
   - Edit carefully — this stage is slow but critical
4. Start translation (~6–10 h)
   - Pause and resume every few hours
5. In "Build Book": EPUB (for reading) + PDF (for print) + ZIP (backup)
```

#### Scenario 3: Fixing an interrupted translation

```
1. Dashboard: see "⚠️ ترجمه ناتمام — 80 of 300 pages"
2. Click "Start translation" → resumes from page 81 automatically
   (do not reset the checkpoint)
```

---

## 🇨🇳 用户指南（中文）

本文档为 **LocalBookTranslatorOllama** Web UI 的完整操作指南。如果您尚未安装，请先阅读 [`INSTALLATION.md`](./INSTALLATION.md)。

### 🎯 整体流程（一览）

```
1. 上传 PDF / 图片  →  2. 开始 OCR  →  3. 校对 OCR  →  4. 翻译  →  5. 导出
```

每个阶段都在单独的页面上完成。如果出现问题，**检查点**会自动保存，您可以从上次中断处继续。

---

### 🗺️ 顶部导航栏

| 菜单 | 页面 | 用途 |
|---|---|---|
| 🏠 **仪表盘** | `/` | 上传文件、启动 OCR/翻译、下载输出 |
| ✏️ **编辑 OCR** | `/ocr-editor` | 对照原图校对提取的文本 |
| 📖 **查看翻译** | `/translation-view` | 逐页对比原文与译文 |
| 📚 **构建书籍** | `/book-builder` | 导出为 PDF / DOCX / EPUB / LaTeX / HTML / ZIP |
| ⚙️ **设置** | `/config-editor` | 通过图形界面编辑 `config.py` |

右上角的 **Ollama** 图标显示模型状态：🟢 绿色（活跃）/ 🔴 红色（离线）。

---

### 🚀 分步工作流程

#### 步骤 1 — 上传书籍

从**仪表盘**选择以下两种方式之一：

**a) 上传 PDF：**

在"PDF → 图片"区域：
1. 点击 **"📂 انتخاب فایل PDF"**（选择 PDF）。
2. 选择 PDF（最大 500 MB）。
3. 点击 **"▶️ شروع تبدیل"**（开始转换）。
4. 系统将 PDF 转换为 `input/page_001.png`、`page_002.png`、……，并删除 PDF。

> 💡 高 DPI 扫描 PDF 可能需要几分钟。会显示进度条。

**b) 上传预扫描图片：**

在"上传图片"区域：
1. 拖放（或点击）PNG/JPG/TIFF 文件。
2. 文件按原始名称保存到 `input/`。

> ⚠️ **排序提示：** 系统按文件名中的**最后一个数字**排序（如 `page_001.png`、`page_002.png`）。如果文件名不以数字结尾，顺序可能混乱。建议用零填充数字命名：`page_001`、`page_002`、……

#### 步骤 2 — 开始 OCR

在仪表盘的"操作"部分，点击 **"▶️ شروع OCR"**（开始 OCR）。

**将发生什么：**
- 每张图像按顺序处理。
- 对每一页：
  - `deepseek-ocr:3b` 提取文本、公式和图像。
  - 图像和表格裁剪到 `output/assets/`。
  - 结构化数据保存到 `output/structured/page_XXX.json`。
  - 文本追加到 `output/<BookTitle>.ocr.full.md`。
- 进度条显示当前百分比。
- **实时日志**（底部黑色框）显示模型的原始输出。

**断点续传：**
- 如果中途停止 OCR（通过 **⏹ توقف** 或关闭 CMD）然后重启，已处理的页面会**被跳过**。从最后一页继续。
- 日志中会看到 `رد شدن از page_XXX.png (قبلاً انجام شده)`。

**清除 OCR：**
- 要重新开始，点击 **"🗑 پاک کردن OCR و شروع مجدد"**（清除 OCR 并重新开始）。
- ⚠️ 这会删除 `ocr.full.md`、`output/structured/` 和 `output/assets/` —— **不可恢复**。

#### 步骤 3 — 校对与编辑 OCR

这是**翻译质量的最大决定因素**。OCR 完成后，点击 **"✏️ ویرایش فایل OCR"**（编辑 OCR 文件）。

**三栏布局：**

| 栏 | 内容 | 用途 |
|---|---|---|
| **左** | 原始 Markdown | 可编辑 —— 修正 OCR 错误 |
| **中** | 原始页面图像 | 用下拉菜单或 ◀ ▶ 导航 |
| **右** | 实时预览 | 每次按键都会重新渲染 Markdown 和公式 |

**要点：**
- **保存：** 编辑后点击 **"💾 ذخیره"**（保存）写回 `ocr.full.md`。
- **重新加载：** **"🔄 بازخوانی"**（重新加载）从磁盘重新读取文件。
- **自动修正公式：** **"🔧 اصلاح خودکار فرمول‌ها"** 标准化空 `$$ $$`、`\[ \]`、`\( \)` 等模式。**建议在编辑结束时使用。**
- **空页警告：** 若某页为空或 `EMPTY_PAGE`，顶部会显示黄色横幅。

**处理公式：**
- 行内公式：`$a^2 + b^2 = c^2$`（单美元符号）
- 块级公式：`$$\frac{P D^2}{F^2 \lambda^2}$$`（双美元符号，独占一行）
- **不要**使用 `\[ \]` 或 `\( \)` —— 或使用自动修正按钮。
- 如果公式**内部**出现波斯语文本，请将其移出（例如，不要写 `$a + متن$`，而是写 `$a$` 并把文本放在外面）。

#### 步骤 4 — 翻译

返回**仪表盘**。

1. 在"翻译引擎"下选择其一：
   - 🟢 **Ollama（本地）：** 离线、免费、较慢
   - 🔵 **DeepSeek API：** 在线、更快（需在设置中配置 API 密钥）
2. 点击 **"🌐 شروع ترجمه"**（开始翻译）。

**将发生什么：**
- 每页由 `gemma4Translate:latest` 翻译。
- 输出追加到 `output/<BookTitle>.translation.full.md`。
- 上一页的最后一段作为 **context** 注入，以保持语气一致。
- 检查点保存到 `output/checkpoint_translate.json`。

**实用控制：**
- **停止：** 随时可按 **⏹ توقف**。
- **继续：** 若翻译未完成，仪表盘显示 **"⚠️ ترجمه ناتمام — 已完成 X / Y 页"**。点击"开始翻译"会从该处继续。
- **重置：** **"🗑 ریست Checkpoint"** 清除续传点（仅在 DeepSeek API 模式下显示）。

**快速预检：**
- **🧪 تست مدل（测试模型）：** 翻译一个示例句子并显示响应时间。在开始长时间翻译前，用它确认模型可用。

#### 步骤 5 — 查看与对比翻译

从顶部菜单打开 **"📖 مشاهده ترجمه"**（查看翻译）。

- **左栏：** OCR 原文
- **右栏：** 波斯语译文
- **页面下拉菜单：** 选择任意页码
- **状态颜色：**
  - ✅ 绿色：翻译成功
  - ⚠️ 黄色：空页
  - ❌ 红色：`[TRANSLATION FAILED]`

**按钮：**
- **"🔧 اصلاح فرمول‌ها"**（修正公式）：标准化译文中的公式
- **"📚 دانلود نسخه دوزبانه"**（下载双语版）：生成 `bilingual.md`（原文 + 译文并排）

#### 步骤 6 — 构建并下载最终书籍

从顶部菜单打开 **"📚 ساخت کتاب"**（构建书籍）。

六张格式卡片：

| 格式 | 说明 | 依赖 |
|---|---|---|
| **📄 PDF** | 可直接打印，含波斯字体和数学公式 | Chrome / Edge |
| **📝 Word (DOCX)** | 可在 Microsoft Word 中编辑 | Pandoc |
| **📱 EPUB** | 适用于电子书阅读器 | — |
| **🎓 LaTeX** | 适用于 Overleaf 和学术论文 | Pandoc + XeLaTeX（可选） |
| **🌐 HTML** | 单个自包含文件 | — |
| **📦 ZIP** | 原始 Markdown + 资源 | — |

**流程：**
1. 点击所需格式的按钮。
2. 出现进度条。
3. 完成后，**自动开始下载**。
4. 文件也保存在 `output/`（可从仪表盘再次下载）。

---

### 🖥️ 各页面详细说明

#### 🏠 仪表盘

**当前设置：** `config.py` 的只读视图（模型名、语言、书名）。

**统计：**
- **输入图像：** `input/` 中的文件数
- **OCR 页数：** `ocr.full.md` 中 `# Page N` 的数量
- **已翻译页数：** `translation.full.md` 中 `# Page N` 的数量

**下载：** 主要输出文件的快捷链接。

#### ✏️ OCR 编辑器

**三栏布局：**
- **左（文本域）：** 原始文本。可用 `Ctrl+F` 搜索。
- **中（图像）：** 原始扫描图 + 页面下拉菜单。鼠标悬停在段落上会在图像上高亮其 bbox。
- **右（预览）：** 实时渲染 Markdown 和 KaTeX。

**常见问题：**

❓ **中间图像为什么不显示？**
- 页面 JSON 可能不存在。先运行"开始 OCR"。
- 或浏览器缓存了旧图像 —— 用 `Ctrl+F5` 刷新。

❓ **怎么知道处理了多少页？**
- 中间栏顶部的下拉菜单列出所有可用页面。

❓ **如何修复空页？**
- 在左栏导航到 `# Page X`，用正确的文本替换内容，保存。

#### 📖 查看翻译

- 用页面下拉菜单导航大书。
- 底部状态条反映每页的状态。

#### ⚙️ 设置（Config Editor）

**两个部分：**

**1. 图形表单：** 可编辑字段：
- 书名（`BOOK_TITLE`）
- 书籍主题（`BOOK_TOPIC`）
- 源语言和目标语言
- OCR 模型、翻译模型、备用模型
- DeepSeek API 密钥（可选）

**2. 原始编辑器：** 完整 `config.py` 纯文本。用于高级调整（`TEMPERATURE`、`TOP_P`、`NUM_PREDICT`）。

> ⚠️ **重要：** 保存后，**服务器会自动重启**（得益于 `run.py` 中的 `reload=True`）。可能需要一秒钟。

> ⚠️ **OCR/翻译进行中：** 无法保存设置（HTTP 409）。请先停止正在运行的任务。

---

### 💡 提示与最佳实践

#### 技术类书籍
- **开始前准确填写书名和主题。** 翻译模型用它来选择专业术语。
- **OCR 校对时特别注意公式。** 一个错误的 `\` 就能毁掉整个方程。

#### 关于翻译
- **短段落翻译效果更好。** 若某页只有一个巨型段落，用空行拆开。
- **若某页失败（`[TRANSLATION FAILED]`）**，在 OCR 编辑器中简化文本，或将页面分节，然后续译。
- **备用模型（`BACKUP_MODEL`）** 在主模型失败时会自动启用。

#### 关于导出
- **PDF：** 用于打印。使用内嵌的 Vazirmatn 字体。
- **DOCX：** 用于在 Word 中编辑。**Windows 上必须安装 Vazirmatn 字体** 才能正确显示。
- **EPUB：** 用于电子书阅读器。字体已内嵌，但某些阅读器（如 Kobo）默认忽略发布者字体 —— 请在阅读器设置中启用"Publisher Font"。
- **ZIP：** 若想在 Obsidian 或 VS Code 中打开原始 Markdown，这是最佳选择。

#### 性能
- **RAM：** 每页 A4 在内存中至少需要 50 MB。500 页的书至少需要 25 GB RAM。
- **GPU：** `deepseek-ocr:3b` 和 `gemma4Translate:latest` 分别需要约 6.5 GB 和 4 GB VRAM。
- **磁盘：** 每页 DPI-300 扫描图占用 500 KB – 2 MB。

---

### 🚑 快速故障排除

| 问题 | 快速修复 |
|---|---|
| OCR 编辑器卡在"加载中..." | `Ctrl+F5` 清除缓存 |
| 预览中公式不渲染 | 刷新页面 —— KaTeX 需要加载 |
| 编辑后预览无变化 | 点击"保存"，然后刷新 |
| "开始翻译"提示"Ollama is not accessible" | 从系统托盘打开 Ollama |
| PDF 导出失败 | 未安装 Chrome 或 Edge |
| DOCX 失败 | DOCX 文件在 Word 中打开 —— 关闭它 |
| EPUB 显示方块（□□） | 阅读器忽略内嵌字体 —— 启用 Publisher Font |
| 翻译从头开始 | `checkpoint_translate.json` 可能已被删除 |

---

### 🎓 示例场景

#### 场景 1：翻译 5 页论文

```
1. 上传 PDF → 开始转换（几秒）
2. 开始 OCR（GPU 约 3–5 分钟）
3. 在 OCR 编辑器中：快速校对 5 页，修正公式
4. 保存，然后点击"自动修正公式"
5. 开始翻译（约 5–10 分钟）
6. 在"构建书籍"中：下载 PDF
```

#### 场景 2：300 页技术书籍

```
1. 上传 PDF → 开始转换（约 10 分钟，300 张图）
2. 开始 OCR（GPU 约 4–6 小时，或 CPU 约 8–12 小时）
   - 每隔几小时暂停再继续
3. 分节校对（例如前 50 页）
   - 仔细编辑 —— 此阶段缓慢但关键
4. 开始翻译（约 6–10 小时）
   - 每隔几小时暂停再继续
5. 在"构建书籍"中：EPUB（阅读）+ PDF（打印）+ ZIP（备份）
```

#### 场景 3：修复中断的翻译

```
1. 仪表盘：看到"⚠️ ترجمه ناتمام — 300 页中完成 80 页"
2. 点击"开始翻译" → 自动从第 81 页续传
   （不要重置检查点）
```

---

## 🔗 Related Documents / مستندات مرتبط / 相关文档

- [`ARCHITECTURE.md`](./ARCHITECTURE.md) — System architecture / معماری سیستم / 系统架构
- [`INSTALLATION.md`](./INSTALLATION.md) — Setup & offline install / نصب و راه‌اندازی / 安装与离线部署
- [`KNOWN_LIMITATIONS.md`](./KNOWN_LIMITATIONS.md) — Known issues & workarounds / محدودیت‌ها / 已知限制
- [`../README.md`](../README.md) — Project overview (multilingual) / مرور کلی / 项目概览
````
