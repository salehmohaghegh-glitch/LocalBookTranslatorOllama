import pypandoc
from pathlib import Path

def export_to_docx(md_content: str, output_file: Path):
    """تبدیل به فایل Word با استفاده از Pandoc."""
    try:
        pypandoc.convert_text(
            md_content, 
            'docx', 
            format='markdown',
            outputfile=str(output_file),
            extra_args=['-V', 'lang=fa']
        )
    except Exception as e:
        raise RuntimeError(f"خطا در تولید DOCX (آیا Pandoc نصب است؟): {e}")
    return output_file