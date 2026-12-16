"""Шварц, гл. III §2: розриви першого роду, теорема 3, функція Тома, монотонна «драбина», похідна,
Ролль, Лагранж, Тейлор, теорема 7, Дарбу, опуклі функції (теорема 7₂, Єнсен)."""

from __future__ import annotations

import itertools
import math
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import real_functions as R
from mathkit.core.logic import thomae, thomae_bad_points

# ── Розриви першого роду, коливання, стрибок ──────────────────────────────────────


def test_oscillation_and_jump():
    # removable: f(a−0) = f(a+0) ≠ f(a) — стрибок 0, коливання ≠ 0
    assert R.jump(1.0, 1.0) == 0 and R.oscillation(1.0, 3.0, 1.0) == 2
    # сходинка: f(0−0) = 0, f(0) = 0.5, f(0+0) = 1
    assert R.oscillation(0.0, 0.5, 1.0) == 1 and R.jump(0.0, 1.0) == 1
    assert R.oscillation(2.0, 2.0, 2.0) == 0  # неперервність


def test_sin_inv_not_first_kind():
    """sin(1/x) не має однобічних границь у 0: на xₙ = 1/(π/2 + 2πn) значення 1, на 1/(3π/2 + 2πn) −1."""
    n = np.arange(1, 1000)
    up = np.sin(np.pi / 2 + 2 * np.pi * n)
    down = np.sin(3 * np.pi / 2 + 2 * np.pi * n)
    assert np.allclose(up, 1) and np.allclose(down, -1)


# ── Теорема 3 і функція Тома ─────────────────────────────────────────────────────


@pytest.mark.parametrize("k", [2, 5, 10, 30])
def test_thomae_large_oscillation_finite(k):
    """Точки [0, 1] з коливанням ≥ 1/k — раціональні зі знаменником ≤ k: скінченна множина."""
    pts = thomae_bad_points(1 / k - 1e-12)
    assert all(thomae(p) >= Fraction(1, k) for p in pts)
    assert len(pts) == 1 + sum(_phi(q) for q in range(1, k + 1))  # 0/1 і p/q, НСД = 1, 0 < p ≤ q


def _phi(n):
    return sum(1 for m in range(1, n + 1) if math.gcd(m, n) == 1)


def test_thomae_jump_zero_oscillation_positive():
    """У раціональній точці: f(a±0) = 0, f(a) = 1/q — стрибок 0, коливання 1/q."""
    a = Fraction(3, 7)
    assert R.jump(0.0, 0.0) == 0
    assert R.oscillation(0.0, float(thomae(a)), 0.0) == pytest.approx(1 / 7)


# ── Монотонна функція з щільними розривами (III, 2; 6–10) ────────────────────────


def test_staircase_increasing_and_jumps():
    xs = np.linspace(0.001, 0.999, 300)
    vals = [R.staircase(x) for x in xs]
    assert all(b >= a for a, b in itertools.pairwise(vals))
    for r, h in R.staircase_jumps(20)[:8]:
        left = R.staircase(r)  # неперервна зліва: f(r) = f(r − 0)
        right = R.staircase(r + Fraction(1, 10**12))
        assert right - left == pytest.approx(h, rel=1e-6)


@settings(max_examples=40, deadline=None)
@given(st.floats(0.11, 0.99))
def test_staircase_strict(x):
    """f(x) − f(y) = Σ_{y ≤ r < x} h(r) > 0 (III, 2; 7): між y < x завжди є раціональне з переліку."""
    y = x - 0.1
    assert any(y <= r < x for r, _ in R.staircase_jumps(2000))
    assert R.staircase(x) >= R.staircase(y)


def test_big_jumps_finite():
    assert len(R.big_jumps(1e-3)) == 9  # 2⁻ᵏ ≥ 10⁻³ ⟺ k ≤ 9


# ── Похідна, Ролль, Лагранж, Тейлор ─────────────────────────────────────────────


def test_one_sided_derivatives_abs():
    f = abs
    assert R.right_derivative(f, 0.0) == pytest.approx(1)
    assert R.left_derivative(f, 0.0) == pytest.approx(-1)


def test_rolle_counterexample():
    """1 − |x| на [−1, 1]: f(±1) = 0, але f' ≠ 0 ніде — немає похідної в 0 (рис. 5)."""
    f = lambda x: 1 - abs(x)  # noqa: E731
    for x in np.linspace(-0.99, 0.99, 50):
        if abs(x) > 1e-6:
            assert abs(R.right_derivative(f, x)) == pytest.approx(1)
    assert R.right_derivative(f, 0.0) == pytest.approx(-1) and R.left_derivative(
        f, 0.0
    ) == pytest.approx(1)


@settings(max_examples=60, deadline=None)
@given(st.floats(-2, 0), st.floats(0.5, 3))
def test_mean_value(a, length):
    b = a + length
    cs = R.mean_value_points(np.sin, np.cos, a, b)
    slope = (np.sin(b) - np.sin(a)) / (b - a)
    assert cs and all(a < c < b and np.cos(c) == pytest.approx(slope, abs=1e-6) for c in cs)


def test_mean_value_sqrt_infinite_derivative():
    """Теорема 5 дозволяє f' = +∞: √x на [0, 1], c = 1/4."""
    cs = R.mean_value_points(np.sqrt, lambda x: 0.5 / np.sqrt(x), 0.0, 1.0)
    assert cs == [pytest.approx(0.25)]


