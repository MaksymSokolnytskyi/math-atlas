"""Перевірки цілісності проєкту: `mathkit check`. Помилка (error) ламає CI, попередження (warn) — ні."""

from __future__ import annotations

import subprocess
from collections import Counter
from dataclasses import dataclass

from mathkit import catalog, course, paths, toc, vault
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
    return _library() + _course() + _figures() + _notes() + _git()
