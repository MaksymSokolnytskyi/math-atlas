"""Похідні сторінки vault: _progress.md, _figures.md, _glossary.md.

Їх не правлять руками: джерела — course/*.yaml, реєстр рисунків і frontmatter нотаток-понять.
"""

from __future__ import annotations

import re
from collections import Counter
from pathlib import Path

from mathkit import course, paths, refs, review, vault
from mathkit.figures import build as fbuild
from mathkit.figures import discover

STATUS_LABEL = {"todo": "—", "reading": "читаю", "drafted": "чернетка", "verified": "✓ перевірено"}
HEADER = "*Згенеровано `mathkit gen`. Похідна сторінка — правити джерела, не її.*\n"


def _write(name: str, body: str) -> Path:
    path = paths.VAULT / name
    path.write_text(body, encoding="utf-8")
    return path


def _sources_cell(node: course.Node) -> tuple[str, int]:
    cells, total = [], 0
    for s in node.sources():
        cells.append(f"{s.volume.id} с. {s.first}–{s.last}")
        total += s.length
    return "; ".join(cells), total


def _pages(node: course.Node) -> set[tuple[str, int]]:
    return {(s.volume.id, p) for s in node.sources() for p in range(s.first, s.last + 1)}


def progress() -> Path:
    lines = ["---", "tags: [moc, generated]", "---", "", "# Прогрес", "", HEADER]
    for track in course.tracks():
        nodes = course.load(track)
        lines += ["", f"## {course.title(track)}", ""]
        if not nodes:
            lines.append(f"*Хребет ще порожній — див. course/{track}.yaml.*")
            continue
        counts = Counter(n.status for n in nodes)
        # Сусідні § ділять сторінку, тож рахуємо унікальні (том, сторінка), а не суму довжин.
        total_pages = len(set().union(*(_pages(n) for n in nodes)))
        done_nodes = [n for n in nodes if n.status in ("drafted", "verified")]
        done = len(set().union(*(_pages(n) for n in done_nodes)))
        lines.append(
            f"**{len(nodes)} §, {total_pages} с.** · пройдено {done} с. "
            f"({100 * done / total_pages:.1f}%) · "
            + " · ".join(f"{STATUS_LABEL[s]}: {counts.get(s, 0)}" for s in course.STATUSES)
        )
        chapter = None
        for n in nodes:
            if n.chapter != chapter:
                chapter = n.chapter
                lines += ["", f"### {chapter.n}. {chapter.uk} · *{chapter.en}*", ""]
                lines += ["| § | Тема | Джерело | Обсяг | Статус |", "|---|---|---|--:|---|"]
            src, length = _sources_cell(n)
            label = f"[[{n.note.stem}\\|{n.number}]]" if n.note.exists() else n.number
            lines.append(f"| {label} | {n.uk} | {src} | {length} | {STATUS_LABEL[n.status]} |")
    return _write("_progress.md", "\n".join(lines) + "\n")


def figures() -> Path:
    registry = discover()
    manifest = fbuild.load_manifest()
    lines = ["---", "tags: [moc, generated]", "---", "", "# Рисунки", "",
             HEADER, "",
             "| Рисунок | Вузол | Тип | Опис | Джерело |", "|---|---|---|---|---|"]  # fmt: skip
    for spec in sorted(registry.values(), key=lambda s: s.id):
        built = "" if spec.id in manifest else " ⚠ не зібрано"
        src = spec.module_file.relative_to(paths.ROOT).as_posix()
        lines.append(
            f"| `{spec.id}`{built} | {spec.node} | {spec.kind} | {spec.caption} | `{src}` |"
        )
    return _write("_figures.md", "\n".join(lines) + "\n")


