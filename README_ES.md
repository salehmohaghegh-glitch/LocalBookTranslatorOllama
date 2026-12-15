# ?? LocalBookTranslatorOllama

[English](./README.md) | [?????](./README_FA.md) | [潠极笢恅](./README_ZH.md) | [???????](./README_AR.md) | **Espa?ol**

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python Version">
  <img src="https://img.shields.io/badge/Ollama-Compatible-black?style=for-the-badge&logo=ollama&logoColor=white" alt="Ollama">
  <img src="https://img.shields.io/badge/FastAPI-Web_UI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/Offline-100%25-success?style=for-the-badge" alt="Offline Ready">
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License">
</p>

<p align="center">
  <strong>Un pipeline de nivel empresarial 100% offline para extraer, limpiar y traducir libros t谷cnicos escaneados utilizando DeepSeek-OCR y LLMs locales a trav谷s de Ollama.</strong>
</p>

## ?? Descripci車n General

**LocalBookTranslatorOllama** es una aplicaci車n aut車noma y port芍til dise?ada para investigadores, ingenieros y traductores. Le permite procesar y traducir archivos PDF o im芍genes de libros escaneados con una privacidad del 100% y sin dependencia de Internet.

Al combinar **DeepSeek-OCR** para una extracci車n visual precisa (texto, f車rmulas e im芍genes) con una interfaz web moderna basada en **FastAPI**, puede revisar los datos extra赤dos, traducirlos usando LLMs locales y exportar el libro final en formatos profesionales (PDF, DOCX, EPUB, LaTeX).

### ? Caracter赤sticas Principales

- **100% Offline y Port芍til:** Incluye un entorno de Python port芍til. No requiere instalaciones a nivel de sistema.
- **PDF a Imagen:** Convierte autom芍ticamente los PDFs subidos en im芍genes de alta resoluci車n.
- **Extracci車n Estructural (Grounding):** Extrae texto, f車rmulas matem芍ticas e im芍genes con sus coordenadas exactas (bounding boxes).
- **Editor OCR Visual:** Interfaz de 3 columnas para comparar el texto original, la imagen original y una vista previa en vivo.
- **Constructor de Libros (Exportadores):** Exporta el libro traducido final a PDF, DOCX, EPUB, LaTeX, HTML o ZIP.
- **Motor de Reanudaci車n (Checkpoint):** Guarda el progreso p芍gina por p芍gina para evitar la p谷rdida de datos en caso de cortes de energ赤a.

---

## ??? Requisitos Previos

