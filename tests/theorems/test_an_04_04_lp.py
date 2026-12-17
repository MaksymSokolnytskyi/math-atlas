"""an.04.04, частина 3 (с. 561–572): Мінковський, Гельдер, Коші — Шварц, вкладення 𝓛ᵖ,
нееквівалентність Nₚ на C[0, 1], інтерполяція (наслідок 4); задачі — x^(−a)(1+x)^(−b), Стьюдент."""

import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import lp as L

X = np.linspace(0, 1, 20001)[1:]
DX = X[1] - X[0]
P_EXP = st.floats(1.0, 6.0)


def _poly(coeffs):
    return np.polyval(coeffs, X)


# ── теорема 40: Мінковський; теорема 46: Гельдер ─────────────────────────────


@settings(max_examples=60, deadline=None)
@given(
    st.lists(st.floats(-3, 3), min_size=2, max_size=5),
    st.lists(st.floats(-3, 3), min_size=2, max_size=5),
    P_EXP,
)
def test_thm40_minkowski(c1, c2, p):
    assert L.minkowski_gap(_poly(c1), _poly(c2), DX, p) >= -1e-9


@settings(max_examples=60, deadline=None)
@given(
    st.lists(st.floats(-3, 3), min_size=2, max_size=5),
    st.lists(st.floats(-3, 3), min_size=2, max_size=5),
    P_EXP,
    P_EXP,
)
def test_thm46_holder(c1, c2, p, q):
    assert L.holder_gap(_poly(c1), _poly(c2), DX, p, q) >= -1e-9


def test_thm40_monotone_and_homogeneous():
    f, g = np.sin(X) ** 2, np.sin(X) ** 2 + X
    for p in (1, 2, 3.5):
        assert L.grid_norm(f, DX, p) <= L.grid_norm(g, DX, p)
        assert L.grid_norm(-2.5 * f, DX, p) == pytest.approx(2.5 * L.grid_norm(f, DX, p))


def test_thm40_countable_convexity():
    """Nₚ(Σ uₙ) ≤ Σ Nₚ(uₙ) для uₙ = xⁿ/2ⁿ ≥ 0."""
    us = [X**n / 2**n for n in range(30)]
    for p in (1, 2, 4):
        assert L.grid_norm(sum(us), DX, p) <= sum(L.grid_norm(u, DX, p) for u in us) + 1e-12


@pytest.mark.parametrize("p", [1.0, 1.5, 2.0, 3.0, 10.0])
def test_conjugate_exponent(p):
    q = L.conjugate(p)
    assert (1 / p + (0 if math.isinf(q) else 1 / q)) == pytest.approx(1.0)
    if p != 1:
        assert q != 1 / (1 - p)  # друкарська помилка на с. 568


@settings(max_examples=40, deadline=None)
@given(st.floats(-2, 2), st.floats(-2, 2), st.floats(-2, 2), st.floats(-2, 2))
def test_cor2_cauchy_schwarz_complex(a, b, c, d):
    f = (a + 1j * b) * np.exp(2j * np.pi * X) + X
    g = (c + 1j * d) * X**2 + 1j
    assert L.cauchy_schwarz_gap(f, g, DX) >= -1e-9


def test_cor2_cauchy_schwarz_equality_iff_proportional():
    f = np.exp(1j * X) * (1 + X)
    assert L.cauchy_schwarz_gap(f, (2 - 3j) * f, DX) == pytest.approx(0, abs=1e-9)
    assert L.cauchy_schwarz_gap(f, f + X**2, DX) > 1e-4


# ── вкладення і контрприклади ─────────────────────────────────────────────────


@settings(max_examples=40, deadline=None)
@given(st.floats(1.0, 3.0), st.floats(0.0, 3.0), st.floats(0.2, 5.0))
def test_cor3_inclusion_finite_measure(r, extra, length):
    p = r + extra
    x = np.linspace(0, length, 4001)[1:]
    dx = x[1] - x[0]
    f = 1 + np.sin(3 * x) ** 2 * x
    assert L.grid_norm(f, dx, r) <= L.inclusion_constant(length, r, p) * L.grid_norm(f, dx, p) * (
        1 + 1e-9
    )


def test_remark1_power_on_unit_interval():
    """x^(−1/2) ∈ 𝓛¹([0, 1]), ∉ 𝓛²."""
    assert L.power_in_lp_near0(0.5, 1) and not L.power_in_lp_near0(0.5, 2)
    assert L.lp_norm(lambda x: x**-0.5, 0, 1, 1) == pytest.approx(2.0, rel=1e-6)
    for eps in (1e-2, 1e-4, 1e-6):  # ∫_ε^1 x^(−1) = ln(1/ε) → ∞
        assert L.lp_norm(lambda x: x**-0.5, eps, 1, 2) ** 2 == pytest.approx(
            math.log(1 / eps), rel=1e-6
        )


