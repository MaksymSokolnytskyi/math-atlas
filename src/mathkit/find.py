"""Пошук по всій базі: твердження з мітками, нотатки-поняття, вузли курсу — у всіх треках.

Навіщо: щоб, пишучи нову нотатку, послатися на вже доведене, а не передоводити. Кожен знайдений
результат несе готове посилання `[[Нотатка#^мітка|назва]]` для вставки.
"""

from __future__ import annotations

from dataclasses import dataclass

from mathkit import course, refs, vault


@dataclass(frozen=True)
class Hit:
    what: str  # тип твердження, «поняття» або «вузол»
    where: str  # id вузла / «concepts»
    link: str  # готове посилання Obsidian
    text: str  # де знайшли (повна назва)


def _match(words: list[str], *fields: object) -> bool:
    hay = " ".join(str(f) for f in fields if f).lower()
    return all(w in hay for w in words)


def search(query: str, *, kind: str | None = None, track: str | None = None) -> list[Hit]:
    words = query.lower().split()
    hits: list[Hit] = []
    g = refs.graph()
    for k in g.order:
        s = g.statements[k]
        nid = g.node_of.get(s.note, "")
        if kind and s.kind != kind:
            continue
        if track and not nid.startswith(track + "."):
            continue
        if _match(words, s.label, s.title, s.note, nid):
            hits.append(Hit(s.kind, nid, f"[[{s.note}#^{s.label}|{s.short}]]", s.title))
    if kind in (None, "concept") and not track:
        for n in vault.notes():
            if "concepts" not in n.path.parts:
                continue
            m = n.meta
            if _match(words, n.name, m.get("uk"), m.get("ru"), m.get("fr"), *m.get("aliases", [])):
                hits.append(Hit("поняття", "concepts", f"[[{n.name}]]", m.get("uk", "")))
    if kind in (None, "node"):
        for node in course.all_nodes().values():
            if track and not node.id.startswith(track + "."):
                continue
            if _match(words, node.id, node.uk, node.en):
                status = f"[{node.status}]"
                hits.append(
                    Hit("вузол", node.id, f"[[{node.note.stem}|{node.id}]]", f"{node.uk} {status}")
                )
    return hits
