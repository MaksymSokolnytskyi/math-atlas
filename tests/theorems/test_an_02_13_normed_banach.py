"""Шварц, гл. II §13: нормовані простори, норма оператора, банахові простори, білінійні відображення."""

from __future__ import annotations

import itertools
import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st
from hypothesis.extra.numpy import arrays

from mathkit.core import operators as op

finite = st.floats(-5, 5, allow_nan=False)
mat = arrays(np.float64, (3, 3), elements=finite)
vec = arrays(np.float64, 3, elements=finite)
P = st.sampled_from([1, 2, np.inf])


# ── (II, 13; 5–7): норма оператора ──────────────────────────────────────────────


@settings(max_examples=60, deadline=None)
@given(mat, vec, P)
def test_operator_norm_bound(a, x, p):
    """(II, 13; 6): ‖Ax‖ ≤ ‖A‖ ‖x‖."""
    assert op.lp(a @ x, p) <= op.matrix_norm(a, p) * op.lp(x, p) + 1e-9


@settings(max_examples=60, deadline=None)
@given(mat, mat, P)
def test_submultiplicative(a, b, p):
    """(II, 13; 7): ‖v∘u‖ ≤ ‖v‖ ‖u‖; (II, 13; 10), (II, 13; 14): аксіоми норми."""
    na, nb = op.matrix_norm(a, p), op.matrix_norm(b, p)
    assert op.matrix_norm(b @ a, p) <= nb * na + 1e-9
    assert op.matrix_norm(a + b, p) <= na + nb + 1e-9
    assert op.matrix_norm(-2.5 * a, p) == pytest.approx(2.5 * na)


@pytest.mark.parametrize("p", [1, 2, np.inf])
def test_norm_is_attained_sup(p):
    """Формула (II, 13; 5): у скінченній розмірності sup досягається на сфері."""
    a = np.array([[1.0, 2.0], [3.0, 4.0]])
    assert op.ratio_on_sphere(a, p).max() == pytest.approx(op.matrix_norm(a, p), rel=1e-6)
    rng = np.random.default_rng(0)
    assert op.sampled_norm(a, p, p, rng) <= op.matrix_norm(a, p) + 1e-12


# ── Розривна форма P ↦ P(3) на (многочлени, sup_[0,1]) ──────────────────────────


def test_discontinuous_evaluation():
    """(II, 13; 2): ‖P_n‖ = 2^{−n} → 0, але P_n(3) = (3/2)^n → ∞ — жодного k в (II, 13; 3)."""
    for n in (1, 5, 20, 40):
        c = op.schwartz_polys(n)
        assert op.poly_sup01(c) == pytest.approx(2.0**-n)
        assert np.polyval(c, 3.0) == pytest.approx(1.5**n)
    ratios = [np.polyval(op.schwartz_polys(n), 3.0) / op.poly_sup01(op.schwartz_polys(n))
              for n in range(1, 30)]  # fmt: skip
    assert all(r2 > r1 for r1, r2 in itertools.pairwise(ratios))


# ── Теорема 52: білінійні відображення не рівномірно неперервні ─────────────────


def test_product_not_uniformly_continuous():
    for n in (10, 100, 1000):
        dist, gap = op.product_gap(n)
        assert dist == pytest.approx(1 / n)
        assert gap == pytest.approx(2 + 1 / n**2)


@settings(max_examples=60, deadline=None)
@given(mat, vec, vec)
def test_bilinear_bound(b, x, y):
    """(II, 13; 40): |xᵀBy| ≤ ‖u‖ ‖x‖_∞ ‖y‖_∞ з ‖u‖ із перебору вершин."""
    norm, _, _ = op.bilinear_norm_inf(b)
    assert abs(x @ b @ y) <= norm * op.lp(x, np.inf) * op.lp(y, np.inf) + 1e-8


# ── Теорема 54₂: «каррування» тензора ───────────────────────────────────────────


def test_currying_trilinear():
    rng = np.random.default_rng(1)
    t = rng.standard_normal((2, 3, 4))
    x, y, z = rng.standard_normal(2), rng.standard_normal(3), rng.standard_normal(4)
    assert op.curry_first(t, x) @ z @ y == pytest.approx(op.trilinear(t, x, y, z))
    # розгортка по осі 0 = U ∈ L(E1; L(E2 ⊗ E3; K)) у базисі (II, 13; 43)
    assert x @ op.unfold(t, 0) @ np.kron(y, z) == pytest.approx(op.trilinear(t, x, y, z))


# ── Банахова алгебра L(E; E): формула Гельфанда ────────────────────────────────


