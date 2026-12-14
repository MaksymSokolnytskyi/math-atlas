"""Похідні сторінки vault: _progress.md, _figures.md, _glossary.md.

Їх не правлять руками: джерела — course/*.yaml, реєстр рисунків і frontmatter нотаток-понять.
"""

from __future__ import annotations

from collections import Counter
from pathlib import Path

from mathkit import course, paths, vault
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


def all_pages() -> list[Path]:
    return [progress(), figures(), glossary()]
