"""§11.4 Вінберга (с. 504–516): групова алгебра, характери, ортогональність, розклади; задачі."""

import itertools
import math

import numpy as np
import pytest

from mathkit.core import characters as C


def _on_classes(operators, group):
    out = np.zeros(5)
    for g, r in zip(group, operators, strict=True):
        out[C.cycle_type(g)] = np.trace(r)
    return np.round(out, 9).tolist()


def _multiplicities(chi):
    return [
        round(float(C.inner(chi, np.trace(r, axis1=1, axis2=2)).real), 6)
        for r in C.s4_irreducibles().values()
    ]


def test_thm1_group_algebra_is_semisimple():
    group = C.permutation_group([(1, 0, 2), (1, 2, 0)])
    trace = [
        [sum(C.multiply(C.multiply(g, h), x) == x for x in group) for h in group] for g in group
    ]
    assert abs(np.linalg.det(np.array(trace, float))) == pytest.approx(6**6)
    # характеристика 3 ділить порядок: визначник нуль за модулем 3
    assert round(abs(np.linalg.det(np.array(trace, float)))) % 3 == 0


@pytest.mark.parametrize(
    ("generators", "dims"),
    [
        ([(1, 0, 2), (1, 2, 0)], [1, 1, 2]),
        ([(1, 0, 2, 3), (1, 2, 3, 0)], [1, 1, 2, 3, 3]),
        ([(1, 2, 0, 3, 4), (1, 2, 3, 4, 0)], [1, 3, 3, 4, 5]),
        ([(1, 2, 3, 4, 5, 0)], [1] * 6),
        ([(1, 2, 3, 4, 0), (0, 4, 3, 2, 1)], [1, 1, 2, 2]),
    ],
)
def test_thm2_3_character_tables(generators, dims):
    group = C.permutation_group(generators)
    table, sizes = C.character_table(group)
    assert np.allclose(np.abs(table[:, 0]), dims)
    assert sum(d * d for d in dims) == len(group)
    assert len(dims) == len(sizes)
    scaled = table * np.sqrt(sizes / len(group))
    assert np.allclose(scaled @ scaled.conj().T, np.eye(len(dims)), atol=1e-9)


def test_table_of_a5_contains_the_golden_ratio():
    table, _ = C.character_table(C.permutation_group([(1, 2, 0, 3, 4), (1, 2, 3, 4, 0)]))
    golden = (1 + math.sqrt(5)) / 2
    assert np.abs(table.real - golden).min() < 1e-9
    assert np.abs(table.real - (1 - golden)).min() < 1e-9


def test_example_6_table_of_s4():
    group, tetra, _ = C.s4()
    irr = C.s4_irreducibles()
    for r in irr.values():
        for a, b in ((3, 17), (8, 20), (5, 5)):
            k = group.index(C.multiply(group[a], group[b]))
            assert np.allclose(r[a] @ r[b], r[k])
    assert {k: _on_classes(r, group) for k, r in irr.items()} == {
        "R1": [1, 1, 1, 1, 1],
        "R1'": [1, -1, 1, 1, -1],
        "R2": [2, 0, 2, -1, 0],
        "R3": [3, -1, -1, 0, 1],
        "R3'": [3, 1, -1, 0, -1],
    }
    # матричні елементи: (φ_ijk | φ_ijk) = 1/n_i, решта — нуль
    rows = np.concatenate([np.sqrt(r.shape[1]) * r.reshape(24, -1).T for r in irr.values()])
    assert np.allclose(rows @ rows.T / 24, np.eye(24))
    assert np.allclose(tetra @ np.swapaxes(tetra, 1, 2), np.eye(3))


def test_examples_7_10_11():
    _, _, cube = C.s4()
    faces = np.array(
        [[(np.round(C.OCTAHEDRON @ r.T) == f).all(1) for f in C.OCTAHEDRON] for r in cube]
    )
    chi = np.trace(faces, axis1=1, axis2=2).astype(float)
    assert _multiplicities(chi) == [1, 0, 1, 1, 0]
    c = np.trace(cube, axis1=1, axis2=2)
    square = np.array([np.trace(r @ r) for r in cube])
    assert _multiplicities(c * c) == [1, 0, 1, 1, 1]
    assert _multiplicities((c * c + square) / 2) == [1, 0, 1, 0, 1]
    assert _multiplicities((c * c - square) / 2) == [0, 0, 0, 1, 0]


def test_problem_4_and_6():
    group = C.permutation_group([(1, 2, 0, 3, 4), (1, 2, 3, 4, 0)])  # A5 двічі транзитивна
    fixed = np.array([sum(i == j for i, j in enumerate(g)) for g in group], float)
    assert C.inner(fixed, fixed) == pytest.approx(2)
    rep = C.methane_displacements()
    total = np.zeros((15, 15))
    for r in C.s4_irreducibles().values():
        p = C.isotypic_projector(np.trace(r, axis1=1, axis2=2), rep)
        assert np.allclose(p @ p, p)
        total = total + p
    assert np.allclose(total, np.eye(15))


