"""Вінберг, гл. 2 §3: ранг матриці — пропозиції 1–3, теореми 1–7 (Кронекер — Капеллі, n − rk A,
ранг рядків = ранг стовпців, ранг добутку, оборотність), приклад 1, зауваження 2, задачі 1–3."""

from __future__ import annotations

import itertools
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import bases as B
from mathkit.core import gauss as G

small = st.integers(-4, 4)
PRIMES = st.sampled_from([2, 3, 5])
FIELDS = st.one_of(st.none(), PRIMES)


def mat(m, n):
    return st.lists(st.lists(small, min_size=n, max_size=n), min_size=m, max_size=m)


any_mat = st.tuples(st.integers(1, 5), st.integers(1, 5)).flatmap(lambda d: mat(*d))


def low_rank_mat():
    """Добуток m×r на r×n — матриця рангу ≤ r (щоб ранг частіше був неповним)."""
    return st.tuples(st.integers(1, 5), st.integers(1, 5), st.integers(1, 3)).flatmap(
        lambda d: st.tuples(mat(d[0], d[2]), mat(d[2], d[1]))
    )


def _mul(a, b):
    return [
        [sum(x * y for x, y in zip(row, col, strict=True)) for col in zip(*b, strict=True)]
        for row in a
    ]


# ── Пропозиція 1: ранг не залежить від способу зведення ────────────────────────


@settings(max_examples=150, deadline=None)
@given(any_mat, FIELDS, st.data())
def test_prop1_rank_invariant(a, p, data):
    r = G.rank(a, p)
    m = G.as_field(a, p)
    for _ in range(data.draw(st.integers(0, 6))):  # випадкові елементарні перетворення
        i = data.draw(st.integers(0, len(a) - 1))
        j = data.draw(st.integers(0, len(a) - 1))
        if i != j:
            m = G.apply_op(m, ("add", i, j, data.draw(small)), p)
        m = G.apply_op(m, ("swap", i, j), p)
    assert G.rank(m, p) == r
    assert r == B.rank([tuple(row) for row in a], p)  # ранг матриці = ранг системи рядків
    if p is None:
        assert r == np.linalg.matrix_rank(np.array(a, float))


# ── Теореми 1–3 ─────────────────────────────────────────────────────────────────


@settings(max_examples=150, deadline=None)
@given(
    st.tuples(st.integers(1, 3), st.integers(1, 3)).flatmap(
        lambda d: st.tuples(mat(*d), st.lists(small, min_size=d[0], max_size=d[0]))
    ),
    PRIMES,
)
def test_theorems1_2_kronecker_capelli(ab, p):
    a, b = ab
    ext = [[*row, bi] for row, bi in zip(a, b, strict=True)]
    sols = G.brute_force_solutions(a, b, p)
    rk, rk_ext = G.rank(a, p), G.rank(ext, p)
    assert (len(sols) > 0) == (rk == rk_ext)  # теорема 1
    if sols:
        assert (len(sols) == 1) == (rk == len(a[0]))  # теорема 2


@settings(max_examples=150, deadline=None)
@given(low_rank_mat(), FIELDS)
def test_theorem3_fundamental_system(ab, p):
    a = _mul(*ab)
    n = len(a[0])
    fss = G.null_space(a, p)
    assert len(fss) == n - G.rank(a, p)
    if fss:
        assert B.is_independent([tuple(v) for v in fss], p)
        for v in fss:
            assert not any(G.residual(a, v, [0] * len(a), p))


# ── Пропозиції 2–3 і теорема 4 ─────────────────────────────────────────────────


@settings(max_examples=150, deadline=None)
@given(low_rank_mat(), FIELDS)
def test_prop2_column_dependencies_survive_row_ops(ab, p):
    a = _mul(*ab)
    e = G.row_echelon(a, p)
    for lam in G.null_space(a, p):  # залежність стовпців A ...
        assert not any(G.residual(e.matrix, lam, [0] * len(a), p))  # ... є залежністю стовпців R


def test_row_dependencies_do_not_survive():
    a = [[1, 0], [2, 0], [0, 1]]
    # рядки 1 і 2 пропорційні; після перестановки 2 ↔ 3 пропорційні вже рядки 1 і 3
    m = G.apply_op(G.as_field(a), ("swap", 1, 2))
    assert not B.is_independent([a[0], a[1]]) and B.is_independent([m[0], m[1]])


@settings(max_examples=200, deadline=None)
@given(low_rank_mat(), FIELDS)
def test_theorem4_row_rank_equals_column_rank(ab, p):
    a = _mul(*ab)
    assert G.rank(a, p) == G.rank(G.transpose(a), p)
    cols = G.transpose(a)
    basis = G.column_basis(a, p)
    chosen = [tuple(cols[j]) for j in basis]
    assert B.is_independent(chosen, p)
    assert all(B.express(c, chosen, p) is not None for c in cols)  # максимальна система стовпців


# ── Теорема 5 і задача 1 ────────────────────────────────────────────────────────


@settings(max_examples=150, deadline=None)
@given(
    st.tuples(st.integers(1, 4), st.integers(1, 4), st.integers(1, 4)).flatmap(
        lambda d: st.tuples(mat(d[0], d[1]), mat(d[1], d[2]))
    ),
    FIELDS,
)
def test_theorem5_rank_of_product(ab, p):
    a, b = ab
    c = G.matmul(G.as_field(a, p), G.as_field(b, p), p)
    ra, rb, rc = G.rank(a, p), G.rank(b, p), G.rank(c, p)
    assert rc <= min(ra, rb)
    assert rc >= ra + rb - len(b)  # нерівність Сильвестра (не з книги)


