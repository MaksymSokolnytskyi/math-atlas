"""Чек-лист «Перевірка», блоки [!verify] і посилання на Lean."""

from pathlib import Path

from mathkit import lean, review, vault

NOTE = """\
> [!verify] с. 15, (I, 2; 3₂)
> текст

^verify-p15

> [!verify] Терміни на с. 17–19
> ...

## Перевірка

- [x] перевірено
- [ ] [[#^thm-x|теорема]], крок 2

## Відкриті питання

- [ ] це не пункт перевірки
"""


def test_parse_checklist_and_verify_blocks():
    items, verifies, has = review.parse(vault.Note(Path("N.md"), {}, NOTE))
    assert has
    assert [(i.done, i.text) for i in items] == [
        (True, "перевірено"),
        (False, "[[#^thm-x|теорема]], крок 2"),
    ]
    assert [(v.label, v.pages) for v in verifies] == [("verify-p15", (15,)), (None, (17, 18, 19))]


def test_globalize_links():
    assert review.globalize("[[#^a|x]] і [[Other#^b]]", "N") == "[[N#^a|x]] і [[Other#^b]]"


def test_lean_citations_exist():
    decls = lean.declarations()
    assert "Atlas.An0103.classes_eq_or_disjoint" in decls
    for note in vault.notes():
        for _, name in lean.cited(note):
            assert name in decls, (note.name, name)