def glossary() -> Path:
    rows = []
    for note in vault.notes(paths.VAULT / "concepts"):
        m = note.meta
        if m.get("type") in {"def", "thm", "lemma", "prop"}:
            uk = m.get("uk") or note.name
            rows.append((uk, note.name, m.get("ru", ""), m.get("fr", ""), m["type"]))
    lines = ["---", "tags: [moc, generated]", "---", "", "# Глосарій", "",
             HEADER, "",
             "Збирається з нотаток у `concepts/`: ім'я файлу — English, поля `uk`, `ru`, `fr` — з frontmatter.", ""]  # fmt: skip
    if rows:
        lines += ["| Українською | English | Русский | Français | Тип |", "|---|---|---|---|---|"]
        lines += [
            f"| [[{en}\\|{uk}]] | *{en}* | {ru} | {fr} | {t} |"
            for uk, en, ru, fr, t in sorted(rows)
        ]
    else:
        lines.append("*Поки порожньо: з'явиться з першими нотатками-поняттями.*")
    return _write("_glossary.md", "\n".join(lines) + "\n")


KIND_LABEL = {"axiom": "аксіома", "def": "озн.", "thm": "теорема", "lemma": "лема",
              "prop": "твердж.", "cor": "наслідок"}  # fmt: skip


def _mid(label: str) -> str:
    return re.sub(r"[^A-Za-z0-9_]", "_", label)


def cascade() -> Path:
    g = refs.graph()
    lines = ["---", "tags: [moc, generated]", "---", "", "# Каскад", "", HEADER, "",
             "Як одне будується на іншому. Стрілка $A \\to B$: «$B$ спирається на $A$» — "
             "посилання на $A$ стоїть у формулюванні або доведенні $B$. "
             "Мітки й посилання — див. `src/mathkit/refs.py`.", ""]  # fmt: skip
    if not g.order:
        lines.append("*Поки порожньо.*")
        return _write("_cascade.md", "\n".join(lines) + "\n")
    nodes = course.all_nodes()
    by_note: dict[str, list[str]] = {}
    for k in g.order:
        by_note.setdefault(g.statements[k].note, []).append(k)

    def sid(k: str) -> str:
        s = g.statements[k]
        return _mid(f"{g.node_of.get(s.note) or s.note}_{s.label}")

    def heading(note: str) -> str:
        nid = g.node_of.get(note, "")
        return f"{nid} {nodes[nid].uk}" if nid in nodes else note

    lines += ["```mermaid", "flowchart TB"]
    for note, keys in by_note.items():
        lines.append(f'  subgraph {_mid(g.node_of.get(note) or note)}["{heading(note)}"]')
        for k in keys:
            s = g.statements[k]
            lines.append(f'    {sid(k)}["{KIND_LABEL[s.kind]}: {s.short}"]:::{s.kind}')
        lines.append("  end")
    for k in g.order:
        for d in g.deps(k):
            lines.append(f"  {sid(d)} --> {sid(k)}")
    lines += [
        "  classDef axiom fill:#f3ead7,stroke:#b08a2e",
        "  classDef def fill:#e6eef6,stroke:#2f5d8a",
        "  classDef thm fill:#ececec,stroke:#2b2b2b,stroke-width:2px",
        "  classDef lemma fill:#ececec,stroke:#2b2b2b",
        "  classDef prop fill:#ececec,stroke:#2b2b2b",
        "  classDef cor fill:#f4f4f4,stroke:#2b2b2b",
        "```",
    ]

    def link(k: str) -> str:
        s = g.statements[k]
        return f"[[{s.note}#^{s.label}\\|{s.short}]]"

    for note, keys in by_note.items():
        lines += ["", f"## [[{note}\\|{heading(note)}]]", "",
                  "| Твердження | Тип | Спирається на | Використовується в |", "|---|---|---|---|"]  # fmt: skip
        for k in keys:
            deps = ", ".join(link(d) for d in g.deps(k)) or "—"
            used = ", ".join(link(u) for u in g.used_by(k)) or "—"
            lines.append(f"| {link(k)} | {KIND_LABEL[g.statements[k].kind]} | {deps} | {used} |")
    return _write("_cascade.md", "\n".join(lines) + "\n")
    nodes = course.all_nodes()
    by_note: dict[str, list[str]] = {}
    for label in g.order:
        by_note.setdefault(g.statements[label].note, []).append(label)

    lines += ["```mermaid", "flowchart TB"]
    for note, labels in by_note.items():
        nid = g.node_of.get(note, "")
        title = f"§{nodes[nid].number} {nodes[nid].uk}" if nid in nodes else note
        lines.append(f'  subgraph {_mid(nid or note)}["{title}"]')
        for label in labels:
            s = g.statements[label]
            lines.append(f'    {_mid(label)}["{KIND_LABEL[s.kind]}: {s.short}"]:::{s.kind}')
        lines.append("  end")
    for label in g.order:
        for d in g.deps(label):
            lines.append(f"  {_mid(d)} --> {_mid(label)}")
    lines += [
        "  classDef axiom fill:#f3ead7,stroke:#b08a2e",
        "  classDef def fill:#e6eef6,stroke:#2f5d8a",
        "  classDef thm fill:#ececec,stroke:#2b2b2b,stroke-width:2px",
        "  classDef lemma fill:#ececec,stroke:#2b2b2b",
        "  classDef prop fill:#ececec,stroke:#2b2b2b",
        "  classDef cor fill:#f4f4f4,stroke:#2b2b2b",
        "```",
    ]

    def link(label: str) -> str:
        s = g.statements[label]
        return f"[[{s.note}#^{label}\\|{s.short}]]"

    for note, labels in by_note.items():
        nid = g.node_of.get(note, "")
        title = f"§{nodes[nid].number} {nodes[nid].uk}" if nid in nodes else note
        lines += ["", f"## [[{note}\\|{title}]]", "",
                  "| Твердження | Тип | Спирається на | Використовується в |", "|---|---|---|---|"]  # fmt: skip
        for label in labels:
            deps = ", ".join(link(d) for d in g.deps(label)) or "—"
            used = ", ".join(link(u) for u in g.used_by(label)) or "—"
            lines.append(
                f"| {link(label)} | {KIND_LABEL[g.statements[label].kind]} | {deps} | {used} |"
            )
    return _write("_cascade.md", "\n".join(lines) + "\n")