@settings(max_examples=150, deadline=None)
@given(
    st.tuples(st.integers(1, 4), st.integers(1, 4)).flatmap(lambda d: st.tuples(mat(*d), mat(*d))),
    FIELDS,
)
def test_problem1_rank_of_sum(ab, p):
    a, b = ab
    s = [[x + y for x, y in zip(r1, r2, strict=True)] for r1, r2 in zip(a, b, strict=True)]
    assert G.rank(s, p) <= G.rank(a, p) + G.rank(b, p)


def test_problem1_equality_and_strict():
    e11 = [[1, 0], [0, 0]]
    e22 = [[0, 0], [0, 1]]
    assert G.rank([[1, 0], [0, 1]]) == G.rank(e11) + G.rank(e22)  # рівність
    assert G.rank([[0, 0], [0, 0]]) < G.rank(e11) + G.rank([[-1, 0], [0, 0]])  # A + (−A)


# ── Теореми 6–7, приклад 1, зауваження 2 ───────────────────────────────────────


def test_example1_inverse():
    assert G.inverse([[1, 2], [3, 5]]) == [[-5, 2], [3, -1]]


@settings(max_examples=200, deadline=None)
@given(st.integers(1, 4).flatmap(lambda n: mat(n, n)), FIELDS)
def test_theorems6_7(a, p):
    n = len(a)
    inv = G.inverse(a, p)
    nondeg = G.is_nondegenerate(a, p)
    assert (inv is not None) == nondeg
    eye = [[G._norm(int(i == j), p) for j in range(n)] for i in range(n)]
    if inv is not None:
        af = G.as_field(a, p)
        assert G.matmul(af, inv, p) == eye == G.matmul(inv, af, p)
        # теорема 6: квадратна система визначена
        assert G.solve(a, [1] * n, p).case == "unique"
    else:
        # зауваження 2: ні AX = E, ні YA = E не мають розв'язку (перший стовпець, що не виходить)
        bad_right = any(
            G.solve(a, [row[k] for row in eye], p).case == "inconsistent" for k in range(n)
        )
        bad_left = any(
            G.solve(G.transpose(a), [row[k] for row in eye], p).case == "inconsistent"
            for k in range(n)
        )
        assert bad_right and bad_left


def test_over_integers_not_enough():
    # над ℤ (не поле) det = 2 ≠ 0, ранг повний, але оберненої з цілими елементами немає
    inv = G.inverse([[1, 1], [1, -1]])
    assert inv is not None and any(x.denominator != 1 for row in inv for x in row)


# ── Чисельний ранг ──────────────────────────────────────────────────────────────


def test_numerical_rank_is_unstable():
    rng = np.random.default_rng(0)
    a = rng.normal(size=(6, 2)) @ rng.normal(size=(2, 6))
    assert np.linalg.matrix_rank(a) == 2
    noisy = a + 1e-12 * rng.normal(size=a.shape)
    assert np.linalg.matrix_rank(noisy, tol=0) == 6  # «точний» ранг стрибає до повного
    assert G.numerical_rank(noisy, rtol=1e-9) == 2
    hilbert = np.array([[1 / (i + j + 1) for j in range(12)] for i in range(12)])
    assert G.rank([[Fraction(1, i + j + 1) for j in range(12)] for i in range(12)]) == 12
    assert G.numerical_rank(hilbert, rtol=1e-10) < 12


def test_eckart_young():
    rng = np.random.default_rng(1)
    a = rng.normal(size=(8, 6))
    s = np.linalg.svd(a, compute_uv=False)
    for k in range(1, 6):
        err = np.linalg.norm(a - G.best_rank_k(a, k), 2)
        assert err == pytest.approx(s[k])
        other = rng.normal(size=(8, k)) @ rng.normal(size=(k, 6))
        assert np.linalg.norm(a - other, 2) >= err


# ── Задачі 2–3 ──────────────────────────────────────────────────────────────────


def test_problem2_rank_with_parameter():
    def a(lam):
        return [[1, 1, lam], [1, lam, 1], [lam, 1, 1]]

    assert G.rank(a(1)) == 1
    assert G.rank(a(-2)) == 2
    for lam in (0, 2, Fraction(1, 2), -1, 5):
        assert G.rank(a(lam)) == 3


@pytest.mark.parametrize("d", range(6))
def test_problem3_hankel_rank(d):
    n = 8
    coeffs = [Fraction(k + 1) for k in range(d + 1)]  # f(t) = Σ c_k t^k, deg f = d

    def f(t):
        return sum(c * t**k for k, c in enumerate(coeffs))

    h = [[f(i + j) for j in range(n)] for i in range(n)]
    assert G.rank(h) == min(d + 1, n)
    # f(i·j) для f = t^d — ранг 1
    assert G.rank([[Fraction(i * j) ** d for j in range(1, n)] for i in range(1, n)]) == 1


def test_rank_one_is_outer_product():
    for u, v in itertools.product([(1, 2, 3), (0, 1, -1)], [(2, 0), (1, 1)]):
        assert G.rank([[ui * vj for vj in v] for ui in u]) == 1
