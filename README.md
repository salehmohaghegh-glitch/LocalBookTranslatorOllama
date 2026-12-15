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

## 📖 Overview
**LocalBookTranslatorOllama** is a standalone, portable application designed for researchers, engineers, and translators. It allows you to process and translate PDFs or scanned book images with 100% privacy and zero internet dependency.

By combining **DeepSeek-OCR** for precise visual grounding (extracting text, formulas, and images) with a modern **FastAPI Web UI**, you can review extracted data, translate it using local LLMs, and export the final book into professional formats (PDF, DOCX, EPUB, LaTeX).

### ✨ Key Features
- **100% Offline & Portable:** Includes a portable Python environment. No system-level installations required.
- **PDF to Image:** Automatically converts uploaded PDFs into high-resolution images.
- **Structured Grounding:** Extracts text, mathematical formulas, and images with exact bounding boxes.
- **Visual OCR Editor:** A 3-column UI to compare raw text, the original image, and a live Markdown preview.
- **Book Builder Exporters:** Export the final translated book to PDF, DOCX, EPUB, LaTeX, HTML, or ZIP.
- **Resume Engine:** Page-by-page checkpointing prevents data loss in case of power outages or crashes.

---

## 🛠️ Prerequisites
- Windows 64-bit OS.
- 16GB RAM (8GB VRAM recommended for smooth local LLM performance).
- [Ollama](https://ollama.com/) installed and running.
- **Chrome or Edge** installed (required for PDF export via headless Chromium).

---

## 🚀 Step-by-Step Installation

### Step 1: Setup Assets (Online Machine)
Because the project is fully offline, you need an internet-connected PC to download the dependencies first.
1. Clone or download the project.
2. Run **`download_vendor.bat`** (downloads Portable Python, KaTeX, and Persian fonts).
3. Run **`download_offline.bat`** (downloads Python packages and Pandoc).

> **Note:** PDF export uses the system's Chrome/Edge in headless mode. No GTK3 runtime is required.

### Step 2: Install (Offline Machine)
Copy the entire project folder to your offline target PC.
1. Run **`install_offline.bat`**. This will install all Python dependencies into the portable environment and configure Pandoc.
2. Ensure Chrome or Edge is available on the system (standard on Windows 10/11).

---

## 🧠 Step 3: AI Model Setup (Ollama)
You need two models: one for vision (OCR) and one for translation.

**1. Download the OCR Model:**

```bash
ollama pull deepseek-ocr:3b
```bash

2. Build the Custom Translation Model:
We use a fine-tuned Gemma model with a strict system prompt to ensure deterministic, hallucination-free translations. The ModelFileGemmaTranslatorMaker file is included in the root directory. Build it using:

```bash
ollama create gemma4Translate:latest -f ModelFileGemmaTranslatorMaker
```bash

💻 Step 4: Run the Application
Double-click start.bat.
A command prompt will open, the FastAPI server will start, and your default browser will automatically open http://127.0.0.1:8000.

📚 Usage Guide
1. Dashboard
Upload: Drag and drop your PDF into the "PDF to Image" section, or upload pre-scanned images.

Start OCR: Click "▶️ شروع OCR" (Start OCR). The system will extract text, formulas, and crop images.

Live Log: View the model's real-time output at the bottom of the page.

2. OCR Editor (Visual Review)
Click "✏️ ویرایش فایل OCR" (Edit OCR File).

Left Column: Raw Markdown text (editable).

Middle Column: Original page image with a page selector dropdown.

Right Column: Live preview (renders Markdown and KaTeX math).

Tip: If formulas look broken, click "🔧 اصلاح خودکار فرمول‌ها" (Auto-fix Formulas).

3. Translation
Return to the Dashboard. Select your translation engine (Ollama or DeepSeek API) and click "🌐 شروع ترجمه" (Start Translation). The system translates page-by-page while maintaining context from the previous page.

4. Book Builder (Export)
Go to "📚 ساخت کتاب" (Build Book). Click on your desired format to download the final translated book:

PDF: Print-ready with Persian fonts and Math equations (rendered via headless Chromium).

DOCX: Editable in Microsoft Word.

EPUB: For e-readers.

LaTeX / HTML / ZIP: For developers and raw asset backups.

🚑 Troubleshooting
"Ollama is not accessible": Ensure the Ollama app is running in your Windows system tray.

Pandoc error on DOCX/LaTeX export: Restart your PC so the environment variables set by install_offline.bat take effect.

PDF export fails: Ensure Google Chrome or Microsoft Edge is installed and can be launched. Headless Chromium requires a browser binary.

🙏 Acknowledgements
This project would not have been possible without the incredible assistance of DeepSeek AI. From architecting the complex background task manager (SSE) in FastAPI, to writing the intricate PDF/DOCX/EPUB exporters, and even debugging the tricky LaTeX math formatting inside the OCR outputs — DeepSeek has been the co-pilot of this journey. Thank you for making such powerful AI tools accessible to developers everywhere.

📄 License
This project is licensed under the MIT License.