"""al.05.03: спряжений простір — спряжений базис, V ≅ V**, анулятори, Лагранж і Тейлор, задачі."""

import math
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import dual as D
from mathkit.core import gauss as G
from mathkit.core import polynomials as P

PRIMES = [None, 2, 3, 5, 7]


def _random_basis(rng, n, p):
    while True:
        m = [[int(v) for v in rng.integers(-3, 4, n)] for _ in range(n)]
        if p is not None:
            m = [[v % p for v in r] for r in m]
        if G.rank(m, p) == n:
            return m


# ── спряжений базис і формула (6) ─────────────────────────────────────────────


@pytest.mark.parametrize("p", PRIMES)
@pytest.mark.parametrize("n", [1, 2, 3, 4])
def test_dual_basis_kronecker(p, n):
    rng = np.random.default_rng(n * 10 + (p or 0))
    for _ in range(5):
        e = _random_basis(rng, n, p)
        eps = D.dual_basis(e, p)
        assert D.pairing_matrix(eps, e, p) == [[int(i == j) for j in range(n)] for i in range(n)]


@settings(max_examples=60, deadline=None)
@given(st.integers(1, 4), st.integers(0, 10**6), st.sampled_from(PRIMES))
def test_formula6_expansion(n, seed, p):
    rng = np.random.default_rng(seed)
    e = _random_basis(rng, n, p)
    x = [int(v) for v in rng.integers(-5, 6, n)]
    x = [G._norm(v, p) for v in x]
    assert D.expand(x, e, p) == x


@settings(max_examples=60, deadline=None)
@given(st.integers(1, 4), st.integers(0, 10**6))
def test_formula5_coefficients_determine_form(n, seed):
    """α(x) = Σ α(eᵢ) εᵢ(x): форма відновлюється з коефіцієнтів у будь-якому базисі."""
    rng = np.random.default_rng(seed)
    e = _random_basis(rng, n, None)
    alpha = [Fraction(int(v)) for v in rng.integers(-5, 6, n)]
    a = D.coefficients(alpha, e)
    eps = D.dual_basis(e)
    x = [Fraction(int(v)) for v in rng.integers(-5, 6, n)]
    assert D.evaluate(alpha, x) == sum(ai * D.evaluate(f, x) for ai, f in zip(a, eps, strict=True))


def test_examples_are_linear():
    """Приклади 4–5: інтеграл і слід лінійні."""
    f, g = [1, 2, 3], [0, -1, 5]
    lam = Fraction(3, 7)
    lhs = D.poly_integral(P.add(f, P.scale(lam, g)), 0, 2)
    assert lhs == D.poly_integral(f, 0, 2) + lam * D.poly_integral(g, 0, 2)
    rng = np.random.default_rng(0)
    x, y = rng.standard_normal((3, 3)), rng.standard_normal((3, 3))
    assert np.trace(x + 2.5 * y) == pytest.approx(np.trace(x) + 2.5 * np.trace(y))


# ── теорема 1: V ≅ V** ────────────────────────────────────────────────────────


@pytest.mark.parametrize("p", PRIMES)
def test_thm1_double_dual_same_coordinates(p):
    rng = np.random.default_rng(1)
    for n in (2, 3, 4):
        e = _random_basis(rng, n, p)
        coords = [G._norm(int(v), p) for v in rng.integers(-4, 5, n)]
        x = [G._norm(sum(c * ei[k] for c, ei in zip(coords, e, strict=True)), p) for k in range(n)]
        assert D.double_dual_coords(x, e, p) == coords


def test_thm1_dual_isomorphism_not_natural():
    """V ≅ V*, але ізоморфізм eᵢ ↦ εᵢ залежить від базису: для e і 2e образи вектора e₁ різні."""
    e = [[1, 0], [0, 1]]
    e2 = [[2, 0], [0, 2]]
    x = [1, 0]

    def to_dual(x, basis):
        c = D.double_dual_coords(x, basis)
        eps = D.dual_basis(basis)
        return [sum(ci * f[k] for ci, f in zip(c, eps, strict=True)) for k in range(2)]

    assert to_dual(x, e) != to_dual(x, e2)


