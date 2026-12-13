/* =========================================================
   Book Translator AI — Web UI helpers (Complete Unified Version)
   ========================================================= */

// -------- Theme --------
(function initTheme() {
  const saved = localStorage.getItem("theme");
  if (saved === "dark") document.documentElement.setAttribute("data-theme", "dark");
  const btn = document.getElementById("theme-toggle");
  if (btn) {
    btn.addEventListener("click", () => {
      const cur = document.documentElement.getAttribute("data-theme");
      const next = cur === "dark" ? "light" : "dark";
      if (next === "dark") document.documentElement.setAttribute("data-theme", "dark");
      else document.documentElement.removeAttribute("data-theme");
      localStorage.setItem("theme", next);
      btn.textContent = next === "dark" ? "☀️" : "🌙";
    });
    if (saved === "dark") btn.textContent = "☀️";
  }
})();

// -------- Nav active --------
(function initNav() {
  const page = document.body.dataset.page;
  document.querySelectorAll(".nav-link").forEach((el) => {
    if (el.dataset.nav === page) el.classList.add("active");
  });
})();

// -------- Toast --------
function toast(message, kind = "ok", duration = 3500) {
  const container = document.getElementById("toast-container");
  if (!container) return;
  const el = document.createElement("div");
  el.className = `toast toast-${kind}`;
  el.textContent = message;
  container.appendChild(el);
  setTimeout(() => el.remove(), duration);
}
window.toast = toast;

// -------- Global State for Tasks --------
let currentES = null;
let startOperation = null; 

// -------- Health polling --------
async function fetchHealth() {
  try {
    const r = await fetch("/api/health");
    if (!r.ok) throw new Error();
    return await r.json();
  } catch { return null; }
}

function updateHealthPill(data) {
  const pill = document.getElementById("ollama-status");
  if (!pill) return;
  if (!data) { pill.className = "status-pill status-unknown"; pill.querySelector(".label").textContent = "نامشخص"; return; }
  if (data.ollama) {
    pill.className = "status-pill status-ok";
    pill.querySelector(".label").textContent = "Ollama فعال";
  } else {
    pill.className = "status-pill status-bad";
    pill.querySelector(".label").textContent = "Ollama خاموش";
  }
}

async function refreshHealthUI() {
  const data = await fetchHealth();
  updateHealthPill(data);
  if (!data) return;

  const sImg = document.getElementById("stat-images");
  if (sImg) sImg.textContent = data.images;
  const sOcr = document.getElementById("stat-ocr");
  if (sOcr) sOcr.textContent = data.ocr_pages;
  const sTr = document.getElementById("stat-trans");
  if (sTr) sTr.textContent = data.translated_pages;
  
  // اتصال مجدد خودکار به تسک در حال اجرا
  if (data.running && !currentES && document.body.dataset.page === "index" && typeof startOperation === "function") {
      const url = data.task_type === "ocr" ? "/api/ocr/stream" : `/api/translate/stream?engine=ollama`;
      startOperation(url);
      const progMsg = document.getElementById("progress-message");
      if (progMsg) progMsg.textContent = "در حال اتصال به عملیات در حال اجرا...";
  }
  
  const cpEl = document.getElementById("checkpoint-info");
  if (cpEl) {
    if (data.checkpoint && typeof data.checkpoint.last_index === "number") {
      const done = data.checkpoint.last_index + 1;
      const total = data.ocr_pages;
      cpEl.classList.remove("hidden");
      cpEl.innerHTML = `⚠️ ترجمه ناتمام — ${done} از ${total} صفحه انجام شده. <strong>ترجمه را ادامه دهید</strong> یا <button id="cp-reset-inline" class="btn btn-secondary" style="padding:2px 8px;font-size:12px;">ریست</button>`;
      const btn = document.getElementById("cp-reset-inline");
      if (btn) btn.addEventListener("click", resetCheckpoint);
    } else {
      cpEl.classList.add("hidden");
    }
  }
}

setInterval(refreshHealthUI, 5000);

async function resetCheckpoint() {
  if (!confirm("Checkpoint پاک شود؟ ترجمه از ابتدا شروع می‌شود.")) return;
  await fetch("/api/checkpoint/reset", { method: "POST" });
  toast("Checkpoint پاک شد", "ok");
  refreshHealthUI();
}

