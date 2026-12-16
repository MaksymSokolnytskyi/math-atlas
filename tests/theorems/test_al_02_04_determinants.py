"""Вінберг, гл. 2 §4: визначники — площа й об'єм, перестановки (пропозиція 1, наслідок, приклади 3–4),
теореми 1–6, пропозиції 2–3, Вандермонд, розкладання, приклади 1–2, 5–8, задача 1 (LU), контрприклади."""

from __future__ import annotations

import itertools
from fractions import Fraction
from math import factorial

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import determinants as D
from mathkit.core import gauss as G
from mathkit.core import linear as L

small = st.integers(-4, 4)
PRIMES = st.sampled_from([2, 3, 5, 7])
FIELDS = st.one_of(st.none(), PRIMES)


def sq(n):
    return st.lists(st.lists(small, min_size=n, max_size=n), min_size=n, max_size=n)


any_sq = st.integers(1, 4).flatmap(sq)


# ── Площа, об'єм, приклади 1–2 ─────────────────────────────────────────────────


@settings(max_examples=100, deadline=None)
@given(st.lists(st.floats(-3, 3), min_size=9, max_size=9))
def test_area_volume_are_determinants(xs):
    a = np.array(xs).reshape(3, 3)
    assert np.cross([*a[0, :2].tolist(), 0], [*a[1, :2].tolist(), 0])[2] == pytest.approx(
        a[0, 0] * a[1, 1] - a[0, 1] * a[1, 0], abs=1e-9
    )
    triple = np.dot(np.cross(a[0], a[1]), a[2])
    assert triple == pytest.approx(np.linalg.det(a), abs=1e-8)