def test_corollary_every_dual_basis_is_dual_to_some_basis():
    rng = np.random.default_rng(5)
    for _ in range(10):
        forms = _random_basis(rng, 3, None)
        e = D.dual_basis(forms)  # базис V, спряжений до форм (V** = V)
        assert D.pairing_matrix(forms, e) == [[int(i == j) for j in range(3)] for i in range(3)]


@pytest.mark.parametrize("p", [None, 3])
def test_task1_basis_iff_no_common_zero(p):
    assert D.is_basis_of_dual([[1, 1, 0], [0, 1, 1], [1, 0, 1]], p) == (p != 2)
    assert not D.is_basis_of_dual([[1, 1, 0], [0, 1, 1], [1, 2, 1]], p)


def test_task1_char2_degenerate():
    assert not D.is_basis_of_dual([[1, 1, 0], [0, 1, 1], [1, 0, 1]], 2)


# ── заміна базису ─────────────────────────────────────────────────────────────


@settings(max_examples=60, deadline=None)
@given(st.integers(0, 10**6))
def test_covariance_pairing_invariant(seed):
    rng = np.random.default_rng(seed)
    c = _random_basis(rng, 3, None)
    c = G.transpose(c)
    x = [Fraction(int(v)) for v in rng.integers(-5, 6, 3)]
    alpha = [Fraction(int(v)) for v in rng.integers(-5, 6, 3)]
    x2 = D.change_vector_coords(x, c)
    a2 = D.change_form_coeffs(alpha, c)
    assert D.evaluate(a2, x2) == D.evaluate(alpha, x)


def test_covariance_scaling():
    """e₁ ↦ t e₁: координата x₁ ділиться на t, коефіцієнт a₁ множиться на t."""
    t = Fraction(3)
    c = [[t, 0], [0, 1]]
    assert D.change_vector_coords([6, 1], c) == [2, 1]
    assert D.change_form_coeffs([5, 1], c) == [15, 1]


# ── анулятори: теореми 2–4 ────────────────────────────────────────────────────


@pytest.mark.parametrize("p", PRIMES)
@pytest.mark.parametrize("n", [2, 3, 4, 5])
def test_thm2_thm3_annihilator(p, n):
    rng = np.random.default_rng(n + 100 * (p or 0))
    for k in range(n + 1):
        u = _random_basis(rng, n, p)[:k]
        u0 = D.annihilator(u, n, p)
        assert len(u0) == n - k
        assert all(D.evaluate(a, x, p) == 0 for a in u0 for x in u)
        u00 = D.coannihilator(u0, n, p)
        assert len(u00) == k and (k == 0 or D.same_span(u00, u, p))


def test_thm4_system_from_subspace():
    """Площина x + y + z = 0 ⊂ ℚ³: U⁰ = ⟨(1,1,1)⟩ — одне рівняння; пряма — два рівняння."""
    plane = [[1, -1, 0], [0, 1, -1]]
    eqs = D.annihilator(plane, 3)
    assert len(eqs) == 1 and D.same_span(eqs, [[1, 1, 1]])
    line = [[1, 2, 3]]
    eqs = D.annihilator(line, 3)
    assert len(eqs) == 2 and D.same_span(D.coannihilator(eqs, 3), line)


# ── задачі 2–3 Вінберга: Лагранж і Тейлор ────────────────────────────────────


@settings(max_examples=40, deadline=None)
@given(st.lists(st.integers(-6, 6), min_size=1, max_size=5, unique=True))
def test_task2_lagrange_dual_basis(xs):
    ls = D.lagrange_dual_basis(xs)
    for j, L in enumerate(ls):
        assert [D.poly_eval(L, Fraction(x)) for x in xs] == [int(i == j) for i in range(len(xs))]
    f = [Fraction(v) for v in [2, -1, 0, 3, 1][: len(xs)]]
    recon = []
    for x, L in zip(xs, ls, strict=True):
        recon = P.add(recon, P.scale(D.poly_eval(f, Fraction(x)), L))
    assert P.norm(recon) == P.norm(f)


