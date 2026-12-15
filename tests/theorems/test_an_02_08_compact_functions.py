"""Шварц, гл. II §8 — неперервні функції на компактах: теореми 28–29 (образ компакта, екстремуми),
відстань до множини (II, 8; 1), Д'Аламбер (теорема 30), напівнеперервність, Гейне–Кантор (теорема 31)."""

from __future__ import annotations

import itertools
import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st
from numpy.polynomial import Polynomial

from mathkit.core import compact_functions as F

# ── теорема 29 і контрприклади на умови ───────────────────────────────────────


@given(st.lists(st.floats(-3, 3), min_size=3, max_size=6))
@settings(max_examples=50, deadline=None)
def test_max_attained_on_compact(coeffs):
    """Многочлен на [−1, 1] досягає максимуму: грубий і точний максимуми збігаються, точка — в [−1, 1]."""
    p = Polynomial(coeffs).trim(1e-6)
    xs = np.linspace(-1, 1, 200001)
    i = int(np.argmax(p(xs)))
    crit = [float(np.clip(r.real, -1, 1)) for r in p.deriv().roots() if abs(r.imag) < 1e-6]
    cand = [-1.0, 1.0, *crit]
    assert max(p(c) for c in cand) == pytest.approx(p(xs[i]), abs=1e-5)


def test_conditions_needed():
    """Без компактності: arctan на ℝ не досягає sup = π/2; x на ]0, 1[ — ні sup, ні inf;
    без неперервності: 1/x на ]0, 1], f(0) = 0 — необмежена на компакті [0, 1]."""
    xs = np.linspace(-1e6, 1e6, 100001)
    assert np.all(np.arctan(xs) < math.pi / 2)
    assert np.arctan(1e6) > math.pi / 2 - 1e-5
    t = np.geomspace(1e-12, 1, 1000)
    assert (1 / t).max() > 1e11


def test_positive_bounded_below():
    """Наслідок 1: f > 0 неперервна на компакті ⇒ f ≥ δ > 0; на ]0, 1] (не компакт) f = x — ні."""
    xs = np.linspace(0, 2 * math.pi, 100001)
    f = 2 + np.sin(xs) * np.cos(3 * xs)
    assert f.min() > 1.0


# ── відстань до множини ────────────────────────────────────────────────────────


@given(st.tuples(st.floats(-5, 5), st.floats(-5, 5)), st.tuples(st.floats(-5, 5), st.floats(-5, 5)))
@settings(max_examples=60, deadline=None)
def test_distance_lipschitz(a, b):
    """(II, 8; 1): |d(a', F) − d(a, F)| ≤ d(a, a')."""
    rng = np.random.default_rng(0)
    pts = rng.normal(size=(300, 2))
    da, db = F.dist_to_points(np.array(a), pts)[0], F.dist_to_points(np.array(b), pts)[0]
    assert abs(da - db) <= math.dist(a, b) + 1e-12


def test_problem_nearest_parabola():
    x, y, d = F.nearest_on_parabola((3.0, 0.0))
    assert (x, y) == pytest.approx((1.0, 1.0)) and d == pytest.approx(math.sqrt(5))
    t = np.linspace(-5, 5, 400001)
    assert np.hypot(t - 3, t**2).min() == pytest.approx(d, abs=1e-8)


def test_problem_disk_hyperbola():
    assert F.disk_hyperbola_distance(4.0) == pytest.approx(2 * math.sqrt(2) - 1)
    t = np.geomspace(1e-3, 1e3, 400001)
    gap = np.hypot(t, 4 / t).min() - 1
    assert gap == pytest.approx(2 * math.sqrt(2) - 1, abs=1e-6)
    # гіпербола й асимптота: відстань 4/x → 0, але не досягається
    assert (4 / t).min() > 0 and (4 / t)[-1] < 1e-2


# ── Д'Аламбер ─────────────────────────────────────────────────────────────────


def test_problem_dalembert_step():
    co = [3, -3, 0, 1]  # z³ − 3z + 3
    c = F.taylor_at(co, 1)
    assert c == pytest.approx([1, 0, 3, 1])  # P(1) = 1, P'(1) = 0 ⇒ k = 2
    z1, k = F.descent_step(co, 1)
    assert k == 2 and abs(z1.real - 1) < 1e-12 and z1.imag > 0  # напрям — уздовж уявної осі
    p = Polynomial(co)
    assert abs(p(z1)) < 1
    r = math.sqrt(math.sqrt(11) - 3)  # оптимальний крок: ρ² = √11 − 3
    assert abs(p(1 + 1j * r)) == pytest.approx(0.18508, abs=1e-5)
    assert np.all(np.abs(p(np.linspace(-0.5, 1.5, 2001))) >= 1 - 1e-12)  # на ℝ біля 1 — мінімум


@given(
    st.lists(
        st.complex_numbers(max_magnitude=3, allow_nan=False, allow_infinity=False),
        min_size=2,
        max_size=5,
    ),
    st.complex_numbers(max_magnitude=2, allow_nan=False, allow_infinity=False),
)
@settings(max_examples=30, deadline=None)
def test_descent_reaches_root(lower, z0):
    co = [*lower, 1.0]
    path = F.descent_path(co, z0, 200)
    p = Polynomial(co)
    vals = [abs(p(z)) for z in path]
    assert all(b < a for a, b in itertools.pairwise(vals))  # строгий спуск
    assert vals[-1] < 1e-6 or len(path) == 201


def test_min_modulus_radius():
    co = [3, -3, 0, 1]
    r = F.min_modulus_radius(co)
    th = np.linspace(0, 2 * math.pi, 2000)
    for rad in (r, 1.5 * r, 4 * r):
        assert np.all(np.abs(Polynomial(co)(rad * np.exp(1j * th))) >= 3)


# ── рівномірна неперервність ──────────────────────────────────────────────────


@pytest.mark.parametrize("r,delta", [(1, 0.01), (3, 0.01), (3, 0.1), (10, 0.05)])
def test_problem_modulus_square(r, delta):
    assert F.modulus(lambda x: x**2, 0, r, delta) == pytest.approx(F.sq_modulus(r, delta), rel=2e-3)


def test_problem_eta():
    assert F.eta_for(np.sqrt, 0, 4, 0.1) == pytest.approx(0.01, rel=2e-2)  # √x: η = ε²
    assert F.eta_for(lambda x: x**2, 0, 3, 0.1) == pytest.approx(F.sq_eta(3, 0.1), rel=2e-2)
    etas = [F.sq_eta(r, 0.1) for r in (1, 10, 100, 1000)]
    assert all(b < a for a, b in itertools.pairwise(etas)) and etas[-1] < 1e-4  # x² на ℝ: inf η = 0


def test_problem_holder():
    x = F.holder_violation(0.1, 10)
    assert 1e-29 < x < 1e-27
    assert F.inv_log(np.array([x]))[0] == pytest.approx(10 * x**0.1)
    y = x / 10
    assert F.inv_log(np.array([y]))[0] > 10 * y**0.1  # лівіше — порушення
    assert F.holder_violation(0.5, 1) == 0.5


def test_lipschitz_implies_uc():
    eps = 0.01
    assert F.modulus(np.sin, -10, 10, eps) <= eps + 1e-12  # sin 1-ліпшицева: η = ε


def test_interpolation_error_bounded_by_modulus():
    for n in (4, 16, 64):
        h = 1 / n
        assert F.pl_interpolation_error(np.sqrt, 0, 1, n) <= F.modulus(np.sqrt, 0, 1, h) + 1e-12
