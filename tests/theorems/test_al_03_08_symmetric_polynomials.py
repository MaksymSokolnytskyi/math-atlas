"""Вінберг, гл. 3 §8: симетричні многочлени — приклади 1–5, підалгебра, леми 1–2, теорема 1
(існування й єдиність, алгоритм), (18), приклади 6–7, зауваження 3 (над ℤ), (20), приклад 8
(кубічна резольвента); задачі 1–2, тотожності Ньютона, розв'язання рівняння 4-го степеня."""

from __future__ import annotations

import itertools
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import mvpoly as M
from mathkit.core import polynomials as P


def _x(n):
    return [M.var(i, n) for i in range(n)]


def symmetrize(f, n):
    out: dict = {}
    for perm in itertools.permutations(range(n)):
        out = M.mv_add(out, M.permute(f, perm))
    return out


mono3 = st.tuples(*[st.integers(0, 3)] * 3)
sym3 = st.lists(st.tuples(st.integers(-3, 3), mono3), min_size=1, max_size=3).map(
    lambda t: symmetrize(M.mv(t), 3)
)


@pytest.mark.parametrize("n", [2, 3, 4])
def test_examples_1_2_symmetric(n):
    for k in range(1, n + 1):
        assert M.is_symmetric(M.elementary(n, k), n)
        assert M.is_symmetric(M.power_sum(n, k), n)


@pytest.mark.parametrize("n", [2, 3, 4])
def test_example3_vandermonde(n):
    V = M.vandermonde(n)
    for perm in itertools.permutations(range(n)):
        inv = sum(perm[i] > perm[j] for i, j in itertools.combinations(range(n), 2))
        assert M.permute(V, perm) == M.mv_scale(V, (-1) ** inv)
    assert not M.is_symmetric(V, n)
    assert M.is_symmetric(M.mv_mul(V, V), n)


def test_example4_h_permuted():
    x = _x(4)
    h = [
        M.mv_add(M.mv_mul(x[a], x[b]), M.mv_mul(x[c], x[d]))
        for a, b, c, d in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2))
    ]
    for perm in itertools.permutations(range(4)):
        assert sorted(map(sorted, (M.permute(hi, perm).items() for hi in h))) == sorted(
            map(sorted, (hi.items() for hi in h))
        )


@settings(max_examples=60, deadline=None)
@given(sym3, sym3, st.integers(-3, 3))
def test_subalgebra(f, g, a):
    for h in (M.mv_add(f, g), M.mv_mul(f, g), M.mv_scale(f, a)):
        assert M.is_symmetric(h, 3)


def test_example5_eq15():
    n = 4
    s2 = M.power_sum(n, 2)
    assert s2 == M.mv_sub(M.mv_pow(M.elementary(n, 1), 2, n), M.mv_scale(M.elementary(n, 2), 2))


@settings(max_examples=60, deadline=None)
@given(sym3)
def test_lemma1_leading_exponents_nonincreasing(f):
    if f:
        k, _ = M.leading_term(f)
        assert all(a >= b for a, b in itertools.pairwise(k))


@settings(max_examples=200, deadline=None)
@given(st.lists(st.integers(0, 4), min_size=1, max_size=4))
def test_lemma2_leading_term_of_sigma_power(ks):
    k = tuple(sorted(ks, reverse=True))
    n = len(k)
    ls = M.lemma2_exponents(k)
    assert all(li >= 0 for li in ls)
    lt, c = M.leading_term(M.sigma_power(ls, n))
    assert lt == k and c == 1
    assert sum(ls) == k[0]  # зауваження 1


@settings(max_examples=60, deadline=None)
@given(sym3)
def test_theorem1_existence_and_eq18(f):
    F = M.to_elementary(f, 3)
    assert M.from_elementary(F, 3) == f
    if f:
        assert M.total_degree(F) == M.degree_in(f, 0)  # (18)
        assert all(isinstance(c, int) for c in F.values())  # зауваження 3: над ℤ


@settings(max_examples=60, deadline=None)
@given(st.lists(st.tuples(st.integers(-3, 3), st.tuples(*[st.integers(0, 2)] * 3)), max_size=4))
def test_theorem1_uniqueness(terms):
    H = M.mv(terms)
    if H:
        assert M.from_elementary(H, 3) != {}  # σ₁, σ₂, σ₃ алгебраїчно незалежні


def test_example6_eq19():
    for n in (3, 4, 5):
        tr: list = []
        F = M.to_elementary(M.power_sum(n, 3), n, tr)
        pad = lambda *t, n=n: tuple(t) + (0,) * (n - len(t))  # noqa: E731
        assert F == {pad(3): 1, pad(1, 1): -3, pad(0, 0, 1): 3}
        assert [step[0] for step in tr] == [pad(3), pad(2, 1), pad(1, 1, 1)]


def test_example7():
    x = _x(4)
    h = lambda a, b, c, d: M.mv_add(M.mv_mul(x[a], x[b]), M.mv_mul(x[c], x[d]))  # noqa: E731
    f = M.mv_mul(M.mv_mul(h(0, 1, 2, 3), h(0, 2, 1, 3)), h(0, 3, 1, 2))
    assert M.leading_term(f)[0] == (3, 1, 1, 1)
    assert M.candidate_exponents((3, 1, 1, 1), 6) == [(3, 1, 1, 1), (2, 2, 2, 0), (2, 2, 1, 1)]
    assert [M.lemma2_exponents(k) for k in M.candidate_exponents((3, 1, 1, 1), 6)] == [
        (2, 0, 0, 1),
        (0, 0, 2, 0),
        (0, 1, 0, 1),
    ]
    assert M.to_elementary(f, 4) == {(2, 0, 0, 1): 1, (0, 0, 2, 0): 1, (0, 1, 0, 1): -4}


