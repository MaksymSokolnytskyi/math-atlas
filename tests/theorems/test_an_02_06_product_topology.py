"""Шварц, гл. II §6 — топологічний добуток: метрики на добутку, теорема 17 (покоординатна збіжність),
неперервність відстані, топологічні групи й векторні простори, роздільна неперервність."""

from __future__ import annotations

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import products as P
from mathkit.core import topologies as T

floats = st.floats(0, 100, allow_nan=False)

# ── (II, 6; 1): три метрики на добутку еквівалентні ─────────────────────────


@given(floats, floats)
def test_product_metrics_equivalent(d1, d2):
    m = P.product_metrics(d1, d2)
    assert m["max"] <= m["euclid"] + 1e-9 <= m["sum"] + 2e-9 and m["sum"] <= 2 * m["max"] + 1e-9


def test_product_topology_axioms_finite():
    for t1 in T.all_topologies(2):
        for t2 in T.all_topologies(3):
            assert T.is_topology(P.product_topology(t1, 2, t2, 3), 6)


def test_projections_continuous_finite():
    """Прообраз відкритої U ⊂ E₁ при проєкції — U × E₂, відкрита в добутку."""
    for t1 in T.all_topologies(3):
        for t2 in T.all_topologies(2):
            p = P.product_topology(t1, 3, t2, 2)
            for u in t1:
                assert frozenset(i * 2 + j for i in u for j in range(2)) in p


# ── теорема 17 ────────────────────────────────────────────────────────────────


def test_theorem17_coordinatewise():
    n = np.arange(1, 2001)
    x, y = 1 / n, (-1.0) ** n / np.sqrt(n)
    d = P.product_metrics(np.abs(x), np.abs(y))["max"]
    assert d[-1] < 0.03 and np.all(d >= np.abs(x)) and np.all(d >= np.abs(y))


def test_problem_rn_infinity():
    """e_n → 0 у ℝ^ℕ з топологією добутку (ρ(e_n, 0) = 2^{−n}), але ‖e_n‖_∞ = 1."""
    for n in (1, 5, 20, 40):
        e = P.unit_vector(n, 60)
        assert math.isclose(P.sequence_metric(e, np.zeros(60)), 2.0**-n)
        assert np.max(np.abs(e)) == 1.0
    x = np.full(60, 3.0)  # ρ обмежена: ≤ Σ 2^{−k} = 1
    assert P.sequence_metric(x, np.zeros(60)) <= 1


# ── теорема 17₂: відстань неперервна ────────────────────────────────────────


@given(*[st.floats(-50, 50, allow_nan=False)] * 8)
@settings(max_examples=200)
def test_distance_continuous(x1, x2, y1, y2, a1, a2, b1, b2):
    x, y, a, b = map(np.array, ([x1, x2], [y1, y2], [a1, a2], [b1, b2]))
    lhs = abs(np.linalg.norm(x - y) - np.linalg.norm(a - b))
    assert lhs <= np.linalg.norm(x - a) + np.linalg.norm(y - b) + 1e-9


# ── (II, 6; 2): нормований простір — топологічний векторний ──────────────────


@given(st.floats(-10, 10), st.floats(-10, 10), st.integers(0, 10**6))
def test_scalar_mult_bound(lam, alpha, seed):
    rng = np.random.default_rng(seed)
    lhs, rhs = P.scalar_mult_bound(lam, rng.standard_normal(5), alpha, rng.standard_normal(5))
    assert lhs <= rhs + 1e-9


@pytest.mark.parametrize("seed", range(8))
def test_problem_inverse_continuous(seed):
    rng = np.random.default_rng(seed)
    a = rng.standard_normal((5, 5)) + 5 * np.eye(5)
    for s in (1e-1, 1e-3, 1e-6):
        err, bound = P.inverse_perturbation(a, s * rng.standard_normal((5, 5)))
        assert err <= bound * (1 + 1e-9)
    err, _ = P.inverse_perturbation(a, 1e-8 * np.eye(5))
    assert err < 1e-8  # (A + E)⁻¹ → A⁻¹: інверсія неперервна


# ── роздільна неперервність ─────────────────────────────────────────────────


def test_problem_separate_continuity():
    t = np.geomspace(1, 1e-8, 50)
    for a in (0.0, 0.3, -2.0):  # роздільно: при фіксованому x = a функція від y неперервна в 0
        assert np.all(np.abs(P.schwartz_fn(a, t)) <= np.abs(t) / max(abs(a), 1e-300) + (a == 0))
    assert np.all(P.schwartz_fn(t, 0 * t) == 0) and np.all(P.schwartz_fn(0 * t, t) == 0)
    for m in (0.5, 1.0, -3.0):
        assert np.allclose(P.schwartz_fn(t, m * t), m / (1 + m * m))  # (II, 6; 3): не → 0


def test_problem_unbounded_separately_continuous():
    t = np.geomspace(1e-1, 1e-6, 30)
    assert np.allclose(P.unbounded_fn(t, t**2), 1 / (2 * t))  # необмежена в кожному околі нуля
    assert np.all(P.unbounded_fn(t, 0 * t) == 0) and np.all(P.unbounded_fn(0 * t, t) == 0)
    for a in (0.5, 0.01):  # x ↦ f(x, a) і y ↦ f(a, y) неперервні в нулі
        assert abs(P.unbounded_fn(1e-9, a)) < 1e-6 and abs(P.unbounded_fn(a, 1e-12)) < 1e-5
    assert P.sup_on_ball(P.unbounded_fn, 0.01, 2001) > P.sup_on_ball(P.unbounded_fn, 0.1) > 10


# ── задача 5: діагональ ───────────────────────────────────────────────────────


def test_problem_diagonal_closed_iff_hausdorff():
    for n in (2, 3):
        for t in T.all_topologies(n):
            assert P.diagonal_closed(t, n) == T.is_hausdorff(t, n)
    sierp = T._close([frozenset(), frozenset({0}), frozenset({0, 1})])
    p = P.product_topology(sierp, 2, sierp, 2)
    assert P.closure(p, 4, P.diagonal(2)) == frozenset(range(4))  # замикання Δ — увесь добуток


# ── застосування: тор ─────────────────────────────────────────────────────────


def test_problem_torus():
    p, q = np.array([0.1, 6.0]), np.array([6.2, 0.2])
    d1, d2 = 2 * np.pi - 6.1, 2 * np.pi - 5.8
    assert math.isclose(P.torus_dist(p, q), math.hypot(d1, d2))
    assert math.isclose(P.torus_dist(p, q, kind="max"), d2)
    assert P.torus_dist(p, q) < np.linalg.norm(p - q) / 10  # «наївна» відстань у 10+ разів більша


@given(st.floats(-1000, 1000, allow_nan=False))
def test_minimum_image(x):
    v = P.minimum_image(x, 10.0)
    assert -5 - 1e-9 <= v <= 5 + 1e-9 and math.isclose(
        (x - v) / 10, round((x - v) / 10), abs_tol=1e-9
    )
