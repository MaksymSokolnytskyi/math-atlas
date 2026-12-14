"""Читання нотаток vault: frontmatter і вставки рисунків."""

from __future__ import annotations

import re
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

import yaml

from mathkit import paths

_FM = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.DOTALL)
_EMBED = re.compile(r"!\[\[([^\]|#]+?\.(?:svg|gif|webp|mp4|png|webm))(?:[|#][^\]]*)?\]\]")


@dataclass(frozen=True)
class Note:
    path: Path
    meta: dict
    body: str

    @property
    def name(self) -> str:
        return self.path.stem

    @property
    def embeds(self) -> list[str]:
        return _EMBED.findall(self.body)


def read(path: Path) -> Note:
    text = path.read_text(encoding="utf-8")
    m = _FM.match(text)
    meta = (yaml.safe_load(m.group(1)) or {}) if m else {}
    return Note(path, meta, text[m.end() :] if m else text)


def notes(root: Path = paths.VAULT) -> Iterator[Note]:
    """Усі нотатки, крім службових (.obsidian, шаблони)."""
    for p in sorted(root.rglob("*.md")):
        rel = p.relative_to(root).parts
        if rel[0] in {".obsidian", "_templates", ".trash"}:
            continue
        yield read(p)
