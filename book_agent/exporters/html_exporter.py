from pathlib import Path
from .utils import get_html_template

def export_to_standalone_html(md_content: str, title: str, static_dir: Path, output_file: Path):
    """مارک‌داون را به یک فایل HTML مستقل تبدیل می‌کند (بدون نیاز به اینترنت)."""
    html = get_html_template(md_content, title, static_dir, standalone=True)
    output_file.write_text(html, encoding='utf-8')
    return output_file