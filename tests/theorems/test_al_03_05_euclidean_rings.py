"""Вінберг, гл. 3 §5: евклідові кільця (ℤ, K[x], ℤ[i] — приклад 1), алгоритм Евкліда й Безу
(теорема 1), лема 1, однозначний розклад (теорема 2, наслідок), контрприклади (немає НСД у
K[x², x³]; ℤ[√−5]), задачі 1–5 Вінберга, безквадратна частина."""

from __future__ import annotations

import itertools
import math
from fractions import Fraction

import pytest
from hypothesis import assume, given, settings
from hypothesis import strategies as st

from mathkit.core import euclidean as E
from mathkit.core import polynomials as P

ints = st.integers(-(10**6), 10**6)
gauss = st.tuples(st.integers(-60, 60), st.integers(-60, 60))
polys = st.lists(st.integers(-4, 4), max_size=6).map(P.norm)
PR = E.poly_ring()


@settings(max_examples=300, deadline=None)
@given(gauss, gauss.filter(lambda w: w != (0, 0)))
def test_example1_gaussian_division(z, w):
    q, r = E.g_divmod(z, w)
    assert E.GAUSS.add(E.g_mul(q, w), r) == z
    assert 2 * E.g_norm(r) <= E.g_norm(w)  # N(r) ≤ N(w)/2 < N(w)


@settings(max_examples=200, deadline=None)
@given(gauss, gauss)
def test_gaussian_norm_multiplicative(z, w):
    assert E.g_norm(E.g_mul(z, w)) == E.g_norm(z) * E.g_norm(w)


def test_gaussian_units():
    small = [(a, b) for a in range(-3, 4) for b in range(-3, 4)]
    units = [z for z in small if any(E.g_mul(z, w) == (1, 0) for w in small)]
    assert sorted(units) == sorted(E.UNITS_GAUSS)


@settings(max_examples=300, deadline=None)
@given(ints, ints)
def test_theorem1_int(a, b):
    d, u, v = E.ext_gcd(E.INT, a, b)
    assert a * u + b * v == d
    assert abs(d) == math.gcd(a, b)


@settings(max_examples=200, deadline=None)
@given(gauss, gauss)
def test_theorem1_gauss(a, b):
    d, u, v = E.ext_gcd(E.GAUSS, a, b)
    assert E.GAUSS.add(E.g_mul(a, u), E.g_mul(b, v)) == d
    if d != (0, 0):
        assert E.GAUSS.divides(d, a) and E.GAUSS.divides(d, b)


@settings(max_examples=200, deadline=None)
@given(polys, polys, polys)
def test_theorem1_poly(a, b, c):
    d, u, v = E.ext_gcd(PR, a, b)
    assert P.add(P.mul(a, u), P.mul(b, v)) == d
    if d:
        assert PR.divides(d, a) and PR.divides(d, b)
    # будь-який спільний дільник ділить d
    if c and a and b:
        ca, cb = P.mul(c, a), P.mul(c, b)
        assert PR.divides(c, E.ext_gcd(PR, ca, cb)[0])


def test_euclid_chain_norms_decrease():
    chain = E.euclid_chain(E.INT, 1071, 462)
    rs = [r for *_, r in chain]
    assert rs == [147, 21, 0]
    f, g = P.from_roots([1, 1, 2, 3]), P.from_roots([1, 3, 5])
    degs = [len(P.norm(r)) - 1 for *_, r in E.euclid_chain(PR, f, g)]
    assert all(x > y for x, y in itertools.pairwise(degs))


_PRIMES_400 = [p for p in range(2, 401) if len(E.factor_int(p)) == 1]


@settings(max_examples=200, deadline=None)
@given(st.sampled_from(_PRIMES_400), st.integers(1, 10**4), st.integers(1, 10**4))
def test_lemma1_prime_divides_product(p, a, b):
    if (a * b) % p == 0:
        assert a % p == 0 or b % p == 0


def test_lemma1_needs_prime():
    assert (2 * 3) % 6 == 0 and 2 % 6 and 3 % 6  # 6 | 2·3, але не ділить жодного


@settings(max_examples=200, deadline=None)
@given(st.integers(2, 10**6))
def test_theorem2_int(n):
    fs = E.factor_int(n)
    assert math.prod(fs) == n and all(len(E.factor_int(p)) == 1 for p in fs)


@settings(max_examples=150, deadline=None)
@given(gauss.filter(lambda z: E.g_norm(z) > 1))
def test_theorem2_gauss(z):
    unit, primes = E.factor_gauss(z)
    prod = unit
    for pi in primes:
        prod = E.g_mul(prod, pi)
        assert E.is_gauss_prime(pi)
    assert prod == z


def test_corollary_divisors():
    n = 2**3 * 3**2 * 5
    divs = [d for d in range(1, n + 1) if n % d == 0]
    assert len(divs) == (3 + 1) * (2 + 1) * (1 + 1)


def test_counterexample_no_gcd():
    s = {0} | set(range(2, 20))  # K[x², x³]: мономи без x¹
    assert E.gcd_in_monoid(s, 5, 6) is None
    assert E.gcd_in_monoid(set(range(20)), 5, 6) == 5  # у K[x] НСД = x⁵


