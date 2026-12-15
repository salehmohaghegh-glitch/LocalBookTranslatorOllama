"""
Composer: page (list of Element) → Markdown string.
Fixes:
  - Robust math delimiters (no more $$$$$$).
  - Preserve formula_block even if content is empty (fallback to asset image).
  - Support inline `formula` type.
  - Handle tables/images/captions safely.
"""
from __future__ import annotations

import re
from pathlib import Path
from typing import Optional

from grounding.schema import Page


def _clean_math_content(content: str) -> str:
    """Strip any existing $ / \\( / \\[ delimiters from math content."""
    s = (content or "").strip()
    # Remove any leading/trailing dollar signs (one or many)
    s = re.sub(r'^\$+', '', s)
    s = re.sub(r'\$+$', '', s)
    # Remove \[ \] or \( \) wrappers
    s = re.sub(r'^\\\[', '', s)
    s = re.sub(r'^\\\(', '', s)
    s = re.sub(r'\\\]$', '', s)
    s = re.sub(r'\\\)$', '', s)
    return s.strip()


def _wrap_display_math(content: str) -> str:
    s = _clean_math_content(content)
    return f"$$\n{s}\n$$\n"


def _wrap_inline_math(content: str) -> str:
    s = _clean_math_content(content)
    return f"${s}$"


def _rel_asset_path(asset_path: Optional[str]) -> Optional[str]:
    if not asset_path:
        return None
    p = Path(asset_path)
    if not p.exists():
        return None
    return f"assets/{p.name}"


def compose_page_to_markdown(page: Page) -> str:
    lines: list[str] = []
    sorted_elements = sorted(page.elements, key=lambda x: x.order)

    for el in sorted_elements:
        content = (el.translated if el.translated else el.content) or ""
        content = content.strip()
        el_type = (el.type or "paragraph").lower()

        # --- Formula blocks ---
        if el_type == "formula_block":
            if content:
                lines.append(_wrap_display_math(content))
            else:
                rel = _rel_asset_path(el.asset_path)
                if rel:
                    lines.append(f"![equation]({rel})\n")
                else:
                    lines.append("[formula_block]\n")
            continue

        if el_type == "formula":
            if content:
                lines.append(_wrap_inline_math(content) + "\n")
            else:
                rel = _rel_asset_path(el.asset_path)
                if rel:
                    lines.append(f"![equation]({rel})\n")
                else:
                    lines.append("[formula]\n")
            continue

        # --- Image / Table ---
        if el_type in ("image", "table"):
            rel = _rel_asset_path(el.asset_path)
            if rel:
                lines.append(f"![{el_type}]({rel})\n")
                if content:
                    lines.append(f"*{content}*\n")
            elif content:
                lines.append(f"[{el_type}: {content}]\n")
            else:
                lines.append(f"[{el_type}]\n")
            continue

        # --- Caption ---
        if el_type == "caption":
            if content:
                lines.append(f"*{content}*\n")
            continue

        # --- Heading ---
        if el_type == "heading":
            if not content:
                continue
            if content.startswith("#"):
                lines.append(f"{content}\n")
            else:
                level = el.level if el.level and 1 <= el.level <= 6 else 1
                lines.append(f"{'#' * level} {content}\n")
            continue

        # --- Footnote ---
        if el_type == "footnote":
            if content:
                lines.append(f"> {content}\n")
            continue

        # --- List / Paragraph ---
        if content:
            lines.append(f"{content}\n")

    return "\n".join(lines).strip() + "\n"