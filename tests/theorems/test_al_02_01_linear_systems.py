"""Вінберг, гл. 2 §1: системи лінійних рівнянь — теореми 1–3, приклади 1–3, елементарні матриці,
контрприклади на умови (кільце замість поля, m ≥ n), чисельна стійкість, задачі 1–3."""

from __future__ import annotations

from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import gauss as G

small = st.integers(-5, 5)
PRIMES = st.sampled_from([2, 3, 5, 7])


def mat(m, n, elems=small):
    return st.lists(st.lists(elems, min_size=n, max_size=n), min_size=m, max_size=m)


dims = st.tuples(st.integers(1, 5), st.integers(1, 5))


# ── Теорема 1: будь-яку матрицю можна привести до ступінчастого вигляду ────────


@settings(max_examples=150, deadline=None)
@given(dims.flatmap(lambda d: mat(*d)), st.one_of(st.none(), PRIMES))
def test_theorem1_echelon(a, p):
    e = G.row_echelon(a, p)
    assert G.is_echelon(e.matrix)
    # U A = R, де U — добуток елементарних матриць: перетворення справді лише рядкові
    u = G.ops_matrix(e.ops, len(a), p)
    assert G.matmul(u, G.as_field(a, p), p) == e.matrix
    # зауваження 1: обійшлися без перетворень типу 3
    assert all(op[0] != "scale" for op in e.ops)


@settings(max_examples=100, deadline=None)
@given(dims.flatmap(lambda d: mat(*d)), st.one_of(st.none(), PRIMES))
def test_back_substitution_gives_reduced(a, p):
    e = G.rref(a, p)
    assert G.is_reduced(e.matrix)
    assert G.matmul(G.ops_matrix(e.ops, len(a), p), G.as_field(a, p), p) == e.matrix


def test_example1_steps_as_in_book():
    a = [[1, 2, 1, 0, 2], [1, 3, 2, -1, 4], [2, 1, -1, 3, -2], [2, 0, -2, 3, 1]]
    e = G.row_echelon(a)
    assert e.matrix == [[1, 2, 1, 0, 2], [0, 1, 1, -1, 2], [0, 0, 0, -1, 5], [0, 0, 0, 0, 0]]
    assert e.pivots == [0, 1, 3]  # j₁, j₂, j₃ — не 1, 2, 3 (зауваження 2)
    assert e.ops[-1] == ("swap", 2, 3)


def test_examples2_3_general_solution():
    a = [[1, 2, 1, 0], [1, 3, 2, -1], [2, 1, -1, 3], [2, 0, -2, 3]]
    b = [2, 4, -2, 1]
    s = G.solve(a, b)
    assert s.case == "general" and s.principal == [0, 1, 3] and s.free == [2]
    # x₁ = x₃ + 8, x₂ = −x₃ − 3, x₄ = −5
    for t in (Fraction(0), Fraction(7, 3), Fraction(-2)):
        x = s.general([t])
        assert x == [t + 8, -t - 3, t, -5]
        assert not any(G.residual(a, x, b))
    reduced = G.rref([[*row, bi] for row, bi in zip(a, b, strict=True)]).matrix
    assert reduced[:3] == [[1, 0, -1, 0, 8], [0, 1, 1, 0, -3], [0, 0, 0, 1, -5]]


def test_is_echelon_counterexamples():
    assert not G.is_echelon([[0, 1], [1, 0]])  # ведучі номери спадають
    assert not G.is_echelon([[0, 0], [1, 0]])  # нульовий рядок не в кінці
    assert not G.is_echelon([[1, 2], [3, 4]])  # однакові ведучі номери
    assert G.is_echelon([[0, 1, 5], [0, 0, 0]])


# ── Три випадки: незалежна перевірка перебором над 𝔽ₚ ───────────────────────────


@settings(max_examples=120, deadline=None)
@given(
    st.tuples(st.integers(1, 3), st.integers(1, 3)).flatmap(
        lambda d: st.tuples(mat(*d), st.lists(small, min_size=d[0], max_size=d[0]))
    ),
    st.sampled_from([2, 3, 5]),
)
def test_three_cases_count_solutions(ab, p):
    a, b = ab
    s = G.solve(a, b, p)
    sols = G.brute_force_solutions(a, b, p)
    n = len(a[0])
    if s.case == "inconsistent":
        assert s.r_ext == s.r + 1 and sols == []
    elif s.case == "unique":
        assert s.r == n and sols == [tuple(s.particular)]
    else:
        # над скінченним полем «нескінченно багато» стає p^(n−r): вільні невідомі довільні
        assert len(sols) == p ** (n - s.r)
        assert tuple(s.particular) in sols


