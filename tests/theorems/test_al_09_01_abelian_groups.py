"""§09.01 Вінберга (с. 372–386): базиси, підгрупи, форма Сміта, розклад абелевих груп, циклічність."""

from __future__ import annotations

import itertools
import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import abelian as A
from mathkit.core import groups as G

ints = st.integers(-9, 9)


def matrices(max_n=4, max_m=4):
    return st.tuples(st.integers(1, max_n), st.integers(1, max_m)).flatmap(
        lambda s: st.lists(
            st.lists(ints, min_size=s[1], max_size=s[1]), min_size=s[0], max_size=s[0]
        )
    )


@given(matrices())
@settings(max_examples=80, deadline=None)
def test_prop1_smith(c):
    u, d, v = A.smith(c)
    assert A.matmul(A.matmul(u, c), v) == d
    assert abs(A.int_det(u)) == abs(A.int_det(v)) == 1
    f = [d[i][i] for i in range(min(len(d), len(d[0])))]
    assert all(x == 0 for i, r in enumerate(d) for j, x in enumerate(r) if i != j)
    assert all(x >= 0 for x in f)
    assert all((b % a == 0) if a else b == 0 for a, b in itertools.pairwise(f))


def test_ex2_smith():
    c = [[2, 6, 2], [2, 3, 4], [4, 2, 4]]
    assert A.invariant_factors(c) == [1, 2, 20]
    assert A.determinantal_divisors(c) == [1, 2, 40]


@given(matrices(3, 4))
@settings(max_examples=60, deadline=None)
def test_problem3_minors(c):
    d = [1, *A.determinantal_divisors(c)]
    assert A.invariant_factors(c) == [b // a if a else 0 for a, b in itertools.pairwise(d)]


@given(st.lists(st.lists(ints, min_size=3, max_size=3), min_size=3, max_size=3))
@settings(max_examples=60, deadline=None)
def test_thm2_bases(c):
    det = A.int_det(c)
    if det == 0:
        return
    integral = all(x.denominator == 1 for r in A.rational_inverse(c) for x in r)
    assert integral == (abs(det) == 1)


@given(st.lists(st.lists(st.integers(-4, 4), min_size=2, max_size=2), min_size=2, max_size=2))
@settings(max_examples=60, deadline=None)
def test_problem4_5_index(c):
    # індекс підгрупи, породженої стовпцями, — кількість класів у паралелепіпеді
    det = A.int_det(c)
    if det == 0:
        return
    inv = A.rational_inverse(c)
    span = range(-9, 10)
    inside = sum(
        all(0 <= inv[i][0] * x + inv[i][1] * y < 1 for i in range(2)) for x in span for y in span
    )
    assert inside == abs(det) == math.prod(A.invariant_factors(c))


def test_thm5_figure2():
    # L = ⟨e₁, e₂⟩, N = ⟨e₁, 4e₂⟩ у «косому» базисі (e₁, e₁ + 4e₂)
    assert A.invariant_factors([[1, 1], [0, 4]]) == [1, 4]


def test_thm4_discrete_vs_dense():
    # ℤ + √2ℤ ⊂ ℝ не дискретна: q√2 − p стає як завгодно малим
    best = min(abs(q * math.sqrt(2) - round(q * math.sqrt(2))) for q in range(1, 1000))
    assert best < 1e-3


def test_ex1_crystallographic_restriction():
    allowed = [
        n
        for n in range(1, 40)
        if abs(2 * math.cos(2 * math.pi / n) - round(2 * math.cos(2 * math.pi / n))) < 1e-9
    ]
    assert allowed == [1, 2, 3, 4, 6]


def test_crystallographic_restriction_in_dim4():
    # у розмірності 4 порядок 5 можливий: супровідна матриця 1 + t + t² + t³ + t⁴
    c = [[0, 0, 0, -1], [1, 0, 0, -1], [0, 1, 0, -1], [0, 0, 1, -1]]
    p = A.eye(4)
    for _ in range(5):
        p = A.matmul(p, c)
    assert p == A.eye(4)


@given(st.integers(2, 400))
def test_prop2_crt(n):
    parts = A.prime_powers(n)
    assert math.prod(parts) == n
    assert len({tuple(a % q for q in parts) for a in range(n)}) == n


def test_problem7():
    assert [a for a in range(15) if (a % 3, a % 5) == (1, 0)] == [10]
    assert [a for a in range(15) if (a % 3, a % 5) == (0, 1)] == [6]


@given(st.lists(st.tuples(st.integers(0, 40), st.integers(1, 24)), min_size=1, max_size=3))
@settings(deadline=None)
def test_problem8_general_crt(pairs):
    m, n = [p[0] for p in pairs], [p[1] for p in pairs]
    solvable = all(
        (m[i] - m[j]) % math.gcd(n[i], n[j]) == 0 for i in range(len(n)) for j in range(i)
    )
    r = A.crt_general(m, n)
    assert (r is not None) == solvable
    if r:
        assert r[1] == math.lcm(*n)
        assert all((r[0] - a) % b == 0 for a, b in pairs)


@given(st.lists(st.integers(2, 12), min_size=1, max_size=3))
@settings(max_examples=50, deadline=None)
def test_thm6_decomposition(orders):
    prim = A.primary_decomposition(orders)
    f = A.factors_from_primary(prim)
    assert all(b % a == 0 for a, b in itertools.pairwise(f))
    assert math.prod(f) == math.prod(orders)
    assert [
        u
        for u in A.invariant_factors(
            [[o if i == j else 0 for j in range(len(orders))] for i, o in enumerate(orders)]
        )
        if u > 1
    ] == f
    if math.prod(orders) <= 600:  # групи справді однакові: порядки елементів збігаються
        assert A.order_profile(orders) == A.order_profile(f) == A.order_profile(prim)


@given(st.lists(st.integers(2, 10), min_size=1, max_size=3))
@settings(max_examples=40, deadline=None)
def test_prop3_exponent(orders):
    f = A.factors_from_primary(A.primary_decomposition(orders))
    prof = A.order_profile(orders)
    assert max(prof) == f[-1] == math.lcm(*orders)
    assert (len(f) == 1) == (f[-1] == math.prod(orders))


def test_exponent_without_element_nonabelian():
    # у S₃ експонента 6, а елемента порядку 6 немає: комутативність суттєва
    def order(p):
        q, k = p, 1
        while q != (0, 1, 2):
            q, k = tuple(p[i] for i in q), k + 1
        return k

    orders = {order(p) for p in itertools.permutations(range(3))}
    assert math.lcm(*orders) == 6
    assert 6 not in orders


def test_thm7_problems10_12():
    assert [min(G.primitive_roots(p)) for p in (7, 41)] == [3, 6]
    assert G.primitive_roots(7) == [3, 5]
    for p in (3, 5, 7):
        for k in (1, 2, 3):
            n = p**k
            assert G.units_cyclic(n)
            assert k == 1 or G.mult_order(p + 1, n) == p ** (k - 1)
    for k in range(3, 8):
        n = 2**k
        assert not G.units_cyclic(n)
        assert G.mult_order(3, n) == 2 ** (k - 2)
        assert {s * pow(3, a, n) % n for a in range(2 ** (k - 2)) for s in (1, -1)} == set(
            G.units(n)
        )


def test_ex3_legendre_and_problem13():
    for p in (3, 5, 7, 11, 13, 17, 19, 23, 41):
        squares = {a * a % p for a in range(1, p)}
        assert 2 * len(squares) == p - 1
        assert ((p - 1) in squares) == (p % 4 == 1)
        assert any(c % p in squares for c in (-1, 2, -2))
        # x⁴ + 1 = (x² + ax + b)(x² + cx + d) над ℤ_p
        assert any(
            (b * d - 1) % p == 0 and (b + d - a * a) % p == 0 and (a * (d - b)) % p == 0
            for a in range(p)
            for b in range(p)
            for d in range(p)
        )


# ── задачі ───────────────────────────────────────────────────────────────────


def test_task_integer_system():
    a, b = [[2, 4, 6], [4, 6, 10]], [8, 14]
    x, free = A.solve_integer(a, b)
    assert [sum(r[i] * x[i] for i in range(3)) for r in a] == b
    assert len(free) == 1
    assert free[0] in ([1, 1, -1], [-1, -1, 1])
    assert A.invariant_factors(a) == [2, 2]
    assert A.solve_integer(a, [8, 13]) is None  # над ℚ розв'язок є, над ℤ — ні


def test_task_count_360():
    assert A.count_abelian_groups(360) == 6
    assert [A.count_abelian_groups(n) for n in (8, 16, 30, 72)] == [3, 5, 1, 6]


def test_task_fcc_bcc():
    fcc = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]]) / 2
    r = A.reciprocal(fcc)
    bcc = 2 * math.pi * np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]])
    assert np.allclose(r, bcc)
    assert abs(np.linalg.det(fcc)) == pytest.approx(1 / 4)
    assert abs(np.linalg.det(r)) == pytest.approx((2 * math.pi) ** 3 * 4)
    assert A.invariant_factors([[0, 1, 1], [1, 0, 1], [1, 1, 0]]) == [1, 1, 2]