def test_counterexample_sqrt_minus5():
    # 6 = 2·3 = (1 + √−5)(1 − √−5); норми 4, 9, 6, 6 — і в ℤ[√−5] немає елементів норми 2 чи 3,
    # тож усі чотири множники незвідні, а розклади різні
    n = E.norm_sqrt_m5
    assert (n(2, 0), n(3, 0), n(1, 1), n(1, -1)) == (4, 9, 6, 6)
    assert not any(n(a, b) in (2, 3) for a in range(-3, 4) for b in range(-2, 3))
    assert 4 * 9 == 6 * 6 == n(6, 0)


# ── Задачі Вінберга ──────────────────────────────────────────────────────────────


@settings(max_examples=200, deadline=None)
@given(
    st.integers(-(10**4), 10**4),
    st.integers(0, 10),
    st.integers(-(10**4), 10**4),
    st.integers(0, 10),
)
def test_problem1_dyadic_rationals(m1, n1, m2, n2):
    # ℤ[1/2]: норма — непарна частина чисельника; ділення з остачею зводиться до ℤ
    assume(m2 != 0)

    def odd(m):
        m = abs(m)
        while m and m % 2 == 0:
            m //= 2
        return m

    a, b = Fraction(m1, 2**n1), Fraction(m2, 2**n2)
    ob = odd(b.numerator)
    unit_b = b / ob  # ±2^k — оборотний
    q0, r0 = divmod(int(a * 2**60 / unit_b), ob)
    q = Fraction(q0, 2**60)
    r = a - q * b
    assert r == Fraction(r0, 2**60) * unit_b
    assert r == 0 or odd(r.numerator) < ob


@settings(max_examples=200, deadline=None)
@given(st.integers(1, 500), st.integers(1, 500), st.integers(1, 500))
def test_problem2(a, b, c):
    if math.gcd(b, c) == 1:
        if a % b == 0 and a % c == 0:
            assert a % (b * c) == 0
        if (a * b) % c == 0:
            assert a % c == 0


@settings(max_examples=200, deadline=None)
@given(polys.filter(bool), polys.filter(bool))
def test_problem3_lcm(a, b):
    g, m = E.gcd(PR, a, b), E.lcm(PR, a, b)
    assert PR.normalize(P.mul(g, m)) == PR.normalize(P.mul(a, b))


def test_problem4_gaussian_2_3_5():
    assert E.factor_gauss((2, 0)) == ((0, -1), [(1, 1), (1, 1)])  # розгалужується: −i(1+i)²
    assert E.factor_gauss((3, 0)) == ((1, 0), [(3, 0)])  # лишається простим
    assert E.factor_gauss((5, 0)) == ((0, -1), [(1, 2), (2, 1)])  # розщеплюється на неасоційовані
    assert E.g_normalize((1, -1)) == (1, 1)  # 1 − i ∼ 1 + i
    assert E.g_normalize((2, -1)) == (1, 2) != (2, 1)  # 2 − i ∼ 1 + 2i ≁ 2 + i


@pytest.mark.parametrize("p", [p for p in range(3, 60) if len(E.factor_int(p)) == 1])
def test_problem4_fermat_two_squares(p):
    _, primes = E.factor_gauss((p, 0))
    assert (len(primes) == 2) == (p % 4 == 1)


def test_problem5_irreducibles_f2():
    assert E.irreducibles(1, 2) == [[0, 1], [1, 1]]
    assert E.irreducibles(2, 2) == [[1, 1, 1]]
    assert sorted(E.irreducibles(3, 2)) == [[1, 0, 1, 1], [1, 1, 0, 1]]  # x³+x²+1, x³+x+1
    assert len(E.irreducibles(4, 2)) == 3
    assert len(E.irreducibles(5, 2)) == 6


@pytest.mark.parametrize(("n", "q"), [(n, q) for n in range(1, 7) for q in (2, 3)])
def test_gauss_formula(n, q):
    if q**n <= 800:
        assert len(E.irreducibles(n, q)) == E.count_irreducible(n, q)
    assert E.count_irreducible(n, q) >= 1  # незвідні будь-якого степеня


def test_infinite_irreducibles_euclid_argument():
    # Π (незвідні степенів ≤ 2 над 𝔽₂) + 1 — не ділиться на жоден із них
    ps = E.irreducibles(1, 2) + E.irreducibles(2, 2)
    f = [1]
    for g in ps:
        f = P.mul(f, g, 2)
    f = P.add(f, [1], 2)
    assert all(P.divmod_poly(f, g, 2)[1] for g in ps)
    assert all(len(g) > 3 for g in E.factor_poly_fp(f, 2))


@settings(max_examples=150, deadline=None)
@given(st.lists(st.integers(-4, 4), min_size=1, max_size=6))
def test_squarefree_part(roots):
    f = P.from_roots(roots)
    assert E.squarefree_part(f) == P.from_roots(sorted(set(roots)))
