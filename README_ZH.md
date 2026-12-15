# 📚 LocalBookTranslatorOllama

[English](./README.md) | [فارسی](./README_FA.md) | **简体中文** | [العربية](./README_AR.md) | [Español](./README_ES.md)

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python Version">
  <img src="https://img.shields.io/badge/Ollama-Compatible-black?style=for-the-badge&logo=ollama&logoColor=white" alt="Ollama">
  <img src="https://img.shields.io/badge/FastAPI-Web_UI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/Offline-100%25-success?style=for-the-badge" alt="Offline Ready">
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License">
</p>

<p align="center">
  <strong>一款 100% 离线运行、企业级专业的书籍 OCR、翻译与排版工具，基于 DeepSeek-OCR 与本地大模型（Ollama）。</strong>
</p>

## 📖 项目简介

**LocalBookTranslatorOllama** 是一个专为研究人员、工程师和翻译人员设计的独立便携式应用程序。它允许您在 100% 保护隐私和零网络依赖的情况下，处理并翻译 PDF 或扫描版书籍图片。

本项目结合了 **DeepSeek-OCR** 强大的视觉提取能力（精确提取文本、公式和图片及其坐标）与现代化的 **FastAPI Web 界面**。您可以直观地校对提取的数据，使用本地大语言模型进行翻译，并将最终书籍导出为专业格式（PDF、DOCX、EPUB、LaTeX）。

### ✨ 核心功能

- **100% 离线与便携式：** 内置便携版 Python 环境，无需在系统级别安装任何依赖。
- **PDF 自动转图片：** 自动将上传的 PDF 文件切分为高分辨率图片。
- **结构化提取（Grounding）：** 不仅提取文本，还能精确定位公式、表格和图片的坐标。
- **可视化 OCR 编辑器：** 三栏式 UI，可同时对比原始文本、原始图像和实时 Markdown 预览。
- **智能书本构建器（导出器）：** 将翻译后的书籍一键导出为 PDF、DOCX、EPUB、LaTeX、HTML 或 ZIP。
- **断点续传引擎：** 页面逐页处理并保存进度，防止因断电或崩溃导致数据丢失。

---

## 🛠️ 系统要求

- 64 位 Windows 操作系统。
- 至少 16GB 内存（建议配备 8GB 显存以获得流畅的本地大模型体验）。
- 已安装并运行 [Ollama](https://ollama.com/)。
- **已安装 Chrome 或 Edge 浏览器**（PDF 导出必需）。

---

## 🚀 逐步安装指南

### 第一步：准备文件（在联网电脑上操作）

由于项目完全离线运行，您需要一台联网的电脑先下载所有依赖。

1. 克隆或下载本项目。
2. 运行 **`download_vendor.bat`**（下载便携版 Python、KaTeX 和波斯语字体）。
3. 运行 **`download_offline.bat`**（下载 Python 依赖包和 Pandoc）。

> **注意：** PDF 导出使用系统自带的 Chrome/Edge 浏览器（headless 模式）。无需安装 GTK3。

### 第二步：离线安装（在离线电脑上操作）

将整个项目文件夹复制到您的目标离线电脑上。

1. 双击运行 **`install_offline.bat`**。该脚本会将所有 Python 依赖安装到便携版环境中，并配置 Pandoc。
2. 确保系统上已安装 Chrome 或 Edge（Windows 10/11 默认自带 Edge）。

---

## 🧠 第三步：配置 AI 模型 (Ollama)

您需要两个模型：一个用于视觉（OCR），一个用于翻译。

### 1. 下载 OCR 模型

在命令行（CMD）中执行以下命令：

```bash
ollama pull deepseek-ocr:3b
```bash

2. 构建自定义翻译模型
我们使用了一个经过微调的 Gemma 模型，并配备了严格的 System Prompt（系统提示词），以确保翻译的确定性和避免幻觉。项目根目录下包含了 ModelFileGemmaTranslatorMaker 文件。使用以下命令构建模型：

```bash
ollama create gemma4Translate:latest -f ModelFileGemmaTranslatorMaker
```bash

💻 第四步：运行应用程序
双击 start.bat。

系统将自动打开一个命令提示符窗口，FastAPI 服务器将启动，您的默认浏览器会自动打开 http://127.0.0.1:8000。

📚 使用指南
1. 控制台 (Dashboard)
上传： 将 PDF 拖放到「PDF to Image」（PDF 转图片）区域，或者直接上传预先扫描好的图片。

开始 OCR： 点击 「◀️ شروع OCR」。系统将自动提取文本、公式并裁剪图片。

实时日志： 在页面底部查看模型输出的实时日志。

2. OCR 编辑器（可视化审查）
点击 「✏️ ویرایش فایل OCR」（编辑 OCR 文件）。

左栏： 原始 Markdown 文本（可编辑）。

中栏： 原始页面图像，并带有用于切换页面的下拉菜单。

右栏： 实时预览（可渲染 Markdown 和 KaTeX 数学公式）。

提示： 如果公式显示异常，请点击 「🔧 اصلاح خودکار فرمول‌ها」（自动修复公式）。

3. 翻译 (Translation)
返回控制台。选择您的翻译引擎（Ollama 或 DeepSeek API），然后点击 「🌐 شروع ترجمه」（开始翻译）。系统将逐页翻译，并保持上一页的上下文连贯性。

4. 书本构建 (Book Builder)
前往 「📚 ساخت کتاب」（构建书籍）部分。点击您需要的格式以下载最终的翻译书籍：

PDF： 具有波斯/中文排版和数学公式的打印就绪文件（通过 headless Chromium 渲染）。

DOCX： 可在 Microsoft Word 中编辑。

EPUB： 适用于电子书阅读器（如 Kindle、Kobo）。

LaTeX / HTML / ZIP： 供开发人员使用及原始素材备份。

🚑 故障排除
「Ollama 无法访问」错误： 请确保 Ollama 应用程序正在 Windows 系统托盘中运行。

导出 DOCX/LaTeX 时出现 Pandoc 错误： 请重启电脑，以便 install_offline.bat 设置的环境变量生效。

PDF 导出失败： 请确保已安装 Google Chrome 或 Microsoft Edge，并且可以正常启动。headless Chromium 需要一个浏览器二进制文件。

首次加载缓慢： 首次运行时，模型需要加载到 GPU 内存中；请耐心等待直至完成。

🙏 特别鸣谢
本项目的完整架构、Web UI 搭建以及复杂的多格式导出模块，离不开 DeepSeek AI 团队 提供的强大 AI 编程助手。从设计 FastAPI 中复杂的后台任务管理器 (SSE)，到编写复杂的 PDF/DOCX/EPUB 导出器，甚至调试 OCR 输出中棘手的 LaTeX 数学公式格式 — DeepSeek 一直是这段旅程的副驾驶。感谢您让世界各地的开发者都能使用如此强大的 AI 工具。

📄 开源协议
本项目采用 MIT 许可证。您可以自由使用、修改和分发。

