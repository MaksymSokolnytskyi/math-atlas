"""Мітки тверджень і каскад: розбір нотатки, прив'язка доведень, цикли."""

from mathkit import refs

NOTE = """\
> [!axiom] Об'ємність · *Extensionality*
> ...

^ax-ext

> [!def] Доповнення (*complement*)
> *Спирається на:* [[#^ax-ext|об'ємність]]

^def-compl

> [!thm] Де Морган · (I, 1; 1) · *De Morgan*
> $\\complement(A\\cap B) = \\complement A\\cup\\complement B$

^thm-dm

> [!proof]- Доведення
> 1. ... — *[[#^def-compl|доповнення]], [[Other#^def-union|об'єднання]]*

Проза між блоками.

> [!proof]- Чуже доведення
> [[#^ax-ext|не має приліпитись]]

> [!thm] Без мітки
> ...
"""


def test_parse_statements_and_proof_attachment():
    p = refs.parse("N", NOTE)
    assert [s.label for s in p.statements] == ["ax-ext", "def-compl", "thm-dm"]
    dm = p.statements[2]
    assert dm.short == "Де Морган"
    # залежності з доведення, що йде одразу за теоремою, — теоремі; посилання без нотатки — у ту саму
    assert {(r.target_note, r.label) for r in dm.deps} == {
        ("N", "def-compl"),
        ("Other", "def-union"),
    }
    # доведення після прози ні до чого не приліплюється
    assert all(r.label != "ax-ext" for r in dm.deps)
    assert p.unlabeled == [("N", 24, "thm")]


def test_short_title_strips_formulas_links_and_english():
    s = refs.Statement("N", "def-x", "def", "Множина відображень $F^E$, сім'ї (*set of maps*)", 1)
    assert s.short == "Множина відображень, сім'ї"
    s = refs.Statement(
        "N", "thm-x", "thm", "Односторонні обернені → [[Left and right inverses]]", 1
    )
    assert s.short == "Односторонні обернені"


def test_cycles_detected():
    a = refs.Statement("N", "a", "thm", "A", 1, [refs.Ref("N", "N", "b", 2)])
    b = refs.Statement("N", "b", "thm", "B", 3, [refs.Ref("N", "N", "a", 4)])
    g = refs.Graph({"N#a": a, "N#b": b}, ["N#a", "N#b"], [], [], [], {"N"}, {"N": "an.01.01"})
    assert g.cycles() == [["N#a", "N#b", "N#a"]]
    assert g.used_by("N#a") == ["N#b"]


def test_vault_cascade_is_consistent():
    g = refs.graph()
    assert not g.duplicates
    assert not g.cycles()
    maps = "an.01.02 Maps. Functions"
    assert f"{maps}#ax-choice" in g.deps(f"{maps}#thm-one-sided-inverses")


def test_same_label_in_two_notes_is_fine():
    """Мітки локальні для нотатки: ^def-x в A і в B — різні твердження."""
    a = refs.parse("A", "> [!def] X\n> ...\n\n^def-x\n")
    b = refs.parse(
        "B", "> [!thm] Y\n> Із [[A#^def-x|X]]\n\n^thm-y\n\n> [!def] X\n> ...\n\n^def-x\n"
    )
    st = {s.key: s for s in [*a.statements, *b.statements]}
    assert set(st) == {"A#def-x", "B#thm-y", "B#def-x"}
    g = refs.Graph(st, list(st), [], [], [], {"A", "B"}, {"A": "an.01.01", "B": "al.01.01"})
    assert g.deps("B#thm-y") == ["A#def-x"]
    assert g.track_of("B#thm-y") == "al"
