"""
EPUB Exporter for Book Translator AI
Fixes:
  - TOC titles use ASCII "Pages X-Y" (no tofu/bidi flip in any reader)
  - Removes "nav" from spine so the book opens on actual translated content
  - Post-processes nav.xhtml inside the EPUB zip to inject CSS + dir="rtl"
  - Embeds Vazirmatn font (TTF preferred) and applies RTL to content
  - Converts math to MathML (if latex2mathml) or readable text fallback
"""
import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

import markdown
from ebooklib import epub

from config import OUTPUT_DIR

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
FONT_DIR = PROJECT_ROOT / "web" / "static" / "vendor" / "fonts"

# ---------- Math preprocessing ----------

MATH_RE = re.compile(r'(\$\$[\s\S]*?\$\$|\$(?:[^$\\\n]|\\.)+?\$)')

SIMPLE_REPLACEMENTS = {
    r"$\cdot$": "·",
    r"$\times$": "×",
    r"$\pm$": "±",
    r"$\ldots$": "…",
    r"$\cdots$": "⋯",
    r"$\le$": "≤",
    r"$\ge$": "≥",
    r"$\neq$": "≠",
}

GREEK_MAP = {
    "alpha": "α", "beta": "β", "gamma": "γ", "delta": "δ", "epsilon": "ε",
    "zeta": "ζ", "eta": "η", "theta": "θ", "iota": "ι", "kappa": "κ",
    "lambda": "λ", "mu": "μ", "nu": "ν", "xi": "ξ", "pi": "π", "rho": "ρ",
    "sigma": "σ", "tau": "τ", "upsilon": "υ", "phi": "φ", "chi": "χ",
    "psi": "ψ", "omega": "ω", "Gamma": "Γ", "Delta": "Δ", "Theta": "Θ",
    "Lambda": "Λ", "Xi": "Ξ", "Pi": "Π", "Sigma": "Σ", "Phi": "Φ",
    "Psi": "Ψ", "Omega": "Ω",
}


def _simple_latex_to_text(expr: str) -> str:
    s = expr.strip()
    s = s.replace(r"\cdot", "·").replace(r"\times", "×")
    s = s.replace(r"\pm", "±").replace(r"\mp", "∓")
    s = s.replace(r"\le", "≤").replace(r"\leq", "≤")
    s = s.replace(r"\ge", "≥").replace(r"\geq", "≥")
    s = s.replace(r"\neq", "≠").replace(r"\ne", "≠")
    s = s.replace(r"\approx", "≈").replace(r"\infty", "∞")
    s = s.replace(r"\partial", "∂").replace(r"\int", "∫")
    s = s.replace(r"\sum", "∑").replace(r"\prod", "∏")
    s = s.replace(r"\sqrt", "√")

    for name, sym in GREEK_MAP.items():
        s = re.sub(rf"\\{name}\b", sym, s)

    s = re.sub(r"\\frac\s*\{([^{}]*)\}\s*\{([^{}]*)\}", r"(\1)/(\2)", s)
    s = re.sub(r"\\(?:mathrm|text|mathbf|mathit|operatorname)\{([^{}]*)\}", r"\1", s)

    s = s.replace("\\quad", " ").replace("\\qquad", " ")
    s = s.replace("\\,", " ").replace("\\;", " ")
    s = s.replace("\\!", "").replace("\\:", " ")

    s = s.replace("{", "").replace("}", "")
    s = re.sub(r"\\([a-zA-Z]+)(?=[\u0600-\u06FF])", r"\1 ", s)
    s = re.sub(r"\\([a-zA-Z]+)", r"\1", s)
    return re.sub(r"\s+", " ", s).strip()


def _math_to_html(expr: str, display: bool) -> str:
    try:
        from latex2mathml.converter import convert as latex_to_mathml
        mathml = latex_to_mathml(expr)
        mathml = re.sub(r'display="[^"]*"', "", mathml)
        disp = 'display="block"' if display else 'display="inline"'
        mathml = mathml.replace("<math ", f"<math {disp} ", 1)
        cls = "math-block" if display else "math-inline"
        return f'<span class="{cls}">{mathml}</span>'
    except Exception:
        text = _simple_latex_to_text(expr)
        cls = "math-block" if display else "math-inline"
        return f'<span class="{cls}" dir="ltr">{text}</span>'


def _preprocess_markdown(md: str) -> str:
    for k, v in SIMPLE_REPLACEMENTS.items():
        md = md.replace(k, v)

    def repl(m):
        token = m.group(0)
        display = token.startswith("$$")
        expr = token[2:-2] if display else token[1:-1]
        return _math_to_html(expr, display)

    md = MATH_RE.sub(repl, md)
    md = re.sub(r"(\\(?:[a-zA-Z]+))([\u0600-\u06FF]+)", r"\1 \2", md)
    return md


