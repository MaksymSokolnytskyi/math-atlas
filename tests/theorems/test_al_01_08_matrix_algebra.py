"""Вінберг, гл. 1 §8: алгебра матриць — добуток, (9)–(12), «негативні» властивості, задачі 1–4."""

from __future__ import annotations

import itertools
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import linear as L

small = st.integers(-6, 6)


def mat(m, n):
    return st.lists(st.lists(small, min_size=n, max_size=n), min_size=m, max_size=m)


# ── Означення і приклади 1–2 ───────────────────────────────────────────────────


def test_example1():
    a = [[1, 0, 2], [0, -1, 3]]
    b = [[2, -1], [0, 5], [1, 1]]
    assert L.matmul(a, b) == [[4, 1], [3, -2]]


def test_size_mismatch():
    with pytest.raises(ValueError):
        L.matmul([[1, 2]], [[1, 2]])


@settings(max_examples=100, deadline=None)
@given(st.floats(-6, 6), st.floats(-6, 6))
def test_example2_rotations(a, b):
    assert np.allclose(L.rotation(a) @ L.rotation(b), L.rotation(a + b))


@settings(max_examples=100, deadline=None)
@given(mat(2, 3), mat(3, 2))
def test_substitution_motivation(a, b):
    """y = Ax, x = Bz ⇒ y = (AB)z: формула добутку — це підстановка."""
    assert L.substitution(a, b) == L.matmul(a, b)


# ── (9)–(12) ────────────────────────────────────────────────────────────────────


@settings(max_examples=150, deadline=None)
@given(mat(2, 3), mat(3, 4), mat(4, 2))
def test_associativity_9(a, b, c):
    assert L.matmul(L.matmul(a, b), c) == L.matmul(a, L.matmul(b, c))


@settings(max_examples=150, deadline=None)
@given(mat(2, 3), mat(3, 2), mat(3, 2), small)
def test_distributivity_11_12(a, b, c, lam):
    bc = [[x + y for x, y in zip(r, s, strict=True)] for r, s in zip(b, c, strict=True)]
    ab, ac = L.matmul(a, b), L.matmul(a, c)
    assert L.matmul(a, bc) == [
        [x + y for x, y in zip(r, s, strict=True)] for r, s in zip(ab, ac, strict=True)
    ]
    lam_a = [[lam * x for x in r] for r in a]
    lam_b = [[lam * x for x in r] for r in b]
    assert L.matmul(lam_a, b) == L.matmul(a, lam_b) == [[lam * x for x in r] for r in ab]


@settings(max_examples=100, deadline=None)
@given(mat(3, 4))
def test_identity_10(a):
    assert L.matmul(a, L.identity(4)) == a and L.matmul(L.identity(3), a) == a


@settings(max_examples=100, deadline=None)
@given(mat(3, 3), st.tuples(small, small, small))
def test_diagonal_scaling(b, d):
    left = L.matmul(L.diag(*d), b)
    right = L.matmul(b, L.diag(*d))
    assert left == [[d[i] * x for x in b[i]] for i in range(3)]  # рядки
    assert right == [[b[i][j] * d[j] for j in range(3)] for i in range(3)]  # стовпці


@settings(max_examples=150, deadline=None)
@given(mat(2, 3), mat(3, 4))
def test_transpose_of_product(a, b):
    assert L.transpose(L.matmul(a, b)) == L.matmul(L.transpose(b), L.transpose(a))


def test_matrices_over_zn():
    """Зауваження 8.1: усе те саме над кільцем ℤₙ."""
    rng = np.random.default_rng(0)
    for _ in range(30):
        a, b, c = (rng.integers(0, 6, (3, 3)).tolist() for _ in range(3))
        lhs = L.matmul(L.matmul(a, b, 6), c, 6)
        rhs = L.matmul(a, L.matmul(b, c, 6), 6)
        assert lhs == rhs


# ── «Негативні» властивості Lₙ(K), n ≥ 2 ───────────────────────────────────────


