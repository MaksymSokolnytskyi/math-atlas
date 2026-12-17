"""Вінберг, гл. 6 §5 (с. 265–276) — функції від лінійного оператора: многочлени від матриці (24),
мінімальний многочлен (лема 1, теорема 1, наслідки 1–3, Гамільтон — Келі), приклади 1–2,
інтерполяція з кратними вузлами (пропозиція 1, приклад 3, теорема 3), норми (пропозиція 2,
зауваження 2), норма оператора (пропозиція 5, задача 2), степеневі ряди (теорема 2), експонента
(теореми 4–5, приклади 7–9); контрприклади на умови і задачі."""

from __future__ import annotations

import math
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st
from scipy.linalg import expm, sqrtm

from mathkit.core import linear_operators as L
from mathkit.core import matrix_functions as M
from mathkit.core.operators import matrix_norm

small = st.integers(-3, 3)
mat3 = st.lists(st.lists(small, min_size=3, max_size=3), min_size=3, max_size=3)
eigs = st.integers(-2, 2)
blocks = st.lists(st.tuples(eigs, st.integers(1, 3)), min_size=1, max_size=3)


def _conj(j, seed):
    """A = CJC⁻¹ з цілою невиродженою C."""
    import random

    r = random.Random(seed)
    n = len(j)
    while True:
        c = [[r.randint(-2, 2) for _ in range(n)] for _ in range(n)]
        if L.det_frac(c) != 0:
            return L.mul(L.mul(c, j), L.inverse(c))


# ── (24): гомоморфізм f ↦ f(A) ───────────────────────────────────────────────────────────────


@settings(max_examples=40, deadline=None)
@given(mat3, st.lists(small, min_size=1, max_size=4), st.lists(small, min_size=1, max_size=4))
def test_24_homomorphism(a, f, g):
    fa, ga = M.poly_of_matrix(f, a), M.poly_of_matrix(g, a)
    s = [Fraction(0)] * (max(len(f), len(g)) - len(f)) + [Fraction(x) for x in f]
    t = [Fraction(0)] * (max(len(f), len(g)) - len(g)) + [Fraction(x) for x in g]
    fg_sum = [x + y for x, y in zip(s, t, strict=True)]
    assert M.poly_of_matrix(fg_sum, a) == [
        [x + y for x, y in zip(r1, r2, strict=True)] for r1, r2 in zip(fa, ga, strict=True)
    ]
    assert M.poly_of_matrix(L.poly_mul(f, g), a) == L.mul(fa, ga)


@settings(max_examples=30, deadline=None)
@given(mat3, st.lists(small, min_size=1, max_size=4), st.integers(0, 10**6))
def test_24_basis_independent(a, f, seed):
    # f(C⁻¹AC) = C⁻¹ f(A) C — f(𝒜) має в базисі матрицю f(A).
    import random

    r = random.Random(seed)
    while True:
        c = [[r.randint(-2, 2) for _ in range(3)] for _ in range(3)]
        if L.det_frac(c) != 0:
            break
    ci = L.inverse(c)
    assert M.poly_of_matrix(f, L.mul(L.mul(ci, a), c)) == L.mul(
        L.mul(ci, M.poly_of_matrix(f, a)), c
    )


# ── Мінімальний многочлен: лема 1, теорема 1, наслідки (с. 266–268) ──────────────────────────


@settings(max_examples=40, deadline=None)
@given(mat3)
def test_annihilating_divisible_by_minimal(a):
    m = M.minimal_polynomial(a)
    assert M.is_zero(M.poly_of_matrix(m, a))
    f = L.char_poly(a)
    assert M.poly_divmod(f, m)[1] == [0]  # Гамільтон — Келі + подільність
    # мінімальність: E, A, …, A^{k−1} лінійно незалежні (k = deg m)
    k = len(m) - 1
    pw = [M.identity(3)] + [L.mat_pow(a, j) for j in range(1, k)]
    assert L.rank_frac([[x for row in q for x in row] for q in pw]) == k


def test_problem1_zero_identity():
    assert M.minimal_polynomial([[0, 0], [0, 0]]) == [1, 0]
    assert M.minimal_polynomial([[1, 0], [0, 1]]) == [1, -1]