// -------- Math fix (shared) --------
async function fixMathFiles(targets, options = {}) {
  try {
    const r = await fetch("/api/fix-math", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ targets }),
    });
    if (!r.ok) throw new Error((await r.json()).detail || "خطا");
    const data = await r.json();
    const fixed = data.results.filter((x) => x.status === "fixed");
    const unchanged = data.results.filter((x) => x.status === "unchanged");
    
    if (fixed.length) toast(`✅ ${fixed.length} فایل اصلاح شد`, "ok", 5000);
    if (unchanged.length) toast(`⏭️ بدون تغییر`, "ok", 4000);
    if (options.onDone) options.onDone(data);
    return data;
  } catch (e) {
    toast(`خطا: ${e.message || e}`, "error");
    return null;
  }
}
window.fixMathFiles = fixMathFiles;


/* =========================================================
   Dashboard page (index)
   ========================================================= */
if (document.body.dataset.page === "index") {
  refreshHealthUI();

  const dz = document.getElementById("dropzone");
  const fileInput = document.getElementById("file-input");
  const uploadResult = document.getElementById("upload-result");

  if (dz) {
    dz.addEventListener("click", () => fileInput.click());
    dz.addEventListener("dragover", (e) => { e.preventDefault(); dz.classList.add("dragover"); });
    dz.addEventListener("dragleave", () => dz.classList.remove("dragover"));
    dz.addEventListener("drop", (e) => {
      e.preventDefault(); dz.classList.remove("dragover");
      if (e.dataTransfer.files.length) uploadFiles(e.dataTransfer.files);
    });
    fileInput.addEventListener("change", () => {
      if (fileInput.files.length) uploadFiles(fileInput.files);
    });
  }

  async function uploadFiles(files) {
    const fd = new FormData();
    for (const f of files) fd.append("files", f);
    uploadResult.innerHTML = '<span class="muted">در حال آپلود...</span>';
    try {
      const r = await fetch("/api/upload", { method: "POST", body: fd });
      const data = await r.json();
      let html = "";
      if (data.saved.length) html += `<div class="badge badge-ok">✅ ${data.saved.length} فایل ذخیره شد</div>`;
      if (data.rejected.length) html += `<div class="badge badge-warn" style="margin-top:6px;">⚠️ رد شد: ${data.rejected.length} فایل</div>`;
      uploadResult.innerHTML = html;
      toast(`${data.saved.length} فایل آپلود شد`, "ok");
      refreshHealthUI();
    } catch (e) {
      uploadResult.innerHTML = `<div class="badge badge-fail">خطا: ${e}</div>`;
      toast("آپلود ناموفق", "error");
    }
  }

  // --- PDF Conversion Logic ---
  const pdfInput = document.getElementById("pdf-input");
  const btnSelectPdf = document.getElementById("btn-select-pdf");
  const btnStartPdf = document.getElementById("btn-start-pdf");
  const pdfFileInfo = document.getElementById("pdf-file-info");

  if (btnSelectPdf) btnSelectPdf.addEventListener("click", () => pdfInput.click());

  if (pdfInput) {
    pdfInput.addEventListener("change", () => {
      if (pdfInput.files.length) {
        pdfFileInfo.textContent = `فایل انتخاب شده: ${pdfInput.files[0].name} (${(pdfInput.files[0].size / 1024 / 1024).toFixed(2)} MB)`;
        btnStartPdf.classList.remove("hidden");
      } else {
        pdfFileInfo.textContent = "";
        btnStartPdf.classList.add("hidden");
      }
    });
  }

  if (btnStartPdf) {
    btnStartPdf.addEventListener("click", async () => {
      if (!pdfInput.files.length) return;
      btnStartPdf.disabled = true;
      btnStartPdf.textContent = "در حال آپلود...";
      const fd = new FormData();
      fd.append("file", pdfInput.files[0]);
      try {
        const uploadRes = await fetch("/api/upload-pdf", { method: "POST", body: fd });
        if (!uploadRes.ok) {
            const err = await uploadRes.json();
            throw new Error(err.detail || "خطا در آپلود فایل");
        }
        btnStartPdf.textContent = "در حال تبدیل...";
        startOperation("/api/convert-pdf/stream");
        pdfInput.value = "";
        pdfFileInfo.textContent = "";
        btnStartPdf.classList.add("hidden");
      } catch (e) {
        toast(e.message, "error");
        btnStartPdf.disabled = false;
        btnStartPdf.textContent = "▶️ شروع تبدیل";
      }
    });
  }

  const btnOcr = document.getElementById("btn-ocr");
  const btnTranslate = document.getElementById("btn-translate");
  const btnStop = document.getElementById("btn-stop");
  const btnTest = document.getElementById("btn-test-model");
  const btnReset = document.getElementById("btn-reset-checkpoint");
  const progWrap = document.getElementById("progress-wrap");
  const progBar = document.getElementById("progress-bar");
  const progMsg = document.getElementById("progress-message");
  const progPct = document.getElementById("progress-percent");
  const liveLog = document.getElementById("live-log");

  let logBuffer = "";
  let logUpdateTimer = null;

  function appendToLog(text) {
      logBuffer += text;
      if (!logUpdateTimer) {
          logUpdateTimer = setTimeout(() => {
              if (liveLog) {
                  liveLog.textContent += logBuffer;
                  if (liveLog.textContent.length > 50000) {
                      liveLog.textContent = liveLog.textContent.slice(-40000);
                  }
                  liveLog.scrollTop = liveLog.scrollHeight;
              }
              logBuffer = "";
              logUpdateTimer = null;
          }, 200); 
      }
  }

  function flushLog() {
      if (logUpdateTimer) {
          clearTimeout(logUpdateTimer);
          if (liveLog) {
              liveLog.textContent += logBuffer;
              liveLog.scrollTop = liveLog.scrollHeight;
          }
          logBuffer = "";
          logUpdateTimer = null;
      }
  }

  startOperation = function(url) {
    if (currentES) { currentES.close(); currentES = null; }
    progWrap.classList.remove("hidden");
    progBar.style.width = "0%";
    progMsg.textContent = "شروع...";
    progPct.textContent = "0%";
    liveLog.textContent = "";
    logBuffer = ""; if(logUpdateTimer) clearTimeout(logUpdateTimer); logUpdateTimer = null;
    
    btnOcr.disabled = true; btnTranslate.disabled = true; btnStop.classList.remove("hidden");

    currentES = new EventSource(url);
    currentES.onmessage = (e) => {
      let data;
      try { data = JSON.parse(e.data); } catch { return; }
      handleEvent(data);
    };
    currentES.onerror = () => {
      currentES?.close();
      currentES = null;
      finishOperation();
    };
  };

  function handleEvent(data) {
    if (data.type === "progress") {
      progMsg.textContent = `${data.message} — صفحه ${data.page}/${data.total}`;
      progPct.textContent = `${data.percent}%`;
      progBar.style.width = `${data.percent}%`;
      refreshHealthUI(); // آپدیت لحظه‌ای آمار
    } else if (data.type === "chunk") {
      appendToLog(data.text);
    } else if (data.type === "done") {
      flushLog();
      progMsg.textContent = `✅ تمام شد — ${data.output}`;
      progBar.style.width = "100%";
      progPct.textContent = "100%";
      toast("عملیات با موفقیت انجام شد", "ok");
      currentES?.close();
      currentES = null;
      finishOperation();
      refreshHealthUI();
    } else if (data.type === "error") {
      flushLog();
      toast(data.message || "خطا", "error");
      progMsg.textContent = "❌ " + (data.message || "خطا");
      currentES?.close();
      currentES = null;
      finishOperation();
    }
  }

  function finishOperation() {
    btnOcr.disabled = false;
    btnTranslate.disabled = false;
    btnStop.classList.add("hidden");
    refreshHealthUI();
  }

  if (btnOcr) {
    btnOcr.addEventListener("click", () => {
      // چک کردن اینکه آیا قبلاً OCR انجام شده است یا خیر
      const ocrCountText = document.getElementById("stat-ocr").textContent;
      const ocrCount = parseInt(ocrCountText, 10) || 0;
      
      if (ocrCount > 0) {
        if (!confirm(`شما قبلاً ${ocrCount} صفحه را OCR کرده‌اید.\nآیا می‌خواهید فرآیند را برای صفحات باقی‌مانده ادامه دهید؟\n\n(برای شروع از اول، ابتدا فایل OCR را پاک کنید)`)) {
          return; // اگر کاربر لغو کرد، کاری نکن
        }
      }
      startOperation("/api/ocr/stream");
    });
  }

  // ==========================================
  // کد جدید دکمه پاک کردن OCR را اینجا قرار دهید
  // ==========================================
  const btnResetOcr = document.getElementById("btn-reset-ocr");
  if (btnResetOcr) {
    btnResetOcr.addEventListener("click", async () => {
      if (!confirm("آیا مطمئن هستید؟ تمام داده‌های OCR و تصاویر استخراج‌شده پاک می‌شوند!")) return;
      try {
        const r = await fetch("/api/ocr/reset", { method: "POST" });
        if (!r.ok) throw new Error("خطا در پاک کردن");
        toast("داده‌های OCR پاک شدند", "ok");
        refreshHealthUI();
      } catch (e) { toast(e.message, "error"); }
    });
  }
  // ==========================================

  if (btnTranslate) btnTranslate.addEventListener("click", () => {
    const engine = document.querySelector('input[name="engine"]:checked')?.value || "ollama";
    startOperation(`/api/translate/stream?engine=${engine}`);
  });

  if (btnTranslate) btnTranslate.addEventListener("click", () => {
    const engine = document.querySelector('input[name="engine"]:checked')?.value || "ollama";
    startOperation(`/api/translate/stream?engine=${engine}`);
  });

  if (btnStop) btnStop.addEventListener("click", async () => {
    if (!confirm("آیا از توقف عملیات مطمئن هستید؟")) return;
    btnStop.disabled = true;
    try {
      await fetch("/api/task/stop", { method: "POST" });
      if (currentES) { currentES.close(); currentES = null; }
      finishOperation();
    } catch (e) {} finally { btnStop.disabled = false; }
  });

  if (btnReset) btnReset.addEventListener("click", resetCheckpoint);

  if (btnTest) btnTest.addEventListener("click", async () => {
    const engine = document.querySelector('input[name="engine"]:checked')?.value || "ollama";
    btnTest.disabled = true; btnTest.textContent = "در حال تست...";
    try {
      const r = await fetch("/api/test-model", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ engine, model: "translate" }) });
      const data = await r.json();
      if (!r.ok) throw new Error(data.detail || "خطا");
      toast(`پاسخ در ${data.elapsed_seconds} ثانیه — ${data.result.slice(0, 60)}…`, "ok", 6000);
    } catch (e) { toast(`تست ناموفق: ${e}`, "error"); } finally { btnTest.disabled = false; btnTest.textContent = "🧪 تست مدل"; }
  });
}