def test_problem_12_square_roots_of_one():
    # усі незвідні S_n ортогональні: сума вимірів = кількість розв'язків x² = e
    for n, count in ((3, 4), (4, 10), (5, 26)):
        dims = [math.exp(v / 2) for v in C.shuffle_spectrum(n)[0]]
        assert sum(dims) == pytest.approx(count)
        roots = sum(C.multiply(g, g) == tuple(range(n)) for g in itertools.permutations(range(n)))
        assert roots == count


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def test_task_methane():
    rep = C.methane_displacements()
    assert _multiplicities(np.trace(rep, axis1=1, axis2=2)) == [1, 0, 1, 1, 3]
    h = C.methane_hessian(5.0, 0.45)
    assert np.allclose(rep @ h, h @ rep)
    waves, modes = C.methane_modes(5.05, 0.466)
    assert np.allclose(waves[:6], 0, atol=1e-3)
    groups = [waves[6:9], waves[9:11], waves[11:12], waves[12:]]
    assert all(np.ptp(g) < 1e-6 for g in groups)
    # дві сталі, чотири частоти: 1306, 1534, 2917, 3019 см⁻¹
    for g, seen in zip(groups, (1306, 1534, 2917, 3019), strict=True):
        assert g.mean() == pytest.approx(seen, rel=0.08)
    charge = np.kron([-4, 1, 1, 1, 1], np.eye(3))
    dipole = np.linalg.norm(charge @ modes[:, 6:], axis=0)
    assert (dipole > 1e-6).tolist() == [True] * 3 + [False] * 3 + [True] * 3


def test_task_crystal():
    angles = 2 * np.pi * np.array([0, 1 / 2, 1 / 2, 1 / 3, 1 / 4])  # класи в порядку NAMES
    group, _, _ = C.s4()
    kind = [C.cycle_type(g) for g in group]
    expect = {1: [0, 0, 0, 1, 0], 2: [0, 0, 1, 0, 1], 3: [0, 1, 0, 1, 1], 4: [1, 0, 1, 1, 1]}
    for degree, row in expect.items():
        assert _multiplicities(C.spin_character(degree, angles)[kind]) == row
    m = C.crystal_levels(C.OCTAHEDRON)
    assert np.allclose(m, np.diag(np.diag(m)), atol=1e-9)
    e = np.diag(m) - np.trace(m) / 5
    assert np.allclose(e[:2], e[0])
    assert np.allclose(e[2:], e[2])
    assert e[0] / e[2] == pytest.approx(-3 / 2)
    assert e[0] > 0
    t = np.linalg.eigvalsh(C.crystal_levels(C.DIAGONALS / math.sqrt(3)))
    assert np.allclose(t[:2], t[0])
    assert np.allclose(t[2:], t[2])
    # розтягнутий октаедр: рівнів уже чотири
    long = C.OCTAHEDRON * np.array([1, 1, 1.2])
    assert len(np.unique(np.round(np.linalg.eigvalsh(C.crystal_levels(long)), 6))) == 4
    assert 1e7 / 20300 == pytest.approx(493, abs=1)


def test_task_hydrogen():
    assert C.ortho_fraction(300)[0] == pytest.approx(0.75, abs=0.002)
    assert C.ortho_fraction(20.3)[0] < 0.003
    heat = 0.75 * 2 * C.ROTATION * C.GAS
    assert heat == pytest.approx(1064, abs=2)
    assert heat > 904
    x, left = C.boil_off([0, 100, 1e9])
    assert left[0] == 1
    assert left[1] == pytest.approx(0.58, abs=0.01)
    assert left[2] == pytest.approx(math.exp(-heat / 904), rel=1e-4)
    assert x[1] == pytest.approx(0.404, abs=1e-3)
    # спінові стани двох протонів: S² — 3, Λ² — 1
    swap = np.eye(4)[[0, 2, 1, 3]]
    assert sorted(np.linalg.eigvalsh(swap).round().tolist()) == [-1, 1, 1, 1]


def test_task_shuffle():
    # Планшерель на S₅: n!·Σ P^k(g)² − 1 = Σ dim²·λ^{2k}
    n, group = 5, list(itertools.permutations(range(5)))
    place = {g: k for k, g in enumerate(group)}
    step = np.zeros((120, 120))
    for i, g in enumerate(group):
        for a, b in itertools.product(range(n), repeat=2):
            h = list(g)
            h[a], h[b] = h[b], h[a]
            step[i, place[tuple(h)]] += 1 / n**2
    p = np.zeros(120)
    p[0] = 1
    spectrum = C.shuffle_spectrum(n)
    for k in range(1, 9):
        p = p @ step
        exact = math.sqrt(120 * (p**2).sum() - 1)
        assert C.shuffle_distance(spectrum, k)[0] == pytest.approx(exact)
        assert np.abs(p - 1 / 120).sum() <= exact
    big = C.shuffle_spectrum(20)
    assert len(big[0]) == 627
    mix = 20 * math.log(20) / 2
    near = C.shuffle_distance(big, [mix - 15, mix, mix + 40])
    assert near[0] > 3
    assert near[2] < 0.06
