"""Шварц, гл. III §6: теорема 16 (симетрія f'') і її доведення через A/t², контрприклад Пеано,
(III, 6; 22₂) для одночленів, (III, 6; 23–25), теорема 16₂ (кількість різних похідних), формула
Лейбніца (III, 6; 36), друга похідна композиції (III, 6; 38–39), норма Cᵐ (III, 6; 27₂)."""

from __future__ import annotations

from math import comb

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import derivatives as D
from mathkit.core import multiindex as M

# ── Теорема 16 ────────────────────────────────────────────────────────────────────


def _f(p):
    return np.sin(p[0] * p[1]) + p[0] ** 3 * p[1] + np.exp(p[1] - p[0] ** 2)


def _hess_exact(p):
    x, y = p
    s, c = np.sin(x * y), np.cos(x * y)
    e = np.exp(y - x**2)
    fxx = -(y**2) * s + 6 * x * y + e * (4 * x**2 - 2)
    fxy = c - x * y * s + 3 * x**2 - 2 * x * e
    fyy = -(x**2) * s + e
    return np.array([[fxx, fxy], [fxy, fyy]])


@settings(max_examples=30, deadline=None)
@given(st.floats(-1, 1), st.floats(-1, 1))
def test_theorem16_hessian_symmetric(x, y):
    """(III, 6; 5): f''(a)(X, Y) = f''(a)(Y, X) — гессіан C²-функції симетричний."""
    hess = D.hessian(_f, [x, y], h=1e-4)
    assert np.allclose(hess, hess.T, atol=1e-6)
    assert np.allclose(hess, _hess_exact([x, y]), atol=1e-4)


def test_theorem16_proof_quotient():
    """A/t² (III, 6; 5₂) симетричне за X, Y і прямує до f''(a)(X, Y) (III, 6; 11–14)."""
    a, x, y = np.array([0.3, -0.2]), np.array([1.0, 0.5]), np.array([-0.4, 1.2])
    target = x @ _hess_exact(a) @ y
    errs = [abs(D.second_difference(_f, a, x, y, t) - target) for t in [1e-1, 1e-2, 1e-3]]
    assert errs[0] > errs[1] > errs[2] and errs[2] < 1e-2
    assert D.second_difference(_f, a, x, y, 1e-2) == pytest.approx(
        D.second_difference(_f, a, y, x, 1e-2)
    )


def test_peano_mixed_partials_differ():
    """Контрприклад до симетрії без f''(0): ∂_y(∂_x f)(0) = −1, ∂_x(∂_y f)(0) = 1."""
    h = 1e-6
    fx_on_y = D.peano_partials(0.0, h)[0] / h  # ∂_x f(0, h) = −h
    fy_on_x = D.peano_partials(h, 0.0)[1] / h  # ∂_y f(h, 0) = h
    assert fx_on_y == pytest.approx(-1.0) and fy_on_x == pytest.approx(1.0)


def test_peano_partials_correct():
    """Аналітичні частинні похідні прикладу Пеано збігаються з різницевими."""
    rng = np.random.default_rng(1)
    for x, y in rng.uniform(-1, 1, size=(20, 2)):
        h = 1e-6
        fx = (D.peano_example(x + h, y) - D.peano_example(x - h, y)) / (2 * h)
        fy = (D.peano_example(x, y + h) - D.peano_example(x, y - h)) / (2 * h)
        assert np.allclose(D.peano_partials(x, y), (fx, fy), atol=1e-6)


def test_peano_second_derivative_discontinuous():
    """Чому теорема 16 не застосовна: ∂_x∂_y f розривна в 0 — уздовж осей ±1, на діагоналі 0."""
    h = 1e-5

    def fyx(x, y):  # ∂_x(∂_y f)
        return (D.peano_partials(x + h, y)[1] - D.peano_partials(x - h, y)[1]) / (2 * h)

    near_axis = fyx(1e-2, 0.0)
    near_diag = fyx(1e-2, 1e-2)
    assert abs(near_axis - near_diag) > 0.5


# ── Похідні m-го порядку ──────────────────────────────────────────────────────────


@settings(max_examples=25, deadline=None)
@given(st.integers(0, 10_000))
def test_monomial_derivative_formula(seed):
    """(III, 6; 22₂): для f(x) = L x³ похідна f'(x)Y = 3 L(x, x, Y), f''(x)(Y, Z) = 6 L(x, Y, Z)."""
    rng = np.random.default_rng(seed)
    big_l = D.symmetrize(rng.normal(size=(2, 2, 2)))
    x, y, z = rng.normal(size=(3, 2))

    def f(p):
        return D.multilinear_eval(big_l, p, p, p)

    h = 1e-5
    num_d1 = (f(x + h * y) - f(x - h * y)) / (2 * h)
    assert num_d1 == pytest.approx(
        D.multilinear_eval(D.monomial_derivative(big_l, x, 1), y), abs=1e-6
    )
    assert D.multilinear_eval(D.monomial_derivative(big_l, x, 2), y, z) == pytest.approx(
        6 * D.multilinear_eval(big_l, x, y, z)
    )
    assert D.multilinear_eval(D.monomial_derivative(big_l, x, 0)) == pytest.approx(f(x))


