
# 📚 LocalBookTranslatorOllama (Guía de Usuario en Español)

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python Version">
  <img src="https://img.shields.io/badge/Ollama-Compatible-black?style=for-the-badge&logo=ollama&logoColor=white" alt="Ollama">
  <img src="https://img.shields.io/badge/FastAPI-Web_UI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/Offline-100%25-success?style=for-the-badge" alt="Offline Ready">
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License">
</p>

<p align="center">
  <strong>Un pipeline de nivel empresarial 100% offline para extraer, limpiar y traducir libros técnicos escaneados utilizando DeepSeek-OCR y LLMs locales a través de Ollama.</strong>
</p>

## 📖 Descripción General
**LocalBookTranslatorOllama** es una aplicación portátil y autónoma diseñada para investigadores, ingenieros y traductores. Te permite procesar y traducir archivos PDF o imágenes de libros escaneados con una privacidad del 100% y sin dependencia de Internet.

Al combinar **DeepSeek-OCR** para una extracción visual precisa (texto, fórmulas e imágenes) con una moderna interfaz web en **FastAPI**, puedes revisar los datos extraídos, traducirlos usando LLMs locales y exportar el libro final en formatos profesionales (PDF, DOCX, EPUB, LaTeX).

### ✨ Características Principales
- **100% Offline y Portátil:** Incluye un entorno de Python portátil. No requiere instalaciones a nivel de sistema.
- **PDF a Imagen:** Convierte automáticamente los PDFs subidos en imágenes de alta resolución.
- **Extracción Estructural (Grounding):** Extrae texto, fórmulas matemáticas e imágenes con sus coordenadas exactas (bounding boxes).
- **Editor OCR Visual:** Interfaz de 3 columnas para comparar el texto original, la imagen original y una vista previa en vivo.
- **Constructor de Libros (Exportadores):** Exporta el libro traducido final a PDF, DOCX, EPUB, LaTeX, HTML o ZIP.
- **Motor de Reanudación (Checkpoint):** Guarda el progreso página por página para evitar la pérdida de datos en caso de cortes de energía.

---

## 🛠️ Requisitos Previos
- Sistema operativo Windows de 64 bits.
- 16 GB de RAM (se recomiendan 8 GB de VRAM para un rendimiento fluido del LLM local).
- [Ollama](https://ollama.com/) instalado y ejecutándose.

---

## 🚀 Instalación Paso a Paso

### Paso 1: Preparar los Archivos (Máquina con Internet)
Debido a que el proyecto es totalmente offline, primero necesitas una PC con internet para descargar las dependencias.
1. Clona o descarga el proyecto.
2. Ejecuta **`download_vendor.bat`** (descarga Python Portátil, KaTeX y fuentes persas).
3. Ejecuta **`download_offline.bat`** (descarga los paquetes de Python, Pandoc y el entorno GTK3).

### Paso 2: Instalación (Máquina sin Internet)
Copia la carpeta completa del proyecto a tu PC de destino (sin internet).
1. Ejecuta **`install_offline.bat`**. Esto instalará todas las dependencias de Python en el entorno portátil y configurará Pandoc.
2. Durante el proceso, es posible que aparezca el instalador de **GTK3**. Completa su instalación (es necesario para generar archivos PDF).

---

## 🧠 Paso 3: Configuración de los Modelos de IA (Ollama)
Necesitas dos modelos: uno para visión (OCR) y otro para traducción.

**1. Descargar el Modelo OCR:**
```bash
ollama pull deepseek-ocr:3b
```

**2. Construir el Modelo de Traducción Personalizado:**
Utilizamos un modelo Gemma ajustado con un *System Prompt* estricto para garantizar traducciones deterministas y sin alucinaciones. El archivo `ModelFileGemmaTranslatorMaker` está incluido en el directorio raíz. Constrúyelo usando el siguiente comando:
```bash
ollama create gemma4Translate:latest -f ModelFileGemmaTranslatorMaker
```

---

## 💻 Paso 4: Ejecutar la Aplicación
Haz doble clic en **`start.bat`**. 
Se abrirá una ventana de comandos (CMD), el servidor FastAPI se iniciará y tu navegador predeterminado se abrirá automáticamente en `http://127.0.0.1:8000`.

---

## 📚 Guía de Uso

### 1. Panel de Control (Dashboard)
- **Subir:** Arrastra y suelta tu PDF en la sección "PDF to Image" (PDF a Imagen), o sube imágenes escaneadas previamente.
- **Iniciar OCR:** Haz clic en **"▶️ شروع OCR"** (Iniciar OCR). El sistema extraerá el texto, las fórmulas y recortará las imágenes.
- **Registro en Vivo:** Observa la salida del modelo en tiempo real en la parte inferior de la página.

### 2. Editor OCR (Revisión Visual)
Haz clic en **"✏️ ویرایش فایل OCR"** (Editar archivo OCR).
- **Columna Izquierda:** Texto Markdown sin procesar (editable).
- **Columna Central:** Imagen original de la página con un menú desplegable para seleccionar la página.
- **Columna Derecha:** Vista previa en vivo (renderiza Markdown y fórmulas KaTeX).
- *Consejo:* Si las fórmulas se ven mal, haz clic en **"🔧 اصلاح خودکار فرمول‌ها"** (Corregir fórmulas automáticamente).

### 3. Traducción (Translation)
Vuelve al Panel de Control. Selecciona tu motor de traducción (Ollama o DeepSeek API) y haz clic en **"🌐 شروع ترجمه"** (Iniciar Traducción). El sistema traduce página por página manteniendo el contexto de la página anterior.

### 4. Constructor de Libros (Book Builder)
Ve a **"📚 ساخت کتاب"** (Construir Libro). Haz clic en el formato deseado para descargar el libro traducido final:
- **PDF:** Listo para imprimir con fuentes persas y ecuaciones matemáticas.
- **DOCX:** Editable en Microsoft Word.
- **EPUB:** Para lectores de libros electrónicos.
- **LaTeX / HTML / ZIP:** Para desarrolladores y copias de seguridad de los activos sin procesar.

---

## 🚑 Solución de Problemas
- **Error "Ollama is not accessible":** Asegúrate de que la aplicación Ollama se esté ejecutando en la bandeja del sistema de Windows.
- **Error de Pandoc al exportar a DOCX/LaTeX:** Reinicia tu PC para que las variables de entorno configuradas por `install_offline.bat` surtan efecto.
- **Error de GTK al exportar a PDF:** Asegúrate de haber instalado `gtk3-runtime.exe` durante la fase de instalación offline.

---

## 🙏 Agradecimientos
Este proyecto no habría sido posible sin la increíble asistencia de **DeepSeek AI**. Desde el diseño del complejo gestor de tareas en segundo plano (SSE) en FastAPI, hasta la escritura de los intrincados exportadores PDF/DOCX/EPUB, e incluso la depuración del complicado formato matemático de LaTeX dentro de las salidas de OCR — DeepSeek ha sido el copiloto de este viaje. Gracias por hacer que herramientas de IA tan poderosas sean accesibles para desarrolladores de todo el mundo.

## 📄 Licencia
Este proyecto está licenciado bajo la Licencia MIT.