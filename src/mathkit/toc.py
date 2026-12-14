"""Зміст тому (переписаний з книги в toc-*.yaml): глави, §, пункти, межі сторінок."""

from __future__ import annotations

from dataclasses import dataclass
from functools import cache
from pathlib import Path

import yaml


@dataclass(frozen=True)
class Item:
    title: str
    page: int | None


@dataclass(frozen=True)
class Section:
    chapter: int
    n: int
    title: str
    first: int  # друкована сторінка початку
    last: int  # друкована сторінка кінця (включно) = початок наступного − 1
    items: tuple[Item, ...]

    @property
    def length(self) -> int:
        return self.last - self.first + 1


@dataclass(frozen=True)
class Toc:
    volume: int
    chapters: dict[int, str]
    sections: dict[tuple[int, int], Section]

    def section(self, chapter: int, n: int) -> Section:
        try:
            return self.sections[(chapter, n)]
        except KeyError:
            raise KeyError(f"у змісті тому {self.volume} немає §{chapter}.{n}") from None


@cache
def load(path: Path) -> Toc:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    flat: list[tuple[int, dict]] = [(ch["n"], s) for ch in data["chapters"] for s in ch["sections"]]
    back = data.get("back_matter") or []
    # кінець останнього § = сторінка перед першим елементом кінцевої частини книги
    sentinel = back[0]["page"] if back else None

    sections: dict[tuple[int, int], Section] = {}
    for i, (ch_n, s) in enumerate(flat):
        nxt = flat[i + 1][1]["page"] if i + 1 < len(flat) else sentinel
        if nxt is None:
            raise ValueError(f"{path.name}: не можу визначити кінець §{ch_n}.{s['n']}")
        # § у Шварца починаються посеред сторінки, тож попередній закінчується на тій самій сторінці
        # (гл. I: §1 — на с. 11, де починається §2; §2 — на с. 17, де починається §3). Зміст цього не
        # видає, тому сторінка початку наступного § завжди входить і в попередній. Останній § тому
        # закінчується перед кінцевою частиною (указатель, дополнение) — вона йде з нової сторінки.
        is_last = i + 1 == len(flat)
        sections[(ch_n, s["n"])] = Section(
            chapter=ch_n,
            n=s["n"],
            title=s["title_ru"],
            first=s["page"],
            last=nxt - 1 if is_last else nxt,
            items=tuple(Item(it["title_ru"], it.get("page")) for it in s.get("items", [])),
        )
    return Toc(
        volume=data["volume"],
        chapters={ch["n"]: ch["title_ru"] for ch in data["chapters"]},
        sections=sections,
    )