- Sistema operativo Windows de 64 bits.
- 16 GB de RAM (se recomiendan 8 GB de VRAM para un rendimiento fluido del LLM local).
- [Ollama](https://ollama.com/) instalado y ejecut芍ndose.
- **Google Chrome o Microsoft Edge** instalado (necesario para exportar PDF).

---

## ?? Instalaci車n Paso a Paso

### Paso 1: Preparar los Archivos (M芍quina con Internet)

Debido a que el proyecto es totalmente offline, primero necesita una PC con internet para descargar las dependencias.

1. Clona o descarga el proyecto.
2. Ejecuta **`download_vendor.bat`** (descarga Python Port芍til, KaTeX y fuentes persas).
3. Ejecuta **`download_offline.bat`** (descarga los paquetes de Python y Pandoc).

> **Nota:** La exportaci車n a PDF utiliza Chrome/Edge en modo headless. No se requiere el entorno GTK3.

### Paso 2: Instalaci車n (M芍quina sin Internet)

Copia la carpeta completa del proyecto a tu PC de destino (sin internet).

1. Ejecuta **`install_offline.bat`**. Esto instalar芍 todas las dependencias de Python en el entorno port芍til y configurar芍 Pandoc.
2. Aseg迆rate de que Chrome o Edge est谷 disponible en el sistema (Windows 10/11 incluye Edge de forma predeterminada).

---

## ?? Paso 3: Configuraci車n de los Modelos de IA (Ollama)

Necesitas dos modelos: uno para visi車n (OCR) y otro para traducci車n.

### 1. Descargar el Modelo OCR

En la l赤nea de comandos (CMD), ejecuta:

```bash
ollama pull deepseek-ocr:3b

```bash
2. Construir el Modelo de Traducci車n Personalizado
Utilizamos un modelo Gemma ajustado con un System Prompt estricto para garantizar traducciones deterministas y sin alucinaciones. El archivo ModelFileGemmaTranslatorMaker est芍 incluido en el directorio ra赤z. Constr迆yelo usando el siguiente comando:


```bash
ollama create gemma4Translate:latest -f ModelFileGemmaTranslatorMaker

```bash

?? Paso 4: Ejecutar la Aplicaci車n
Haz doble clic en start.bat.

Se abrir芍 una ventana de comandos (CMD), el servidor FastAPI se iniciar芍 y tu navegador predeterminado se abrir芍 autom芍ticamente en http://127.0.0.1:8000.

?? Gu赤a de Uso
1. Panel de Control (Dashboard)
Subir: Arrastra y suelta tu PDF en la secci車n "PDF to Image" (PDF a Imagen), o sube im芍genes escaneadas previamente.

Iniciar OCR: Haz clic en "?? ???? OCR" (Iniciar OCR). El sistema extraer芍 el texto, las f車rmulas y recortar芍 las im芍genes.

Registro en Vivo: Observa la salida del modelo en tiempo real en la parte inferior de la p芍gina.

2. Editor OCR (Revisi車n Visual)
Haz clic en "?? ?????? ???? OCR" (Editar archivo OCR).

Columna Izquierda: Texto Markdown sin procesar (editable).

Columna Central: Imagen original de la p芍gina con un men迆 desplegable para seleccionar la p芍gina.

Columna Derecha: Vista previa en vivo (renderiza Markdown y f車rmulas KaTeX).

Consejo: Si las f車rmulas se ven mal, haz clic en "?? ????? ?????? ????????" (Corregir f車rmulas autom芍ticamente).

3. Traducci車n (Translation)
Vuelve al Panel de Control. Selecciona tu motor de traducci車n (Ollama o DeepSeek API) y haz clic en "?? ???? ?????" (Iniciar Traducci車n). El sistema traduce p芍gina por p芍gina manteniendo el contexto de la p芍gina anterior.

4. Constructor de Libros (Book Builder)
Ve a "?? ???? ????" (Construir Libro). Haz clic en el formato deseado para descargar el libro traducido final:

PDF: Listo para imprimir con fuentes persas y ecuaciones matem芍ticas (renderizado mediante headless Chromium).

DOCX: Editable en Microsoft Word.

EPUB: Para lectores de libros electr車nicos.

LaTeX / HTML / ZIP: Para desarrolladores y copias de seguridad de los activos sin procesar.

?? Soluci車n de Problemas
Error "Ollama is not accessible": Aseg迆rate de que la aplicaci車n Ollama se est谷 ejecutando en la bandeja del sistema de Windows.

Error de Pandoc al exportar a DOCX/LaTeX: Reinicia tu PC para que las variables de entorno configuradas por install_offline.bat surtan efecto.

Falla la exportaci車n a PDF: Aseg迆rate de que Google Chrome o Microsoft Edge est谷n instalados y puedan iniciarse. Chromium headless requiere un binario de navegador.

Primera carga lenta: En la primera ejecuci車n, los modelos deben cargarse en la memoria de la GPU; espera hasta que termine.

?? Agradecimientos
Este proyecto no habr赤a sido posible sin la incre赤ble asistencia de DeepSeek AI. Desde el dise?o del complejo gestor de tareas en segundo plano (SSE) en FastAPI, hasta la escritura de los intrincados exportadores PDF/DOCX/EPUB, e incluso la depuraci車n del complicado formato matem芍tico de LaTeX dentro de las salidas de OCR 〞 DeepSeek ha sido el copiloto de este viaje. Gracias por hacer que herramientas de IA tan poderosas sean accesibles para desarrolladores de todo el mundo.

?? Licencia
Este proyecto est芍 licenciado bajo la Licencia MIT. Puedes usar, modificar y distribuir libremente con atribuci車n.

