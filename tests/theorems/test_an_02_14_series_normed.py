"""Шварц, гл. II §14: ряди в нормованих просторах — теореми 55–63 і задачі."""

from __future__ import annotations

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st
from hypothesis.extra.numpy import arrays

from mathkit.core import series as S

small = st.floats(-0.3, 0.3, allow_nan=False)


# ── Теорема 55: абсолютна збіжність ⇒ збіжність і ‖Σu‖ ≤ Σ‖u‖ ───────────────────


@settings(max_examples=50, deadline=None)
@given(arrays(np.float64, (2, 2), elements=small))
def test_absolute_series_bound(v):
    """Ряд Неймана абсолютно збіжний при ‖v‖ < 1, і сума за нормою ≤ сума норм, (II, 14; 3)."""
    nv = S.inf_norm(v)
    total = S.neumann_inverse(v, 80)
    assert S.inf_norm(total) <= sum(nv**k for k in range(80)) + 1e-9


# ── Зауваження 1°: умовно збіжний ряд переставляють до будь-якої суми ──────────


@pytest.mark.parametrize("target", [-1.0, 0.0, math.pi])
def test_riemann_any_sum(target):
    _, sums = S.riemann_rearrangement(target, 40000)
    # відхилення не більше за останній «перемикальний» член, а він → 0
    assert sums[-1] == pytest.approx(target, abs=3e-3)


def test_schwartz_divergent_rearrangement():
    sums = S.schwartz_divergent_rearrangement(3000)
    assert sums.max() > 3.5  # часткові суми ростуть (повільно, як ln)
    assert sums[-1] > sums[100]


# ── Зауваження 3°: у нескінченній розмірності безумовна ≠ абсолютна ────────────


def test_unconditional_not_absolute_l2():
    rng = np.random.default_rng(0)
    levels = 12
    natural = S.permuted_partial_norms(np.arange(1, 2**levels))
    ends = 2 ** np.arange(1, levels + 1) - 2  # індекс останнього члена блоку j
    for _ in range(5):
        dist = S.permuted_partial_norms(S.dyadic_shuffle(levels, rng))
        # після кожного блоку підсумовано ті самі члени, що й у природному порядку
        assert dist[ends] == pytest.approx(natural[ends])
        assert dist[-1] < 0.02  # і хвіст прямує до 0: ‖S − S_n‖ ≈ 1/√n
    assert sum(1 / k for k in range(1, 2**levels)) > 8  # а Σ‖e_k/k‖ = Σ 1/k розбіжний
    assert S.l2_tail_norm(100) == pytest.approx(1 / math.sqrt(100), rel=0.01)


# ── Теорема 59: блоки; зауваження 2° (обернене хибне) ───────────────────────────


def test_blocks_z():
    pairs = S.z_enumeration("pairs", 2001)
    assert np.abs(pairs[::2]).max() == 0  # після кожної пари {n, −n} сума 0
    two_one = S.z_enumeration("two-one", 3001)
    assert two_one[-1] > 10**5  # інша нумерація ℤ: часткові суми → +∞


# ── Теорема 60, 61: лінійні й білінійні відображення рядів ─────────────────────


@settings(max_examples=40, deadline=None)
@given(arrays(np.float64, (3, 3), elements=st.floats(-2, 2, allow_nan=False)))
def test_linear_map_commutes_with_series(lmat):
    k = np.arange(60)
    u = np.stack([0.5**k, (-0.3) ** k, 1 / (k + 1) ** 2], 1)
    assert lmat @ u.sum(0) == pytest.approx((u @ lmat.T).sum(0))


def test_cauchy_product_absolute():
    k = np.arange(60)
    a, b = 0.5**k, (-1 / 3.0) ** k
    assert S.cauchy_product(a, b).sum() == pytest.approx(a.sum() * b.sum())


def test_mertens_counterexample():
    w = S.mertens_counterexample(400)
    assert np.all(np.abs(w) >= 1 - 1e-12)  # загальний член не прямує до 0


# ── Теорема 62: ряд Неймана, оборотні оператори відкриті ────────────────────────


@settings(max_examples=50, deadline=None)
@given(arrays(np.float64, (3, 3), elements=small))
def test_neumann_inverse(v):
    nv = S.inf_norm(v)
    if nv >= 0.9:
        return
    exact = np.linalg.inv(np.eye(3) + v)
    for terms in (5, 20):
        err = S.inf_norm(exact - S.neumann_inverse(v, terms))
        assert err <= S.neumann_tail_bound(nv, terms) + 1e-12
    assert S.inf_norm(exact) <= 1 / (1 - nv) + 1e-12  # (II, 14; 23₂)


