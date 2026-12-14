"""Пакетна перевірка нотаток: чек-лист «## Перевірка» і блоки [!verify] зі сторінками скану.

У кожній нотатці-параграфі є розділ `## Перевірка` зі списком `- [ ] …` — кроки доведень і місця,
де Claude не впевнений. Користувач ставить `[x]` прямо в Obsidian. Блоки `[!verify]` (звірка зі сканом)
мають мітку `^verify-…` і номер сторінки в заголовку («с. 21»), тож `mathkit review --render` готує
рівно ті сторінки, які треба відкрити.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from mathkit import course, vault

SECTION = "Перевірка"
_ITEM = re.compile(r"^\s*- \[(?P<mark>[ xX])\] (?P<text>.+)$")
_HEADING = re.compile(r"^## (?P<title>.+?)\s*$")
_VERIFY = re.compile(r"^>\s*\[!verify\][+-]?\s*(?P<title>.*)$")
_LABEL = re.compile(r"^\^(?P<label>[A-Za-z0-9-]+)\s*$")
_PAGES = re.compile(r"с\.\s*(\d+)(?:\s*[–-]\s*(\d+))?")
_LOCAL_LINK = re.compile(r"\[\[#")


@dataclass(frozen=True)
class Item:
    done: bool
    text: str
    line: int


@dataclass(frozen=True)
class Verify:
    title: str
    label: str | None
    pages: tuple[int, ...]
    line: int


@dataclass
class Review:
    note: vault.Note
    node: course.Node | None
    items: list[Item]
    verifies: list[Verify]
    has_section: bool

    @property
    def open_items(self) -> list[Item]:
        return [i for i in self.items if not i.done]

    @property
    def pages(self) -> list[int]:
        return sorted({p for v in self.verifies for p in v.pages})


def pages_of(text: str) -> tuple[int, ...]:
    out: set[int] = set()
    for a, b in _PAGES.findall(text):
        out.update(range(int(a), int(b or a) + 1))
    return tuple(sorted(out))


def parse(note: vault.Note) -> tuple[list[Item], list[Verify], bool]:
    lines = note.body.splitlines()
    items: list[Item] = []
    verifies: list[Verify] = []
    in_section = has_section = False
    for k, line in enumerate(lines):
        h = _HEADING.match(line)
        if h:
            in_section = h["title"] == SECTION
            has_section |= in_section
            continue
        if in_section and (m := _ITEM.match(line)):
            items.append(Item(m["mark"] != " ", m["text"].strip(), k + 1))
        if v := _VERIFY.match(line):
            j = k + 1
            body = [v["title"]]
            while j < len(lines) and lines[j].startswith(">"):
                body.append(lines[j])
                j += 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            lm = _LABEL.match(lines[j]) if j < len(lines) else None
            # сторінки — із заголовка; якщо там немає, то з тексту блоку
            pages = pages_of(v["title"]) or pages_of(" ".join(body))
            verifies.append(Verify(v["title"].strip(), lm["label"] if lm else None, pages, k + 1))
    return items, verifies, has_section


def reviews() -> list[Review]:
    nodes = course.all_nodes()
    order = {nid: k for k, nid in enumerate(nodes)}
    out = []
    for note in vault.notes():
        if note.meta.get("type") != "section":
            continue
        items, verifies, has = parse(note)
        out.append(Review(note, nodes.get(note.meta.get("node")), items, verifies, has))
    return sorted(out, key=lambda r: order.get(r.note.meta.get("node"), len(order)))


def globalize(text: str, note_name: str) -> str:
    """[[#^x|…]] → [[Нотатка#^x|…]], щоб посилання працювали зі зведеної сторінки."""
    return _LOCAL_LINK.sub(f"[[{note_name}#", text)
