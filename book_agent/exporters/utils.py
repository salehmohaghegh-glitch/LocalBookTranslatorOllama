"""
Shared HTML template generator (offline, browser-based rendering).
- Protects $...$ / $$...$$ math from Markdown mangling.
- Embeds Vazirmatn font (woff2/ttf) and KaTeX as base64.
- Strict print CSS so Chromium doesn't shrink/overflow on A4.
"""
import base64
import re
from pathlib import Path
import markdown


# ---------- Protect math from Markdown ----------
MATH_RE = re.compile(r'(\$\$[\s\S]*?\$\$|\$(?:[^$\\\n]|\\.)+?\$)')


def _protect_math(md_text: str):
    store = []

    def repl(m):
        store.append(m.group(0))
        return f"@@@MATH{len(store) - 1}@@@"

    return MATH_RE.sub(repl, md_text), store


def _restore_math(html_text: str, store):
    for i, val in enumerate(store):
        html_text = html_text.replace(f"@@@MATH{i}@@@", val)
    return html_text


def get_html_template(content: str, title: str, static_dir: Path, standalone: bool = True) -> str:
    # Protect math BEFORE markdown conversion
    protected, math_store = _protect_math(content)

    md = markdown.Markdown(extensions=["tables", "fenced_code"])
    html_content = md.convert(protected)
    html_content = _restore_math(html_content, math_store)

    # ---------- Fonts (Vazirmatn) ----------
    font_css = ""
    fonts_dir = static_dir / "vendor" / "fonts"
    font_woff2 = fonts_dir / "Vazirmatn-Regular.woff2"
    font_ttf = fonts_dir / "Vazirmatn-Regular.ttf"

    src_parts = []
    if font_woff2.exists():
        b64 = base64.b64encode(font_woff2.read_bytes()).decode("utf-8")
        src_parts.append(f"url(data:font/woff2;base64,{b64}) format('woff2')")
    if font_ttf.exists():
        b64 = base64.b64encode(font_ttf.read_bytes()).decode("utf-8")
        src_parts.append(f"url(data:font/ttf;base64,{b64}) format('truetype')")

    if src_parts:
        font_css = f"""
        @font-face {{
            font-family: 'Vazirmatn';
            src: {', '.join(src_parts)};
            font-weight: 400;
            font-style: normal;
            font-display: swap;
        }}
        """

    # ---------- KaTeX assets ----------
    katex_css_link = ""
    katex_js_scripts = ""
    if standalone:
        katex_dir = static_dir / "vendor" / "katex"
        css_path = katex_dir / "katex.min.css"
        js_path = katex_dir / "katex.min.js"
        auto_path = katex_dir / "contrib" / "auto-render.min.js"

        if css_path.exists():
            css_b64 = base64.b64encode(css_path.read_bytes()).decode("utf-8")
            katex_css_link = f'<link rel="stylesheet" href="data:text/css;base64,{css_b64}">'

        if js_path.exists() and auto_path.exists():
            js_b64 = base64.b64encode(js_path.read_bytes()).decode("utf-8")
            auto_b64 = base64.b64encode(auto_path.read_bytes()).decode("utf-8")
            katex_js_scripts = f"""
            <script src="data:text/javascript;base64,{js_b64}"></script>
            <script src="data:text/javascript;base64,{auto_b64}"></script>
            <script>
                document.addEventListener("DOMContentLoaded", function() {{
                    if (typeof renderMathInElement === 'function') {{
                        renderMathInElement(document.body, {{
                            delimiters: [
                                {{left: '$$', right: '$$', display: true}},
                                {{left: '$',  right: '$',  display: false}}
                            ],
                            throwOnError: false,
                            strict: "ignore"
                        }});
                    }}
                }});
            </script>
            """

    css = f"""
    {font_css}

    * {{ box-sizing: border-box; }}

    html, body {{
        margin: 0;
        padding: 0;
        background: #fff;
        color: #000;
    }}

    body {{
        font-family: 'Vazirmatn', Tahoma, sans-serif;
        direction: rtl;
        text-align: right;
        line-height: 1.85;
        padding: 20px;
        max-width: 180mm;
        margin: 0 auto;
        overflow-wrap: break-word;
        word-wrap: break-word;
    }}

    h1, h2, h3, h4, h5, h6 {{
        color: #111;
        margin-top: 1.2em;
        margin-bottom: 0.5em;
        line-height: 1.35;
        page-break-after: avoid;
    }}
    h1 {{ font-size: 1.25em; border-bottom: 1px solid #ddd; padding-bottom: 4px; }}
    h2 {{ font-size: 1.15em; }}
    h3 {{ font-size: 1.05em; }}

    p {{ margin: 0.55em 0; }}

    img, svg {{
        display: block;
        max-width: 100% !important;
        width: auto !important;
        height: auto !important;
        margin: 10px auto;
        border-radius: 4px;
        page-break-inside: avoid;
    }}

    table {{
        width: 100%;
        max-width: 100%;
        table-layout: fixed;
        border-collapse: collapse;
        margin: 16px 0;
        page-break-inside: avoid;
    }}
    th, td {{
        border: 1px solid #ddd;
        padding: 6px 8px;
        text-align: right;
        overflow-wrap: anywhere;
        word-break: break-word;
    }}
    th {{ background-color: #f2f2f2; }}

    pre, code {{
        direction: ltr;
        text-align: left;
        font-family: ui-monospace, Consolas, monospace;
        max-width: 100%;
    }}
    pre {{
        background: #f4f4f4;
        padding: 10px;
        border-radius: 5px;
        white-space: pre-wrap !important;
        word-break: break-all;
        overflow-x: hidden;
    }}
    code {{
        background: #f4f4f4;
        padding: 2px 4px;
        border-radius: 3px;
    }}

    blockquote {{
        border-right: 4px solid #ccc;
        margin: 10px 0;
        padding: 4px 14px 4px 0;
        color: #555;
        background: #fafafa;
    }}

    ul, ol {{
        padding-right: 1.6em;
        padding-left: 0;
    }}
    li {{ margin: 0.2em 0; }}

    .katex {{
        direction: ltr;
        unicode-bidi: isolate;
        font-size: 1em;
    }}
    .katex-display {{
        direction: ltr;
        text-align: center;
        margin: 0.9em 0;
        max-width: 100%;
        overflow-x: hidden;
    }}
    .katex-display > .katex {{ white-space: normal; }}

    @page {{
        size: A4 portrait;
        margin: 18mm 15mm;
    }}

    @media print {{
        html, body {{
            width: 180mm !important;
            max-width: 180mm !important;
            margin: 0 !important;
            padding: 0 !important;
            overflow: hidden !important;
        }}
        body {{
            font-size: 11.5pt !important;
            line-height: 1.85 !important;
            color: #000 !important;
        }}
        img, svg {{
            max-width: 100% !important;
            max-height: 230mm;
            object-fit: contain;
        }}
        h1 {{
            font-size: 12.5pt !important;
            color: #444 !important;
            border-bottom: 1px solid #ccc;
            page-break-before: always;
        }}
        h1:first-of-type {{ page-break-before: auto; }}
        .katex {{ font-size: 0.98em !important; }}
        .katex-display {{ font-size: 0.95em !important; }}
    }}
    """

    return f"""<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
    <meta charset="UTF-8">
    <title>{title}</title>
    {katex_css_link}
    <style>{css}</style>
</head>
<body>
    {html_content}
    {katex_js_scripts}
</body>
</html>
"""