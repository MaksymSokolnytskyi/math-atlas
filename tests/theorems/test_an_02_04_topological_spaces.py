"""Шварц, гл. II §4 — метричні й топологічні простори: еквівалентні метрики й норми, скінченні
топології, розширена пряма."""

from __future__ import annotations

import itertools
import math

import numpy as np
import pytest
from hypothesis import given
from hypothesis import strategies as st

from mathkit.core import topologies as T

# ── теорема 12 і наслідок: норми на ℝⁿ ────────────────────────────────────────


@pytest.mark.parametrize("n", [2, 5, 50])
def test_corollary_three_norms(n):
    """(II, 4; 2): (1/n)‖x‖₁ ≤ ‖x‖_∞ ≤ ‖x‖₁ і n^{−1/2}‖x‖₂ ≤ ‖x‖_∞ ≤ ‖x‖₂."""
    rng = np.random.default_rng(n)
    x = rng.standard_normal((5000, n))
    n1, n2, ninf = (np.linalg.norm(x, o, axis=1) for o in (1, 2, np.inf))
    assert np.all(n1 / n <= ninf + 1e-12) and np.all(ninf <= n1 + 1e-12)
    assert np.all(n2 / math.sqrt(n) <= ninf + 1e-12) and np.all(ninf <= n2 + 1e-12)


@pytest.mark.parametrize("p,q,n", [(1, 2, 4), (2, math.inf, 9), (1, math.inf, 7)])
def test_problem_best_constants(p, q, n):
    k1, k2 = T.norm_equivalence_constants(p, q, n)
    x = np.random.default_rng(0).standard_normal((20000, n))
    x = np.r_[x, np.ones((1, n)), np.eye(n)]
    np_, nq = np.linalg.norm(x, p, axis=1), np.linalg.norm(x, q, axis=1)
    assert np.all(nq <= k1 * np_ + 1e-9) and np.all(np_ <= k2 * nq + 1e-9)
    assert math.isclose(np.max(np_ / nq), k2, rel_tol=1e-9)  # досягається на (1, …, 1)


def test_problem_ellipse_norm():
    a = np.array([[2.0, 1.0], [1.0, 2.0]])
    lo, hi = T.ellipse_norm_constants(a)
    assert math.isclose(lo, 1.0) and math.isclose(hi, math.sqrt(3))
    rng = np.random.default_rng(3)
    r_lo, r_hi = T.norm_ratio_extremes(
        lambda x: np.sqrt(np.einsum("ij,jk,ik->i", x, a, x)),
        lambda x: np.linalg.norm(x, axis=1),
        2,
        rng,
    )
    assert lo - 1e-9 <= r_lo and r_hi <= hi + 1e-9 and r_hi > hi - 1e-3


# ── обмежена еквівалентна метрика ────────────────────────────────────────────


@given(st.floats(0, 100), st.floats(0, 100), st.floats(0, 100))
def test_bounded_metrics_triangle(a, b, c):
    """Якщо a ≤ b + c, то min(a,1) ≤ min(b,1) + min(c,1) і a/(1+a) ≤ b/(1+b) + c/(1+c)."""
    if a <= b + c:
        assert T.min_metric(a) <= T.min_metric(b) + T.min_metric(c) + 1e-12
        assert T.frac_metric(a) <= T.frac_metric(b) + T.frac_metric(c) + 1e-12


def test_bounded_metric_same_small_balls():
    d = np.linspace(0, 5, 1001)
    assert np.all((np.minimum(d, 1) < 0.5) == (d < 0.5))


# ── задача 3: sup і L¹ на C[0, 1] ──────────────────────────────────────────────


@pytest.mark.parametrize("n", [2, 4, 32, 256])
def test_problem_tents(n):
    sup, l1 = T.tent_norms(n)
    assert math.isclose(sup, 1.0) and math.isclose(l1, 1 / n, rel_tol=1e-3)


