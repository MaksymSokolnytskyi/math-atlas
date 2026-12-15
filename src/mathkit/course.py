"""Хребти курсів (course/*.yaml): вузли-параграфи, їхні джерела в книгах і місце у vault."""

from __future__ import annotations

import re
from dataclasses import dataclass
from functools import cache
from pathlib import Path

import yaml

from mathkit import catalog, paths, toc

STATUSES = ("todo", "reading", "drafted", "verified")

_REF = re.compile(r"^(?P<vol>[\w-]+):(?:(?P<ch>\d+)\.(?P<sec>\d+)|p(?P<a>\d+)-(?P<b>\d+))$")
# Символи, які ламають посилання Obsidian або шляхи Windows, і юнікод, який краще не пускати в імена файлів.
_FORBIDDEN = re.compile(r'[\[\]#^|\\/:*?"<>]')
_ASCII_FOLD = str.maketrans({"ℝ": "R", "ℂ": "C", "ⁿ": "n", "¹": "1", "²": "2", "’": "'", "—": "-"})


@dataclass(frozen=True)
class Source:
    """Діапазон друкованих сторінок одного тому, з якого читається вузол."""

    ref: str
    volume: catalog.Volume
    first: int
    last: int
    title: str | None
    items: tuple[toc.Item, ...]

    @property
    def length(self) -> int:
        return self.last - self.first + 1


@dataclass(frozen=True)
class Chapter:
    track: str
    n: int
    slug: str
    uk: str
    en: str

    @property
    def folder(self) -> Path:
        return paths.VAULT / self.track / f"{self.n:02d}-{self.slug}"


@dataclass(frozen=True)
class Node:
    id: str
    chapter: Chapter
    n: int
    slug: str
    uk: str
    en: str
    status: str
    src: tuple[str, ...]

    @property
    def number(self) -> str:
        return f"{self.chapter.n:02d}.{self.n:02d}"

    @property
    def folder(self) -> Path:
        return self.chapter.folder / f"{self.number}-{self.slug}"

    @property
    def note(self) -> Path:
        title = _FORBIDDEN.sub("", self.en.translate(_ASCII_FOLD)).strip()
        # id вузла в назві: номери §01.01 повторюються в різних треках, а Obsidian
        # шукає посилання [[…]] за назвою файлу — без префікса треку назви зіткнулися б.
        return self.folder / f"{self.id} {title}.md"

    def sources(self) -> list[Source]:
        return [resolve(r) for r in self.src]


def resolve(ref: str) -> Source:
    m = _REF.match(ref)
    if not m:
        raise ValueError(f"погане посилання '{ref}': очікую 'том:глава.§' або 'том:pA-B'")
    vol = catalog.volume(m["vol"])
    if m["ch"]:
        if vol.toc_file is None:
            raise ValueError(f"{ref}: у тому {vol.id} ще немає змісту (toc) в каталозі")
        s = toc.load(vol.toc_file).section(int(m["ch"]), int(m["sec"]))
        return Source(ref, vol, s.first, s.last, s.title, s.items)
    a, b = int(m["a"]), int(m["b"])
    if a > b:
        raise ValueError(f"{ref}: перша сторінка більша за останню")
    return Source(ref, vol, a, b, None, ())


@cache
def _raw(track: str) -> dict:
    return yaml.safe_load((paths.COURSE / f"{track}.yaml").read_text(encoding="utf-8"))


def title(track: str) -> str:
    return _raw(track)["title"]


@cache
def load(track: str) -> tuple[Node, ...]:
    data = _raw(track)
    prefix = data["id_prefix"]
    nodes: list[Node] = []
    for ch in data["chapters"]:
        chapter = Chapter(track, ch["n"], ch["slug"], ch["uk"], ch["en"])
        for s in ch["sections"]:
            if s["status"] not in STATUSES:
                raise ValueError(f"{prefix}.{ch['n']:02d}.{s['n']:02d}: статус '{s['status']}'")
            nodes.append(
                Node(
                    id=f"{prefix}.{ch['n']:02d}.{s['n']:02d}",
                    chapter=chapter,
                    n=s["n"],
                    slug=s["slug"],
                    uk=s["uk"],
                    en=s["en"],
                    status=s["status"],
                    src=tuple(s["src"]),
                )
            )
    return tuple(nodes)


def tracks() -> list[str]:
    """Треки в порядку поля `order` їхніх yaml."""
    return sorted((p.stem for p in paths.COURSE.glob("*.yaml")), key=lambda t: _raw(t)["order"])


def all_nodes() -> dict[str, Node]:
    return {n.id: n for t in tracks() for n in load(t)}


def node(node_id: str) -> Node:
    try:
        return all_nodes()[node_id]
    except KeyError:
        raise KeyError(f"немає вузла '{node_id}' (формат: an.02.12)") from None
