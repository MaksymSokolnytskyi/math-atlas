"""Вінберг, гл. 8 §1 (с. 338–346): тензорний добуток просторів і операторів."""

import itertools
import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import tensor_product as T

SEEDS = st.integers(0, 10_000)
DIMS = st.integers(1, 4)


def _invertible(rng, n):
    """Добре обумовлена випадкова матриця."""
    q1, _ = np.linalg.qr(rng.normal(size=(n, n)))
    q2, _ = np.linalg.qr(rng.normal(size=(n, n)))
    return q1 @ np.diag(rng.uniform(0.5, 2, n)) @ q2


@settings(max_examples=30, deadline=None)
@given(SEEDS, DIMS, DIMS)
def test_prop1_basis_condition_independent(seed, n, m):
    """Пропозиція 1 і наслідок: добутки векторів будь-яких базисів утворюють базис V ⊗ W."""
    rng = np.random.default_rng(seed)
    C, D = _invertible(rng, n), _invertible(rng, m)
    prods = np.array([T.tensor(C[:, i], D[:, j]).ravel() for i in range(n) for j in range(m)])
    assert np.linalg.matrix_rank(prods) == n * m
    # (12): z = Σ e'_i ⊗ y_i з єдиними y_i
    z = rng.normal(size=(n, m))
    ys = np.linalg.solve(C, z)
    assert np.allclose(sum(T.tensor(C[:, i], ys[i]) for i in range(n)), z)


def test_prop1_fails_if_not_basis():
    """φ(x, y) = скалярний добуток: φ(e_i, f_j) не лінійно незалежні — це не тензорний добуток."""
    vals = np.array([[np.eye(2)[i] @ np.eye(2)[j]] for i in range(2) for j in range(2)])
    assert np.linalg.matrix_rank(vals) == 1 < 4


@settings(max_examples=30, deadline=None)
@given(SEEDS, DIMS, DIMS, DIMS)
def test_prop2_universal_property(seed, n, m, u):
    """(9): φ(x, y) = ψ(x ⊗ y) для випадкового білінійного φ."""
    rng = np.random.default_rng(seed)
    c = rng.normal(size=(u, n, m))

    def phi(x, y):
        return np.einsum("kij,i,j->k", c, x, y)

    psi = T.linearize(phi, n, m)
    assert psi.shape == (u, n * m)
    x, y = rng.normal(size=n), rng.normal(size=m)
    assert np.allclose(psi @ T.tensor(x, y).ravel(), phi(x, y))


def test_prop2_needs_bilinearity():
    """Небілінійне відображення через ⊗ не пропускається: φ(x, y) = x₁² y₁."""

    def phi(x, y):
        return x[0] ** 2 * y[0]

    psi = T.linearize(phi, 2, 2)
    x, y = np.array([2.0, 0]), np.array([1.0, 0])
    assert (psi @ T.tensor(x, y).ravel())[0] == 2 != phi(x, y)


def test_example1_polynomials():
    """(4): (f ⊗ g)(x, y) = f(x)g(y); 1 + xy не розкладний, (1 + x)(1 + y) — розкладний."""
    f, g = [1.0, 2.0, 0.0], [3.0, 0.0, -1.0]
    z = T.tensor(f, g)
    val = np.polynomial.polynomial.polyval2d(0.7, -1.2, z)
    pv = np.polynomial.polynomial.polyval
    assert math.isclose(val, pv(0.7, f) * pv(-1.2, g))
    assert T.is_decomposable([[1, 1], [1, 1]])
    assert not T.is_decomposable([[1, 0], [0, 1]])


@settings(max_examples=20, deadline=None)
@given(SEEDS, DIMS, DIMS)
def test_example2_hom(seed, n, m):
    """(5)–(6): матриця відображення — сума α ⊗ y; ε_i ⊗ f_j ↦ E_ji."""
    rng = np.random.default_rng(seed)
    A = rng.normal(size=(m, n))
    eps, f = np.eye(n), np.eye(m)
    assert np.allclose(sum(A[j, i] * T.as_map(eps[i], f[j]) for i in range(n) for j in range(m)), A)
    al, y, x = rng.normal(size=n), rng.normal(size=m), rng.normal(size=n)
    assert np.allclose(T.as_map(al, y) @ x, (al @ x) * y)


