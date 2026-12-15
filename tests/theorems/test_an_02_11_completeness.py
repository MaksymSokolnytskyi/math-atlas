"""Шварц, гл. II §11 — повні метричні простори: теореми 39–45₂ як перевірювані твердження
і контрприклади на умови (неповні ℚ, (ℝ, d_arctg), (C[0,1], ‖·‖₁); продовження без повноти чи
без рівномірної неперервності)."""

from __future__ import annotations

import itertools
import math
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import completeness as K

# ── теореми 39, 40 ────────────────────────────────────────────────────────────


@given(st.integers(3, 60), st.floats(0.1, 5.0))
@settings(max_examples=40, deadline=None)
def test_cauchy_bounded_and_subsequence(n, scale):
    """x_k = scale·Σ_{j≤k} (−1)^j/(j+1)² — Коші; лежить у кулі радіуса R з теореми 39; підпослідовність теж Коші."""
    xs = list(np.cumsum([scale * (-1) ** j / (j + 1) ** 2 for j in range(n)]))
    diam = K.tail_diameters(xs)
    assert np.all(np.diff(diam) <= 1e-15)  # D_p не зростає
    p = int(np.nonzero(diam <= 1.0)[0][0])
    r = K.bound_radius(xs, p)
    assert all(abs(x - xs[p]) <= r + 1e-12 for x in xs)
    sub = xs[::2]
    dsub = K.tail_diameters(sub)
    assert all(dsub[k] <= diam[2 * k] + 1e-12 for k in range(len(sub)))


def test_cluster_point_of_cauchy_is_limit():
    """Теорема 40: послідовність Коші з точкою скупчення a збігається до a (тут a = π/4, ряд Лейбніца)."""
    xs = np.cumsum([(-1) ** j / (2 * j + 1) for j in range(4000)])
    a = math.pi / 4
    assert abs(xs[-1] - a) < 1e-3 and abs(xs[-2] - a) < 1e-3
    # без умови Коші точка скупчення — не границя: (−1)^n
    alt = [(-1) ** k for k in range(100)]
    assert K.cauchy_index(alt, 0.5) is None


# ── задача 1: «дірка» в ℚ ──────────────────────────────────────────────────────


def test_problem_heron():
    xs = K.heron(5)
    assert [str(x) for x in xs[:5]] == ["2", "3/2", "17/12", "577/408", "665857/470832"]
    for x in xs[1:]:
        p, q = x.numerator, x.denominator
        assert p * p - 2 * q * q == 1  # Пелль: x² − 2 = 1/q², отже x > √2 і x − √2 < 1/(2√2 q²)
        assert x * x > 2  # точно, у раціональних
        if q < 10**6:
            assert 0 < float(x) - math.sqrt(2) < 1 / (2 * math.sqrt(2) * q * q)
    assert all(a > b for a, b in itertools.pairwise(xs))
    # кожен член раціональний, границя √2 ∉ ℚ: x² = 2 не має раціонального розв'язку
    assert all(x * x != 2 for x in xs)


def test_quadratic_convergence():
    errs = [float(x) - math.sqrt(2) for x in K.heron(3)]
    for e0, e1 in itertools.pairwise(errs):
        assert e1 <= e0 * e0 / 2 + 1e-15  # e_{k+1} = e_k² / (2 x_k) ≤ e_k² / 2


# ── задача 2: C[0, 1] з нормою L¹ ──────────────────────────────────────────────


@pytest.mark.parametrize(("n", "m"), [(1, 2), (3, 7), (10, 100), (50, 51)])
def test_problem_ramps(n, m):
    x = np.linspace(0, 1, 400_001)
    fn, fm = K.ramp(n, x), K.ramp(m, x)
    assert K.l1_numeric(fn, fm, x) == pytest.approx(K.ramp_l1(n, m), abs=1e-6)
    assert np.max(np.abs(fn - fm)) == pytest.approx(K.ramp_sup(n, m), abs=1e-4)


def test_ramps_cauchy_l1_not_sup():
    assert K.ramp_l1(1000, 2000) < 1e-3  # Коші в L¹
    assert K.ramp_sup(1000, 2000) == pytest.approx(0.25)  # не Коші в sup-нормі
    x = np.linspace(0, 1, 200_001)
    step = (x > 0.5).astype(float)
    assert K.l1_numeric(K.ramp(500, x), step, x) == pytest.approx(
        1 / 2000, abs=1e-5
    )  # «границя» — розривна


