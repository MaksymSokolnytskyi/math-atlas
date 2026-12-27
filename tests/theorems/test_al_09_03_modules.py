"""§09.03 Вінберга (с. 395–403): модулі над K[t], інваріантні множники, канонічні форми операторів."""

from __future__ import annotations

import itertools
import math

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import ode as D
from mathkit.core import pid_modules as M
from mathkit.core import polynomials as P
from mathkit.core.linear_operators import jordan_matrix, jordan_structure
from mathkit.core.matrix_functions import minimal_polynomial

seeds = st.integers(0, 10_000)


def random_matrix(seed, n=4, p=3):
    return np.random.default_rng(seed).integers(0, p, size=(n, n)).tolist()


def unimodular(seed, n, p):
    r = np.random.default_rng(seed)
    m = np.eye(n, dtype=int)
    for _ in range(12):
        i, j = r.choice(n, 2, replace=False)
        m[i] = (m[i] + int(r.integers(1, p)) * m[j]) % p
    return m


def inverse_mod(m, p):
    n = len(m)
    a = [[*map(int, r), *(int(i == k) for k in range(n))] for i, r in enumerate(m)]
    for c in range(n):
        k = next(i for i in range(c, n) if a[i][c] % p)
        a[c], a[k] = a[k], a[c]
        inv = pow(a[c][c], -1, p)
        a[c] = [x * inv % p for x in a[c]]
        for i in range(n):
            if i != c:
                a[i] = [(x - a[i][c] * y) % p for x, y in zip(a[i], a[c], strict=True)]
    return np.array([r[n:] for r in a])


def eval_poly_matrix(f, a, p):
    n = len(a)
    out = np.zeros((n, n), dtype=int)
    for c in reversed(f):
        out = (out @ np.array(a) + int(c) * np.eye(n, dtype=int)) % p
    return out


def test_ex_module_axioms():
    # K[t]-модуль: (fg)·x = f·(g·x)
    a = random_matrix(1)
    f, g = [1, 2, 1], [2, 0, 1, 1]
    lhs = eval_poly_matrix(P.mul(f, g, 3), a, 3)
    assert np.array_equal(lhs, eval_poly_matrix(f, a, 3) @ eval_poly_matrix(g, a, 3) % 3)


@given(seeds)
@settings(max_examples=25, deadline=None)
def test_thm4_smith(seed):
    c = M.characteristic_matrix(random_matrix(seed, 3))
    u, d, v = M.smith_poly(c, 3)
    assert M.pm_mul(M.pm_mul(u, [[P.norm(x, 3) for x in r] for r in c], 3), v, 3) == d
    assert len(M.det_poly(u, 3)) == len(M.det_poly(v, 3)) == 1  # оборотні: визначник — константа
    diag = [d[i][i] for i in range(3)]
    assert all(not P.divmod_poly(y, x, 3)[1] for x, y in itertools.pairwise(diag))
    assert not any(d[i][j] for i in range(3) for j in range(3) if i != j)