/* =========================================================
   OCR Editor page (Three-Column Layout)
   ========================================================= */
if (document.body.dataset.page === "ocr") {
  const ta = document.getElementById("ocr-textarea");
  const preview = document.getElementById("ocr-preview");
  const warnBox = document.getElementById("empty-warning");
  
  const imgContainer = document.getElementById("img-container");
  const noImageMsg = document.getElementById("no-image-msg");
  const mainImage = document.getElementById("main-image");
  const bboxOverlay = document.getElementById("bbox-overlay");
  const vPrev = document.getElementById("v-prev");
  const vNext = document.getElementById("v-next");
  const vPageSelect = document.getElementById("v-page-select");

  let currentPages = [];
  let currentPageIndex = 0;
  let currentPageData = null;
  let renderTimer = null;

  function schedulePreview() {
    if (renderTimer) clearTimeout(renderTimer);
    renderTimer = setTimeout(() => {
      if (window.renderMarkdownPreview && preview) {
        if (ta.value.length > 1000000) {
            preview.innerHTML = "<p style='color:#d97706;text-align:center;padding:20px;'>متن بسیار طولانی است.</p>";
            return;
        }
        window.renderMarkdownPreview(ta.value, preview);
      }
    }, 300);
  }

  async function loadFile() {
    ta.value = "در حال بارگذاری...";
    try {
      const r = await fetch("/api/ocr-file");
      if (!r.ok) throw new Error("API error");
      const data = await r.json();
      ta.value = data.content || "";
      schedulePreview();
      if (data.empty_pages && data.empty_pages.length) {
        if(warnBox) { warnBox.classList.remove("hidden"); warnBox.textContent = `⚠️ صفحات خالی: ${data.empty_pages.join("، ")}`; }
      } else {
        if(warnBox) warnBox.classList.add("hidden");
      }
    } catch (e) { 
      ta.value = "خطا در بارگذاری فایل. (احتمالاً فایل OCR وجود ندارد)";
      console.error(e);
    }
  }

  async function loadVisualPages() {
    try {
      const r = await fetch("/api/structured/pages");
      if (!r.ok) throw new Error("API error");
      currentPages = await r.json();
      
      if (currentPages && currentPages.length > 0) {
        if(imgContainer) imgContainer.style.display = "block";
        if(noImageMsg) noImageMsg.style.display = "none";
        
        // --- پر کردن منوی کشویی ---
        if(vPageSelect) {
            vPageSelect.innerHTML = "";
            currentPages.forEach((pNum, index) => {
                const opt = document.createElement("option");
                opt.value = index; // ذخیره ایندکس آرایه
                opt.textContent = `صفحه ${pNum}`;
                vPageSelect.appendChild(opt);
            });
            vPageSelect.value = "0";
        }

        currentPageIndex = 0;
        await loadPageData(currentPages[0]);
      } else {
        if(imgContainer) imgContainer.style.display = "none";
        if(noImageMsg) noImageMsg.style.display = "block";
        if(vPageSelect) vPageSelect.innerHTML = "<option>-</option>";
        if(vPrev) vPrev.disabled = true;
        if(vNext) vNext.disabled = true;
      }
    } catch (e) { 
      console.error("Visual load error:", e);
      if(noImageMsg) {
        noImageMsg.style.display = "block";
        noImageMsg.innerHTML = "خطا در ارتباط با سرور برای دریافت تصاویر.";
      }
    }
  }

  async function loadPageData(pageNum) {
    try {
      const r = await fetch(`/api/structured/page/${pageNum}`);
      if (!r.ok) throw new Error("Page not found");
      currentPageData = await r.json();
      
      if(vPageSelect) vPageSelect.value = currentPageIndex
      if(mainImage) mainImage.src = `/api/structured/page/${pageNum}/image?t=${Date.now()}`;
      
      if(bboxOverlay) bboxOverlay.innerHTML = "";
      if (currentPageData && currentPageData.elements && bboxOverlay) {
        currentPageData.elements.forEach((el, index) => {
          if (el.bbox) {
            const [x1, y1, x2, y2] = el.bbox;
            const box = document.createElement("div");
            box.style.cssText = `position:absolute; left:${x1*100}%; top:${y1*100}%; width:${(x2-x1)*100}%; height:${(y2-y1)*100}%; border:1px dashed rgba(37,99,235,0.4); background: rgba(37,99,235,0.05); pointer-events:none; box-sizing:border-box;`;
            bboxOverlay.appendChild(box);
          }
        });
      }

      if(vPrev) vPrev.disabled = currentPageIndex === 0;
      if(vNext) vNext.disabled = currentPageIndex === currentPages.length - 1;
    } catch (e) { console.error(e); }
  }

  // --- دکمه قبلی ---
  if (vPrev) vPrev.addEventListener("click", () => { 
    if(currentPageIndex > 0) { 
      currentPageIndex--; 
      loadPageData(currentPages[currentPageIndex]); 
    } 
  });

  // --- دکمه بعدی ---
  if (vNext) vNext.addEventListener("click", () => { 
    if(currentPageIndex < currentPages.length - 1) { 
      currentPageIndex++; 
      loadPageData(currentPages[currentPageIndex]); 
    } 
  });

  // --- (کد جدید) رویداد تغییر در منوی کشویی انتخاب صفحه ---
  if (vPageSelect) {
    vPageSelect.addEventListener("change", (e) => {
      const newIndex = parseInt(e.target.value, 10);
      if (!isNaN(newIndex) && currentPages[newIndex]) {
        currentPageIndex = newIndex;
        loadPageData(currentPages[currentPageIndex]);
      }
    });
  }
  
  const btnReload = document.getElementById("btn-reload");
  if (btnReload) btnReload.addEventListener("click", () => { loadFile(); loadVisualPages(); });
  
  const btnSave = document.getElementById("btn-save");
  if (btnSave) btnSave.addEventListener("click", async () => {
    try {
      await fetch("/api/ocr-file", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ content: ta.value }) });
      toast("فایل متنی ذخیره شد", "ok");
    } catch { toast("ذخیره ناموفق", "error"); }
  });

  const btnFix = document.getElementById("btn-fix-math");
  if (btnFix) btnFix.addEventListener("click", async () => {
    if (!confirm("فایل OCR برای استانداردسازی فرمول‌ها اصلاح شود؟")) return;
    await fixMathFiles(["ocr"], { onDone: loadFile });
  });

  if (ta) ta.addEventListener("input", schedulePreview);

  loadFile();
  loadVisualPages();
}


