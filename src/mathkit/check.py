"""Перевірки цілісності проєкту: `mathkit check`. Помилка (error) ламає CI, попередження (warn) — ні."""

from __future__ import annotations

import re
import subprocess
from collections import Counter
from dataclasses import dataclass

from mathkit import catalog, course, lean, paths, refs, review, toc, vault
from mathkit.figures import SKIPPED, discover
from mathkit.figures import build as fbuild

MAX_TRACKED_MB = 5


@dataclass(frozen=True)
class Problem:
    level: str  # "error" | "warn"
    where: str
    what: str


def _library() -> list[Problem]:
    out: list[Problem] = []
    for vol in catalog.volumes().values():
        if vol.toc_file is not None:
            if not vol.toc_file.exists():
                out.append(Problem("error", vol.id, f"немає змісту {vol.toc_file.name}"))
            else:
                toc.load(vol.toc_file)  # падає, якщо зміст непослідовний
        if not vol.available:
            out.append(Problem("warn", vol.id, "PDF не знайдено локально (у CI це нормально)"))
    return out


def _course() -> list[Problem]:
    out: list[Problem] = []
    for track in course.tracks():
        nodes = course.load(track)
        for nid, c in Counter(n.id for n in nodes).items():
            if c > 1:
                out.append(Problem("error", nid, "вузол оголошено кілька разів"))
        for n in nodes:
            try:
                n.sources()
            except (KeyError, ValueError) as e:
                out.append(Problem("error", n.id, str(e)))
    return out


def _figures() -> list[Problem]:
    out: list[Problem] = []
    registry = discover()
    nodes = course.all_nodes()
    manifest = fbuild.load_manifest()
    shared = fbuild.shared_digest()
    for spec in registry.values():
        if spec.node not in nodes:
            out.append(Problem("error", spec.id, f"вузол '{spec.node}' не існує в course/"))
        entry = manifest.get(spec.id)
        if entry is None or not (paths.ASSETS / spec.filename).exists():
            out.append(Problem("error", spec.id, "не зібрано — mathkit build"))
        elif entry["hash"] != fbuild.source_hash(spec, shared):
            out.append(Problem("warn", spec.id, "джерело змінилось після збірки — mathkit build"))
    for module, why in SKIPPED.items():
        out.append(Problem("warn", module, why))

    embedded: set[str] = set()
    for note in vault.notes():
        for target in note.embeds:
            embedded.add(target)
            if not (paths.ASSETS / target).exists():
                out.append(
                    Problem("error", note.name, f"вставка ![[{target}]] без файлу в assets/")
                )
    for spec in registry.values():
        if spec.filename not in embedded:
            out.append(Problem("warn", spec.id, "рисунок ніде не вставлений"))
    return out


def _notes() -> list[Problem]:
    out: list[Problem] = []
    nodes = course.all_nodes()
    for note in vault.notes():
        nid = note.meta.get("node")
        if nid is None:
            continue
        if nid not in nodes:
            out.append(Problem("error", note.name, f"node: {nid} — такого вузла немає"))
        elif note.meta.get("type") == "section" and note.path != nodes[nid].note:
            out.append(
                Problem("warn", note.name, f"лежить не там, де чекає course: {nodes[nid].note}")
            )
        # Рисунок усередині колаута: тема Olivier's робить абзаци такого колаута сіткою
        # (див. mathkit.css), і текст розсипається на колонки. Рисунок — окремим рядком після.
        # Виняток — згорнутий розв'язок задачі: там рисунок не має спойлерити.
        kind = None
        for k, line in enumerate(note.body.splitlines(), 1):
            if m := re.match(r">\s*\[!(\w+)\]", line):
                kind = m[1]
            elif not line.startswith(">"):
                kind = None
            if re.match(r">\s*!\[\[", line) and kind != "solution":
                out.append(
                    Problem(
                        "warn", note.name, f"р. {k}: рисунок усередині колаута — винеси за нього"
                    )
                )
    return out


_LINK = re.compile(r"(?<!!)\[\[([^\]|#]*)")
_CODE_OR_MATH = re.compile(r"`[^`\n]*`|\$\$.*?\$\$|\$[^$\n]*\$", re.DOTALL)


