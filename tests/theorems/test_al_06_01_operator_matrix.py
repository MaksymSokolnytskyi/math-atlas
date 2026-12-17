"""Вінберг, гл. 6 §1: матриця лінійного оператора, заміна базису A′ = C⁻¹AC, інваріантні підпростори,
приклади 1–6, задача 1, інваріанти подібності."""

from __future__ import annotations

import math
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import linear_operators as L

small = st.integers(-4, 4)
mat2 = st.lists(st.lists(small, min_size=2, max_size=2), min_size=2, max_size=2)


def _rand(rng, n):
    return rng.normal(size=(n, n))


def test_example1_rotation_new_basis():
    """Приклад 1: поворот на π/2 в базисі e′₁ = 2e₂, e′₂ = e₁ − e₂ має матрицю [[−1, 1], [−2, 1]]."""
    a = [[0, -1], [1, 0]]
    c = [[0, 1], [2, -1]]
    assert L.inverse(c) == L.frac([[Fraction(1, 2), Fraction(1, 2)], [1, 0]])
    assert L.change_basis(a, c) == L.frac([[-1, 1], [-2, 1]])
    # те саме за означенням 2: координати 𝒜e′_j у базисі e′
    rot = lambda v: np.array([-v[1], v[0]])  # noqa: E731
    m = L.matrix_of(rot, np.array([[0.0, 1.0], [2.0, -1.0]]))
    assert np.allclose(m, [[-1, 1], [-2, 1]])


@settings(max_examples=60, deadline=None)
@given(st.integers(0, 10_000), st.integers(1, 5))
def test_5_change_of_basis(seed, n):
    """(5): matrix_of у базисі стовпців C дорівнює C⁻¹AC; Y = AX (4) у кожному базисі."""
    rng = np.random.default_rng(seed)
    a, c = _rand(rng, n), _rand(rng, n) + 3 * np.eye(n)
    m = L.matrix_of(lambda v: a @ v, c)
    assert np.allclose(m, L.change_basis_np(a, c))
    x = rng.normal(size=n)
    xc = np.linalg.solve(c, x)  # координати x у новому базисі
    assert np.allclose(c @ (m @ xc), a @ x)


def test_bilinear_rule_is_wrong_for_operators():
    """Контрприклад: CᵀAC (правило для білінійних функцій) ≠ C⁻¹AC — вже для C = 2E."""
    a = np.array([[0.0, -1.0], [1.0, 0.0]])
    c = 2 * np.eye(2)
    assert np.allclose(L.change_basis_np(a, c), a)
    assert np.allclose(L.wrong_change_basis(a, c), 4 * a)


@settings(max_examples=40, deadline=None)
@given(st.integers(0, 10_000), st.integers(2, 5), st.integers(1, 4))
def test_6_invariant_block_triangular(seed, n, k):
    """(6): U інваріантний ⇔ у доповненому базисі матриця блочно-трикутна з нульовим лівим низом."""
    k = min(k, n - 1)
    rng = np.random.default_rng(seed)
    t = np.triu(_rand(rng, n))
    t[k:, :k] = 0
    c = _rand(rng, n) + 3 * np.eye(n)
    a = c @ t @ np.linalg.inv(c)  # U = ⟨перші k стовпців c⟩ інваріантний
    u = c[:, :k]
    assert L.is_invariant(a, u)
    b = L.block_form(a, u)
    assert np.allclose(b[k:, :k], 0, atol=1e-8)
    # контрприклад: випадковий підпростір не інваріантний
    assert not L.is_invariant(_rand(rng, n), rng.normal(size=(n, k)))


def test_7_8_direct_sum_block_diagonal():
    """(7)–(8): V = V₁ ⊕ V₂ ⊕ V₃ з інваріантними Vᵢ — матриця блочно-діагональна."""
    rng = np.random.default_rng(1)
    blocks = [_rand(rng, 1), _rand(rng, 2), _rand(rng, 2)]
    d = L.block_diag(*blocks)
    c = _rand(rng, 5) + 4 * np.eye(5)
    a = c @ d @ np.linalg.inv(c)
    assert np.allclose(L.change_basis_np(a, c), d)
    for cols in ([0], [1, 2], [3, 4]):
        assert L.is_invariant(a, c[:, cols])