# ── Теорема 2: однорідна система з m < n має ненульовий розв'язок ─────────────


@settings(max_examples=150, deadline=None)
@given(
    st.integers(1, 4).flatmap(lambda m: st.integers(m + 1, 6).flatmap(lambda n: mat(m, n))),
    st.one_of(st.none(), PRIMES),
)
def test_theorem2_underdetermined_homogeneous(a, p):
    ker = G.null_space(a, p)
    assert ker, "має бути вільна невідома"
    v = ker[0]
    assert any(x != 0 for x in v)
    assert not any(G.residual(a, v, [0] * len(a), p))


def test_theorem2_needs_m_less_than_n():
    # m = n: одинична матриця — лише нульовий розв'язок
    assert G.null_space([[1, 0], [0, 1]]) == []
    # m > n теж не допомагає
    assert G.null_space([[1, 0], [0, 1], [1, 1]]) == []


# ── Теорема 3: структура множини розв'язків ────────────────────────────────────


@settings(max_examples=100, deadline=None)
@given(
    st.tuples(st.integers(1, 4), st.integers(1, 4)).flatmap(lambda d: mat(*d)),
    st.data(),
)
def test_theorem3_affine_structure(a, data):
    n = len(a[0])
    x0 = data.draw(st.lists(small, min_size=n, max_size=n))
    b = [sum(ai * xi for ai, xi in zip(row, x0, strict=True)) for row in a]  # сумісна за побудовою
    s = G.solve(a, b)
    assert s.case != "inconsistent"
    ts = data.draw(st.lists(small, min_size=len(s.free), max_size=len(s.free)))
    x = s.general(ts)
    assert not any(G.residual(a, x, b))
    # будь-який розв'язок мінус частинний — розв'язок однорідної
    diff = [xi - pi for xi, pi in zip(x0, s.particular, strict=True)]
    assert not any(G.residual(a, diff, [0] * len(a)))
    # 1): сума і кратне розв'язків однорідної — розв'язки
    if s.kernel:
        u, v = s.kernel[0], s.kernel[-1]
        w = [ui * 3 + vi for ui, vi in zip(u, v, strict=True)]
        assert not any(G.residual(a, w, [0] * len(a)))


def test_inhomogeneous_solutions_not_a_subspace():
    s = G.solve([[1, 1]], [1])
    x = s.general([Fraction(0)])
    double = [2 * t for t in x]
    assert any(G.residual([[1, 1]], double, [1]))  # 2x — не розв'язок, якщо b ≠ 0


# ── Елементарні матриці ────────────────────────────────────────────────────────


@settings(max_examples=100, deadline=None)
@given(
    st.integers(2, 5).flatmap(
        lambda n: st.tuples(st.just(n), st.integers(0, n - 1), st.integers(0, n - 1))
    ),
    small,
    st.one_of(st.none(), PRIMES),
)
def test_elementary_matrices_invertible(nij, c, p):
    n, i, j = nij
    eye = G.elementary_matrix(n, ("swap", 0, 0), p)
    ops = [("swap", i, j)]
    if i != j:
        ops.append(("add", i, j, c))
    if G._norm(c, p) != 0:
        ops.append(("scale", i, c))
    for op in ops:
        e = G.elementary_matrix(n, op, p)
        e_inv = G.elementary_matrix(n, G.inverse_op(op, p), p)
        assert G.matmul(e, e_inv, p) == eye == G.matmul(e_inv, e, p)


def test_elementary_matrix_acts_on_rows():
    a = G.as_field([[1, 2], [3, 4], [5, 6]])
    e = G.elementary_matrix(3, ("add", 0, 2, 10))  # E + 10E₁₃
    assert G.matmul(e, a) == [[51, 62], [3, 4], [5, 6]]


def test_type3_needs_nonzero():
    with pytest.raises(ValueError):
        G.apply_op([[1, 2]], ("scale", 0, 0))
    with pytest.raises(ValueError):
        G.apply_op([[1, 2], [3, 4]], ("add", 0, 0, 5))  # i = j: це множення рядка на 1 + c


