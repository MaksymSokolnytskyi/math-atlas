import os

import pytest

from mathkit import course
from mathkit.figures import EXT, discover
from mathkit.figures import build as fbuild

PARTS = 4  # частини незалежні, тож їх можна проганяти в окремих процесах одночасно
# скільки процесів на частину: без змінної — усі ядра (частини йдуть одна за одною)
JOBS = int(os.environ.get("MATHKIT_TEST_JOBS", "0")) or None


def test_registry_points_to_real_nodes():
    nodes = course.all_nodes()
    registry = discover()
    assert registry, "реєстр порожній"
    for spec in registry.values():
        assert spec.node in nodes, spec.id
        assert spec.kind in EXT


@pytest.mark.parametrize("part", range(PARTS))
def test_build_is_cached_and_deterministic(tmp_path, part):
    ids = [i for i, s in discover().items() if s.kind == "svg"][part::PARTS]
    assert ids
    first = fbuild.build(ids, out_dir=tmp_path, jobs=JOBS)
    assert {st for _, st in first} == {"built"}
    snapshot = {p.name: p.read_bytes() for p in tmp_path.glob("*.svg")}

    assert {st for _, st in fbuild.build(ids, out_dir=tmp_path)} == {"cached"}

    fbuild.build(ids, out_dir=tmp_path, force=True, jobs=JOBS)
    again = {p.name: p.read_bytes() for p in tmp_path.glob("*.svg")}
    assert again == snapshot, "повторна збірка дала інші байти — рисунок не відтворюваний"