@pytest.mark.parametrize("lam", [-2, 0, 3])
@pytest.mark.parametrize("m", [1, 2, 4])
def test_lemma1_jordan_block(lam, m):
    expected = [Fraction(1)]
    for _ in range(m):
        expected = L.poly_mul(expected, [1, -lam])
    assert M.minimal_polynomial(L.jordan_block(lam, m)) == expected


@settings(max_examples=40, deadline=None)
@given(blocks, st.integers(0, 10**6))
def test_thm1_minimal_from_jordan(bl, seed):
    a = _conj(L.jordan_matrix(bl), seed)
    assert M.minimal_polynomial(a) == M.min_poly_jordan(bl)


@settings(max_examples=40, deadline=None)
@given(blocks, st.integers(0, 10**6))
def test_cor1_diagonalizable_iff_simple_roots(bl, seed):
    a = _conj(L.jordan_matrix(bl), seed)
    diag = all(m == 1 for _, m in bl)
    assert (not M.has_multiple_roots(M.minimal_polynomial(a))) == diag


def test_cor1_char_poly_not_enough():
    # E має f = (t − 1)² з кратним коренем, але діагональна: дивитися треба на m_𝒜.
    assert M.has_multiple_roots(L.char_poly([[1, 0], [0, 1]]))
    assert not M.has_multiple_roots(M.minimal_polynomial([[1, 0], [0, 1]]))


def test_example1_finite_order_diagonalizable():
    # Aᵐ = E: поворот на 120° (m = 3) діагоналізовний над ℂ з власними значеннями ∛1.
    a = np.array([[0.0, -1.0], [1.0, -1.0]])
    assert np.allclose(np.linalg.matrix_power(a, 3), np.eye(2))
    ev = np.linalg.eigvals(a)
    assert np.allclose(ev**3, 1) and abs(ev[0] - ev[1]) > 1
    # над ℝ — ні: власних значень немає; умова «комплексний простір» суттєва
    assert np.all(np.abs(ev.imag) > 0.5)


@pytest.mark.parametrize("bl", [[(0, 2)], [(0, 1), (1, 1)], [(0, 2), (1, 1), (1, 1)], [(1, 1)] * 3])
def test_example2_a3_eq_a2(bl):
    a = L.jordan_matrix(bl)
    assert L.mat_pow(a, 3) == L.mat_pow(a, 2)


def test_example2_fails_with_bigger_blocks():
    for bl in ([(0, 3)], [(1, 2)]):
        a = L.jordan_matrix(bl)
        assert L.mat_pow(a, 3) != L.mat_pow(a, 2)
    assert M.count_jordan_types_a3_eq_a2(3) == 6  # (x, y, z): 2x + y + z = 3


@settings(max_examples=30, deadline=None)
@given(blocks, st.integers(0, 10**6), st.integers(0, 2))
def test_cor2_restriction_diagonalizable(bl, seed, k):
    # Діагональний 𝒜 ⇒ звуження на інваріантний підпростір діагональне: m_{𝒜|U} ділить m_𝒜.
    diag = [(lam, 1) for lam, _ in bl] + [(k, 1)]
    a = L.jordan_matrix(diag)
    n = len(a)
    # інваріантний підпростір — сума кількох власних прямих
    idx = list(range(0, n, 2))
    sub = [[a[i][j] for j in idx] for i in idx]
    assert not M.has_multiple_roots(M.minimal_polynomial(sub))


@settings(max_examples=60, deadline=None)
@given(mat3)
def test_cor3_cayley_hamilton(a):
    assert M.is_zero(M.cayley_hamilton_residual(a))


@settings(max_examples=40, deadline=None)
@given(st.lists(small, min_size=2, max_size=2), st.lists(small, min_size=2, max_size=2))
def test_cayley_hamilton_2x2(r1, r2):
    a = [r1, r2]
    tr = r1[0] + r2[1]
    det = r1[0] * r2[1] - r1[1] * r2[0]
    assert M.is_zero(M.poly_of_matrix([1, -tr, det], a))


# ── Інтерполяція: (25)–(27), пропозиція 1, приклад 3, теорема 3 (с. 268–273) ──────────────────


@settings(max_examples=40, deadline=None)
@given(st.lists(small, min_size=1, max_size=7), mat3)
def test_25_reduce_mod_char_poly(f, a):
    _, p = M.poly_divmod(f, L.char_poly(a))
    assert len(p) <= 3
    assert M.poly_of_matrix(f, a) == M.poly_of_matrix(p, a)


