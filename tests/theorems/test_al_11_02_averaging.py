"""§11.2 Вінберга (с. 491–496): нерухома точка, інваріантне доповнення, інваріантна форма; задачі."""

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import averaging as A

TAU = 2 * np.pi


def skew_cyclic(seed, n, dim=2):
    """Циклічна група порядку n у випадкових косих координатах."""
    rng = np.random.default_rng(seed)
    s = np.eye(dim) + 0.35 * rng.normal(size=(dim, dim))
    while abs(np.linalg.det(s)) < 0.2:
        s = np.eye(dim) + 0.35 * rng.normal(size=(dim, dim))
    block = np.eye(dim)
    block[-2:, -2:] = [[np.cos(TAU / n), -np.sin(TAU / n)], [np.sin(TAU / n), np.cos(TAU / n)]]
    g = s @ block @ np.linalg.inv(s)
    return np.array([np.linalg.matrix_power(g, k) for k in range(n)]), s


@settings(max_examples=30, deadline=None)
@given(st.integers(0, 10**6), st.integers(2, 7))
def test_lemma1_fixed_point(seed, n):
    linear, _ = skew_cyclic(seed, n)
    c, p = np.random.default_rng(seed + 1).normal(size=(2, 2))
    group = [(g, c - g @ c) for g in linear]
    assert np.allclose(A.orbit_centre(group, p), c)


@settings(max_examples=30, deadline=None)
@given(st.integers(0, 10**6), st.integers(2, 7))
def test_thm1_invariant_complement(seed, n):
    group, s = skew_cyclic(seed, n, 3)
    u = s[:, 0] / np.linalg.norm(s[:, 0])  # інваріантна пряма
    skew = np.outer(u, u + np.cross(u, np.random.default_rng(seed).normal(size=3)))
    skew /= np.trace(skew)
    p = A.average_projector(group, skew)
    assert np.allclose(p @ p, p, atol=1e-7)
    assert np.allclose(p @ u, u, atol=1e-7)
    assert all(np.allclose(g @ p, p @ g, atol=1e-7) for g in group)


def test_thm1_needs_the_characteristic():
    # над полем із двох елементів зсув має порядок 2; доповнення до осі — (0,1) або (1,1), і їх міняє g
    g = np.array([[1, 1], [0, 1]])
    assert (g @ g % 2 == np.eye(2)).all()
    assert (g @ [0, 1] % 2 == [1, 1]).all()
    assert (g @ [1, 1] % 2 == [0, 1]).all()


def test_thm2_needs_compactness():
    # степені зсуву ростуть: інваріантної додатної форми немає
    g = np.array([[1.0, 1.0], [0, 1.0]])
    form = np.mean(
        [np.linalg.matrix_power(g, k).T @ np.linalg.matrix_power(g, k) for k in range(200)], axis=0
    )
    assert form[1, 1] > 1e4


@settings(max_examples=30, deadline=None)
@given(st.integers(0, 10**6), st.integers(2, 9))
def test_thm3_invariant_form_and_corollary(seed, n):
    group, _ = skew_cyclic(seed, n)
    b = A.invariant_form(group)
    assert np.linalg.eigvalsh(b).min() > 0
    assert all(np.allclose(g.T @ b @ g, b) for g in group)
    s = A.square_root(b)
    for g in group:
        r = s @ g @ np.linalg.inv(s)
        assert np.allclose(r.T @ r, np.eye(2), atol=1e-7)


# ── Вправи ──────────────────────────────────────────────────────────────────────────────────


def test_exercise_trace_counts_invariants():
    group = A.square_group()
    assert len(group) == 8
    pairs = np.array([np.kron(g, g) for g in group])
    assert np.trace(pairs.mean(0)) == pytest.approx(1)  # одна інваріантна форма


# ── Задачі ──────────────────────────────────────────────────────────────────────────────────


def test_task_lattice():
    group = A.closure([[[0, -1], [1, -1]]])
    assert len(group) == 3
    measured = A.gram(2.9, 3.1, 118)
    a, b, angle = A.cell(A.invariant_form(group, measured))
    third = np.array([1, 1]) @ measured @ [1, 1]
    assert a == pytest.approx(b)
    assert angle == pytest.approx(120)
    assert a**2 == pytest.approx((2.9**2 + 3.1**2 + third) / 3)
    assert a == pytest.approx(3.033, abs=1e-3)


def test_task_magic_angle():
    t = TAU * np.arange(60) / 60
    magic = np.arccos(3**-0.5)
    assert np.degrees(magic) == pytest.approx(54.7356, abs=1e-4)
    rng = np.random.default_rng(1)
    for _ in range(10):
        bond, axis = rng.normal(size=(2, 3))
        axis /= np.linalg.norm(axis)
        bond /= np.linalg.norm(bond)
        mean = A.coupling([0, 0, 1], axis, bond, t).mean()
        assert mean == pytest.approx(A.legendre2(axis[2]) * A.legendre2(axis @ bond))
        tilted = [np.sin(magic), 0, np.cos(magic)]
        assert A.coupling([0, 0, 1], tilted, bond, t).mean() == pytest.approx(0, abs=1e-12)
        thirds = TAU * np.arange(3) / 3
        assert A.coupling([0, 0, 1], [1, 1, 1], bond, thirds).mean() == pytest.approx(0, abs=1e-12)


def test_task_sphere_points():
    group = A.icosahedral_group()
    assert len(group) == 60
    assert [A.invariant_count(group, k) for k in range(1, 11)] == [0, 0, 0, 0, 0, 1, 0, 0, 0, 1]
    v = A.icosahedron()
    assert max(A.design_error(v, k) for k in range(1, 6)) < 1e-7
    assert A.design_error(v, 6) > 0.5
    # точна перевірка: середнє z⁴ за сферою 1/5, z⁶ — 1/7
    assert (v[:, 2] ** 4).mean() == pytest.approx(1 / 5)
    assert abs((v[:, 2] ** 6).mean() - 1 / 7) > 1e-3
    axes = np.vstack([np.eye(3), -np.eye(3)])
    assert (axes[:, 2] ** 2).mean() == pytest.approx(1 / 3)
    assert (axes[:, 2] ** 4).mean() == pytest.approx(1 / 3)


def test_task_model():
    group = A.square_group()
    grid = np.stack(np.meshgrid(*[np.linspace(-1, 1, 41)] * 2), -1).reshape(-1, 2)

    def truth(u):
        return np.cos(3 * u[:, 0]) * np.cos(3 * u[:, 1]) + 0.6 * (u**2).sum(1)

    ratios = []
    for seed in range(12):
        rng = np.random.default_rng(seed)
        x = rng.uniform(-1, 1, (40, 2))
        f = A.kernel_fit(x, truth(x) + 0.2 * rng.normal(size=40), 0.45, 0.05)
        g = A.symmetrized(f, group)
        before, after = ((f(grid) - truth(grid)) ** 2).mean(), ((g(grid) - truth(grid)) ** 2).mean()
        assert before == pytest.approx(after + ((f(grid) - g(grid)) ** 2).mean())
        ratios.append(before / after)
    assert min(ratios) > 1
    assert ratios[0] == pytest.approx(4.74, abs=0.02)