@pytest.mark.parametrize("m", [0, 1, 2, 4])
def test_taylor_lagrange_exp(m):
    """eˣ: остача hᵐ⁺¹/(m+1)! e^{x+θh}, θ ∈ ]0, 1[ єдине."""
    x, h = 0.3, 0.8
    thetas = R.taylor_theta(np.exp, [math.exp(x)] * (m + 1), np.exp, x, h)
    assert len(thetas) == 1 and 0 < thetas[0] < 1


def test_taylor_aux_rolle():
    """g з (III, 2; 5): g(a) = g(b) = 0 при правильному λ, і g'(c) = 0 ⟺ f⁽ᵐ⁺¹⁾(c) = λ."""
    a, b, m = 0.0, 1.2, 2
    derivs = [np.sin, np.cos, lambda x: -np.sin(x)]
    rem = np.sin(b) - R.taylor_poly([np.sin(a), np.cos(a), -np.sin(a)], b - a)
    lam = rem * math.factorial(m + 1) / (b - a) ** (m + 1)
    g = R.taylor_aux(derivs, b, lam)
    assert g(a) == pytest.approx(0, abs=1e-12) and g(b) == pytest.approx(0, abs=1e-12)
    cs = R.roots_on_grid(lambda x: -np.cos(x) - lam, a, b)  # f''' = −cos
    assert cs and all(a < c < b for c in cs)


# ── Теорема 7, Дарбу ─────────────────────────────────────────────────────────────


def test_x_cubed():
    xs = np.linspace(-1, 1, 101)
    assert np.all(np.diff(xs**3) > 0)
    assert R.right_derivative(lambda x: x**3, 0.0) == pytest.approx(0, abs=1e-6)


def test_darboux_function():
    # f'(0) = 0 за означенням: |f(h)/h| ≤ |h|
    for h in [1e-2, 1e-4, 1e-6]:
        assert abs(R.darboux(h) / h) <= h
    # f' не має границі в 0: значення ±1 на xₙ = 1/(nπ)
    n = np.arange(100, 110)
    vals = R.darboux_prime(1 / (n * np.pi))
    assert np.allclose(np.abs(vals), 1, atol=0.01) and vals.min() < 0 < vals.max()


@settings(max_examples=40, deadline=None)
@given(st.floats(-0.9, 0.9))
def test_darboux_intermediate_value(gamma):
    """На [a, b] з f'(a) < γ < f'(b) є c з f'(c) = γ, хоча f' розривна."""
    n = 40
    a, b = 1 / (2 * n * np.pi), 1 / ((2 * n - 1) * np.pi)  # f'(a) ≈ −1, f'(b) ≈ +1
    assert R.darboux_prime(a) < gamma < R.darboux_prime(b)
    cs = R.roots_on_grid(lambda x: R.darboux_prime(x) - gamma, a, b)
    assert cs


# ── Опуклі функції ───────────────────────────────────────────────────────────────


@settings(max_examples=40, deadline=None)
@given(st.integers(0, 10**6))
def test_convex_examples(seed):
    rng = np.random.default_rng(seed)
    for f in (np.exp, np.abs, lambda x: x**2, lambda x: np.maximum(x, 0)):
        assert R.is_convex_sampled(f, -3, 3, rng)
    assert not R.is_convex_sampled(np.sin, 0, 3, rng)
    xs, ws = rng.normal(size=6), rng.uniform(0, 1, 6)
    assert R.jensen_gap(np.exp, xs, ws) >= -1e-12


def test_slopes_increasing():
    """(III, 2; 10): h ↦ (f(x+h) − f(x))/h зростає для опуклої."""
    hs = np.linspace(0.01, 2, 100)
    q = (np.exp(0.5 + hs) - np.exp(0.5)) / hs
    assert np.all(np.diff(q) > 0)


def test_one_sided_derivative_inequalities():
    """(III, 2; 9): f'_л ≤ f'_п і f'_п(x₁) ≤ (f(x₂)−f(x₁))/(x₂−x₁) ≤ f'_л(x₂)."""
    g, left, right, _pts, _wts = R.kinked_convex(40)
    rng = np.random.default_rng(1)
    for _ in range(200):
        x1, x2 = np.sort(rng.uniform(0.01, 0.99, 2))
        s = (g(x2) - g(x1)) / (x2 - x1)
        assert left(x1) <= right(x1) + 1e-12
        assert right(x1) <= s + 1e-9 and s <= left(x2) + 1e-9


def test_kinked_convex_countable_kinks():
    g, left, right, pts, wts = R.kinked_convex(40)
    for p, w in zip(pts, wts, strict=True):
        assert right(p) - left(p) == pytest.approx(2 * w)  # злам у кожному раціональному
    assert R.is_convex_sampled(g, 0, 1, np.random.default_rng(0))


def test_convex_endpoint_semicontinuity():
    """(III, 2; 8): на [0, 1] опукла може «підскочити» в кінці, але лише вгору: f(1) ≥ f(1−0)."""
    f = lambda x: np.where(np.asarray(x) >= 1, 2.0, np.asarray(x) ** 2)  # noqa: E731
    assert R.is_convex_sampled(f, 0, 1, np.random.default_rng(0))
    g = lambda x: np.where(np.asarray(x) >= 1, 0.0, np.asarray(x) ** 2)  # noqa: E731
    gap = R.chord_gap(g, 0.5, 1.0, np.array([0.01]))
    assert gap[0] < 0  # падіння вниз порушує опуклість