@settings(max_examples=40, deadline=None)
@given(
    st.lists(
        st.tuples(st.integers(-3, 3), st.integers(1, 3)),
        min_size=1,
        max_size=3,
        unique_by=lambda x: x[0],
    )
)
def test_prop1_interpolation_isomorphism(nodes):
    v = M.confluent_vandermonde(nodes)
    assert L.det_frac(v) != 0


def test_prop1_needs_distinct_nodes():
    v = M.confluent_vandermonde([(1, 1), (1, 1)])
    assert L.det_frac(v) == 0


@pytest.mark.parametrize("m", [1, 2, 3, 5, 10])
def test_example3_power(m):
    assert M.example3_power(m) == L.mat_pow(M.EXAMPLE3, m)
    p = M.hermite_interpolation([(1, 1), (2, 2)], [1, 2**m, m * 2 ** (m - 1)])
    assert p == [
        (m - 2) * 2 ** (m - 1) + 1,
        -(3 * m - 8) * 2 ** (m - 1) - 4,
        (2 * m - 6) * 2 ** (m - 1) + 4,
    ]


@settings(max_examples=30, deadline=None)
@given(blocks, st.integers(0, 10**6), st.floats(-1.0, 1.0))
def test_thm3_exp_via_interpolation(bl, seed, t):
    a = np.array(_conj(L.jordan_matrix(bl), seed), dtype=float)
    mult: dict = {}
    for lam, m in bl:
        mult[lam] = mult.get(lam, 0) + m
    nodes = list(mult.items())
    e = M.matrix_function(a, nodes, lambda lam, j: t**j * np.exp(t * lam))
    ref = expm(t * a)
    assert np.allclose(e, ref, atol=1e-6 * max(1.0, np.abs(ref).max()))


# ── Норми (с. 270–272) ───────────────────────────────────────────────────────────────────────


@settings(max_examples=60, deadline=None)
@given(st.lists(st.floats(-10, 10), min_size=4, max_size=4))
def test_prop2_equivalence_constants(x):
    x = np.array(x)
    if np.linalg.norm(x) < 1e-6:
        return
    for p, q in ((1, 2), (2, 1), (1, np.inf), (np.inf, 1), (2, np.inf), (np.inf, 2)):
        a, b = M.norm_ratio_bounds(p, q, 4)
        r = np.linalg.norm(x, q) / np.linalg.norm(x, p)
        assert a - 1e-12 <= r <= b + 1e-12


def test_prop2_constants_sharp():
    e1, ones = np.array([1.0, 0, 0, 0]), np.ones(4)
    assert (
        np.linalg.norm(ones, 1) / np.linalg.norm(ones, np.inf)
        == M.norm_ratio_bounds(np.inf, 1, 4)[1]
    )
    assert (
        np.linalg.norm(e1, 1) / np.linalg.norm(e1, np.inf) == M.norm_ratio_bounds(np.inf, 1, 4)[0]
    )


def test_remark2_infinite_dim():
    l1 = [M.tent_norms(k)[0] for k in (1, 10, 1000)]
    assert l1[0] > l1[1] > l1[2] and l1[2] < 1e-3
    assert all(M.tent_norms(k)[1] == 1.0 for k in (1, 10, 1000))  # sup/L¹ необмежене


@settings(max_examples=40, deadline=None)
@given(st.integers(0, 10**6))
def test_prop5_submultiplicative_and_problem2(seed):
    rng = np.random.default_rng(seed)
    a, b = rng.standard_normal((3, 3)), rng.standard_normal((3, 3))
    for p in (1, 2, np.inf):
        assert matrix_norm(a @ b, p) <= matrix_norm(a, p) * matrix_norm(b, p) + 1e-9
        assert matrix_norm(a + b, p) <= matrix_norm(a, p) + matrix_norm(b, p) + 1e-9
        assert M.operator_norm_sampled(a, p, rng, 4000) <= matrix_norm(a, p) + 1e-9
        assert M.spectral_radius(a) <= matrix_norm(a, p) + 1e-9  # норма ≥ |λ|