# ── обмеженість — не топологічна властивість (виноска 2) ──────────────────────


def test_reciprocal_metric_equivalent_but_bounded():
    pts = range(1, 200)
    assert max(T.reciprocal_metric(p, q) for p in pts for q in pts) < 1
    for p in pts:  # кожна точка ізольована в обох метриках — топології обидві дискретні
        r = T.reciprocal_isolation_radius(p)
        assert all(T.reciprocal_metric(p, q) >= r for q in pts if q != p)
    # послідовність p_n = n фундаментальна в d, але не збігається — повнота не топологічна
    assert T.reciprocal_metric(1000, 2000) < 1e-3


# ── задача 1: топології на скінченних множинах ──────────────────────────────


def test_problem_finite_topologies():
    counts = [len(T.all_topologies(n)) for n in range(1, 5)]
    assert counts == [1, 4, 29, 355]
    t3 = T.all_topologies(3)
    assert sum(T.is_t0(t, 3) for t in t3) == 19
    assert sum(T.is_hausdorff(t, 3) for t in t3) == 1  # лише дискретна
    assert len(T.homeomorphism_classes(3)) == 9


def test_topologies_are_preorders():
    """Александров: топології на скінченній множині ↔ передпорядки."""
    assert [T.count_preorders(n) for n in range(1, 4)] == [1, 4, 29]
    for t in T.all_topologies(3):
        rel = T.specialization(t, 3)
        assert all((a, c) in rel for (a, b) in rel for (b2, c) in rel if b == b2)


def test_axioms_check():
    for t in T.all_topologies(3):
        assert T.is_topology(t, 3)
    bad = {frozenset(), frozenset({0}), frozenset({1}), frozenset({0, 1, 2})}
    assert not T.is_topology(bad, 3)  # {0} ∪ {1} відсутнє


def test_finite_hausdorff_is_discrete():
    for n in range(1, 5):
        for t in T.all_topologies(n):
            if T.is_hausdorff(t, n):
                assert all(frozenset({x}) in t for x in range(n))


# ── задача 5: розширена пряма ────────────────────────────────────────────────


def test_problem_extended_line():
    assert math.isclose(T.ball_at_plus_infinity(0.1), math.tan(math.pi / 2 - 0.1))
    a = T.ball_at_plus_infinity(0.1)
    xs = np.array([a + 1e-6, a + 1, 1e9, np.inf])
    assert np.all(T.ext_metric(xs, np.inf) < 0.1)
    assert T.ext_metric(a - 1e-6, np.inf) > 0.1
    # на ℝ δ і |·| дають ті самі відкриті множини: arctan — гомеоморфізм ℝ на ]−π/2, π/2[
    x = np.linspace(-50, 50, 1001)
    assert np.all(np.diff(T.ext_arctan(x)) > 0)


@given(st.floats(-1e6, 1e6), st.floats(-1e6, 1e6), st.floats(-1e6, 1e6))
def test_ext_metric_triangle(x, y, z):
    assert T.ext_metric(x, z) <= T.ext_metric(x, y) + T.ext_metric(y, z) + 1e-12


def test_sequence_limits_unique_only_hausdorff():
    """У неГаусдорфовій топології {∅, {0}, {0,1}} (Серпінський) стала 0,0,0… збігається і до 0, і до 1."""
    t = T._close([frozenset(), frozenset({0}), frozenset({0, 1})])
    converges_to = [p for p in (0, 1) if all(0 in u for u in t if p in u)]
    assert converges_to == [0, 1]
    assert not T.is_hausdorff(t, 2) and T.is_t0(t, 2)


def test_homeomorphic_relabel():
    t = T._close([frozenset(), frozenset({0}), frozenset({0, 1, 2})])
    for perm in itertools.permutations(range(3)):
        u = frozenset(frozenset(perm[i] for i in s) for s in t)
        assert T.homeomorphic(t, u, 3)