def test_gelfand_spectral_radius():
    a = np.array([[0.5, 10.0], [0.0, 0.5]])
    g = op.gelfand_sequence(a, 400)
    assert g[0] > 10  # ‖A‖ далеко від ρ(A)
    assert g[-1] == pytest.approx(0.5, abs=0.02)
    assert all(v >= 0.5 - 1e-12 for v in g)  # ρ(A) ≤ ‖A^n‖^{1/n}


# ── Застосування ────────────────────────────────────────────────────────────────


@settings(max_examples=40, deadline=None)
@given(arrays(np.float64, 5, elements=st.floats(-3, 3, allow_nan=False)))
def test_bibo_norm(h):
    """Норма згортки на ℓ^∞ дорівнює ‖h‖_1 і досягається на вході ±1."""
    x = op.conv_worst_input(h, 12)
    assert op.lp(x, np.inf) == 1
    assert abs(np.convolve(h, x)[11]) == pytest.approx(op.conv_inf_norm(h))


def test_lipschitz_bound_is_loose():
    rng = np.random.default_rng(0)
    for depth in (2, 4, 8):
        ws = op.random_net([16] * (depth + 1), rng)
        est, bound = op.lipschitz_estimate(ws, rng, 100), op.lipschitz_bound(ws)
        assert est <= bound + 1e-9
    assert bound / est > 20  # при глибині 8 оцінка добутком норм завищена в десятки разів


# ── Задачі ──────────────────────────────────────────────────────────────────────


def test_problem_matrix_norms():
    a = np.array([[1.0, 2.0], [3.0, 4.0]])
    assert op.matrix_norm(a, 1) == 6
    assert op.matrix_norm(a, np.inf) == 7
    assert op.matrix_norm(a, 2) == pytest.approx(math.sqrt((30 + math.sqrt(884)) / 2))
    assert op.matrix_norm(a, 2) == pytest.approx(5.4650, abs=1e-4)


def test_problem_step_functional():
    """‖φ‖ = 1 не досягається: φ(f_n) = 1 − 1/n."""
    for n in (2, 4, 10, 100):
        assert op.step_functional(op.step_maximizer(n)) == pytest.approx(1 - 1 / n, abs=1e-6)
    t = np.linspace(0, 1, 1001)
    assert np.abs(op.step_maximizer(7)(t)).max() == 1


def test_problem_volterra():
    t = np.linspace(0, 1, 2001)
    ones = np.ones_like(t)
    vn = ones
    for n in range(1, 6):
        vn = op.volterra(vn, t)
        assert vn.max() == pytest.approx(op.volterra_power_norm(n), rel=1e-5)  # V^n 1 = t^n/n!
    v = op.volterra_matrix(301)
    for n in (1, 2, 3, 4):
        nrm = np.linalg.norm(np.linalg.matrix_power(v, n), np.inf)
        assert nrm == pytest.approx(1 / math.factorial(n), rel=2e-3)
    # образ не замкнений: V f_n → |t − 1/2| − 1/2 рівномірно, а границя не диференційовна
    for n in (10, 100):
        err = np.abs(op.volterra(op.kink_preimages(n)(t), t) - op.kink_limit(t)).max()
        assert err == pytest.approx(1 / (2 * n), rel=1e-2)


def test_problem_numerical_differentiation():
    h_opt, err_opt = op.fd_optimal(1.0, 1e-8)
    assert h_opt == pytest.approx(2e-4) and err_opt == pytest.approx(2e-4)
    h = np.geomspace(1e-8, 1e-1, 400)
    e = op.fd_error(np.sin, np.cos, 1.0, h, 1e-8)
    # округлення в арифметиці з плаваючою комою — ще один «шум» порядку машинного ε
    assert np.all(e <= op.fd_bound(h, 1.0, 1e-8 + np.finfo(float).eps))
    assert h[e.argmin()] == pytest.approx(op.fd_optimal(np.sin(1.0), 1e-8)[0], rel=0.05)
    assert e.min() < 2e-4


def test_problem_bilinear_norm():
    b = np.array([[1.0, 1.0, 1.0], [1.0, -1.0, 1.0], [1.0, 1.0, -1.0]])
    norm, x, y = op.bilinear_norm_inf(b)
    assert norm == 5
    assert abs(np.asarray(x) @ b @ np.asarray(y)) == 5
    rng = np.random.default_rng(0)
    assert op.bilinear_norm_sampled(b, rng) <= 5
    # ℓ²-оцінка: ‖x‖_2 ≤ √3 ‖x‖_∞ дає ≤ 3 ‖B‖_2 = 6 — грубіше за точне 5
    assert 3 * op.matrix_norm(b, 2) == pytest.approx(6)
