# 📄 نسخه‌ی کامل و به‌روز `docs/ARCHITECTURE.md`

فایل `docs/ARCHITECTURE.md` را باز کنید و **کل محتوا** را با متن زیر جایگزین کنید:

```markdown
# 🏗️ Architecture Reference

This document describes the internal architecture of **LocalBookTranslatorOllama**, including module responsibilities, data flow, and the key design decisions behind the pipeline.

> **Note:** This document reflects the current state of the code (after removing WeasyPrint/GTK3 and unifying `requirements.txt`). Last updated: v3.0.

---

## 📊 High-Level Pipeline

```text
┌──────────────────┐
│  PDF / Images    │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐     ┌────────────────────┐
│ pdf_converter.py │ ──► │ input/*.png        │
└──────────────────┘     └────────┬───────────┘
                                  │
                                  ▼
                        ┌──────────────────────┐
                        │ grounding/           │
                        │  • extractor.py      │
                        │  • image_cropper.py  │
                        │  • structured_store  │
                        │  • schema.py         │
                        └──────────┬───────────┘
                                   │
                        ┌──────────┴──────────┐
                        │                     │
                        ▼                     ▼
             output/structured/*.json   output/assets/*.png
                        │
                        ▼
             ┌──────────────────────┐
             │ Web UI: OCR Editor   │  ← human review
             └──────────┬───────────┘
                        │
                        ▼
             ┌──────────────────────┐
             │ book_agent/          │
             │  • agent.py          │
             │  • translator.py     │
             │  • composer.py       │
             └──────────┬───────────┘
                        │
                        ▼
             output/*.translation.full.md
                        │
                        ▼
             ┌──────────────────────┐
             │ exporters/           │
             │  • PDF (Chromium)    │
             │  • DOCX (Pandoc)     │
             │  • EPUB (EbookLib)   │
             │  • LaTeX (XePersian) │
             │  • HTML / ZIP        │
             └──────────────────────┘
```

---

## 📁 Module Overview

### Core (root)

| File | Responsibility |
|---|---|
| `main.py` | CLI entry point + **shared helpers** imported by the web app (`call_ollama`, `translate_page`, `load_translate_checkpoint`, etc.). It is NOT modified by the web layer. |
| `config.py` | Central configuration: paths, model names, language, thresholds. |
| `prompts.py` | LLM prompts for OCR and translation. |
| `pdf_converter.py` | PDF → PNG conversion using **PyMuPDF** (`fitz`). Supports `overwrite=False` for resume. |

### `grounding/` — Structured Extraction

Responsible for turning a page image into a structured JSON document.

| File | Responsibility |
|---|---|
| `extractor.py` | Calls Ollama (`call_ollama` from `main.py`) with the grounding prompt. Parses tags (`title[[x1,y1,x2,y2]] text`) and normalizes coordinates. |
| `schema.py` | Pydantic models: `Element` and `Page`. `Element` carries type, order, content, bbox, asset_path, translated, status. |
| `image_cropper.py` | Uses **Pillow** to crop `image`, `table`, and `formula_block` elements by their bbox. Saves to `output/assets/page_XXX_type_NN.png`. |
| `structured_store.py` | Atomic JSON persistence: writes to `.tmp` then renames. Provides `save_page`, `load_page`, `list_pages`. |
| `prompts.py` | Grounding prompts (kept separate from `prompts.py` in root to avoid touching the core file). |

**Design note:** The extractor writes `image_width`/`image_height` into the JSON so the UI can scale bboxes without re-reading the image.

### `book_agent/` — Translation & Book Assembly

| File | Responsibility |
|---|---|
| `agent.py` | Orchestrator. Walks `pages_list`, translates elements (only text-like types), writes to `TRANSLATION_FULL_FILE` incrementally, and produces `final_book.md`. Supports checkpoint/resume via `checkpoint_agent.json`. |
| `translator.py` | Thin wrapper around `main.translate_page`. Skips non-text elements (formulas, images). Updates `context` only after a paragraph. |
| `composer.py` | Page → Markdown. Reads elements by `order`, applies rules (heading level, caption italic, formula `$$…$$`, image `![…](assets/…)`). |
| `exporters/` | See below. |

### `book_agent/exporters/` — Output Formats

| Exporter | Engine | Notes |
|---|---|---|
| `pdf_exporter.py` | **Headless Chrome / Edge** | Builds a standalone HTML (KaTeX JS embedded as base64), injects `<base href>`, calls `chrome --headless=new --print-to-pdf`. **No WeasyPrint/GTK3.** |
| `docx_exporter.py` | **Pandoc** + `python-docx` post-processing | Sanitizes broken LaTeX, absolutizes image paths, then sets Vazirmatn font + RTL (`w:bidi`, `w:rtl`, `w:bidiVisual`). |
| `epub_exporter.py` | **EbookLib** + optional `latex2mathml` | Embeds Vazirmatn TTF, applies RTL, splits content into ~10-page chapters, post-patches `nav.xhtml` to inject CSS. |
| `latex_exporter.py` | **pypandoc** + `XePersian` | Adds `\usepackage{xepersian}` preamble and compiles via XeLaTeX. |
| `html_exporter.py` | `utils.get_html_template(standalone=True)` | Single-file HTML with embedded font and KaTeX. |
| `zip_exporter.py` | `zipfile` | Bundles `*.translation.full.md` + `output/assets/`. |
| `utils.py` | **Shared HTML/CSS template** | Protects `$…$` from Markdown, embeds Vazirmatn + KaTeX as base64, includes strict `@media print` rules so Chromium doesn't shrink the page. |

### `web/` — FastAPI UI

| File | Responsibility |
|---|---|
| `app.py` | All FastAPI routes + `JobManager` (background task manager + SSE broadcaster). ~900 lines. |
| `run.py` | Uvicorn launcher (`reload=True` so editing `config.py` triggers a restart). |
| `templates/` | Jinja2 templates: `base.html`, `index.html`, `ocr_editor.html`, `translation_view.html`, `config_editor.html`, `book_builder.html`. |
| `static/` | CSS, JS, vendor assets (KaTeX, markdown-it, Vazirmatn). |

---

## 🔄 Data Flow (Step by Step)

### 1. PDF → Images
```
POST /api/upload-pdf
  → save file to input/<name>.pdf
GET  /api/convert-pdf/stream (SSE)
  → pdf_to_images() → input/page_001.png, page_002.png, …
  → PDF file is deleted after success
```

### 2. OCR (Structured Extraction)
```
GET /api/ocr/stream (SSE)
  → for each image:
      grounding.extractor.extract_page(image, store, idx, OCR_MODEL)
        → main.call_ollama() → raw model output
        → parse_grounding_output() → list[Element]
        → crop images → output/assets/
      compose_page_to_markdown(page)  ← for editor
      _fix_all_math(md)               ← $ normalization
      append "# Page N" to OCR_FULL_FILE
  → broadcast {progress, chunk, done} via SSE
```

**Resume logic:** Before starting, the OCR reads existing `# Page N` headers in `OCR_FULL_FILE` and skips those pages.

### 3. Human Review (OCR Editor)
```
GET  /api/ocr-file              → returns text + empty_pages
POST /api/ocr-file              → saves edits back to OCR_FULL_FILE
GET  /api/structured/pages      → list of page numbers
GET  /api/structured/page/{n}   → full Page JSON
GET  /api/structured/page/{n}/image → original scan
GET  /api/assets/{filename}     → cropped image
```

### 4. Translation
```
GET /api/translate/stream (SSE)
  → BookBuilderAgent.run()
      for each page (from last checkpoint):
          translate_page_elements(page, context)
            → main.translate_page() → Ollama or DeepSeek
          store.save_page(page)
          write "# Page N\n\n<md>" to TRANSLATION_FULL_FILE
          save_checkpoint
  → also produces final_book.md
```

### 5. Export
```
GET /api/export/stream?format=pdf|docx|epub|latex|html|zip
  → _bg_run_export(format)
      → pick exporter from book_agent/exporters/
      → write output/<BookTitle>.<ext>
  → broadcast {progress, done: {output: "/api/download/…"}}
```

---

## 🧵 Background Task Model (JobManager)

All long-running operations use the singleton `manager = JobManager()` defined in `web/app.py`. Its responsibilities:

1. **Prevent concurrent jobs** – `manager.is_running` acts as a lock.
2. **Broadcast progress** – `await manager.broadcast({...})` pushes events to all attached SSE queues.
3. **Buffer streams** – keeps only the last 50 chunks in `manager.history` so reconnecting clients get a small replay.
4. **Cancellation** – `manager.cancel_requested` is checked inside each loop.

**SSE consumer** (`_sse_generator`):
- Yields `manager.state` and `manager.history` on connect.
- Loops until `manager.is_running` is false.
- Sends `: keep-alive\n\n` every 2 s to avoid browser timeout.

**Why not `asyncio.Lock`?** Because the manager also tracks `task_type` ("ocr", "translate", "export", "pdf_convert") so the UI can re-attach to the correct stream after a page reload.

---

## 🔑 Key Design Decisions

| Decision | Rationale |
|---|---|
| **`main.py` is untouched by the web layer** | Allows the CLI to keep working independently; web imports it as a library (`import main as core`). |
| **`sys.path.insert(0, PROJECT_ROOT)` before any local imports in `web/app.py`** | Uvicorn spawns `app.py` from `web/`, so the parent directory isn't on `sys.path` by default. **This was a source of `ModuleNotFoundError` early on.** |
| **Atomic JSON writes** (`tmp` + `rename`) | Prevent corrupt page files if the process crashes mid-write. |
| **Checkpoint at element-level granularity** (not just page-level) | If a page partially failed, we resume from the last translated element. |
| **Math normalization before Markdown** | `markdown.Markdown` treats `_` and `*` inside `$…$` as emphasis. Protecting `$…$` first is essential. |
| **PDF via headless Chromium** | WeasyPrint does not execute JavaScript, so KaTeX formulas cannot render. Chromium is the same engine used by Obsidian, which the user validated. |
| **Embed Vazirmatn as base64** in HTML/EPUB | Guarantees the font is available offline and in e-readers that ignore system fonts. |
| **`<base href="file:///…/output/">`** in PDF HTML | Resolves relative `assets/…` image paths correctly. Pandoc's `--resource-path` cannot fix `<img src="assets/...">` inside HTML. |
| **Language Switcher in READMEs** | Simple Markdown links at the top (GitHub doesn't support tabs in Markdown). |
| **Portable Python (`python_portable/`)** | Zero install footprint on target machine; `install_offline.bat` installs packages via `--force-reinstall` so versions are always fresh. |

---

## 🔌 Dependencies (current)

The single source of truth is `requirements.txt` (no more `requirements-web.txt`):

| Group | Packages |
|---|---|
| **Web** | `fastapi`, `starlette`, `uvicorn[standard]`, `python-multipart`, `jinja2`, `aiofiles`, `requests` |
| **PDF / Image** | `PyMuPDF`, `Pillow` |
| **Exporters** | `EbookLib`, `latex2mathml`, `python-docx`, `pypandoc`, `markdown` |

**Removed packages:** `WeasyPrint`, `pydyf`, `markdown-katex` — these were deprecated after switching to Chromium/headless for PDF and plain Markdown + KaTeX JS for HTML.

**External binaries (not pip):**
- **Pandoc** (bundled in `requirements offline/pandoc/pandoc.exe`, copied to `bin/` by `install_offline.bat`).
- **Chrome or Edge** (system binary, required for PDF export).
- **Ollama** (for local models).

---

## ⚠️ Known Constraints

1. **PDF export requires Chrome or Edge** – no fallback. Users without either will get an error from `/api/export/stream?format=pdf`.
2. **Vazirmatn TTF must exist** for EPUB font embedding — if only `.woff2` exists, e-readers may fail to load it (TTF is preferred per EPUB3 spec).
3. **`latex2mathml` is optional** – if absent, the EPUB exporter falls back to plain text rendering of formulas.
4. **DeepSeek API is optional** – if `DEEPSEEK_API_KEY` is not set, the UI hides the DeepSeek option.
5. **Large PDFs (>500MB)** are rejected at upload to prevent RAM exhaustion. Configurable in `web/app.py::MAX_UPLOAD_BYTES` / `api_upload_pdf`.
6. **Some OCR output produces invalid LaTeX** (e.g. `\partialت`, `\intop`). The exporters sanitize these before Pandoc, but formulas in the source `.md` remain raw.

---

## 🧪 Test Hooks

While the project does not yet include an automated test suite, the following manual checks are recommended before release:

1. **Cold start** – delete `output/`, `python_portable/Lib/site-packages/*` and run `install_offline.bat` + `start.bat`.
2. **Small PDF (2-3 pages)** – full pipeline: PDF → OCR → edit → translate → export all formats.
3. **Formula page** – verify KaTeX renders correctly in the HTML preview and the exported PDF.
4. **Table page** – verify the cropped table image embeds in DOCX and EPUB.
5. **Resume** – kill the server mid-OCR and restart; ensure already-processed pages are skipped.
6. **Font** – verify Vazirmatn loads in the exported EPUB on a reader (Calibre/Thorium).
7. **Custom model** – ensure `gemma4Translate:latest` was built via `ModelFileGemmaTranslatorMaker` before translation.

---

## 🔗 Related Documents

- [`INSTALLATION.md`](./INSTALLATION.md) – Step-by-step setup (online & offline).
- [`USER_GUIDE.md`](./USER_GUIDE.md) – End-user workflow.
- [`KNOWN_LIMITATIONS.md`](./KNOWN_LIMITATIONS.md) – Known issues and workarounds.
- [`../README.md`](../README.md) – Project overview & features (multilingual).
```

---