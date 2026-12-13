# 📚 LocalBookTranslatorOllama (中文使用指南)

<p align="center">
  <strong>一款 100% 离线运行、基于本地大模型（Ollama）的专业书籍 OCR、翻译与排版工具。</strong>
</p>

## 🚀 项目简介
**BookTranslatorAI** 是一个专为研究人员、工程师和翻译人员设计的本地化处理流水线。它结合了 **DeepSeek-OCR** 的视觉提取能力与 **FastAPI** 现代化 Web 界面。您可以轻松将 PDF 转换为高清图片，利用本地大模型进行 OCR 识别与波斯语/多语言翻译，并最终导出为排版精美的 PDF、Word、EPUB 等格式，全程无需联网，确保数据 100% 隐私安全。

## 💡 核心功能
- **📄 PDF 自动转图片**：在 Web 界面直接上传 PDF，系统将使用 `PyMuPDF` 自动将其切分为高清图片。
- **🧩 结构化提取与可视化编辑**：利用 Grounding 技术，不仅提取文本，还能精确定位图片、表格和复杂公式的坐标。您可以在 Web 界面中直观地查看并进行修改。
- **🤖 智能书本构建代理 (Book Builder Agent)**：自动翻译文本，保留原始公式与图片，并精确组合成最终的 Markdown/PDF/Word/EPUB 文件。
- **🖥️ 100% 离线 Web 界面**：内置完全本地的 UI（含 MathJax/KaTeX 渲染），无需连接外网即可工作。
- **📦 多格式导出**：一键将最终结果导出为 PDF、DOCX (Word)、EPUB、LaTeX 或 纯净的 HTML 文件。
- **💾 断点续传引擎**：页面逐页处理，若发生断电或崩溃，系统会从上次中断的地方自动继续。

## 🛠️ 安装与部署 (离线安装)

本工具使用了 **便携版 Python (Portable Python)**，您的电脑**无需预先安装 Python 环境**。

### 第一步：准备文件（需要一台联网的电脑）
1. 克隆本项目到本地：
   ```bash
   git clone https://github.com/YourUsername/LocalBookTranslatorOllama.git
   cd LocalBookTranslatorOllama
   ```
2. 运行 `download_vendor.bat`（下载前端依赖和便携版 Python）。
3. 运行 `download_offline.bat`（下载所有 Python 依赖包和 Pandoc 等工具）。

### 第二步：离线安装
将整个文件夹拷贝到**离线电脑**上，然后执行：
1. 双击运行 `install_offline.bat`，等待环境配置完成。
2. 双击运行 `start.bat`，程序将自动启动并在浏览器中打开 `http://127.0.0.1:8000`。

## 📖 使用步骤
1. **启动服务**：确保您的电脑已安装并运行 [Ollama](https://ollama.com/)，并拉取了所需模型（例如 `deepseek-ocr:3b`）。
2. **上传书籍**：在 Web 界面中上传您的 PDF 文件或书籍扫描图片。
3. **开始 OCR**：点击“开始 OCR”，系统将自动进行文字提取、公式识别和图片裁剪。完成后，您可以点击“编辑 OCR”进行人工校对。
4. **开始翻译**：返回控制台，点击“开始翻译”。系统将调用本地大模型进行上下文连贯的翻译。
5. **导出最终书籍**：进入“书籍构建”页面，选择您需要的格式（PDF、DOCX、EPUB），一键下载最终的翻译成果。

## 🤖 推荐模型配置
| 角色 | 模型名称 | 显存占用 |
| :--- | :--- | :--- |
| **视觉/OCR** | `deepseek-ocr:3b` | ~6.5 GB |
| **主翻译模型** | `gemma4Translate:latest` | ~4.0 GB |
| **备用模型** | `translategemma:4b` | ~4.0 GB |

## 🙏 特别鸣谢
本项目的完整架构、Web UI 搭建、以及复杂的多格式导出模块，离不开 **DeepSeek 团队** 提供的强大 AI 编程助手。是 DeepSeek 帮助我将一个简单脚本蜕变为专业级软件，在此致以最诚挚的感谢！

## 📄 开源协议
本项目采用 MIT 许可证。您可以自由使用、修改和分发。