# ---------- CSS ----------

def _build_css(font_filename: str = None, font_format: str = "truetype") -> str:
    font_face = ""
    if font_filename:
        font_face = f"""
@font-face {{
    font-family: 'Vazirmatn';
    src: url('../fonts/{font_filename}') format('{font_format}');
    font-weight: normal;
    font-style: normal;
}}
"""
    return f"""{font_face}
html, body {{
    direction: rtl !important;
    text-align: right !important;
    font-family: 'Vazirmatn', 'Tahoma', 'Arial', sans-serif !important;
    line-height: 1.85;
    margin: 0;
    padding: 0;
}}
body {{ padding: 1em 1.2em; }}
h1, h2, h3, h4, h5, h6, p, li, td, th, blockquote, div {{
    direction: rtl;
    text-align: right;
}}
h1, h2, h3, h4, h5, h6 {{
    line-height: 1.35;
    margin-top: 1.2em;
    margin-bottom: 0.5em;
    page-break-after: avoid;
}}
img, svg {{
    max-width: 100% !important;
    height: auto !important;
    display: block;
    margin: 0.8em auto;
}}
table {{ border-collapse: collapse; width: 100%; margin: 1em 0; }}
th, td {{ border: 1px solid #bbb; padding: 6px 8px; text-align: right; }}
th {{ background-color: #f2f2f2; }}
pre, code {{
    direction: ltr !important;
    text-align: left !important;
    unicode-bidi: isolate;
    font-family: ui-monospace, 'Consolas', monospace;
    white-space: pre-wrap;
    word-break: break-word;
}}
blockquote {{
    border-right: 4px solid #ccc;
    margin: 1em 0;
    padding: 0.2em 1em 0.2em 0;
    color: #555;
}}
ul, ol {{ padding-right: 1.6em; padding-left: 0; }}
.math-inline, .math-block, math {{
    direction: ltr !important;
    unicode-bidi: isolate;
}}
.math-inline {{ display: inline-block; }}
.math-block {{
    display: block;
    text-align: center;
    margin: 1em 0;
    overflow-x: auto;
}}
"""


def _split_into_pages(md: str):
    parts = re.split(r'(?m)^(# Page \d+\s*\n)', md)
    pages = []
    for i in range(1, len(parts), 2):
        header = parts[i].strip()
        body = parts[i + 1].strip() if i + 1 < len(parts) else ""
        m = re.search(r"# Page (\d+)", header)
        page_num = int(m.group(1)) if m else len(pages) + 1
        pages.append((page_num, body))
    if not pages:
        pages = [(1, md.strip())]
    return pages


# ---------- Post-process nav.xhtml inside the EPUB zip ----------

def _postprocess_nav(epub_file: Path):
    """
    Inject CSS link + dir="rtl" + lang="fa" into nav.xhtml so TOC renders
    with Vazirmatn when opened by an e-reader.
    """
    epub_file = Path(epub_file)
    tmp_file = epub_file.with_suffix(".tmp.epub")

    with zipfile.ZipFile(epub_file, "r") as zin, \
         zipfile.ZipFile(tmp_file, "w", zipfile.ZIP_DEFLATED) as zout:

        names = zin.namelist()
        nav_name = next((n for n in names if n.lower().endswith("nav.xhtml")), None)
        css_name = next((n for n in names if n.lower().endswith("style/main.css")), None)

        if not nav_name:
            # Nothing to patch; just copy everything
            for item in zin.infolist():
                zout.writestr(item, zin.read(item.filename))
            tmp_file.replace(epub_file)
            return

        nav_dir = "/".join(nav_name.split("/")[:-1])
        if css_name:
            css_parts = css_name.split("/")
            if nav_dir:
                nav_parts = nav_dir.split("/")
                # compute relative path from nav_dir to css_name
                common = 0
                for a, b in zip(nav_parts, css_parts):
                    if a == b:
                        common += 1
                    else:
                        break
                up = len(nav_parts) - common
                rel_parts = [".."] * up + css_parts[common:]
                rel_css = "/".join(rel_parts) if rel_parts else css_parts[-1]
            else:
                rel_css = css_name
        else:
            rel_css = None

        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == nav_name:
                text = data.decode("utf-8", errors="replace")

                # Ensure <html ... dir="rtl" lang="fa">
                if "<html" in text:
                    if 'dir="rtl"' not in text[:400]:
                        text = re.sub(r"<html\b", '<html dir="rtl" lang="fa" xml:lang="fa"', text, count=1)
                # Ensure <body ... dir="rtl">
                text = re.sub(r"<body\b([^>]*)>", lambda m: f'<body dir="rtl"{m.group(1)}>', text, count=1)

                # Inject CSS link before </head>
                if rel_css and "</head>" in text and rel_css not in text:
                    link = f'<link rel="stylesheet" type="text/css" href="{rel_css}"/>'
                    text = text.replace("</head>", f"{link}\n</head>", 1)

                # Translate default heading if present (optional, CSS handles font)
                text = text.replace("Table of Contents", "فهرست مطالب")

                data = text.encode("utf-8")

            zout.writestr(item, data)

    tmp_file.replace(epub_file)


