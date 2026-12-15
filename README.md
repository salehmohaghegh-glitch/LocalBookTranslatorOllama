# 📚 LocalBookTranslatorOllama

**English** | [فارسی](./README_FA.md) | [简体中文](./README_ZH.md) | [العربية](./README_AR.md) | [Español](./README_ES.md)

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python Version">
  <img src="https://img.shields.io/badge/Ollama-Compatible-black?style=for-the-badge&logo=ollama&logoColor=white" alt="Ollama">
  <img src="https://img.shields.io/badge/FastAPI-Web_UI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/Offline-100%25-success?style=for-the-badge" alt="Offline Ready">
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License">
</p>

<p align="center">
  <strong>A 100% offline, enterprise-grade pipeline to extract, sanitize, and translate scanned technical books using DeepSeek-OCR and local LLMs via Ollama.</strong>
</p>

---

## 📖 Overview

**LocalBookTranslatorOllama** is a standalone, portable application for researchers, engineers, and translators. It processes PDFs or scanned book images with 100% privacy and zero internet dependency.

It combines **DeepSeek-OCR** (precise visual grounding of text, formulas, and images) with a modern **FastAPI Web UI**, so you can:

1. **Upload** a PDF (or scanned images) and auto-convert it to page images.
2. **Extract** text, formulas, and images with bounding boxes — reviewed visually.
3. **Edit** the extracted text (OCR editor) before translation.
4. **Translate** into Persian with local LLMs, page-by-page, preserving context.
5. **Export** the final book as **PDF, DOCX, EPUB, LaTeX, standalone HTML, or ZIP**.

---

## ✨ Key Features

- **100% Offline & Portable** – Bundled portable Python; no system-level installation needed.
- **PDF → Image** – Automatic high-resolution conversion using PyMuPDF.
- **Structured Grounding** – Extracts text, formulas, and images with exact bounding boxes.
- **Visual OCR Editor** – 3-column UI: raw text · original image · live Markdown preview.
- **Book Builder Exporters** – PDF (headless Chromium), DOCX (Pandoc), EPUB (EbookLib + MathML), LaTeX (XePersian), HTML, ZIP.
- **Resume Engine** – Page-by-page checkpoints; safe to stop and continue.
- **Multi-language docs** – Full documentation in English, Persian, Chinese, Arabic, Spanish.

---

## 📦 Recommended Models

| Pipeline Role | Model | VRAM (approx.) |
|---|---|---|
| **Vision / OCR** | `deepseek-ocr:3b` | ~6.5 GB |
| **Primary Translator** | `gemma4Translate:latest` (built from `ModelFileGemmaTranslatorMaker`) | ~4.0 GB |
| **Backup Translator** | `translategemma:4b` | ~4.0 GB |

---

## 🎯 Prerequisites (short version)

- **Windows 10/11 (64-bit)** · 16 GB RAM · 8 GB VRAM recommended
- **[Ollama](https://ollama.com/)** installed and running
- **Chrome or Edge** (required for PDF export via headless Chromium)
- **Pandoc** (bundled and configured by `install_offline.bat`)

---

## 🚀 Quick Start

```bash
# On an internet-connected PC:
git clone https://github.com/salehmohaghegh-glitch/LocalBookTranslatorOllama.git
cd LocalBookTranslatorOllama
download_vendor.bat           # KaTeX, fonts, portable Python
download_offline.bat          # Python wheels + Pandoc

# Copy the folder to your offline PC, then:
install_offline.bat           # install packages, configure Pandoc
start.bat                     # launch the Web UI (http://127.0.0.1:8000)
```

Then, in the app: upload a PDF → **Start OCR** → **Edit OCR** → **Translate** → **Build Book** → download.

> ⚠️ Before translating, make sure the two Ollama models are installed:
> ```bash
> ollama pull deepseek-ocr:3b
> ollama create gemma4Translate:latest -f ModelFileGemmaTranslatorMaker
> ```

Full instructions, including offline setup and troubleshooting: **[docs/INSTALLATION.md](./docs/INSTALLATION.md)**.

---

## 📚 Documentation

Full documentation lives in the [`docs/`](./docs/) folder:

| Document | What it covers |
|---|---|
| **[docs/INSTALLATION.md](./docs/INSTALLATION.md)** | Full step-by-step install (online + offline), Ollama model setup, verification, troubleshooting (English · فارسی · 中文) |
| **[docs/USER_GUIDE.md](./docs/USER_GUIDE.md)** | Complete Web UI walkthrough — dashboard, OCR editor, translation, book builder, sample scenarios (English · فارسی · 中文) |
| **[docs/ARCHITECTURE.md](./docs/ARCHITECTURE.md)** | Internal architecture: modules, data flow, design decisions, dependencies |
| **[docs/KNOWN_LIMITATIONS.md](./docs/KNOWN_LIMITATIONS.md)** | Honest list of current limitations + workarounds for every known issue |
| **[CONTRIBUTING.md](./CONTRIBUTING.md)** | How to report bugs, suggest features, and submit Pull Requests |

Multilingual READMEs: [English](./README.md) · [فارسی](./README_FA.md) · [简体中文](./README_ZH.md) · [العربية](./README_AR.md) · [Español](./README_ES.md)

---

## 🖼️ At a Glance

```
┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐
│  Upload  │ →  │   OCR    │ →  │  Review  │ →  │Translate │ →  │  Export  │
│ PDF/imgs │    │ DeepSeek │    │ 3-column │    │  Ollama  │    │ 6 formats│
└──────────┘    └──────────┘    └──────────┘    └──────────┘    └──────────┘
```

| Stage | UI Page | What you do |
|---|---|---|
| 1. Upload | 🏠 Dashboard | Drag & drop PDF or images |
| 2. OCR | 🏠 Dashboard | Click **Start OCR** (runs in background, live log) |
| 3. Review | ✏️ Edit OCR | Check text, fix formulas, verify cropped images |
| 4. Translate | 🏠 Dashboard | Choose engine (Ollama/DeepSeek), click **Start Translation** |
| 5. Export | 📚 Build Book | Pick PDF / DOCX / EPUB / LaTeX / HTML / ZIP |

---

## 🙏 Acknowledgements

This project would not have been possible without the incredible assistance of **DeepSeek AI**. From architecting the complex background task manager (SSE) in FastAPI, to writing the intricate PDF/DOCX/EPUB exporters, and even debugging the tricky LaTeX math formatting inside the OCR outputs — DeepSeek has been the co-pilot of this journey. Thank you for making such powerful AI tools accessible to developers everywhere.

## 🤝 Contributing

Contributions are very welcome — bug reports, feature suggestions, documentation fixes, translations, or code. See **[CONTRIBUTING.md](./CONTRIBUTING.md)** for how to get involved.

## 📄 License

This project is licensed under the **MIT License**.