/* =========================================================
   Translation View page (view)
   ========================================================= */
if (document.body.dataset.page === "view") {
  let pages = [];
  let idx = 0;

  const sel = document.getElementById("page-select");
  const orig = document.getElementById("original-text");
  const trans = document.getElementById("translated-text");
  const prev = document.getElementById("prev-page");
  const next = document.getElementById("next-page");
  const status = document.getElementById("page-status");
  const btnFixTrans = document.getElementById("btn-fix-math-trans");

  function render() {
    if (!pages.length) {
      orig.innerHTML = "—";
      trans.innerHTML = "(فایل ترجمه‌ای موجود نیست)";
      status.textContent = "";
      prev.disabled = next.disabled = true;
      return;
    }
    const p = pages[idx];
    
    if (window.renderMarkdownPreview) {
        window.renderMarkdownPreview(p.original || "—", orig);
        window.renderMarkdownPreview(p.translated || "(ترجمه نشده)", trans);
    } else {
        orig.textContent = p.original || "—";
        trans.textContent = p.translated || "(ترجمه نشده)";
    }
    
    sel.value = idx;
    prev.disabled = idx === 0;
    next.disabled = idx === pages.length - 1;

    if (p.failed) { status.className = "badge badge-fail"; status.textContent = "❌ خطا"; }
    else if (p.empty) { status.className = "badge badge-warn"; status.textContent = "⚠️ خالی"; }
    else if (!p.translated) { status.className = "badge badge-warn"; status.textContent = "مترجم نشده"; }
    else { status.className = "badge badge-ok"; status.textContent = "✅"; }
  }

  async function load() {
    try {
      const r = await fetch("/api/translation");
      pages = await r.json();
      sel.innerHTML = "";
      pages.forEach((p, i) => {
        const opt = document.createElement("option");
        opt.value = i;
        opt.textContent = `صفحه ${p.page}`;
        sel.appendChild(opt);
      });
      idx = 0;
      render();
    } catch (e) { toast("خطا در بارگذاری ترجمه", "error"); }
  }

  sel.addEventListener("change", () => { idx = parseInt(sel.value, 10) || 0; render(); });
  prev.addEventListener("click", () => { if (idx > 0) { idx--; render(); } });
  next.addEventListener("click", () => { if (idx < pages.length - 1) { idx++; render(); } });

  if (btnFixTrans) {
    btnFixTrans.addEventListener("click", async () => {
      if (!confirm("فایل ترجمه برای استانداردسازی فرمول‌ها اصلاح شود؟")) return;
      await fixMathFiles(["translation"], { onDone: load });
    });
  }
  load();
}


