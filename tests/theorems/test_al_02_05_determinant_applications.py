"""Вінберг, гл. 2 §5: формули Крамера (теорема 1, задачі 1–2), обернена через алгебраїчні доповнення
(теорема 2, приклад 1, задача 3), ранг через мінори (теорема 3, задачі 4–5)."""

from __future__ import annotations

import itertools
from fractions import Fraction

import numpy as np
from hypothesis import assume, given, settings
from hypothesis import strategies as st

from mathkit.core import determinants as D
from mathkit.core import gauss as G

small = st.integers(-4, 4)
FIELDS = st.one_of(st.none(), st.sampled_from([2, 3, 5, 7]))


def mat(m, n):
    return st.lists(st.lists(small, min_size=n, max_size=n), min_size=m, max_size=m)


def sq(n):
    return mat(n, n)


@settings(max_examples=150, deadline=None)
@given(
    st.integers(1, 4).flatmap(lambda n: st.tuples(sq(n), st.lists(small, min_size=n, max_size=n))),
    FIELDS,
)
def test_theorem1_cramer(ab, p):
    a, b = ab
    x = D.cramer(a, b, p)
    if D.det_gauss(a, p) == 0:
        assert x is None
        return
    assert G.matmul(G.as_field(a, p), [[xi] for xi in x], p) == [[v] for v in G.as_field([b], p)[0]]
    sol = G.solve(a, b, p)
    assert sol.case == "unique" and list(sol.particular) == x


@settings(max_examples=150, deadline=None)
@given(
    st.integers(2, 4).flatmap(lambda n: st.tuples(sq(n), st.lists(small, min_size=n, max_size=n)))
)
def test_problem1_det_zero_some_ai_nonzero_inconsistent(ab):
    a, b = ab
    assume(D.det_gauss(a) == 0)
    if any(D.det_gauss(D.replace_column(a, i, b)) != 0 for i in range(len(a))):
        assert G.solve(a, b).case == "inconsistent"


def test_problem2_both_cases():
    # три паралельні (або збіжні) площини: det A = det A₁ = det A₂ = det A₃ = 0
    a = [[1, 1, 1], [1, 1, 1], [1, 1, 1]]
    for b, case in (([1, 2, 3], "inconsistent"), ([1, 1, 1], "general")):
        assert D.det_gauss(a) == 0
        assert all(D.det_gauss(D.replace_column(a, i, b)) == 0 for i in range(3))
        assert G.solve(a, b).case == case


@settings(max_examples=150, deadline=None)
@given(st.integers(1, 4).flatmap(sq), FIELDS)
def test_theorem2_adjugate(a, p):
    n = len(a)
    adj = D.adjugate(a, p)
    d = D.det_gauss(a, p)
    eye = [[G._norm(d if i == j else 0, p) for j in range(n)] for i in range(n)]
    assert G.matmul(G.as_field(a, p), G.as_field(adj, p), p) == eye
    assert G.matmul(G.as_field(adj, p), G.as_field(a, p), p) == eye
    assert D.inverse_adjugate(a, p) == G.inverse(a, p)


def test_example1_two_by_two():
    a, b, c, d = 3, 7, 2, 5
    assert D.inverse_adjugate([[a, b], [c, d]]) == [
        [Fraction(d, a * d - b * c), Fraction(-b, a * d - b * c)],
        [Fraction(-c, a * d - b * c), Fraction(a, a * d - b * c)],
    ]


@settings(max_examples=150, deadline=None)
@given(st.integers(1, 4).flatmap(sq))
def test_problem3_integer_inverse(a):
    inv = D.inverse_adjugate(a)
    if inv is None:
        return
    integral = all(x.denominator == 1 for row in inv for x in row)
    assert integral == (abs(D.det_gauss(a)) == 1)


@settings(max_examples=120, deadline=None)
@given(st.tuples(st.integers(1, 4), st.integers(1, 4)).flatmap(lambda mn: mat(*mn)))
def test_theorem3_minor_rank(a):
    assert D.minor_rank(a) == G.rank(a)


@settings(max_examples=120, deadline=None)
@given(st.tuples(st.integers(1, 5), st.integers(1, 5)).flatmap(lambda mn: mat(*mn)))
def test_problem4_bordering(a):
    r, chain = D.bordering_rank(a)
    assert r == G.rank(a)
    assert all(len(rows) == len(cols) == k + 1 for k, (rows, cols) in enumerate(chain))


@settings(max_examples=120, deadline=None)
@given(st.tuples(st.integers(1, 4), st.integers(1, 4)).flatmap(lambda mn: mat(*mn)))
def test_problem5_independent_rows_cols_minor(a):
    r = G.rank(a)
    m, n = len(a), len(a[0])
    for rows in itertools.combinations(range(m), r):
        if G.rank([a[i] for i in rows]) < r:
            continue
        for cols in itertools.combinations(range(n), r):
            if G.rank([[a[i][j] for j in cols] for i in range(m)]) < r:
                continue
            assert D.det_gauss([[a[i][j] for j in cols] for i in rows]) != 0


def test_problem5_needs_both():
    # незалежні рядки, але залежні стовпці підматриці — мінор нульовий
    a = [[1, 1, 0], [0, 0, 1]]
    assert D.det_gauss([[a[0][0], a[0][1]], [a[1][0], a[1][1]]]) == 0


def test_cramer_float_instability():
    # Крамер у float: n + 1 визначник замість одного розкладу; на матриці Гільберта
    # обидва дають наближення, але нев'язка Гаусса не гірша
    n = 8
    h = np.array([[1.0 / (i + j + 1) for j in range(n)] for i in range(n)])
    x = np.ones(n)
    b = h @ x
    d = np.linalg.det(h)
    xc = np.array([np.linalg.det(np.where(np.arange(n) == i, b[:, None], h)) / d for i in range(n)])
    xg = np.linalg.solve(h, b)
    assert np.linalg.norm(h @ xg - b) <= 10 * np.linalg.norm(h @ xc - b) + 1e-15
    assert np.linalg.norm(xc - x) < 1e-2
