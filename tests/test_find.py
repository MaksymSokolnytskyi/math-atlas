"""mathkit find: пошук по твердженнях, поняттях і вузлах у всіх треках."""

from mathkit import find


def test_finds_statement_with_ready_link():
    hits = find.search("choice", kind="axiom")
    assert [h.link for h in hits] == ["[[an.01.02 Maps. Functions#^ax-choice|Аксіома вибору]]"]


def test_finds_across_tracks_and_concepts():
    hits = find.search("ізоморфізм")
    assert {h.where.split(".")[0] for h in hits} >= {"al", "concepts"}


def test_finds_future_nodes_and_filters_by_track():
    assert "al.08.04" in [
        h.where for h in find.search("grassmann")
    ]  # майбутній вузол (алгебра Грассмана)
    assert all(h.where.startswith("an.") for h in find.search("sup", track="an"))