def test_problem2_explicit_maximizers():
    a = np.array([[1.0, -2.0], [3.0, 4.0]])
    # ∞: рядок 2, x = (sign 3, sign 4); 1: стовпець 2, x = e₂.
    assert np.linalg.norm(a @ np.array([1.0, 1.0]), np.inf) == matrix_norm(a, np.inf) == 7
    assert np.linalg.norm(a @ np.array([0.0, 1.0]), 1) == matrix_norm(a, 1) == 6


# ── Ряди й експонента (с. 271–276) ───────────────────────────────────────────────────────────


@settings(max_examples=30, deadline=None)
@given(st.integers(0, 10**6))
def test_thm2_series_converges_below_radius(seed):
    rng = np.random.default_rng(seed)
    a = rng.standard_normal((3, 3))
    a *= 0.9 / matrix_norm(a, 2)
    inv = np.linalg.inv(np.eye(3) - a)
    for k in (10, 40, 160):
        # хвіст ряду ‖Σ_{m≥k} Aᵐ‖ ≤ ‖A‖ᵏ/(1 − ‖A‖) — абсолютна збіжність (теорема 2)
        assert np.linalg.norm(M.neumann_partial(a, k) - inv, 2) <= 0.9**k / 0.1 + 1e-12


def test_thm2_norm_condition_sufficient_not_necessary():
    # ‖A‖ = 10 > 1 = R, але A нільпотентна: Σ Aᵐ = E + A збігається; критерій — спектральний радіус.
    a = np.array([[0.0, 10.0], [0.0, 0.0]])
    assert matrix_norm(a, 2) == 10.0 and M.spectral_radius(a) == 0.0
    assert np.allclose(M.neumann_partial(a, 50), np.linalg.inv(np.eye(2) - a))
    # а при ρ(A) > 1 ряд розбігається
    b = np.array([[1.1, 0.0], [0.0, 0.0]])
    assert np.linalg.norm(M.neumann_partial(b, 200)) > 1e7


@settings(max_examples=30, deadline=None)
@given(st.integers(0, 10**6))
def test_exp_series_29(seed):
    rng = np.random.default_rng(seed)
    a = rng.standard_normal((3, 3))
    s = M.exp_partial_sums(a, 40)
    nrm = matrix_norm(a, 2)
    for k in (5, 10, 20):
        tail = sum(nrm**j / math.factorial(j) for j in range(k + 1, 80))
        assert np.linalg.norm(s[k] - expm(a), 2) <= tail + 1e-9


@settings(max_examples=30, deadline=None)
@given(st.integers(0, 10**6), st.floats(-1, 1), st.floats(-1, 1))
def test_thm4_commuting(seed, s, t):
    rng = np.random.default_rng(seed)
    a = rng.standard_normal((3, 3))
    b = 0.5 * a @ a - 2 * a + np.eye(3)  # многочлен від A — комутує
    assert np.allclose(expm(a + b), expm(a) @ expm(b), rtol=1e-8, atol=1e-8)
    g = expm((s + t) * a)
    assert np.allclose(g, expm(s * a) @ expm(t * a), rtol=1e-8, atol=1e-8)  # група 𝒢(t)
    assert np.allclose(expm(-t * a), np.linalg.inv(expm(t * a)), rtol=1e-7, atol=1e-7)


def test_thm4_needs_commuting():
    a = np.array([[0.0, 1.0], [0.0, 0.0]])
    b = np.array([[0.0, 0.0], [1.0, 0.0]])
    assert not np.allclose(expm(a + b), expm(a) @ expm(b))
    defects = [M.exp_defect(a, b, t) for t in (0.1, 0.01)]
    c = np.linalg.norm(M.commutator(a, b), 2)
    assert defects[0] / 0.1**2 == pytest.approx(c / 2, rel=0.1)
    assert defects[1] / 0.01**2 == pytest.approx(c / 2, rel=0.01)


@pytest.mark.parametrize("n", [2, 4, 6])
@pytest.mark.parametrize("t", [Fraction(1), Fraction(-2, 3), Fraction(5, 2)])
def test_example7_exp_derivative_is_shift(n, t):
    # (e^{t𝒟}f)(x) = f(x + t): у базисі {xᵏ/k!} exp(tN) — зсув на −(−t).
    assert L.exp_nilpotent(L.derivative_factorial(n), t) == L.shift_poly_matrix(n, -t)
    # у мономіальному базисі: коефіцієнти f(x) = Σ cₖxᵏ → коефіцієнти f(x + t)
    c = [Fraction(k * k - 3) for k in range(n + 1)]
    e = L.exp_nilpotent(L.derivative_monomial(n), t)
    g = L.apply(e, c)
    for x in (Fraction(0), Fraction(1, 2), Fraction(-3)):
        assert sum(gk * x**k for k, gk in enumerate(g)) == sum(
            ck * (x + t) ** k for k, ck in enumerate(c)
        )


