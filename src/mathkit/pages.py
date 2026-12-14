"""Рендер сторінок сканів у PNG — щоб Claude читав книгу як зображення, а не через ламкий OCR.

Кеш: .cache/pages/<volume>/p<друкована>@<zoom>x.png (не в git). Повторний виклик нічого не перерендерює.
"""

from __future__ import annotations

from pathlib import Path

import pymupdf

from mathkit import catalog, paths

# ~1000 px по ширині для сторінки Шварца: формули читаються, а контекст не роздувається.
DEFAULT_ZOOM = 1.6


def render(
    volume_id: str, first: int, last: int | None = None, zoom: float = DEFAULT_ZOOM
) -> list[Path]:
    vol = catalog.volume(volume_id)
    if not vol.available:
        raise FileNotFoundError(f"немає PDF: {vol.file}")
    last = first if last is None else last
    out_dir = paths.PAGES_CACHE / vol.id
    out_dir.mkdir(parents=True, exist_ok=True)
    out: list[Path] = []
    doc = None
    for printed in range(first, last + 1):
        target = out_dir / f"p{printed:04d}@{zoom:g}x.png"
        if not target.exists():
            doc = doc or pymupdf.open(vol.file)
            page = doc[vol.pdf_page(printed) - 1]
            page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), colorspace=pymupdf.csGRAY).save(
                target
            )
        out.append(target)
    return out
