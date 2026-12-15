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


# ── Шварц §12: задачі й застосування (an.02.12) ───────────────────────────────


# ── задача 1: cos x = x ─────────────────────────────────────────────────────────


def test_problem_cos():
    k = math.sin(1)  # |cos′| = |sin| ≤ sin 1 на [0, 1], cos([0, 1]) ⊂ [0, 1]
    d01 = 1 - math.cos(1)
    n_apriori = fp.iterations_needed(k, d01, 1e-6)
    assert n_apriori == 87
    xs = fp.orbit(math.cos, 1.0, 100)
    n_actual = next(n for n, x in enumerate(xs) if abs(x - fp.DOTTIE) <= 1e-6)
    assert n_actual == 32 and n_actual < n_apriori
    assert math.cos(fp.DOTTIE) == pytest.approx(fp.DOTTIE, abs=1e-15)


def test_coscos_contraction_on_line():
    """Зауваження 2°: cos на ℝ не стиск (sup|sin| = 1), але cos∘cos — стиск, тож нерухома точка cos єдина на ℝ."""
    kk = fp.coscos_contraction_constant()
    assert kk < math.sin(1) < 1 and kk == pytest.approx(0.4611, abs=1e-3)
    for x0 in (-50.0, 3.0, 100.0):
        assert fp.orbit(math.cos, x0, 200)[-1] == pytest.approx(fp.DOTTIE, abs=1e-12)


# ── задача 2: Кеплер ────────────────────────────────────────────────────────────


@pytest.mark.parametrize(("m", "e"), [(1.0, 0.5), (0.3, 0.9), (5.0, 0.2)])
def test_problem_kepler_contraction(m, e):
    x = fp.solve(fp.kepler_map(m, e), m, k=e, tol=1e-13).x
    assert x - e * math.sin(x) == pytest.approx(m, abs=1e-12)
    assert fp.iterations_needed(0.5, 0.5 * math.sin(1.0), 1e-12) == 40


# ── задача 3: value iteration ───────────────────────────────────────────────────


@pytest.mark.parametrize("gamma", [0.5, 0.9, 0.99])
def test_problem_value_iteration(gamma):
    rewards, trans = fp.toy_mdp()
    vstar = fp.toy_mdp_values(gamma)
    assert np.allclose(fp.bellman(vstar, rewards, trans, gamma), vstar)  # нерухома точка T
    vs = fp.value_iteration(gamma, 50)
    for n, v in enumerate(vs):
        assert np.max(np.abs(v - vstar)) <= fp.a_priori_bound(gamma, 1.0, n) + 1e-9


@given(
    st.lists(st.floats(-5, 5), min_size=3, max_size=3),
    st.lists(st.floats(-5, 5), min_size=3, max_size=3),
)
@settings(max_examples=50, deadline=None)
def test_bellman_is_gamma_contraction(v, w):
    rewards, trans = fp.toy_mdp()
    v, w = np.array(v), np.array(w)
    lhs = np.max(np.abs(fp.bellman(v, rewards, trans, 0.9) - fp.bellman(w, rewards, trans, 0.9)))
    assert lhs <= 0.9 * np.max(np.abs(v - w)) + 1e-12


def test_value_iteration_steps():
    assert fp.iterations_needed(0.9, 1.0, 1e-6) == 153


# ── задача 4: PageRank ─────────────────────────────────────────────────────────


def test_problem_pagerank():
    r = fp.pagerank()
    assert r.sum() == pytest.approx(1) and np.all(r > 0)
    assert list(np.argsort(-r)) == [2, 0, 1, 3, 4]
    assert r[4] == pytest.approx(0.15 / 5)  # на вершину 4 ніхто не посилається
    assert np.allclose(fp.google_step(r), r, atol=1e-12)


@given(
    st.lists(st.floats(0.01, 1), min_size=5, max_size=5),
    st.lists(st.floats(0.01, 1), min_size=5, max_size=5),
)
@settings(max_examples=50, deadline=None)
def test_google_contraction_l1(a, b):
    a, b = np.array(a) / sum(a), np.array(b) / sum(b)
    assert np.abs(fp.google_step(a) - fp.google_step(b)).sum() <= 0.85 * np.abs(a - b).sum() + 1e-12


# ── задача 5: Пікар ─────────────────────────────────────────────────────────────


def test_problem_picard():
    assert fp.picard_iterate_lipschitz(2.0, 1) == 2.0  # сам оператор не стиск на [0, 2]
    assert fp.first_contracting_power(2.0) == 4  # 2⁴/4! = 2/3 < 1
    t = np.linspace(0, 2, 2001)
    errs = [np.max(np.abs(np.exp(t) - fp.picard_taylor(n, t))) for n in range(12)]
    assert all(b < a for a, b in itertools.pairwise(errs))
    assert errs[10] < 1e-4


# ── теорема 46₂ ─────────────────────────────────────────────────────────────────


@given(st.floats(-3, 3), st.floats(-3, 3))
@settings(max_examples=60, deadline=None)
def test_param_dependence(l1, l2):
    """(1 − k)·d(a_λ, a_μ) ≤ sup_x d(f(x, λ), f(x, μ)) = |λ − μ| для f(x, λ) = λ + ½cos x."""
    a1, a2 = fp.param_fixed_point(l1), fp.param_fixed_point(l2)
    assert abs(a1 - a2) <= abs(l1 - l2) / (1 - 0.5) + 1e-10


def test_deq_continuous():
    w = np.array([[0.3, -0.4], [0.2, 0.5]])
    u = np.array([[1.0], [0.5]])
    k = np.linalg.norm(w, 2)
    assert k < 1
    z1 = fp.deq_fixed_point(np.array([0.7]), w, u)
    z2 = fp.deq_fixed_point(np.array([0.71]), w, u)
    assert np.allclose(z1, np.tanh(w @ z1 + u @ np.array([0.7])), atol=1e-11)
    assert np.linalg.norm(z1 - z2) <= np.linalg.norm(u, 2) * 0.01 / (1 - k) + 1e-10


def test_sierpinski_hutchinson():
    a = fp.SIERPINSKI.copy()
    sets = fp.orbit(fp.hutchinson, a, 6)
    dists = [fp.hausdorff(x, y) for x, y in itertools.pairwise(sets)]
    for d0, d1 in itertools.pairwise(dists):
        assert d1 == pytest.approx(d0 / 2, rel=1e-9)