@settings(max_examples=30, deadline=None)
@given(SEEDS, st.integers(2, 4), st.integers(2, 4), st.floats(0.2, 5))
def test_problem1_factorization_unique(seed, n, m, lam):
    """Задача 1 Вінберга: x ⊗ y = x' ⊗ y' ≠ 0 ⇒ x' = λx, y' = λ⁻¹y."""
    rng = np.random.default_rng(seed)
    x, y = rng.normal(size=n), rng.normal(size=m)
    z = T.tensor(x, y)
    assert np.allclose(T.tensor(lam * x, y / lam), z)
    x2, y2 = T.factor(z)
    k = (x2 @ x) / (x @ x)
    assert np.allclose(x2, k * x) and np.allclose(y2, y / k)


@settings(max_examples=30, deadline=None)
@given(SEEDS, st.integers(1, 3))
def test_problem2_minimal_decomposition(seed, r):
    """Задача 2: r = rk; перехід v ↦ Av, w ↦ Bw з AᵀB = E не змінює z; інші A, B — змінюють."""
    rng = np.random.default_rng(seed)
    z = _invertible(rng, 4)[:, :r] @ _invertible(rng, 5)[:, :r].T
    vs, ws = T.minimal_decomposition(z)
    assert len(vs) == r == T.rank(z)
    assert np.allclose(T.assemble(vs, ws), z)
    A = _invertible(rng, r)
    B = np.linalg.inv(A).T
    assert np.allclose(A.T @ B, np.eye(r))
    assert np.allclose(T.assemble(A @ vs, B @ ws), z)
    assert not np.allclose(T.assemble(2 * A @ vs, B @ ws), z)


@settings(max_examples=20, deadline=None)
@given(SEEDS, st.integers(1, 4), st.integers(1, 4))
def test_rank_invariant_under_base_change(seed, n, m):
    """Z = C Z' Dᵀ, тому ранг не залежить від базисів."""
    rng = np.random.default_rng(seed)
    z = T.tensor(rng.normal(size=n), rng.normal(size=m)) + T.tensor(
        rng.normal(size=n), rng.normal(size=m)
    )
    C, D = _invertible(rng, n), _invertible(rng, m)
    z2 = T.change_bases(z, C, D)
    assert np.allclose(C @ z2 @ D.T, z)
    assert T.rank(z2, 1e-7) == T.rank(z, 1e-7)


def test_decomposables_not_subspace():
    """Розкладні елементи не утворюють підпростору: e₁⊗e₁ + e₂⊗e₂ має ранг 2."""
    e = np.eye(2)
    assert T.rank(T.tensor(e[0], e[0]) + T.tensor(e[1], e[1])) == 2


def test_field_extension_rotation():
    """V(ℂ) = ℂ ⊗ V: поворот не має дійсних власних векторів, але діагоналізується над ℂ."""
    t = 0.7
    R = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
    w, P = np.linalg.eig(R)
    assert np.all(np.abs(w.imag) > 0.1)
    assert np.allclose(np.linalg.inv(P) @ R @ P, np.diag(w))


def test_eq15_commutativity_is_transpose():
    """(15): x ⊗ y ↦ y ⊗ x — це транспонування; саме x ⊗ y ≠ y ⊗ x."""
    x, y = np.array([1.0, 2]), np.array([3.0, -1])
    assert np.allclose(T.tensor(x, y).T, T.tensor(y, x))
    assert not np.allclose(T.tensor(x, y), T.tensor(y, x))


def test_eq20_multilinear():
    """(20) для p = 3: визначник як лінійна функція на V ⊗ V ⊗ V."""
    rng = np.random.default_rng(0)

    def det(a, b, c):
        return float(np.linalg.det(np.array([a, b, c])))

    psi = T.linearize(det, 3, 3, 3)
    assert psi.shape == (1, 27) and np.count_nonzero(np.abs(psi) > 1e-12) == 6
    for _ in range(5):
        a, b, c = rng.normal(size=(3, 3))
        assert math.isclose((psi @ T.tensor(a, b, c).ravel())[0], det(a, b, c), abs_tol=1e-9)