def test_task_homology():
    # клітинні розбиття: одна вершина, два ребра a, b, одна грань
    zero = [[0, 0]]
    assert A.homology([[0], [0]], zero) == (2, [])  # тор: aba⁻¹b⁻¹
    assert A.homology([[2], [0]], zero) == (1, [2])  # пляшка Клейна: abab⁻¹
    assert A.homology([[2]], [[0]]) == (0, [2])  # проєктивна площина: aa


def test_task_sandpile():
    cycle = [(i, (i + 1) % 6) for i in range(6)]
    assert A.sandpile_group(6, cycle) == [6]
    for n in (3, 4, 5, 6):
        k = [(i, j) for i in range(n) for j in range(i)]
        assert A.sandpile_group(n, k) == [n] * (n - 2)  # Келі: n^{n−2} дерев
    grid = [(3 * i + j, 3 * i + j + 1) for i in range(3) for j in range(2)]
    grid += [(3 * i + j, 3 * i + j + 3) for i in range(2) for j in range(3)]
    assert math.prod(A.sandpile_group(9, grid)) == 192


def test_task_shortest_vector():
    a, b = A.gauss_reduce([47, 95], [215, 460])
    assert sorted([float(a @ a), float(b @ b)])[0] == pytest.approx(
        min(
            (47 * i + 215 * j) ** 2 + (95 * i + 460 * j) ** 2
            for i in range(-60, 61)
            for j in range(-60, 61)
            if (i, j) != (0, 0)
        )
    )
    assert abs(np.linalg.det([a, b])) == pytest.approx(abs(47 * 460 - 95 * 215))