def verify() -> Path:
    rs = [r for r in review.reviews() if r.items or r.verifies]
    total = sum(len(r.items) for r in rs)
    left = sum(len(r.open_items) for r in rs)
    lines = ["---", "tags: [moc, generated]", "---", "", "# Перевірка", "", HEADER, "",
             "Усе, що чекає твоєї перевірки, по всіх нотатках. Галочки ставиш **у самій нотатці** "
             "(розділ «Перевірка»), а тут видно, що лишилось. Сторінки скану для звірки готує "
             "`uv run mathkit review <вузол> --render`. Коли в нотатці все закрито — статус вузла "
             "в `course/` можна міняти на `verified`.", "",
             f"**Відкрито {left} з {total} пунктів.**", "",
             "| § | Статус | Відкрито | Звірка зі сканом |", "|---|---|--:|---|"]  # fmt: skip
    for r in rs:
        num = f"§{r.node.number}" if r.node else r.note.name
        status = STATUS_LABEL.get(r.node.status, "?") if r.node else "?"
        pages = ", ".join(map(str, r.pages)) or "—"
        lines.append(
            f"| [[{r.note.name}#{review.SECTION}\\|{num}]] | {status} | "
            f"{len(r.open_items)} / {len(r.items)} | с. {pages} |"
        )
    for r in rs:
        if not r.open_items:
            continue
        title = f"§{r.node.number} {r.node.uk}" if r.node else r.note.name
        nid = r.node.id if r.node else ""
        lines += ["", f"## {title}", ""]
        if r.pages:
            lines.append(f"Сторінки скану: с. {', '.join(map(str, r.pages))} · "
                         f"`uv run mathkit review {nid} --render`")  # fmt: skip
            lines.append("")
        for it in r.open_items:
            lines.append(f"- ☐ {review.globalize(it.text, r.note.name)}")
    return _write("_verify.md", "\n".join(lines) + "\n")


def all_pages() -> list[Path]:
    return [progress(), figures(), glossary(), cascade(), verify()]
