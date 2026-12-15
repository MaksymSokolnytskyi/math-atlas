"""Мітки тверджень і каскад залежностей між ними.

Твердження — callout `def` / `axiom` / `thm` / `lemma` / `prop` / `cor` з міткою Obsidian
(*block id*) окремим рядком після блоку:

    > [!thm] Закони де Моргана
    > ...

    ^thm-de-morgan

Посилання на твердження — `[[Нотатка#^мітка|текст]]` (або `[[#^мітка|текст]]` у тій самій нотатці).
Залежності твердження — усі такі посилання всередині його блоку та блоку `proof`, що йде одразу
за ним. Мітка унікальна в межах своєї нотатки (посилання й так містить назву нотатки), тож
твердження в графі ключується парою «нотатка#мітка» — `^def-isomorphism` може бути і в алгебрі,
і в топології.
"""

from __future__ import annotations

import re
from collections.abc import Iterable
from dataclasses import dataclass, field

from mathkit import course, paths, vault

KINDS = ("axiom", "def", "thm", "lemma", "prop", "cor")
NEEDS_LABEL = ("axiom", "thm", "lemma", "prop", "cor")
PREFIX = {"axiom": "ax", "def": "def", "thm": "thm", "lemma": "lem", "prop": "prop", "cor": "cor"}

_CALLOUT = re.compile(r"^>\s*\[!(?P<kind>[a-z]+)\][+-]?\s*(?P<title>.*)$")
_LABEL = re.compile(r"^\^(?P<label>[A-Za-z0-9-]+)\s*$")
LINK = re.compile(r"\[\[(?P<note>[^\]|#]*)#\^(?P<label>[A-Za-z0-9-]+)(?:\|(?P<text>[^\]]*))?\]\]")


def key(note: str, label: str) -> str:
    """Ключ твердження в графі: «нотатка#мітка»."""
    return f"{note}#{label}"


@dataclass(frozen=True)
class Ref:
    note: str  # нотатка, в якій стоїть посилання
    target_note: str  # куди веде ('' → та сама нотатка)
    label: str
    line: int


@dataclass
class Statement:
    note: str
    label: str
    kind: str
    title: str
    line: int
    deps: list[Ref] = field(default_factory=list)

    @property
    def key(self) -> str:
        return key(self.note, self.label)

    @property
    def short(self) -> str:
        """Назва без формул, номерів сторінок і посилань — для графа й таблиць."""
        t = re.sub(r"\s*→.*$", "", self.title)  # «→ [[поняття]]»
        t = t.split(" · ")[0]  # «назва · номер / English» — лишаємо назву
        t = re.sub(r"\[\[[^\]]*\]\]|\$[^$]*\$|\([^)]*\)", "", t)  # посилання, формули, дужки
        t = t.replace("*", "").replace('"', "'")
        t = re.sub(r"\s+([,.:;])", r"\1", re.sub(r"\s{2,}", " ", t))
        return t.strip(" ·,:") or self.label


@dataclass
class Parsed:
    statements: list[Statement]
    refs: list[Ref]
    unlabeled: list[tuple[str, int, str]]  # (нотатка, рядок, kind) — твердження без мітки
    labels: list[tuple[str, int]]  # усі мітки ^…, щоб ловити дублікати