/* =========================================================
   Config Editor page (config)
   ========================================================= */
if (document.body.dataset.page === "config") {
  const form = document.getElementById("config-form");
  const raw = document.getElementById("config-raw");
  const warnBox = document.getElementById("config-warning");

  const FIELDS = ["book_title", "book_topic", "source_language", "target_language", "ocr_model", "translate_model", "backup_model"];

  async function loadConfig() {
    try {
      const r = await fetch("/api/config");
      const data = await r.json();
      for (const f of FIELDS) if (form[f]) form[f].value = data[f] || "";
      if (form.deepseek_api_key) form.deepseek_api_key.value = "";
      warnBox.classList.add("hidden");
    } catch (e) { toast("خطا در بارگذاری تنظیمات", "error"); }
  }

  async function loadRaw() {
    try {
      const r = await fetch("/api/config/raw");
      if (!r.ok) throw new Error();
      const data = await r.json();
      raw.value = data.content || "";
    } catch (e) { raw.value = "# خطا در بارگذاری"; }
  }

  document.getElementById("btn-save-config").addEventListener("click", async () => {
    const payload = {};
    for (const f of FIELDS) payload[f] = form[f].value;
    if (form.deepseek_api_key.value.trim()) payload.deepseek_api_key = form.deepseek_api_key.value.trim();

    const btn = document.getElementById("btn-save-config");
    btn.disabled = true;
    try {
      const r = await fetch("/api/config/save", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(payload) });
      const data = await r.json();
      if (!r.ok) throw new Error(data.detail || "خطا");
      toast(data.message, "ok", 5000);
      await loadConfig(); await loadRaw();
    } catch (e) { toast(`خطا: ${e.message || e}`, "error"); } finally { btn.disabled = false; }
  });

  document.getElementById("btn-reset-form").addEventListener("click", loadConfig);
  document.getElementById("btn-toggle-key").addEventListener("click", () => {
    const f = form.deepseek_api_key; f.type = f.type === "password" ? "text" : "password";
  });

  document.getElementById("btn-raw-reload").addEventListener("click", loadRaw);
  document.getElementById("btn-raw-save").addEventListener("click", async () => {
    const btn = document.getElementById("btn-raw-save");
    btn.disabled = true;
    try {
      const r = await fetch("/api/config/raw", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ content: raw.value }) });
      if (!r.ok) throw new Error((await r.json()).detail || "خطا");
      toast("فایل خام ذخیره شد", "ok");
      await loadConfig();
    } catch (e) { toast(`خطا: ${e.message || e}`, "error"); } finally { btn.disabled = false; }
  });

  loadConfig(); loadRaw();
}



