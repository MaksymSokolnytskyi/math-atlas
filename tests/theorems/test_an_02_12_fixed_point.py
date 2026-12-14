"""Шварц, т. 1, гл. II §12 — теорема про нерухому точку (Banach fixed-point theorem).

Теорема як тест: висновки перевіряються на випадкових стисненнях, а кожна умова
теореми — контрприкладом, де її прибрано і висновок справді ламається.
"""

import itertools
import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import fixed_point as fp


@st.composite
def affine_contractions(draw):
    """f(x) = A x + b у ℝᵈ з ‖A‖₂ = k < 1 — стиснення з відомою константою й відомою x*."""
    d = draw(st.integers(1, 5))
    seed = draw(st.integers(0, 2**32 - 1))
    k = draw(st.floats(0.05, 0.95))
    rng = np.random.default_rng(seed)
    a = rng.standard_normal((d, d))
    a *= k / np.linalg.norm(a, 2)
    b = rng.standard_normal(d)
    x_star = np.linalg.solve(np.eye(d) - a, b)
    x0 = rng.standard_normal(d) * 10
    return (lambda x: a @ x + b), k, x0, x_star


@settings(max_examples=200, deadline=None)
@given(affine_contractions())
def test_a_priori_bound_holds(case):
    f, k, x0, x_star = case
    xs = fp.orbit(f, x0, 40)
    d01 = fp.euclidean(xs[0], xs[1])
    for n, x in enumerate(xs):
        assert fp.euclidean(x, x_star) <= fp.a_priori_bound(k, d01, n) * (1 + 1e-9) + 1e-12


@settings(max_examples=200, deadline=None)
@given(affine_contractions())
def test_solver_reaches_tolerance_and_point_is_fixed(case):
    f, k, x0, x_star = case
    res = fp.solve(f, x0, k=k, tol=1e-10)
    assert res.converged
    assert fp.euclidean(res.x, x_star) <= 1e-9
    assert res.iterations <= fp.iterations_needed(k, fp.euclidean(x0, f(x0)), 1e-10) + 1


@given(affine_contractions(), st.integers(0, 2**32 - 1))
def test_limit_does_not_depend_on_start(case, seed):
    """Єдиність: з будь-якої точки приходимо в ту саму x*."""
    f, k, x0, _ = case
    x1 = np.random.default_rng(seed).standard_normal(x0.shape) * 100
    a, b = fp.solve(f, x0, k=k, tol=1e-11), fp.solve(f, x1, k=k, tol=1e-11)
    assert fp.euclidean(a.x, b.x) <= 3e-11


# ── Контрприклади: прибираємо по одній умові ───────────────────────────────────


def test_without_completeness_no_fixed_point():
    """E = (0, 1] не повний; f(x) = x/2 — стиснення з k = 1/2, але x* = 0 ∉ E."""
    xs = fp.orbit(lambda x: x / 2, 1.0, 60)
    assert all(0 < x <= 1 for x in xs)  # орбіта не виходить з E…
    assert xs[-1] < 1e-17  # …але збігається до точки поза E


def test_k_must_be_strictly_less_than_one():
    """|f(x) − f(y)| < |x − y| (без рівномірного k < 1) не досить: f(x) = x + 1/x на [1, ∞)."""
    f = lambda x: x + 1 / x  # noqa: E731
    x, y = 1.0, 2.0
    assert abs(f(x) - f(y)) < abs(x - y)
    xs = fp.orbit(f, 1.0, 2000)
    # строго росте — нерухомої точки немає
    assert all(b > a for a, b in itertools.pairwise(xs))
    assert xs[-1] > math.sqrt(2 * 2000) * 0.99  # x_n² ≈ 2n → ∞


def test_invalid_k_rejected():
    with pytest.raises(ValueError):
        fp.a_priori_bound(1.0, 1.0, 3)
