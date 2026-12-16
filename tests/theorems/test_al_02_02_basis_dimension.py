"""Вінберг, гл. 2 §2: лінійна залежність, леми 1–3, основна лема (пропозиція 1), теореми 1–5,
δ-функції, матриця переходу (9), підрахунки над 𝔽_q (задачі 1, 3, 4), контрприклади."""

from __future__ import annotations

import itertools
from fractions import Fraction
from math import comb

import numpy as np
import pytest
from hypothesis import assume, given, settings
from hypothesis import strategies as st

from mathkit.core import bases as B
from mathkit.core import gauss as G

small = st.integers(-4, 4)
PRIMES = st.sampled_from([2, 3, 5])


def vecs(k, n):
    return st.lists(st.tuples(*[small] * n), min_size=k, max_size=k)


# ── Приклади 1–3, леми 1–3 ─────────────────────────────────────────────────────


def test_examples_1_2_3():
    assert not B.is_independent([(0, 0, 0)]) and B.is_independent([(0, 1, 0)])
    assert not B.is_independent([(1, 2), (-2, -4)]) and B.is_independent([(1, 2), (2, 1)])
    # три вектори в ℝ³ залежні ⇔ компланарні ⇔ мішаний добуток = 0
    for a, b, c in ([(1, 0, 0), (0, 1, 0), (1, 1, 0)], [(1, 0, 0), (0, 1, 0), (1, 1, 1)]):
        coplanar = np.linalg.det(np.array([a, b, c], float)) == 0
        assert B.is_independent([a, b, c]) != coplanar


@settings(max_examples=150, deadline=None)
@given(st.integers(2, 4).flatmap(lambda k: vecs(k, 3)), st.one_of(st.none(), PRIMES))
def test_lemma1(vs, p):
    lam = B.dependence(vs, p)
    if lam is None:
        assert B.is_independent(vs, p)
        for i in range(len(vs)):  # жоден не виражається через решту
            assert B.express(vs[i], vs[:i] + vs[i + 1 :], p) is None
    else:
        k = next(k for k, c in enumerate(lam) if c != 0)
        assert B.express(vs[k], vs[:k] + vs[k + 1 :], p) is not None


def test_remark3_not_every_vector_expressible():
    a, zero = (1, 2), (0, 0)
    assert not B.is_independent([a, zero])
    assert B.express(a, [zero]) is None  # a не виражається через 0
    assert B.express(zero, [a]) == [0]


@settings(max_examples=150, deadline=None)
@given(st.integers(1, 3).flatmap(lambda k: vecs(k, 3)), st.tuples(small, small, small), PRIMES)
def test_lemmas2_3(vs, b, p):
    assume(B.is_independent(vs, p))
    expressible = B.express(b, vs, p) is not None
    assert expressible == (not B.is_independent([*vs, b], p))  # лема 2
    if expressible:
        assert B.expressions_count(b, vs, p) == 1  # лема 3: єдиний вираз


def test_lemma3_dependent_gives_many_expressions():
    vs = [(1, 0), (0, 1), (1, 1)]
    assert B.expressions_count((1, 2), vs, 5) == 5  # p^(k − rank) виразів


# ── Основна лема (пропозиція 1) ────────────────────────────────────────────────


@settings(max_examples=150, deadline=None)
@given(
    st.integers(1, 3).flatmap(lambda n: st.tuples(vecs(n, 4), st.integers(n + 1, n + 3))),
    st.data(),
    st.one_of(st.none(), PRIMES),
)
def test_main_lemma(an, data, p):
    a, m = an
    n = len(a)
    mu = data.draw(st.lists(st.lists(small, min_size=n, max_size=n), min_size=m, max_size=m))
    b = [
        tuple(sum(c * ai[j] for c, ai in zip(row, a, strict=True)) for j in range(4)) for row in mu
    ]
    lam = B.dependence(b, p)
    assert lam is not None and any(x != 0 for x in lam)
    combo = [
        G._norm(sum(lam_i * bi[j] for lam_i, bi in zip(lam, b, strict=True)), p) for j in range(4)
    ]
    assert all(x == 0 for x in combo)


# ── Теореми 1–4 ─────────────────────────────────────────────────────────────────


@settings(max_examples=150, deadline=None)
@given(st.integers(1, 6).flatmap(lambda k: vecs(k, 3)), st.one_of(st.none(), PRIMES))
def test_theorems_1_2_basis_extraction(s, p):
    removal = B.extract_basis_by_removal(s, p)
    greedy = B.maximal_independent(s, p)
    r = B.rank(s, p)
    for idx in (removal, greedy):
        sub = [s[i] for i in idx]
        assert B.is_independent(sub, p)
        assert all(B.express(v, sub, p) is not None for v in s)  # породжує ⟨S⟩
        assert len(idx) == r  # теорема 2: кількість не залежить від способу


