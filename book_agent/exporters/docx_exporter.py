"""
DOCX Exporter via Pandoc — preserves OMML editability in Word.

Fixes:
  1. Collapse runs of $$$$ (e.g. $$$$$$) into $$, strip empty math blocks.
  2. Robust $...$ / $$...$$ → \(...\) / \[...\] conversion.
  3. Sanitize LaTeX for Pandoc texmath: \mathbfT → \mathbf{T},
     \text{ASCII} → \mathrm{ASCII}, \top → ^T, Persian digits → ASCII.
  4. Convert <table>pipe text</table> into proper Markdown tables.
  5. Font/RTL fix: Persian font only on w:cs; Tahoma/Cambria Math on
     ascii/hAnsi; w:rtl ONLY on pure-Persian runs (no raw TeX mixed).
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
PERSIAN_RE = re.compile(rf"[{PERSIAN_RANGE}]")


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


def _normalize_persian_digits(s: str) -> str:
    return s.translate(str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789"))


def _sanitize_latex(expr: str) -> str:
    """Make LaTeX friendlier to Pandoc's texmath so it produces OMML."""
    expr = _normalize_persian_digits(expr)
    expr = expr.replace(r"\intop", r"\int")
    # \mathbfT → \mathbf{T}
    expr = re.sub(r'\\(mathbf|mathrm|mathit|mathcal|mathbb|text)([A-Za-z])', r'\\\1{\2}', expr)
    # \text{ASCII} → \mathrm{ASCII} (texmath handles \mathrm reliably)
    expr = re.sub(r'\\text\{([A-Za-z0-9_\-\.\/ ]+)\}', r'\\mathrm{\1}', expr)
    # \top → ^T
    expr = expr.replace(r'\top', '^T')
    # Fix Persian attached to commands
    expr = re.sub(rf"\\mathrm([{PERSIAN_RANGE}]+)", lambda m: f"\\text{{{m.group(1)}}}", expr)
    expr = re.sub(rf"(\\(?:[a-zA-Z]+))([{PERSIAN_RANGE}]+)", lambda m: f"{m.group(1)} \\text{{{m.group(2)}}}", expr)
    expr = re.sub(rf"\\[{PERSIAN_RANGE}]+", lambda m: f"\\text{{{m.group(0)[1:]}}}", expr)
    return expr.strip()


def _normalize_math_delimiters(md: str) -> str:
    """Collapse multiple $, strip empty math, convert $→\( \) reliably."""
    # 1) Collapse 3+ dollar signs into exactly two
    md = re.sub(r'\${3,}', '$$', md)
    # 2) Remove empty math blocks $$ $$ or $ $
    md = re.sub(r'\$\$\s*\$\$', '', md)
    md = re.sub(r'(?<!\$)\$(?!\$)\s*(?<!\$)\$(?!\$)', '', md)

    # 3) Protect escaped dollar signs
    SENTINEL = "@@DOLLAR@@"
    md = md.replace(r"\$", SENTINEL)

    # 4) Display math: $$...$$ → \[...\]
    def repl_display(m):
        inner = _sanitize_latex(m.group(1))
        return f"\\[{inner}\\]"

    md = re.sub(r'\$\$(.+?)\$\$', repl_display, md, flags=re.DOTALL)

    # 5) Inline math: $...$ → \(...\)
    def repl_inline(m):
        inner = _sanitize_latex(m.group(1))
        return f"\\({inner}\\)"

    md = re.sub(r'(?<!\\)\$(?!\$)([^\$\n]+?)(?<!\\)\$', repl_inline, md)

    md = md.replace(SENTINEL, r"\$")
    return md


def _convert_html_pipe_tables(md: str) -> str:
    """Convert <table>pipe|separated|text</table> to Markdown tables."""
    def repl(m):
        inner = m.group(1).strip()
        lines = [ln.strip() for ln in inner.splitlines() if ln.strip()]
        if len(lines) < 2:
            return inner
        rows = []
        for ln in lines:
            cells = [c.strip() for c in ln.split('|')]
            if cells and cells[0] == '':
                cells = cells[1:]
            if cells and cells[-1] == '':
                cells = cells[:-1]
            rows.append(cells)
        if not rows or max(len(r) for r in rows) < 2:
            return inner
        ncol = max(len(r) for r in rows)
        rows = [r + [''] * (ncol - len(r)) for r in rows]
        out = [
            "| " + " | ".join(rows[0]) + " |",
            "|" + "|".join(["---"] * ncol) + "|",
        ]
        for r in rows[1:]:
            out.append("| " + " | ".join(r) + " |")
        return "\n".join(out) + "\n"

    return re.sub(r'<table>\s*(.*?)\s*</table>', repl, md, flags=re.DOTALL | re.IGNORECASE)