# ── Контрприклад: над кільцем ℤ/6 метод Гаусса ламається ───────────────────────


def test_ring_instead_of_field():
    # 2x = 1 у ℤ/6: «ведучий» 2 ≠ 0, але розв'язку немає (2 необоротний)
    assert G.brute_force_mod([[2]], [1], 6) == []
    # 2x = 0: два розв'язки — 2 не є степенем 6, на відміну від pⁿ⁻ʳ над полем
    assert len(G.brute_force_mod([[2]], [0], 6)) == 2
    with pytest.raises(ValueError):
        G._inv(2, 6)


# ── Плаваюча кома: вибір ведучого і метод обертань ─────────────────────────────


def test_pivoting_matters_in_floats():
    eps = 1e-20
    a = np.array([[eps, 1.0], [1.0, 1.0]])
    b = np.array([1.0, 2.0])
    exact = np.linalg.solve(a, b)
    assert np.allclose(G.gauss_float(a, b, pivoting=True), exact)
    assert np.allclose(G.givens_solve(a, b), exact)
    bad = G.gauss_float(a, b, pivoting=False)
    assert abs(bad[0] - exact[0]) > 0.5  # x₁ втрачено повністю


def test_growth_factor_wilkinson():
    n = 20
    w = np.eye(n) - np.tril(np.ones((n, n)), -1)
    w[:, -1] = 1
    assert G.growth_factor(w, pivoting=True) == pytest.approx(2 ** (n - 1))


@settings(max_examples=30, deadline=None)
@given(st.integers(2, 8), st.integers(0, 10**6))
def test_float_methods_agree(n, seed):
    rng = np.random.default_rng(seed)
    a = rng.normal(size=(n, n)) + n * np.eye(n)
    b = rng.normal(size=n)
    x = np.linalg.solve(a, b)
    assert np.allclose(G.gauss_float(a, b), x)
    assert np.allclose(G.givens_solve(a, b), x)


def test_flops_cubic():
    assert G.gauss_flops(300) / 300**3 == pytest.approx(1 / 3, rel=0.02)


# ── Задачі ──────────────────────────────────────────────────────────────────────


def test_problem1_balance_reactions():
    # CH₄ + O₂ → CO₂ + H₂O; рядки — C, H, O
    assert G.balance_reaction([[1, 0, 1, 0], [4, 0, 0, 2], [0, 2, 2, 1]], 2) == [1, 2, 1, 2]
    # C₃H₈ + O₂ → CO₂ + H₂O
    assert G.balance_reaction([[3, 0, 1, 0], [8, 0, 0, 2], [0, 2, 2, 1]], 2) == [1, 5, 3, 4]
    # Fe + O₂ → Fe₂O₃
    assert G.balance_reaction([[1, 0, 2], [0, 2, 3]], 2) == [4, 3, 2]


def test_problem2_lights_out():
    a = G.lights_out_matrix(3, 3)
    all_on = [1] * 9
    s = G.solve(a, all_on, 2)
    assert s.case == "unique"  # 3×3: матриця оборотна над 𝔽₂
    assert s.particular == [1, 0, 1, 0, 1, 0, 1, 0, 1]
    a5 = G.lights_out_matrix(5, 5)
    s5 = G.solve(a5, [1] * 25, 2)
    assert s5.r == 23 and len(s5.kernel) == 2  # 5×5: ядро розмірності 2, лише 1/4 станів розв'язні
    assert not any(G.residual(a5, s5.particular, [1] * 25, 2))
    one_corner = [1] + [0] * 24
    assert G.solve(a5, one_corner, 2).case == "inconsistent"


def test_problem3_interpolation_through_points():
    # многочлен степеня ≤ 3 через 4 точки — єдиний; через 3 точки — однопараметрична сім'я
    xs = [0, 1, 2, 3]
    ys = [1, 3, 11, 31]
    a = [[x**k for k in range(4)] for x in xs]
    s = G.solve(a, ys)
    assert s.case == "unique" and s.particular == [1, 1, 0, 1]  # 1 + x + x³
    s3 = G.solve(a[:3], ys[:3])
    assert s3.case == "general" and len(s3.kernel) == 1
    # ядро — x(x−1)(x−2) = 2x − 3x² + x³ з точністю до множника
    v = s3.kernel[0]
    assert [t / v[3] for t in v] == [0, 2, -3, 1]