@settings(max_examples=60, deadline=None)
@given(st.lists(st.integers(-4, 4), min_size=3, max_size=3), st.integers(1, 3))
def test_eq20_symmetric_function_of_roots(roots, a0):
    f = M.mv_mul(M.mv_mul(M.vandermonde(3), M.vandermonde(3)), M.const(1, 3))
    F = M.to_elementary(f, 3)
    coeffs = [a0 * c for c in reversed(P.from_roots(roots))]  # a₀xⁿ + …, за спаданням
    assert M.eval_elementary_at_coefficients(F, coeffs) == M.mv_eval(f, roots)


def test_example8_resolvent_and_h_relations():
    x = _x(4)
    h = [
        M.mv_add(M.mv_mul(x[a], x[b]), M.mv_mul(x[c], x[d]))
        for a, b, c, d in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2))
    ]
    e2 = M.mv_add(M.mv_add(M.mv_mul(h[0], h[1]), M.mv_mul(h[0], h[2])), M.mv_mul(h[1], h[2]))
    assert M.mv_add(M.mv_add(h[0], h[1]), h[2]) == M.elementary(4, 2)
    assert M.to_elementary(e2, 4) == {(1, 0, 1, 0): 1, (0, 0, 0, 1): -4}


@settings(max_examples=100, deadline=None)
@given(st.lists(st.integers(-5, 5), min_size=3, max_size=3))
def test_example8_eq22(c3):
    c = [Fraction(v) for v in c3]
    c.append(-sum(c))  # σ₁ = 0
    poly = P.from_roots(c)  # x⁴ + 0x³ + px² + qx + r
    r, q, p = poly[0], poly[1], poly[2]
    d = [c[0] * c[1] + c[2] * c[3], c[0] * c[2] + c[1] * c[3], c[0] * c[3] + c[1] * c[2]]
    res = M.cubic_resolvent(p, q, r)
    for di in d:
        assert P.evaluate(res, di) == 0


# ── Задачі ──────────────────────────────────────────────────────────────────────


def test_problem1_symmetric():
    x = _x(4)

    def lin(a):
        out: dict = {}
        for ci, v in zip(a, x, strict=True):
            out = M.mv_add(out, M.mv_scale(v, ci))
        return out

    f = M.mv_mul(M.mv_mul(lin([1, 1, -1, -1]), lin([1, -1, 1, -1])), lin([1, -1, -1, 1]))
    assert M.is_symmetric(f, 4)
    assert M.to_elementary(f, 4) == {(3, 0, 0, 0): 1, (1, 1, 0, 0): -4, (0, 0, 1, 0): 8}


@settings(max_examples=100, deadline=None)
@given(st.lists(st.integers(-5, 5), min_size=3, max_size=3))
def test_problem2_identities(c3):
    c1, c2, c3_ = c3
    c4 = -(c1 + c2 + c3_)
    c = [c1, c2, c3_, c4]
    p = sum(c[i] * c[j] for i, j in itertools.combinations(range(4), 2))
    q = -sum(c[i] * c[j] * c[k] for i, j, k in itertools.combinations(range(4), 3))
    d = [c1 * c2 + c3_ * c4, c1 * c3_ + c2 * c4, c1 * c4 + c2 * c3_]
    lin = [c1 + c2 - c3_ - c4, c1 - c2 + c3_ - c4, c1 - c2 - c3_ + c4]
    for li, di in zip(lin, d, strict=True):
        assert li * li == 4 * (di - p)
    assert lin[0] * lin[1] * lin[2] == -8 * q


@settings(max_examples=100, deadline=None)
@given(st.floats(-5, 5), st.floats(-5, 5), st.floats(-5, 5))
def test_problem2_solve_quartic(p, q, r):
    roots = M.solve_quartic(p, q, r)
    scale = 1 + abs(p) + abs(q) + abs(r)
    for z in roots:
        assert abs(z**4 + p * z**2 + q * z + r) < 1e-6 * scale**2
    ref = list(np.roots([1, 0, p, q, r]))
    for z in roots:  # мультимножини коренів збігаються (жадібне зіставлення)
        j = min(range(len(ref)), key=lambda i: abs(ref[i] - z))
        assert abs(ref.pop(j) - z) < 1e-3 * scale


@settings(max_examples=100, deadline=None)
@given(st.lists(st.integers(-4, 4), min_size=1, max_size=5), st.integers(1, 8))
def test_problem3_newton_identities(roots, m):
    n = len(roots)
    e = [M.mv_eval(M.elementary(n, k), roots) for k in range(1, n + 1)]
    s = M.newton_power_sums(e, m)
    assert s == [sum(r**k for r in roots) for k in range(1, m + 1)]
    if m >= n:
        assert M.newton_elementary(s, n) == e


def test_problem3_traces_give_char_poly():
    rng = np.random.default_rng(3)
    A = rng.integers(-3, 4, size=(4, 4))
    s = [int(np.trace(np.linalg.matrix_power(A, k))) for k in range(1, 5)]
    e = M.newton_elementary(s, 4)
    char = [1] + [(-1) ** k * e[k - 1] for k in range(1, 5)]
    assert np.allclose([float(c) for c in char], np.poly(A))
