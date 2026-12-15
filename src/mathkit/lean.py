"""Зв'язок нотаток із формалізацією в Lean: які декларації є в lean/ і які названо в нотатках."""

from __future__ import annotations

import re
from functools import cache

from mathkit import paths, vault

_NS = re.compile(r"^namespace\s+(\S+)")
_END = re.compile(r"^end\s+(\S+)")
_DECL = re.compile(
    r"^(?:noncomputable\s+)?(?:theorem|lemma|def|abbrev|instance|structure|class|inductive)\s+([^\s:(\[{]+)"
)
_LEAN_BLOCK = re.compile(r"^>\s*\[!lean\]")
_NAME = re.compile(r"`(Atlas\.[\w.']+)`")


@cache
def declarations() -> frozenset[str]:
    """Повні імена декларацій у lean/MathAtlas (за namespace … end)."""
    out: set[str] = set()
    for f in sorted((paths.LEAN / "MathAtlas").rglob("*.lean")):
        stack: list[str] = []
        for line in f.read_text(encoding="utf-8").splitlines():
            if m := _NS.match(line):
                stack.append(m[1])
            elif (m := _END.match(line)) and stack and stack[-1] == m[1]:
                stack.pop()
            elif m := _DECL.match(line):
                out.add(".".join([*stack, m[1]]))
    return frozenset(out)


def cited(note: vault.Note) -> list[tuple[int, str]]:
    """(рядок, ім'я) для кожного `Atlas.…` у блоках [!lean]."""
    out: list[tuple[int, str]] = []
    inside = False
    for k, line in enumerate(note.body.splitlines()):
        if _LEAN_BLOCK.match(line):
            inside = True
        elif not line.startswith(">"):
            inside = False
        if inside:
            out += [(k + 1, n) for n in _NAME.findall(line)]
    return out