def test_remark2_no_inclusion_infinite_measure():
    """1/√(1 + x²) ∈ 𝓛²(ℝ), ∉ 𝓛¹(ℝ)."""
    f = lambda x: 1 / math.sqrt(1 + x * x)  # noqa: E731
    assert L.lp_norm(f, -math.inf, math.inf, 2) ** 2 == pytest.approx(math.pi, rel=1e-6)
    for big in (1e2, 1e4, 1e6):  # ∫_(−R)^R = 2 arsinh R → ∞
        assert L.lp_norm(f, -big, big, 1) == pytest.approx(2 * math.asinh(big), rel=1e-5)


@pytest.mark.parametrize("p", [1.0, 1.5, 2.0, 3.0])
@pytest.mark.parametrize("n", [2, 5, 20])
def test_remark3_tent_norms(n, p):
    x = np.linspace(0, 1, 400001)
    assert L.grid_norm(L.tent(n, x), x[1] - x[0], p) == pytest.approx(L.tent_norm(n, p), rel=2e-3)


def test_remark3_norms_not_equivalent():
    for p, q in ((1, 2), (2, 3), (1, 1.5)):
        ratios = [L.tent_ratio(n, p, q) for n in (10, 100, 1000, 10000)]
        assert ratios == sorted(ratios)
        assert ratios[-1] / ratios[0] == pytest.approx(1000 ** (1 / p - 1 / q))  # ~ n^(1/p − 1/q)


# ── наслідок 4: інтерполяція і лог-опуклість ─────────────────────────────────


@settings(max_examples=60, deadline=None)
@given(st.floats(1.0, 3.0), st.floats(0.0, 1.0), st.floats(0.1, 4.0))
def test_cor4_interpolation(p, t, q_extra):
    q = p + q_extra
    r = 1 / ((1 - t) / p + t / q)
    f = X**-0.2 * (1 + np.cos(7 * X) ** 2)
    assert L.interpolation_gap(f, DX, p, q, r) >= -1e-9
    al, be = L.interpolation_weights(p, q, r)
    assert al >= -1e-12 and be >= -1e-12 and 1 / r == pytest.approx(al / p + be / q)


def test_cor4_log_convexity():
    """ξ ↦ ln N_(1/ξ)(f) опукла: другі різниці ≥ 0."""
    a, b = 0.3, 1.0  # f = x^(−0.3)(1+x)^(−1): p ∈ ]1/1.3, 1/0.3[ ∩ [1, ∞[ = [1, 3.33[
    norm = lambda p: L.power_tail_norm_p(a, b, p) ** (1 / p)  # noqa: E731
    xis = np.linspace(0.31, 0.99, 30)
    y = L.log_norm_curve(norm, xis)
    assert np.all(np.diff(y, 2) >= -1e-10)


# ── задача 1: x^(−a)(1 + x)^(−b) ─────────────────────────────────────────────


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(0.5, 0.5, (1.0, 2.0)), (0.25, 1.0, (1.0, 4.0)), (0.0, 0.75, (4 / 3, math.inf))],
)
def test_task1_lp_interval(a, b, expected):
    lo, hi = L.lp_interval(a, b)
    assert lo == pytest.approx(expected[0]) and hi == pytest.approx(expected[1])


def test_task1_beta_formula_matches_quadrature():
    for a, b, p in ((0.25, 1.0, 2.0), (0.5, 0.5, 1.5), (0.1, 0.6, 3.0)):

        def f(x, a=a, b=b):
            return x**-a * (1 + x) ** -b

        num = L.lp_norm(f, 0, 1, p) ** p + L.lp_norm(f, 1, math.inf, p) ** p
        assert num == pytest.approx(L.power_tail_norm_p(a, b, p), rel=1e-5)


def test_task1_endpoints_diverge():
    a, b = 0.25, 1.0  # інтервал [1, 4[
    vals = [L.power_tail_norm_p(a, b, p) for p in (3.0, 3.9, 3.99, 3.999)]
    assert vals == sorted(vals) and vals[-1] > 100


# ── задача 2: моменти Стьюдента ──────────────────────────────────────────────


@pytest.mark.parametrize(("nu", "p"), [(3.0, 1.0), (3.0, 2.0), (5.0, 3.0), (10.0, 4.0), (2.5, 1.5)])
def test_task2_student_moment_formula(nu, p):
    assert L.student_abs_moment(nu, p) == pytest.approx(
        L.student_abs_moment_numeric(nu, p), rel=1e-6
    )


def test_task2_student_variance_and_blowup():
    assert L.student_abs_moment(5.0, 2.0) == pytest.approx(5 / 3)
    assert math.isinf(L.student_abs_moment(3.0, 3.0))
    norms = [L.student_lp_norm(4.0, p) for p in np.linspace(1, 3.9, 20)]
    assert norms == sorted(norms)  # наслідок 3: Nₚ неспадна при ‖μ‖ = 1