def export_to_epub(md_content: str, title: str, assets_dir: Path, output_file: Path):
    assets_dir = Path(assets_dir)
    output_file = Path(output_file)

    book = epub.EpubBook()
    book.set_identifier("book-translator-ai-001")
    book.set_title(title)
    book.set_language("fa")
    book.add_author("Book Translator AI")
    try:
        book.set_direction("rtl")
    except Exception:
        pass

    # --- Font ---
    font_filename = None
    font_format = "truetype"
    font_path = FONT_DIR / "Vazirmatn-Regular.ttf"
    if not font_path.exists():
        alt = FONT_DIR / "Vazirmatn-Regular.woff2"
        if alt.exists():
            font_path = alt

    if font_path.exists():
        ext = font_path.suffix.lower()
        font_filename = f"Vazirmatn-Regular{ext}"
        if ext == ".ttf":
            media_type = "font/ttf"
            font_format = "truetype"
        elif ext == ".woff2":
            media_type = "font/woff2"
            font_format = "woff2"
        else:
            media_type = "application/octet-stream"
            font_format = "truetype"
        book.add_item(epub.EpubItem(
            uid="font_vazirmatn",
            file_name=f"fonts/{font_filename}",
            media_type=media_type,
            content=font_path.read_bytes(),
        ))

    # --- CSS ---
    css_content = _build_css(font_filename, font_format)
    css_item = epub.EpubItem(
        uid="style_main",
        file_name="style/main.css",
        media_type="text/css",
        content=css_content.encode("utf-8"),
    )
    book.add_item(css_item)

    # --- Images ---
    if assets_dir.exists():
        media_types = {
            ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
            ".gif": "image/gif", ".webp": "image/webp", ".svg": "image/svg+xml",
        }
        for img_path in sorted(assets_dir.glob("*.*")):
            mt = media_types.get(img_path.suffix.lower())
            if not mt:
                continue
            book.add_item(epub.EpubItem(
                uid=f"img_{img_path.stem}_{abs(hash(img_path.name)) % 100000}",
                file_name=f"assets/{img_path.name}",
                media_type=mt,
                content=img_path.read_bytes(),
            ))

    # --- Pages & Chapters ---
    md_pre = _preprocess_markdown(md_content)
    pages = _split_into_pages(md_pre)

    CHAPTER_SIZE = 10
    chapters = []
    toc_links = []
    for start in range(0, len(pages), CHAPTER_SIZE):
        chunk = pages[start:start + CHAPTER_SIZE]
        first_page, last_page = chunk[0][0], chunk[-1][0]

        # ASCII title → no tofu in any reader's TOC/NCX, no bidi flip
        chap_title = f"Pages {first_page}-{last_page}"

        md_chunk = "\n\n".join(f"# Page {pn}\n\n{body}" for pn, body in chunk)
        html_body = markdown.markdown(
            md_chunk,
            extensions=["tables", "fenced_code", "nl2br"],
            output_format="html5",
        )

        chap_id = f"chap_{start // CHAPTER_SIZE + 1:03d}"
        chap_filename = f"{chap_id}.xhtml"
        xhtml = f"""<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml"
      xmlns:epub="http://www.idpf.org/2007/ops"
      lang="fa" xml:lang="fa" dir="rtl">
<head>
  <meta charset="utf-8"/>
  <title>{chap_title}</title>
  <link rel="stylesheet" type="text/css" href="style/main.css"/>
</head>
<body dir="rtl">
{html_body}
</body>
</html>"""

        ch = epub.EpubHtml(
            title=chap_title,
            file_name=chap_filename,
            lang="fa",
            uid=chap_id,
        )
        ch.content = xhtml
        ch.add_item(css_item)
        book.add_item(ch)
        chapters.append(ch)
        toc_links.append(epub.Link(chap_filename, chap_title, chap_id))

    book.toc = tuple(toc_links)
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())

    # IMPORTANT: Don't put nav as first spine item; open book on Page 1 content.
    book.spine = chapters

    epub.write_epub(str(output_file), book, {})

    # Patch nav.xhtml inside the zip (add CSS + RTL + Persian font)
    try:
        _postprocess_nav(output_file)
    except Exception as e:
        print(f"⚠️ هشدار در اصلاح nav.xhtml: {e}")

    return output_file