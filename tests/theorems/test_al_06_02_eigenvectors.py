"""Вінберг, гл. 6 §2: власні вектори, характеристичний многочлен (теорема 1), комплексифікація
(пропозиція 1, теорема 2), незалежність власних підпросторів (теорема 3), проектори й відбиття,
кратності (пропозиція 2) і критерій діагоналізовності (теорема 4)."""

from __future__ import annotations

import math
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import linear_operators as L

small = st.integers(-3, 3)


def int_matrix(n):
    return st.lists(st.lists(small, min_size=n, max_size=n), min_size=n, max_size=n)


@settings(max_examples=60, deadline=None)
@given(st.integers(1, 4).flatmap(int_matrix))
def test_char_poly_coefficients(a):
    """Def 2 і с. 241–242: f(t) = det(tE − A); старший коефіцієнт 1, при t^{n−1} — −tr A,
    вільний член (−1)ⁿ det A; задача 1 — коефіцієнт при t^{n−k} = (−1)^k σ_k."""
    n = len(a)
    f = L.char_poly(a)
    assert f[0] == 1 and f[1] == -sum(a[i][i] for i in range(n))
    assert f[-1] == (-1) ** n * L.det_frac(a)
    sig = L.principal_minor_sums(a)
    assert all(f[k] == (-1) ** k * sig[k] for k in range(n + 1))
    for t in (-2, 0, 1, 3):  # збіг із det(tE − A)
        assert L.poly_eval(f, Fraction(t)) == L.det_frac(
            [[(t if i == j else 0) - a[i][j] for j in range(n)] for i in range(n)]
        )


@settings(max_examples=40, deadline=None)
@given(st.integers(1, 4).flatmap(int_matrix), st.integers(0, 10_000))
def test_char_poly_basis_independent(a, seed):
    """f_𝒜 не залежить від базису: f(C⁻¹AC) = f(A); звідси інваріантність сліду."""
    n = len(a)
    rng = np.random.default_rng(seed)
    c = rng.integers(-2, 3, size=(n, n)) + 3 * np.eye(n, dtype=int)
    if L.det_frac(c.tolist()) == 0:
        return
    assert L.char_poly(L.change_basis(a, c.tolist())) == L.char_poly(a)


@settings(max_examples=40, deadline=None)
@given(st.integers(0, 10_000), st.integers(1, 5))
def test_thm1_eigenvalues_are_roots(seed, n):
    """Теорема 1: Ae = λe, e ≠ 0 ⇔ f(λ) = 0; над ℂ власний вектор існує завжди (наслідок)."""
    rng = np.random.default_rng(seed)
    a = rng.normal(size=(n, n))
    w, v = np.linalg.eig(a)
    f = np.poly(a)
    for k in range(n):
        assert np.allclose(a @ v[:, k], w[k] * v[:, k], atol=1e-8)
        assert abs(np.polyval(f, w[k])) < 1e-6 * (1 + np.max(np.abs(f)) * (1 + abs(w[k])) ** n)


def test_examples_1_2_no_eigenbasis():
    """Приклад 1: d/dx — лише константи власні; приклад 2: поворот в E³ на α ∉ πℤ — лише вісь."""
    d = L.derivative_monomial(4)
    assert L.char_poly(d) == [1, 0, 0, 0, 0, 0]
    assert L.eigenspace_dim(d, 0) == 1
    r = L.rotation_axis([0, 0, 1], 1.0)
    w = np.linalg.eigvals(r)
    assert sum(abs(x.imag) < 1e-12 for x in w) == 1
    assert L.is_diagonalizable_np(L.rotation_axis([0, 0, 1], math.pi).round(12))


@settings(max_examples=50, deadline=None)
@given(st.floats(0.1, 3.0), st.floats(0.1, 3.0), st.floats(-2, 2))
def test_prop1_complexification(r, theta, lam_shift):
    """Пропозиція 1: λ + iμ, μ ≠ 0, з вектором x + iy ⇔ ⟨x, y⟩ — інваріантна площина з (14);
    матриця обмеження [[λ, μ], [−μ, λ]] (15); x − iy — вектор для λ − iμ."""
    lam, mu = r * math.cos(theta) + lam_shift, r * math.sin(theta)
    rng = np.random.default_rng(int(1000 * r))
    c = rng.normal(size=(3, 3)) + 2 * np.eye(3)
    a = c @ L.block_diag(np.array([[lam, -mu], [mu, lam]]), np.array([[0.7]])) @ np.linalg.inv(c)
    basis, m = L.real_invariant_plane(a)
    assert L.is_invariant(a, basis)
    assert np.allclose(
        L.matrix_of(lambda v: a @ v, np.column_stack([basis, c[:, 2]]))[:2, :2], m, atol=1e-7
    )
    x, y = basis[:, 0], basis[:, 1]
    assert np.allclose(a @ x, m[0, 0] * x - m[0, 1] * y, atol=1e-8)  # 𝒜x = λx − μy
    assert np.allclose(a @ y, m[0, 1] * x + m[0, 0] * y, atol=1e-8)  # 𝒜y = μx + λy
    z = x - 1j * y
    assert np.allclose(a @ z, (m[0, 0] - 1j * m[0, 1]) * z, atol=1e-8)


