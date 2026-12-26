"""Вінберг, гл. 8 §2 (с. 346–353) як тести: тензори типу (p, q), згортка (приклади 1–5), координати
й символіка Ейнштейна (приклади 6–9), метричний тензор, спуск і підйом індексів (приклади 10–11),
прямі суми (означення 1–2), тензорна алгебра (33)–(38); сигнатура шляху й задачі нотатки."""

from __future__ import annotations

import math
from fractions import Fraction as Q

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import tensor_product as TP
from mathkit.core import tensors as T

SEEDS = st.integers(0, 10_000)
fast = settings(max_examples=25, deadline=None)


def rand(rng, *shape):
    return rng.integers(-4, 5, shape).astype(float)


def basis_change(rng, n):
    """Невироджена матриця з det = ±1: добуток трикутних."""
    lo = np.tril(rand(rng, n, n), -1) + np.eye(n)
    up = np.triu(rand(rng, n, n), 1) + np.eye(n)
    return lo @ up


# ── Тензори як відображення ────────────────────────────────────────────────────────────────


@given(SEEDS)
@fast
def test_example1_operators_product(seed):
    """T¹₁ × T¹₁ → T²₂ = L(V ⊗ V) збігається з добутком операторів з §1."""
    rng = np.random.default_rng(seed)
    n = 3
    a, b = rand(rng, n, n), rand(rng, n, n)
    t = T.multiply(a, 1, b, 1)  # індекси (i, k; j, l)
    assert np.allclose(t.reshape(n * n, n * n), TP.kronecker(a, b))


@given(SEEDS)
@fast
def test_examples_2_to_5_contractions(seed):
    rng = np.random.default_rng(seed)
    n = 3
    a, b, x, y = rand(rng, n, n), rand(rng, n, n), rand(rng, n), rand(rng, n)
    assert T.contract(a, 1) == pytest.approx(np.trace(a))
    assert np.allclose(T.contract(T.multiply(a, 1, x, 1), 2, 1, 0), a @ x)
    assert np.allclose(T.contract(T.multiply(a, 1, b, 1), 2, 1, 0), a @ b)
    assert np.allclose(T.contract(T.multiply(a, 1, b, 1), 2, 0, 1), b @ a)
    full = T.multiply(np.multiply.outer(x, y), 2, a, 0)
    assert T.contract(T.contract(full, 2, 0, 0), 1, 0, 0) == pytest.approx(x @ a @ y)
    assert T.contract(T.contract(full, 2, 1, 0), 1, 0, 0) == pytest.approx(y @ a @ x)


@given(SEEDS)
@fast
def test_change_of_basis_types(seed):
    """Приклади 6–7: одна матриця, різні закони — C⁻¹AC для (1, 1) і CᵀAC для (0, 2)."""
    rng = np.random.default_rng(seed)
    a, c = rand(rng, 3, 3), basis_change(rng, 3)
    ci = np.linalg.inv(c)
    assert np.allclose(T.change_basis(a, 1, c), ci @ a @ c)
    assert np.allclose(T.change_basis(a, 0, c), c.T @ a @ c)
    assert np.allclose(T.change_basis(a, 2, c), ci @ a @ ci.T)


@given(SEEDS)
@fast
def test_operations_do_not_depend_on_basis(seed):
    rng = np.random.default_rng(seed)
    n = 2
    t, u, c = rand(rng, n, n, n, n), rand(rng, n, n), basis_change(rng, n)
    lhs = T.contract(T.change_basis(t, 2, c), 2, 1, 0)
    assert np.allclose(lhs, T.change_basis(T.contract(t, 2, 1, 0), 1, c), atol=1e-6)
    prod = T.multiply(T.change_basis(t, 2, c), 2, T.change_basis(u, 1, c), 1)
    assert np.allclose(prod, T.change_basis(T.multiply(t, 2, u, 1), 3, c), atol=1e-5)


def test_contracting_two_upper_indices_is_not_invariant():
    """Σ T^{ii} залежить від базису: T = e₁ ⊗ e₁, e'₁ = 2e₁."""
    t = np.diag([1.0, 0.0])
    c = np.diag([2.0, 1.0])
    assert np.trace(t) == 1
    assert np.trace(T.change_basis(t, 2, c)) == pytest.approx(0.25)
    with pytest.raises(ValueError):
        T.contract(t, 2, 0, 0)


# ── Метричний тензор ───────────────────────────────────────────────────────────────────────


