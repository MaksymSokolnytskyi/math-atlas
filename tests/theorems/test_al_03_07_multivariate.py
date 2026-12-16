"""Вінберг, гл. 3 §7: однорідні компоненти, (11)–(12), представлення (13), пропозиція 1,
теорема 1 і наслідок, зауваження 2, лексикографічний порядок (пропозиції 2–3, приклад 1);
задачі: розмірність однорідних (задача 1), базис функцій над 𝔽_q (задача 2), Шварц — Зіппель."""

from __future__ import annotations

import itertools
import math
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import mvpoly as M

N = 3
mono = st.tuples(*[st.integers(0, 3)] * N)
poly = st.lists(st.tuples(st.integers(-4, 4), mono), min_size=1, max_size=6).map(M.mv)
nonzero = poly.filter(bool)
point = st.tuples(*[st.integers(-5, 5)] * N)


@settings(max_examples=200, deadline=None)
@given(poly)
def test_homogeneous_components_sum_back(f):
    comps = M.homogeneous_components(f)
    total: dict = {}
    for d, h in comps.items():
        assert M.is_homogeneous(h) and M.total_degree(h) == d
        total = M.mv_add(total, h)
    assert total == f


@settings(max_examples=200, deadline=None)
@given(poly, poly)
def test_eq11_degree_of_sum(f, g):
    s = M.mv_add(f, g)
    if s:
        assert M.total_degree(s) <= max(M.total_degree(f), M.total_degree(g))


@settings(max_examples=200, deadline=None)
@given(nonzero, nonzero)
def test_eq12_degree_of_product_and_proposition1(f, g):
    h = M.mv_mul(f, g)
    assert h  # пропозиція 1: немає дільників нуля
    assert M.total_degree(h) == M.total_degree(f) + M.total_degree(g)
    # старші однорідні компоненти перемножуються
    df, dg = M.total_degree(f), M.total_degree(g)
    top = M.homogeneous_components(h)[df + dg]
    assert top == M.mv_mul(M.homogeneous_components(f)[df], M.homogeneous_components(g)[dg])


def test_zero_divisors_mod_composite():
    # над ℤ₆ (не поле) дільники нуля є: (2x)(3y) = 0
    assert M.mv_mul({(1, 0): 2}, {(0, 1): 3}, 6) == {}


@settings(max_examples=150, deadline=None)
@given(poly, point)
def test_eq13_poly_in_first_variable(f, x):
    parts = M.as_poly_in_first(f)
    val = sum(M.mv_eval(fk, x[1:]) * x[0] ** k for k, fk in enumerate(parts))
    assert val == M.mv_eval(f, x)


@settings(max_examples=100, deadline=None)
@given(nonzero)
def test_theorem1_nonzero_poly_nonzero_function(f):
    # над ℚ (нескінченне поле): на сітці {0..d}ⁿ, d = max степінь за змінною, є ненуль
    d = max(M.degree_in(f, i) for i in range(N))
    grid = itertools.product(range(d + 1), repeat=N)
    assert any(M.mv_eval(f, x) != 0 for x in grid)


def test_corollary_identity_off_hypersurface():
    # (x² − y²)/(x − y) = x + y там, де x ≠ y ⇒ (x² − y²) = (x + y)(x − y) скрізь
    n = 2
    x, y = M.var(0, n), M.var(1, n)
    h = M.mv_sub(x, y)
    f = M.mv_sub(M.mv_mul(x, x), M.mv_mul(y, y))
    g = M.mv_mul(M.mv_add(x, y), h)
    for a, b in itertools.product(range(-4, 5), repeat=2):
        if a != b:
            assert M.mv_eval(f, (a, b)) == M.mv_eval(g, (a, b))
    assert f == g


@pytest.mark.parametrize("p", [2, 3, 5])
def test_remark2_finite_field(p):
    # xᵖ − x — ненульовий многочлен, що задає нульову функцію на 𝔽_p
    f = M.mv([(1, (p,)), (-1, (1,))], p)
    assert f and set(M.function_table(f, 1, p)) == {0}
    assert M.reduce_exponents(f, p) == {}


def test_example1_lex_order():
    f = M.mv(
        [
            (1, (2, 1, 0)),
            (1, (1, 2, 1)),
            (2, (1, 0, 2)),
            (1, (0, 1, 3)),
            (-1, (0, 1, 2)),
            (3, (0, 0, 0)),
        ]
    )
    order = [k for k, _ in M.lex_sorted(f)]
    assert order == [(2, 1, 0), (1, 2, 1), (1, 0, 2), (0, 1, 3), (0, 1, 2), (0, 0, 0)]
    assert sum((1, 2, 1)) > sum((2, 1, 0))  # молодший за лекс, але більшого степеня


