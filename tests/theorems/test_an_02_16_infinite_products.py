"""Шварц, гл. II §16: нескінченні добутки — теореми 68–72, добуток Ейлера, продовження ζ."""

from __future__ import annotations

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st
from hypothesis.extra.numpy import arrays

from mathkit.core import infinite_products as P

# ── Теорема 68: загальний член збіжного добутку → 1 ─────────────────────────────


def test_general_term_condition():
    # збіжний добуток: Π(1 + 1/k²) — частки сусідніх часткових добутків → 1
    k = np.arange(1, 10_001, dtype=float)
    pp = P.partial_products(1 + 1 / k**2)
    assert pp[-1] / pp[-2] == pytest.approx(1, abs=1e-7)
    # але для Π(1/k) → 0 члени 1/k не прямують до 1 — теорема 68 тут не діє
    assert P.partial_products(1 / k)[30] < 1e-30


# ── Теорема 69: добуток ⟺ ряд логарифмів ────────────────────────────────────────


@settings(max_examples=60, deadline=None)
@given(arrays(np.float64, 40, elements=st.floats(-0.4, 0.4, allow_nan=False)))
def test_product_is_exp_of_log_series(v):
    u = 1 + v * np.exp(1j * np.arange(40))  # комплексні множники з Re u > 0
    assert np.allclose(P.partial_products(u), np.exp(P.log_partial_sums(u)))


# ── Теорема 70 і приклад (II, 16; 2)–(II, 16; 3) ────────────────────────────────


def test_harmonic_products():
    for n in (10, 100, 1000):
        assert P.p_series_product(1, n) == pytest.approx(n + 1)  # (1 + 1/1)⋯(1 + 1/n)
        assert P.p_series_product(1, n, -1) == pytest.approx(1 / n)  # (1 − 1/2)⋯(1 − 1/n)


@pytest.mark.parametrize("alpha", [1.5, 2.0, 3.0])
def test_p_product_converges(alpha):
    a, b = P.p_series_product(alpha, 10**5), P.p_series_product(alpha, 10**6)
    assert b / a == pytest.approx(1, abs=2 * 10 ** (5 * (1 - alpha)))
    c, d = P.p_series_product(alpha, 10**5, -1), P.p_series_product(alpha, 10**6, -1)
    assert d > 0.1 and d / c == pytest.approx(1, abs=2 * 10 ** (5 * (1 - alpha)))


def test_known_products():
    assert P.p_series_product(2, 10**6) == pytest.approx(math.sinh(math.pi) / math.pi, rel=2e-6)
    assert P.p_series_product(2, 10**6, -1) == pytest.approx(0.5, rel=2e-6)


def test_conditional_series_product_to_zero():
    """Σ(−1)^k/√k збігається, але Π(1 + (−1)^k/√k) → 0: ln(1 + v) = v − v²/2 + …, а Σ v²/2 = ∞."""
    vals = [P.alternating_sqrt_product(n) for n in (10**2, 10**4, 10**6)]
    assert vals[0] > vals[1] > vals[2]
    # швидкість ~ C/√n, бо Σ v_k²/2 = Σ 1/(2k) ≈ ½ ln n
    assert vals[1] / vals[2] == pytest.approx(10, rel=0.05)


# ── Добутки функцій ─────────────────────────────────────────────────────────────


def test_sine_product_locally_uniform():
    for a in (1.0, 3.0):
        x = np.linspace(-a, a, 601)
        errs = [np.abs(P.sine_product(x, n) - np.sin(np.pi * x)).max() for n in (100, 1000)]
        assert errs[1] < errs[0] / 5  # рівномірно на [−a, a]
    # на всьому ℝ — ні: на відрізку [n+1, n+2] часткові добутки ростуть як |x|^{2n+1}
    x = np.linspace(51.2, 51.3, 11)
    assert np.abs(P.sine_product(x, 50)).max() > 1e10


def test_wallis():
    assert P.wallis(250) / (math.pi / 2) - 1 == pytest.approx(-1 / 1000, rel=0.01)
    assert abs(P.wallis(250) / (math.pi / 2) - 1) <= 1e-3 < abs(P.wallis(249) / (math.pi / 2) - 1)