@pytest.mark.parametrize("alpha", [0.4, 1.0, 2.5])
def test_example3_rotation_complex_eigenvectors(alpha):
    """Приклад 3: e₁ + ie₂ — власний для Π(α) з cos α − i sin α; e₁ − ie₂ — з cos α + i sin α."""
    p = L.rotation(alpha)
    v = np.array([1, 1j])
    assert np.allclose(p @ v, (math.cos(alpha) - 1j * math.sin(alpha)) * v)
    assert np.allclose(p @ v.conj(), (math.cos(alpha) + 1j * math.sin(alpha)) * v.conj())


@settings(max_examples=40, deadline=None)
@given(st.integers(0, 10_000), st.integers(1, 6))
def test_thm2_real_invariant_subspace(seed, n):
    """Теорема 2: дійсний оператор має інваріантний підпростір розмірності 1 або 2."""
    a = np.random.default_rng(seed).normal(size=(n, n))
    w, v = np.linalg.eig(a)
    real = [k for k in range(n) if abs(w[k].imag) < 1e-12]
    if real:
        assert L.is_invariant(a, np.real(v[:, [real[0]]]))
    else:
        basis, _ = L.real_invariant_plane(a)
        assert L.is_invariant(a, basis, tol=1e-7)


@settings(max_examples=40, deadline=None)
@given(st.integers(0, 10_000), st.integers(2, 6))
def test_thm3_eigenspaces_independent(seed, n):
    """Теорема 3: власні вектори з різними λ незалежні; наслідок — n різних коренів ⇒ базис."""
    rng = np.random.default_rng(seed)
    lams = np.arange(1, n + 1) + rng.uniform(0, 0.4, size=n)
    c = rng.normal(size=(n, n)) + 3 * np.eye(n)
    a = c @ np.diag(lams) @ np.linalg.inv(c)
    _, v = np.linalg.eig(a)
    assert np.linalg.matrix_rank(v) == n
    assert L.is_diagonalizable_np(a)


def test_identity_counterexample_to_converse():
    """Наслідок теореми 3 не оборотний: ℰ — f = (t − 1)ⁿ, корінь один, але базис із власних є."""
    e = np.eye(3, dtype=int).tolist()
    assert L.char_poly(e) == [1, -3, 3, -1]
    assert L.diagonalizable_rational(e, [1])


@settings(max_examples=40, deadline=None)
@given(st.integers(0, 10_000), st.integers(2, 5), st.integers(1, 4))
def test_examples_4_5_projector_reflection(seed, n, k):
    """Приклади 4–5, задачі 2–3: P² = P, R² = ℰ; U = V₁, W = V₀ (V₋₁); обернено — P² = P ⇒
    P — проектор на Im P паралельно Ker P."""
    k = min(k, n - 1)
    rng = np.random.default_rng(seed)
    c = rng.normal(size=(n, n)) + 3 * np.eye(n)
    u, w = c[:, :k], c[:, k:]
    p, r = L.projector(u, w), L.reflection(u, w)
    assert np.allclose(p @ p, p) and np.allclose(r @ r, np.eye(n))
    assert np.allclose(p @ u, u) and np.allclose(p @ w, 0, atol=1e-9)
    assert np.allclose(r @ u, u) and np.allclose(r @ w, -w)
    im, ker = L.projector_decomposition(p)
    assert im.shape[1] == k and ker.shape[1] == n - k
    assert np.linalg.matrix_rank(np.hstack([im, ker])) == n  # V = Im ⊕ Ker
    assert np.allclose(L.projector(im, ker), p, atol=1e-8)


@settings(max_examples=40, deadline=None)
@given(st.integers(0, 10_000))
def test_prop2_char_poly_divides(seed):
    """Пропозиція 2, (16): для блочно-трикутної A — f_A = f_B · f_C."""
    rng = np.random.default_rng(seed)
    b = rng.integers(-3, 4, size=(2, 2)).tolist()
    cc = rng.integers(-3, 4, size=(2, 2)).tolist()
    d = rng.integers(-3, 4, size=(2, 2)).tolist()
    a = [b[0] + d[0], b[1] + d[1], [0, 0, *cc[0]], [0, 0, *cc[1]]]
    assert L.char_poly(a) == L.poly_mul(L.char_poly(b), L.char_poly(cc))


