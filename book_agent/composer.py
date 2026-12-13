"""
تبدیل صفحات ساختاریافته به فایل Markdown نهایی
"""
from grounding.schema import Page
from pathlib import Path

def compose_page_to_markdown(page: Page) -> str:
    lines = []
    sorted_elements = sorted(page.elements, key=lambda x: x.order)
    
    for el in sorted_elements:
        content = (el.translated if el.translated else el.content).strip()
        
        # --- المان‌های تصویری و جدول باید حتی بدون متن هم ثبت شوند ---
        if el.type in ("image", "table"):
            if el.asset_path:
                rel_path = f"assets/{Path(el.asset_path).name}"
                lines.append(f"![{el.type}]({rel_path})\n")
                if content:
                    lines.append(f"*{content}*\n")
            else:
                lines.append(f"[{el.type}]\n")
                
        # --- المان‌های متنی ---
        elif el.type == "formula_block":
            if not content: continue
            if not content.startswith("$$") and not content.startswith("\\["):
                lines.append(f"$$\n{content}\n$$\n")
            else:
                lines.append(f"{content}\n")
                
        elif el.type == "heading":
            if not content: continue
            if content.startswith("#"):
                lines.append(f"{content}\n")
            else:
                level = "#" * (el.level or 1)
                lines.append(f"{level} {content}\n")
                
        elif el.type == "caption":
            if not content: continue
            lines.append(f"*{content}*\n")
            
        else:  # paragraph, list, etc.
            if not content: continue
            lines.append(f"{content}\n")
                
    return "\n".join(lines)