@settings(max_examples=100, deadline=None)
@given(st.integers(0, 3).flatmap(lambda k: vecs(k, 4)), st.one_of(st.none(), PRIMES))
def test_theorem3_extend_to_basis(vs, p):
    assume(B.is_independent(vs, p))
    basis = B.extend_to_basis(vs, 4, p)
    assert len(basis) == 4 and B.is_independent(basis, p)
    assert basis[: len(vs)] == [list(v) for v in vs]


@settings(max_examples=100, deadline=None)
@given(st.integers(1, 5).flatmap(lambda k: vecs(k, 3)))
def test_theorem4_monotone(s):
    r = B.rank(s)
    assert r <= 3
    if r < 3:  # власний підпростір: є вектор Kⁿ поза ним
        assert any(B.express(e, s) is None for e in ([1, 0, 0], [0, 1, 0], [0, 0, 1]))


# ── Приклади 6–7 ────────────────────────────────────────────────────────────────


def test_example6_complex_and_quaternions():
    # ℂ над ℝ: 1 та i незалежні; будь-які три комплексні числа залежні
    assert B.is_independent([(1, 0), (0, 1)])
    assert not B.is_independent([(1, 0), (0, 1), (3, -2)])


def test_example7_delta_functions():
    xs = ["a", "b", "c", "d"]
    deltas = [tuple(int(x == a) for x in xs) for a in xs]
    phi = (Fraction(3), Fraction(-1, 2), Fraction(0), Fraction(7))
    assert B.coordinates(phi, deltas) == list(phi)  # координати функції — її значення


# ── Матриця переходу ────────────────────────────────────────────────────────────


@settings(max_examples=100, deadline=None)
@given(vecs(3, 3), vecs(3, 3), st.tuples(small, small, small))
def test_change_of_coordinates(e, e2, x):
    assume(B.is_independent(e) and B.is_independent(e2))
    c = B.transition_matrix(e, e2)
    xx = B.coordinates(x, e)
    xx2 = B.coordinates(x, e2)
    assert G.matmul(c, [[t] for t in xx2]) == [[t] for t in xx]  # (9): X = C X′
    # перехід назад — обернена матриця
    c_back = B.transition_matrix(e2, e)
    eye = [[Fraction(int(i == j)) for j in range(3)] for i in range(3)]
    assert G.matmul(c, c_back) == eye


def test_bernstein_transition():
    c = B.monomial_to_bernstein(3)
    # Σ_k B_{k,3}(t) = 1: сума стовпців C — координати одиниці в мономах
    assert [sum(row) for row in c] == [1, 0, 0, 0]
    ts = np.linspace(0, 1, 7)
    for k in range(4):
        vals = sum(float(c[j][k]) * ts**j for j in range(4))
        assert np.allclose(vals, comb(3, k) * ts**k * (1 - ts) ** (3 - k))


# ── Задачі 1, 3, 4: підрахунки над 𝔽_q ───────────────────────────────────────────


@pytest.mark.parametrize(("n", "q"), [(1, 2), (2, 2), (3, 2), (2, 3), (1, 5)])
def test_problem_counts(n, q):
    assert len(B.all_vectors(n, q)) == q**n  # задача 1
    assert B.count_ordered_bases(n, q) == B.count_ordered_bases_brute(n, q)  # задача 3
    for k in range(n + 1):  # задача 4
        if k:
            assert B.gaussian_binomial(n, k, q) == len(B.subspaces_brute(n, k, q))


def test_fano_plane():
    lines = B.subspaces_brute(3, 2, 2)
    points = B.subspaces_brute(3, 1, 2)
    assert len(lines) == len(points) == 7
    # кожні дві «прямі» (2-вимірні підпростори) перетинаються по «точці» (1-вимірному)
    for l1, l2 in itertools.combinations(lines, 2):
        assert len(l1 & l2) == 2


def test_invertible_probability():
    for q in (2, 3):
        for n in (1, 2, 3):
            assert B.count_ordered_bases(n, q) / q ** (n * n) == pytest.approx(
                B.invertible_probability(n, q)
            )
    assert B.invertible_probability(60, 2) == pytest.approx(0.288788, abs=1e-6)


def test_problem2_continuous_functions_infinite_dim():
    # 1, x, …, x^k незалежні для будь-якого k: значення в k+1 точках дають оборотну Вандермонда
    for k in range(1, 8):
        pts = list(range(k + 1))
        rows = [tuple(Fraction(t) ** j for t in pts) for j in range(k + 1)]
        assert B.is_independent(rows)
    # а у float уже при k ≈ 12 на [0, 1] — числово «залежні»
    x = np.linspace(0, 1, 50)
    v = np.vander(x, 14, increasing=True)
    assert np.linalg.cond(v) > 1e9