/* =========================================================
   Book Builder (Exporters) page
   ========================================================= */
if (document.body.dataset.page === "book_builder") {
  const btnsExport = document.querySelectorAll(".btn-export");
  const progWrap = document.getElementById("export-progress-wrap");
  const progMsg = document.getElementById("export-progress-message");
  const progPct = document.getElementById("export-progress-percent");
  const progBar = document.getElementById("export-progress-bar");
  let currentExportES = null;

  btnsExport.forEach(btn => {
    btn.addEventListener("click", () => {
      const format = btn.dataset.format;
      
      if (currentExportES) { currentExportES.close(); }
      
      // غیرفعال کردن تمام دکمه‌ها
      btnsExport.forEach(b => b.disabled = true);
      
      progWrap.classList.remove("hidden");
      progBar.style.width = "0%";
      progPct.textContent = "0%";
      progMsg.textContent = `شروع تولید ${format.toUpperCase()}...`;

      currentExportES = new EventSource(`/api/export/stream?format=${format}`);
      
      currentExportES.onmessage = (e) => {
        let data;
        try { data = JSON.parse(e.data); } catch { return; }
        
        if (data.type === "progress") {
          progMsg.textContent = data.message;
          progPct.textContent = `${data.percent}%`;
          progBar.style.width = `${data.percent}%`;
        } else if (data.type === "done") {
          progMsg.textContent = "✅ فایل شما با موفقیت ساخته شد!";
          progBar.style.width = "100%";
          progPct.textContent = "100%";
          toast("عملیات با موفقیت انجام شد. دانلود آغاز می‌شود...", "ok");
          
          // شروع خودکار دانلود
          window.location.href = data.output;
          
          currentExportES.close();
          btnsExport.forEach(b => b.disabled = false);
          setTimeout(() => progWrap.classList.add("hidden"), 3000);
        } else if (data.type === "error") {
          toast(data.message || "خطا در تولید فایل", "error");
          progMsg.textContent = "❌ " + data.message;
          currentExportES.close();
          btnsExport.forEach(b => b.disabled = false);
        }
      };
      
      currentExportES.onerror = () => {
        currentExportES.close();
        btnsExport.forEach(b => b.disabled = false);
      };
    });
  });
}
