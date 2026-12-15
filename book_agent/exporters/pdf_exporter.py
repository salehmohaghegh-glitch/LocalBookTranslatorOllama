"""
PDF Exporter using headless Edge/Chrome (Chromium engine, same as Obsidian).
Fixes:
- Adds <base href> so relative assets/... images resolve.
- Sets A4 @page via CSS; passes --no-pdf-header-footer.
- Waits for KaTeX via --virtual-time-budget.
"""
import shutil
import subprocess
from pathlib import Path

from .utils import get_html_template

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent


def _find_browser() -> str:
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]
    for p in candidates:
        if Path(p).exists():
            return p
    for name in ("chrome", "msedge", "chromium"):
        which = shutil.which(name)
        if which:
            return which
    raise RuntimeError("مرورگر Chrome یا Edge پیدا نشد.")


def export_to_pdf(md_content: str, title: str, static_dir: Path, output_file: Path, base_url: Path):
    browser = _find_browser()
    base_url = Path(base_url).resolve()
    output_file = Path(output_file).resolve()

    html = get_html_template(md_content, title, static_dir, standalone=True)

    # Inject <base> so src="assets/..." resolves to file:///.../output/assets/...
    base_href = base_url.as_uri().rstrip("/") + "/"
    if "<head>" in html:
        html = html.replace("<head>", f'<head>\n    <base href="{base_href}">', 1)
    else:
        html = f'<base href="{base_href}">\n' + html

    tmp_html = base_url / "_pdf_temp.html"
    tmp_html.write_text(html, encoding="utf-8")

    cmd = [
        browser,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--no-pdf-header-footer",
        "--run-all-compositor-stages-before-draw",
        "--window-size=1240,1754",
        f"--print-to-pdf={output_file}",
        "--virtual-time-budget=30000",
        tmp_html.as_uri(),
    ]

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=180,
        )
    except subprocess.TimeoutExpired:
        raise RuntimeError("تولید PDF بیش از ۳ دقیقه طول کشید.")
    except FileNotFoundError as e:
        raise RuntimeError(f"خطا در اجرای مرورگر: {e}")
    finally:
        try:
            tmp_html.unlink(missing_ok=True)
        except Exception:
            pass

    if not output_file.exists() or output_file.stat().st_size < 1000:
        err = (result.stderr or result.stdout or "").strip()
        raise RuntimeError(f"PDF تولید نشد.\nخروجی مرورگر:\n{err[:800]}")

    return output_file
    return output_file