@pytest.mark.parametrize(
    ("a", "eig", "expected", "diag"),
    [
        (np.eye(3, dtype=int).tolist(), [1], [(3, 3)], True),
        ([[1, 1, 0], [0, 1, 0], [0, 0, 2]], [1, 2], [(2, 1), (1, 1)], False),
        ([[2, 0, 0], [0, 2, 0], [0, 0, 5]], [2, 5], [(2, 2), (1, 1)], True),
        (L.derivative_monomial(3), [0], [(4, 1)], False),  # приклад 6
        ([[0, -1], [1, 0]], [], [], False),  # не розкладається над ℚ — умова 1) порушена
    ],
)
def test_thm4_criterion(a, eig, expected, diag):
    """Теорема 4 і наслідок пропозиції 2: dim V_λ ≤ кратність; базис ⇔ розклад + рівності."""
    ms = L.multiplicities(a, eig)
    assert ms == expected
    assert all(dim <= k for k, dim in ms)
    assert L.diagonalizable_rational(a, eig) == diag


@settings(max_examples=40, deadline=None)
@given(st.floats(0.05, 3.1), st.lists(st.floats(-1, 1), min_size=3, max_size=3))
def test_task_rotation_axis(alpha, axis):
    """Задача 4: вісь повороту — власний вектор з λ = 1; кут — з tr R = 1 + 2 cos α."""
    k = np.array(axis)
    if np.linalg.norm(k) < 0.1:
        return
    k = k / np.linalg.norm(k)
    got_axis, got_alpha = L.rotation_axis_angle(L.rotation_axis(k, alpha))
    assert got_alpha == pytest.approx(alpha, abs=1e-6)
    assert np.allclose(got_axis, k, atol=1e-6)


@pytest.mark.parametrize("n", [1, 2, 10, 30, 70])
def test_task_fibonacci(n):
    """Задача 5: Fₙ — через власні значення φ, ψ матриці [[1, 1], [1, 0]] (формула Біне)."""
    assert round(L.fibonacci_binet(n)) == L.fibonacci_matrix_power(n)
    assert L.char_poly([[1, 1], [1, 0]]) == [1, -1, -1]


def test_task_markov_stationary():
    """Задача 6: стаціонарний розподіл — власний вектор Pᵀ з λ = 1; степенева ітерація сходиться,
    бо решта власних значень за модулем < 1."""
    p = np.array([[0.9, 0.1, 0.0], [0.2, 0.7, 0.1], [0.1, 0.3, 0.6]])
    pi = L.stationary_distribution(p)
    assert np.allclose(pi @ p, pi) and pi.sum() == pytest.approx(1) and (pi > 0).all()
    x = np.array([1.0, 0, 0])
    for _ in range(200):
        x = x @ p
    assert np.allclose(x, pi, atol=1e-10)
    assert sorted(np.abs(np.linalg.eigvals(p)))[-2] < 1


def test_task_cyclic_permutation():
    """Задача 7: циклічна перестановка координат ℝ³ — дійсний власний вектор (1, 1, 1) і інваріантна
    площина x + y + z = 0, на якій оператор — поворот на 2π/3 (пропозиція 1)."""
    a = np.array([[0.0, 0, 1], [1, 0, 0], [0, 1, 0]])
    assert L.char_poly(a.astype(int).tolist()) == [1, 0, 0, -1]
    basis, m = L.real_invariant_plane(a)
    assert L.is_invariant(a, basis)
    assert np.allclose(np.ones(3) @ basis, 0, atol=1e-9)
    assert m[0, 0] == pytest.approx(-0.5) and abs(m[0, 1]) == pytest.approx(math.sqrt(3) / 2)


def test_task4_specific_rotation():
    """Задача 4: R = (1/3)[[2, −1, 2], [2, 2, −1], [−1, 2, 2]] — поворот на π/3 навколо (1, 1, 1)."""
    r = np.array([[2, -1, 2], [2, 2, -1], [-1, 2, 2]]) / 3
    assert np.allclose(r.T @ r, np.eye(3)) and np.linalg.det(r) == pytest.approx(1)
    axis, alpha = L.rotation_axis_angle(r)
    assert np.allclose(axis, np.ones(3) / math.sqrt(3)) and alpha == pytest.approx(math.pi / 3)
    assert L.char_poly([[2, -1, 2], [2, 2, -1], [-1, 2, 2]]) == [1, -6, 18, -27]  # 27·f(t/3)


def test_task6_exact_stationary():
    """Задача 6: π = (9, 4, 1)/14."""
    p = np.array([[0.9, 0.1, 0.0], [0.2, 0.7, 0.1], [0.1, 0.3, 0.6]])
    assert np.allclose(L.stationary_distribution(p), np.array([9, 4, 1]) / 14)


def test_trace_det_do_not_determine_spectrum():
    """Контрприклад: diag(1, 1, 4) і diag(2, 2 ± √2) — tr = 6, det = 4, спектри різні."""
    a = np.diag([1.0, 1.0, 4.0])
    b = np.diag([2.0, 2 + math.sqrt(2), 2 - math.sqrt(2)])
    assert np.trace(a) == pytest.approx(np.trace(b)) and np.linalg.det(a) == pytest.approx(
        np.linalg.det(b)
    )
    assert not np.allclose(np.sort(np.diag(a)), np.sort(np.diag(b)))