# ── Теореми 71–72: добуток Ейлера ───────────────────────────────────────────────


@pytest.mark.parametrize("s", [2.0, 3.0, 1.5 + 2j])
def test_euler_product(s):
    exact = P.zeta_partial(s, 10**6)
    if complex(s).real < 2:
        exact = P.zeta_via_eta(s, 10**6)
    g = P.euler_partial(s, P.primes_up_to(10**5))
    assert g == pytest.approx(exact, rel=1e-3)


def test_euler_partial_is_sum_over_smooth_numbers():
    """(II, 16; 9): G_m(1) = Σ 1/ν по ν з простими дільниками ≤ p_m ≥ 1 + 1/2 + … + 1/m."""
    pr = P.primes_up_to(7)
    g = P.euler_partial(1, pr).real  # = 2·3/2·5/4·7/6 = 35/8
    assert g == pytest.approx(35 / 8)
    partial = P.smooth_numbers_sum(pr, 10**5)
    assert partial < g and partial == pytest.approx(g, rel=0.01)
    assert g >= sum(1 / k for k in range(1, 8))  # (II, 16; 13) з m = 7


def test_theorem_72_divergence():
    vals = [P.euler_partial(1, P.primes_up_to(n)).real for n in (10, 10**3, 10**5)]
    assert vals[0] < vals[1] < vals[2]
    # Мертенс: Π_{p≤x} (1 − 1/p)^{-1} ~ e^γ ln x
    assert vals[2] == pytest.approx(math.exp(0.5772156649) * math.log(10**5), rel=0.01)


def test_prime_reciprocals():
    for n in (10**4, 10**6):
        assert P.prime_reciprocal_sum(n) == pytest.approx(
            math.log(math.log(n)) + P.MERTENS, abs=2e-3
        )


# ── Зауваження: ζ_a і продовження ζ на σ > 0 ──────────────────────────────────


@pytest.mark.parametrize("s", [0.5, 1.0, 0.3 + 4j, 2.0])
def test_eta_remainder(s):
    full = P.eta_averaged(s, 10**6)
    for m in (10, 100, 1000):
        assert abs(P.eta_partial(s, m) - full) <= P.eta_remainder_bound(s, m) + 1e-6


def test_zeta_continuation():
    assert P.zeta_via_eta(2) == pytest.approx(math.pi**2 / 6, abs=1e-9)
    assert P.zeta_via_eta(0.5) == pytest.approx(-1.4603545088, abs=1e-6)
    assert P.eta_averaged(1, 10**5) == pytest.approx(math.log(2), abs=1e-9)
    for h in (1e-2, 1e-3):  # ζ(s) − 1/(s − 1) → γ
        assert (P.zeta_via_eta(1 + h) - 1 / h).real == pytest.approx(0.5772156649, abs=0.01)


# ── Задачі ──────────────────────────────────────────────────────────────────────


def test_problem_survival():
    k = np.arange(1, 100_001, dtype=float)
    assert P.survival(1 / (k + 1) ** 2)[-1] == pytest.approx(0.5, abs=1e-5)
    assert P.survival(1 / (k + 1))[-1] == pytest.approx(1 / 100_001)


def test_problem_euler_primes_100():
    pr = P.primes_up_to(100)
    assert len(pr) == 25
    g = P.euler_partial(2, pr).real
    assert math.pi**2 / 6 - g == pytest.approx(0.00299, abs=2e-5)
    assert g < math.pi**2 / 6


def test_problem_eta_terms():
    tol = 1e-3 * abs(1 - 2**0.5)
    assert P.eta_terms_needed(0.5, tol) == 5_828_427
    err = abs(P.eta_averaged(0.5, 100) / (1 - 2**0.5) - (-1.4603545088))
    assert err < 1e-3  # усереднення: досить ~100 членів


def test_problem_wallis_terms():
    n = next(n for n in range(1, 1000) if abs(P.wallis(n) / (math.pi / 2) - 1) <= 1e-3)
    assert n == 250