# ── задача 3: (ℝ, d_arctg) неповний ────────────────────────────────────────────


@pytest.mark.parametrize("eps", [0.5, 0.1, 0.01, 0.001])
def test_problem_arctan_metric(eps):
    p = K.arctan_cauchy_index(eps)
    assert math.pi / 2 - math.atan(p) <= eps < math.pi / 2 - math.atan(p - 1)
    ns = range(p, p + 2000, 7)
    assert max(K.arctan_dist(a, b) for a in ns for b in ns) <= eps


def test_arctan_balls_not_compact():
    """Зауваження 1° до теореми 41: (ℝ, d_arctg) локально компактний, але великі замкнені кулі — некомпактні."""
    assert K.arctan_ball(0, 2.0) == (-math.inf, math.inf)  # куля = вся ℝ
    lo, hi = K.arctan_ball(10, 0.2)
    assert hi == math.inf and lo == pytest.approx(math.tan(math.atan(10) - 0.2))
    lo, hi = K.arctan_ball(0, 0.5)
    assert math.isfinite(lo) and math.isfinite(hi)  # малі кулі — відрізки, компактні


# ── задача 4: продовження 2^q з ℚ ──────────────────────────────────────────────


def test_problem_power_extension():
    target = 2 ** math.sqrt(2)
    conv = K.sqrt2_convergents(12)[1:]
    vals = K.extension_by_limits(math.sqrt(2), conv)
    lip = K.power_lipschitz(1, 2)
    for q, v in zip(conv, vals, strict=True):
        assert abs(v - target) <= lip * abs(float(q) - math.sqrt(2)) + 1e-12
    assert vals[-1] == pytest.approx(2.665144142690225, abs=1e-8)


@given(
    st.fractions(min_value=0, max_value=2, max_denominator=50),
    st.fractions(min_value=0, max_value=2, max_denominator=50),
)
@settings(max_examples=80, deadline=None)
def test_power_uniformly_continuous_on_rationals(q, r):
    assert (
        abs(K.power_on_rationals(q) - K.power_on_rationals(r))
        <= K.power_lipschitz(0, 2) * abs(float(q - r)) + 1e-12
    )


def test_extension_needs_uniform_continuity():
    """sin(1/x) на ]0, 1] неперервна, але не рівномірно: значення в x = 1/(πk + π/2) чергують ±1 → не продовжується в 0."""
    xs = [1 / (math.pi * k + math.pi / 2) for k in range(1, 200)]
    vals = [math.sin(1 / x) for x in xs]
    assert max(vals) == pytest.approx(1) and min(vals) == pytest.approx(-1)
    assert max(abs(a - b) for a, b in itertools.pairwise(xs)) < 0.1


def test_dyadics_dense():
    for level in range(1, 8):
        d = [float(q) for q in K.dyadics(level)]
        assert max(np.diff(d)) == pytest.approx(2.0**-level)
        assert d[0] == 0 and d[-1] == 2
    assert Fraction(3, 4) in K.dyadics(2)


# ── задача 5: некомпактність кулі (теорема Рісса) ──────────────────────────────


def test_problem_tents():
    x = np.linspace(0, 1, 2_000_001)
    tents = [K.tent(k, x) for k in range(6)]
    for i in range(6):
        assert np.max(tents[i]) == pytest.approx(1, abs=1e-5)
        for j in range(i):
            assert np.max(np.abs(tents[i] - tents[j])) == pytest.approx(1, abs=1e-5)


@pytest.mark.parametrize(("p", "d"), [(1, 2.0), (2, math.sqrt(2)), (4, 2**0.25), (math.inf, 1.0)])
def test_lp_basis(p, d):
    assert K.lp_basis_distance(p) == pytest.approx(d)


def test_finite_dim_packing_finite():
    """У ℝⁿ ε-розріджених точок у кулі скінченно багато (≤ (2/ε + 1)ⁿ), у C[0,1] — нескінченно (шатра)."""
    assert K.separated_in_cube(2, 0.5) == 25
    assert K.separated_in_cube(3, 1.0) == 27
