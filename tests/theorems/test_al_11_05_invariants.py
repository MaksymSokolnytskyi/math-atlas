"""§11.5 Вінберга (с. 516–523): відокремлення орбіт, оператор Рейнольдса, скінченна породженість; задачі."""

import itertools
import math

import numpy as np
import pytest

from mathkit.core import invariants as I


def _same(f, h):
    return all(abs(f.get(k, 0) - h.get(k, 0)) < 1e-8 for k in set(f) | set(h))


def _permutations(n):
    return [np.eye(n)[list(p)] for p in itertools.permutations(range(n))]


def test_example_1_eigenvalues_do_not_separate_jordan_forms():
    a, b = np.array([[2.0, 1], [0, 2]]), 2 * np.eye(2)
    assert np.allclose(np.poly(a), np.poly(b))
    assert np.linalg.matrix_rank(a - 2 * np.eye(2)) != np.linalg.matrix_rank(b - 2 * np.eye(2))


def test_thm1_invariants_separate_orbits():
    group, rng = I.dihedral(5), np.random.default_rng(1)
    basic = [I.reynolds({k: 1.0}, group) for k in ((2, 0), (5, 0))]
    for _ in range(20):
        p, q = rng.normal(size=2), rng.normal(size=2)
        moved = group[rng.integers(10)] @ p
        assert np.allclose([I.evaluate(f, p) for f in basic], [I.evaluate(f, moved) for f in basic])
        assert not np.allclose([I.evaluate(f, p) for f in basic], [I.evaluate(f, q) for f in basic])


def test_reynolds_operator_properties():
    group = _permutations(3)
    f = I.reynolds({(2, 1, 0): 1.0}, group)
    assert all(_same(I.compose(f, g), f) for g in group)
    assert _same(I.reynolds(f, group), f)
    h = {(1, 0, 0): 2.0, (0, 3, 1): -1.0}
    assert _same(I.reynolds(I.times(f, h), group), I.times(f, I.reynolds(h, group)))


def test_example_4_5_molien():
    # симетричні многочлени: твірні степенів 1, 2, 3 без співвідношень
    count = np.zeros(13)
    for a, b, c in itertools.product(range(13), range(7), range(5)):
        if a + 2 * b + 3 * c <= 12:
            count[a + 2 * b + 3 * c] += 1
    assert np.allclose(I.molien(_permutations(3), 12), count)
    # {±E} на площині: лише парні степені, і вільної породженості немає
    m = I.molien([np.eye(2), -np.eye(2)], 8)
    assert m.tolist() == [1, 0, 3, 0, 5, 0, 7, 0, 9]
    x, y = np.random.default_rng(0).normal(size=(2, 5))
    assert np.allclose((x * x) * (y * y), (x * y) ** 2)


def test_remark_2_circle_on_the_complex_line():
    turns = [np.array([[np.exp(2j * np.pi * k / 24)]]) for k in range(24)]
    assert I.molien(turns, 12).tolist() == [1] + [0] * 12


def test_example_6_symmetric_matrices():
    rng = np.random.default_rng(2)
    x = rng.normal(size=(3, 3))
    x = x + x.T
    q = np.linalg.qr(rng.normal(size=(3, 3)))[0]
    assert np.allclose(np.poly(q @ x @ q.T), np.poly(x))
    v = np.linalg.eigvalsh(x)
    assert np.allclose(
        np.poly(x)[1:], [-v.sum(), v[0] * v[1] + v[1] * v[2] + v[2] * v[0], -v.prod()]
    )


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def test_task_nematic():
    s = 0.7
    q = I.uniaxial(s)
    assert np.trace(q) == pytest.approx(0)
    assert np.trace(q @ q) == pytest.approx(1.5 * s * s)
    assert np.trace(q @ q @ q) == pytest.approx(0.75 * s**3)
    b, c = 1.3, 0.8
    edge = 2 * b * b / (9 * c)
    assert I.order_parameter(edge * 0.999, b, c) == pytest.approx(2 * b / (3 * c), rel=5e-3)
    assert I.order_parameter(edge * 1.001, b, c) == 0
    grid = np.linspace(-1.5, 3, 200001)
    for a in (0.5 * edge, 0.95 * edge, 1.05 * edge):
        assert abs(grid[np.argmin(I.landau(grid, a, b, c))] - I.order_parameter(a, b, c)) < 1e-3
    # без кубічного інваріанта переходу стрибком немає
    assert I.order_parameter(-1e-6, 0.0, 1.0) == pytest.approx(1e-3)


def test_task_balloon():
    x = np.linspace(1.01, 5, 4000)
    p = I.balloon_pressure(x)
    top = x[np.argmax(p[x < 2])]
    assert top == pytest.approx(1.47, abs=0.01)
    assert I.balloon_pressure(x, 0.0).argmax() == pytest.approx(
        np.argmin(abs(x - 7 ** (1 / 6))), abs=1
    )
    # тиск — похідна енергії: dW/dλ = 2(λ − λ⁻⁵)(1 + κλ²), p ∝ W′/λ²
    h = 1e-5
    for a in (1.3, 2.0, 3.5):
        w = [I.rubber_energy(np.array([a + e, a + e, (a + e) ** -2])) for e in (-h, h)]
        assert (w[1] - w[0]) / (2 * h) / (2 * a * a) == pytest.approx(float(I.balloon_pressure(a)))
    path = I.two_balloons(2.1, 1.9, 0.1, 0.1, 6000)
    assert np.allclose((path**3).sum(1), (path[0] ** 3).sum())
    assert path[-1, 0] > 2.3 > 1.4 > path[-1, 1]
    assert np.ptp(I.balloon_pressure(path[-1])) < 1e-6
    calm = I.two_balloons(1.25, 1.2, 0.1, 0.02, 4000)[-1]
    assert calm[0] == pytest.approx(calm[1])


def test_task_golay():
    for code, length, minimum in ((I.HAMMING, 8, 4), (I.GOLAY, 24, 8)):
        assert I.weights(I.extended_code(*code)) == I.gleason(length, minimum)
    assert I.gleason(24, 8)[8] == 759
    group = I.code_symmetries()
    assert len(group) == 192
    series = I.molien(group, 48)
    assert series[::8].tolist() == [1, 1, 1, 2, 2, 2, 3]
    assert series.sum() == 12
    w8 = {(8, 0): 1.0, (4, 4): 14.0, (0, 8): 1.0}
    assert all(_same(I.compose(w8, g), w8) for g in group[::17])
    # двоїстість: кожні два слова мають парний перетин
    words = I.extended_code(*I.GOLAY)
    assert all((int(a) & int(b)).bit_count() % 2 == 0 for a in words[:40] for b in words[-40:])


def test_task_twins():
    p, q = I.TWINS
    assert np.allclose(I.distances(p), I.distances(q))
    assert not I.congruent(p, q)
    assert not np.allclose(I.triangles(p), I.triangles(q))
    turn = np.array([[0.6, -0.8], [0.8, 0.6]])
    assert I.congruent(p, p[[2, 0, 3, 1]] @ turn + 5)
    assert np.allclose(I.triangles(p), I.triangles(p[[2, 0, 3, 1]] @ turn + 5))
    # одновимірна пара Блума (1977)
    a, b = [0, 1, 4, 10, 12, 17], [0, 1, 8, 11, 13, 17]
    assert np.allclose(I.distances(a), I.distances(b))
    assert not I.congruent(a, b)
    assert math.comb(6, 2) == len(I.distances(a))