IMG_RE = re.compile(r'(!\[[^\]]*\]\()\s*(assets/[^)\s]+)\s*(\))')


def _absolutize_assets(md: str, base_dir: Path) -> str:
    def repl(m):
        prefix, rel, suffix = m.group(1), m.group(2), m.group(3)
        p = (base_dir / rel).resolve()
        if not p.exists():
            return m.group(0)
        return f"{prefix}<{p.as_posix()}>{suffix}"
    return IMG_RE.sub(repl, md)


def _set_fonts(rpr, cs_font="Vazirmatn", latin_font="Tahoma"):
    rfonts = rpr.get_or_add_rFonts()
    rfonts.set(qn("w:cs"), cs_font)
    rfonts.set(qn("w:ascii"), latin_font)
    rfonts.set(qn("w:hAnsi"), latin_font)
    rfonts.set(qn("w:eastAsia"), latin_font)


RAW_TEX_RE = re.compile(r'\\[a-zA-Z]+|\$|\^|_|\{|\}')


def _fix_run(run):
    text = run.text or ""
    rpr = run._element.get_or_add_rPr()

    is_math_run = bool(run._element.findall(".//" + qn("m:oMath")))
    latin = "Cambria Math" if is_math_run else "Tahoma"
    _set_fonts(rpr, "Vazirmatn", latin)

    is_persian = bool(PERSIAN_RE.search(text))
    has_raw_tex = bool(RAW_TEX_RE.search(text)) and not is_math_run

    # Only set RTL for pure Persian runs; leave raw TeX / mixed math runs LTR
    if is_persian and not has_raw_tex:
        if rpr.find(qn("w:rtl")) is None:
            rpr.append(OxmlElement("w:rtl"))
    else:
        rtl = rpr.find(qn("w:rtl"))
        if rtl is not None:
            rpr.remove(rtl)


def _apply_persian_style(docx_path: Path):
    doc = Document(str(docx_path))

    def fix_container(container):
        for p in container.paragraphs:
            has_display_math = bool(p._p.findall(".//" + qn("m:oMathPara")))
            p_text = "".join(run.text or "" for run in p.runs)
            ppr = p._p.get_or_add_pPr()

            if has_display_math:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                bidi = ppr.find(qn("w:bidi"))
                if bidi is not None:
                    ppr.remove(bidi)
            elif PERSIAN_RE.search(p_text):
                if ppr.find(qn("w:bidi")) is None:
                    ppr.append(OxmlElement("w:bidi"))
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            else:
                bidi = ppr.find(qn("w:bidi"))
                if bidi is not None:
                    ppr.remove(bidi)

            for run in p.runs:
                _fix_run(run)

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
    pandoc = _find_pandoc()
    output_file = Path(output_file).resolve()
    base_dir = Path(OUTPUT_DIR).resolve()
    base_dir.mkdir(parents=True, exist_ok=True)

    # 1) Convert HTML pipe-tables to Markdown tables
    md = _convert_html_pipe_tables(md_content)
    # 2) Normalize math delimiters & sanitize LaTeX
    md = _normalize_math_delimiters(md)
    # 3) Absolutize image paths
    md = _absolutize_assets(md, base_dir)

    tmp_md = base_dir / "_docx_temp.md"
    tmp_md.write_text(md, encoding="utf-8")

    cmd = [
        pandoc, str(tmp_md),
        "-f", "markdown+tex_math_single_backslash+raw_tex",
        "-t", "docx",
        "-o", str(output_file),
        f"--resource-path={base_dir}",
        "--metadata", "lang=fa",
    ]

    try:
        result = subprocess.run(
            cmd, capture_output=True, text=True,
            encoding="utf-8", errors="replace", cwd=str(base_dir),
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
            raise RuntimeError("فایل DOCX در Microsoft Word باز است. آن را ببندید و دوباره تلاش کنید.")
        raise RuntimeError(f"خطا در تولید DOCX:\n{err[:800]}")

    if not output_file.exists():
        raise RuntimeError("Pandoc اجرا شد اما فایل DOCX تولید نشد.")

    try:
        _apply_persian_style(output_file)
    except Exception as e:
        print(f"⚠️ هشدار در اعمال فونت/راست‌چین: {e}")

    return output_file