from pathlib import Path
from .utils import get_html_template
from weasyprint import HTML

def export_to_pdf(md_content: str, title: str, static_dir: Path, output_file: Path, base_url: Path):
    """تبدیل به PDF با استفاده از WeasyPrint (مارک‌داون -> HTML -> PDF)."""
    # standalone=False باعث می‌شود فقط متنی که برای WeasyPrint لازم است تولید شود
    html = get_html_template(md_content, title, static_dir, standalone=False)
    try:
        # base_url برای پیدا کردن تصاویر نسبی (پوشه assets) ضروری است
        HTML(string=html, base_url=str(base_url)).write_pdf(str(output_file))
    except Exception as e:
        raise RuntimeError(f"خطا در تولید PDF (آیا GTK نصب است؟): {e}")
    return output_file