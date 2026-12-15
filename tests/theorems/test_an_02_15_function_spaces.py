"""Шварц, гл. II §15: функціональні простори, поточкова й рівномірна збіжність — теореми 64–67."""

from __future__ import annotations

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st
from hypothesis.extra.numpy import arrays
from scipy.stats import norm

from mathkit.core import uniform as U

vals = arrays(np.float64, (3, 40), elements=st.floats(-10, 10, allow_nan=False))


# ── (II, 15; 3)–(II, 15; 5): sup-відстань — метрика на (F^E)_b ─────────────────


@settings(max_examples=100, deadline=None)
@given(vals)
def test_sup_metric_axioms(fgh):
    f, g, h = fgh
    assert U.sup_dist(f, g) == U.sup_dist(g, f)
    assert U.sup_dist(f, f) == 0
    assert U.sup_dist(f, h) <= U.sup_dist(f, g) + U.sup_dist(g, h) + 1e-12


@settings(max_examples=50, deadline=None)
@given(vals)
def test_sup_norm_dominates_l1(fgh):
    """(II, 15; 21): N(f) ≤ (b − a)|||f|||."""
    xs = np.linspace(0, 2, 40)
    f = fgh[0]
    assert U.lp_norm(f, xs, 1) <= 2 * np.abs(f).max() + 1e-9


# ── Приклад 1: зсуви збігаються поточково, але не рівномірно ───────────────────


def test_shift_pointwise_not_uniform():
    xs = np.linspace(-50, 200, 250001)
    for x in (-3.0, 0.0, 7.5):
        assert U.shift_bump(x, 10**4) < 1e-7  # поточково → 0, (II, 15; 14)
    for n in (10, 100):
        assert U.sup_dist(U.shift_bump(xs, n), 0 * xs) == pytest.approx(1.0)  # d(τ_n g, 0) = 1
    # рівномірно на ]−∞, b]: sup ≤ 1/(1 + (b − n)²) → 0
    b = 5.0
    left = xs[xs <= b]
    for n in (10, 50, 150):
        assert U.shift_bump(left, n).max() <= U.shift_halfline_bound(n, b) + 1e-12


# ── Приклад 2 і контрприклад 1°: нееквівалентні норми, (II, 15; 22) ────────────


@pytest.mark.parametrize("alpha", [0.5, 1.0, 2.0])
@pytest.mark.parametrize("n", [3, 20])
def test_tent_norms(alpha, n):
    xs = np.linspace(0, 1, 400_001)
    v = U.tent(xs, n, alpha)
    sup, l1, l2 = U.tent_norms(n, alpha)
    assert v.max() == pytest.approx(sup, rel=1e-4)
    assert U.lp_norm(v, xs, 1) == pytest.approx(l1, rel=1e-4)
    assert U.lp_norm(v, xs, 2) == pytest.approx(l2, rel=1e-4)
    assert sup / l1 == pytest.approx(2 * n)  # відношення норм необмежене


def test_tent_locally_uniform_off_zero():
    """f_n → 0 рівномірно поза [−δ, δ], але не на ]0, δ[."""
    delta = 0.01
    xs = np.linspace(-1, 1, 200_001)
    for n in (101, 1000):
        assert np.abs(U.tent(xs[np.abs(xs) >= delta], n, 1.0)).max() == 0
        assert U.tent(xs[(xs > 0) & (xs < delta)], n, 1.0).max() > 1


# ── Контрприклад 2°: x^n — одинична куля C[0,1] не компактна ───────────────────


def test_powers_pointwise_not_uniform():
    eps = 0.01
    ms = [U.power_threshold(x, eps) for x in (0.9, 0.99, 0.999)]
    assert ms == [44, 459, 4603]  # m(x, ε) → ∞ при x → 1
    for x, m in zip((0.9, 0.99, 0.999), ms, strict=True):
        assert x**m <= eps < x ** (m - 1)
    xs = np.linspace(0, 1, 100_001)
    for n in (10, 100, 1000):
        assert U.sup_dist(xs**n, U.power_limit(xs)) > 0.99  # sup на [0,1[ дорівнює 1
        q = 0.9
        assert (xs[xs <= q] ** n).max() == pytest.approx(q**n)  # рівномірно на [0, q]


def test_power_sequence_has_no_cauchy_subsequence():
    """|||x^n − x^{2n}||| = 1/4 при всіх n: жодна підпослідовність не Коші в sup-нормі."""
    xs = np.linspace(0, 1, 200_001)
    for n in (5, 50, 500):
        assert U.sup_dist(xs**n, xs ** (2 * n)) == pytest.approx(0.25, abs=1e-6)


# ── Теорема 65 і ознака Вейєрштрасса: нормально збіжний ряд неперервних ────────


def test_weierstrass_m_test():
    xs = np.linspace(-1, 1, 2001)
    full = U.weierstrass(xs, n_terms=40)
    for n in (5, 11, 20):
        err = U.sup_dist(U.weierstrass(xs, n_terms=n), full)
        assert err <= 0.5**n / (1 - 0.5) + 1e-12
    assert U.m_test_terms(0.5, 1e-3) == 11


# ── Теорема 66: перестановка границь ───────────────────────────────────────────


def test_limit_interchange_fails_without_uniform():
    """x^n на [0, 1[: lim_{x→1} lim_n x^n = 0, а lim_n lim_{x→1} x^n = 1."""
    for n in (1, 10, 100):
        assert (1 - 1e-12) ** n == pytest.approx(1)  # lim_{x→1} x^n = 1 для кожного n
    for x in (0.5, 0.99, 0.999999):
        assert x**10**8 < 1e-40  # lim_n x^n = 0 для кожного x < 1
    xs = np.linspace(0, 1 - 1e-9, 100_001)
    assert (xs**10**4).max() > 0.99  # збіжність на [0, 1[ не рівномірна: теорема 66 не діє