@settings(max_examples=40, deadline=None)
@given(st.floats(-3, 3), st.lists(st.floats(-1, 1), min_size=3, max_size=3))
def test_example2_rotation_about_axis(alpha, axis):
    """Приклад 2: у базисі з e₃ уздовж осі матриця diag(Π(α), 1); E³ = ⟨e₁, e₂⟩ ⊕ ⟨e₃⟩ (11)."""
    k = np.array(axis)
    if np.linalg.norm(k) < 1e-2:
        return
    k = k / np.linalg.norm(k)
    r = L.rotation_axis(k, alpha)
    q, _ = np.linalg.qr(np.column_stack([k, np.eye(3)[:, :2]]))
    u = q[:, 1]
    basis = np.column_stack([u, np.cross(k, u), k])  # правий ОНБ з e₃ = k
    m = L.matrix_of(lambda v: r @ v, basis)
    assert np.allclose(m, L.block_diag(L.rotation(alpha), np.eye(1)), atol=1e-9)
    assert L.is_invariant(r, k[:, None]) and L.is_invariant(r, basis[:, :2])


def test_example3_projection():
    """Приклад 3: проєкція на площину — diag(1, 1, 0) в ОНБ з e₁, e₂ у площині; P² = P."""
    p = L.projection_plane([0, 0, 1])
    assert np.allclose(p, np.diag([1, 1, 0]))
    p = L.projection_plane([1, 2, 2])
    assert np.allclose(p @ p, p)
    assert L.similarity_invariants(p)[0] == 2


@pytest.mark.parametrize("n", [1, 3, 6])
def test_example4_derivative_bases(n):
    """Приклад 4: d/dx у базисі {xᵏ} — над діагоналлю 1, …, n; у базисі {xᵏ/k!} — одиниці (12)."""
    d = L.derivative_monomial(n)
    assert all(d[j - 1][j] == j for j in range(1, n + 1))
    f = L.derivative_factorial(n)
    assert f == [[Fraction(int(j == i + 1)) for j in range(n + 1)] for i in range(n + 1)]


@pytest.mark.parametrize("a", [0.3, 1.0, -2.0, math.pi])
def test_example5_shift_on_trig(a):
    """Приклад 5: ⟨cos x, sin x⟩ інваріантний відносно f(x) ↦ f(x − a); матриця — Π(a)."""
    assert np.allclose(L.shift_trig_matrix(a), L.rotation(a))


@settings(max_examples=40, deadline=None)
@given(st.integers(0, 6), small)
def test_task_shift_is_exp_of_derivative(n, a):
    """Задача 2: зсув f(x) ↦ f(x − a) на многочленах степеня ≤ n у базисі {xᵏ/k!} — exp(−aN) (Тейлор)."""
    s = L.shift_poly_matrix(n, a)
    assert s == L.exp_nilpotent(L.derivative_factorial(n), -a)
    # перевірка на многочлені: коефіцієнти у базисі xᵏ/k!
    rng = np.random.default_rng(n + 10 * a + 100)
    c = rng.integers(-3, 4, size=n + 1)
    poly = lambda x: sum(int(c[k]) * Fraction(x) ** k / math.factorial(k) for k in range(n + 1))  # noqa: E731
    sc = [sum(s[i][j] * int(c[j]) for j in range(n + 1)) for i in range(n + 1)]
    shifted = lambda x: sum(sc[k] * Fraction(x) ** k / math.factorial(k) for k in range(n + 1))  # noqa: E731
    for x in (-2, 0, 1, 3):
        assert shifted(x) == poly(x - a)


@settings(max_examples=40, deadline=None)
@given(st.floats(-3, 3), st.floats(-3, 3))
def test_example6_left_mult_complex(a, b):
    """Приклад 6: L_{a+bi} у базисі {1, i} — [[a, −b], [b, a]]; det = |a + bi|², добуток ↔ множення."""
    m = L.left_mult_complex(a, b)
    z = complex(a, b)
    mm = L.matrix_of(
        lambda v: np.array([(z * complex(*v)).real, (z * complex(*v)).imag]), np.eye(2)
    )
    assert np.allclose(m, mm)
    assert L.similarity_invariants(m)[1] == pytest.approx(abs(z) ** 2, abs=1e-9)
    w = complex(1.5, -0.5)
    assert np.allclose(
        m @ L.left_mult_complex(w.real, w.imag), L.left_mult_complex((z * w).real, (z * w).imag)
    )


