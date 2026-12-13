import pypandoc
from pathlib import Path

def export_to_latex(md_content: str, title: str, output_file: Path):
    """تبدیل به فایل LaTeX با پشتیبانی از XePersian."""
    # اضافه کردن هدر XePersian برای پشتیبانی از فارسی
    preamble = r"""
\usepackage{xepersian}
\settextfont{Vazirmatn}
\setlatintextfont{Times New Roman}
"""
    try:
        # تبدیل با Pandoc
        tex_content = pypandoc.convert_text(
            md_content, 
            'latex', 
            format='markdown',
            extra_args=[
                '--pdf-engine=xelatex',
                '-V', 'lang=fa',
                '-V', 'geometry:margin=1in',
                '-V', 'documentclass=article'
            ]
        )
        
        # تزریق پکیج XePersian در ابتدای فایل
        final_tex = tex_content.replace(r'\begin{document}', preamble + r'\begin{document}')
        output_file.write_text(final_tex, encoding='utf-8')
    except Exception as e:
        raise RuntimeError(f"خطا در تولید LaTeX (آیا Pandoc نصب است؟): {e}")
    return output_file