@settings(max_examples=50, deadline=None)
@given(arrays(np.float64, (2, 2), elements=st.floats(-1, 1, allow_nan=False)))
def test_inverse_perturbation(e):
    a = np.array([[4.0, 1.0], [2.0, 3.0]])
    ni = S.inf_norm(np.linalg.inv(a))
    ne = S.inf_norm(e)
    if ne >= 1 / ni:
        return
    inv = np.linalg.inv(a + e)  # обернена існує
    assert S.inf_norm(inv) <= S.inverse_perturbation_bound(ni, ne) + 1e-9


# ── Теорема 63 (Абель) ──────────────────────────────────────────────────────────


@pytest.mark.parametrize("theta", [0.3, 1.0, 2.5])
def test_dirichlet(theta):
    s = S.dirichlet_partial_sums(theta, 200_000)
    assert s[-1] == pytest.approx(S.dirichlet_limit(theta), abs=1e-4)
    for n in (10, 100, 1000):
        assert abs(s[n - 1] - S.dirichlet_limit(theta)) <= S.dirichlet_remainder_bound(theta, n)
    for m, n in [(1, 10), (5, 500), (100, 10_000)]:
        assert S.geometric_bounded_sums(theta, m, n) <= 1 / abs(math.sin(theta / 2)) + 1e-9


def test_alternating_remainder():
    for n in (0, 5, 50):
        r, bound = S.alternating_remainder(lambda k: 1 / (k + 1), n)
        assert r <= bound


@settings(max_examples=50, deadline=None)
@given(arrays(np.float64, 12, elements=st.floats(-5, 5, allow_nan=False)))
def test_jordan(u):
    a, b = S.jordan_decomposition(u)
    assert np.allclose(a - b, u)
    assert np.all(np.diff(a) >= 0) and np.all(np.diff(b) >= 0)
    assert a[-1] + b[-1] == pytest.approx(abs(u[0]) + S.total_variation(u))


# ── Задачі ──────────────────────────────────────────────────────────────────────


def test_problem_rearrangement_patterns():
    assert S.pattern_limit(2, 1) == pytest.approx(1.5 * math.log(2))
    assert S.pattern_limit(1, 4) == pytest.approx(0.0, abs=1e-15)
    assert S.pattern_rearrangement(2, 1, 50_000) == pytest.approx(1.5 * math.log(2), abs=1e-5)
    assert S.pattern_rearrangement(1, 4, 50_000) == pytest.approx(0.0, abs=1e-5)


def test_problem_gamblers_ruin():
    q = S.gamblers_ruin_q(5)
    exact = np.linalg.solve(np.eye(4) - q, np.ones(4))
    assert exact == pytest.approx([4, 6, 6, 4])
    assert S.inf_norm(q) == 1 and S.inf_norm(q @ q) == 0.75
    # гарантія: Σ_{k≥2m} Q^k ≤ (1 + ‖Q‖)(3/4)^m / (1 − 3/4) ≤ 1e-6 при m = 56
    m = math.ceil(math.log(8e6) / math.log(4 / 3))
    assert m == 56
    assert np.abs(S.expected_duration_series(q, 2 * m) - exact).max() <= 1e-6


def test_problem_sharp_inverse_radius():
    a = np.array([[4.0, 1.0], [2.0, 3.0]])
    assert S.inf_norm(np.linalg.inv(a)) == pytest.approx(0.6)
    e = S.sharp_singular_perturbation(a)
    assert S.inf_norm(e) == pytest.approx(5 / 3)
    assert abs(np.linalg.det(a + e)) < 1e-12


def test_problem_dirichlet_sin_n_over_n():
    assert S.dirichlet_limit(1.0) == pytest.approx((math.pi - 1) / 2)
    n = math.ceil(1 / (1e-3 * math.sin(0.5))) - 1
    assert n == 2085
    assert S.dirichlet_remainder_bound(1.0, n) <= 1e-3
    s = S.dirichlet_partial_sums(1.0, n)
    assert abs(s[-1] - (math.pi - 1) / 2) <= 1e-3


def test_problem_exp_noncommuting():
    a = np.array([[0.0, 1.0], [0.0, 0.0]])
    b = np.array([[0.0, 0.0], [1.0, 0.0]])
    assert S.expm_series(a) @ S.expm_series(b) == pytest.approx(np.array([[2, 1], [1, 1]]))
    c, s = math.cosh(1), math.sinh(1)
    assert S.expm_series(a + b) == pytest.approx(np.array([[c, s], [s, c]]))
    w, ab = S.expm_cauchy_terms(a, b, 2)
    assert not np.allclose(w, ab)  # (A+B)²/2 ≠ A²/2 + AB + B²/2, бо AB ≠ BA
    # для комутуючих матриць добуток Коші дає e^{A+B}
    c1 = np.array([[1.0, 2.0], [0.0, 1.0]])
    c2 = np.array([[3.0, -1.0], [0.0, 3.0]])
    assert S.expm_series(c1) @ S.expm_series(c2) == pytest.approx(S.expm_series(c1 + c2))