def parse(name: str, body: str) -> Parsed:
    lines = body.splitlines()
    statements: list[Statement] = []
    refs: list[Ref] = []
    unlabeled: list[tuple[str, int, str]] = []
    labels: list[tuple[str, int]] = []

    def links(chunk: Iterable[tuple[int, str]]) -> list[Ref]:
        return [
            Ref(name, m["note"].strip() or name, m["label"], i + 1)
            for i, text in chunk
            for m in LINK.finditer(text)
        ]

    i = 0
    last: int | None = None  # індекс твердження, до якого може приліпитись наступний proof
    while i < len(lines):
        m = _CALLOUT.match(lines[i])
        if not m:
            lm = _LABEL.match(lines[i])
            if lm:
                labels.append((lm["label"], i + 1))
            elif lines[i].strip():
                last = None  # проза між твердженням і доведенням розриває зв'язок
            refs += links([(i, lines[i])])
            i += 1
            continue
        start, kind = i, m["kind"]
        while i < len(lines) and lines[i].startswith(">"):
            i += 1
        chunk = list(enumerate(lines[start:i], start))
        block_refs = links(chunk)
        refs += block_refs
        j = i
        while j < len(lines) and not lines[j].strip():
            j += 1
        lm = _LABEL.match(lines[j]) if j < len(lines) else None
        if kind in KINDS:
            if lm:
                statements.append(
                    Statement(name, lm["label"], kind, m["title"], start + 1, block_refs)
                )
                last = len(statements) - 1
            else:
                if kind in NEEDS_LABEL:
                    unlabeled.append((name, start + 1, kind))
                last = None
        elif kind == "proof" and last is not None:
            statements[last].deps += block_refs
        else:
            last = None
    return Parsed(statements, refs, unlabeled, labels)


@dataclass
class Graph:
    statements: dict[str, Statement]  # «нотатка#мітка» → твердження
    order: list[str]  # ключі в порядку курсу
    refs: list[Ref]
    unlabeled: list[tuple[str, int, str]]
    duplicates: list[tuple[str, str]]  # (мітка, нотатка) — повтор у межах однієї нотатки
    note_names: set[str]
    node_of: dict[str, str]  # нотатка → id вузла

    def deps(self, k: str) -> list[str]:
        seen: list[str] = []
        for r in self.statements[k].deps:
            d = key(r.target_note, r.label)
            if d in self.statements and d != k and d not in seen:
                seen.append(d)
        return seen

    def used_by(self, k: str) -> list[str]:
        return [s for s in self.order if k in self.deps(s)]

    def track_of(self, k: str) -> str:
        return self.node_of.get(self.statements[k].note, "").split(".")[0]

    def cycles(self) -> list[list[str]]:
        state: dict[str, int] = {}
        stack: list[str] = []
        found: list[list[str]] = []

        def visit(v: str) -> None:
            state[v] = 1
            stack.append(v)
            for w in self.deps(v):
                if state.get(w) == 1:
                    found.append([*stack[stack.index(w) :], w])
                elif w not in state:
                    visit(w)
            stack.pop()
            state[v] = 2

        for v in self.order:
            if v not in state:
                visit(v)
        return found


def _section_notes() -> list[vault.Note]:
    """Нотатки-параграфи в порядку курсу."""
    order = {nid: k for k, nid in enumerate(course.all_nodes())}
    notes = [n for n in vault.notes() if n.meta.get("type") == "section"]
    return sorted(notes, key=lambda n: order.get(n.meta.get("node"), len(order)))


def graph() -> Graph:
    statements: dict[str, Statement] = {}
    order: list[str] = []
    refs: list[Ref] = []
    unlabeled: list[tuple[str, int, str]] = []
    duplicates: list[tuple[str, str]] = []
    node_of: dict[str, str] = {}
    sections = {n.name for n in _section_notes()}
    for note in [*_section_notes(), *(n for n in vault.notes() if n.name not in sections)]:
        p = parse(note.name, note.body)
        if note.name in sections:
            node_of[note.name] = note.meta.get("node", "")
            for s in p.statements:
                statements.setdefault(s.key, s)
                order.append(s.key)
            unlabeled += p.unlabeled
        seen: set[str] = set()
        for label, _ in p.labels:
            if label in seen:
                duplicates.append((label, note.name))
            seen.add(label)
        refs += p.refs
    names = {p.stem for p in paths.VAULT.rglob("*.md")}
    return Graph(statements, order, refs, unlabeled, duplicates, names, node_of)


def label_index() -> dict[str, set[str]]:
    """Нотатка → її мітки, для всіх міток у vault (не лише тверджень)."""
    return {n.name: {lb for lb, _ in parse(n.name, n.body).labels} for n in vault.notes()}