@settings(max_examples=30, deadline=None)
@given(SEEDS, DIMS, DIMS)
def test_eq26_29_operators(seed, n, m):
    """(26)–(29): дія на розкладних, матриця Кронекера, слід, визначник, мультиплікативність."""
    rng = np.random.default_rng(seed)
    A, B = rng.normal(size=(n, n)), rng.normal(size=(m, m))
    K = T.kronecker(A, B)
    assert np.allclose(K, np.kron(A, B))
    x, y = rng.normal(size=n), rng.normal(size=m)
    assert np.allclose(K @ T.tensor(x, y).ravel(), T.tensor(A @ x, B @ y).ravel())
    Z = rng.normal(size=(n, m))
    assert np.allclose(K @ Z.ravel(), T.apply_product(A, B, Z).ravel())
    assert math.isclose(np.trace(K), np.trace(A) * np.trace(B), abs_tol=1e-9)
    d = np.linalg.det(A) ** m * np.linalg.det(B) ** n
    assert math.isclose(np.linalg.det(K), d, rel_tol=1e-6, abs_tol=1e-9)
    A2, B2 = rng.normal(size=(n, n)), rng.normal(size=(m, m))
    assert np.allclose(K @ T.kronecker(A2, B2), T.kronecker(A @ A2, B @ B2))


def test_eq29_exponents_not_swapped():
    """У (29) степені «навхрест»: det A має степінь m = dim W."""
    A, B = np.diag([2.0, 1.0]), np.eye(3)
    assert math.isclose(np.linalg.det(T.kronecker(A, B)), 2**3)


@settings(max_examples=20, deadline=None)
@given(SEEDS, st.integers(1, 3), st.integers(1, 3))
def test_problem4_eigenvalues(seed, n, m):
    """Задача 4: характеристичний многочлен A ⊗ B має корені λ_i μ_j."""
    rng = np.random.default_rng(seed)
    A, B = rng.normal(size=(n, n)), rng.normal(size=(m, m))
    prods = np.array([a * b for a in np.linalg.eigvals(A) for b in np.linalg.eigvals(B)])
    s = 0.37 + 0.21j
    lhs = np.linalg.det(s * np.eye(n * m) - T.kronecker(A, B))
    assert np.isclose(lhs, np.prod(s - prods), rtol=1e-6, atol=1e-8)


def test_problem5_operators_span():
    """Задача 5: E_ij ⊗ E_kl — базис L(V ⊗ W); є операторів, що не є добутком (перестановка)."""
    n, m = 2, 3
    units = []
    for i, j, k, q in itertools.product(range(n), range(n), range(m), range(m)):
        E, F = np.zeros((n, n)), np.zeros((m, m))
        E[i, j] = F[k, q] = 1
        units.append(T.kronecker(E, F).ravel())
    assert np.linalg.matrix_rank(np.array(units)) == (n * m) ** 2
    swap = np.zeros((4, 4))
    for i, j in np.ndindex(2, 2):
        swap[2 * j + i, 2 * i + j] = 1
    # перегрупування індексів: A ⊗ B ↔ vec A ⊗ vec B, тож ранг перегрупованої матриці = 1 лише для добутків
    regroup = swap.reshape(2, 2, 2, 2).transpose(0, 2, 1, 3).reshape(4, 4)
    assert T.rank(regroup) == 4


def test_contraction_is_trace():
    """Згортка Σ α_k(x_k) = tr оператора Σ α_k ⊗ x_k і не залежить від розкладу."""
    rng = np.random.default_rng(3)
    terms = [(rng.normal(size=3), rng.normal(size=3)) for _ in range(4)]
    A = sum(T.as_map(a, x) for a, x in terms)
    assert math.isclose(T.contraction(terms), np.trace(A))
    other = [(A[i], np.eye(3)[i]) for i in range(3)]
    assert math.isclose(T.contraction(other), np.trace(A))


def test_three_factors_complex_multiplication():
    """Три множення замість чотирьох; розкладу на два над ℝ немає (дискримінант < 0), над ℂ — є."""
    C = T.complex_mult_tensor()
    assert np.allclose(T.sum_of_tensors(T.gauss_three_products()), C)
    # C = Σ_{k≤2} α_k⊗β_k⊗c_k ⇒ зрізи одночасно діагоналізуються: S₀⁻¹S₁ мала б дійсні власні значення
    S0, S1 = C[:, :, 0], C[:, :, 1]
    assert np.all(np.abs(np.linalg.eigvals(np.linalg.inv(S0) @ S1).imag) > 0.5)
    i = 1j
    two = [((1, i), (1, i), (0.5, -0.5j)), ((1, -i), (1, -i), (0.5, 0.5j))]
    assert np.allclose(T.sum_of_tensors(two), C)


def test_strassen():
    """Сім розкладних доданків дають тензор множення матриць 2 × 2."""
    terms = T.strassen()
    assert len(terms) == 7
    assert np.allclose(T.sum_of_tensors(terms), T.matmul_tensor(2))


