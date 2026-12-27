"""§09.04 Вінберга (с. 403–407): нетерові кільця, теорема Гільберта, радикал, прості ідеали; базиси Ґребнера."""

from __future__ import annotations

import itertools
import math
from fractions import Fraction

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from mathkit.core import noetherian as N
from mathkit.core.mvpoly import const, grlex_key, mv_add, mv_eval, mv_mul, mv_pow, mv_sub, var

F = Fraction
seeds = st.integers(0, 10_000)


def rand_poly(r, n=2, deg=2, terms=3):
    return N.exact({tuple(r.integers(0, deg + 1, n)): int(r.integers(-3, 4)) for _ in range(terms)})


@given(seeds)
@settings(max_examples=40, deadline=None)
def test_division_and_membership(seed):
    r = np.random.default_rng(seed)
    gs = [g for g in (rand_poly(r), rand_poly(r)) if g]
    if not gs:
        return
    basis = N.groebner(gs, grlex_key)
    f = {}
    for g in gs:
        f = mv_add(f, mv_mul(rand_poly(r), g))
    assert N.reduce(f, basis, grlex_key) == {}
    assert all(N.reduce(g, basis, grlex_key) == {} for g in gs)
    for a, b in itertools.combinations(basis, 2):  # критерій Бухбергера
        assert N.reduce(N.s_polynomial(a, b, grlex_key), basis, grlex_key) == {}


@given(seeds)
@settings(max_examples=30, deadline=None)
def test_basis_is_canonical(seed):
    # зведений базис залежить лише від ідеалу
    r = np.random.default_rng(seed)
    a, b = rand_poly(r), rand_poly(r)
    if not a or not b:
        return
    other = [mv_add(a, mv_mul(rand_poly(r), b)), b, mv_mul(a, rand_poly(r))]
    assert N.groebner([a, b], grlex_key) == N.groebner(other, grlex_key)


def test_chain_is_strict():
    gens = [N.exact({(3, 0): 1, (1, 1): -2}), N.exact({(2, 1): 1, (0, 2): -2, (1, 0): 1})]
    chain = N.ideal_member_steps(gens, grlex_key)
    sizes = [len(N.standard_monomials(c, 6)) for c in chain]
    assert sizes == sorted(sizes, reverse=True) and len(set(sizes)) == len(sizes)
    assert chain[-1] == [(0, 2), (1, 1), (2, 0)]


def test_ex_not_noetherian():
    # f ∈ ℚ[x], f(0) ∈ ℤ: (x) ⊂ (x/2) ⊂ (x/4) ⊂ …; x/2^{k+1} не є кратним x/2^k у цьому кільці
    for k in range(6):
        quotient = F(1, 2 ** (k + 1)) / F(1, 2**k)
        assert quotient == F(1, 2) and quotient.denominator != 1
    # x y^{k+1} не лежить в ідеалі (xy, …, xy^k) кільця K[x, xy, xy², …]: частка y — не з кільця
    ring = lambda m: m[0] > 0 or m == (0, 0)  # noqa: E731
    for k in range(1, 6):
        assert not any(ring((0, k + 1 - j)) for j in range(1, k + 1))


def test_ex1_problem1_radical():
    for n in range(2, 200):
        primes = N.prime_ideals(n)
        rad = N.nilradical(n)
        assert rad == list(range(0, n, math.prod(primes)))  # приклад 1
        assert rad == [a for a in range(n) if all(a % p == 0 for p in primes)]  # теорема 3
        assert not [a for a in rad if a and math.gcd(a, n) == 1]
    # задача 1 на ℤ₁₂ ≅ ℤ₄ ⊕ ℤ₃
    assert N.nilradical(12) == [0, 6] and N.nilradical(4) == [0, 2] and N.nilradical(3) == [0]


def test_thm3_rabinowitsch():
    x, y = var(0, 2), var(1, 2)
    ideal = [N.exact(mv_pow(x, 2, 2)), N.exact(mv_mul(x, y))]
    assert N.in_radical(N.exact(x), ideal) and not N.in_ideal(N.exact(x), ideal)
    assert not N.in_radical(N.exact(y), ideal)
    # (x² + y² − 1, y − 1): дотик, x — нільпотент
    tangent = [N.exact({(2, 0): 1, (0, 2): 1, (0, 0): -1}), N.exact({(0, 1): 1, (0, 0): -1})]
    assert N.groebner(tangent) == [N.exact({(0, 1): 1, (0, 0): -1}), N.exact({(2, 0): 1})]
    assert N.in_radical(N.exact(x), tangent)


# ── вправи й задачі ────────────────────────────────────────────────────────────