@given(SEEDS)
@fast
def test_lower_and_raise(seed):
    """Приклади 10–11: α(x) = (x, u), α(x, y) = (x, 𝒜y); підйом обернений до спуску."""
    rng = np.random.default_rng(seed)
    c = basis_change(rng, 3)
    g = c.T @ c
    u, x, y, a = rand(rng, 3), rand(rng, 3), rand(rng, 3), rand(rng, 3, 3)
    assert T.evaluate(T.lower(u, 1, g), [x]) == pytest.approx((c @ x) @ (c @ u))
    assert T.evaluate(T.lower(a, 1, g), [x, y]) == pytest.approx((c @ x) @ (c @ a @ y))
    t = rand(rng, 3, 3, 3)
    assert np.allclose(T.raise_index(T.lower(t, 2, g), 1, g), t, atol=1e-4)
    assert np.allclose(T.lower(t, 2, np.eye(3)), np.moveaxis(t, 0, 1))


def test_lowering_commutes_with_orthogonal_changes_only():
    """Без g спуск залежить від базису: для ортогональної C — ні, для розтягу — так."""
    u = np.array([1.0, 2.0])
    s = 1 / math.sqrt(2)
    rot, stretch = np.array([[s, -s], [s, s]]), np.diag([2.0, 1.0])
    for c, same in ((rot, True), (stretch, False)):
        up, low = T.change_basis(u, 1, c), T.change_basis(u, 0, c)
        assert np.allclose(up, low) is same


# ── Прямі суми ─────────────────────────────────────────────────────────────────────────────


def test_three_lines_not_direct():
    """Для трьох підпросторів попарно нульових перетинів мало: три прямі на площині."""
    lines = np.array([[1, 0], [0, 1], [1, 1]])
    for i in range(3):
        for j in range(i):
            assert np.linalg.matrix_rank(lines[[i, j]]) == 2
    assert np.linalg.matrix_rank(lines) == 2 < 3
    assert np.all(lines[0] + lines[1] - lines[2] == 0)


# ── Тензорна алгебра ───────────────────────────────────────────────────────────────────────


def random_element(rng, n=2, terms=4, depth=3):
    out = {}
    for _ in range(terms):
        w = tuple(int(i) for i in rng.integers(0, n, rng.integers(0, depth + 1)))
        out = T.add(out, {w: Q(int(rng.integers(-3, 4)), int(rng.integers(1, 4)))})
    return out


@given(SEEDS)
@fast
def test_eq33_associative_graded_unital(seed):
    rng = np.random.default_rng(seed)
    a, b, c = (random_element(rng) for _ in range(3))
    assert T.mul(T.mul(a, b), c) == T.mul(a, T.mul(b, c))
    assert T.mul({(): 1}, a) == a == T.mul(a, {(): 1})
    assert T.mul(a, T.add(b, c)) == T.add(T.mul(a, b), T.mul(a, c))
    if a and b:  # старші степені додаються, дільників нуля немає
        deg = [max(map(len, z)) for z in (a, b, T.mul(a, b))]
        assert deg[2] == deg[0] + deg[1]


def test_commutative_only_in_dimension_one():
    e1, e2 = {(0,): 1}, {(1,): 1}
    assert T.mul(e1, e2) != T.mul(e2, e1)
    p, q = {(): 1, (0, 0): 2}, {(0,): 3, (0, 0, 0): -1}  # n = 1: це K[x]
    assert T.mul(p, q) == T.mul(q, p) == {(0,): 3, (0, 0, 0): 5, (0,) * 5: -2}


@given(SEEDS)
@fast
def test_universal_property_of_tensor_algebra(seed):
    """Лінійне f: V → M₂ продовжується до гомоморфізму T(V) → M₂."""
    rng = np.random.default_rng(seed)
    ms = rand(rng, 2, 2, 2)
    a, b = random_element(rng), random_element(rng)

    def ext(z):
        return T.extend_to_algebra(lambda i: ms[i], {w: float(c) for w, c in z.items()})

    assert np.allclose(ext(T.mul(a, b)), ext(a) @ ext(b))
    assert np.allclose(ext({(1,): 1}), ms[1])


@given(SEEDS)
@fast
def test_eq34_product_of_multilinear_functions(seed):
    rng = np.random.default_rng(seed)
    a, b, xs = rand(rng, 2, 2), rand(rng, 2, 2, 2), rand(rng, 5, 2)
    got = T.evaluate(T.multiply(a, 0, b, 0), xs)
    assert got == pytest.approx(T.evaluate(a, xs[:2]) * T.evaluate(b, xs[2:]))


