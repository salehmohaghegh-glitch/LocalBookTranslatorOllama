"""
DOCX Exporter via Pandoc + python-docx post-processing.

Fixes:
  1. Rewrites relative `assets/...` image paths to absolute paths wrapped in <...>
     so Pandoc can embed them (path contains space: "Windows 11").
  2. Sanitizes broken LaTeX (Persian attached to commands, \\intop, etc.).
  3. Post-processes DOCX: sets Vazirmatn font (including w:cs complex-script),
     RTL paragraphs (w:bidi), RTL runs (w:rtl), and RTL tables (w:bidiVisual).
"""
import os
import re
import shutil
import subprocess
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

from config import OUTPUT_DIR

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
PERSIAN_RANGE = r"\u0600-\u06FF\u0750-\u077F\uFB50-\uFDFF\uFE70-\uFEFF"


def _find_pandoc() -> str:
    env_path = os.environ.get("PYPANDOC_PANDOC")
    if env_path and Path(env_path).exists():
        return env_path
    local = PROJECT_ROOT / "bin" / "pandoc.exe"
    if local.exists():
        return str(local)
    which = shutil.which("pandoc")
    if which:
        return which
    raise RuntimeError("Pandoc پیدا نشد. لطفاً install_offline.bat را اجرا کنید.")


def _sanitize_math_for_pandoc(md: str) -> str:
    # \intop → \int
    md = md.replace(r"\intop", r"\int")

    # \mathrmط → \text{ط}
    md = re.sub(
        rf"\\mathrm([{PERSIAN_RANGE}]+)",
        lambda m: f"\\text{{{m.group(1)}}}",
        md,
    )

    # \command + Persian → \command \text{Persian}
    md = re.sub(
        rf"(\\(?:[a-zA-Z]+))([{PERSIAN_RANGE}]+)",
        lambda m: f"{m.group(1)} \\text{{{m.group(2)}}}",
        md,
    )

    # \PersianWord → \text{PersianWord}
    md = re.sub(
        rf"\\[{PERSIAN_RANGE}]+",
        lambda m: f"\\text{{{m.group(0)[1:]}}}",
        md,
    )

    return md


IMG_RE = re.compile(r'(!\[[^\]]*\]\()\s*(assets/[^)\s]+)\s*(\))')


def _absolutize_assets(md: str, base_dir: Path) -> str:
    """Replace relative assets/... paths with absolute <C:/.../assets/...>."""
    def repl(m):
        prefix, rel, suffix = m.group(1), m.group(2), m.group(3)
        p = (base_dir / rel).resolve()
        if not p.exists():
            return m.group(0)
        # Angle brackets allow spaces in the path (e.g. "Windows 11")
        return f"{prefix}<{p.as_posix()}>{suffix}"
    return IMG_RE.sub(repl, md)


def _set_rfonts(rpr, font_name: str):
    rfonts = rpr.get_or_add_rFonts()
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(attr), font_name)


def _fix_run(run, font_name: str):
    rpr = run._element.get_or_add_rPr()
    _set_rfonts(rpr, font_name)
    if rpr.find(qn("w:rtl")) is None:
        rpr.append(OxmlElement("w:rtl"))
    if rpr.find(qn("w:szCs")) is None:
        sz = OxmlElement("w:szCs")
        sz.set(qn("w:val"), "24")  # 12pt
        rpr.append(sz)


def _apply_persian_style(docx_path: Path, font_name: str = "Vazirmatn"):
    doc = Document(str(docx_path))

    # Base style "Normal"
    try:
        normal = doc.styles["Normal"]
        normal.font.name = font_name
        rpr = normal.element.get_or_add_rPr()
        _set_rfonts(rpr, font_name)
        ppr = normal.element.get_or_add_pPr()
        if ppr.find(qn("w:bidi")) is None:
            ppr.append(OxmlElement("w:bidi"))
    except Exception:
        pass

    def fix_container(container):
        # Paragraphs
        for p in container.paragraphs:
            has_math = bool(p._p.findall(".//" + qn("m:oMath")))
            ppr = p._p.get_or_add_pPr()
            if has_math:
                # Keep display equations centered & LTR-friendly
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            else:
                if ppr.find(qn("w:bidi")) is None:
                    ppr.append(OxmlElement("w:bidi"))
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            for run in p.runs:
                _fix_run(run, font_name)

        # Tables
        for table in container.tables:
            tblPr = table._tbl.tblPr
            if tblPr.find(qn("w:bidiVisual")) is None:
                tblPr.append(OxmlElement("w:bidiVisual"))
            for row in table.rows:
                for cell in row.cells:
                    fix_container(cell)

    fix_container(doc)
    doc.save(str(docx_path))


def export_to_docx(md_content: str, output_file: Path):
    """
    تبدیل مارک‌داون به DOCX با Pandoc و اعمال فونت وزیرمتن + RTL.
    """
    pandoc = _find_pandoc()
    output_file = Path(output_file).resolve()
    base_dir = Path(OUTPUT_DIR).resolve()
    base_dir.mkdir(parents=True, exist_ok=True)

    # 1. Sanitize broken LaTeX
    md = _sanitize_math_for_pandoc(md_content)

    # 2. Make image paths absolute so Pandoc can fetch them
    md = _absolutize_assets(md, base_dir)

    # 3. Write temp md inside OUTPUT_DIR
    tmp_md = base_dir / "_docx_temp.md"
    tmp_md.write_text(md, encoding="utf-8")

    cmd = [
        pandoc,
        str(tmp_md),
        "-f", "markdown+tex_math_dollars+tex_math_single_backslash",
        "-t", "docx",
        "-o", str(output_file),
        f"--resource-path={base_dir}",
        "--metadata", "lang=fa",
    ]

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            cwd=str(base_dir),
        )
    except FileNotFoundError as e:
        raise RuntimeError(f"خطا در اجرای Pandoc: {e}")
    finally:
        try:
            tmp_md.unlink(missing_ok=True)
        except Exception:
            pass

    if result.returncode != 0:
        err = (result.stderr or result.stdout or "خطای ناشناخته").strip()
        if "permission denied" in err.lower():
            raise RuntimeError(
                "فایل DOCX در برنامه دیگری (مثل Microsoft Word) باز است. "
                "لطفاً آن را ببندید و دوباره تلاش کنید."
            )
        raise RuntimeError(f"خطا در تولید DOCX با Pandoc:\n{err[:800]}")

    if not output_file.exists():
        raise RuntimeError("Pandoc اجرا شد اما فایل DOCX تولید نشد.")

    # 4. Apply Vazirmatn font + RTL layout
    try:
        _apply_persian_style(output_file, font_name="Vazirmatn")
    except Exception as e:
        # Do not fail the export if post-processing fails; just warn
        print(f"⚠️ هشدار در اعمال فونت/راست‌چین روی DOCX: {e}")

    return output_file