def test_negative_properties():
    e11, e12 = L.unit(2, 0, 0), L.unit(2, 0, 1)
    assert L.matmul(e11, e12) == e12 and L.matmul(e12, e11) == [[0, 0], [0, 0]]  # 1), 2)
    assert L.matmul(e12, e12) == [[0, 0], [0, 0]]  # нільпотент
    for m in (e11, e12):  # 3): не оборотні — детермінант нуль
        assert np.linalg.matrix_rank(np.array(m)) < 2


# ── Задачі 1–4 ─────────────────────────────────────────────────────────────────


@pytest.mark.parametrize("n", [2, 3, 4])
def test_problem1_matrix_units(n):
    for i, j, k, m in itertools.product(range(n), repeat=4):
        prod = L.matmul(L.unit(n, i, j), L.unit(n, k, m))
        expected = L.unit(n, i, m) if j == k else [[0] * n for _ in range(n)]
        assert prod == expected
    rng = np.random.default_rng(n)
    a = rng.integers(-5, 6, (n, n))
    assert np.array_equal(
        sum(a[i, j] * np.array(L.unit(n, i, j)) for i in range(n) for j in range(n)), a
    )


@pytest.mark.parametrize("n", [2, 3, 4])
def test_problem2_center_is_scalar(n):
    units = [np.array(L.unit(n, i, j), float) for i in range(n) for j in range(n)]
    assert L.commutant_dim(units) == 1  # лише λE
    d = np.diag(np.arange(1.0, n + 1))
    assert L.commutant_dim([d]) == n  # з діагональною з різними елементами — лише діагональні


@settings(max_examples=150, deadline=None)
@given(small, small, small, small)
def test_problem3_complex_matrices(a, b, c, d):
    z, w = complex(a, b), complex(c, d)
    assert np.allclose(L.complex_as_matrix(z) @ L.complex_as_matrix(w), L.complex_as_matrix(z * w))
    assert np.allclose(L.complex_as_matrix(z) + L.complex_as_matrix(w), L.complex_as_matrix(z + w))


@settings(max_examples=150, deadline=None)
@given(st.tuples(small, small, small, small), st.tuples(small, small, small, small))
def test_problem4_quaternion_matrices(p, q):
    pq = L.quat_mul(np.array(p, float), np.array(q, float))
    assert np.allclose(L.quat_as_matrix(p) @ L.quat_as_matrix(q), L.quat_as_matrix(pq))
    det = np.linalg.det(L.quat_as_matrix(p)).real
    assert det == pytest.approx(sum(x * x for x in p))  # det = |q|²


# ── Задачі нотатки і застосування ─────────────────────────────────────────────


def test_problem_fibonacci_power():
    f = [[1, 1], [1, 0]]
    p = L.identity(2)
    for _ in range(30):
        p = L.matmul(p, f)
    assert p == [[1346269, 832040], [832040, 514229]]  # F₃₁, F₃₀, F₂₉


def test_problem_nilpotent_upper():
    n = [[0, 1, 2], [0, 0, 3], [0, 0, 0]]
    n2 = L.matmul(n, n)
    assert n2 == [[0, 0, 3], [0, 0, 0], [0, 0, 0]] and L.matmul(n2, n) == [[0] * 3] * 3


def test_problem_chain_order():
    dims = (10, 1000, 10, 1000)
    assert L.chain_cost(dims, "(AB)C") == 10 * 1000 * 10 + 10 * 10 * 1000 == 200_000
    assert L.chain_cost(dims, "A(BC)") == 1000 * 10 * 1000 + 10 * 1000 * 1000 == 20_000_000
    # вектор праворуч: A(Bx) у n разів дешевше за (AB)x
    assert L.chain_cost((1000, 1000, 1000, 1), "A(BC)") * 500 < L.chain_cost(
        (1000, 1000, 1000, 1), "(AB)C"
    )


def test_problem_inverse_2x2():
    a = [[Fraction(2), Fraction(1)], [Fraction(5), Fraction(3)]]
    inv = [[Fraction(3), Fraction(-1)], [Fraction(-5), Fraction(2)]]  # det = 1
    assert L.matmul(a, inv) == L.identity(2) == L.matmul(inv, a)