@settings(max_examples=40, deadline=None)
@given(st.floats(-10, 10))
def test_example8_rotation(t):
    assert np.allclose(expm(t * M.ROT_GEN), M.rotation(t), atol=1e-10)


@settings(max_examples=30, deadline=None)
@given(st.integers(0, 10**6), st.floats(-1, 1))
def test_thm5_derivative(seed, t):
    rng = np.random.default_rng(seed)
    a = rng.standard_normal((3, 3))
    h = 1e-6
    num = (expm((t + h) * a) - expm((t - h) * a)) / (2 * h)
    g = expm(t * a)
    assert np.allclose(num, g @ a, atol=1e-6) and np.allclose(g @ a, a @ g, atol=1e-10)


def test_31_remarkable_limit():
    a = np.array([[1.0, 2.0], [-3.0, 0.5]])
    errs = [np.linalg.norm((expm(t * a) - np.eye(2)) / t - a, 2) for t in (0.1, 0.01, 0.001)]
    assert errs[0] > errs[1] > errs[2] and errs[2] < 0.01


@pytest.mark.parametrize("t", [0.0, 0.3, 1.0, 2.0])
def test_example9_ode(t):
    a = np.array(M.EXAMPLE3, dtype=float)
    x = M.example9_solution(t)
    assert np.allclose(x, expm(t * a) @ np.array([1.0, 1.0, 0.0]), rtol=1e-9)
    h = 1e-6
    dx = (M.example9_solution(t + h) - M.example9_solution(t - h)) / (2 * h)
    assert np.allclose(dx, a @ x, rtol=1e-5, atol=1e-5)


# ── Задачі ───────────────────────────────────────────────────────────────────────────────────


def test_task_sqrt_jordan():
    j = np.array(L.jordan_matrix([(4, 3)]), dtype=float)
    s = M.sqrt_via_interpolation(j, [(4, 3)]).real
    assert np.allclose(s @ s, j, atol=1e-12)
    assert np.allclose(s, sqrtm(j), atol=1e-10)
    assert s[0, 1] == pytest.approx(0.25) and s[0, 2] == pytest.approx(-1 / 64)


def test_task_sqrt_needs_invertible():
    # J₂(0) не має квадратного кореня: X² = J₂(0) ⇒ X нільпотентна ⇒ X² = 0 (n = 2).
    for x in (np.array([[0.0, 1.0], [0.0, 0.0]]), np.array([[0.0, 0.0], [1.0, 0.0]])):
        assert np.allclose(x @ x, 0)


def test_task_leontief():
    a = np.array([[0.2, 0.3, 0.1], [0.1, 0.1, 0.3], [0.3, 0.2, 0.2]])
    d = np.array([10.0, 5.0, 8.0])
    assert matrix_norm(a, 1) < 1
    x = M.neumann_partial(a, 200) @ d
    assert np.allclose(x, np.linalg.solve(np.eye(3) - a, d))
    assert np.all(x >= d)  # повний випуск ≥ кінцевого попиту


def test_task_lie_trotter():
    a = np.array([[0.0, 1.0], [-1.0, 0.0]])
    b = np.array([[-0.5, 0.0], [0.0, 0.2]])
    ref = expm(a + b)
    errs = [np.linalg.norm(M.lie_trotter(a, b, 1.0, n) - ref, 2) for n in (10, 100, 1000)]
    assert errs[0] / errs[1] == pytest.approx(10, rel=0.1)
    assert errs[1] / errs[2] == pytest.approx(10, rel=0.02)


def test_task_strang_second_order():
    a = np.array([[0.0, 1.0], [-1.0, 0.0]])
    b = np.array([[-0.5, 0.0], [0.0, 0.2]])
    ref = expm(a + b)
    errs = [np.linalg.norm(M.strang(a, b, 1.0, n) - ref, 2) for n in (10, 100)]
    assert errs[0] / errs[1] == pytest.approx(100, rel=0.05)