def test_examples_1_2():
    t = 0.7
    assert np.linalg.det([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]]) == pytest.approx(1)
    assert D.det_leibniz([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == 0


# ── Перестановки ────────────────────────────────────────────────────────────────


def test_example3_parities_n3():
    even = {p for p in itertools.permutations((1, 2, 3)) if D.sign(p) == 1}
    assert even == {(1, 2, 3), (2, 3, 1), (3, 1, 2)}


@pytest.mark.parametrize("n", range(1, 9))
def test_example4_reversal_sign(n):
    rev = tuple(range(n, 0, -1))
    assert D.inversions(rev) == n * (n - 1) // 2
    assert D.sign(rev) == (-1) ** (n * (n - 1) // 2) == (-1) ** (n // 2)


@settings(max_examples=200, deadline=None)
@given(st.permutations(range(6)), st.integers(0, 5), st.integers(0, 5))
def test_prop1_transposition_flips_sign(perm, i, j):
    if i != j:
        assert D.sign(D.transpose_entries(perm, i, j)) == -D.sign(perm)
    assert D.sign(perm) == D.sign_by_cycles(perm)


@pytest.mark.parametrize("n", range(2, 7))
def test_corollary_even_equals_odd(n):
    signs = [D.sign(p) for p in itertools.permutations(range(n))]
    assert signs.count(1) == signs.count(-1) == factorial(n) // 2


# ── Теорема 1 ───────────────────────────────────────────────────────────────────


@settings(max_examples=100, deadline=None)
@given(
    st.integers(2, 4).flatmap(
        lambda n: st.tuples(
            sq(n), st.lists(small, min_size=n, max_size=n), st.lists(small, min_size=n, max_size=n)
        )
    ),
    small,
    FIELDS,
)
def test_theorem1_multilinear_skew(data, c, p):
    a, u, v = data
    n = len(a)

    def with_row(row):
        return [row if k == 0 else a[k] for k in range(n)]

    lhs = D.det_leibniz(with_row([x + c * y for x, y in zip(u, v, strict=True)]), p)
    rhs = G._norm(D.det_leibniz(with_row(u), p) + c * D.det_leibniz(with_row(v), p), p)
    assert lhs == rhs
    swapped = [a[1], a[0], *a[2:]]
    assert D.det_leibniz(swapped, p) == G._norm(-D.det_leibniz(a, p), p)
    equal = [a[0], a[0], *a[2:]]
    assert D.det_leibniz(equal, p) == 0


@settings(max_examples=60, deadline=None)
@given(st.integers(1, 4).flatmap(lambda n: st.tuples(sq(n), sq(n))))
def test_theorem1_uniqueness(am):
    # f(A) = det(A M) — кососиметрична полілінійна за рядками A; теорема 1: f(A) = f(E) det A
    a, m = am
    f_a = D.det_leibniz(G.matmul(G.as_field(a), G.as_field(m)))
    f_e = D.det_leibniz(m)
    assert f_a == f_e * D.det_leibniz(a)


def test_remark1_char2_skew_but_not_alternating():
    # f(a, b) = a₁b₁ над 𝔽₂: f(b, a) = f(a, b) = −f(a, b), тобто «кососиметрична», але f(e₁, e₁) = 1 ≠ 0
    def f(a, b):
        return (a[0] * b[0]) % 2

    vs = list(itertools.product(range(2), repeat=2))
    assert all(f(b, a) == (-f(a, b)) % 2 for a in vs for b in vs)
    assert f((1, 0), (1, 0)) == 1
    # над ℚ та сама f не кососиметрична
    assert (1 * 1) != -(1 * 1)


# ── Пропозиції 2–3, теорема 2 ───────────────────────────────────────────────────


@settings(max_examples=150, deadline=None)
@given(any_sq, FIELDS)
def test_gauss_equals_leibniz(a, p):
    assert D.det_gauss(a, p) == D.det_leibniz(a, p)


@settings(max_examples=100, deadline=None)
@given(st.integers(1, 5).flatmap(sq))
def test_prop3_triangular(a):
    n = len(a)
    t = [[a[i][j] if j >= i else 0 for j in range(n)] for i in range(n)]
    assert D.det_leibniz(t) == np.prod([a[i][i] for i in range(n)])


@settings(max_examples=150, deadline=None)
@given(any_sq, FIELDS)
def test_theorem2_nondegenerate_iff_det(a, p):
    assert (D.det_gauss(a, p) != 0) == G.is_nondegenerate(a, p)


# ── Теореми 3–6 ─────────────────────────────────────────────────────────────────


@settings(max_examples=150, deadline=None)
@given(any_sq, FIELDS)
def test_theorem3_transpose(a, p):
    assert D.det_leibniz(G.transpose(a), p) == D.det_leibniz(a, p)


@settings(max_examples=80, deadline=None)
@given(
    st.tuples(st.integers(1, 3), st.integers(1, 3)).flatmap(
        lambda km: st.tuples(
            sq(km[0]),
            st.lists(
                st.lists(small, min_size=km[1], max_size=km[1]), min_size=km[0], max_size=km[0]
            ),
            sq(km[1]),
        )
    )
)
def test_theorem4_block(bdc):
    b, d, c = bdc
    assert D.det_gauss(D.block_upper(b, d, c)) == D.det_gauss(b) * D.det_gauss(c)


@settings(max_examples=60, deadline=None)
@given(st.lists(st.integers(-6, 6), min_size=1, max_size=6))
def test_example5_vandermonde(xs):
    assert D.det_gauss(D.vandermonde(xs)) == D.vandermonde_product(xs)


@settings(max_examples=100, deadline=None)
@given(st.integers(1, 4).flatmap(lambda n: st.tuples(sq(n), st.integers(0, n - 1))), FIELDS)
def test_theorem5_laplace(ai, p):
    a, i = ai
    d = D.det_leibniz(a, p)
    assert D.det_laplace(a, row=i, p=p) == d
    assert D.det_laplace(a, row=None, col=i, p=p) == d


def test_lemma2_and_example6():
    a = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    terms = [a[1][j] * D.cofactor(a, 1, j) for j in range(3)]
    assert terms == [-4 * -6, 5 * -12, -6 * -6]
    assert sum(terms) == 0


@pytest.mark.parametrize("n", range(1, 10))
def test_example7_tridiagonal(n):
    assert D.det_gauss(D.tridiagonal(n)) == n + 1


@settings(max_examples=150, deadline=None)
@given(st.integers(1, 4).flatmap(lambda n: st.tuples(sq(n), sq(n))), FIELDS)
def test_theorem6_multiplicative(ab, p):
    a, b = ab
    prod_ab = G.matmul(G.as_field(a, p), G.as_field(b, p), p)
    assert D.det_gauss(prod_ab, p) == G._norm(D.det_gauss(a, p) * D.det_gauss(b, p), p)


def test_commutativity_needed():
    # «ad − bc» з кватерніонами: рядки однакові, а «визначник» 2k ≠ 0 — теорема 1 спирається на ab = ba
    i, j, k = (np.eye(4)[t] for t in (1, 2, 3))
    assert np.allclose(D.naive_det2([[i, j], [i, j]], L.quat_mul), 2 * k)


# ── Приклад 8 і задача 1 ────────────────────────────────────────────────────────


@settings(max_examples=100, deadline=None)
@given(st.lists(st.floats(-2, 2), min_size=9, max_size=9))
def test_example8_volume(xs):
    a = np.array(xs).reshape(3, 3)
    lengths = np.linalg.norm(a, axis=1)
    if lengths.min() < 1e-2:
        return
    u = a / lengths[:, None]
    ang = [
        np.arccos(np.clip(u[1] @ u[2], -1, 1)),
        np.arccos(np.clip(u[2] @ u[0], -1, 1)),
        np.arccos(np.clip(u[0] @ u[1], -1, 1)),
    ]
    v = D.volume_from_angles(*lengths, *ang)
    assert v == pytest.approx(abs(np.linalg.det(a)), abs=1e-6)
    assert D.gram_volume(a) == pytest.approx(abs(np.linalg.det(a)), abs=1e-6)


def test_gram_volume_k_dim():
    # площа паралелограма в ℝ³: |a × b|
    a = np.array([[1.0, 2, 0], [0, 1, 3]])
    assert D.gram_volume(a) == pytest.approx(np.linalg.norm(np.cross(a[0], a[1])))


@settings(max_examples=150, deadline=None)
@given(st.integers(1, 4).flatmap(sq))
def test_problem1_lu(a):
    n = len(a)
    minors = D.leading_minors(a)
    res = D.lu_no_pivot(a)
    if all(m != 0 for m in minors[:-1]):
        assert res is not None
        u, b = res
        assert G.matmul(u, b) == G.as_field(a)
        assert all(u[i][i] == 1 and all(u[i][j] == 0 for j in range(i + 1, n)) for i in range(n))
        assert all(b[i][j] == 0 for i in range(n) for j in range(i))
        # кутові мінори A = добутки діагоналі B
        acc = Fraction(1)
        for k in range(n):
            acc *= b[k][k]
            assert minors[k] == acc


def test_problem1_needs_minors():
    assert D.lu_no_pivot([[0, 1], [1, 0]]) is None  # перший кутовий мінор 0


def test_leibniz_vs_gauss_cost():
    assert D.leibniz_cost(10) > 3 * 10**7
    assert G.gauss_flops(10) < 400


@settings(max_examples=60, deadline=None)
@given(st.integers(1, 6), small, small)
def test_problem2_constant_offdiag(n, x, a):
    assert D.det_gauss(D.constant_offdiag(n, x, a)) == D.constant_offdiag_det(n, x, a)


@settings(max_examples=100, deadline=None)
@given(st.integers(3, 9), st.integers(0, 10**6))
def test_problem3_shoelace(n, seed):
    rng = np.random.default_rng(seed)
    t = np.sort(rng.uniform(0, 2 * np.pi, n))
    r = rng.uniform(0.5, 2, n)
    poly = np.c_[r * np.cos(t), r * np.sin(t)] + rng.normal(size=2)
    # зірковий відносно центру многокутник: площа = сума трикутників з вершиною в центрі
    centre = poly[0] - r[0] * np.array([np.cos(t[0]), np.sin(t[0])])
    tri = sum(
        0.5 * np.linalg.det(np.array([poly[i] - centre, poly[(i + 1) % n] - centre]))
        for i in range(n)
    )
    assert D.shoelace(poly) == pytest.approx(tri)
    assert D.shoelace(poly[::-1]) == pytest.approx(-tri)
    a = rng.normal(size=(2, 2))
    assert D.shoelace(poly @ a.T) == pytest.approx(np.linalg.det(a) * tri)
