"""
Book Translator AI - Web UI Launcher
"""
import sys
from pathlib import Path
import uvicorn

HERE = Path(__file__).resolve().parent
PROJECT_ROOT = HERE.parent
sys.path.insert(0, str(HERE))

if __name__ == "__main__":
    print("=" * 60)
    print("  Book Translator AI  —  Web UI")
    print("  Open http://127.0.0.1:8000 in your browser")
    print("=" * 60)
    
    # تغییرات اصلی: فعال‌سازی reload و معرفی مسیر پروژه
    uvicorn.run(
        "app:app", 
        host="127.0.0.1", 
        port=8000, 
        reload=True,                     # فعال‌سازی ری‌استارت خودکار
        reload_dirs=[str(PROJECT_ROOT)], # نظارت بر تمام فایل‌های پروژه
        log_level="info"
    )