def _links() -> list[Problem]:
    """Посилання [[Нотатка]] / [[Нотатка|текст]] на нотатку, якої немає (з міткою #^… їх ловить
    _refs). Посилання на ще не написаний вузол курсу ([[an.04.04 …]]) — свідоме, не помилка."""
    out: list[Problem] = []
    all_notes = list(vault.notes())
    names = {n.name for n in all_notes} | {p.stem for p in paths.VAULT.rglob("*.md")}
    future = {nid for nid, node in course.all_nodes().items() if not node.note.exists()}
    for note in all_notes:
        if note.name.startswith("_"):  # похідні сторінки
            continue
        body = _CODE_OR_MATH.sub("", note.body)
        for m in _LINK.finditer(body):
            target = m[1].strip().rstrip("\\")
            if not target or target in names or target.split(" ", 1)[0] in future:
                continue
            line = note.body.count("\n", 0, note.body.find(m[0])) + 1
            out.append(Problem("error", note.name, f"р. {line}: немає нотатки '{target}'"))
    return out


def _refs() -> list[Problem]:
    out: list[Problem] = []
    g = refs.graph()
    index = refs.label_index()
    for label, note in g.duplicates:
        out.append(Problem("error", note, f"мітка ^{label} повторюється в цій нотатці"))
    for r in g.refs:
        if r.target_note not in g.note_names:
            out.append(Problem("error", r.note, f"р. {r.line}: немає нотатки '{r.target_note}'"))
        elif r.label not in index.get(r.target_note, set()):
            elsewhere = sorted(n for n, labels in index.items() if r.label in labels)
            where = f" (є в: {', '.join(elsewhere)})" if elsewhere else ""
            out.append(
                Problem(
                    "error", r.note, f"р. {r.line}: у '{r.target_note}' немає ^{r.label}{where}"
                )
            )
    for note, line, kind in g.unlabeled:
        out.append(Problem("warn", note, f"р. {line}: [!{kind}] без мітки ^{refs.PREFIX[kind]}-…"))
    for cyc in g.cycles():
        out.append(Problem("error", cyc[0], "цикл залежностей: " + " → ".join(cyc)))
    # «Посилання вперед» має сенс лише всередині треку: там порядок повний (порядок книги).
    # Між треками порядку немає — аналіз може спиратися на алгебру і навпаки; від хаосу
    # береже лише перевірка циклів вище.
    position = {nid: k for k, nid in enumerate(course.all_nodes())}
    for k in g.order:
        s = g.statements[k]
        here = position.get(g.node_of.get(s.note, ""), -1)
        for d in g.deps(k):
            if g.track_of(d) != g.track_of(k):
                continue
            there = position.get(g.node_of.get(g.statements[d].note, ""), -1)
            if there > here:
                out.append(
                    Problem(
                        "warn", s.note, f"^{s.label} спирається на пізніше {d} (посилання вперед)"
                    )
                )
    return out


def _review() -> list[Problem]:
    out: list[Problem] = []
    for r in review.reviews():
        status = r.node.status if r.node else None
        if status in ("drafted", "verified") and not r.has_section:
            out.append(Problem("warn", r.note.name, f"немає розділу «## {review.SECTION}»"))
        for v in r.verifies:
            if v.label is None:
                out.append(
                    Problem("warn", r.note.name, f"р. {v.line}: [!verify] без мітки ^verify-…")
                )
        if status == "verified" and r.open_items:
            out.append(
                Problem(
                    "error",
                    r.note.name,
                    f"статус verified, але відкрито {len(r.open_items)} пунктів",
                )
            )
    return out


def _lean() -> list[Problem]:
    decls = lean.declarations()
    out: list[Problem] = []
    for note in vault.notes():
        for line, name in lean.cited(note):
            if name not in decls:
                out.append(Problem("error", note.name, f"р. {line}: у lean/ немає `{name}`"))
    return out


def _git() -> list[Problem]:
    try:
        files = (
            subprocess.run(
                ["git", "ls-files", "-z"], cwd=paths.ROOT, capture_output=True, check=True
            )
            .stdout.decode("utf-8")
            .split("\0")
        )
    except (OSError, subprocess.CalledProcessError):
        return [Problem("warn", "git", "не вдалося прочитати git ls-files")]
    out: list[Problem] = []
    for f in filter(None, files):
        p = paths.ROOT / f
        if p.suffix.lower() in {".pdf", ".djvu", ".epub"}:
            out.append(Problem("error", f, "книга під контролем git — її не можна публікувати"))
        elif p.exists() and p.stat().st_size > MAX_TRACKED_MB * 2**20:
            out.append(Problem("error", f, f"файл більший за {MAX_TRACKED_MB} МБ у git"))
    return out


def run() -> list[Problem]:
    checks = (_library, _course, _figures, _notes, _links, _refs, _review, _lean, _git)
    return [p for c in checks for p in c()]