def test_formula_23_hessian_bilinear():
    """(III, 6; 23): f''(a)(X, Y) = Σ XᵢYⱼ ∂²f/∂xᵢ∂xⱼ = Xᵀ H Y."""
    a = np.array([0.4, 0.1])
    hess = _hess_exact(a)
    x, y = np.array([1.0, -2.0]), np.array([0.5, 0.3])
    assert D.multilinear_eval(hess, x, y) == pytest.approx(x @ hess @ y)


def test_theorem16_2_count_distinct_partials():
    """Теорема 16₂: з nᵐ частинних похідних порядку m різних не більше C(n+m−1, m)."""
    assert M.n_mixed_partials(3, 2) == (9, 6)
    assert M.n_mixed_partials(2, 3) == (8, 4)
    # тензор третіх похідних x²y + y³ симетричний — перевірка через symmetrize
    t = np.zeros((2, 2, 2))
    t[0, 0, 1] = t[0, 1, 0] = t[1, 0, 0] = 2.0  # ∂³/∂x²∂y (x²y) = 2
    t[1, 1, 1] = 6.0
    assert np.allclose(D.symmetrize(t), t)


# ── Мультиіндекси й Лейбніц ───────────────────────────────────────────────────────


def test_multiindex_notation():
    """(III, 6; 26–27): p = (1, 0, 2), |p| = 3, p! = 2, (p over q), xᵖ."""
    p = (1, 0, 2)
    assert sum(p) == 3 and M.mfactorial(p) == 2
    assert M.mbinom(p, (1, 0, 1)) == 2
    assert M.mpower([2.0, 5.0, 3.0], p) == pytest.approx(18.0)
    assert len(M.below(p)) == 2 * 1 * 3


@settings(max_examples=30, deadline=None)
@given(st.integers(0, 10_000), st.integers(0, 3), st.integers(0, 3))
def test_leibniz_two_variables(seed, p1, p2):
    """(III, 6; 36₂): D^p(uv) = Σ_{q ≤ p} (p over q) D^q u · D^{p−q} v — точно на многочленах."""
    rng = np.random.default_rng(seed)
    u = rng.integers(-3, 4, size=(4, 3)).astype(float)
    v = rng.integers(-3, 4, size=(3, 4)).astype(float)
    lhs = M.poly_deriv(M.poly_mul(u, v), (p1, p2))
    rhs = M.leibniz(u, v, (p1, p2))
    x = rng.normal(size=2)
    assert M.poly_eval(lhs, x) == pytest.approx(M.poly_eval(rhs, x), rel=1e-9, abs=1e-9)


def test_leibniz_one_variable_pascal():
    """(III, 6; 36₃) і крок індукції: C(m−1, k−1) + C(m−1, k) = C(m, k)."""
    for m in range(1, 12):
        for k in range(m + 1):
            assert (comb(m - 1, k - 1) if k > 0 else 0) + comb(m - 1, k) == comb(m, k)
    # (x² · eˣ)^{(5)} у 0: Σ C(5,k)(x²)^{(k)} = C(5,2)·2 = 20
    assert sum(comb(5, k) * (2 if k == 2 else 0) for k in range(6)) == 20


# ── Композиція й норма Cᵐ ─────────────────────────────────────────────────────────


def test_composition_second_derivative():
    """(III, 6; 39): h = g∘f, h'' = g''(f) f'² + g'(f) f'' — для h = sin(eˣ)."""
    x = np.linspace(-1, 1, 11)
    exact = -np.sin(np.exp(x)) * np.exp(2 * x) + np.cos(np.exp(x)) * np.exp(x)
    h = 1e-4
    num = (np.sin(np.exp(x + h)) - 2 * np.sin(np.exp(x)) + np.sin(np.exp(x - h))) / h**2
    assert np.allclose(num, exact, atol=1e-5)


def test_composition_second_derivative_vector():
    """(III, 6; 38) у векторному випадку: f(x, y) = (xy, x + y²), g(u, v) = u²v."""
    a = np.array([0.7, -0.3])
    u, v = a[0] * a[1], a[0] + a[1] ** 2
    df = np.array([[a[1], a[0]], [1.0, 2 * a[1]]])
    d2f = np.zeros((2, 2, 2))
    d2f[0, 0, 1] = d2f[0, 1, 0] = 1.0
    d2f[1, 1, 1] = 2.0
    dg = np.array([[2 * u * v, u**2]])
    d2g = np.array([[[2 * v, 2 * u], [2 * u, 0.0]]])

    def h(p):
        return (p[0] * p[1]) ** 2 * (p[0] + p[1] ** 2)

    xv, yv = np.array([1.0, 0.4]), np.array([-0.3, 1.1])
    exact = D.comp_second(dg, d2g, df, d2f, xv, yv)[0]
    assert exact == pytest.approx(xv @ D.hessian(h, a, h=1e-4) @ yv, abs=1e-5)


def test_cm_norm_separates_spaces():
    """(III, 6; 27₂): fₙ = sin(nx)/n → 0 у C⁰ (|||·|||₀ = 1/n), але |||fₙ|||₁ ≥ 1 — не в C¹."""
    x = np.linspace(0, 2 * np.pi, 4001)
    for n in [1, 10, 100]:
        f, df = np.sin(n * x) / n, np.cos(n * x)
        assert D.cm_norm([f]) == pytest.approx(1 / n, rel=1e-3)
        assert D.cm_norm([f, df]) == pytest.approx(1.0, rel=1e-6)