def test_laplacian_kronecker_sum():
    """Дискретний лапласіан на квадраті: власні вектори u_i ⊗ u_j, власні значення λ_i + λ_j."""
    n = 6
    L = T.laplacian_1d(n)
    w, U = np.linalg.eigh(L)
    K = T.kronecker_sum(L, L)
    for i, j in [(0, 0), (1, 3), (5, 2)]:
        v = T.tensor(U[:, i], U[:, j]).ravel()
        assert np.allclose(K @ v, (w[i] + w[j]) * v)


def test_infinite_dimensional_counterexample():
    """(6) у нескінченному вимірі дає лише оператори скінченного рангу; e^{xy} не є скінченною
    сумою f_k(x)g_k(y): мінори матриці e^{x_i y_j} усіх порядків ненульові."""
    for n in range(1, 7):
        x = np.linspace(0, 2, n)
        assert abs(np.linalg.det(np.exp(np.outer(x, x)))) > 0
        assert np.linalg.matrix_rank(np.exp(np.outer(x, x))) == n


# ── Вправи й задачі ─────────────────────────────────────────────────────────────────────────


def test_exercise1_rank_of_given():
    """Вправа 1: e₁⊗(f₁+2f₂) + e₂⊗(2f₁+4f₂) розкладний = (e₁+2e₂)⊗(f₁+2f₂)."""
    z = np.array([[1, 2], [2, 4]])
    assert T.is_decomposable(z)
    assert np.allclose(T.tensor([1, 2], [1, 2]), z)


def test_task_polynomial():
    """Задача 1: 1 + x + y + 3xy + x²y² — ранг 3; знайдений розклад."""
    z = np.array([[1, 1, 0], [1, 3, 0], [0, 0, 1]])
    assert T.rank(z) == 3
    dec = [((1, 1, 0), (1, 1, 0)), ((0, 1, 0), (0, 2, 0)), ((0, 0, 1), (0, 0, 1))]
    assert np.allclose(sum(T.tensor(a, b) for a, b in dec), z)


def test_task_sylvester():
    """Задача 2: AX + XB = C однозначно розв'язне ⇔ λ_i + μ_j ≠ 0."""
    A, B = np.array([[1.0, 2], [0, 3]]), np.array([[2.0, 0], [1, -4]])
    K = T.kronecker(A, np.eye(2)) + T.kronecker(np.eye(2), B.T)
    assert np.allclose(sorted(np.linalg.eigvals(K).real), sorted([3, -3, 5, -1]))
    X = np.linalg.solve(K, np.array([[1.0, 0], [0, 1]]).ravel()).reshape(2, 2)
    assert np.allclose(A @ X + X @ B, np.eye(2))
    B0 = np.diag([-1.0, 5.0])
    assert abs(np.linalg.det(T.kronecker(A, np.eye(2)) + T.kronecker(np.eye(2), B0.T))) < 1e-9


def test_task_entangled():
    """Задача 3: |00⟩+|01⟩+|10⟩−|11⟩ не розкладний; |00⟩+|01⟩−|10⟩−|11⟩ — розкладний."""
    assert T.rank([[1, 1], [1, -1]]) == 2
    assert np.allclose(T.tensor([1, -1], [1, 1]), [[1, 1], [-1, -1]])


def test_task_separable_filter():
    """Задача 4: фільтр Собеля розкладний (3 + 3 множення замість 9), лапласіан — ні (ранг 2)."""
    sobel = np.array([[1, 0, -1], [2, 0, -2], [1, 0, -1]])
    assert np.allclose(T.tensor([1, 2, 1], [1, 0, -1]), sobel)
    assert T.rank([[0, 1, 0], [1, -4, 1], [0, 1, 0]]) == 2


@pytest.mark.parametrize("p", [1, 2, 3, 4])
def test_task_kronecker_power(p):
    """Задача 5: власні значення (2 1; 1 2)^{⊗p}: 3^k з кратністю C(p, k)."""
    A = np.array([[2.0, 1], [1, 2]])
    K = np.eye(1)
    for _ in range(p):
        K = T.kronecker(K, A)
    w = np.sort(np.linalg.eigvalsh(K))
    want = np.sort(np.concatenate([[3.0**k] * math.comb(p, k) for k in range(p + 1)]))
    assert np.allclose(w, want)
    assert math.isclose(np.trace(K), 4**p)
    assert math.isclose(np.linalg.det(K), 3.0 ** (p * 2 ** (p - 1)), rel_tol=1e-9)