def test_task_circle_hyperbola():
    gs = [N.exact({(2, 0): 1, (0, 2): 1, (0, 0): -4}), N.exact({(1, 1): 1, (0, 0): -1})]
    b = N.groebner(gs)
    assert b == [
        N.exact({(0, 4): 1, (0, 2): -4, (0, 0): 1}),
        N.exact({(1, 0): 1, (0, 3): 1, (0, 1): -4}),
    ]
    assert len(N.standard_monomials([N.lead(g) for g in b], 6)) == 4
    for y in (s * math.sqrt(2 + t * math.sqrt(3)) for s in (1, -1) for t in (1, -1)):
        x = 4 * y - y**3
        assert x * y == pytest.approx(1) and x * x + y * y == pytest.approx(4)


def arm_system(x, y):
    """Змінні c₁, s₁, c, s: напрямки двох ланок одиничної довжини."""
    return [
        N.exact({(1, 0, 0, 0): 1, (0, 0, 1, 0): 1, (0, 0, 0, 0): -x}),
        N.exact({(0, 1, 0, 0): 1, (0, 0, 0, 1): 1, (0, 0, 0, 0): -y}),
        N.exact({(2, 0, 0, 0): 1, (0, 2, 0, 0): 1, (0, 0, 0, 0): -1}),
        N.exact({(0, 0, 2, 0): 1, (0, 0, 0, 2): 1, (0, 0, 0, 0): -1}),
    ]


def test_task_robot_arm():
    b = N.groebner(arm_system(1, 1))
    assert b[0] == N.exact({(0, 0, 0, 2): 1, (0, 0, 0, 1): -1})  # s² = s: два розв'язки
    for s in (0, 1):
        assert all(mv_eval(g, (s, 1 - s, 1 - s, s)) == 0 for g in arm_system(1, 1))
    assert N.groebner(arm_system(3, 0))[0] == N.exact(
        {(0, 0, 0, 2): 1, (0, 0, 0, 0): F(5, 4)}
    )  # лише комплексні
    # витягнута рука: x² + y² = 4, подвійний корінь — нільпотент
    b = N.groebner(arm_system(F(6, 5), F(8, 5)))
    assert b[0] == N.exact({(0, 0, 0, 2): 1, (0, 0, 0, 1): F(-8, 5), (0, 0, 0, 0): F(16, 25)})
    bent = N.exact({(0, 0, 0, 1): 1, (0, 0, 0, 0): F(-4, 5)})
    assert N.in_radical(bent, arm_system(F(6, 5), F(8, 5)))
    assert np.allclose(N.arm((0, math.pi / 2)), (1, 1)) and np.allclose(
        N.arm((math.pi / 2, -math.pi / 2)), (1, 1)
    )


def test_task_implicitization():
    # x = t² − 1, y = t³ − t ⇒ y² = x³ + x²
    gs = [
        N.exact({(2, 0, 0): 1, (0, 0, 0): -1, (0, 1, 0): -1}),
        N.exact({(3, 0, 0): 1, (1, 0, 0): -1, (0, 0, 1): -1}),
    ]
    free = [g for g in N.groebner(gs) if all(m[0] == 0 for m in g)]
    assert free == [N.exact({(0, 3, 0): 1, (0, 2, 0): 1, (0, 0, 2): -1})]
    for t in np.linspace(-2, 2, 9):
        assert mv_eval(free[0], (0, t * t - 1, t**3 - t)) == pytest.approx(0, abs=1e-9)


def colouring(edges, n):
    one = const(1, n)
    gs = [N.exact(mv_sub(mv_pow(var(i, n), 3, n), one)) for i in range(n)]
    for i, j in edges:
        a, b = var(i, n), var(j, n)
        gs.append(N.exact(mv_add(mv_add(mv_pow(a, 2, n), mv_mul(a, b)), mv_pow(b, 2, n))))
    return N.groebner(gs, grlex_key)


def test_task_colouring():
    k4 = list(itertools.combinations(range(4), 2))
    assert colouring(k4, 4) == [N.exact({(0, 0, 0, 0): 1})]
    b = colouring(k4[:-1], 4)  # K₄ без ребра 3–4
    assert len(N.standard_monomials([N.lead(g, grlex_key) for g in b], 3)) == 6
    assert N.in_ideal(N.exact(mv_sub(var(2, 4), var(3, 4))), b, grlex_key)


def test_task_conservation():
    # інтеграли гармонічних осциляторів 1:1 — твірні A = |a|², B = |b|², C + iD = a·b̄ з одним співвідношенням
    r = np.random.default_rng(1)
    for _ in range(20):
        q1, p1, q2, p2 = r.normal(size=4)
        a, b = q1 * q1 + p1 * p1, q2 * q2 + p2 * p2
        c, d = q1 * q2 + p1 * p2, q1 * p2 - q2 * p1
        assert c * c + d * d == pytest.approx(a * b)
        t = r.uniform(0, 6)
        rot = np.array([[math.cos(t), math.sin(t)], [-math.sin(t), math.cos(t)]])
        (u1, v1), (u2, v2) = rot @ (q1, p1), rot @ (q2, p2)
        assert u1 * u2 + v1 * v2 == pytest.approx(c) and u1 * v2 - u2 * v1 == pytest.approx(d)