@given(mat2)
def test_task1_left_multiplication(a):
    """Задача 1 Вінберга: L_A на L₂(K). У базисі E₁₁, E₂₁, E₁₂, E₂₂ — diag(A, A); ⟨E₁₁, E₂₁⟩ і
    ⟨E₁₂, E₂₂⟩ інваріантні. У базисі E₁₁, E₁₂, E₂₁, E₂₂ — A ⊗ E."""
    a = np.array(a, dtype=float)
    assert np.allclose(L.left_mult_matrix(a, "columns"), L.block_diag(a, a))
    assert np.allclose(L.left_mult_matrix(a, "rows"), np.kron(a, np.eye(2)))
    m = L.left_mult_matrix(a, "columns")
    assert L.is_invariant(m, np.eye(4)[:, :2]) and L.is_invariant(m, np.eye(4)[:, 2:])
    assert np.linalg.det(m) == pytest.approx(np.linalg.det(a) ** 2, abs=1e-6)


@pytest.mark.parametrize("n", [2, 3, 4])
def test_task3_transpose_operator(n):
    """Задача 3: X ↦ Xᵀ — оператор з T² = ℰ; симетричні й кососиметричні матриці — інваріантні
    підпростори розмірностей n(n+1)/2 і n(n−1)/2; det T = (−1)^{n(n−1)/2}."""
    t = L.transpose_matrix(n)
    assert np.allclose(t @ t, np.eye(n * n))
    assert round(np.linalg.det(t)) == (-1) ** (n * (n - 1) // 2)
    assert round(np.trace(t)) == n
    assert np.linalg.matrix_rank(t - np.eye(n * n)) == n * (n - 1) // 2


@settings(max_examples=40, deadline=None)
@given(mat2)
def test_task4_commutator_operator(a):
    """Задача 4: ad_A: X ↦ AX − XA на L₂: матриця A ⊗ E − E ⊗ Aᵀ; rk ad_A = 2, якщо A не скалярна,
    і 0 — якщо скалярна; слід ad_A = 0 (бо tr(AX − XA) = 0 ⇒ образ у {tr = 0})."""
    a = np.array(a, dtype=float)
    m = L.commutator_matrix(a)
    assert np.allclose(m, np.kron(a, np.eye(2)) - np.kron(np.eye(2), a.T))
    scalar = a[0, 1] == 0 and a[1, 0] == 0 and a[0, 0] == a[1, 1]
    assert np.linalg.matrix_rank(m) == (0 if scalar else 2)
    assert np.trace(m) == pytest.approx(0)


@settings(max_examples=50, deadline=None)
@given(st.integers(0, 10_000), st.integers(1, 5))
def test_similarity_invariants(seed, n):
    """С. 240: rk, det (і слід) не залежать від базису; добуток операторів ↔ добуток матриць."""
    rng = np.random.default_rng(seed)
    a, b = _rand(rng, n), _rand(rng, n)
    c = _rand(rng, n) + 3 * np.eye(n)
    a2 = L.change_basis_np(a, c)
    r1, d1, t1 = L.similarity_invariants(a)
    r2, d2, t2 = L.similarity_invariants(a2)
    assert (
        r1 == r2
        and d1 == pytest.approx(d2, rel=1e-6, abs=1e-9)
        and t1 == pytest.approx(t2, abs=1e-9)
    )
    assert np.allclose(L.change_basis_np(a @ b, c), a2 @ L.change_basis_np(b, c))


def test_invariants_not_complete():
    """Контрприклад: J = [[1, 1], [0, 1]] і E — однакові rk, det, tr, але не подібні."""
    j, e = L.is_similar_2x2_jordan_vs_identity()
    assert L.similarity_invariants(j) == L.similarity_invariants(e)
    rng = np.random.default_rng(0)
    for _ in range(20):
        c = _rand(rng, 2) + 2 * np.eye(2)
        assert np.allclose(L.change_basis_np(e, c), e)  # клас E — лише {E}


def test_invertible_iff_kernel_zero():
    """С. 240: 𝒜 оборотний ⇔ Ker 𝒜 = 0 ⇔ Im 𝒜 = V (скінченна розмірність) ⇔ det ≠ 0. У
    нескінченновимірному просторі многочленів d/dx сюр'єктивне, але Ker = константи."""
    with pytest.raises(ValueError):
        L.inverse([[1, 2], [2, 4]])
    d = L.derivative_monomial(4)
    assert all(row[0] == 0 for row in d)  # 𝒜·1 = 0 — ядро ненульове
