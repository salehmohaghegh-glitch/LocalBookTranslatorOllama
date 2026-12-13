import zipfile
from pathlib import Path

def export_to_zip(md_file: Path, assets_dir: Path, output_zip: Path):
    """فایل مارک‌داون را به همراه تصاویر در یک فایل ZIP ذخیره می‌کند."""
    with zipfile.ZipFile(output_zip, 'w', zipfile.ZIP_DEFLATED) as zipf:
        if md_file.exists():
            zipf.write(md_file, arcname=md_file.name)
        if assets_dir.exists():
            for file_path in assets_dir.rglob('*'):
                if file_path.is_file():
                    arcname = file_path.relative_to(assets_dir.parent)
                    zipf.write(file_path, arcname=arcname)
    return output_zip