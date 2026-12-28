import itertools

import pytest

from mathkit import catalog, course, toc
from tests.conftest import requires_pdf


def test_volume_ids_unique():
    ids = [v.id for b in catalog.load().values() for v in b.volumes]
    assert len(ids) == len(set(ids))


def test_pdf_page_offset(schwartz1):
    # звірено вручну: с. 107 (початок §12 гл. II) лежить на 108-й сторінці PDF
    assert schwartz1.pdf_page(107) == 108
    with pytest.raises(ValueError):
        schwartz1.pdf_page(10_000)


def test_unknown_offset_is_explicit():
    with pytest.raises(ValueError, match="page_offset"):
        catalog.volume("zorich-1").pdf_page(10)


def test_toc_sections_tile_the_volume():
    """§ ідуть підряд без дірок; сусідні мають рівно одну спільну сторінку."""
    for vid in ("schwartz-1", "schwartz-2"):
        t = toc.load(catalog.volume(vid).toc_file)
        secs = list(t.sections.values())
        assert all(s.length > 0 for s in secs)
        assert all(b.first == a.last for a, b in itertools.pairwise(secs))


def test_shared_page_between_sections():
    """Звірено зі сканом: §1 гл. I закінчується на с. 11, §2 — на с. 17 (там же починаються §2 і §3)."""
    t = toc.load(catalog.volume("schwartz-1").toc_file)
    assert (t.section(1, 1).first, t.section(1, 1).last) == (9, 11)
    assert (t.section(1, 2).first, t.section(1, 2).last) == (11, 17)


def test_every_course_node_resolves():
    nodes = course.all_nodes()
    assert len(course.load("analysis")) == 63  # 62 § Шварца + додаток про Фур'є
    assert len(course.load("algebra")) == 74  # 12 глав Вінберга
    assert len(course.load("ode")) == 36  # § Арнольда, нумерація наскрізна
    assert len(course.load("complex")) == 14  # частина 1 Шабата, нумерація наскрізна
    assert len(nodes) == 63 + 74 + 36 + 14
    for n in nodes.values():
        assert n.sources(), n.id


def test_fixed_point_node():
    n = course.node("an.02.12")
    (s,) = n.sources()
    assert (s.volume.id, s.first, s.last) == (
        "schwartz-1",
        107,
        110,
    )  # 110 — початок §13, спільна сторінка
    assert n.note.name == "an.02.12 Fixed-point theorem.md"  # префікс треку — назви унікальні


def test_note_paths_are_ascii():
    for n in course.all_nodes().values():
        rel = n.note.relative_to(n.chapter.folder.parent.parent).as_posix()
        assert rel.isascii(), rel


@requires_pdf("schwartz-1")
def test_render_page(tmp_path, monkeypatch):
    from mathkit import pages, paths

    monkeypatch.setattr(paths, "PAGES_CACHE", tmp_path)
    (png,) = pages.render("schwartz-1", 107, zoom=0.3)
    assert png.exists() and png.stat().st_size > 1000