def test_limit_interchange_uniform():
    """f_n(x) = arctan x + 1/n → arctan x рівномірно: lim_{x→∞} f_n = π/2 + 1/n → π/2."""
    xs = np.linspace(0, 1e6, 10_001)
    limits = [math.pi / 2 + 1 / n for n in (1, 10, 100)]
    for n, ln in zip((1, 10, 100), limits, strict=True):
        assert np.arctan(xs[-1]) + 1 / n == pytest.approx(ln, abs=1e-5)
    assert limits[-1] == pytest.approx(math.pi / 2, abs=0.011)


# ── Теорема 67 (Абель) ──────────────────────────────────────────────────────────


@pytest.mark.parametrize("m", [5, 50, 500])
def test_abel_uniform_log(m):
    assert U.abel_sup_error(m) <= 1 / (m + 1)
    assert U.log1p_partial(1.0, m) == pytest.approx(math.log(2), abs=1 / (m + 1))


def test_abel_arctan():
    xs = np.linspace(0, 1, 1001)
    for m in (10, 100):
        err = np.abs(np.arctan(xs) - U.arctan_partial(xs, m)).max()
        assert err <= 1 / (2 * m + 1)
    assert U.arctan_partial(1.0, 10**5) == pytest.approx(math.pi / 4, abs=1e-5)


# ── Застосування: Гіббс, Гливенко–Кантеллі, Бернштейн ─────────────────────────


def test_gibbs_overshoot_does_not_vanish():
    for n in (20, 200):
        x = np.linspace(1e-5, np.pi / (2 * n) * 3, 20_001)
        assert U.square_partial(x, n).max() == pytest.approx(U.GIBBS_PEAK, abs=2e-3)
    # але на [δ, π − δ] збіжність рівномірна
    x = np.linspace(0.3, np.pi - 0.3, 2001)
    errs = [np.abs(U.square_partial(x, n) - 1).max() for n in (20, 200, 2000)]
    assert errs[0] > errs[1] > errs[2] and errs[2] < 2e-3


def test_ks_statistic_matches_grid():
    rng = np.random.default_rng(1)
    s = rng.normal(size=200)
    grid = np.sort(np.concatenate([s, s - 1e-9, np.linspace(-5, 5, 10_001)]))
    ecdf = np.searchsorted(np.sort(s), grid, side="right") / len(s)
    brute = np.abs(ecdf - norm.cdf(grid)).max()
    assert U.ks_statistic(s, norm.cdf) == pytest.approx(brute, abs=1e-6)


# ── Задачі ──────────────────────────────────────────────────────────────────────


def test_problem_tent_l2():
    """f_n → 0 в L² ⟺ α < ½; в L¹ ⟺ α < 1; рівномірно — ніколи (α > 0)."""
    ns = (10**2, 10**4, 10**6)
    for alpha in (0.4, 0.5, 0.8):
        sup, l1, l2 = np.array([U.tent_norms(n, alpha) for n in ns]).T
        assert np.all(np.diff(sup) > 0) and np.all(np.diff(l1) < 0)  # sup → ∞, L¹ → 0
        trend = np.sign(np.round(np.diff(l2), 12))
        assert np.all(trend == np.sign(alpha - 0.5))  # L²: спадає / стала / росте


def test_problem_dkw():
    n = U.dkw_sample_size(0.05, 0.05)
    assert n == 738
    rng = np.random.default_rng(2)
    trials = 2000
    hits = [U.ks_statistic(rng.uniform(size=n), lambda x: x) > 0.05 for _ in range(trials)]
    # частота перевищень ≤ 0.05 з точністю до трьох стандартних похибок Монте-Карло
    assert np.mean(hits) <= 0.05 + 3 * math.sqrt(0.05 * 0.95 / trials)


def test_problem_powers_thresholds():
    assert U.power_threshold(0.99, 0.01) == 459
    assert U.power_threshold(0.999, 0.01) == 4603


def test_problem_weierstrass_terms():
    assert U.m_test_terms(0.5, 1e-3) == 11
    assert 0.5**11 / 0.5 <= 1e-3 < 0.5**10 / 0.5


def test_problem_abel_mean():
    """Обернене до теореми 67 хибне: Σ(−1)^n x^n → ½ при x → 1⁻, а в x = 1 ряд розбіжний."""
    c = (-1.0) ** np.arange(200_000)
    for x, exact in [(0.99, 1 / 1.99), (0.9999, 1 / 1.9999)]:
        assert U.abel_mean(c, x) == pytest.approx(exact)
    partial = np.cumsum(c[:10])
    assert set(partial) == {0.0, 1.0}
    c2 = c * np.arange(1, 200_001)
    assert U.abel_mean(c2, 0.999) == pytest.approx(1 / 1.999**2, rel=1e-6)


def test_problem_bernstein():
    xs = np.linspace(0, 1, 1001)

    def f(t):
        return np.abs(t - 0.5)

    errs = [U.sup_dist(U.bernstein(f, n, xs), f(xs)) for n in (10, 100, 1000)]
    assert errs[0] > errs[1] > errs[2]
    for n, e in zip((10, 100, 1000), errs, strict=True):
        assert e <= 1 / math.sqrt(2 * math.pi * n) + 1e-3
