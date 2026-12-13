from pathlib import Path
from ebooklib import epub
import markdown

def export_to_epub(md_content: str, title: str, assets_dir: Path, output_file: Path):
    """تبدیل به EPUB با استفاده از ebooklib."""
    book = epub.EpubBook()
    book.set_identifier('id123456')
    book.set_title(title)
    book.set_language('fa')
    book.add_author('Book Translator AI')

    # تبدیل مارک‌داون به HTML
    html_content = markdown.markdown(md_content, extensions=['tables', 'fenced_code'])
    
    # ساخت فصل
    c1 = epub.EpubHtml(title=title, file_name='chap_01.xhtml', lang='fa')
    c1.content = f'<html><body style="direction: rtl; text-align: right;">{html_content}</body></html>'
    book.add_item(c1)

    # افزودن تصاویر به EPUB
    if assets_dir.exists():
        for img_path in assets_dir.glob('*.*'):
            if img_path.suffix.lower() in ('.png', '.jpg', '.jpeg'):
                with open(img_path, 'rb') as f:
                    img_content = f.read()
                epub_img = epub.EpubItem(
                    uid=img_path.name, 
                    file_name=f"assets/{img_path.name}", 
                    media_type=f"image/{img_path.suffix[1:]}", 
                    content=img_content
                )
                book.add_item(epub_img)

    # تعریف فهرست مطالب
    book.toc = (epub.Link('chap_01.xhtml', title, 'intro'),)
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())
    
    # استایل RTL
    style = 'body { direction: rtl; text-align: right; font-family: Tahoma; }'
    nav_css = epub.EpubItem(uid="style_nav", file_name="style/nav.css", media_type="text/css", content=style)
    book.add_item(nav_css)

    book.spine = ['nav', c1]
    epub.write_epub(str(output_file), book, {})
    return output_file