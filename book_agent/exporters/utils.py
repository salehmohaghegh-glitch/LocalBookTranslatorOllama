import markdown
from pathlib import Path
import base64
from markdown_katex import KatexExtension

def get_html_template(content: str, title: str, static_dir: Path, standalone: bool = False) -> str:
    """
    تبدیل مارک‌داون به HTML با پشتیبانی از فونت لوکال و KaTeX.
    اگر standalone=True باشد، فایل‌های JS و CSS برای مرورگر جاسازی می‌شوند.
    اگر False باشد، فقط HTML و CSS ساده برای WeasyPrint (PDF) تولید می‌شود.
    """
    
    # 1. تبدیل مارک‌داون به HTML (با پشتیبانی از MathML برای PDF)
    md = markdown.Markdown(extensions=['tables', 'fenced_code', KatexExtension()])
    html_content = md.convert(content)

    # 2. خواندن فونت لوکال و تبدیل به Base64
    font_css = ""
    font_path = static_dir / "vendor" / "fonts" / "Vazirmatn-Regular.woff2"
    if font_path.exists():
        font_data = base64.b64encode(font_path.read_bytes()).decode('utf-8')
        font_css = f"""
        @font-face {{
            font-family: 'Vazirmatn';
            src: url(data:font/woff2;base64,{font_data}) format('woff2');
            font-weight: normal;
            font-style: normal;
        }}
        """
    else:
        # اگر فونت لوکال نبود، از فونت‌های سیستم استفاده کن
        font_css = "/* Local font not found, using system fallbacks */"

    # 3. استایل‌های پایه
    css = f"""
    {font_css}
    body {{
        font-family: 'Vazirmatn', Tahoma, sans-serif;
        direction: rtl;
        text-align: right;
        line-height: 1.8;
        max-width: 800px;
        margin: 0 auto;
        padding: 20px;
        color: #333;
    }}
    h1, h2, h3, h4, h5, h6 {{
        color: #111;
        margin-top: 1.5em;
        margin-bottom: 0.5em;
    }}
    img {{ max-width: 100%; height: auto; border-radius: 4px; }}
    pre {{ direction: ltr; text-align: left; background: #f4f4f4; padding: 10px; border-radius: 5px; overflow-x: auto; }}
    code {{ direction: ltr; text-align: left; font-family: monospace; background: #f4f4f4; padding: 2px 4px; border-radius: 3px; }}
    table {{ border-collapse: collapse; width: 100%; margin: 20px 0; }}
    th, td {{ border: 1px solid #ddd; padding: 8px; text-align: right; }}
    th {{ background-color: #f2f2f2; }}
    blockquote {{ border-right: 4px solid #ccc; margin-right: 0; padding-right: 15px; color: #666; }}
    .katex-display {{ direction: ltr; text-align: center; margin: 1em 0; }}
    .katex {{ direction: ltr; unicode-bidi: isolate; }}
    """

    katex_css_link = ""
    katex_js_scripts = ""

    if standalone:
        # 4. خواندن فایل‌های KaTeX برای فایل HTML مستقل (آفلاین)
        katex_css_path = static_dir / "vendor" / "katex" / "katex.min.css"
        katex_js_path = static_dir / "vendor" / "katex" / "katex.min.js"
        katex_auto_render_path = static_dir / "vendor" / "katex" / "contrib" / "auto-render.min.js"

        if katex_css_path.exists():
            css_data = base64.b64encode(katex_css_path.read_bytes()).decode('utf-8')
            katex_css_link = f'<link rel="stylesheet" href="data:text/css;base64,{css_data}">'
            
        if katex_js_path.exists() and katex_auto_render_path.exists():
            js_data = base64.b64encode(katex_js_path.read_bytes()).decode('utf-8')
            auto_render_data = base64.b64encode(katex_auto_render_path.read_bytes()).decode('utf-8')
            katex_js_scripts = f"""
            <script src="data:text/javascript;base64,{js_data}"></script>
            <script src="data:text/javascript;base64,{auto_render_data}"></script>
            <script>
                document.addEventListener("DOMContentLoaded", function() {{
                    renderMathInElement(document.body, {{
                        delimiters: [
                            {{left: '$$', right: '$$', display: true}},
                            {{left: '$', right: '$', display: false}}
                        ]
                    }});
                }});
            </script>
            """
    else:
        # برای PDF، WeasyPrint از MathML استفاده می‌کند و به JS نیازی ندارد
        katex_css_link = "<style>.katex { font-size: 1.1em; }</style>"

    # 5. ترکیب نهایی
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