# ── Сигнатура ──────────────────────────────────────────────────────────────────────────────


@given(SEEDS)
@fast
def test_signature_chen_and_reversal(seed):
    """Чен: S(XY) = S(X)S(Y); шлях назад — обернений елемент; зайві точки нічого не змінюють."""
    rng = np.random.default_rng(seed)
    pts = rng.normal(size=(6, 2))
    s = T.signature(pts, 3)
    joined = T.mul(T.signature(pts[:3], 3), T.signature(pts[2:], 3), 3)
    assert all(abs(c) < 1e-9 for c in T.add(s, joined, -1).values())
    one = T.add(T.mul(s, T.signature(pts[::-1], 3), 3), {(): 1}, -1)
    assert all(abs(c) < 1e-9 for c in one.values())
    fine = np.insert(pts, 1, 0.3 * pts[0] + 0.7 * pts[1], axis=0)
    assert all(abs(c) < 1e-9 for c in T.add(s, T.signature(fine, 3), -1).values())


def test_signature_second_level():
    """S_ij = ∫∫_{s<t} dx_i dx_j; S₁₂ + S₂₁ = Δ₁Δ₂; площа Леві одиничного квадрата = 1."""
    t = np.linspace(0, 1, 2001)
    pts = np.stack([t, t**2], 1)
    s = T.signature(pts, 2)
    assert s[0, 1] == pytest.approx(2 / 3, abs=1e-6)  # ∫ t·2t dt
    assert s[0, 1] + s[1, 0] == pytest.approx(1, abs=1e-9)
    square = np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]])
    assert T.levy_area(square) == pytest.approx(1)


# ── Вправи й задачі нотатки ────────────────────────────────────────────────────────────────


def test_ex_dimensions():
    assert np.zeros((3,) * 4).size == 81
    assert sum(2**p for p in range(6)) == 63


def test_task_same_matrix():
    a, c = np.array([[1.0, 2], [0, 3]]), np.array([[1.0, 1], [0, 1]])
    assert np.allclose(T.change_basis(a, 1, c), [[1, 0], [0, 3]])
    assert np.allclose(T.change_basis(a, 0, c), [[1, 3], [1, 6]])
    assert np.allclose(T.change_basis(a, 2, c), [[2, -1], [-3, 3]])


@given(SEEDS)
@fast
def test_task_invariant_tensors(seed):
    """δ не змінюється ніколи; тензор (0, 2) чи (2, 0) множиться на λ^{±2} при e' = λe."""
    rng = np.random.default_rng(seed)
    c = basis_change(rng, 3)
    assert np.allclose(T.change_basis(np.eye(3), 1, c), np.eye(3))
    b = rand(rng, 3, 3)
    assert np.allclose(T.change_basis(b, 0, 2 * np.eye(3)), 4 * b)
    assert np.allclose(T.change_basis(b, 2, 2 * np.eye(3)), b / 4)


def test_task_skew_metric():
    e = np.array([[1.0, 1], [0, 2]])  # стовпці — e₁ = (1, 0), e₂ = (1, 2)
    g = e.T @ e
    assert np.allclose(g, [[1, 1], [1, 5]])
    assert np.allclose(T.lower(np.array([3.0, -1]), 1, g), [2, -2])
    assert np.allclose(T.raise_index(np.array([1.0, 0]), 0, g), [1.25, -0.25])


def test_task_trace_form():
    c = T.structure_tensor(lambda a, b: np.array([a[0] * b[0] - a[1] * b[1], a @ b[::-1]]), 2)
    assert np.allclose(T.trace_form(c), np.diag([2, -2]))
    h = T.structure_tensor(T.quaternion_product, 4)
    assert np.allclose(T.trace_form(h), np.diag([4, -4, -4, -4]))
    assert np.allclose(np.einsum("kik->i", h), [4, 0, 0, 0])


def test_task_commutator_loop():
    """Контур e₁, e₂, −e₁, −e₂: 1 + (e₁⊗e₂ − e₂⊗e₁) + … ."""
    s = T.signature(np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]]), 2)
    assert {w: round(c, 12) for w, c in s.items() if abs(c) > 1e-12} == {
        (): 1,
        (0, 1): 1,
        (1, 0): -1,
    }


def test_task_contraction_order():
    dims = (10, 100, 5, 50)
    assert T.chain_cost(dims, (0, 0)) == 7500
    assert T.chain_cost(dims, (1, 0)) == 75000