@settings(max_examples=40, deadline=None)
@given(st.integers(-3, 3), st.integers(0, 5), st.lists(st.integers(-5, 5), min_size=1, max_size=6))
def test_task3_taylor_dual_basis(x0, n, coeffs):
    basis = D.taylor_dual_basis(x0, n)
    for j, b in enumerate(basis):
        assert D.taylor_functionals(b, x0, n) == [int(i == j) for i in range(n + 1)]
    f = [Fraction(c) for c in coeffs[: n + 1]]
    vals = D.taylor_functionals(f, x0, n)
    recon = []
    for v, b in zip(vals, basis, strict=True):
        recon = P.add(recon, P.scale(v, b))
    assert P.norm(recon) == P.norm(f)


def test_remark1_finitary_dual_huge():
    assert D.finitary_dual_independent([Fraction(k, 3) for k in range(8)], 8) == 8
    assert D.finitary_dual_independent(list(range(12)), 12) == 12


# ── задачі нотатки: квадратури і шаблони різниць ─────────────────────────────


def test_task_simpson_weights():
    assert D.quadrature_weights([0, 1, 2], 0, 2) == [Fraction(1, 3), Fraction(4, 3), Fraction(1, 3)]
    w = D.quadrature_weights([0, 1, 2], 0, 2)
    cubic = [1, -2, 0, 5]  # Сімпсон точний і для кубів (симетрія)
    approx = sum(wi * D.poly_eval(cubic, Fraction(x)) for wi, x in zip(w, [0, 1, 2], strict=True))
    assert approx == D.poly_integral(cubic, 0, 2)


@pytest.mark.parametrize("n", [1, 2, 3, 4, 6])
def test_task_newton_cotes_exact_on_degree_n(n):
    xs = list(range(n + 1))
    w = D.quadrature_weights(xs, 0, n)
    assert sum(w) == n
    for k in range(n + 1):
        mono = P.monomial(k)
        assert sum(wi * Fraction(x) ** k for wi, x in zip(w, xs, strict=True)) == D.poly_integral(
            mono, 0, n
        )


def test_task_stencils():
    assert D.derivative_weights([-1, 0, 1], 0) == [Fraction(-1, 2), 0, Fraction(1, 2)]
    assert D.derivative_weights([-2, -1, 0, 1, 2], 0) == [
        Fraction(1, 12),
        Fraction(-2, 3),
        0,
        Fraction(2, 3),
        Fraction(-1, 12),
    ]
    assert D.derivative_weights([-1, 0, 1], 0, k=2) == [1, -2, 1]


def test_task_stencil_orders():
    """Похибка шаблону на n+1 вузлах — O(hⁿ): 3 вузли — h², 5 вузлів — h⁴."""
    f, df = math.sin, math.cos
    for offsets, order in (([-1, 0, 1], 2), ([-2, -1, 0, 1, 2], 4)):
        w = D.derivative_weights(offsets, 0)
        e1 = D.stencil_error(w, offsets, 1e-1, f, df, 0.7)
        e2 = D.stencil_error(w, offsets, 5e-2, f, df, 0.7)
        assert math.log2(e1 / e2) == pytest.approx(order, abs=0.15)


def test_task3_change_basis_example():
    c = [[1, 1], [1, -1]]  # стовпці — e₁' = (1, 1), e₂' = (1, −1)
    x2 = D.change_vector_coords([3, 1], c)
    a2 = D.change_form_coeffs([2, 5], c)
    assert x2 == [2, 1] and a2 == [7, -3]
    assert D.evaluate(a2, x2) == D.evaluate([2, 5], [3, 1]) == 11


def test_exercise4_transpose_annihilator():
    """Ker φ* = (Im φ)⁰: форми, що зануляються на образі, — розв'язки Aᵀβ = 0; звідси rk A = rk Aᵀ."""
    rng = np.random.default_rng(7)
    for _ in range(20):
        m, n, r = 4, 5, int(rng.integers(0, 4))
        a = (rng.integers(-2, 3, (m, r)) @ rng.integers(-2, 3, (r, n))).tolist()
        ker_t = G.null_space(G.transpose(a))
        cols = G.transpose(a)
        assert all(D.evaluate(b, col) == 0 for b in ker_t for col in cols)
        assert len(ker_t) == m - G.rank(a)
        assert G.rank(a) == G.rank(G.transpose(a))