@settings(max_examples=300, deadline=None)
@given(mono, mono, mono, mono)
def test_proposition2_lex_properties(u, v, w, z):
    gt = M.lex_greater
    mul = lambda a, b: tuple(x + y for x, y in zip(a, b, strict=True))  # noqa: E731
    if gt(u, v) and gt(v, w):
        assert gt(u, w)
    if gt(u, v):
        assert gt(mul(u, w), mul(v, w))
    if gt(u, v) and gt(w, z):
        assert gt(mul(u, w), mul(v, z))


@settings(max_examples=200, deadline=None)
@given(nonzero, nonzero)
def test_proposition3_leading_term(f, g):
    (a, ca), (b, cb) = M.leading_term(f), M.leading_term(g)
    assert M.leading_term(M.mv_mul(f, g)) == (
        tuple(x + y for x, y in zip(a, b, strict=True)),
        ca * cb,
    )
    # і для градуйованого порядку теж
    (a, ca), (b, cb) = M.leading_term(f, M.grlex_key), M.leading_term(g, M.grlex_key)
    lt = M.leading_term(M.mv_mul(f, g), M.grlex_key)
    assert lt == (tuple(x + y for x, y in zip(a, b, strict=True)), ca * cb)


def test_lex_is_well_ordered_counterexample_degree():
    # лекс не узгоджений зі степенем: x ≻ yᵏ для всіх k
    assert all(M.lex_greater((1, 0), (0, k)) for k in range(100))


# ── Задачі ──────────────────────────────────────────────────────────────────────


@pytest.mark.parametrize(("n", "d"), [(1, 5), (2, 4), (3, 3), (4, 2), (5, 3)])
def test_problem1_dimension_homogeneous(n, d):
    monos = M.monomials_of_degree(n, d)
    assert len(set(monos)) == len(monos) == M.count_monomials(n, d)
    assert all(sum(k) == d and len(k) == n for k in monos)
    assert M.count_monomials(n, d) == math.prod(range(n, n + d)) // math.factorial(d)
    # усіх многочленів степеня ≤ d: C(n + d, d)
    assert sum(M.count_monomials(n, e) for e in range(d + 1)) == math.comb(n + d, d)


@pytest.mark.parametrize(("n", "p"), [(1, 5), (2, 2), (2, 3), (3, 2), (2, 5)])
def test_problem2_function_basis(n, p):
    m = M.monomial_function_matrix(n, p)
    assert len(m) == p**n == M.rank_mod_p(m, p)


@settings(max_examples=60, deadline=None)
@given(st.lists(st.integers(0, 2), min_size=9, max_size=9))
def test_problem2_every_function_is_polynomial(values):
    g = M.interpolate_function(values, 2, 3)
    assert M.function_table(g, 2, 3) == tuple(values)
    assert all(k < 3 for mono in g for k in mono)


@settings(max_examples=80, deadline=None)
@given(nonzero, st.integers(4, 7))
def test_problem3_schwartz_zippel(f, s):
    S = list(range(s))
    assert M.zero_fraction(f, S, N) <= Fraction(M.total_degree(f), s) + 1e-12


def test_problem3_schwartz_zippel_sharp():
    # (x − 0)(x − 1)…(x − d + 1) досягає межі d/|S|
    d, s = 3, 7
    f = M.const(1, 2)
    for a in range(d):
        f = M.mv_mul(f, M.mv_add(M.var(0, 2), M.const(-a, 2)))
    assert M.zero_fraction(f, range(s), 2) == pytest.approx(d / s)


def test_problem3_identity_testing_determinant():
    # det [[a, b], [c, d]] · det [[e, f], [g, h]] = det(AB) — перевірка випадковими точками
    rng = np.random.default_rng(0)
    n = 8
    v = [M.var(i, n) for i in range(n)]
    a, b, c, d, e, f, g, h = v
    det = lambda p, q, r, s: M.mv_sub(M.mv_mul(p, s), M.mv_mul(q, r))  # noqa: E731
    ab = [
        M.mv_add(M.mv_mul(a, e), M.mv_mul(b, g)),
        M.mv_add(M.mv_mul(a, f), M.mv_mul(b, h)),
        M.mv_add(M.mv_mul(c, e), M.mv_mul(d, g)),
        M.mv_add(M.mv_mul(c, f), M.mv_mul(d, h)),
    ]
    lhs = M.mv_mul(det(a, b, c, d), det(e, f, g, h))
    S = list(range(1000))
    assert M.identity_test(lhs, det(*ab), n, S, 10, rng)
    assert not M.identity_test(lhs, M.mv_add(det(*ab), M.var(0, n)), n, S, 10, rng)
    assert lhs == det(*ab)