def test_thm4_quasi_elementary():
    # {x, y} → {d, 0} матрицею з визначником 1
    from mathkit.core.modular import ext_gcd

    for x, y in ((12, 18), (35, 14), (9, 4)):
        d, a, b = ext_gcd(x, y)
        assert (a * x + b * y, -y // d * x + x // d * y) == (d, 0)
        assert a * (x // d) - b * (-y // d) == 1


@given(seeds)
@settings(max_examples=25, deadline=None)
def test_eq19_minimal_and_characteristic(seed):
    a = random_matrix(seed)
    inv = M.operator_invariants(a, 3)
    char = M.det_poly(M.characteristic_matrix(a), 3)
    prod = [1]
    for u in inv:
        prod = P.mul(prod, u, 3)
    assert prod == char  # задача 1
    assert not eval_poly_matrix(inv[-1], a, 3).any()  # (19)
    assert not eval_poly_matrix(char, a, 3).any()  # задача 2: Гамільтон — Келі
    for k in range(1, len(inv[-1]) - 1):  # менший степінь не анулює
        assert all(eval_poly_matrix(f, a, 3).any() for f in M.monic_polys(k, 3))


@given(seeds)
@settings(max_examples=25, deadline=None)
def test_thm5_uniqueness(seed):
    a = np.array(random_matrix(seed))
    s = unimodular(seed + 1, 4, 3)
    b = (s @ a @ inverse_mod(s, 3) % 3).tolist()
    assert M.similar(a.tolist(), b, 3)
    canon = M.block_diag([M.companion(u, 3) for u in M.operator_invariants(a.tolist(), 3)])
    assert M.similar(a.tolist(), canon, 3)
    assert M.similar(a.tolist(), a.T.tolist(), 3)


def test_problem1_companion():
    h = [5, -2, 3, 1]  # t³ + 3t² − 2t + 5
    c = M.companion(h)
    assert c == [[-3, 1, 0], [2, 0, 1], [-5, 0, 0]]
    assert M.det_poly(M.characteristic_matrix(c)) == h
    assert M.operator_invariants(c) == [h]


def test_thm6_jordan():
    a = jordan_matrix([(2, 2), (2, 1), (3, 1)])
    s = [[1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 1], [0, 0, 0, 1]]
    from mathkit.core.linear_operators import change_basis

    b = change_basis(a, s)
    inv = M.operator_invariants(b)
    assert inv == [[-2, 1], P.mul(P.mul([-2, 1], [-2, 1]), [-3, 1])]  # (t−2) | (t−2)²(t−3)
    assert P.norm(minimal_polynomial(b)) in (inv[-1], inv[-1][::-1])
    assert jordan_structure(b, [2, 3])


# ── вправи й задачі ────────────────────────────────────────────────────────────


def test_task_smith_by_hand():
    a = [[2, 1, 0], [0, 2, 0], [-1, 1, 3]]
    assert M.operator_invariants(a) == [P.mul(P.mul([-2, 1], [-2, 1]), [-3, 1])]
    b = [[3, 1, -1], [1, 3, -1], [1, 1, 1]]
    assert M.operator_invariants(b) == [[-2, 1], P.mul([-2, 1], [-3, 1])]
    assert not M.similar(a, b)


def test_task_decouple():
    # x″ + 3x − 2y = 0, y″ − x + 2y = 0
    c = [[[3, 0, 1], [-2]], [[-1], [2, 0, 1]]]
    u, d, v = M.smith_poly(c)
    assert d[0][0] == [1]
    assert d[1][1] == M.det_poly(c) == [4, 0, 5, 0, 1]  # (D² + 1)(D² + 4)
    assert M.pm_mul(M.pm_mul(u, c), v) == d
    # розв'язок z = cos t дає (x, y) = V·(0, z)
    z = [math.cos, lambda t: -math.sin(t), lambda t: -math.cos(t), math.sin]
    comp = [
        lambda t, q=v[i][1]: sum(float(k) * z[m % 4](t) for m, k in enumerate(q)) for i in range(2)
    ]
    t, h = 0.7, 1e-3
    dd = [(f(t + h) - 2 * f(t) + f(t - h)) / h**2 for f in comp]
    assert dd[0] + 3 * comp[0](t) - 2 * comp[1](t) == pytest.approx(0, abs=1e-5)
    assert dd[1] - comp[0](t) + 2 * comp[1](t) == pytest.approx(0, abs=1e-5)
    # вимір простору розв'язків: 4; перевірка матрицею першого порядку
    a = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [-3, 2, 0, 0], [1, -2, 0, 0.0]])
    assert np.allclose(sorted(np.linalg.eigvals(a).imag), [-2, -1, 1, 2])
    y = D.rk4(lambda s, w: a @ w, 0, np.array([1, 1, 0, 0.0]), 2.0)[1][-1]
    assert np.allclose(y[:2], [math.cos(2)] * 2, atol=1e-6)


def test_task_dimension_drop():
    # вимір простору розв'язків — deg det P, а не сума порядків: x′ + y′ = 0, x + y′ + y = 0
    c = [[[0, 1], [0, 1]], [[1], [1, 1]]]
    assert M.det_poly(c) == [0, 0, 1]
    c = [[[1, 1], [0, 1]], [[1], [1]]]  # x′ + x + y′ = 0, x + y = 0
    assert M.det_poly(c) == [1]


def test_task_f2_classes():
    chains = M.invariant_chains(4, 2)
    assert len(chains) == M.count_similarity_classes(4, 2) == 34
    assert [M.count_similarity_classes(n, 2) for n in (1, 2, 3)] == [2, 6, 14]
    # повний перебір для n = 2, 3
    for n in (2, 3):
        seen = {
            str(M.operator_invariants([list(b[i * n : i * n + n]) for i in range(n)], 2))
            for b in itertools.product((0, 1), repeat=n * n)
        }
        assert len(seen) == M.count_similarity_classes(n, 2)
    for ch in chains:
        assert M.operator_invariants(M.block_diag([M.companion(u, 2) for u in ch]), 2) == ch


def test_task_lfsr():
    # t⁴ + t + 1 — примітивний: цикл довжини 15; t⁴ + t³ + t² + t + 1 — три цикли по 5
    cyc = lambda h: M.cycle_lengths(M.state_map(M.companion(h, 2)))  # noqa: E731
    assert cyc([1, 1, 0, 0, 1]) == [1, 15]
    assert cyc([1, 1, 1, 1, 1]) == [1, 5, 5, 5]
    assert cyc([1, 0, 1, 0, 1]) == [1, 3, 6, 6]  # (t² + t + 1)²
    assert cyc([0, 0, 0, 0, 1]) == [1]


def test_task_controllability():
    a = np.diag([1.0, 2.0, 3.0])
    assert np.linalg.matrix_rank(M.krylov(a, [1, 1, 1])) == 3
    assert np.linalg.matrix_rank(M.krylov(a, [1, 1, 0])) == 2
    b = np.diag([1.0, 1.0, 3.0])  # два однакові режими: модуль не циклічний
    r = np.random.default_rng(0)
    assert all(np.linalg.matrix_rank(M.krylov(b, r.normal(size=3))) == 2 for _ in range(20))


def test_task_field_extension():
    # подібність над C ⇒ над R: поворот і його дійсна форма; інваріантні множники не залежать від поля
    a, b = [[0, -1], [1, 0]], [[1, -2], [1, -1]]
    assert M.operator_invariants(a) == M.operator_invariants(b) == [[1, 0, 1]]
    assert M.similar(a, b)
