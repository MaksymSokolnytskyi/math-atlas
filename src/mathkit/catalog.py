"""Каталог бібліотеки: які книги є, де лежать, як друкована сторінка відповідає сторінці PDF."""

from __future__ import annotations

from dataclasses import dataclass
from functools import cache
from pathlib import Path

import yaml

from mathkit import paths


@dataclass(frozen=True)
class Volume:
    id: str
    book_id: str
    track: str
    file: Path
    pages: int
    text_layer: bool
    page_offset: int | None
    toc_file: Path | None

    @property
    def available(self) -> bool:
        """Чи лежить PDF локально (у CI та на GitHub його немає — і це нормально)."""
        return self.file.exists()

    def pdf_page(self, printed: int) -> int:
        """Друкований номер сторінки → номер сторінки в PDF (1-based)."""
        if self.page_offset is None:
            raise ValueError(
                f"{self.id}: page_offset ще не визначено в catalog.yaml — "
                "звір колонтитул однієї сторінки й запиши зсув"
            )
        page = printed + self.page_offset
        if not 1 <= page <= self.pages:
            raise ValueError(
                f"{self.id}: друкована с. {printed} → PDF {page}, поза 1..{self.pages}"
            )
        return page


@dataclass(frozen=True)
class Book:
    id: str
    track: str
    role: str
    title: str
    authors: tuple[str, ...]
    year: int
    volumes: tuple[Volume, ...]


@cache
def load(path: Path = paths.CATALOG) -> dict[str, Book]:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    books: dict[str, Book] = {}
    for book_id, b in data["books"].items():
        folder = paths.LIBRARY / b["track"] / book_id
        vols = tuple(
            Volume(
                id=v["id"],
                book_id=book_id,
                track=b["track"],
                file=folder / v["file"],
                pages=v["pages"],
                text_layer=v["text_layer"],
                page_offset=v["page_offset"],
                toc_file=folder / v["toc"] if v.get("toc") else None,
            )
            for v in b["volumes"]
        )
        books[book_id] = Book(
            id=book_id,
            track=b["track"],
            role=b["role"],
            title=b["title"],
            authors=tuple(b["authors"]),
            year=b["year"],
            volumes=vols,
        )
    return books


def volumes() -> dict[str, Volume]:
    return {v.id: v for b in load().values() for v in b.volumes}


def volume(volume_id: str) -> Volume:
    try:
        return volumes()[volume_id]
    except KeyError:
        raise KeyError(f"немає тому '{volume_id}'; є: {', '.join(volumes())}") from None
